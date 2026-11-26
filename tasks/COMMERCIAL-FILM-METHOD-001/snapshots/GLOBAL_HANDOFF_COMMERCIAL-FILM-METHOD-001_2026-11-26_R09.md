# GLOBAL HANDOFF — COMMERCIAL-FILM-METHOD-001 — R09

- Task ID: COMMERCIAL-FILM-METHOD-001
- ChatGPT Project: 商业产品短剧创作方法研究与实战（项目名称以当前Project实际显示为准；历史资料亦使用“商业短片创作方法研究与实战”）
- Task name: 商业短片参考视频逆向拆解、跨品类方法提炼与导演制作实战验证
- Original/current chat title: 当前对话标题未从ChatGPT UI读取；旧工作流历史标题为“短剧带货视频skill”（用户曾明确指出该聊天达到长度上限）
- Date: 2026-11-26 Asia/Singapore
- Status: ACTIVE / S04 R0.6 PROMPT MASTER CANDIDATE / SEEDANCE 2.5 SELECTED / READY FOR MODEL ADAPTATION / NO GENERATION YET
- Archive repo: yixiaotian-123/CHATGPT-GLOBAL-STANDARDS
- Archive branch: feat/commercial-film-method-handoff-2026-11-25 (not merged to main)
- Latest previous snapshot: R08
- This snapshot: R09

## 1. Final goal and current workstream
以真实优秀商业短片为样本，逆向拆解故事、人物表演、产品叙事、场景道具、摄影构图、灯光光影、声音剪辑与AI生成执行；提炼跨品类可迁移机制，并以真实拍摄/生成结果验证，形成可执行、可复用、可复盘的商业短片创作能力。

当前主线是 BENCH-REFERENCE-AD-001 的36镜头导演制作研究和真实生成验证。当前已经完成平台无关Prompt母稿；用户明确选择Seedance 2.5。下一步不是继续整理36镜头文档，而是核验Seedance 2.5当前能力、适配现有母稿并开始小批真实生成。

## 2. Task separation — must preserve
### COMMERCIAL-FILM-METHOD-001 (this task)
Owns:
- 参考片完整原片逆向研究、镜头事实/时间码/连续性；
- 导演执行、人物表演、Blocking、场景/道具/产品状态；
- 摄影构图、灯光材质、镜面/空间关系；
- 平台无关Prompt母稿、Seedance 2.5模型适配；
- 真实图片/视频生成、视觉质检、定向修复与复测；
- 导演制作方法的实战验收。

### COMMERCIAL-FILM-CONTENT-001 (separate task)
Owns:
- 商业目标、受众洞察、产品价值与证据；
- 内容引擎选择、创意概念、故事/论证/体验结构；
- 完整文案、对白、旁白、字幕和AV Script；
- 向本Task交付CONTENT_PACKAGE及导演理解确认所需信息。

Do not merge their task records, deliverables or status. Content baseline R0.2.1 is CANDIDATE / NOT_FROZEN / NOT_CROSS_CATEGORY_VALIDATED. The latest content handoff R15 points to the first real content pilot: 紫梅山甜型纯发酵青梅酒. That content task is not the same as this reference-film method/production task.

### AIFILM professional Skill system
Independent professional capability project; can be invoked as specialist interface. Do not merge its code, Skill, schemas, registries or files into this task.

## 3. Confirmed user decisions and requirements
- User selected Seedance 2.5 as the target video generation model. This is VERIFIED as a user decision.
- The user's actual account/interface availability, current official feature limits and prompt syntax for Seedance 2.5 remain UNVERIFIED.
- Do not ask again which model was selected.
- Do not re-open completed 36-shot prompt drafting unless a concrete generation test reveals a defect.
- Prefer action and real production validation over repetitive planning, repeated confirmations or new documents for their own sake.
- Independent professional judgement is required; do not simply agree with initial creative assumptions.
- Preserve exact task split: content answers “what/why/who/story/copy”; method/production answers “how to shoot/generate/direct/verify”.
- Do not call the reference-film prompt package a proven cross-category skill until a real separate-category production validates it.

## 4. Completed baseline — verified from Mac on 2026-11-26
### S04 R0.6 Prompt master
Local path:
`01_参考片逆向研究/BENCH-REFERENCE-AD-001/S04_R0.2_整合设计/S04_R0.6_36镜头平台无关图片与视频Prompt母稿_R0.1.md`

Actual SHA-256:
`5a800384ede880234ce4eb7226eeaab630593c8cc64a2939d34dc0f8800e0aae`

Local validator rerun on Mac:
- 36 unique shot sections PASS
- 36 image/keyframe prompts PASS
- 36 video prompts PASS
- 36 acceptance sections PASS
- mirror holder continuity correction PASS
- S28 reflection geometry remains UNKNOWN PASS
- S36 locked-off camera PASS
- approved AssetVersion gate preserved PASS
- no forced dialogue/lip-sync PASS
- no fabricated model-specific syntax PASS
- no generic missing-lighting fallback PASS
Overall 11/11 PASS.

Each shot contains narrative function, source observation, shot scale/composition/focus, action/performance, blocking, lighting/material, start/end state, continuity and prohibitions. 21 shots use dedicated R0.5 Blocking; remaining 15 use conservative R0.4 contract-derived Blocking. S08 lighting coverage spans all 36 shots.

Local files:
- `S04_R0.6_36镜头平台无关图片与视频Prompt母稿_R0.1.md`
- `S04_R0.5_BLOCKING_SOURCE_ERRATA_R0.2.md`
- `S04_R0.6_PROMPT_MASTER_REVIEW_REPORT.md`
- `validate_s04_r0_6_prompt_master.py`
- `STAGE_RECORD_STAGE10_4_SEEDANCE_2_5_MODEL_SELECTION_2026-11-25.md`
- `GLOBAL_HANDOFF_COMMERCIAL-FILM-METHOD-001_2026-11-25_R08.md`
- `NEW_CHAT_PACKAGE_COMMERCIAL-FILM-METHOD-001_2026-11-25_R02.md`

### Prior research / stages
- S04 R0.3: 36 shots / 9 sequences, structural checks pass.
- S04 R0.4: director review, 40 targeted corrections, 36/36 ShotContract, 36/36 ContinuityContract, 9/9 Sequence, zero findings.
- S04 R0.5: 21 priority shots with dedicated spatial Blocking.
- S04 R0.6: 72 platform-neutral prompts and 36 acceptance sections.
- S07/S08: structured lighting map, source frame manifests, mirror spatial audit, asset manifest candidate.
- S09: remaining 20 shots performance/lighting plans and source-frame review.
- S10: ASR audio extraction and transcript draft only; human audio listening, speaker attribution, lip-sync, music/SFX review remain incomplete.

Historical SHA discrepancy:
Local Stage10-3 record contains old R0.6 SHA `1ad052...`; actual local file and GitHub review report both verify `5a800384...`. Preserve old record, do not rewrite history; R08/Stage10-4 records correction.

## 5. Critical continuity / source truth constraints
- S14 has a light-wood rounded rectangular mirror; S26–S30 use a distinct square handheld mirror.
- S26: husband already holds square mirror offscreen; S27 reveals husband onscreen holding it. No mirror-holder handoff.
- S28 retains mirror-inspection semantics; exact reflection geometry / whether camera strictly photographs mirror reflection is UNKNOWN.
- S29 husband's holding hand remains off-frame.
- S30 husband screen-left, woman screen-right; anatomical left/right hand is UNKNOWN.
- Wardrobe A/B and character identity boundaries must remain consistent with R0.6.
- S36 is a static product hero shot: locked camera, no push-in, no rotation.
- Do not invent source focal length, aperture, lamp model/power/CCT, exact lighting ratios, absolute positions or offscreen actions when unknown.

## 6. Asset, product and audio gates
- Approved visual AssetVersion remains 0.
- Gold tube product identity/category/brand/packaging text/measurements/claims and upload rights are not verified. R0.6 deliberately uses neutral placeholder descriptions.
- Do not upload authentic product imagery to external generation platforms until product identity and third-party upload/publication rights are verified.
- S36 true product shot remains gated; can use a non-branded placeholder for composition-only tests if clearly labelled as placeholder, not authentic product.
- ASR is only a draft transcript. Do not force dialogue, speaker identity or lip-sync until human audio review.
- Actual image/video generation has not happened. No visual-quality pass or finished-film pass can be claimed.

## 7. Next execution — do not add another generic document stage
1. Verify current official Seedance 2.5 documentation and the actual user-facing interface: exact model entry, image/video reference modes, generation workflow, supported duration, aspect ratio, resolution, sound, camera/motion controls and relevant limitations. Use current official sources and distinguish official facts from interface observation.
2. If exact account UI cannot be accessed by tools, ask the user for one screenshot of the model selection/generation panel only after official research; do not ask broad repetitive questions.
3. Create a minimal Seedance 2.5 adapter from R0.6, preserving R0.6 unchanged.
4. Begin small-batch tests on high-risk shots: S14, S26–S30, S17/S19, S35. Use reference assets only where rights allow. Generate still/keyframes first if supported; inspect identity, mirror geometry, screen direction, hand contact, wardrobe and lighting; then test short video motion.
5. S36 waits for authentic product asset and rights gate.
6. For each test, log actual model/version, settings, prompt version, input asset version, result ID/path, observed defect, repair and retest. Distinguish text validation from actual image/video quality.
7. After first small batch, review failures and refine only affected shots; then expand to all 36. Do not regenerate all 36 blindly.

## 8. Original sources / preservation
Mac root:
`/Users/jitaji/Documents/ChatGPT/商业短片创作方法研究与实战/01_参考片逆向研究/BENCH-REFERENCE-AD-001/`

Important retained sources include:
- Original reference video and V1.2-R1 workbook (original workbook is local source; do not assume GitHub binary exists).
- Source frame contact sheets, frame manifests and frame images.
- S04 R0.1–R0.6 historical candidates and validation reports.
- S07 mirror/lighting/asset audit reports and SVG blocking.
- S09 remaining-20 source frames and plan.
- S10 ASR audio, WAV/SRT/JSON/TXT/VTT and stage report.
- Prior stage records and scripts.

Do not delete, overwrite, rename, clean or commit unrelated local work. Preserve historical candidates and uncommitted assets.

## 9. GitHub / registry evidence
Repo: `yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
Branch: `feat/commercial-film-method-handoff-2026-11-25`
Latest observed branch HEAD before this R09 write: `b6761dd4398b14a009e767ccafe45356486bb367`
This branch is not merged to main.

Main branch canonical files read:
- AGENTS.md
- CHATGPT_HANDOFF_POLICY.md
- GLOBAL_STANDARDS.md
- PROJECTS.md
- PROJECT_REGISTRY.md
- registry.json

Important governance findings:
- PROJECT_REGISTRY.md remains canonical human-readable task index; PROJECTS.md and registry.json are shadow/proposed.
- Neither COMMERCIAL-FILM-METHOD-001 nor COMMERCIAL-FILM-CONTENT-001 appears in main registry results read during this handoff.
- Method task README exists and reports ACTIVE, but formal main registry registration is unverified/not found. Content README explicitly reports PROPOSED and not registered. Do not silently register or edit main.
- Existing GitHub Task README files and handoffs are in the feature branch; no merge to main was performed.
- Project Sources were not accessed in this handoff. Do not claim current Project Sources deployment or complete Source readback.

## 10. Evidence status
VERIFIED:
- Local R0.6 file exists and SHA-256 matches above.
- Mac validator rerun 11/11 PASS.
- Stage10-4 record and R08 handoff locally read back.
- GitHub main governance files read; feature branch README/R08/R02 package and stage/report files read back.
- User selected Seedance 2.5 in conversation.

SOURCE_REPORTED:
- Historical original-video and workbook analysis stages, source extraction, previous validations; see stage records and source files.

UNVERIFIED:
- Seedance 2.5 actual account availability and current feature limits.
- Project Sources deployment and readback.
- Authentic product identity/asset/rights.
- Human audio listening and final dialogue.
- Any real generated image/video quality.

PROPOSED:
- High-risk shot batch and adaptation/test sequence.

## 11. Fresh-chat takeover instruction
Take over this same Task ID, not a new task. Read main governance files first, then this R09 handoff, Task README, R08, Stage10-4, R0.6 review report and local R0.6 master/validator. Preserve the separate content task. Do not ask the user to restate Seedance 2.5 or repeat completed work. The next real work is Seedance 2.5 official capability verification and model adaptation followed by actual small-batch generation.
