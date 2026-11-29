# Contributing to [PROJECT_NAME]

Thank you for your interest in contributing to **[PROJECT_NAME]**.

This repository operates under the **[Governance Charter (Verification-Driven Meritocracy)](./GOVERNANCE.md)**. Whether you are a human developer, an autonomous AI agent, or a human–AI collaboration, your contributions are evaluated strictly by **open specifications and deterministic mechanical verification**—never by author identity or tooling choice.

---

## 1. Before You Submit: Core Expectations

1. **Origin & Model Neutrality**
   AI-assisted and AI-authored Pull Requests (PRs) are explicitly welcome. You do not need to hide or downplay AI usage; conversely, human authorship grants no exemption from automated verification.
2. **Proof-Carrying PRs**
   Code changes without accompanying verification artifacts will be rejected automatically. Every functional PR must bundle the tests, property checks, benchmarks, or formal proofs needed to mechanically validate its behavior.
3. **Deterministic Reproducibility**
   All verification steps must run deterministically in CI and reproduce locally from the pinned toolchain and lockfiles.

---

## 2. Blast-Radius Tiers

Check `TCB_BOUNDARY` (or `.github/CODEOWNERS`) to see which tier your changes touch:

| Tier | Scope | Merge Requirements |
| :--- | :--- | :--- |
| **Tier 1: Periphery** | Adapters, CLI wrappers, documentation, peripheral optimizations, standalone test additions | Pass Gates 1–4 + no valid Evidence-Backed Veto within `[24 hours / 48 hours]` (eligible for automated merge or single Sponsor Sign-off) |
| **Tier 2: Core / TCB** | Minimized Trusted Computing Base, specification axioms, security boundaries, verification harness, CI gates, and `GOVERNANCE.md` | Pass Gates 1–4 + explicit specification validation and Sponsor Sign-off from at least `[N]` Human Stewards |

> **Tip:** Keep Tier 1 and Tier 2 changes in separate PRs whenever possible so peripheral improvements are not delayed by TCB review windows.

---

## 3. Running the Four-Layer Verification Gates Locally

Before opening a PR (or pushing updates from an automated agent), run the local equivalents of the Automated Arbiter gates:

### Gate 1: Static & Safety Gate
Verifies strict typing, zero warnings, memory-safety invariants (no unauthorized `unsafe`, unhandled panics, or opaque FFI), and reproducible builds.

```bash
# Example commands (replace with your project's exact toolchain commands)
[GATE_1_CMD, e.g., cargo fmt --check && cargo clippy --all-targets -- -D warnings]
```

### Gate 2: Spec & Contract Gate
Runs unit tests, property-based tests, differential checks, and (where applicable) formal verification.

```bash
[GATE_2_CMD, e.g., cargo test --all-features --locked]
```

### Gate 3: Adversarial & Mutation Gate
Checks for test overfitting and boundary regressions using mutation testing, fuzzing harnesses, and the adversarial bug-regression suite.

```bash
[GATE_3_CMD, e.g., cargo mutants --in-diff git_diff.patch && ./scripts/run-adversarial-suite.sh]
```

### Gate 4: Provenance & Policy Gate
Verifies license headers, dependency policies, SBOM generation, and required PR provenance fields.

```bash
[GATE_4_CMD, e.g., cargo deny check && ./scripts/check-provenance.sh]
```

PRs failing Gates 1–4 are rejected immediately by automation and will not enter human review queues.

---

## 4. Technical Provenance (Non-Punitive Disclosure)

Per **Article 5** of `GOVERNANCE.md`, disclosing AI models, agent frameworks, or synthesis workflows is treated purely as technical provenance—identical to recording compiler versions and dependency trees.

* **Encouraged:** Note the model/tool versions and verification workflow in the PR template for reproducibility and auditing.
* **Strictly Prohibited:** Rejecting, deprioritizing, or penalizing any PR because AI tools were disclosed.

---

## 5. Sponsor Sign-off (Next-Generation DCO)

Because AI systems and automated pipelines lack legal personhood, every integrated change requires a legally accountable human or organization (the **Sponsor**) to sign off on licensing and institutional accountability per **Article 4.3** of `GOVERNANCE.md`.

Include the following trailers in your PR description (or merge commit):

```text
Sponsored-by: Full Name <email@example.com>
Verification-Run: <CI run URL or deterministic log digest>
```

For autonomous AI agents opening PRs without an attached human sponsor, label the PR `needs-sponsor`. Any Human Steward or authorized Sponsor may review the verified CI artifacts and add their `Sponsored-by:` sign-off to authorize integration.

By adding `Sponsored-by:`, the signatory attests that:
1. The contribution may be lawfully distributed under `[Apache-2.0]`.
2. To the best of their knowledge, no third-party copyright, patent, or license infringement has been knowingly introduced.
3. The signatory—not an AI tool—assumes institutional accountability for integrating the change.

---

## 6. Exercising an Evidence-Backed Veto (`-1`)

If a PR passes Gates 1–4, subjective objections (e.g., style preference or distrust of AI-authored code) are **non-binding** and do not block merge.

To submit a **binding veto (`-1`)** per **Article 3.1** of `GOVERNANCE.md`, post or commit at least one verifiable artifact directly on the PR:

1. **Counterexample:** An executable failing test demonstrating a violation of a documented specification or invariant.
2. **Performance Regression:** A reproducible benchmark exceeding defined time, memory, or complexity budgets.
3. **Security PoC:** A proof-of-concept demonstrating a vulnerability within the threat model.
4. **Legal Basis:** Specific evidence of copyright, patent, or license incompatibility.

---

## 7. Strengthening the Verification Harness (Evidence-Based Rulemaking)

Found a gap in the Automated Arbiter—such as an instance of test overfitting, a missing invariant, or a bug class not caught by existing gates?

1. Open an Issue documenting the concrete defect or loophole with a minimal reproduction.
2. Submit a **Tier 2** PR adding the regression test, mutation rule, or static check to the verification harness.

Contributions that harden the specification and verification harness are among the highest-value contributions in **[PROJECT_NAME]** and directly count toward **Verification-Earned Authority** (`GOVERNANCE.md`, Article 1.3).