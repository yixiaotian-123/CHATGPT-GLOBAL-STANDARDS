# AI-AUTO-EDIT-V2-001｜阶段记录 08：OpenFilm既有安装状态更正

- 日期：2026-11-25
- Task ID：AI-AUTO-EDIT-V2-001（PROVISIONAL）
- ChatGPT Project：AI自动剪辑项目
- 本地更正记录：项目文档/OpenFilm本机既有安装与项目状态核验_更正记录_20261125.md
- 本地SHA-256：b4cf13b1aa366de839c1f0a7f5d42ce476c4b50edcd0ecfc830b57fbf40dc8e7
- 更正对象：Stage04与V1.0初版中“未发现OpenFilm Skill”的记录。

## 1. 更正原因
初次P0路径扫描没有检查项目根目录下的 .agents/skills/openfilm，导致记录不完整。保留历史快照，不覆盖Stage04；以本次现场证据更正。

## 2. VERIFIED本机状态
- /Applications/OpenFilm.app版本0.4.1。
- CLI位于用户npm npx缓存，package版本0.4.1，MIT，Node >=22.2。
- 项目级Skill：/Users/jitaji/Documents/ChatGPT/AI自动剪辑项目/.agents/skills/openfilm/SKILL.md。
- openfilm doctor成功，Nothing to fix。
- macOS 15.7.7 arm64；Node 26.0.0；FFmpeg/FFprobe 8.0.1；Apple M2 Max。
- VideoToolbox H.264/HEVC/ProRes编码、VideoToolbox解码。
- Studio 0.4.1，127.0.0.1:4747。
- OpenFilm项目目录存在2个项目，.film目录合计13.7MB。
- openfilm-intro含film.html、s1-s7镜头页、视频/旁白/BGM/SFX等。
- 未命名项目film.html为空白骨架。

## 3. 重要限制
- doctor通过只证明本机运行环境和Studio服务可用；未证明真实全帧播放、渲染、声音同步、4K商业成片或外部NLE工程往返。
- openfilm-intro与未命名项目都是既有项目，本轮只读，没有打开、切换、修改或导出。
- OpenFilm的film.html是Web Film格式，不是Resolve/Premiere原生工程。
- 不得把OpenFilm Skill直接当作适合所有实拍商业影片的通用NLE。

## 4. V1.0报告已更正
- OpenFilm已安装，故不再列为待安装工具。
- “不安装OpenFilm”改为“不安装/升级OpenFilm（已存在）；不触碰既有项目”。
- 本机安装/doctor/Studio/项目目录：VERIFIED。
- 真实播放/渲染/编辑闭环：UNVERIFIED。

## 5. 下一步
1. 不修改openfilm-intro及未命名项目。
2. 如需实测，先由用户指定独立新项目或明确授权使用空白“未命名”项目。
3. 先用合成素材验证确定性帧渲染、音频同步、4K输出与Studio编辑回读。
4. 通过后才考虑艺特实业工作副本；原始素材保持只读。
