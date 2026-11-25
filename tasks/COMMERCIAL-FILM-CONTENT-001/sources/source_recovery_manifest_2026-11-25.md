# COMMERCIAL-FILM-CONTENT-001｜原始资料恢复与GitHub同步清单

- 核验日期：2026-11-25
- 目标仓库：`yixiaotian-123/CHATGPT-GLOBAL-STANDARDS`
- 分支：`feat/commercial-film-method-handoff-2026-11-25`
- Task：`COMMERCIAL-FILM-CONTENT-001`（PROPOSED，尚未正式登记）
- 本清单区分原始二进制、原始文档文本、工作簿文本提取、AI整理资料和仅发现线索；不能将文本提取等同于原始文件归档。

## 1. 已写入GitHub的原始项目Markdown

以下文件从GPT Project文件中重新检索并写入 `sources/recovered_from_gpt/`。它们是Project源文件内容副本，不是AI重写：

| 文件 | GitHub路径 | 状态 |
|---|---|---|
| 02_历史需求与方法基线.md | `sources/recovered_from_gpt/02_历史需求与方法基线.md` | RECOVERED_TEXT_WRITTEN |
| 03_来源索引与部署清单.md | `sources/recovered_from_gpt/03_来源索引与部署清单.md` | RECOVERED_TEXT_WRITTEN |
| 04_当前对话交接快照_2026-11-25_R0.1.md | `sources/recovered_from_gpt/04_当前对话交接快照_2026-11-25_R0.1.md` | RECOVERED_TEXT_WRITTEN |
| 07_跨品类商业短片候选方法框架_R0.1.md | `sources/recovered_from_gpt/07_跨品类商业短片候选方法框架_R0.1.md` | RECOVERED_TEXT_WRITTEN |
| 08_项目部署与验收清单.md | `sources/recovered_from_gpt/08_项目部署与验收清单.md` | RECOVERED_TEXT_WRITTEN |

## 2. 已恢复并同步的原始视频

- 原始文件：`stodownload.mp4`
- GPT Library位置：`/全领域专家/stodownload.mp4`，7,707,612 bytes
- Mac本地原件：`/Users/jitaji/Downloads/stodownload.mp4`
- 原始视频SHA-256：`f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635`
- ffprobe：720×1280，24fps，104.441905秒
- GitHub路径：`sources/original_media/stodownload.mp4`
- GitHub提交：`d9f6a15a664cf3110151060beb2249a50e37a5b3`
- 状态：VERIFIED_ORIGINAL_BINARY_SYNCED

另发现一个不同文件 `stodownload (1).mp4`：13,692,139 bytes，576×1024，30fps，115.587秒，SHA-256 `c9b9babff8974cd3003f6e994e9387bd6a142da7dfa8645f9e0d9a8bbfb7b7c3`。它与本任务原片参数不符，不作为本任务参考视频原件，不覆盖上述原片。

## 3. 已同步的可搜索文本提取（非原始二进制）

| 原始来源 | GitHub文本副本 | 状态 |
|---|---|---|
| V1.1全华文内容战略RTF | `sources/extracted_text/全华文内容战略与文案创作专项总指令_V1.1_文本提取.md` | EXTRACTED_TEXT_SYNCED |
| 为什么喝青梅酒？PDF | `sources/extracted_text/为什么喝青梅酒_文本提取.md` | EXTRACTED_TEXT_SYNCED |
| 从侵泡到发酵PDF | `sources/extracted_text/从侵泡到发酵_文本提取.md` | EXTRACTED_TEXT_SYNCED |
| 视频逆向导演执行拆解V1.0 XLSX | `sources/extracted_text/视频逆向导演执行拆解_V1.0_工作簿文本提取.md` | EXTRACTED_TEXT_SYNCED |
| 视频逆向导演执行拆解V1.1 XLSX | `sources/extracted_text/视频逆向导演执行拆解_V1.1_含字幕校对_工作簿文本提取.md` | EXTRACTED_TEXT_SYNCED |
| 视频逆向导演执行拆解V1.2-R1 XLSX | `sources/extracted_text/视频逆向导演执行拆解_V1.2-R1_动作事实修订_工作簿文本提取.md` | EXTRACTED_TEXT_SYNCED |

注意：工作簿提取副本是工作表内容的文本化呈现，不能替代Excel原件、格式、公式、图片、单元格类型或完整结构。PDF/RTF文本提取也不能替代原始二进制。

## 4. 原始二进制归档状态

### 4.1 已完成GitHub原始二进制同步

| 文件 | GitHub路径 | SHA-256 | 状态 |
|---|---|---|---|
| `stodownload.mp4` | `sources/original_media/stodownload.mp4` | `f4aa837e777e80ff0a7ab25358e67c124c098999670c43f9bd595f494d430635` | VERIFIED_ORIGINAL_BINARY_SYNCED |
| `全华文内容战略与文案创作专项总指令 V1.1｜高智能精简版.rtf` | `sources/original_media/全华文内容战略与文案创作专项总指令 V1.1｜高智能精简版.rtf` | `3e5e87aff05e08b8b49a92677c47e9c7cb6cea1f630079c07264d2da52996fa8` | VERIFIED_ORIGINAL_BINARY_SYNCED |
| `为什么喝青梅酒？.pdf` | `sources/original_media/为什么喝青梅酒？.pdf` | `8fb1e5525d7b6539d1a822878dbc47ee7a8a4fba5ad6c76c590c4b217b5cb32e` | VERIFIED_ORIGINAL_BINARY_SYNCED |
| `从侵泡到发酵.pdf` | `sources/original_media/从侵泡到发酵.pdf` | `a98132cb30d6617fb763e29593c96fe678daaab4b61b93863e73a87663ab8940` | VERIFIED_ORIGINAL_BINARY_SYNCED |

以上三份新增原件来自Mac桌面/微信本地副本。Mac源文件SHA与ChatGPT当前挂载附件SHA完全一致；Git提交后已核验文件进入建设分支Git tree，推送成功。

### 4.2 仍有原始字节，但本轮尚未同步

| 文件 | 当前来源 | SHA-256 | 状态 |
|---|---|---|---|
| `视频逆向导演执行拆解_V1.0.xlsx` | 当前会话挂载文件 | `42e3d36bc616ae8a50963e93dba020f1e0e28e0ad50369de814133d09b28bc54` | SOURCE_BYTES_AVAILABLE_NOT_SYNCED |
| `视频原片36镜头关键帧联系表.png` | 当前会话挂载文件 | `902fa9d57c561eb70d72997a1cee7dc7354e4be7d3ad6ed17d4d140f06bf0348` | SOURCE_BYTES_AVAILABLE_NOT_SYNCED |
| `DSC00002.JPG` | 当前会话挂载文件/GPT Library | `96bc342af51c436314ba025796f4b7b75fbe039c30c4f484d9e093197b4d64a2` | SOURCE_BYTES_AVAILABLE_NOT_SYNCED |

ChatGPT当前执行容器可读取以上三份二进制，但Mac Remote执行环境不能直接访问容器的`/mnt/data`；本轮未找到这三份文件的Mac本地原件。GitHub文本API不支持二进制上传，未采用伪装文本、损坏文件或超大Base64文本提交的方式。故明确保留为未同步。

## 5. 尚未恢复到原件的独立素材

- `_shot_v1_01.png` 至 `_shot_v1_36.png`：来源索引曾记录36张镜头图，但本轮没有恢复到各自原始文件字节。
- `_kf_001.png` 至 `_kf_061.png`：来源索引曾记录61张关键帧图，本轮未恢复到各自原始文件字节。
- 当前只恢复到36镜头联系表，不代表已恢复全部97张独立图片。
- 原始历史聊天“商业短片文案框架/商业内容策划与故事创作”完整全文：历史检索未找到，不能用摘要冒充。

## 6. Mac/Git工作区保护说明

- 发现原Mac TaskHubMirror主工作区存在预先未提交/冲突状态（包括CHANGELOG.md、PROJECT_REGISTRY.md、README.md等UU状态）。本轮未清理、覆盖、解决或提交这些既有变更。
- 为同步原始视频，使用独立临时Git worktree：`/tmp/CHATGPT-GLOBAL-STANDARDS-commercial-film-sync`，仅提交本Task的 `stodownload.mp4`。
- 建设分支已推送；main未修改。
- 当前分支最新提交：`d9f6a15a664cf3110151060beb2249a50e37a5b3`。

## 7. 下一步

1. 通过可用的文件传输通道，将ChatGPT容器内三份剩余原始附件（V1.0 XLSX、36镜头联系表PNG、DSC00002.JPG）转入GitHub写入工作区；当前Mac本地搜索未找到对应文件。
2. 搜索/恢复36张shot图与61张关键帧图；若GPT中仅剩联系表而无独立图片字节，则如实标记缺失。
3. 对所有原始文件完成GitHub回读及SHA-256比对后，才可将Source Archive标记为COMPLETE。


## 8. Stage18用户新增实物标签照片（2026-11-25）

| 文件 | 内容 | 尺寸 | 大小 | SHA-256 | GitHub原始二进制状态 |
|---|---|---:|---:|---|---|
| `DSC00002(1).JPG` | 紫梅山甜型750ml瓶身正面 | 2048×1151 | 118,755 bytes | `96bc342af51c436314ba025796f4b7b75fbe039c30c4f484d9e093197b4d64a2` | NOT SYNCED；与既有`DSC00002.JPG`记录SHA相同，是同一字节文件的重传 |
| `IMG_0140.jpg` | 紫梅山甜型750ml瓶身背标近照 | 2048×1536 | 786,264 bytes | `6b3dda430ba1a5a217846652c7bedbaadb4cd645d34c24b38ad2b2cf693c4d0a` | NOT SYNCED；本轮新增原始附件 |

两张原始照片仍由当前ChatGPT对话附件持有；本轮仅将文件元数据与SHA-256登记到本清单及Stage18核验文件。未将二进制上传GitHub，也未部署到ChatGPT Project Sources。实物标签核验见`artifacts/紫梅山甜型纯发酵青梅酒_实物标签核验补充_R0.4.md`。
