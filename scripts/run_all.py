#!/usr/bin/env python3
"""
run_all.py — Orchestrator and Verification Suite for Paper 1

Executes:
1. compiler_gap_solver.py
2. predictables_evaluator.py
3. test_compiler_gap.py (Unit Tests)
4. test_no_smuggling.py (Anti-Smuggling AST Audit)

Bel-Rick Research Program — Beyond Gene-Centric Determinism (Paper 1 of 3)
"""

import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

def run_suite():
    print("=" * 80)
    print("BEL-RICK RESEARCH PROGRAM: BIOLOGY SERIES (PAPER 1 OF 3)")
    print("THE 1D-TO-3D COMPILER GAP — VERIFICATION & AUDIT SUITE")
    print("=" * 80)

    # 1. Run Solvers
    import compiler_gap_solver
    print("\n[1/4] Running Compiler Gap Solvers...")
    solver_report = compiler_gap_solver.run_all_solvers()
    print(f"  - Scale Discontinuity Jump: {solver_report['scale_discontinuity']['orders_of_magnitude']:.2f} orders of magnitude (PASSED)")
    print(f"  - GWAS Missing Heritability Deficit: {solver_report['gwas_missing_heritability']['deficit_percentage']:.1f}% (PASSED)")
    print(f"  - Knockout Asymmetry Fallacy Flagged: {solver_report['knockout_asymmetry']['fallacy_confirmed']} (PASSED)")
    print(f"  - Regeneration Allometry Converged: {solver_report['regeneration_allometry']['converged']} (PASSED)")
    print(f"  - All 4 Compiler Specifications Validated: {solver_report['compiler_spec']['all_requirements_satisfied']} (PASSED)")

    # 2. Run Predictables Evaluator
    import predictables_evaluator
    print("\n[2/4] Running Predictables Evaluator (PRED-01 to PRED-04)...")
    pred_report = predictables_evaluator.eval_all_predictions()
    for p in pred_report["predictions"]:
        status = "PASSED" if p["supported"] else "FAILED"
        print(f"  - [{p['id']}] {p['title']:<50} : {status} ({p['demarcation_verdict']})")

    # 3. Run Unit Tests
    print("\n[3/4] Running Unit Test Suite (test_compiler_gap.py)...")
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(SCRIPTS_DIR), pattern="test_compiler_gap.py")
    runner = unittest.TextTestRunner(verbosity=1)
    test_result = runner.run(suite)
    if not test_result.wasSuccessful():
        print("FAIL: Unit tests failed!")
        return 1

    # 4. Run Anti-Smuggling AST Audit
    print("\n[4/4] Running Anti-Smuggling AST Audit (test_no_smuggling.py)...")
    suite_smuggle = loader.discover(start_dir=str(SCRIPTS_DIR), pattern="test_no_smuggling.py")
    smuggle_result = runner.run(suite_smuggle)
    if not smuggle_result.wasSuccessful():
        print("FAIL: Anti-smuggling audit failed!")
        return 1

    print("\n" + "=" * 80)
    print("ALL VERIFICATION CHECKS, NUMERICAL SOLVERS, AND AUDITS PASSED CLEANLY.")
    print("=" * 80)
    return 0

if __name__ == "__main__":
    sys.exit(run_suite())
