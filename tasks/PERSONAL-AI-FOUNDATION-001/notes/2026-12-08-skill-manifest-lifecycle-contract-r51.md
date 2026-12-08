# PERSONAL-AI-FOUNDATION-001 | R51 SkillManifest metadata and lifecycle contract

- Task ID: PERSONAL-AI-FOUNDATION-001
- Date: 2026-12-08
- Status: MANIFEST_CONTRACT_IMPLEMENTED / CLI_VALIDATED / 63_TESTS_PASS / NO_REAL_SKILL_REGISTERED
- Public note contains only non-sensitive technical status; no Skill bodies, personal-context body, private absolute paths or credentials.

## 1. Scope and source ownership

The local Skill registration directory was empty. R51 creates a metadata-only SkillManifest contract and a blank template. No actual specialist Skill has been registered, copied, read, installed or executed. Specialist Task repositories remain canonical for their Skill bodies. The personal asset library remains incremental and does not block this work.

## 2. Implemented contract

- Stable SKL-* ID, name/version, owner Task, maintainer, source reference and optional SHA-256 fingerprint.
- Triggers, input/output JSON schemas, dependencies, platform targets, required/granted permissions, access scope, share grant reference/status, provenance, rights, evidence and limitations.
- Safe source references: credential-free HTTPS, task://TaskID/relative/path or local://relative/path. Absolute paths, URL credentials/query tokens and unknown fields (including Skill-body fields) are rejected.
- Separate manifest, installation, callability and validation states.
- Manifest lifecycle: DRAFT -> REVIEWED -> APPROVED; DRAFT/REVIEWED -> REJECTED; APPROVED -> DEPRECATED. Transitions require actor and evidence reference.
- Installation requires approved manifest, USER_OWNED/VERIFIED rights, VERIFIED provenance, source fingerprint and permitted scope.
- CALLABLE requires INSTALLED; VALIDATED requires CALLABLE and evidence.
- Cross-Task execution requires EXPLICITLY_SHARED, a share-grant reference and VERIFIED share-grant status.
- Eligibility is DENY by default and requires platform, rights/provenance, installation, callability, validation and explicit granted permissions.
- Local CLI commands: pai skill validate and pai skill eligibility. They validate metadata or return a decision; neither installs nor executes a Skill.

## 3. Verification

- compileall PASS.
- unittest 63/63 PASS.
- git diff --check PASS.
- Blank template validates as DRAFT / NOT_INSTALLED / UNKNOWN / NOT_TESTED.
- The same template receives DENY with SKILL_MANIFEST_NOT_APPROVED.
- Positive, negative and lifecycle tests cover absolute paths, URL secrets, unknown body fields, permission escalation, cross-Task grant evidence, rights/provenance, state order, platform and default-deny behavior.

## 4. Current limitations

- No persistent SQLite Skill Registry or append-only event storage yet; transitions currently return event metadata only.
- No real Skill records exist. Local directory contains only README and a blank template.
- No actual specialist Task source or cross-Task grant has been independently verified.
- A VERIFIED share-grant status is currently manifest metadata; the future registry approval flow must bind it to real source evidence rather than trust an arbitrary JSON value.
- No MCP, Agent routing, dependency installation or Skill execution.
- Private implementation repo R50/R51 code and docs remain local uncommitted changes and NOT SYNCED. Preserve them; no commit/push/merge/rebase/reset/clean was performed.

## 5. Repository state

- Private implementation repo: yixiaotian-123/personal-ai-foundation
- Branch: feat/system-foundation-v0.1
- Remote HEAD at R51 start remains 4b36f0222aa337965f2abbe4a1c2444d17f60d88; local worktree has R50/R51 uncommitted changes.
- Task Hub branch at R51 write start: DIVERGED, 267 ahead / 220 behind main. No history rewrite or branch integration.

## 6. Local files

- Implementation: implementation/src/pai_foundation/skills/manifest.py
- Policy: implementation/src/pai_foundation/policy/skills.py
- CLI: implementation/src/pai_foundation/cli.py
- Tests: implementation/tests/test_skill_registry.py
- Design: implementation/docs/implementation/SKILL_MANIFEST_LIFECYCLE_V0.1.md
- Local Task template: 个人AI基础系统/03_Skill注册与调用/技能清单模板_V0.1.json
- Local stage note: 个人AI基础系统/05_来源与版本记录/2026-12-08_R51_SkillManifest元数据与生命周期契约.md

## 7. Next step

Implement local SQLite Skill Registry persistence and append-only lifecycle events, then add draft register/list/show/transition CLI commands. Do not auto-approve, install or execute. After persistence is stable, build Skill discovery/matching/eligibility routing. MCP remains later.
