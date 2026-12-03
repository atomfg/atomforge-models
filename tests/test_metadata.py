from pathlib import Path
import tomllib


PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"
README = Path(__file__).resolve().parents[1] / "README.md"

MATBENCH_PLUGINS = {
    "atomforge-chgnet",
    "atomforge-dpa",
    "atomforge-fairchem",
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

# Plugins in `all` whose models are not on Matbench Discovery.
OTHER_PLUGINS = {
    "atomforge-aimnet2",
}


def test_matbench_extra_lists_supported_plugins():
    pyproject = tomllib.loads(PYPROJECT.read_text())

    matbench = set(pyproject["project"]["optional-dependencies"]["matbench"])

    assert matbench == MATBENCH_PLUGINS


def test_all_extra_is_matbench_plus_other_plugins():
    pyproject = tomllib.loads(PYPROJECT.read_text())
    extras = pyproject["project"]["optional-dependencies"]

    assert set(extras["all"]) == set(extras["matbench"]) | OTHER_PLUGINS


def test_readme_checklist_mentions_supported_plugins():
    readme = README.read_text()

    for package_name in sorted(MATBENCH_PLUGINS):
        assert f"`{package_name}`" in readme
