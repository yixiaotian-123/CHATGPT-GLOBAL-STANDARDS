# Task Grant Pin CAS Workflow V0.1

- Task ID: PERSONAL-AI-FOUNDATION-001
- Project: 个人AI上下文与创作资产基础系统
- Date: 2026-12-12
- Stage: R64
- Status: LOCAL_IMPLEMENTATION_VERIFIED / SYNTHETIC_FIXTURES_ONLY / PRIVATE_IMPLEMENTATION_NOT_SYNCED

## Context

R63 introduced the read-only `pai task-grant inspect` preview. R64 adds a separate, explicitly confirmed write command. The R62 real target-Task enrollment remains the only real Task enrollment reported in the private catalog. R63 and earlier notes/snapshots remain preserved.

## Implementation

Added `pin_task_grant` in `src/pai_foundation/services/task_enrollment.py` and the CLI command `pai task-grant pin`.

The write command requires:
- the exact `evaluated_at` from the read-only preview;
- the exact preview SHA-256;
- the expected current catalog SHA-256;
- an explicit `--confirm` flag.

Before writing it:
1. Rebuilds the preview at the exact supplied time and compares both hashes.
2. Acquires the private catalog lock.
3. Re-reads and compares the current catalog SHA.
4. Revalidates the exact preview while holding the lock.
5. Re-evaluates at current time so a Grant that expired after preview cannot be pinned.
6. Rechecks Task identities, Skill/version, Grant, permissions, evidence hash and actual source-package fingerprint.
7. Adds only the exact `grant_id -> grant_sha256` entry to the source Task's `grant_fingerprints` map.
8. Preserves all other Task entries and fingerprints.
9. Rejects a different fingerprint for an existing Grant ID; no silent repinning.
10. Writes a private temporary catalog, validates it, performs CAS and atomic replacement, fsyncs the parent directory, then reloads and verifies the exact pin.

Possible outcomes: `PINNED` or `ALREADY_PINNED`. The command never installs or executes the Skill.

## Verification

- Grant review/pin focused tests: 18/18 PASS.
- Full local implementation suite: 173/173 PASS.
- Python compileall: PASS.
- `git diff --check`: PASS.
- CLI inspect → pin integration: PASS.
- Tests cover exact-hash confirmation, missing confirmation, stale preview/catalog, grant mutation, package mutation, expiry between preview and pin, lock conflict, idempotency, preservation of other pins and post-write readback.
- All tests use synthetic private Task roots, synthetic Grant/evidence and synthetic Skill packages.

## Real-world boundary

- No real external source Task is enrolled.
- No real Grant fingerprint is pinned.
- No real Skill is registered in this PAI registry or installed by this PAI installer.
- No Skill execution, MCP or Agent runtime is authorized.
- The actual private catalog was not passed to the new pin command in this stage.
- Private implementation code remains uncommitted and NOT SYNCED; no private implementation push was made.

## Proposed first real Skill candidate — not approved

The strongest current candidate for a separate authorization-flow test is:

- Source Task: `IP-CONTENT-SYSTEM-001`
- Skill: `ip-shortvideo-content`
- Private Skill repository: `yixiaotian-123/ip-shortvideo-content-system`
- Skill branch: `feat/ip-content-skill-v0.1-2026-12-04`
- Source Task README last verified: 2026-12-09.
- Source Task status reports: Skill V0.1 created; local user-scope installed; representative Codex auto-invocation verified; negative non-trigger verified; ChatGPT UI unverified; real content outcome not tested.
- Reported Skill branch HEAD: `288375daafddc931e6be3b0d7ef244179bf5fbc7`.
- Reported SKILL.md Blob: `09066993b4efffd0b40130a7147be989d780b244`.

This is SOURCE_REPORTED from the IP Task README, not independently revalidated by PERSONAL-AI-FOUNDATION-001. The canonical local Task root, ownership/rights evidence and exact Grant have not been verified here. The existing user-scope installation is not a substitute for the canonical source package under the source Task root.

Recommendation: use this Skill as the first candidate for authorization-flow validation, subject to user approval and independent source-root/rights review. Do not install, pin, execute or copy its source files before approval.

## Next gate

Obtain the user's explicit approval to use `IP-CONTENT-SYSTEM-001 / ip-shortvideo-content` as the first candidate. Then identify and inspect its canonical Task root and source package. The source Task owner must create and approve the exact Grant. Only after a successful read-only preview and separate user confirmation may R64 pin the Grant fingerprint. Installation and execution remain separate approvals.
