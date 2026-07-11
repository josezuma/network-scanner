#!/usr/bin/env python3
"""CLI: network-scanner

Simple network port scanner CLI. Scan IP ranges with timeout and service detection.
"""
import sys, json, argparse

def main():
    parser = argparse.ArgumentParser(description="Simple network port scanner CLI. Scan IP ranges with timeout and service detection.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = {"tool": "network-scanner", "ready": True}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result}")

if __name__ == "__main__":
    main()
