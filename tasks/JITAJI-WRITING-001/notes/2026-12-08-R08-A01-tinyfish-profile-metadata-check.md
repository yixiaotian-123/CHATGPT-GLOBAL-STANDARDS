# R08-A01｜TinyFish保存登录会话元数据核验

- Task ID：JITAJI-WRITING-001
- 日期：2026-12-08
- 状态：OBSERVED_ONCE / ACCOUNT_IDENTITY_UNVERIFIED
- 目的：核对T2-RETRY-05使用的TinyFish ChatGPT登录Profile元数据，避免把同一台电脑误当作同一浏览器登录状态。

## 实际观察

- TinyFish list_profiles返回默认Profile名称“Default”，profile_id仅用于内部执行。
- 该Profile的signed_in_sites中包含chatgpt.com，claimed_at为2026-11-28T14:52:02Z。
- Profile记录显示ChatGPT站点曾被声明为已登录，且相关Cookie曾保存；这不证明当前Cookie仍有效，也不显示实际登录的ChatGPT账号或邮箱。
- 当前保存Profile元数据不提供账号身份字段，因此无法仅凭“同一台电脑”确认它与用户平时使用GPT-6.2的账号相同。
- 用户反馈：“应该是一样的吧，都是在同一个电脑使用的。”记录为SOURCE_REPORTED（用户基于同一电脑使用作出的判断），不是账号身份验证。
- 结合T2-RETRY-05模型列表缺少GPT-6.2，保存会话与当前聊天运行环境存在差异；差异原因仍UNVERIFIED。

## 边界与下一步

- 不向用户索取密码、验证码或Cookie。
- 不尝试绕过Browser安全策略读取当前ChatGPT标签页。
- 如需确认登录身份，需由用户在TinyFish为该保存会话打开的ChatGPT登录页面中自行完成登录/确认；用户确认愿意重新校准登录会话后，才启动Profile setup流程。
- 重新保存后再做一次低成本模型列表核验；只有GPT-6.2可实际选择且High可用，才执行T2。
- 不换模型、不降档、不购买/升级、不执行T3/C3，不启动盲评。
