# PERSONAL-AI-FOUNDATION-001 | R57 authorization-aware Skill installation service

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 个人AI上下文与创作资产基础系统 (active Project instructions and Task README; main PROJECT_REGISTRY still contains a historical stale association; registry.json shadow has no matching Task entry)
- Task name: 个人AI上下文与创作资产基础系统
- Date: 2026-12-08
- Status: R57_LOCAL_SERVICE_AND_CLI_IMPLEMENTED / 134_FULL_SUITE_TESTS_PASS / 16_INSTALLATION_TESTS_PASS / SYNTHETIC_FIXTURES_ONLY / NO_REAL_TASK_AUTHORITY_CONFIGURED / NO_REAL_SKILL_INSTALLED / PRIVATE_CODE_NOT_SYNCED
- Original chat title: UNVERIFIED / NOT PROVIDED

## 1. Goal and scope

Continue the whole six-module personal AI creation infrastructure: personal context/preferences; personal film/media assets; professional knowledge and creative methods; Skill registry/routing; GPT/Codex/Antigravity and future authorized Agent access; real creative-task validation. Keep specialist Task ownership independent. This Task provides the registry, trust, source index and routing contracts, not copies of other Tasks' Skill bodies or private source materials.

## 2. R57 implemented locally (VERIFIED)

- Added src/pai_foundation/services/skill_installation.py with SkillInstallationService and a data-only local package installer.
- Added evaluate_skill_installation policy; checks APPROVED manifest, active Task ID, platform, requested permissions, rights, provenance, access scope and source fingerprint. Same-Task installs require owner permissions; cross-Task installs use the R56 TaskGrantVerifier's owner-issued grant.
- Added TaskAuthorityCatalog.resolve_task_root to revalidate an explicitly catalogued local source Task root at install time.
- Added pai skill install CLI. It requires DB, Skill ID/version, explicit active Task ID, platform, permissions, private authority catalog, existing private install root and actor.
- R57 supports only canonical task://OWNER/package-path/SKILL.md sources. HTTPS and local:// references remain metadata references and cannot be installed by this service.
- Defined source_fingerprint as SHA-256 of canonical pai-skill-package-v1 JSON containing sorted relative file paths, byte sizes and per-file SHA-256 values. The manifest, actual package and owner grant must agree.
- Package limits: 256 files, 512 directories, depth 12, 2 MiB/file, 10 MiB total. Reject symlinks, hardlinks, special files, hidden/secret files, unsafe/non-portable paths and unsafe permissions.
- Requires an existing absolute canonical private install root (POSIX 0700); package files are copied as data-only files (POSIX 0600), executable bits are not preserved.
- Uses a per-version exclusive lock, private staging, staged fingerprint check, immediate pre-publish manifest/grant/source revalidation, atomic directory publication, post-publish package/receipt readback and a local installation receipt.
- Only after successful file publication/readback does the registry update installation_state to INSTALLED and append SKILL_INSTALLATION_COMPLETED. Callability remains UNKNOWN and validation remains NOT_TESTED.
- Generic metadata transitions now reject INSTALLED for both owner and cross-Task Skills. They cannot manufacture installation success.
- If SQLite update fails after files are published, the directory is deliberately preserved and registry remains NOT_INSTALLED; manual reconciliation is required. Existing destinations are never automatically overwritten.

## 3. Verification (VERIFIED)

- Full local test suite: 134/134 PASS.
- Focused installation service tests: 16/16 PASS, including owner install, cross-Task grant install, CLI integration, missing grant, second-check grant denial, source mutation after staging, source fingerprint mismatch, symlink, hidden/secret and non-portable path rejection, unsupported source scheme, invalid active Task ID, unsafe install-root permissions, no-overwrite and post-publish/registry-failure handling.
- python3 -m compileall -q src tests: PASS.
- git diff --check: PASS.
- Custom final-newline/trailing-whitespace check across 25 changed files: no issues.
- Tests use temporary synthetic Task roots, private authority catalog, grant/evidence records, SQLite databases and install directories only.

## 4. Explicit limits / not done

- No real private Task authority catalog, real Task root mapping or owner-approved share grant has been created.
- No real Skill manifest was registered; no real Skill was installed in the user's working directories.
- No dependency installer, Skill interpreter, sandbox, MCP endpoint or Agent runtime is implemented or enabled.
- Runtime invocation must revalidate the owner grant every time; installation is not a durable execution permission.
- The local trust catalog remains an owner-managed trust anchor, not a cryptographic signature or hardened multi-user authorization service.
- Filesystem publication and SQLite update are separate resources; failure between them requires manual reconciliation.
- POSIX ownership/mode checks are implemented; Windows ACL equivalence is unverified.
- Mac AUTO-MIRROR was not tested; Project Sources were not updated. These channels are separate from Task Hub archival.

## 5. Protected private implementation worktree

- Private repo: yixiaotian-123/personal-ai-foundation.
- Branch: feat/system-foundation-v0.1.
- Local HEAD and upstream HEAD: 4b36f0222aa337965f2abbe4a1c2444d17f60d88.
- Worktree: 6 tracked modified files and 19 untracked files. R50–R57 are a dependent uncommitted batch; preserve all.
- No commit, push, merge, rebase, reset, clean or stash. Private code remains NOT SYNCED.

## 6. Task Hub and Project identity

- Public Task Hub: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS.
- Branch: feat/personal-ai-foundation-001-2026-12-05.
- Immediately before R57 archive writes: 286 ahead / 249 behind main, DIVERGED. No history integration.
- registry.json is a proposed shadow registry and contains no matching Task entry. PROJECTS.md says PROJECT_REGISTRY.md remains authoritative during migration.
- Main PROJECT_REGISTRY still carries the historical 全领域专家 / standalone Project pending association. The active Project instructions and Task README identify 个人AI上下文与创作资产基础系统. Preserve this discrepancy for a separate governance reconciliation; do not edit main registry in this stage.

## 7. Next priority (PROPOSED)

R58 should establish a controlled real Task-root enrollment and trust-catalog provisioning workflow: operator-confirmed Task ID, canonical local root, authority principal, path ownership/permissions and review evidence. Only after that should one explicitly approved owner-Task Skill be installed into an isolated private test root. Do not create cross-Task grants, install real Skills, enable runtime/MCP or expose Agent execution without the exact owner approval.

