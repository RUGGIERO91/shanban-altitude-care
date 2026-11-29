# 来源、版本与归属

## 原始旅行健康 Skill

| 来源 | 固定版本与链接 | 保留内容 |
| --- | --- | --- |
| 原始项目 huifer / WellAlly-health | [同名Skill](https://github.com/huifer/WellAlly-health/tree/f604350c8448194ee7791495c1b3b84e1895c30b/skills/travel-health-analyzer)，提交 `f604350c8448194ee7791495c1b3b84e1895c30b` | 参考旅行健康资料组织与应急信息卡的方向；保留作者和MIT许可 |
| WellAlly Tech 版权 | [MIT LICENSE](https://github.com/huifer/WellAlly-health/blob/f604350c8448194ee7791495c1b3b84e1895c30b/LICENSE) | 原文 `Copyright (c) 2026 WellAlly Tech`；本地副本见[上游许可](../third_party/WellAlly-health.LICENSE) |
| 聚合来源 sickn33 / agentic-awesome-skills | [同名目录](https://github.com/sickn33/agentic-awesome-skills/tree/ee8ccaad5d3e1ffc7b31dd236e54e0aadf0bba3b/skills/travel-health-analyzer)，提交 `ee8ccaad5d3e1ffc7b31dd236e54e0aadf0bba3b` | 记录发现途径和聚合许可；没有把聚合新增文档正文复制进本包 |
| 聚合内容许可 | [LICENSE-CONTENT](https://github.com/sickn33/agentic-awesome-skills/blob/ee8ccaad5d3e1ffc7b31dd236e54e0aadf0bba3b/LICENSE-CONTENT) | 原创非代码文档CC BY 4.0，第三方仍从其上游许可 |

这些固定版本来自本项目此前完成的目录与许可核验。上游核验提交是可复核参考，不宣称已经确定聚合仓库当初导入的精确上游提交。新 Skill 并非简单改名：核心已改写为高原八模块、地方指南主引、每日改线、救援分工和双受众长图。

## 本次中文证据与场景

- [指南摘要与29组证据定位](evidence/高原旅游健康防护指南-按Skill架构分析.md)：由本项目按用户所给材料整理。
- 指南底本为用户提供的编制说明（征求意见稿），含拟定条款、附录、论证和文献引文。公开版只保留原创摘要、条款与行页定位、源文件校验值，不重分发底本全文和长引文。发布单位与编号DB63/T 2589-2026沿用提供者信息。
- [用户架构图](evidence/证据/用户提供的Skill架构.svg)：用户提供的原始SVG；本次再以用户确认的八模块组织旅游服务输出。
- [牛里村最终方案](cases/niuli-plan.md)：2026年11月29日制定，2026年12月1日至3日出行；纳入地方指南主引修订版本。仅为冻结案例。
- [原图与编辑提示词](cases/niuli-infographic-prompts.md)：两个同模型子agent分别调用内置imagegen制作；客户版经过一次针对性文字编辑，主agent再检查两图。

来源原文件与打包副本的SHA-256、包内相对路径、示例状态见 `provenance.json`。用户本机绝对路径不作为包内引用，换机器后仍可读取所需证据。

## 时效性来源

牛里村示例中引用的地理、气象、医疗网页分别支持当时的行政归属、预报或机构登记。它们不构成未来活动的通行、接诊或供氧保证。新任务查询目标日期和实际点位，不能复用案例天气或把历史卫生院接种电话写成当前急救热线。

## 润色与图像方法

写作采用先审查证据与数字、再删去空泛和重复防御性文字的方法。对 academic-humanizer、anti-defensive-writing 的使用是本次过程记录，不强制所有用户必须安装它们。图像模式使用环境中可用的内置生成工具，不内置任何API密钥、图像SDK、外部上传服务或自动监测服务。

本项目用户提供的架构、评价和使用场景，与上游作者贡献分开记录。MIT完整文本和第三方范围见[根目录许可](../LICENSE)与[第三方声明](../THIRD_PARTY_NOTICES.md)。
