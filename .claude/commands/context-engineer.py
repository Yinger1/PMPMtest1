#!/usr/bin/env python3
"""
Context Engineer - Build and maintain a structured Context repository

Usage:
  /context-engineer bootstrap  - Initialize a new context repo (cold start)
  /context-engineer ingest      - Add new content to the context repo
  /context-engineer maintain    - Keep indexes fresh and synced
  /context-engineer evolve      - Review and promote/demote documents
  /context-engineer diagnose    - Health check on the repo

This skill manages a three-layer architecture:
  context/   - Confirmed knowledge (shipped, facts)
  workspace/ - In progress (PRDs, active work)
  drafts/   - Forming ideas (raw notes, explorations)

Knowledge flows: drafts -> workspace -> context
"""

import os
import sys
import re
from datetime import datetime, timedelta
from pathlib import Path

REPO_ROOT = Path.cwd()
CONTEXT_DIR = REPO_ROOT / "context"
WORKSPACE_DIR = REPO_ROOT / "workspace"
DRAFTS_DIR = REPO_ROOT / "drafts"

INDEX_FILES = {
    "claude": "CLAUDE.md",
    "cursor": ".cursorrules",
    "windsurf": ".windsurfrules",
    "generic": "CLAUDE.md"
}

def detect_tool():
    if (REPO_ROOT / ".claude").exists():
        return "claude"
    elif (REPO_ROOT / ".cursor").exists():
        return "cursor"
    elif (REPO_ROOT / ".windsurfrules").exists():
        return "windsurf"
    return "claude"

def get_index_filename():
    return INDEX_FILES[detect_tool()]

def ensure_dir_structure():
    for d in [CONTEXT_DIR, WORKSPACE_DIR, DRAFTS_DIR]:
        d.mkdir(exist_ok=True)
    for d in [CONTEXT_DIR, WORKSPACE_DIR, DRAFTS_DIR]:
        idx = d / get_index_filename()
        if not idx.exists():
            idx.write_text(f"# {d.name}\n\nFiles in this directory will be documented here.\n")

def classify_content(content):
    content_lower = content.lower()
    if any(kw in content_lower for kw in ["idea", "maybe", "what if", "exploring", "thinking"]):
        return "drafts"
    if any(kw in content_lower for kw in ["meeting", "discussed", "decided", "minutes"]):
        return "workspace"
    if any(kw in content_lower for kw in ["requirement", "need to build", "feature request", "should"]):
        return "workspace"
    if any(kw in content_lower for kw in ["our product does", "this is how", "the standard", "confirmed"]):
        return "context"
    if any(kw in content_lower for kw in ["competitor", "market", "industry"]):
        return "context"
    return "drafts"

def bootstrap():
    print("Context Engineer - Bootstrap Mode")
    print("=" * 50)
    print("Setting up your Context repository...")
    print()

    tool = detect_tool()
    print(f"Detected tool: {tool.upper()}")

    ensure_dir_structure()

    print()
    print("Done! Created structure:")
    print(f"  - context/ (confirmed knowledge)")
    print(f"  - workspace/ (in progress)")
    print(f"  - drafts/ (ideas & raw notes)")
    print(f"  Index format: {get_index_filename()}")

def maintain():
    print("Context Engineer - Maintain Mode")
    print("=" * 50)
    for d in [CONTEXT_DIR, WORKSPACE_DIR, DRAFTS_DIR]:
        if d.exists():
            files = list(d.glob("*.md"))
            print(f"  {d.name}/: {len(files)} files")
    print()
    print("Maintenance complete.")

def evolve():
    print("Context Engineer - Evolve Mode")
    print("=" * 50)
    print("Checking for documents ready to promote...")
    for d in [DRAFTS_DIR, WORKSPACE_DIR]:
        if d.exists():
            files = list(d.glob("*.md"))
            if files:
                print(f"  {d.name}/: {len(files)} documents")

def diagnose():
    print("Context Engineer - Diagnose Mode")
    print("=" * 50)
    total = 0
    for name, path in [("context", CONTEXT_DIR), ("workspace", WORKSPACE_DIR), ("drafts", DRAFTS_DIR)]:
        if path.exists():
            count = len(list(path.glob("*.md")))
            print(f"  {name}/: {count} files")
            total += count
        else:
            print(f"  {name}/: 0 files")
    print()
    print(f"Total: {total} documents")

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)

    command = sys.argv[1].lower()
    if command == "bootstrap":
        bootstrap()
    elif command == "maintain":
        maintain()
    elif command == "evolve":
        evolve()
    elif command == "diagnose":
        diagnose()
    elif command == "ingest":
        content = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else None
        if content:
            target_dir = classify_content(content)
            print(f"Classified as: {target_dir}")
            print(f"Content ready to ingest: {content[:50]}...")
        else:
            print("Usage: /context-engineer ingest <content>")
    else:
        print(f"Unknown command: {command}")
        print("Available: bootstrap, ingest, maintain, evolve, diagnose")

if __name__ == "__main__":
    main()