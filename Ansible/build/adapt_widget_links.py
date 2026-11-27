#!/usr/bin/env python3
"""Adapt the pinned widget SDK's JavaScript link policy for Ansible."""
import argparse
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sdk-root", type=Path, default=root / "ThirdParty/widget-sandbox")
    parser.add_argument("--output", type=Path, default=root / "Resources/tgw")
    args = parser.parse_args()
    script = "sandbox-bundle.js"
    source = (args.sdk_root / "packages/desktop/WidgetJS" / script).read_bytes().replace(b"\r\n", b"\n")
    upstream_hosts = b'["t.me","telegram.me","telegram.dog"]'
    if source.count(upstream_hosts) != 1:
        raise ValueError("Review the changed SDK link policy")
    source = source.replace(upstream_hosts, b'["asme.su"]')
    source = source.replace(b'https://t.me/\\u2026 (or telegram.me, telegram.dog)', b'https://asme.su/\\u2026')
    # Keep whitespace in the CSS template when storing the generated source in Git.
    source = source.replace(b"\x60 { \n", b"\x60 {\\x20\n")
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / script).write_bytes(source)


if __name__ == "__main__":
    main()
