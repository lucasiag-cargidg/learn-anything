# 学会一切 · Learn Anything

> **输入任何主题，AI 变成你的私人导师，带你从零学会。**
> Type any topic. Your AI agent becomes a private tutor and teaches you until you actually get it.

收藏了 100 篇教程，还是没学会？
买了课，看到第三章就弃了？
看懂了视频，自己一动手就废？

问题不在你。**看懂 ≠ 学会**——没有诊断、没有练习、没有检验、没有复习，任何教程都只是「知识的搬运」，不是学习。

「学会一切」是一套给 AI Agent（Claude Code / Codex 等）用的技能包，把完整的教学闭环装进你的 Agent：

**诊断起点 → 学习地图 → 逐课教学 → 动手练习 → 费曼检验 → 间隔复习 → 项目实战**

不是给你一份路线图就消失，而是陪你一课一课学下去，直到你能用自己的话讲出来、能独立做出东西来。

## 技能一览

| 技能 | 干什么 | 什么时候触发 |
|------|--------|--------------|
| `learn-anything` | 主技能：5 问诊断 → 学习地图 → 直接开讲第一课 | 「我想学 X」「教我 X」 |
| `learn-roadmap` | 80/20 核心概念、依赖顺序、阶段里程碑与验收标准 | 「X 怎么学」「学习路线」 |
| `learn-lesson` | 单课教学：生活类比 → 最小例子 → 动手练习 → 小测 → 费曼复述 | 「讲一下 X」「下一课」 |
| `learn-review` | 1/3/7/14/30 天间隔复习、错题归因、薄弱点追踪、复习卡片 | 「复习」「忘了」「错题」 |
| `learn-project` | 项目驱动：模仿 → 改造 → 原创三级递进，卡住给提示不给答案 | 「做个项目练手」「学了不会用」 |

另附一个可运行的进度管理 CLI（纯 Python 标准库，零依赖）：

```bash
python3 tools/learn.py init "Python" --goal "能写脚本处理实验数据"
python3 tools/learn.py add "变量"
python3 tools/learn.py review          # 今天该复习什么
python3 tools/learn.py quiz "变量" --score 90
python3 tools/learn.py status          # 进度报告
```

## 示例对话

### 学 Python（零基础）

> **你**：我想学 Python，处理实验数据用，每天能学半小时。
>
> **Agent**：好，先摸个底：1) 之前写过代码吗？2) 数据是什么格式，Excel 还是仪器导出的？3) 半小时是每天固定还是周末集中？……
>
> **Agent**（诊断后）：给你画张地图——阶段 1（约 1 周）：变量、列表、字典，里程碑是「能把一组实验数据存进程序并算平均值」。我们现在开始第一课：变量就是贴了标签的盒子……

完整示例见 [examples/learn-python.md](examples/learn-python.md)。

### 学吉他

> **你**：想学吉他弹唱，零基础。
>
> **Agent**：目标是自弹自唱对吧？先确认：吉他有了吗？每天能练多久？手指按弦会疼，前两周是劝退期，我们把计划排得轻一点——第一阶段只学 4 个和弦（C、G、Am、F 的简化版），里程碑是完整弹唱一首《送别》……

### 学量子力学

> **你**：我想搞懂量子力学，不考试，就是好奇。
>
> **Agent**：好奇心驱动是最好的。先问一句：你的数学到什么程度？（这决定我们走概念路线还是推导路线。）概念路线的话，第一课从「双缝实验为什么诡异」开始，不用公式，先把直觉建立起来……

## 安装

### Claude Code（插件市场）

```bash
/plugin marketplace add lucasiag-cargidg/learn-anything
/plugin install learn-anything@learn-anything-marketplace
```

### Codex / 其他支持 SKILL.md 的 Agent

```bash
git clone https://github.com/lucasiag-cargidg/learn-anything.git
cp -r learn-anything/skills/* ~/.codex/skills/   # 或你的 Agent 的技能目录
```

### 通用方式

把 `skills/` 下任意技能文件夹复制到你的 Agent 技能目录即可。每个技能自包含，单独拿出来也能用。

## 质量承诺

我们对标一流开源项目的工程标准，而不是「提示词合集」：

- **每个技能都有明确的工作流、输出模板和验收标准**（见各 SKILL.md 末尾的「质量门槛」清单），不是一段空泛的角色扮演提示词。
- **示例对话完整可复现**：`examples/` 里的对话展示了从诊断到费曼检验的全过程，你可以直接照着试。
- **方法论有学习科学依据**：主动回忆、间隔重复、费曼技巧、刻意练习，依据简述见 [skills/learn-anything/references/learning-science.md](skills/learn-anything/references/learning-science.md)。
- **代码有测试、技能有校验**：`tools/learn.py` 带单元测试，`scripts/validate_skills.py` 校验每个技能的格式与内容长度，CI 自动运行。
- **不夸大**：我们不承诺「三天精通」。学会任何东西都需要投入时间，这套技能的作用是让你投入的每一分钟都算数。

## Roadmap

- [ ] 更多学科专属教学策略（语言、乐器、数学、编程）
- [ ] 学习进度可视化（基于 tools/learn.py 的数据生成报告页）
- [ ] 复习提醒集成（日历 / 消息推送）
- [ ] 英文版技能（i18n）
- [ ] 社区贡献的主题学习地图库

## 贡献

欢迎贡献新技能、改进教学法、补充示例。提交前请跑一遍校验和测试：

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```

详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## License

[MIT](LICENSE)
