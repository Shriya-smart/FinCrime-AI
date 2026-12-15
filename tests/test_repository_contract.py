import tomllib
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    "relative_path",
    [
        "README.md",
        "AGENTS.md",
        "PROJECT_CONTEXT.md",
        "PROGRESS.md",
        "TEAM_WORKFLOW.md",
        "pyproject.toml",
        "uv.lock",
        ".gitignore",
        ".env.example",
        "tests/test_setup.py",
    ],
)
def test_required_foundation_file(relative_path: str) -> None:
    assert (ROOT / relative_path).is_file(), f"Missing required file: {relative_path}"


def _read_toml(filename: str) -> dict[str, Any]:
    path = ROOT / filename
    assert path.is_file(), f"Missing TOML file: {filename}"
    try:
        with path.open("rb") as stream:
            return tomllib.load(stream)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
        pytest.fail(f"Invalid TOML in {filename}: {exc}")


def test_project_metadata() -> None:
    project = _read_toml("pyproject.toml").get("project")
    assert isinstance(project, dict), "Expected a [project] table"
    for field in ("name", "version", "description"):
        value = project.get(field)
        assert isinstance(value, str) and value.strip(), (
            f"project.{field} must be a nonempty string"
        )


def test_python_312_configuration() -> None:
    config = _read_toml("pyproject.toml")
    project = config.get("project")
    assert isinstance(project, dict), "Expected a [project] table"
    assert project.get("requires-python") == ">=3.12,<3.13", (
        "project.requires-python must be >=3.12,<3.13"
    )
    tool = config.get("tool")
    assert isinstance(tool, dict), "Expected a [tool] table"
    ruff = tool.get("ruff")
    assert isinstance(ruff, dict), "Expected a [tool.ruff] table"
    assert ruff.get("target-version") == "py312", "Ruff must target py312"


def test_lockfile_contains_toml_data() -> None:
    assert _read_toml("uv.lock"), "uv.lock must contain at least one TOML entry"


def _template_error() -> str | None:
    # Keep template contents out of the failing test's locals and assertions.
    path = ROOT / ".env.example"
    if path.is_symlink():
        return ".env.example must not be a symbolic link"
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return "Cannot read .env.example as UTF-8"

    expected = {"APP_ENV": "development", "LOG_LEVEL": "INFO"}
    seen: set[str] = set()
    for number, line in enumerate(lines, start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, separator, value = line.partition("=")
        key = key.strip()
        if not separator or not key or not value.strip():
            return f"Malformed assignment in .env.example on line {number}"
        if key not in expected:
            return f"Unexpected variable in .env.example on line {number}"
        if key in seen:
            return f"Duplicate variable in .env.example on line {number}"
        if value.strip() != expected[key]:
            return f"Incorrect default in .env.example on line {number}"
        seen.add(key)

    for key in expected:
        if key not in seen:
            return f"Missing required variable in .env.example: {key}"
    return None


def test_environment_template_defaults() -> None:
    error = _template_error()
    if error:
        pytest.fail(error, pytrace=False)


@pytest.mark.parametrize("package", ["shared", "services"])
def test_package_directory(package: str) -> None:
    assert (ROOT / package).is_dir(), f"Missing package directory: {package}/"


@pytest.mark.parametrize("package", ["shared", "services"])
def test_package_initializer(package: str) -> None:
    initializer = ROOT / package / "__init__.py"
    assert initializer.is_file(), f"Missing package file: {package}/__init__.py"
