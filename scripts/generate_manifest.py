#!/usr/bin/env python3
"""
generate_manifest.py — SHA-256 Manifest Generator and Verifier for Paper 1

Tracks scripts, paper markdown, tickets, source materials, and results for:
The 1D-to-3D Compiler Gap: Why Genomic Sequences Are Hardware Libraries, Not Anatomical Blueprints
"""

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "MANIFEST.sha256"

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(65536):
            digest.update(chunk)
    return digest.hexdigest()

def tracked_files() -> list[Path]:
    files = []
    # Track markdown papers and tickets
    for pattern in ["paper/*.md", "TICKETS.md", "README.md"]:
        files.extend(ROOT.glob(pattern))
    # Track scripts
    files.extend((ROOT / "scripts").glob("*.py"))
    # Track source materials
    if (ROOT / "source-materials").exists():
        files.extend((ROOT / "source-materials").glob("*.*"))
    # Track results if any
    if (ROOT / "results").exists():
        files.extend((ROOT / "results").glob("*.*"))
    return sorted([f for f in files if f.is_file()])

def generate_manifest() -> int:
    entries = [(sha256_file(p), str(p.relative_to(ROOT))) for p in tracked_files()]
    MANIFEST_PATH.write_text("".join(f"{digest}  {rel}\n" for digest, rel in entries), encoding="utf-8")
    return len(entries)

def verify_manifest() -> list[str]:
    if not MANIFEST_PATH.is_file():
        return ["MANIFEST.sha256 is missing"]
    recorded = {}
    for line in MANIFEST_PATH.read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, rel = line.split(maxsplit=1)
            recorded[rel] = digest
    problems = []
    current = {str(p.relative_to(ROOT)): p for p in tracked_files()}
    for rel, digest in recorded.items():
        if rel not in current:
            problems.append(f"listed but missing: {rel}")
        elif sha256_file(current[rel]) != digest:
            problems.append(f"hash mismatch: {rel}")
    for rel in current:
        if rel not in recorded:
            problems.append(f"present but not in manifest: {rel}")
    return problems

if __name__ == "__main__":
    count = generate_manifest()
    print(f"Manifest written with {count} entries to {MANIFEST_PATH}")
    issues = verify_manifest()
    if issues:
        print("Manifest verification issues:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("Manifest verification: 100% CLEAN.")
