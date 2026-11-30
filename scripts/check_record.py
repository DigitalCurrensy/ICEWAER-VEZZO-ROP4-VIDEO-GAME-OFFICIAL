#!/usr/bin/env python3
"""Local record gate for this repo. This is not dci-check."""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
HEX40 = set("0123456789abcdef")
FORBIDDEN = (
    "better-auth",
    "next-auth",
    "nextauth",
    "auth0",
    "@clerk",
    "STRIPE_LIVE_ENABLED",
    "PAYOUT_RAIL_ENABLED",
)
# Vendor names live in this script as the ban list. Scan product files only.
SCAN_SUFFIXES = {".js", ".html"}


def fail(message: str) -> None:
    print(f"fail {message}", file=sys.stderr)
    raise SystemExit(1)


def load(path: pathlib.Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def check_sha(label: str, sha: str) -> None:
    if len(sha) != 40 or any(ch not in HEX40 for ch in sha):
        fail(f"{label} sha is not 40 lowercase hex")


def main() -> None:
    manifest = load(ROOT / "dci.manifest.json")
    snapshot = load(ROOT / "snapshot" / "house-pins.json")
    if manifest["concept_id"] != 55:
        fail("concept_id")
    if manifest["revenue"]["price_cents"] != 0 or not isinstance(
        manifest["revenue"]["price_cents"], int
    ):
        fail("price_cents")
    if manifest["revenue"]["traction_counts"] != "UNKNOWN":
        fail("traction must stay UNKNOWN")
    if manifest["event_envelope"]["product_enum_includes_this_repo"] is not False:
        fail("envelope product flag")
    if manifest["event_envelope"]["emits_events"] is not False:
        fail("emits_events")
    if manifest["dci_check"]["ran"] is not False:
        fail("dci-check was not run")
    if manifest["auth"]["vendor"] != "none" or manifest["auth"]["called"] is not False:
        fail("auth")
    houses = manifest["houses"]
    if list(houses) != [
        "schema-house",
        "api-house",
        "data-house",
        "model-house",
        "media-house",
        "infra-house",
        "eval-house",
        "compliance-house",
        "gtm-house",
        "ui-house",
        "ux-house",
    ]:
        fail("house set")
    if set(snapshot["houses"]) != set(houses):
        fail("snapshot houses drift")
    for name, row in houses.items():
        check_sha(name, row["sha"])
        if row["repo"] != f"DigitalCurrensy/{name}":
            fail(f"{name} repo")
        if snapshot["houses"][name] != row:
            fail(f"{name} snapshot drift")
    for name, row in manifest["peers"].items():
        check_sha(name, row["sha"])
        if snapshot["peers"][name] != row:
            fail(f"{name} peer drift")
    license = (ROOT / "LICENSE").read_text(encoding="utf-8").lower()
    if "all rights reserved" not in license:
        fail("license lock")
    owned = [
        ROOT / "dci.manifest.json",
        ROOT / "snapshot" / "house-pins.json",
        ROOT / "snapshot" / "README.md",
        ROOT / "docs" / "ALIGNMENT.md",
        ROOT / "scripts" / "check_record.py",
    ]
    for path in owned:
        text = path.read_text(encoding="utf-8")
        if "\u2014" in text or "\u2013" in text:
            fail(f"dash in {path.relative_to(ROOT)}")
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in SCAN_SUFFIXES:
            continue
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="replace").lower()
        for needle in FORBIDDEN:
            if needle.lower() in text:
                fail(f"{needle} in {path.relative_to(ROOT)}")
    print("ok concept_id=55 houses=11 peers=11 price_cents=0")


if __name__ == "__main__":
    main()
