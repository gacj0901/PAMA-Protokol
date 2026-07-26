# PRAMA Protokol — Corrected Kernel Architecture Contract

**Contract epoch:** `prama.kernel-contract.2026-07-26`
**Status:** normative architecture; executable conformance pending.
**Certified implementation:** version `0.3.0` remains governed by
[`SPECIFICATION_V0_3_0.md`](SPECIFICATION_V0_3_0.md).

This contract corrects the semantic boundary of the kernel without rewriting
the historical meaning or numerical certification of version `0.3.0`. A future
implementation claiming conformance to this epoch requires a new software
version, new schemas, new golden vectors and joint Python/Rust certification.

## 1. Scope and dependency boundary

PRAMA Protokol defines a causal streaming kernel for domains whose observable
trajectory has passed a declared Observation Interface \(O_D\). The kernel
does not ingest raw records, construct outcomes, infer topology, choose a
domain model or contain operator policy.

Dependency remains one-way:

```text
trajectory-domain implementation ──supplies O_D──> PRAMA kernel
PRAMA kernel                    ──imports───────> no domain implementation
```

Domain blindness is conditional, not nominal: two domains may call the same
kernel only after demonstrating that their Observation Interfaces specialize
the same normalized discrepancy definition.

A domain with a completely determined feasible set need not pass through this
trajectory kernel. If projection or optimization derives the relevant margin
directly, inserting an accumulator is an instrument mismatch. Section 11
defines this bypass explicitly.

## 2. Capability levels and claim levels

Kernel capabilities are cumulative and must be declared:

| Capability | Required referents | Admissible output claim |
|---|---|---|
| `memory_only` | normalized discrepancy | retained discrepancy state |
| `capacity_partial` | memory plus principled capacity/support semantics | partial capacity coordinates |
| `regime_complete` | independent instantiation, accumulation and resolution observers | regime in \(\Delta^2\) |

An implementation that instruments only accumulated discrepancy is a
`partial_regime_observer`. It must not describe its output as a measure of
viability, a complete regime, a phase portrait or the full three-vertex
process.

Version `0.3.0` is a certified `K1` accumulation/capacity realization. It does
not instrument independent observers of instantiation and resolution and is
therefore not `regime_complete` under this contract epoch.

## 3. Memory stratum

### 3.1 \(K_1\)

For a piecewise-constant normalized discrepancy \(\delta_k\) over a bin of
width \(h\), the exact one-exponential update is:

\[
x_{k+1}
=
e^{-a h}x_k
+
\left(1-e^{-a h}\right)\delta_k,
\qquad a>0.
\]

This update has constant state size and \(O(1)\) work per emitted row.

### 3.2 \(K_m\)

A finite sum of exponentials has states:

\[
x_{j,k+1}
=
e^{-a_jh}x_{j,k}
+
\left(1-e^{-a_jh}\right)\delta_k,
\qquad j=1,\ldots,m,
\]

\[
\Xi_k=\sum_{j=1}^{m}q_jx_{j,k}.
\]

For a completely monotone target kernel, the approximation contract requires
\(a_j>0\) and \(q_j\geq0\). Per-row work and state storage are \(O(m)\). They
are constant in stream length only when \(m\) is frozen.

### 3.3 \(K_\infty\)

A general infinite-memory kernel does not admit an exact finite-dimensional
streaming realization. No implementation may claim exact \(K_\infty\)
execution from a finite state vector.

An approximation by \(K_m\) must report:

- target kernel and parameterization;
- expansion order \(m\);
- every \(a_j\) and \(q_j\);
- approximation horizon;
- error norm;
- certified or measured approximation bound;
- coefficient-fitting procedure and partition;
- tail treatment beyond the declared horizon.

The memory class is an artifact field. It must not be inferred from source
code, parameter names or implementation language.

## 4. Parameter status

Temporal and smoothing quantities such as `tau_memory`, exponential rates,
mixture weights and `g_smooth` are instrument parameters until a theorem
establishes a stronger status.

Every parameter records:

```text
value
unit_or_bin_scale
status: instrument_choice | calibrated | structurally_derived
derivation_reference: null | identifier
calibration_partition: null | identifier
state_coupled: false
```

While the required structural result remains unavailable:

- no invariance to these parameters is claimed;
- no state-dependent \(\alpha(x)\), memory time or smoothing width is
  introduced;
- fixed parameters are frozen before evaluation outcomes;
- sensitivity belongs to the consumer protocol, not to hidden kernel logic.

## 5. Input contract

The abstract input is:

\[
\Omega_k =
(\omega_k,\widehat\omega_k,u_{\lambda,k},\sigma_{\mathrm{op},k}),
\]

but not every component has a principled referent in every domain.

`omega` and `expected` are required for `memory_only`. Each conditional field
uses an explicit status:

```text
status: observed | not_applicable | unavailable
value: number | boolean | null
```

The statuses have different semantics:

- `observed`: the value has a declared external referent;
- `not_applicable`: the concept has no principled meaning in this domain;
- `unavailable`: the concept is meaningful but not observed.

`not_applicable` and `unavailable` are never converted to numeric zero or
Boolean false. A literal zero is admissible only as an observed or
contractually stipulated zero with a documented referent.

Consequences:

- without principled `u_lambda`, the capacity-dependent branch is not
  evaluated;
- without principled `sigma_op`, operationally conditioned classifications
  are not evaluated;
- a required-but-unavailable field fails closed before state mutation;
- output records retain the input status rather than only the coerced value.

The version `0.3.0` defaults (`u_lambda=0` and
`sigma_op=(omega>0)`) remain historical compatibility substitutions. They are
not conforming defaults under this epoch.

## 6. Observation Interface \(O_D\)

### 6.1 Common definition

For every trajectory domain claiming kernel conformance, \(O_D\) must be shown
as a specialization of the same abstract relation:

\[
O_D:
(y_{0:k},\mathcal I_D)
\longmapsto
(\omega_k,\widehat\omega_k,\text{input statuses}),
\]

where \(y_{0:k}\) contains only information causally available at emission and
\(\mathcal I_D\) is the frozen domain observation contract.

Signature equality is insufficient. The consumer must exhibit:

1. the common quantity being observed;
2. the domain specialization;
3. units and normalization;
4. causal expectation construction;
5. estimator and missingness semantics;
6. conformance tests on the real stream.

### 6.2 Normalization before discrepancy

Raw quantities are first mapped to a declared common dimensionless scale:

\[
\widetilde y_k=N_D(y_k;s_D).
\]

Only after normalization may the operational discrepancy be formed, for
example:

\[
\delta_k
=
\frac{
|\omega_k-\widehat\omega_k|
}{
|\widehat\omega_k|+\varepsilon_\delta
},
\]

where \(\varepsilon_\delta\) is dimensionless and frozen. An additive constant
in raw units is nonconforming.

The mandatory metamorphic test transforms the same stream between equivalent
unit systems and verifies that normalized discrepancy, retained state and
regime outputs remain invariant within the declared numerical tolerance.

### 6.3 Estimator declaration

Any derivative, trend or smoothed quantity belongs to \(O_D\), not implicitly
to the domain narrative. The artifact records:

- causal estimator name and version;
- exact discrete formula;
- smoothing kernel and width;
- warm-up rule;
- timestamp alignment;
- batch/streaming equivalence rule;
- missingness and interval semantics.

A batch reference must reproduce the streaming estimator. A centered or
future-looking gradient cannot certify a backward causal difference.

### 6.4 Interface failure

Observation conformance is asymmetric:

```text
observation_interface_status: nonconformant
kernel_executed: false
diagnosis_emitted: false
failure_owner: observation_interface
```

Failure on a real stream invalidates the study. It does not authorize changing
the kernel recurrence or filling missing referents with proxies.

## 7. Partial accumulation/capacity realization

This section defines the maximum interpretation available before all three
regime observers exist.

Given a conforming discrepancy and a declared finite memory class:

\[
\Xi_k=K_m[\delta]_{k}.
\]

If and only if capacity/support semantics are principled, a consumer may
instantiate a partial capacity recurrence such as:

\[
e_k=\max(\Xi_k-\Theta_k,0),
\]

\[
\mathcal A_{k+1}
=
\mathcal A_k+h e_k,
\]

\[
\lambda_{k+1}
=
\operatorname{clip}
\left(
\lambda_k
-\gamma_{\mathcal A}h\mathcal A_{k+1}
+h u_{\lambda,k}
\right),
\]

\[
\Theta_{k+1}=b_\Theta\lambda_{k+1}.
\]

Here:

- \(\gamma_{\mathcal A}\) is the erosion coupling;
- `erosion_coupling` is the normative field name;
- `kappa_v3` is retained only as the historical version `0.3.0` code alias;
- \(b_\Theta\) is an exogenous instrument parameter unless separately derived.

The coordinate

\[
B_k=\Theta_k-\Xi_k
\]

is a derived balance coordinate. It is not called `viability_margin` under
this epoch unless an independent domain theorem identifies it with a
domain-specific viability boundary.

A causal trend may be formed from an explicitly versioned trailing estimator,
but its existence does not complete the regime.

## 8. Complete regime codomain

### 8.1 Primary emission

A complete regime emits:

\[
p_k=
(p_{\mathrm{inst},k},p_{\mathrm{acc},k},p_{\mathrm{res},k})
\in\Delta^2,
\]

\[
p_j\geq0,
\qquad
p_{\mathrm{inst}}+p_{\mathrm{acc}}+p_{\mathrm{res}}=1.
\]

The three coordinates correspond to independently instrumented instantiation,
accumulation and resolution. The map

\[
\Gamma:
\text{conforming observer states}
\longrightarrow
\Delta^2
\]

must be declared and versioned. Merely possessing \((\Xi,\lambda)\) does not
derive \(\Gamma\).

`p` is the primary scientific output. Complex phase coordinates are derived.

### 8.2 Phase representation

Let:

\[
\zeta_3=e^{2\pi i/3},
\]

then:

\[
z_k
=
p_{\mathrm{inst},k}
+\zeta_3 p_{\mathrm{acc},k}
+\zeta_3^2 p_{\mathrm{res},k}.
\]

The cube root is written \(\zeta_3\), not \(\omega\), to avoid collision with
the observable input.

Derived outputs are:

\[
r_k=|z_k|,
\qquad
\varphi_k=\arg z_k,
\qquad
\dot\varphi_k=
\frac{\operatorname{unwrap}(\varphi_k-\varphi_{k-1})}{h}.
\]

If \(r_k\) is at or below a declared `phase_zero_tolerance`, phase is
indeterminate:

```text
phase_valid: false
phase_angle: null
phase_velocity: null
```

The unwrapping rule, branch convention, tolerance and warm-up are part of the
artifact.

### 8.3 Scalar projections

A consumer may project the regime to a scalar only by declaring:

- projection formula;
- purpose;
- monotonicity assumptions;
- information discarded;
- whether the projection is reversible on the evaluated subset.

The scalar is a consumer result, never a silent replacement for the kernel
codomain.

## 9. Evaluation of a complete regime

Regime-appropriate statistics include:

- residence time by simplex sector;
- transition counts and transition matrix;
- radial excursions;
- net winding or circulation;
- phase velocity;
- persistence of circulation sign;
- frequency and duration of phase-indeterminate passages.

Monotonic ranking or AUROC on a scalar axis is appropriate only when the
preregistered hypothesis is explicitly monotonic and the scalar projection is
declared.

A phase-randomized surrogate must state exactly what it preserves. A minimal
regime null preserves the observed radial sequence and destroys coherent
winding. Stronger nulls may also preserve the marginal distribution and
block-autocorrelation of angular increments. Independent uniform phase
replacement is not described as destroying only circulation because it
destroys broader temporal structure.

## 10. Notation registry

The following names are reserved:

| Concept | Mathematical symbol | Code field |
|---|---|---|
| observable input | \(\omega\) | `omega` |
| cube root of unity | \(\zeta_3\) | `zeta3` |
| conservation morphism | \(\kappa_{\mathrm{cons}}\) | `conservation_morphism` |
| accumulated-debt erosion coupling | \(\gamma_{\mathcal A}\) | `erosion_coupling` |
| capacity threshold | \(\Theta\) | `capacity_threshold` |
| regime phase | \(\varphi\) | `phase_angle` |

Historical field names remain readable only through explicitly versioned
compatibility surfaces.

## 11. Determined-domain bypass

If a domain supplies a complete state, constraints and feasible set, the
diagnostic is derived directly:

```text
observed/model state
    -> declared projection or feasibility problem
    -> domain margin and witness
```

No trajectory accumulator is inserted merely to satisfy kernel arity.

For such a domain:

\[
x^\star=\operatorname{Proj}_{\mathcal F}(x)
\]

or an equivalent optimization-defined functional may emit a signed obligation
margin. A true distance to the boundary additionally requires:

- perturbation variables;
- admissible perturbation set;
- metric or norm;
- boundary definition;
- optimization tolerance and certificate.

If a consumer later studies temporal persistence of the derived margin, that
is a new Observation Interface and claim. It does not retroactively make the
instantaneous domain diagnosis a kernel output.

## 12. Mandatory substitution register

Every realization that replaces a corpus object with another class records:

```text
substitution_id
normative_object
realized_object
reason
property_preserved
property_lost
scope
claim_effect
```

Known historical substitutions in version `0.3.0` include:

| Normative object | Historical realization | Property lost |
|---|---|---|
| general long-memory class | `K1` | exact non-exponential memory |
| complete regime in \(\Delta^2\) | scalar balance coordinate | phase and circulation |
| three regime operations | accumulation/capacity recurrence | independent instantiation and resolution |
| absent support referent | `u_lambda=0` default | distinction between zero and not applicable |
| absent operational referent | `omega>0` default | independent operational semantics |

These substitutions remain valid descriptions of a historical implementation.
They no longer remain invisible or support stronger claims.

## 13. Artifact declaration

The machine-readable contract is
[`schemas/kernel-contract-declaration.schema.json`](schemas/kernel-contract-declaration.schema.json).

Every conforming run embeds a declaration equivalent to:

```yaml
kernel_contract_epoch: prama.kernel-contract.2026-07-26
software_version: <version>
capability_level: memory_only | capacity_partial | regime_complete

memory:
  realized_class: K1 | Km
  order: <integer>
  exact_for_realized_class: true
  exact_for_K_infinity: false
  approximation: null | <declared K_infinity approximation record>

inputs:
  omega: {status: observed}
  expected: {status: observed}
  u_lambda: {status: observed | not_applicable | unavailable}
  sigma_op: {status: observed | not_applicable | unavailable}

parameters:
  <name>:
    value: <number>
    status: instrument_choice | calibrated | structurally_derived
    state_coupled: false

observers:
  instantiation: implemented | absent
  accumulation: implemented | absent
  resolution: implemented | absent

regime:
  primary_codomain: partial_coordinates | simplex_delta2
  gamma_version: null | <identifier>
  phase_emitted: false | true

observation_interface:
  identifier: <identifier>
  status: conformant | nonconformant
  unit_invariance_passed: false | true
  causal_estimator: <identifier>

substitutions: []

claim_boundary:
  complete_viability_regime_claimed: false | true
  scalar_projection_used: false | true
  empirical_value_claimed: false
```

An artifact with `observation_interface.status=nonconformant` must also record
`kernel_executed=false`.

## 14. Numerical certification and change control

Executable certification requires:

- independent golden vectors;
- batch/streaming identity;
- Python/Rust equivalence where both implementations exist;
- long adversarial streams;
- mutation tests for each protected coupling;
- memory-class-specific invariants;
- input-status fail-closed tests;
- unit-rescaling metamorphic tests;
- simplex, phase and observer-completeness tests when regime output exists.

Arithmetic equivalence establishes implementation identity only. It does not
establish Observation Interface validity, empirical usefulness or regime
completeness.

Any change to recurrence, input-status semantics, memory class, primary
codomain, \(\Gamma\), phase convention or output meaning requires a new
software version and certification epoch.

## 15. Claim boundary

Under this contract:

- retained discrepancy is not by itself viability;
- a balance coordinate is not by itself a viability margin;
- a scalar is not a complete regime;
- a finite state is not exact \(K_\infty\);
- missing referents are not observed zeros;
- a determined-domain projection is not a trajectory-kernel result;
- implementation equivalence is not empirical evidence.

PRAMA Protokol does not by itself forecast events, attribute causes, define
interventions, validate a domain Observation Interface or establish
incremental value. Those require separately declared consumers and evidence.
