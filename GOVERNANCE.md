# Governance Charter: Verification-Driven Meritocracy

## Preamble

**[PROJECT_NAME]** renews the foundational open-source principle of meritocracy—evaluating contributions solely by their verifiable correctness rather than the identity or origin of their author—for the era of AI and Large Language Models (LLMs).

This project is strictly indifferent to whether a contribution is authored by a human, an AI agent, or a human–AI collaboration. Trust in this repository is grounded not in contributor identity, tenure, or manual effort, but in **open specifications and deterministic mechanical verification**.

---

## Article 1. Core Principles

1. **Origin & Model Neutrality**
   Discrimination, exclusion, or preferential treatment based on contributor attributes (nationality, affiliation, human vs. AI origin) or tooling/model selection is strictly prohibited. Every Pull Request (PR) shall be evaluated under the exact same mechanical verification criteria.
2. **Spec & Verification Harness Over Code**
   Implementation code is a replaceable artifact that may be regenerated or rewritten as needed. The enduring core assets of this project are its **open specifications, invariants, adversarial test suites, and verification harness**.
3. **Verification-Earned Authority**
   Authority within the project is earned not through seniority or volume of hand-written code, but through a demonstrated record of specification-compliant changes passing all automated gates, as well as contributions that strengthen the verification harness or expose soundness defects.
4. **Deterministic Reproducibility**
   *"If it isn't mechanically reproducible in CI, it didn't happen."*
   Every acceptance decision, build, test suite, and formal proof check must be deterministically reproducible by any third party given identical inputs.
5. **Evidence-Backed Veto**
   Rejections grounded in subjective preference (e.g., "looks AI-generated" or "disliked style") are invalid. Exercising a binding veto (`-1`) requires attaching an **executable counterexample, failing test, reproducible benchmark regression, or formal refutation**.
6. **TCB Oversight & Sponsor Accountability**
   Human oversight is concentrated where human judgment and legal agency are irreplaceable: safeguarding the minimized **Trusted Computing Base (TCB)** and specification axioms, and assuming **legal and licensing accountability** for integrated changes.
7. **Continuous Proof & Forkable Governance**
   Past merit never exempts current changes from verification gates. All specifications, benchmarks, and verification harnesses shall remain openly licensed so that anyone may fork the project and compete objectively on the same verification suite if governance ever stagnates or becomes captured.

---

## Article 2. Verification Gates & Blast-Radius Tiering

### 2.1 Proof-Carrying PRs
Every PR must bundle not only the proposed code change, but also the corresponding tests, benchmarks, proof artifacts, and provenance metadata (Article 5) required to mechanically validate it.

### 2.2 Four-Layer Automated Verification Gates (Automated Arbiter)
Prior to any human review, every PR must pass all four automated gates. PRs failing any gate are rejected immediately by automation without consuming human review bandwidth.

| Layer | Gate Name | Verification Scope |
| :--- | :--- | :--- |
| **Gate 1** | **Static & Safety Gate** | Strict type checking, zero linter warnings, memory-safety invariants (prohibiting unauthorized `unsafe`, unhandled panics, or opaque FFI), and build reproducibility |
| **Gate 2** | **Spec & Contract Gate** | Unit tests, property-based tests, differential testing, and (where applicable) formal verification and invariant checks |
| **Gate 3** | **Adversarial & Mutation Gate** | Mutation testing to detect test overfitting, fuzzing, and adversarial bug-regression suites |
| **Gate 4** | **Provenance & Policy Gate** | License compliance, dependency auditing (SBOM generation), and completeness of provenance metadata |

### 2.3 Blast-Radius Tiering
Repository paths shall be explicitly partitioned into two tiers via `TCB_BOUNDARY` (or `.github/CODEOWNERS`):

* **Tier 1: Periphery**
  Components whose modification cannot compromise core soundness or global invariants (e.g., adapters, CLI wrappers, documentation, peripheral optimizations, standalone test additions).
  * **Acceptance Criteria:** Passes Gates 1–4 and receives no valid Evidence-Backed Veto during the designated review window (default: `[24 hours / 48 hours]`). Eligible for **automated merge** (or merge upon single Sponsor Sign-off).
* **Tier 2: Core / TCB**
  The minimized Trusted Computing Base, specification axioms, security boundaries, and the verification harness itself.
  * **Acceptance Criteria:** Passes Gates 1–4, plus explicit specification validation and **Sponsor Sign-off (Article 4.3)** from at least `[N]` Human Stewards.

---

## Article 3. Decision-Making & Evidence-Backed Veto

### 3.1 Requirements for a Binding Veto (`-1`)
To block or reject a PR that has passed all automated gates, the objecting party must submit or link at least one of the following directly on the PR:

1. An **executable failing test case (counterexample)** demonstrating violation of a documented specification or invariant.
2. A **reproducible benchmark** demonstrating a breach of defined performance, memory, or complexity budgets.
3. A **proof-of-concept (PoC)** demonstrating a security vulnerability within the project's threat model.
4. **Specific legal evidence** of copyright, patent, or license incompatibility.

Qualitative objections lacking verifiable evidence (e.g., "low readability," "distrust of AI-authored code") are classified as **non-binding comments** and do not block merge.

### 3.2 Evidence-Based Rulemaking
Proposals to tighten automated gates (new lints, prohibitions, or mandatory checks) shall not be introduced on aesthetic grounds alone. Each new constraint must be backed by a documented Issue citing an actual defect, vulnerability, or instance of test overfitting, accompanied by a regression test, and ratified as a Tier 2 change.

---

## Article 4. Roles & Separation of Powers

This project separates **generation**, **verification**, and **accountability** into three distinct functions:

### 4.1 Contributors
* Any human, AI agent, or hybrid team submitting PRs, counterexamples, benchmarks, or specification proposals.
* Autonomous AI submissions are evaluated on strictly equal footing with human submissions through CI verification and provenance records.

### 4.2 Automated Arbiter
* The CI pipeline and verification harness codified in the repository as **"Constitution as Code."**
* Bypassing the Automated Arbiter (e.g., force-merging failing checks) is prohibited for all participants, including founders and stewards. In an extreme security emergency requiring an override, stewards must codify a regression test into the automated gates within `[72 hours]`.

### 4.3 Human Stewards & Sponsor Sign-off
Because AI systems and automated tools lack legal personhood and liability capacity, every official release and Tier 2 integration requires a legally accountable human or legal entity (Human Steward / Sponsor) to assume the following duties:

* **Specification & Axiom Stewardship:** Defining what constitutes correctness and maintaining the TCB boundary.
* **Harness Maintenance:** Continuously expanding adversarial tests to counter Goodhart's Law (optimizing to pass weak checks rather than true specifications).
* **Sponsor Sign-off (Next-Generation DCO):** By signing off on an integrated PR, the sponsoring human or organization attests that:
  1. The contribution may be lawfully distributed under the project's designated license (e.g., `[Apache-2.0]`).
  2. To the best of the sponsor's knowledge, no third-party copyright, patent, or license infringement has been knowingly introduced.
  3. The signatory—not an AI tool—assumes institutional accountability for the decision to integrate the change into the project.

```text
Sponsored-by: Full Name <email@example.com>
Verification-Run: <CI run URL or deterministic digest>
```

---

## Article 5. Provenance & Transparency

1. **Non-Punitive Disclosure**
   The use of AI or LLMs is treated as routine technical provenance, equivalent to recording compiler versions or dependency trees. Recording model identifiers, tooling, and generation workflows in PR metadata is encouraged for reproducibility and auditing; penalizing or rejecting a PR on the basis of AI disclosure is strictly forbidden.
2. **SBOM & Reproducible Release Attestations**
   Every official release shall publish source artifacts, pinned build environments, a Software Bill of Materials (SBOM), and cryptographic digests of all verification gate logs, ensuring auditability and readiness for supply-chain regulations such as the EU Cyber Resilience Act (CRA).

---

## Article 6. Anti-Capture & Forkability Guarantee

1. **No Permanent Privilege**
   No contributor or steward holds permanent immunity from verification gates or unilateral non-evidential veto power. Stewards who remain inactive beyond policy thresholds or repeatedly violate this Charter shall have their privileges revoked through documented procedure.
2. **Open Verification Harness**
   All test suites, adversarial benchmarks, formal verification scripts, and TCB boundary definitions shall be maintained under an open license. Should existing stewards reject valid contributions for political or non-technical reasons, any party retains the practical and legal ability to fork the repository and demonstrate objective parity or superiority on the exact same verification harness.

---

## Article 7. Amendments

Amendments to this Charter are governed as Tier 2 (Core / TCB) changes. Proposed amendments require a minimum public comment period of `[14 days]`. Any amendment that weakens Article 1.1 (*Origin & Model Neutrality*) or Article 1.7 (*Continuous Proof & Forkable Governance*) requires approval from at least `[two-thirds]` of all active Human Stewards, recorded permanently in the public repository log.