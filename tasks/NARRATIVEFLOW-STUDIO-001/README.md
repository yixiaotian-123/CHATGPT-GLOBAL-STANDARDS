# NARRATIVEFLOW-STUDIO-001

- Task ID: NARRATIVEFLOW-STUDIO-001
- Task name: 吉他吉叙事工坊 NarrativeFlow Studio 系统优化
- 所属 ChatGPT Project: NOT PROVIDED（待用户确认；不得根据应用名称推断）
- Canonical Task Hub: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS / main
- Status: ACTIVE / USER_APPROVAL_RECEIVED_FOR_PRIVATE_SOURCE_REPO_AND_NATIVE_SYNC / EXECUTION_BLOCKED_REMOTE_TIMEOUT_AND_TINYFISH_WALLET / REPO_NOT_CREATED / AI_STUDIO_NATIVE_GITHUB_SYNC_UNVERIFIED / ZIP_TO_LIVE_FILE_PARITY_UNVERIFIED / NO_APP_CODE_CHANGE
- First audit date: 2026-11-30

## Objective

对用户自建的 NarrativeFlow Studio 应用进行专业产品、软件架构、AI工作流、创作质量、数据安全与可靠性优化。以实际源码和真实运行结果为依据，先诊断再确定最小必要改造；不以增加专家数量或堆砌提示词代替真实能力提升。

## Scope and boundaries

- 本 Task 管理 NarrativeFlow Studio 应用本身：React/TypeScript 前端、Express 服务端、Gemini 调用与提示词、项目数据、GitHub 集成、运行与验收。
- 与 COMMERCIAL-FILM-CONTENT-001（商业内容方法与创作能力）及 AIVP-AGENT-001（影视导演/视觉制作专业能力）保持独立；必要时通过明确接口复用方法，不合并 Task 或覆盖其资料。
- 当前产品资料记载的定位为 B站/视频号中长篇创意品牌片内容工作台；该定位是否仍为最终目标，待用户确认。
- 不负责未经用户授权的生产代码修改、Git提交、部署、OAuth/权限变更、付费服务调用或外部发布。

## Source baseline

- User-uploaded archive: 吉他吉叙事工坊-narrativeflow-studio.zip
- Archive size: 20,903,225 bytes
- SHA-256: 6527b7867b7a3a8505482aab25406456f1c250a21f84ed1b8378db03c79c37a4
- Contents: 60 files; 17 directory entries; includes React/TypeScript source, Express server, Gemini service, GitHub service, assets, tests and AI Studio implementation plan.
- The archive contains no .git metadata, node_modules or .env.local; deployed revision and source commit are therefore not established.
- The ZIP README points to Google AI Studio App `https://aistudio.google.com/apps/67ceff33-492d-4107-85a0-e8e3ea489e69`; the `.aistudio/artifacts/brain/67ceff33-492d-4107-85a0-e8e3ea489e69/` directory uses the same App ID.
- The currently open Google AI Studio Build project was observed with matching title `吉他吉叙事工坊 NarrativeFlow Studio`, matching App ID, and the expected React/TypeScript/Express source tree. This establishes project identity; exact file-by-file parity between the current live editor and ZIP is not yet verified.
- Authoritative editable source location: Google AI Studio Build App `67ceff33-492d-4107-85a0-e8e3ea489e69`. The uploaded ZIP is the verified export snapshot and must be preserved as the baseline.
- implementation_plan.md is present inside .aistudio/artifacts/brain/...; metadata updatedAt 2026-11-29T12:27:26.428413702Z.
- GitHub account audit covered six accessible repositories and their main default-branch trees; no NarrativeFlow source tree was found. Candidate `yixiaotian-123/cinebreak-director-studio` has only a generic AI Studio README and is described as a separate “CineBreak 导演拉片台”; do not treat it as this app's source repository.
- Knowledge repository `yixiaotian-123/jiangxintalk-grok-knowledge` is a separate knowledge publication repository, not this app's source repository.
- The app's own `GitHubRepoView.tsx` is a content integration: it pushes generated script/publishing Markdown and pulls public Markdown skill files. It is not the AI Studio app source-code sync mechanism.
- Google AI Studio also has a separate native GitHub integration for source-code import and two-way sync via Settings > GitHub. The user has explicitly approved creating a dedicated private source repository and configuring this integration. Current connection state remains UNVERIFIED; no Settings change was made because execution was blocked.

## Initial verified audit findings

1. The app is a React 19 + TypeScript + Vite frontend with an Express server and server-side Google GenAI integration.
2. Existing functions include dual intake, topic generation, story blueprint, storyboard/script generation, automatic de-AI rewrite, script stress test, single-beat alternatives, publish/compliance pack, paradigm library, local project history and GitHub repository integration.
3. The six expert seats are role-routed workflow labels, not six independently running agents. The three-critic stress test is one model call simulating three viewpoints.
4. Project artifacts are stored in browser localStorage. On quota fallback, older project imageDataUrl values after the newest three are stripped from the persisted copy; save failures are not surfaced by App.
5. Downstream artifacts are not consistently invalidated when topics, blueprints or scripts are changed, allowing stale script/publish data to remain attached to a different upstream choice.
6. The /api/studio/* endpoints have no app-level authentication or rate limiting in the inspected source; public deployment exposure and platform-level protections remain unverified.
7. Runtime output is parsed as JSON and cast to TypeScript types, but semantic checks for beat count, timecode continuity, duration and cross-stage consistency are absent.
8. User materials and image-derived observations lack a structured provenance/verification ledger. The image is compressed to 1024px before it is sent to Gemini, differing from the implementation plan's stated original-image strategy.
9. The de-AI detector is a static phrase/rhythm linter, not a validated AI detector. Initial raw script is automatically rewritten before returning and is not retained as a full original version snapshot.
10. GitHub push can update an existing path without a separate overwrite confirmation; exported Markdown is not a complete project backup.

## Evidence and execution boundary

- Source archive inventory and static code inspection: VERIFIED.
- GitHub candidate repository state and six-account-repository default-branch inventory: VERIFIED on main at time of inspection.
- AI Studio project identity (App ID, title, and source-tree observation) matched to ZIP: VERIFIED.
- ZIP-to-current-AI-Studio full file-content parity: UNVERIFIED.
- AI Studio native Settings > GitHub sync state: UNVERIFIED.
- Live deployment matching the uploaded archive: UNVERIFIED.
- Build, lint and unit tests: NOT RUN; dependencies are not included and package.json has no test script.
- No source files, GitHub application repositories, deployments or Project Sources were modified during the initial audit.

## Latest source-repository setup attempt (2026-11-30)

- User approval: RECEIVED for creating a dedicated private `yixiaotian-123/narrativeflow-studio` repository and configuring AI Studio native GitHub sync.
- GitHub account `yixiaotian-123` authentication: VERIFIED via GitHub profile and Mac `gh auth status`; repo scope present; no token value stored.
- Official AI Studio two-way sync workflow: VERIFIED from Google documentation.
- Mac Remote device: initially Online and `gh` available, then subsequent Remote calls timed out with `Timeout - no response from device`; last-seen heartbeat became stale.
- TinyFish browser automation: BLOCKED before run start because wallet balance was -$0.296 USD; no browser session or page mutation occurred.
- Repository creation: NOT DONE. AI Studio Settings changes: NOT DONE. Source push/pull: NOT DONE. App code/deployment: unchanged.
- Detailed execution record: `tasks/NARRATIVEFLOW-STUDIO-001/notes/2026-11-30-source-repository-setup-authorization-and-execution-blocker.md`.

## Next actions

1. Restore Mac Desktop Commander Remote responsiveness; then create the approved private `narrativeflow-studio` repository using the authenticated `gh` session, checking that the name remains unoccupied first.
2. Inspect AI Studio Settings > GitHub for existing binding and pending changes; connect the dedicated repository only after confirming no overwrite risk.
3. Execute first Push and verify the complete source tree and commit; perform a controlled Pull/round-trip check and compare key file contents/Blob SHAs.
4. Record repository URL, visibility, default branch, commit SHA, file inventory, sync status and verification evidence.
5. Separately confirm whether the product remains focused on B站/视频号 1.5–4.5 minute creative brand films or is intended to broaden.
3. Define a representative real creative benchmark and baseline scoring rubric.
4. Prioritize correctness, data preservation and endpoint abuse protection before expanding agent orchestration or adding features.
5. Implement only after explicit approval, using small changes, focused tests and read-back verification.

## Protection

Preserve the uploaded source archive and its SHA-256 baseline. Current editable source is the Google AI Studio Build App linked above; the ZIP is its identified export snapshot. The user has approved creating a dedicated private source repository and configuring AI Studio Settings > GitHub. This approval does not authorize modifying application business code, overwriting existing remote files, changing unrelated repositories, deploying production, or storing API keys/OAuth secrets/tokens/cookies. Before first Push, inspect the sync diff and stop if it proposes overwriting unrelated or newer remote content.
