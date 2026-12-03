import importlib.util
import tomllib
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parent.parent


def _script() -> ModuleType:
    spec = importlib.util.spec_from_file_location("changelog_section", ROOT / "scripts" / "changelog_section.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


section = _script().section


def test_returns_none_for_a_version_the_changelog_does_not_carry() -> None:
    assert section("# Changelog\n\n## 1.0.0\n\nfirst\n", "2.0.0") is None


def test_stops_at_the_next_version_heading() -> None:
    changelog = "# Changelog\n\n## 2.0.0\n\nsecond\n\n## 1.0.0\n\nfirst\n"
    assert section(changelog, "2.0.0") == "second"
    assert section(changelog, "1.0.0") == "first"


def test_does_not_let_a_version_read_as_a_regex() -> None:
    assert section("# Changelog\n\n## 1.0.0\n\nfirst\n", "1x0x0") is None


def test_the_changelog_has_an_entry_for_the_version_being_published() -> None:
    # The release notes come from this section, so a bump without an entry has
    # to fail here rather than publish a release with an empty body.
    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    body = section((ROOT / "CHANGELOG.md").read_text(), version)
    assert body, f"CHANGELOG.md has no '## {version}' section"
