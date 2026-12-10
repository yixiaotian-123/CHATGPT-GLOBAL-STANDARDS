# AIFILM-ANALYSIS-001｜S074公开原片重建路线与MLX模型就绪度核验

- Task ID: AIFILM-ANALYSIS-001
- 所属Project: AI影视专业 Skill 体系建设
- 日期: 2026-12-10（Asia/Singapore）
- 状态: PUBLIC_SOURCE_IDENTIFIED / MIRROR_HEAD_VERIFIED / SOURCE_DOWNLOAD_STARTED_BUT_NOT_VERIFIED / MLX_QWEN2_CODE_SUPPORT_VERIFIED / MODEL_WEIGHTS_INCOMPLETE / REMOTE_COMMAND_TIMEOUT / NO_MODEL_INFERENCE

## 1. 决策

按用户要求停止围绕本地原片路径反复搜索，改用Blender Foundation公开发行的《Tears of Steel》720p原始MOV恢复输入。保持S074既有25点音画对齐结果，不重新执行对齐或三次ASR空结果测试。

## 2. 公开原片来源

- Blender Foundation官方电影下载页：`https://mango.blender.org/download/`
- 官方页面列出HD 720p MOV（约365MB）。
- 官方影片页面说明《Tears of Steel》为Creative Commons Attribution 3.0，保留片尾署名信息。
- 官方影片下载直链：`https://download.blender.org/demo/movies/ToS/tears_of_steel_720p.mov`。本机HEAD请求返回HTTP 403。
- 南京大学镜像目录：`https://mirror.nju.edu.cn/blender/demo/movies/ToS/`
- 镜像文件：`tears_of_steel_720p.mov`
- 本机对镜像HEAD请求返回HTTP 200，Content-Length 372,178,639 bytes，Content-Type video/quicktime，Last-Modified 2012-09-26 14:26:13 GMT。

历史原片预期SHA-256（来自已验证历史Note）：
`efa9062d9cdb7a338e40ad530dfdf234806743f29ae6a1a136b97ece4e588e8f`

下载尝试：
- 目标临时路径：`/tmp/AIFILM-ANALYSIS-001/S074_REBUILT_FROM_PUBLIC_SOURCE/tears_of_steel_720p.mov`
- 使用curl从南京大学镜像启动下载；初始进度输出到约9%（约35MB）。
- 随后Remote Commander后续命令无响应/超时，设备目录状态显示MacBook-Pro.local Online但Last seen约8分钟。
- **下载是否完成、文件大小、SHA-256、ffprobe元数据均未取得最终回读。**
- 不得把“已启动下载”描述为“下载成功”或“原片已恢复”。

## 3. 现有MLX Audio环境核验

实际使用的虚拟环境：
`/Users/jitaji/Downloads/AI声音克隆_野马/.venv/`

已核验：
- Python 3.12.4
- mlx 0.32.5
- mlx-audio 0.4.8
- transformers 5.26.0
- Qwen2-Audio模块存在：`mlx_audio.stt.models.qwen2_audio`，实际import成功。
- `python -m mlx_audio.stt.generate --help`运行成功，CLI支持`--audio`、`--prompt`和输出文件。
- 这是可复用的本地MLX推理代码环境，不需重装MLX或mlx-audio。

官方MLX-Audio Qwen2-Audio文档明确支持音频描述、环境声音分类、音乐理解及通用音频理解，示例Prompt包括“Describe the environmental sounds in this clip.”。

## 4. 模型权重现状

目标模型：
`mlx-community/Qwen2-Audio-7B-Instruct-4bit`

Hugging Face模型仓库实际文件清单显示：
- `weights.safetensors`：6,562,540,479 bytes（约6.56GB）。
- 其余config/tokenizer文件已在本地缓存。
- 本地Hugging Face cache中存在3个同一LFS SHA前缀的`.incomplete`权重片段，大小分别为67,104,977、587,202,560、2,078,859,136 bytes。
- 不将这些片段简单相加为已完成权重；没有完整`weights.safetensors`文件。
- 当前模型不能运行推理，尚未进行模型加载或音频分析。

注意：MLX-Audio README曾写约4.2GB，但当前Hugging Face仓库实际文件大小显示6.56GB。执行时以仓库实际文件大小为准。

Mac硬件历史审计显示64GB RAM、内部1TB磁盘；本轮由于Remote命令超时，未核验当前可用磁盘空间。

## 5. 当前判断

优先路线仍是本地Qwen2-Audio 7B 4-bit：
- 现有mlx-audio 0.4.8已经包含目标模型实现，避免安装另一套框架。
- Qwen2-Audio适合对16.916667秒S074片段进行音频描述、环境声音识别和通用声音问答；不局限于ASR。
- 模型输出只作为声音事件候选，不能自动升级为VERIFIED；需结合既有声学事件、时间码及人工听觉确认。
- 不再重复Whisper medium、faster-whisper等ASR空结果测试。

## 6. 下一步

1. 恢复Mac Remote可响应状态，读取临时下载进程和文件状态。
2. 若下载已完成，核对文件大小与历史原片SHA-256；只有SHA一致才视为原片精确恢复。
3. 从原片时间444.875秒提取16.916667秒S074音轨，核验WAV参数和历史SHA `a3295d0bd5812637030ac3a933bdd7d6278994413c3d00e865cd1cdc3ef9ea56`。
4. 检查当前可用磁盘空间。
5. 由于完整模型权重为6.56GB且本地缓存不完整，需在启动完整权重下载前取得用户明确许可；不擅自开始多GB下载。
6. 获得许可并下载完成后，使用音频单模态Prompt执行声音语义分析；先输出分层声音事件、时间范围、声学依据和不确定性，再与既有25个onset候选及画面逐点对照。
7. 若Remote恢复受阻，转为在对话中说明最小连接要求；不重新要求用户自行定位原始文件。

## 7. 保护与状态

- 不修改历史原片、历史WAV、复核MP4、25点对齐表、S077记录或Shot Register。
- 不上传原片或音轨到第三方平台。
- 不修改main，不合并/迁移当前Task分支。
- S077仍UNRESOLVED；Shot Register V0.3仍PROVISIONAL_NOT_FROZEN；Method V0.2仍PROPOSED_NOT_FROZEN。
- 本Note记录的是公开源恢复路线与运行环境就绪度，不代表S074声音语义分析已完成。
