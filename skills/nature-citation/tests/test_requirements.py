"""The script's third-party dependency is declared, documented and named when it is missing.

nature_citation.py reads PubMed's XML with defusedxml. A computer that has only the standard
library must learn that from the skill, not from a bare ModuleNotFoundError.
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
SCRIPT = SKILL / "scripts" / "nature_citation.py"


def third_party_modules(path: Path) -> set[str]:
    """Top-level names of the modules a script imports from outside the standard library."""
    modules: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            modules |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            modules.add(node.module.split(".")[0])
    return {name for name in modules if name not in sys.stdlib_module_names}


def declared_packages() -> set[str]:
    names = set()
    for line in (SKILL / "requirements.txt").read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            names.add(re.split(r"[<>=!~;\[ ]", line, maxsplit=1)[0].lower().replace("-", "_"))
    return names


def test_the_script_uses_a_module_from_outside_the_standard_library():
    assert third_party_modules(SCRIPT) == {"defusedxml"}


def test_requirements_name_every_third_party_module_of_the_script():
    assert {name.lower() for name in third_party_modules(SCRIPT)} <= declared_packages()


def test_the_script_usage_reference_names_the_requirement():
    usage = (SKILL / "references" / "script-usage.md").read_text(encoding="utf-8")
    assert "requirements.txt" in usage
    assert "defusedxml" in usage


def test_a_missing_package_is_named_with_the_way_to_install_it():
    # None in sys.modules makes the import fail the way an absent package does.
    code = (
        "import runpy, sys\n"
        "sys.modules['defusedxml'] = None\n"
        f"sys.argv = [{str(SCRIPT)!r}, '--help']\n"
        f"runpy.run_path({str(SCRIPT)!r}, run_name='__main__')\n"
    )
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8")
    assert result.returncode != 0
    assert "defusedxml" in result.stderr
    assert "requirements.txt" in result.stderr
    assert "Traceback" not in result.stderr
    # The command installs into the Python that ran the script, from the skill's own file.
    assert sys.executable in result.stderr
    assert str(SKILL / "requirements.txt") in result.stderr


def test_importing_the_script_without_the_package_raises_an_import_error():
    # A test runner must see an import error, not a process that exits under it.
    code = (
        "import importlib.util, sys\n"
        "sys.modules['defusedxml'] = None\n"
        f"spec = importlib.util.spec_from_file_location('citation', {str(SCRIPT)!r})\n"
        "module = importlib.util.module_from_spec(spec)\n"
        "try:\n"
        "    spec.loader.exec_module(module)\n"
        "except ModuleNotFoundError as error:\n"
        "    print('IMPORT ERROR:', error)\n"
    )
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 0, result.stderr
    assert "IMPORT ERROR:" in result.stdout
    assert "requirements.txt" in result.stdout
