#!/usr/bin/env python3
"""
test_compiler_gap.py — Unit Tests for 1D-to-3D Compiler Gap Solvers & Predictions

Validates all theoretical calculations, boundary checks, and prediction evaluators
for Paper 1 of the Beyond Gene-Centric Determinism Series.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from compiler_gap_solver import (
    eval_scale_discontinuity,
    eval_gwas_missing_heritability,
    eval_knockout_asymmetry,
    eval_regeneration_allometry,
    eval_compiler_spec,
    eval_variance_vs_geometry,
    eval_diffusion_limits,
    run_all_solvers
)
from predictables_evaluator import (
    eval_pred_01_resculpting,
    eval_pred_02_proteomic_equivalence,
    eval_pred_03_isotropic_bootstrapping,
    eval_pred_04_compiler_override,
    eval_all_predictions
)

class TestCompilerGapSolvers(unittest.TestCase):
    def test_scale_discontinuity(self):
        # 4 nm protein to 10 cm limb -> 7.4 orders of magnitude
        res = eval_scale_discontinuity(4.0e-9, 0.1)
        self.assertAlmostEqual(res["orders_of_magnitude"], 7.39794, places=4)
        self.assertTrue(res["is_scale_discontinuous"])
        
        # Test boundary values
        res_micro = eval_scale_discontinuity(1.0e-9, 1.0e-3)
        self.assertAlmostEqual(res_micro["orders_of_magnitude"], 6.0, places=4)
        self.assertTrue(res_micro["is_scale_discontinuous"])
        
        # Invalid dimensions
        with self.assertRaises(ValueError):
            eval_scale_discontinuity(-1.0, 1.0)

    def test_gwas_missing_heritability(self):
        # Stature: twin h2 = 0.80, GWAS SNP h2 = 0.16 -> 80% deficit
        res = eval_gwas_missing_heritability(0.80, 0.16)
        self.assertAlmostEqual(res["missing_variance"], 0.64, places=4)
        self.assertAlmostEqual(res["deficit_percentage"], 80.0, places=4)
        self.assertTrue(res["is_deficit_substantial"])
        
        # Extreme cases
        with self.assertRaises(ValueError):
            eval_gwas_missing_heritability(0.50, 0.60) # SNP > Twin

    def test_knockout_asymmetry(self):
        res = eval_knockout_asymmetry(p_necessary=True, contains_3d_blueprint=False)
        self.assertTrue(res["fallacy_confirmed"])
        
        # If someone falsely claims component stores 3D geometry
        res2 = eval_knockout_asymmetry(p_necessary=True, contains_3d_blueprint=True)
        self.assertFalse(res2["fallacy_confirmed"])

    def test_regeneration_allometry(self):
        # Blastema grows towards target L_target = 0.10 m
        res = eval_regeneration_allometry(l_initial=0.01, l_target=0.10, k_growth=0.8, t_steps=100, dt=0.1)
        self.assertTrue(res["converged"])
        self.assertLess(res["final_error"], 0.001)

    def test_compiler_spec(self):
        res = eval_compiler_spec()
        self.assertTrue(res["all_requirements_satisfied"])
        self.assertEqual(len(res["specifications"]), 4)

    def test_variance_vs_geometry(self):
        # Even with R2 = 0.999 statistical correlation, spatial degrees of freedom must be 0
        res = eval_variance_vs_geometry(r_squared_fit=0.999)
        self.assertEqual(res["spatial_coordinates_in_regression"], 0)
        self.assertFalse(res["metric_tensor_specified"])
        self.assertTrue(res["variance_laundering_flagged"])

    def test_diffusion_limits(self):
        # 10 cm limb: diffusion requires > 10^8 seconds, whereas field operates in microseconds
        res = eval_diffusion_limits(l_tissue=0.10, d_coeff=1.0e-11)
        self.assertTrue(res["diffusion_incapable_macro_scaling"])
        self.assertGreater(res["tau_diffusion_sec"], 1e8)
        self.assertLess(res["t_field_sec"], 1e-4)

    def test_run_all_solvers(self):
        report = run_all_solvers()
        self.assertIn("scale_discontinuity", report)
        self.assertIn("gwas_missing_heritability", report)
        self.assertIn("knockout_asymmetry", report)
        self.assertIn("regeneration_allometry", report)
        self.assertIn("compiler_spec", report)
        self.assertIn("variance_vs_geometry", report)
        self.assertIn("diffusion_limits", report)

class TestPredictablesEvaluator(unittest.TestCase):
    def test_pred_01_resculpting(self):
        # Supported: 0 mutations, stable shift across 3 cycles
        res_pass = eval_pred_01_resculpting(dna_mutation_rate=0.0, morphology_shift_stable=True, trans_regenerative_cycles=3)
        self.assertTrue(res_pass["supported"])
        self.assertFalse(res_pass["falsified"])
        self.assertEqual(res_pass["demarcation_verdict"], "CONFIRMED_NON_GENOMIC_TARGET")
        
        # Falsified: Reverts upon regeneration
        res_fail = eval_pred_01_resculpting(dna_mutation_rate=0.0, morphology_shift_stable=False, trans_regenerative_cycles=3)
        self.assertFalse(res_fail["supported"])
        self.assertTrue(res_fail["falsified"])

    def test_pred_02_proteomic_equivalence(self):
        # Supported: Overlapping structural proteome, divergent field gradients
        res_pass = eval_pred_02_proteomic_equivalence(total_proteins=10000, divergent_structural_proteins=10, field_gradient_divergence=0.8)
        self.assertTrue(res_pass["supported"])
        self.assertFalse(res_pass["falsified"])
        
        # Falsified: 10% of structural proteins are unique to each morph
        res_fail = eval_pred_02_proteomic_equivalence(total_proteins=10000, divergent_structural_proteins=1000, field_gradient_divergence=0.8)
        self.assertFalse(res_fail["supported"])
        self.assertTrue(res_fail["falsified"])

    def test_pred_03_isotropic_bootstrapping(self):
        # Supported: Isotropic vesicle fails to spontaneously form bilateral embryo
        res_pass = eval_pred_03_isotropic_bootstrapping(initial_polar_symmetry=False, exogenous_fields_applied=False, bilateral_embryogenesis_achieved=False)
        self.assertTrue(res_pass["supported"])
        self.assertFalse(res_pass["falsified"])
        
        # Falsified: Isotropic vesicle spontaneously breaks symmetry and forms bilateral embryo
        res_fail = eval_pred_03_isotropic_bootstrapping(initial_polar_symmetry=False, exogenous_fields_applied=False, bilateral_embryogenesis_achieved=True)
        self.assertFalse(res_fail["supported"])
        self.assertTrue(res_fail["falsified"])

    def test_pred_04_compiler_override(self):
        # Supported: Exogenous boundary field rescues knockout macro-morphology
        res_pass = eval_pred_04_compiler_override(regulatory_gene_knockout=True, exogenous_boundary_imposed=True, macro_morphology_rescued=True)
        self.assertTrue(res_pass["supported"])
        self.assertFalse(res_pass["falsified"])
        
        # Falsified: Boundary cannot rescue morphology
        res_fail = eval_pred_04_compiler_override(regulatory_gene_knockout=True, exogenous_boundary_imposed=True, macro_morphology_rescued=False)
        self.assertFalse(res_fail["supported"])
        self.assertTrue(res_fail["falsified"])

    def test_eval_all_predictions(self):
        res = eval_all_predictions()
        self.assertTrue(res["all_supported"])
        self.assertTrue(res["none_falsified"])

if __name__ == "__main__":
    unittest.main()
