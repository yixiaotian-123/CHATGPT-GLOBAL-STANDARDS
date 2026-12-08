# R08-A01｜T2只读模型权限诊断

- Task ID：JITAJI-WRITING-001
- 实验：R08-A01 / DEV-01《最后一盏灯》
- 日期：2026-12-08（用户本地日期）
- 状态：OBSERVED_ONCE / T2_BLOCKED_USAGE_LIMIT
- 执行会话：TinyFish保存的ChatGPT Profile（用户表示一直使用该方式；本次工具确认Profile已登录chatgpt.com）
- TinyFish run ID：0cff3b81-bd84-49ad-b66d-65060a55848e
- 运行记录：https://agent.tinyfish.ai/runs/0cff3b81-bd84-49ad-b66d-65060a55848e

## 1. 本次只读诊断结果

- ChatGPT页面显示已登录：是。
- 模型选择器中可见GPT-6.2、GPT-6、GPT-5.6（GPT-5.6标注Leaving on December 23）。
- GPT-6.2在模型列表中显示为当前选中。
- Power/Thinking档位显示High，3 of 3。
- 页面DOM中存在两条屏幕阅读器辅助状态文字：Locked, opens access options；Usage limit reached。两条文字不在正常可见区域（sr-only）。
- 顶栏按钮只显示High（思考档位），不直接显示模型名。
- 本次未尝试发送消息或切换模型，因此没有验证GPT-6.2能否成功完成一次真实生成。

## 2. 对此前判断的修正

- T2-RETRY-05曾观察到保存会话的模型列表仅有GPT-4o、GPT-4 Turbo、GPT-3.5 Turbo，因而记录“GPT-6.2未列出”。
- 本次对同一保存Profile重新做只读诊断，GPT-6.2、GPT-6、GPT-5.6均可见，GPT-6.2显示选中。
- 新证据说明“保存会话持续使用旧模型列表/账号不同”不能继续作为已确认结论。旧观察保留为历史OBSERVED_ONCE，但不再用来断言账号不同或GPT-6.2永久不可见。
- 用户明确表示一直使用该方式；本次工具亦确认该Profile当前已登录chatgpt.com。账号邮箱/身份未读取，也没有必要索取。

## 3. 对T2执行门槛的影响

- 模型列表可见：满足。
- GPT-6.2当前选中：界面状态显示满足，但依据为模型菜单选中状态；实际生成能力未测试。
- High 3/3：满足。
- 无锁定/额度限制提示：不满足。DOM辅助状态仍包含“Locked, opens access options”及“Usage limit reached”。
- 实际生成能力：UNVERIFIED。

**结论：T2仍暂缓提交。** 不因模型可见和选中就忽略明确的额度限制提示；也不将DOM选中属性当作生成成功证据。

## 4. 执行保护

- 未提交T2固定提示词。
- 未生成作品。
- 未切换模型、未降低High档位。
- 未打开access options，不触发升级/付费流程。
- 未执行T3/C3，不启动正式盲评。
- C1、T1、C2原始作品及固定运行包保持不变。

## 5. 下一步

1. 不再让用户重新登录；本次已确认保存Profile当前显示已登录。
2. 不再重复检查模型菜单或点击access options。
3. 等待ChatGPT实际额度恢复后，进行一次低成本只读核验；如果“Usage limit reached/Locked”辅助状态消失，再按固定输入包执行T2。
4. 如果额度恢复状态无法从界面确认，则只有在一次实际生成尝试有明确用户/产品许可且不触发付费/升级时，才可验证；不得自行购买、升级或绕过限制。
5. T2完成后再执行T3、C3；六份作品齐备前不启动正式盲评。

## 6. 证据状态

- VERIFIED：TinyFish只读运行完成；页面已登录；模型列表可见GPT-6.2/GPT-6/GPT-5.6；High 3/3；T2未提交。
- OBSERVED_ONCE：GPT-6.2显示当前选中；DOM存在sr-only锁定与额度提示。
- SOURCE_REPORTED：用户表示一直使用该方式/同一电脑。
- INFERRED：当前T2暂缓是因为额度提示仍在，而不是已有证据证明账号不同。
- UNVERIFIED：GPT-6.2实际生成可用性、额度恢复时间、账号邮箱/身份（未读取）。
- BLOCKED：T2实际生成。
