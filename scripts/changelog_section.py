"""The body under `## <version>` in CHANGELOG.md, for the GitHub release of that version.

The release workflow feeds this to `gh release create`, and a test pins pyproject.toml's version
to a section here, so a bump with no entry fails CI rather than publishing a release whose body
is empty. Run: `python3 scripts/changelog_section.py <version>`."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def section(changelog: str, version: str) -> str | None:
    heading = re.search(rf"^## {re.escape(version)}\s*$", changelog, re.MULTILINE)
    if heading is None:
        return None
    rest = changelog[heading.end():]
    following = re.search(r"^## ", rest, re.MULTILINE)
    return (rest if following is None else rest[: following.start()]).strip()


def main() -> None:
    if len(sys.argv) != 2:
        print("usage: python3 scripts/changelog_section.py <version>", file=sys.stderr)
        sys.exit(2)
    version = sys.argv[1]
    body = section((ROOT / "CHANGELOG.md").read_text(), version)
    if not body:
        print(f"CHANGELOG.md has no '## {version}' section.", file=sys.stderr)
        sys.exit(1)
    print(body)


if __name__ == "__main__":
    main()
