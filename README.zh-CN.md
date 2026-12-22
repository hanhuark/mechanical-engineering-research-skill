# 机械工程科研技能集

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

本项目包含六个面向传热、流体力学和热系统设计的 AI 技能，可用于设计实验、审查 CFD 模型、分析测量数据、制作科研图表和核查论文证据。研究者提出科学问题，独立检验结果，并对结论负责。

[快速安装](#快速安装) · [试用示例](#试用示例) · [选择技能](#选择技能) · [投稿前检查](#投稿前检查) · [工作流命令](#工作流命令)

## 试用示例

**问题明确时，可以直接分析。** 下面的模拟案例只需手算即可核对。

> 一张结霜平板的图像中，板面区域有 1,000 个像素。模型漏掉了 60 个结霜像素，同时把 60 个无霜像素误判为结霜。预测的结霜覆盖率与实测值完全一致。这能说明分割准确吗？请给出计算过程。

两类误差在计算覆盖率时相互抵消，覆盖率绝对误差为 |60 − 60| / 1,000 = **0**。但分类错误的像素占 (60 + 60) / 1,000 = **12%**。要判断霜层分布，还需分别检查漏检和误检的位置。若研究目标是统计冰晶数量或测量尺寸，则需要用逐个标注的冰晶单独验证这些指标。

**问题较宽泛时，先明确研究设计。** 例如，向主技能提出以下要求。

> 广泛调研池沸腾文献，用表格总结主要发现。

第一轮会询问综述要支持什么决策、需要从每篇论文中提取哪些信息、每一行代表什么，以及是否优先关注某些课题组、作者、年份或出版机构。后续问题根据你的回答调整。

如果目标是设计池沸腾实验台，可以考虑每套装置占一行，以下各项分别列出。

| 类别 | 待提取信息 |
| --- | --- |
| 证据来源 | 论文、页码或图号，以及经核实描述同一装置的补充材料或学位论文 |
| 加热器 | 有效加热面尺寸及单位、类型、材料、安装方向 |
| 工况 | 工质、压力、过冷度或饱和条件 |
| 测温 | 传感器类型及位置、表面温度推算方法、论文报告的不确定度 |

热电偶是传感器，利用埋入式测点外推表面温度是推算方法。分列两者便于比较不同装置。应区分“未提供”“无法获取来源”和“不同来源描述有冲突”。

访谈**最多三轮**，每轮先提问，等你回答后再继续。设计明确后可提前结束。随后，AI 汇总具体方案，接受修订，等你**明确确认**后才开始检索或分析。确认不计入三轮问答。研究目的仍不明确时，由你决定下一步。[访谈指南](skills/mechanical-engineering-research/references/human-directed-research.md)还提供数据分析、绘图和写作示例。

## 快速安装

插件名为 `thermal-fluid-research-workflow`，主技能名为 `mechanical-engineering-research`。选择一种安装方式即可。

### OpenAI Codex

克隆仓库并在 Codex 中打开仓库根目录。

```bash
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
cd mechanical-engineering-research-skill
```

输入 `$` 并选择 `mechanical-engineering-research`，或在请求中直接写明技能名称。若要在自己的项目中使用，可让 `$skill-installer` 从本仓库的 `skills/` 目录安装六个技能，或按需安装其中一个。手动安装时，请将[完整技能文件夹](skills/)复制到项目的 `.agents/skills/` 目录。仓库内的[适配文件](.agents/skills/)依赖相对路径，单独复制无法包含完整指南。详见 [Codex 技能文档](https://developers.openai.com/codex/skills/)。

### Claude Code

克隆后，从仓库的上级目录运行以下命令，在[本次会话](https://code.claude.com/docs/en/cli-reference)中加载插件。

```bash
claude --plugin-dir ./mechanical-engineering-research-skill
```

例如，可用 `/thermal-fluid-research-workflow:me-cfd-review` 审查 CFD 算例。其他环境请参阅[兼容性说明](docs/HARNESS_COMPATIBILITY.md)、[Antigravity](docs/ANTIGRAVITY.md) 和 [MorphMind](docs/MORPHMIND.md)。

更新前先保存本地修改。在干净的仓库根目录运行 `git pull --ff-only`，另行复制的技能需单独更新。用 `git rev-parse HEAD` 记录版本，并检查实际加载的副本。

## 选择技能

| 技能 | 适用任务 |
| --- | --- |
| [mechanical-engineering-research](skills/mechanical-engineering-research/SKILL.md) | 研究设计、文献比较、跨领域分析、投稿前技术审查 |
| [thermal-fluid-analysis](skills/thermal-fluid-analysis/SKILL.md) | 守恒关系、关联式适用范围、实验不确定度、CFD 验证和设计权衡 |
| [research-data-analysis](skills/research-data-analysis/SKILL.md) | 实验设计、可复现的数据处理、绘图和机器学习评估 |
| [research-schematic-design](skills/research-schematic-design/SKILL.md) | 可编辑的实验装置图、机理图和图文摘要 |
| [research-result-verification](skills/research-result-verification/SKILL.md) | 核对原始结果、标定、单位和受影响的论文数据。 |
| [research-slide-design](skills/research-slide-design/SKILL.md) | 学术报告、海报、幻灯片和讲稿 |

主技能和两个分析技能均支持研究访谈。实际能使用的工具和数据取决于运行环境及授权。配套的 [Scientific Writing Skills](https://github.com/hanhuark/scientific-writing-skills) 提供文献综合、论文润色、作者访谈式修改、项目申请和审稿回复支持。研究访谈可单独运行。旧版写作命令请查阅[迁移指南](https://github.com/hanhuark/scientific-writing-skills/blob/main/docs/MIGRATION.md)。

## 研究者的职责

1. **决定研究方向。** 研究目的、核心概念和假设由研究者确定。探索性研究可以从开放问题出发。研究者决定是否采纳 AI 提出的比较方案或解释。
2. **独立判断结果。** 研究者应能解释方法、识别失效条件并为结论提供依据。进入陌生领域时，可先借助教材、原始论文和可手算的例题学习。多个 AI 得出一致答案仍需独立验证。

文献表格应能追溯到出处，计算应能核对输入和单位，图表应能追溯到数据和脚本。区分已经完成的检验与仍待核实的事项。详见[流程图](README.md#workflow)和[可编辑源文件](assets/workflow.mmd)。

## 投稿前检查

> 对照分析脚本、原始数据表、图件和拟发布的数据集审查论文。优先列出可能改变结论的问题，说明位置、受影响的结论及解决问题所需的证据。保留原稿不变。

[投稿前技术审查](skills/mechanical-engineering-research/references/presubmission-technical-audit.md)涵盖几何尺寸、标定、能量平衡、模型输出、跨仪器时间关系、转变判据、数据发布和创新性等。每项注明“已通过”“待核实”或“不适用”。例如：

- [图像测量](skills/mechanical-engineering-research/references/model-verification-and-ml-credibility.md)需区分图像裁剪范围、物理测量区域和各指标的有效像素，并追溯训练与测试图像来自哪些实验。
- [声发射分析](skills/mechanical-engineering-research/references/acoustic-emission-sensing.md)应先检查采集死时间、连续波形及独立的起始判据，再解释撞击率平台。
- [标定更正](skills/mechanical-engineering-research/references/result-change-and-construct-audit.md)后应从原始数据重新计算，并核对所有受影响的图表和结论。

可使用[证据清单](skills/mechanical-engineering-research/assets/templates/claim-evidence-ledger.csv)和[复现信息模板](skills/mechanical-engineering-research/assets/templates/reproducibility-manifest.json)。对外分享前请核查[数据权限](skills/mechanical-engineering-research/references/data-provenance-and-release.md)。

## 工作流命令

| 命令 | 用途 |
| --- | --- |
| [me-experiment-plan](commands/me-experiment-plan.md) | 实验设计、测量与安全检查 |
| [me-correlation-check](commands/me-correlation-check.md) | 关联式、无量纲数及适用范围 |
| [me-cfd-review](commands/me-cfd-review.md) | 边界条件、网格、收敛与验证 |
| [me-data-analysis](commands/me-data-analysis.md) | 基准工况、数据处理和绘图 |
| [me-code-sanity](commands/me-code-sanity.md) | 快速检查单位、数据泄漏与物理合理性 |
| [me-code-review](commands/me-code-review.md) | 代码结构、可复现性、测试与发布准备 |
| [me-build-schematic](commands/me-build-schematic.md) | 可编辑科研示意图 |
| [me-build-slides](commands/me-build-slides.md) | 学术演示文稿与讲稿 |

## 验证与引用

在仓库根目录运行以下命令。

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

[持续集成](.github/workflows/validate.yml)运行第一条命令，检查仓库结构、链接、配置及评估场景的格式。第二条命令测试审查脚本。[对话测试](tests/thermal-fluid-evals/README.md)需另外执行。软件检查通过不能证明研究结果正确。

[示例](examples/showcase/README.md) · [更新日志](CHANGELOG.md) · [贡献指南](CONTRIBUTING.md) · [引用信息](CITATION.cff) · [MIT 许可证](LICENSE)
