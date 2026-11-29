## Summary & Specification Reference

<!-- Briefly describe what this PR changes and link the relevant specification section, invariant, or Issue. -->
- **Summary:**
- **Related Issue / Spec Ref:** `#`

---

## Blast-Radius Tier

<!-- Check the highest tier touched by this PR per TCB_BOUNDARY / CODEOWNERS. -->
- [ ] **Tier 1: Periphery** (adapters, CLI, docs, peripheral optimizations, standalone tests)
- [ ] **Tier 2: Core / TCB** (Trusted Computing Base, spec axioms, security boundaries, verification harness, CI gates, governance)

---

## Proof-Carrying Verification Checklist (Gates 1–4)

<!-- All four gates must pass deterministically in CI prior to merge or human review. -->
- [ ] **Gate 1 (Static & Safety):** Formatting, strict typing, zero linter warnings, memory-safety invariants satisfied.
- [ ] **Gate 2 (Spec & Contract):** Unit tests, property-based tests, differential checks, and/or formal proofs added and passing.
- [ ] **Gate 3 (Adversarial & Mutation):** Mutation score threshold met; fuzzing and adversarial bug-regression suites pass.
- [ ] **Gate 4 (Provenance & Policy):** License compliance, dependency audit/SBOM, and provenance metadata complete.

### Bundled Verification Artifacts
<!-- List the new or updated tests, counterexamples, benchmarks, or formal proof scripts included in this PR. -->
- 

---

## Technical Provenance (Non-Punitive Disclosure)

<!-- Per GOVERNANCE.md Article 5, AI disclosure is strictly technical provenance for reproducibility and will never be used to penalize a PR. -->
- **Authoring Mode:** `[ ] Human` / `[ ] Human + AI` / `[ ] Autonomous AI Agent`
- **Models / Agent Tooling (if applicable):** `e.g., Model Name / Version, Agent Framework`
- **Pinned Build / Toolchain Environment:** `e.g., rustc X.Y.Z, Lean 4.X.Y`

---

## Sponsor Sign-off (Next-Generation DCO)

<!-- Required prior to merge per GOVERNANCE.md Article 4.3. If submitted by an autonomous agent without a sponsor yet, add the `needs-sponsor` label. -->
- [ ] I attest that this contribution may be lawfully distributed under `[Apache-2.0]`.
- [ ] To the best of my knowledge, no third-party copyright, patent, or license infringement has been knowingly introduced.
- [ ] As the signing human or legal entity—not an AI tool—I assume institutional accountability for integrating this change into the project.

```text
Sponsored-by: Full Name <email@example.com>
Verification-Run: <CI run URL or deterministic digest>
```