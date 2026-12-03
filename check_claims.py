#!/usr/bin/env python3
"""Validate the machine-readable claim ledger and quarantine rules."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LEDGER_PATH = ROOT / "evidence" / "claims.json"
SCHEMA_PATH = ROOT / "evidence" / "claims.schema.json"

CLAIM_TYPES = {"fact", "inference", "forecast"}
SOURCE_CLASSES = {"S", "A", "B", "Q"}
STATUSES = {"verified", "partial", "disputed", "quarantined"}
REQUIRED_FIELDS = {
    "claim_id",
    "claim_type",
    "statement",
    "locations",
    "as_of",
    "scope",
    "source_class",
    "sources",
    "status",
    "verified_at",
}
CLAIM_ID_RE = re.compile(r"^CLM-[A-Z]+-[0-9]{3}$")
MARKER_RE = re.compile(r"<!--\s*claim:(CLM-[A-Z]+-[0-9]{3})\s*-->")
URL_RE = re.compile(r"^https?://", re.IGNORECASE)


def load_json(path: Path, errors: list[str]) -> object | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"missing file: {path.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")
    return None


def valid_date(value: object, field: str, claim_id: str, errors: list[str]) -> None:
    if not isinstance(value, str):
        errors.append(f"{claim_id}: {field} must be an ISO date string")
        return
    try:
        date.fromisoformat(value)
    except ValueError:
        errors.append(f"{claim_id}: invalid {field}: {value!r}")


def resolve_local_reference(reference: str) -> Path:
    path_part = reference.split("#", 1)[0]
    return ROOT / path_part


def expand_protected_surfaces(patterns: object, errors: list[str]) -> set[Path]:
    if not isinstance(patterns, list) or not patterns:
        errors.append("protected_surfaces must be a non-empty array")
        return set()

    files: set[Path] = set()
    for pattern in patterns:
        if not isinstance(pattern, str) or not pattern:
            errors.append("protected_surfaces contains a non-string or empty pattern")
            continue
        matches = {path for path in ROOT.glob(pattern) if path.is_file()}
        if not matches:
            errors.append(f"protected surface pattern matched no files: {pattern}")
        files.update(matches)
    return files


def canonical_markdown_files() -> list[Path]:
    excluded_dirs = {".git", "node_modules", "site", "split"}
    result = []
    for path in ROOT.rglob("*.md"):
        rel = path.relative_to(ROOT)
        if any(part in excluded_dirs for part in rel.parts):
            continue
        if path.name == "研究报告-pdf-ready.md":
            continue
        result.append(path)
    return sorted(result)


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    schema = load_json(SCHEMA_PATH, errors)
    ledger = load_json(LEDGER_PATH, errors)
    if schema is None or ledger is None:
        return report(errors, warnings, Counter(), 0)
    if not isinstance(schema, dict):
        errors.append("claims.schema.json must contain a JSON object")
    if not isinstance(ledger, dict):
        errors.append("claims.json must contain a JSON object")
        return report(errors, warnings, Counter(), 0)

    if ledger.get("schema_version") != "1.0.0":
        errors.append("schema_version must be 1.0.0")
    valid_date(ledger.get("updated_at"), "updated_at", "ledger", errors)

    protected_files = expand_protected_surfaces(
        ledger.get("protected_surfaces"), errors
    )
    protected_rel = {path.relative_to(ROOT).as_posix() for path in protected_files}

    claims = ledger.get("claims")
    if not isinstance(claims, list) or not claims:
        errors.append("claims must be a non-empty array")
        return report(errors, warnings, Counter(), len(protected_files))

    seen_ids: set[str] = set()
    registered_ids: set[str] = set()
    status_counts: Counter[str] = Counter()
    quarantine_rules: list[tuple[str, str, re.Pattern[str]]] = []

    for index, claim in enumerate(claims, start=1):
        label = f"claim[{index}]"
        if not isinstance(claim, dict):
            errors.append(f"{label}: must be an object")
            continue

        missing = sorted(REQUIRED_FIELDS - set(claim))
        if missing:
            errors.append(f"{label}: missing fields: {', '.join(missing)}")

        claim_id = claim.get("claim_id")
        if not isinstance(claim_id, str) or not CLAIM_ID_RE.fullmatch(claim_id):
            errors.append(f"{label}: invalid claim_id: {claim_id!r}")
            claim_id = label
        elif claim_id in seen_ids:
            errors.append(f"{claim_id}: duplicate claim_id")
        else:
            seen_ids.add(claim_id)
            registered_ids.add(claim_id)

        claim_type = claim.get("claim_type")
        source_class = claim.get("source_class")
        status = claim.get("status")
        if claim_type not in CLAIM_TYPES:
            errors.append(f"{claim_id}: invalid claim_type: {claim_type!r}")
        if source_class not in SOURCE_CLASSES:
            errors.append(f"{claim_id}: invalid source_class: {source_class!r}")
        if status not in STATUSES:
            errors.append(f"{claim_id}: invalid status: {status!r}")
        else:
            status_counts[status] += 1

        for field in ("statement", "scope"):
            if not isinstance(claim.get(field), str) or not claim[field].strip():
                errors.append(f"{claim_id}: {field} must be a non-empty string")

        valid_date(claim.get("as_of"), "as_of", claim_id, errors)
        valid_date(claim.get("verified_at"), "verified_at", claim_id, errors)
        if "review_due" in claim:
            valid_date(claim["review_due"], "review_due", claim_id, errors)
            if isinstance(claim["review_due"], str):
                try:
                    if date.fromisoformat(claim["review_due"]) < date.today():
                        msg = f"{claim_id}: review overdue since {claim['review_due']}"
                        # 逾期默认阻断发布；--allow-overdue 可临时降级为告警
                        if "--allow-overdue" in sys.argv:
                            warnings.append(msg)
                        else:
                            errors.append(msg)
                except ValueError:
                    pass

        sources = claim.get("sources")
        if not isinstance(sources, list):
            errors.append(f"{claim_id}: sources must be an array")
            sources = []
        if status in {"verified", "partial"} and not sources:
            errors.append(f"{claim_id}: {status} claims require at least one source")
        if status == "verified" and source_class not in {"S", "A"}:
            errors.append(f"{claim_id}: verified claims require source_class S or A")
        if status == "quarantined" and source_class != "Q":
            errors.append(f"{claim_id}: quarantined claims require source_class Q")
        if status != "quarantined" and source_class == "Q":
            errors.append(f"{claim_id}: source_class Q requires quarantined status")

        for source in sources:
            if not isinstance(source, str) or not source:
                errors.append(f"{claim_id}: each source must be a non-empty string")
                continue
            if not URL_RE.match(source) and not resolve_local_reference(source).is_file():
                errors.append(f"{claim_id}: local source does not exist: {source}")

        locations = claim.get("locations")
        if not isinstance(locations, list) or not locations:
            errors.append(f"{claim_id}: locations must be a non-empty array")
            locations = []
        expected_marker = f"<!-- claim:{claim_id} -->"
        for location in locations:
            if not isinstance(location, dict):
                errors.append(f"{claim_id}: each location must be an object")
                continue
            rel_path = location.get("path")
            marker = location.get("marker")
            if marker != expected_marker:
                errors.append(
                    f"{claim_id}: marker must be exactly {expected_marker!r}"
                )
            if not isinstance(rel_path, str) or not rel_path:
                errors.append(f"{claim_id}: location path must be a non-empty string")
                continue
            location_path = ROOT / rel_path
            if not location_path.is_file():
                errors.append(f"{claim_id}: location does not exist: {rel_path}")
                continue
            content = location_path.read_text(encoding="utf-8")
            if isinstance(marker, str) and marker not in content:
                errors.append(f"{claim_id}: marker missing from {rel_path}")
            if status == "quarantined" and rel_path in protected_rel:
                errors.append(
                    f"{claim_id}: quarantined claim is located on protected surface {rel_path}"
                )

        if status == "quarantined":
            patterns = claim.get("quarantine_patterns")
            if not isinstance(patterns, list) or not patterns:
                errors.append(
                    f"{claim_id}: quarantined claims require quarantine_patterns"
                )
            else:
                for raw_pattern in patterns:
                    if not isinstance(raw_pattern, str) or not raw_pattern:
                        errors.append(
                            f"{claim_id}: quarantine pattern must be a non-empty string"
                        )
                        continue
                    try:
                        quarantine_rules.append(
                            (claim_id, raw_pattern, re.compile(raw_pattern, re.IGNORECASE))
                        )
                    except re.error as exc:
                        errors.append(
                            f"{claim_id}: invalid quarantine pattern {raw_pattern!r}: {exc}"
                        )

    for path in sorted(protected_files):
        content = path.read_text(encoding="utf-8")
        rel_path = path.relative_to(ROOT).as_posix()
        for claim_id, raw_pattern, pattern in quarantine_rules:
            match = pattern.search(content)
            if match:
                line = content.count("\n", 0, match.start()) + 1
                errors.append(
                    f"{claim_id}: quarantined pattern {raw_pattern!r} found in "
                    f"{rel_path}:{line}"
                )

    for path in canonical_markdown_files():
        content = path.read_text(encoding="utf-8")
        for match in MARKER_RE.finditer(content):
            marker_id = match.group(1)
            if marker_id not in registered_ids:
                rel_path = path.relative_to(ROOT).as_posix()
                line = content.count("\n", 0, match.start()) + 1
                errors.append(f"unregistered claim marker {marker_id} in {rel_path}:{line}")

    return report(errors, warnings, status_counts, len(protected_files))


def report(
    errors: list[str],
    warnings: list[str],
    status_counts: Counter[str],
    protected_count: int,
) -> int:
    for warning in warnings:
        print(f"WARN: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"Claim ledger check failed: {len(errors)} error(s)")
        return 1

    total = sum(status_counts.values())
    counts = ", ".join(
        f"{status}={status_counts[status]}" for status in sorted(status_counts)
    )
    print(
        f"Claim ledger valid: {total} claims ({counts}); "
        f"{protected_count} protected files; {len(warnings)} warning(s)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
