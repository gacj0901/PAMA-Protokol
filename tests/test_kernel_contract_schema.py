from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "kernel-contract-declaration.schema.json"


def load_validator() -> Draft202012Validator:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def valid_partial_declaration() -> dict:
    return {
        "schema_version": "prama.kernel-declaration.v1",
        "kernel_contract_epoch": "prama.kernel-contract.2026-07-26",
        "software_version": "0.3.0",
        "capability_level": "capacity_partial",
        "kernel_executed": True,
        "memory": {
            "realized_class": "K1",
            "order": 1,
            "exact_for_realized_class": True,
            "exact_for_K_infinity": False,
            "rates": [1.0 / 336.0],
            "weights": [1.0],
            "approximation": None,
        },
        "inputs": {
            "omega": {"status": "observed", "referent": "domain observation"},
            "expected": {"status": "observed", "referent": "causal expectation"},
            "u_lambda": {"status": "not_applicable", "referent": None},
            "sigma_op": {"status": "unavailable", "referent": None},
        },
        "parameters": {
            "tau_memory": {
                "value": 336.0,
                "unit_or_bin_scale": "hour",
                "status": "instrument_choice",
                "derivation_reference": "SPECIFICATION_V0_3_0.md",
                "calibration_partition": None,
                "state_coupled": False,
            }
        },
        "observers": {
            "instantiation": "absent",
            "accumulation": "implemented",
            "resolution": "absent",
        },
        "regime": {
            "primary_codomain": "partial_coordinates",
            "gamma_version": None,
            "phase_emitted": False,
            "phase_zero_tolerance": None,
            "phase_unwrap_rule": None,
        },
        "observation_interface": {
            "identifier": "example.trajectory-interface.v1",
            "status": "conformant",
            "unit_invariance_passed": True,
            "causal_estimator": "backward_difference",
        },
        "substitutions": [
            {
                "substitution_id": "sub-k1-for-kinfinity",
                "normative_object": "K_infinity memory",
                "realized_object": "K1 exponential memory",
                "reason": "finite-state streaming realization",
                "property_preserved": "causal fading memory",
                "property_lost": "exact long-memory kernel",
                "scope": "memory",
                "claim_effect": "no exact K_infinity claim",
            }
        ],
        "claim_boundary": {
            "complete_viability_regime_claimed": False,
            "scalar_projection_used": True,
            "empirical_value_claimed": False,
        },
    }


def test_schema_is_valid_and_accepts_partial_k1_declaration() -> None:
    load_validator().validate(valid_partial_declaration())


def test_partial_kernel_cannot_claim_complete_viability_regime() -> None:
    declaration = valid_partial_declaration()
    declaration["claim_boundary"]["complete_viability_regime_claimed"] = True

    with pytest.raises(ValidationError):
        load_validator().validate(declaration)


def test_complete_regime_requires_all_observers_and_phase() -> None:
    declaration = valid_partial_declaration()
    declaration["capability_level"] = "regime_complete"

    with pytest.raises(ValidationError):
        load_validator().validate(declaration)

    declaration["observers"] = {
        "instantiation": "implemented",
        "accumulation": "implemented",
        "resolution": "implemented",
    }
    declaration["regime"] = {
        "primary_codomain": "simplex_delta2",
        "gamma_version": "gamma.example.v1",
        "phase_emitted": True,
        "phase_zero_tolerance": 1e-12,
        "phase_unwrap_rule": "causal_shortest_arc",
    }
    load_validator().validate(declaration)


def test_nonconformant_interface_must_fail_before_kernel_execution() -> None:
    declaration = valid_partial_declaration()
    declaration["observation_interface"]["status"] = "nonconformant"
    declaration["observation_interface"]["unit_invariance_passed"] = False

    with pytest.raises(ValidationError):
        load_validator().validate(declaration)

    declaration["kernel_executed"] = False
    load_validator().validate(declaration)


def test_finite_streaming_realization_cannot_claim_exact_k_infinity() -> None:
    declaration = copy.deepcopy(valid_partial_declaration())
    declaration["memory"]["exact_for_K_infinity"] = True

    with pytest.raises(ValidationError):
        load_validator().validate(declaration)
