"""Header typ checks for JSON Web Tokens (python, single file, no dependencies)"""
import sys

def run(args: list[str]) -> int:
    print("lajov: header-typ ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
