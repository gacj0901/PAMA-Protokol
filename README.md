# PRAMA Protokol

<p align="center">
     <img src="assets/pp-logo.png" alt="Texto alternativo" width="600">
</p>

**A route-safe diagnostic contract: causal trajectory kernels when memory is
required, direct projection when the feasible boundary is determined.**

G.A.C.J. — ORCID: [0009-0009-5649-1359](https://orcid.org/0009-0009-5649-1359)

> **Denomination.** The protocol is always referred to as **PRAMA Protokol**
> in full; the admissible short form is *the Protokol*.

## Repository boundary

This repository is the complete authority for the software contracts it ships.
The corrected architecture is [`SPECIFICATION.md`](SPECIFICATION.md).
The certified `0.3.0` executable remains bound to the byte-preserved
[`SPECIFICATION_V0_3_0.md`](SPECIFICATION_V0_3_0.md). No external repository is
required to interpret, install, test or certify either contract.

Dependency direction is deliberately one-way:

```text
domain implementation ──pins/imports──> PRAMA Protokol
PRAMA Protokol          ──imports─────> no domain implementation
```

Consumer projects own their adapters, data, outcome definitions,
preregistrations and empirical conclusions. They may reference a released
Protokol version. This repository does not reference or summarize individual
consumer projects and does not absorb their development history.

## What the certified implementation does

Version `0.3.0` maps a dimensionless observable stream and its strictly causal
expectation onto a causal accumulation/capacity trajectory:

```text
       Observation Interface                         fixed kernel
raw data ───────────────────> Ω=(ω,ω̂,uλ,σ_op) ─────────────> Γv3
       owned by the consumer                          owned here
```

The projection accumulates discrepancy in `Ξ`, integrates excess debt in `A`,
updates bounded capacity `λ`, derives the threshold `Θ(λ)`, and emits the
historical balance coordinate `M = Θ − Ξ` with causal trend `G`. A declared
non-negative input `uλ` can support capacity without erasing debt or memory.

Under the corrected contract, this is a `K1` partial regime observer. It does
not instrument independent instantiation and resolution, does not emit a
complete regime in `Δ²`, and does not identify `M` as a viability margin
without an additional domain theorem.

The kernel contains no topology, mechanism, domain name, dataset or outcome.
It is a measurement transform, not a phenomenon model.

## Corrected analysis routes

The corrected epoch classifies each evaluated object before execution:

| Route | Required interface | Primary result | Trajectory kernel |
|---|---|---|---:|
| `trajectory` | conforming Observation Interface \(O_D\) | retained state, partial coordinates or regime | admissible |
| `determined` | complete direct Projection Interface \(P_D\) | invariant diagnostic, witness and certificate | prohibited |

The routes are exclusive per artifact, not per physical system. A time series
of directly derived margins may later become input to a separate trajectory
study, but the instantaneous projection remains an independent result.

See [`DOMAIN_ROUTING.md`](DOMAIN_ROUTING.md) for the decision guide and
[`schemas/analysis-route-declaration.schema.json`](schemas/analysis-route-declaration.schema.json)
for the executable envelope.

## Implementations

This monorepository contains two implementations of the same contract:

```text
PRAMA-Protokol-py/   Python executable reference, v3 compliance and explicit legacy surface
PRAMA-Protokol-rs/   Rust batch/streaming core and CLI
```

Python golden vectors pin exact arithmetic. Rust is cross-certified against
the Python reference to machine precision, with identical discrete outputs.
See [`PRAMA-Protokol-py/EQUIVALENCE.md`](PRAMA-Protokol-py/EQUIVALENCE.md) and
[`PRAMA-Protokol-rs/EQUIVALENCE-RS.md`](PRAMA-Protokol-rs/EQUIVALENCE-RS.md).

## Status

**Version `0.3.0`: causal batch/streaming `K1` accumulation/capacity kernel,
fail-closed activation, periodic ring resummation and numerical ledgers
implemented and jointly certified under its archived contract.**

**Corrected contract epoch `prama.kernel-contract.2026-07-26`: specified but
not yet implemented or certified.**

Certification establishes that the included implementations execute the same
contract. It does not establish predictive value, operational usefulness or
empirical superiority in any domain. Such claims require independent,
prospective evidence produced by a consumer.

The append-only implementation incident record is
[`ANOMALIES.md`](ANOMALIES.md).

Future artifacts targeting the corrected epoch are first governed by
[`schemas/analysis-route-declaration.schema.json`](schemas/analysis-route-declaration.schema.json).
Trajectory payloads additionally use
[`schemas/kernel-contract-declaration.schema.json`](schemas/kernel-contract-declaration.schema.json).

The certified release record is
[`RELEASE_V0_3_0.md`](RELEASE_V0_3_0.md).

## Quick verification

Python:

```bash
cd PRAMA-Protokol-py
python -m pip install -e .
python -m pytest -q
```

Rust:

```bash
cd PRAMA-Protokol-rs
cargo test
```

Cross-language equivalence:

The sealed `0.3.0` record is
[`results/v0_3_0_numeric_recertification.json`](results/v0_3_0_numeric_recertification.json).
Its specification hash resolves to `SPECIFICATION_V0_3_0.md`; do not overwrite
that historical artifact from a later contract epoch.

Corrected-contract schema:

```bash
python -m pip install -r tests/requirements-kernel-contract.txt
python -m pytest tests/test_kernel_contract_schema.py tests/test_analysis_route_schema.py -q
python scripts/validate_analysis_route.py path/to/artifact.json
```

## Consumer contract

A corrected-epoch consumer first declares either `trajectory` or `determined`.
It must not submit both payloads or pool their outputs as one diagnostic. The
route declaration records the evaluated object, emission time, classification
basis, justification and claim boundary.

A `0.3.0` consumer supplies:

1. normalized dimensionless observations `omega`;
2. a strictly causal expectation `expected`;
3. a declared non-negative capacity input `u_lambda` when that branch has a
   principled referent; and
4. an independently defined operational-state mask `sigma_op` when it has a
   principled referent.

The `0.3.0` API still accepts historical numeric defaults. Under the corrected
contract, `observed`, `not_applicable` and `unavailable` are distinct statuses:
missing referents are not coerced to zero or false, and dependent branches do
not execute.

Leading expectation warm-up rows are excluded. Missing values after state
emission begins fail closed and never simulate relaxation.

Before interpreting outputs, the consumer must establish its observation
contract and run the applicable compliance checks. Kernel parameters and gate
thresholds are frozen before evaluation outcomes. Negative or invalid results
remain with the consumer and never trigger retrospective kernel tuning.

## Claim boundary

PRAMA Protokol does not, by itself:

- forecast an event;
- attribute a cause;
- estimate a probability or time to failure;
- define an operational intervention;
- validate an Observation Interface;
- turn implementation equivalence into empirical evidence;
- turn a retained discrepancy or balance coordinate into complete viability;
- represent a general `K∞` memory exactly with finite streaming state;
- turn a direct determined projection into a trajectory-kernel result.

Those statements are part of the normative contract, not disclaimers added
after evaluation.

## License

Released under the GNU Affero General Public License v3.0
(`AGPL-3.0-only`).
