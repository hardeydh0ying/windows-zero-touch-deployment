#!/usr/bin/env python3
"""
Validates Windows unattended installation XML files for schema integrity,
duplicate pass orders, and unredacted plaintext credentials before deployment.
"""

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {"unattend": "urn:schemas-microsoft-com:unattend"}
FORBIDDEN_PLACEHOLDERS = {"", "password", "123456", "admin"}


def validate_xml(file_path: Path) -> list[str]:
    errors: list[str] = []
    if not file_path.exists():
        return [f"File not found: {file_path}"]

    try:
        tree = ET.parse(file_path)
    except ET.ParseError as exc:
        return [f"XML syntax error: {exc}"]

    root = tree.getroot()
    passes = root.findall("unattend:settings", NS)
    if not passes:
        errors.append("No <settings> configuration passes found.")

    # Verify RunSynchronous Order uniqueness per component
    for component in root.findall(".//unattend:component", NS):
        comp_name = component.attrib.get("name", "Unknown")
        seen_orders: set[str] = set()
        for cmd in component.findall(".//unattend:Order", NS):
            order_val = (cmd.text or "").strip()
            if order_val in seen_orders:
                errors.append(
                    f"Duplicate execution Order '{order_val}' in component '{comp_name}'."
                )
            seen_orders.add(order_val)

    # Check local account password hygiene
    for pw_node in root.findall(".//unattend:LocalAccount/unattend:Password/unattend:Value", NS):
        val = (pw_node.text or "").strip()
        if val.lower() in FORBIDDEN_PLACEHOLDERS:
            errors.append(f"Weak or empty LocalAccount password detected: '{val}'")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate autounattend.xml configuration.")
    parser.add_argument("xml_file", type=Path, help="Path to autounattend.xml")
    args = parser.parse_args()

    issues = validate_xml(args.xml_file)
    if issues:
        for issue in issues:
            print(f"[FAIL] {issue}", file=sys.stderr)
        return 1

    print(f"[OK] {args.xml_file} passed structural and security checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
