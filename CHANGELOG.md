# Changelog

## v0.1.0 — 首版发布

「学会一切 · Learn Anything」第一版：输入任何主题，AI 变成私人导师，带你从零学会。

### 技能（5 个）

- `learn-anything`：主技能——5 问诊断 → 学习地图 → 直接开讲第一课；铁律包括先诊断后教学、每课一个可验证产出、费曼检验、不许假装学会
- `learn-roadmap`：80/20 核心概念拆解、依赖排序、阶段里程碑与验收标准、资源推荐原则（不编造链接）
- `learn-lesson`：单课六步教学法——生活类比、最小例子、动手练习、误解预警、3 题小测、费曼复述
- `learn-review`：1/3/7/14/30 天间隔重复、复习卡片生成、薄弱点四分类追踪、错题处理流程
- `learn-project`：模仿 → 改造 → 原创三级项目递进、项目任务书模板、五级求助梯度（给提示不给答案）

### 工具与工程

- `tools/learn.py`：学习进度 CLI（纯标准库）——init/add/review/quiz/status，间隔复习排期与掌握度记录，JSON 存储
- `tests/test_learn.py`：10 个单元测试覆盖排期、通过/重置、毕业、数据持久化
- `scripts/validate_skills.py`：校验每个 SKILL.md 的 frontmatter 与内容长度，拒绝空壳技能
- `.github/workflows/ci.yml`：CI 自动跑校验 + 测试

### 文档

- README：痛点文案、技能表、三个示例场景、三种安装方式、质量承诺
- `examples/`：学 Python 完整对话、学吉他节选对话
- `skills/learn-anything/references/learning-science.md`：主动回忆、间隔重复、费曼技巧、刻意练习的方法论依据
