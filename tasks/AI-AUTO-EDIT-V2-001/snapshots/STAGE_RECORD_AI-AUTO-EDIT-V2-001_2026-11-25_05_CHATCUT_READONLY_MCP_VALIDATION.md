# AI-AUTO-EDIT-V2-001｜阶段记录 05：ChatCut 0.10.12只读MCP验证

- 日期：2026-11-25
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- ChatGPT Project：AI自动剪辑项目
- 本地记录：项目文档/ChatCut_0.10.12只读MCP验证记录_20261125.md
- 本地SHA-256：8b9fed518aace560df8966fbdc738de7fae1e0bfd579b4c43c7ac16b2e5c14fc
- 验证性质：真实本机MCP协议只读调用；没有编辑或修改项目。

## 1. MCP连接

- 本机ChatCut包装器成功启动MCP server。
- JSON-RPC initialize成功，协议版本2025-03-26。
- tools/list成功，实时返回80项工具；本机缓存mcp-tools-cache.json为73项，存在差异，后续以实时结果为准。
- list_projects成功，返回7个项目。
- get_active_project成功，projectId=null；当前没有活动项目。

## 2. 指定隔离测试项目读取

- 项目：AI自动剪辑_MCP集成验证_只读测试_20261124
- ID：235aae61-deed-458d-b15f-d6dfa19c990c
- 项目说明明确限定只用于MCP只读集成验证，未经授权不得导入素材、剪辑、修改或导出。
- validate_project：status=valid；schemaVersion=50；checkedFiles=18；checkedBytes=22038；issues=[]；incomplete=false；工具声明没有更改任何文件。
- read_project：成功；16个视频素材；visible=16、hidden=0；活动时间线1920x1080@30fps；1条视频轨、0条音频轨；durationFrames=0。
- browse_assets：成功；16个视频资产，C2335.MP4至C2352.MP4，均标记ready；4K；desktopRegistered=true，但desktopObserved=not-probed，不能据此断言源文件已解码。
- manage_timelines(action=list)：成功，唯一时间线Timeline。
- preview_timeline(views=[timeline])：成功，返回0帧/0秒/0个placed entries；证明空时间线结构读取，不证明画面渲染或音频预览。
- 没有调用target_project、inspect_asset、viewer/clip/sound预览、push_asset、timeline编辑或export。

## 3. 结果边界

### VERIFIED
- MCP服务启动、协议初始化、工具发现、项目枚举、活动项目查询成功。
- 指定本地项目可通过projectId直接读取，无需切换/打开项目。
- 项目元数据验证、素材池元数据、时间线列表与空时间线结构读取成功。

### UNVERIFIED
- 当前对话工具环境是否直接暴露ChatCut MCP工具；本轮是通过Remote Desktop在本机启动MCP stdio进程验证。
- 测试项目16个源媒体文件的实际解码/读取；sourceAccess仍not-probed。
- 有内容时间线的真实画面渲染、声音预览、导出。
- 完整时间线编辑、保存、重开、撤销和端到端Codex自主剪辑。
- 当前7个项目中未发现明确命名为艺特实业的ChatCut项目。

### NOT DONE
- 未创建新项目、未打开或切换现有项目。
- 未导入/删除/修改素材，未编辑时间线，未导出。
- 未触碰艺特实业原始素材。

## 4. 下一步
- 按R03原定P1继续完成全球成熟方案研究、源码/官方API/Skill/MCP实战验证与复用决策，不以本次MCP只读通过替代完整技术选型。
- 进入艺特实业实战前，先指定或经用户批准创建独立ChatCut项目；原始素材只读。
- 如需帧级抽检，先确认素材与范围；inspect_asset联系表会写入项目workspace，不能视为零写入。
