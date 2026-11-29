# 山伴高原护行 · Shanban Altitude Care

把高原健康建议落实到每天的行程、改线条件与救援分工。面向高原旅行者和户外俱乐部的八模块 Agent Skill。

**默认交付：一份个性化文字方案 + 一张工作人员版长图 + 一张客户版长图。** 用户明确只要文字时省略图片；行中局部调整和紧急求助先交付行动。

## 八模块

游客健康画像 → 行前风险评估 → 高原适应规划 → 健康防护指导 → 动态健康监测 → 高原病风险预警 → 应急救援辅助 → 智慧旅游行程优化。

两条贯穿主线：

- **每天按身体和环境改线路**：明确当天能走、应休整、需改住宿或启动救援的条件。
- **救援链落实到人**：定位、急救联络、陪护供氧与转运同步衔接，明确谁留守、谁接车。

## 使用

下载本仓库，将整个目录命名为`shanban-altitude-care`，放入支持本类Skill的工具的技能目录。项目级可放在`.agents/skills/shanban-altitude-care/`；已有工具目录约定时遵循原约定。保持`SKILL.md`、`references/`、`scripts/`和许可文件的相对位置。

调用示例：

```text
使用 $shanban-altitude-care，做一份高原旅行健康防护方案。
出行日期与天数：……
出发地、交通、逐日住宿和活动海拔：……
同行人数、年龄、既往高原经历、疾病、药物、过敏及当前症状：……
请交付文字稿、工作人员版和客户版两张信息图长图。
```

方案生成需要可读Skill的Agent；实时地理、天气、医疗核实需要联网工具，两张长图需要图像生成工具。包内没有联网API、医学诊断器、自动监测服务或API密钥。两个Python辅助脚本仅作本地文件校验和说明字符统计，Python最低版本按脚本实际特性为3.9以上环境，建议3.10及以上。

## 看看输出

以下是冻结案例，只展示组织方式，日期、天气与联络条件不作为新任务资料。

| 工作人员版 | 客户版 |
| --- | --- |
| ![工作人员版](references/cases/images/niuli-staff.png) | ![客户版](references/cases/images/niuli-customer.png) |

- [案例文字方案](references/cases/niuli-plan.md)
- [完整生成与编辑提示词](references/cases/niuli-infographic-prompts.md)
- [八模块与关键行动](references/architecture.md)

## 目录

```text
SKILL.md                 主流程、目录、反馈复盘规则
agents/                  界面信息
references/              架构、证据摘要、样文、提示词与示例图
scripts/                 结构校验与字符统计
third_party/             上游许可原文
LICENSE                  本项目新增内容MIT
THIRD_PARTY_NOTICES.md    原作者署名与第三方材料范围
```

## 依据和署名

健康原则主要参考提供者所给《高原旅游健康防护指南》编制说明（征求意见稿）。编号DB63/T 2589-2026沿用提供者信息，未核验正式标准全文。本公开版提供[原创摘要与29组底本定位](references/evidence/高原旅游健康防护指南-按Skill架构分析.md)，不重分发指南全文和长段引文。用户用于新任务时应核对实际适用资料。

原始旅行健康Skill参考 **[huifer / WellAlly-health](https://github.com/huifer/WellAlly-health)**，上游版权为 **Copyright (c) 2026 WellAlly Tech**；最初发现来源为 **[sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills)**。固定提交和保留内容见[来源记录](references/attribution.md)。

八模块架构、场景与评价偏好由项目用户提供，方案和工作法由用户与Codex协作整理，署名 **Shanban Altitude Care contributors**。新增内容采用[MIT](LICENSE)，上游MIT原文和聚合仓库许可分别保留；第三方内容按[独立声明](THIRD_PARTY_NOTICES.md)识别。

本Skill用于旅游健康规划和服务组织；危险信号直接进入急救与专业转运，不以成稿或制图延误处置。
