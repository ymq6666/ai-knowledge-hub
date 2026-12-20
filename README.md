# AI Knowledge Hub · AI 个人知识中枢

[English](README.en.md) | 版本 v1.0.1 | MIT License

让 AI 长期协作不必每次从零开始：按需检索、任务接续、增量归档、模型调度与质量控制。

这是一个平台无关的 Agent Skill，附带 ChatGPT、Google Drive 和 Dot 适配规范。它不是独立应用、后台服务或自动安装程序。

## 核心机制

| 模块 | 作用 |
|---|---|
| K0–K3 知识分层 | 索引、当前有效知识、专题资料、历史档案 |
| L0–L3 任务分级 | 快速模式优先，复杂任务按需升级 |
| 知识状态 | ACTIVE、DRAFT、SUPERSEDED、ARCHIVED、CONFLICT |
| 任务接续 | 保存目标、约束、进度、阻塞及下一步 |
| 质量治理 | 工具验证、根因排查、局部变更、回退 |

## 快速开始

1. 下载仓库 ZIP 或克隆仓库。
2. 支持 Agent Skills 的平台：按平台实际安装方式导入本目录，保留 `SKILL.md` 及其相对路径依赖。
3. ChatGPT：按 [部署指南](adapters/chatgpt.md) 配置项目指令、数据源及可用的维护机制；如有原生 Skill 导入入口，可使用该入口。上传 ZIP 本身不保证全局生效。
4. 发送以下初始化指令：

> 请根据 AI Knowledge Hub 初始化我的个人知识中枢。先检查已有配置及实际权限，优先复用资源，按需询问关键问题，完成实际验收，不虚构执行结果。

已有知识库可改为：请增量优化现有知识中枢，先审计后变更，不重构。

## 日常使用

直接提出任务即可，无需固定口令。默认快速模式，复杂任务才建议升级。支持 INIT、MIGRATE、OPTIMIZE、MAINTAIN、RUN 五种意图。

## 文件导航

- [核心 Skill](SKILL.md)
- [初始化与迁移](references/setup.md) · [知识管理](references/knowledge.md) · [任务接续](references/continuity.md)
- [模型调度](references/routing.md) · [质量治理](references/governance.md)
- [ChatGPT](adapters/chatgpt.md) · [Google Drive](adapters/google-drive.md) · [Dot](adapters/dot.md)
- [配置模板](templates/) · [验收测试](tests/acceptance.md)

## 能力边界

Skill 不授予额外权限，不保证自动读取所有聊天、跨会话持久化、后台归档或自动切换模型。功能依赖实际平台、授权及配置。无写权限时输出待归档内容；无法核验时明确标记。没有实测，不承诺额度节省比例。

## 隐私与验证

不要将真实个人知识、账号、密钥、私有链接或聊天导出提交至公开仓库。当前版本是规范和模板发行版，目标平台部署尚未验收；安装后运行验收测试。项目与 OpenAI 或 Google 无官方隶属关系。

欢迎通过 Issue 提交脱敏的复现步骤。参见 [贡献指南](CONTRIBUTING.md)、[安全说明](SECURITY.md)、[更新记录](CHANGELOG.md) 和 [许可证](LICENSE)。

## 安装路径与验证
- ChatGPT 原生 Skill：仅在账户实际提供导入入口时使用完整 Skill 目录或平台要求的 ZIP；安装后验证触发与引用读取。
- ChatGPT 手动配置：按 [部署指南](adapters/chatgpt.md) 合并全局和项目指令，并绑定实际知识来源；无需安装 Skill 或 GitHub 连接。
- Codex CLI：如当前版本支持用户级 `~/.agents/skills/`，可执行 `git clone https://github.com/ymq6666/ai-knowledge-hub.git ~/.agents/skills/ai-knowledge-hub`，重新启动会话后检查技能列表。其他平台按其官方安装规范操作。
- 使用 [测试数据](tests/fixtures/) 执行 [验收](tests/acceptance.md)。静态检查：`python -m pip install PyYAML`，然后 `python scripts/validate.py`。静态通过不代表平台运行通过。
- 安装前核对当前官方说明：[Agent Skills 规范](https://agentskills.io/specification)、[Codex Skills](https://developers.openai.com/codex/skills)、[ChatGPT Projects](https://help.openai.com/en/articles/10169521)。
