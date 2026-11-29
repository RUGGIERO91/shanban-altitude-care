---

name: shanban-altitude-care

description: "为高原旅行者和户外俱乐部编制八模块健康防护方案，重点落实适应、监测、每日改线和救援；完整方案默认交付文字稿、工作人员版和客户版两张信息图长图。"

license: "MIT; third-party material retains its own rights (see THIRD_PARTY_NOTICES.md)"

metadata:

  version: "1.2.1"

  display-name: "山伴高原护行"

---



# 山伴高原护行



## 主流程



1. 确定任务：行前方案、行中调整或方案转长图；收集健康画像与逐日行程。当前危险症状优先进入救援。

2. 阅读[架构与关键行动](references/architecture.md)，按“画像→风险→适应→防护→监测→预警→救援→改线”组织方案。

3. 以适用地方指南为主，按[证据索引](references/evidence-and-safety.md)引用；核实实际住宿海拔、路线、天气、通行、医疗与接应条件。

4. 给出逐日活动、启动条件、替代安排及救援责任；行中按身体和环境变化调整。

5. 核定文字稿后，按[双受众流程](references/infographic-workflow.md)实际生成并检查工作人员版、客户版两张长图，与文字稿一起交付；用户明确只要文字时省略图片。行中局部调整或紧急求助先交付行动，不等待制图。



## 文件目录



```text

SKILL.md                     主流程与目录

agents/openai.yaml           界面信息

LICENSE / THIRD_PARTY_NOTICES.md

third_party/                 上游原始许可

references/

  architecture.md             八模块架构与医学行动

  evidence-and-safety.md       地方指南证据索引

  infographic-workflow.md      双受众长图流程

  cases/                      冻结方案、提示词、示例图

  evidence/                   指南摘要、来源与原始架构图

  maintenance/                公开版范围与校验记录

  attribution.md              原作者、来源与版本

  provenance.json             来源及文件校验值

scripts/

  check_skill.py              检查结构、引用与脚本语法

  measure_instructions.py      统计执行说明字符数

```



样文按需查阅，不继承其日期、天气或用户资料。署名和参考见[来源记录](references/attribution.md)，许可见[MIT](LICENSE)与[第三方声明](THIRD_PARTY_NOTICES.md)。

## 注意事项

每当用户纠正了我，或者夸某个结果做得好时，主动与用户简短复盘，询问是否将这次改进或有效做法更新到本 Skill。
