#!/usr/bin/env python3
"""SHA-256 Audit Manifest Generator & Blocking Verifier for MONDAY Labor Contract Doctor.

Zero third-party dependencies (Python 3 standard library only).
Supports:
  - Verifying 100% file existence, byte size, and SHA-256 hashes against audit_manifest.json.
  - Enforcing independent auditor separation (`--require-independent-auditor`) on release tags.
  - Generating a deterministic manifest (`--generate`) for tracked governance/data files.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


DEFAULT_STRIP_PREFIX = "monday-labor-contract-doctor/"


@dataclass
class FileFailure:
    relativePath: str
    resolvedPath: str
    reason: str
    expectedSha256: str
    actualSha256: Optional[str] = None
    expectedBytes: Optional[int] = None
    actualBytes: Optional[int] = None


def sha256_file(path: Path) -> Tuple[str, int]:
    h = hashlib.sha256()
    total = 0
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
            total += len(chunk)
    return h.hexdigest().lower(), total


def resolve_entry_path(root: Path, raw_rel: str) -> Tuple[Path, str]:
    norm = raw_rel.replace("\\", "/").lstrip("/")
    if norm.startswith("./"):
        norm = norm[2:]

    candidates = [norm]
    if norm.startswith(DEFAULT_STRIP_PREFIX):
        candidates.insert(0, norm[len(DEFAULT_STRIP_PREFIX):])
    root_prefix = f"{root.name}/"
    if root_prefix != DEFAULT_STRIP_PREFIX and norm.startswith(root_prefix):
        candidates.insert(0, norm[len(root_prefix):])

    chosen_rel = candidates[0]
    for cand in candidates:
        candidate_path = (root / cand).resolve()
        try:
            candidate_path.relative_to(root)
        except ValueError:
            continue
        if candidate_path.is_file():
            return candidate_path, cand

    fallback = (root / chosen_rel).resolve()
    return fallback, chosen_rel


def generate_manifest(
    root: Path,
    out_path: Path,
    files: List[str],
    milestone: str,
    author: str,
    auditor: str,
    audit_status: str,
) -> int:
    entries: List[Dict[str, Any]] = []
    for raw_rel in sorted(set(files)):
        rel = raw_rel.replace("\\", "/").lstrip("/")
        if rel.startswith("./"):
            rel = rel[2:]
        target = (root / rel).resolve()
        if not target.is_file():
            print(f"ERROR: Cannot sign missing file: {rel}", file=sys.stderr)
            return 2
        digest, size = sha256_file(target)
        entries.append({"relativePath": rel, "sha256": digest, "bytes": size})

    payload = {
        "schemaVersion": "1.0.0",
        "project": "MONDAY Labor Contract Doctor",
        "milestone": milestone,
        "generatedAtUtc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "author": author,
        "auditor": auditor,
        "auditStatus": audit_status,
        "signedFileCount": len(entries),
        "signedFiles": entries,
    }
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[SHA256-MANIFEST] Generated {out_path} with {len(entries)} files (status={audit_status}).")
    return 0


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify or generate SHA-256 audit manifest JSON."
    )
    parser.add_argument("--manifest", required=True, help="Path to audit_manifest.json.")
    parser.add_argument("--root", default=".", help="Repository root directory.")
    parser.add_argument("--strict", action="store_true", help="Enforce non-empty signedFiles, count, and exact bytes.")
    parser.add_argument(
        "--require-independent-auditor",
        action="store_true",
        help="Block unless auditStatus == 'approved_by_independent_auditor' and auditor != author.",
    )
    parser.add_argument("--exclude-prefix", action="append", default=[])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--generate", action="store_true", help="Generate manifest instead of verifying.")
    parser.add_argument("--milestone", default="stage0-m01")
    parser.add_argument("--author", default="Antigravity")
    parser.add_argument("--auditor", default="Claude")
    parser.add_argument(
        "--audit-status",
        default="pending_independent_auditor_countersign",
        choices=["pending_independent_auditor_countersign", "approved_by_independent_auditor"],
    )
    parser.add_argument("--file", dest="files", action="append", default=[], help="Relative file path to include when generating.")
    args = parser.parse_args(argv)

    manifest_path = Path(args.manifest).resolve()
    root = Path(args.root).resolve()

    if args.generate:
        if not args.files:
            print("ERROR: --generate requires at least one --file.", file=sys.stderr)
            return 2
        return generate_manifest(
            root=root,
            out_path=manifest_path,
            files=args.files,
            milestone=args.milestone,
            author=args.author,
            auditor=args.auditor,
            audit_status=args.audit_status,
        )

    if not manifest_path.is_file():
        print(f"ERROR: Manifest file not found (BLOCKING): {manifest_path}", file=sys.stderr)
        return 2
    if not root.is_dir():
        print(f"ERROR: Root directory not found: {root}", file=sys.stderr)
        return 2

    try:
        data: Dict[str, Any] = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON in manifest {manifest_path}: {exc}", file=sys.stderr)
        return 2

    signed_files = data.get("signedFiles")
    if not isinstance(signed_files, list):
        print("ERROR: Manifest JSON missing 'signedFiles' array.", file=sys.stderr)
        return 2

    failures: List[FileFailure] = []
    meta_errors: List[str] = []

    if args.strict:
        if len(signed_files) == 0:
            meta_errors.append("Strict mode: signedFiles array must not be empty.")
        declared_count = data.get("signedFileCount")
        if declared_count is None or declared_count != len(signed_files):
            meta_errors.append(
                f"Strict mode: signedFileCount ({declared_count}) != len(signedFiles) ({len(signed_files)})."
            )

    if args.require_independent_auditor:
        status_val = str(data.get("auditStatus", "")).strip()
        author_val = str(data.get("author", "")).strip()
        auditor_val = str(data.get("auditor", "")).strip()
        if status_val != "approved_by_independent_auditor":
            meta_errors.append(
                f"Release Gate BLOCKED: auditStatus must be 'approved_by_independent_auditor', got {status_val!r}."
            )
        if not auditor_val or not author_val or auditor_val.lower() == author_val.lower():
            meta_errors.append(
                f"Release Gate BLOCKED: independent auditor separation violated (author={author_val!r}, auditor={auditor_val!r})."
            )

    exclude_prefixes = [p.replace("\\", "/") for p in args.exclude_prefix]
    verified_count = 0
    skipped_count = 0

    for idx, entry in enumerate(signed_files):
        if not isinstance(entry, dict):
            meta_errors.append(f"signedFiles[{idx}] is not an object.")
            continue
        raw_rel = str(entry.get("relativePath", "")).strip()
        expected_sha = str(entry.get("sha256", "")).strip().lower()
        expected_bytes = entry.get("bytes")

        if not raw_rel or not expected_sha:
            meta_errors.append(f"signedFiles[{idx}] missing relativePath or sha256.")
            continue

        norm_rel = raw_rel.replace("\\", "/")
        if any(norm_rel.startswith(pref) for pref in exclude_prefixes):
            skipped_count += 1
            continue

        target_path, mapped_rel = resolve_entry_path(root, raw_rel)
        try:
            target_path.relative_to(root)
        except ValueError:
            failures.append(
                FileFailure(
                    relativePath=raw_rel,
                    resolvedPath=str(target_path),
                    reason="PATH_TRAVERSAL_BLOCKED",
                    expectedSha256=expected_sha,
                )
            )
            continue

        if not target_path.is_file():
            failures.append(
                FileFailure(
                    relativePath=raw_rel,
                    resolvedPath=mapped_rel,
                    reason="MISSING_FILE",
                    expectedSha256=expected_sha,
                    expectedBytes=expected_bytes if isinstance(expected_bytes, int) else None,
                )
            )
            continue

        actual_sha, actual_bytes = sha256_file(target_path)
        if actual_sha != expected_sha:
            failures.append(
                FileFailure(
                    relativePath=raw_rel,
                    resolvedPath=mapped_rel,
                    reason="SHA256_MISMATCH",
                    expectedSha256=expected_sha,
                    actualSha256=actual_sha,
                    expectedBytes=expected_bytes if isinstance(expected_bytes, int) else None,
                    actualBytes=actual_bytes,
                )
            )
            continue

        if args.strict and isinstance(expected_bytes, int) and actual_bytes != expected_bytes:
            failures.append(
                FileFailure(
                    relativePath=raw_rel,
                    resolvedPath=mapped_rel,
                    reason="BYTE_SIZE_MISMATCH",
                    expectedSha256=expected_sha,
                    actualSha256=actual_sha,
                    expectedBytes=expected_bytes,
                    actualBytes=actual_bytes,
                )
            )
            continue

        verified_count += 1

    if args.strict and verified_count == 0 and not failures and not meta_errors:
        meta_errors.append("Strict mode: 0 files were verified.")

    passed = (len(failures) == 0) and (len(meta_errors) == 0)
    report = {
        "status": "PASS" if passed else "FAIL",
        "manifest": str(manifest_path),
        "root": str(root),
        "strict": args.strict,
        "requireIndependentAuditor": args.require_independent_auditor,
        "auditStatus": data.get("auditStatus"),
        "totalEntries": len(signed_files),
        "verifiedCount": verified_count,
        "skippedCount": skipped_count,
        "failureCount": len(failures) + len(meta_errors),
        "metaErrors": meta_errors,
        "failures": [asdict(f) for f in failures],
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            f"[SHA256-MANIFEST] {report['status']}: "
            f"verified={verified_count}, skipped={skipped_count}, "
            f"failures={len(failures) + len(meta_errors)} (auditStatus={data.get('auditStatus')})."
        )
        for err in meta_errors:
            print(f"  META-ERROR: {err}")
        for f in failures:
            print(f"  FAIL [{f.reason}] {f.relativePath} -> {f.resolvedPath}")

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
