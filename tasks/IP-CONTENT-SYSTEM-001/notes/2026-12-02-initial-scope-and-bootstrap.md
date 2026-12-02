# 2026-12-02｜系统立项、任务边界与资料接入方案

- **Task ID:** `IP-CONTENT-SYSTEM-001`
- **Project:** `个人IP与企业IP短视频内容中枢`
- **状态：** BOOTSTRAP_IN_PROGRESS
- **来源：** 用户本轮明确要求建立多类型IP短视频内容系统，并要求知识库可与GitHub同步、读取电脑本地IP资料并由GPT归纳底层知识。

## 用户需求
建设一套可服务个人IP、企业IP及其他IP类型的短视频内容系统；建立独立ChatGPT Project、项目指令和Sources；知识库应能与GitHub进行版本化协作；利用电脑中已有IP资料，由GPT读取、分类、分析和提炼底层专业知识。

## 专业判断
- 应建立新的系统级Task，而不是把多个现有IP项目合并。
- 第一阶段应定位为知识驱动的专业内容工作台：IP诊断、定位、内容战略、选题、脚本、导演制作指导、发布与复盘；暂不把它扩张成全自动视频生产/发布软件。
- 知识架构分为核心专业方法库、独立IP档案、案例研究库、工作流/模板、来源索引与版本记录。
- 原始资料、AI摘要、推断、决策和验证结果必须分层；AI总结不能替代原始来源。
- 个人IP、创始人IP、企业IP的档案和商业事实必须独立；共用的是方法，不是身份、定位或事实。
- GitHub建议采用独立PRIVATE知识库仓库；公开Task Hub只记录非敏感Task元数据和交接。
- ChatGPT Project Sources是精选上下文，不应当作GitHub实时镜像。GitHub按需检索与主动写入能力须按实际工具通道分别验证。

## 已识别的既有任务边界
- `RSM-FOUNDER-IP-001`：汝山明创始人IP与商业增长，保持独立。
- `JCH-CULTURE-CONTENT-SYSTEM-001`：匠仓文化内容系统，保持独立。
- `COMMERCIAL-FILM-CONTENT-001`：商业产品短剧创作方法，保持独立。
- `AIVP-AGENT-001`：AI影视专业能力，作为制作能力接口，不合并。
- 《吉他吉导演》是个人IP案例，当前权威注册表未确认其Task正式登记，不在本Task中合并。
- `DOUYIN-AUTO-001`为历史候选自动化系统方向，不接管其平台自动化范围。

## 本轮实际核验
- **VERIFIED:** GitHub Task Hub main治理文件已读取；当前main Commit为`5d7bb1b9d99e0dfbae206ca8cf1a6746588604fc`。
- **VERIFIED:** `PROJECT_REGISTRY.md`当前登记了`RSM-FOUNDER-IP-001`与`JCH-CULTURE-CONTENT-SYSTEM-001`等独立任务。
- **VERIFIED:** Desktop Commander设备在线，设备为macOS。
- **VERIFIED:** Remote配置`allowedDirectories=[]`；本轮未读取本地文件。
- **UNVERIFIED/BLOCKED:** 本地IP资料目录未提供，尚不能盘点或读取。
- **UNVERIFIED:** ChatGPT原生Project尚未创建，Project Instructions和Sources未部署。
- **UNVERIFIED:** 独立PRIVATE知识库仓库尚未创建；当前工具未暴露创建GitHub仓库操作。
- **VERIFIED (official documentation):** ChatGPT Projects支持项目指令、文件Sources和项目专属记忆；GitHub连接按需检索且不创建同步索引，标准GitHub app为只读。参考：
  - https://help.openai.com/en/articles/10169521-projects-in-chatgpt
  - https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt

## 下一步
1. 用户提供IP资料根目录（或指定桌面/文稿/下载中的某个目录），并将该目录加入Remote允许访问范围。
2. 用户在GitHub创建PRIVATE仓库`ip-shortvideo-content-system`并授权后，GPT再创建知识库文件结构。
3. GPT先做只读盘点与来源索引，用户确认后再批量读取和提炼。
4. 生成项目设置指令与首轮Sources启动包，用户在ChatGPT UI创建Project并添加。
5. 用一个个人IP和一个企业/创始人IP进行真实案例验证。
