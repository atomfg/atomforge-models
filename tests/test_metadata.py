import tomllib
from pathlib import Path

from packaging.requirements import Requirement


PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"
README = Path(__file__).resolve().parents[1] / "README.md"

MATBENCH_PLUGINS = {
    "atomforge-chgnet",
    "atomforge-dpa",
    "atomforge-grace",
    "atomforge-m3gnet",
    "atomforge-mace",
    "atomforge-mattersim",
    "atomforge-nequip",
    "atomforge-orb",
    "atomforge-sevennet",
    "atomforge-tace",
    "atomforge-upet",
}

# Plugins that are not on PyPI yet, so no extra can name them: fairchem's
# runtime tests cannot run without access to its gated checkpoints.
UNRELEASED_PLUGINS = {
    "atomforge-fairchem",
}

# Plugins in `all` whose models are not on Matbench Discovery.
OTHER_PLUGINS = {
    "atomforge-aimnet2",
}


def extra(name: str) -> list[Requirement]:
    pyproject = tomllib.loads(PYPROJECT.read_text())
    return [Requirement(r) for r in pyproject["project"]["optional-dependencies"][name]]


def test_matbench_extra_lists_supported_plugins():
    assert {r.name for r in extra("matbench")} == MATBENCH_PLUGINS


def test_all_extra_is_matbench_plus_other_plugins():
    names = {r.name for r in extra("all")}
    assert names == {r.name for r in extra("matbench")} | OTHER_PLUGINS


def test_no_extra_names_an_unreleased_plugin():
    for name in ("matbench", "all"):
        assert not {r.name for r in extra(name)} & UNRELEASED_PLUGINS


def test_every_plugin_is_bounded_to_its_minor_version():
    # A plugin's next minor version may break its specs; the meta-package
    # moves to it in a release of its own.
    for name in ("matbench", "all"):
        for requirement in extra(name):
            assert str(requirement.specifier) in ("<0.2,>=0.1", ">=0.1,<0.2")


def test_readme_checklist_mentions_supported_plugins():
    readme = README.read_text()

    for package_name in sorted(MATBENCH_PLUGINS | UNRELEASED_PLUGINS):
        assert f"`{package_name}`" in readme
