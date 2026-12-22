"""The shared packages come from the scion-sdk extras (CONN-WEBARCHIVER-WEB-SOURCE-R011)."""

import re
import tomllib
from importlib import metadata
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def _name(requirement: str) -> str:
    found = re.match(r"[A-Za-z0-9._-]+", requirement)
    assert found, requirement
    return re.sub(r"[-_.]+", "-", found.group()).lower()


@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R011")
def test_no_declared_package_is_one_the_sdk_carries() -> None:
    project = PROJECT["project"]
    groups = [
        project["dependencies"],
        *project["optional-dependencies"].values(),
        *PROJECT["dependency-groups"].values(),
    ]
    declared = {_name(item) for group in groups for item in group} - {"scion-sdk"}
    carried = {_name(item) for item in metadata.requires("scion-sdk") or []}
    assert declared == {"trafilatura"}
    assert not declared & carried


@pytest.mark.spec("CONN-WEBARCHIVER-WEB-SOURCE-R011")
def test_the_install_requests_the_extras_the_code_imports() -> None:
    runtime = [d for d in PROJECT["project"]["dependencies"] if "scion-sdk" in d]
    assert len(runtime) == 1
    extras = set(re.findall(r"[a-z-]+", runtime[0].partition("[")[2].partition("]")[0]))
    carried = {
        (_name(item), extra)
        for item in metadata.requires("scion-sdk") or []
        for extra in re.findall(r"extra == ['\"]([a-z-]+)", item)
    }
    for package in ("playwright", "lxml", "fastmcp"):
        assert any((package, extra) in carried for extra in extras), package
