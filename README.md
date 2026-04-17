# JD Analyzer Skill

> **JD 是营销文档，不是工作描述。** 透过包装话术，识别岗位真相。

JD Analyzer 是一个 AI Skill，用于深度分析职位描述（JD），帮助求职者识别岗位的真实工作内容、dirty work 含量、发展前景和待遇陷阱。

An AI-powered skill for deep analysis of Job Descriptions (JDs), helping job seekers identify the real work content, dirty work ratio, career prospects, and compensation traps behind polished job postings.

## ✨ 核心能力 / Core Features

- **五维深度分析 / 5-Dimension Analysis** — 岗位身份、工作内容、Dirty Work、发展前景、待遇评估
- **黑话识别 / Jargon Detection** — 识别包装话术、隐性信号、技术虚词、JD 包装动词，并翻译为"大白话"
- **伪技术岗检测 / Fake Tech Position Detection** — 识别"调 API 的算法工程师"等伪技术岗
- **背锅位预警 / Scapegoat Position Warning** — 检测合规、测试、运维等高风险背锅位
- **外部信息补充 / External Info Enrichment** — 自动搜索公司口碑、面试经验、经营状况等公开信息
- **多 JD 对比 / Multi-JD Comparison** — 场景化推荐（发展/WLB/薪资/简历增值/综合）
- **可视化雷达图 / Radar Chart Visualization** — 纯 Python + SVG，零外部依赖

## 📁 项目结构 / Project Structure

```
jd-analyzer-skill/
├── SKILL.md                    # Skill 主文件（触发规则 + 完整分析流程）
├── knowledge/
│   ├── company-rankings.md     # 大厂事业群等级参考（8 家公司）
│   ├── fake-tech-patterns.json # 伪技术岗模式库（8 类岗位）
│   ├── jargon-dict.json        # 黑话词库（4 类 40+ 词条）
│   └── scapegoat-patterns.json # 背锅位模式库（7 类岗位）
├── scripts/
│   └── radar.py                # 雷达图生成器（纯 Python + SVG，零外部依赖）
└── templates/
    ├── compare-report.md       # 多 JD 对比报告模板
    └── single-report.md        # 单 JD 报告模板
```

## 🚀 使用方式 / Usage

### 作为 SOLO Skill 使用 / Use as a SOLO Skill

将此仓库内容放入 SOLO 的 skills 目录即可自动触发：

```bash
# 复制到 SOLO skills 目录
cp -r jd-analyzer-skill ~/.solo/skills/jd-analyzer
```

**触发方式 / Trigger Examples:**
- 用户提供一段 JD 文本要求分析
- "这个岗位怎么样？" / "值不值得去？"
- "帮我对比这几个岗位" / "JD分析"
- 用户提供 JD 链接或截图

### 独立使用雷达图 / Standalone Radar Chart

```bash
# 单个 JD 雷达图
python3 scripts/radar.py --mode single \
  --title "字节跳动-后端工程师" \
  --name "字节" \
  --identity 85 --content 70 --dirty 40 --dev 75 --salary 80 \
  --output radar.svg

# 多 JD 对比雷达图
python3 scripts/radar.py --mode compare \
  --title "岗位对比" \
  --data '[{"name":"字节","identity":85,"content":70,"dirty":40,"dev":75,"salary":80},{"name":"腾讯","identity":90,"content":75,"dirty":30,"dev":80,"salary":85}]' \
  --output compare.svg
```

## 📊 五维评分体系 / 5-Dimension Scoring

| 维度 / Dimension | 权重 / Weight | 说明 / Description |
|---|---|---|
| 岗位身份 / Identity | 15% | 用工形式、部门归属、招聘主体 |
| 工作内容 / Content | 25% | 职责颗粒度、动词选择、技术深度 |
| Dirty Work | 20% | 维护类职责、重复性工作、对接边界 |
| 发展前景 / Development | 25% | 业务定位、技术前沿性、简历增值 |
| 待遇评估 / Salary | 15% | 薪资结构、隐性成本、谈判空间 |

## 📚 知识库 / Knowledge Base

- **黑话词库** (`jargon-dict.json`) — 4 类 40+ 词条，含真实含义、含水量评级
- **伪技术岗模式库** (`fake-tech-patterns.json`) — 8 类伪技术岗信号与识别规则
- **背锅位模式库** (`scapegoat-patterns.json`) — 7 类背锅位风险评级与面试确认建议
- **大厂事业群等级** (`company-rankings.md`) — 腾讯、阿里、字节、美团等 8 家公司 T0-T3 等级

## 📄 License

MIT
