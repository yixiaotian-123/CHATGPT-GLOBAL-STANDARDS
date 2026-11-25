# PROJECTS.md — Project and Task Navigation

**Purpose:** Human-readable entry point to independent ChatGPT Projects and Tasks.

## Source of truth
- `registry.json` is the machine-readable Task registry for this Task Hub.
- The existing `PROJECT_REGISTRY.md` remains the legacy/shared governance registry during transition and must not be overwritten or silently replaced.
- A mismatch between the two registries is a reconciliation task, not permission to guess. Prefer the most recent directly verified record and preserve the discrepancy.

## Registered Tasks at bootstrap
| Task ID | Project / Task | Current evidence |
|---|---|---|
| `GLOBAL-HANDOFF-OPS-001` | 全局任务交接中枢运行能力审计与闭环完善 | Existing handoff R31 / Stage32; current registry pointers must be revalidated before continuation |
| `CHATGPT-GLOBAL-001` | Original account-wide governance deployment | Historical handoff exists; current active state requires review |
| `AIVP-AGENT-001` | AI电影导演与跨平台视觉制作总监 | Existing repository: `yixiaotian-123/AIFILM-SKILL-001` |
| `JT-GUEST-ZCY-001` | 匠心Talk｜张超元嘉宾任务 | Existing task-specific handoff |
| `JT-GUEST-LX-001` | 匠心Talk｜雷旭嘉宾任务 | Existing task-specific handoff; current registry is authoritative |
| `RSM-FOUNDER-IP-001` | 汝山明｜李可明创始人IP与商业增长 | Existing task-specific handoff |
| `AI-AUTO-EDIT-V2-001` | AI自动剪辑专业 Skill 与真实商业影片实战 | PROVISIONAL; do not treat as confirmed until user confirms |

See `registry.json` for structured metadata and `PROJECT_REGISTRY.md` for the pre-existing shared registry.

## Operating rule
A Project may contain multiple independent Tasks. Each Task gets its own directory under `tasks/<TASK-ID>/`. Do not merge Tasks because they share a Project, customer, repository, or conversation.
