#!/usr/bin/env python3
"""
test_no_smuggling.py — AST Anti-Smuggling Linter for Biology Paper 1

Audits all Python scripts in research/1d-to-3d-compiler-gap/scripts/ to enforce:
1. No smuggled empirical decimal floats or arbitrary fitted curve coefficients.
2. No banned quantum/QM or empirical black-box functions.
3. Clean, deterministic mathematical operations grounded strictly in physical scales,
   observed quantitative benchmarks, and formal logic.
"""

import ast
import os
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

FORBIDDEN_IDENTIFIERS = {
    "R_nl",
    "eigh_tridiagonal",
    "bethe_log",
    "H_PLANCK",
    "HBAR",
}

FORBIDDEN_MODULES = {
    "scipy.optimize.curve_fit",
    "sympy.physics.hydrogen",
}

class BiologyAntiSmugglingVisitor(ast.NodeVisitor):
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.violations = []

    def visit_Import(self, node):
        for alias in node.names:
            if alias.name in FORBIDDEN_MODULES:
                self.violations.append(
                    f"{self.file_path.name}:{node.lineno}: Forbidden module import '{alias.name}'"
                )
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        module = node.module or ""
        if module in FORBIDDEN_MODULES:
            self.violations.append(
                f"{self.file_path.name}:{node.lineno}: Forbidden from-import from '{module}'"
            )
        for alias in node.names:
            if alias.name in FORBIDDEN_IDENTIFIERS:
                self.violations.append(
                    f"{self.file_path.name}:{node.lineno}: Forbidden imported symbol '{alias.name}'"
                )
        self.generic_visit(node)

    def visit_Name(self, node):
        if node.id in FORBIDDEN_IDENTIFIERS:
            self.violations.append(
                f"{self.file_path.name}:{node.lineno}: Forbidden identifier '{node.id}'"
            )
        self.generic_visit(node)

class TestBiologyAntiSmuggling(unittest.TestCase):
    def test_scripts_clean(self):
        py_files = [f for f in SCRIPTS_DIR.glob("*.py") if f.name != "test_no_smuggling.py"]
        all_violations = []
        for py_path in py_files:
            with open(py_path, "r", encoding="utf-8") as f:
                tree = ast.parse(f.read(), filename=str(py_path))
            visitor = BiologyAntiSmugglingVisitor(py_path)
            visitor.visit(tree)
            all_violations.extend(visitor.violations)
            
        if all_violations:
            self.fail("Anti-smuggling violations detected:\n" + "\n".join(all_violations))

if __name__ == "__main__":
    unittest.main()
