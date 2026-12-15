# SPDX-License-Identifier: MIT
"""Synthetic status interpretation; no network or device access."""

import json
import sys


def classify(status):
    """Missing or nonboolean input is unknown, never healthy."""
    if not isinstance(status, dict):
        return "UNKNOWN"
    reachable = status.get("reachable")
    fresh = status.get("fresh")
    if reachable is False:
        return "DOWN"
    if reachable is not True:
        return "UNKNOWN"
    if fresh is False:
        return "STALE"
    if fresh is not True:
        return "UNKNOWN"
    return "OK"


def main():
    try:
        payload = json.load(sys.stdin)
    except (ValueError, UnicodeError):
        print("UNKNOWN")
        return 2
    print(classify(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
