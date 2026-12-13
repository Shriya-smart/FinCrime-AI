import importlib
import sys

import pytest


@pytest.mark.parametrize("package_name", ["shared", "services"])
def test_package_importable(package_name: str) -> None:
    module = importlib.import_module(package_name)
    assert module.__name__ == package_name


def test_supported_python_version() -> None:
    assert sys.version_info[:2] == (3, 12)
