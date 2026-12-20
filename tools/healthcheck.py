"""Перевірка доступності сервісу за ендпойнтом /health."""

import sys
import urllib.error
import urllib.request


def main() -> int:
    if len(sys.argv) < 2:
        print("Використання: python3 tools/healthcheck.py <base_url>", file=sys.stderr)
        return 2

    base_url = sys.argv[1].rstrip("/")
    url = f"{base_url}/health"

    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            return 0 if response.status == 200 else 1
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        print(f"healthcheck failed for {url}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
