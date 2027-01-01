#!/usr/bin/env python3
"""校验 skills/*/SKILL.md 的 frontmatter 质量。

规则:
- 每个技能目录下必须有 SKILL.md
- frontmatter 必须存在，含 name 和 description
- name 必须与目录名一致
- description 长度 >= 50 字符（要写清用途和触发场景）
- 正文长度 >= 500 字符（不许空壳技能）
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
SKILLS_DIR = os.path.join(ROOT, "skills")
MIN_DESCRIPTION = 50
MIN_BODY = 500


def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields, m.group(2)


def validate(skills_dir=SKILLS_DIR):
    errors = []
    if not os.path.isdir(skills_dir):
        return [f"技能目录不存在: {skills_dir}"]
    for name in sorted(os.listdir(skills_dir)):
        skill_dir = os.path.join(skills_dir, name)
        if not os.path.isdir(skill_dir):
            continue
        path = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isfile(path):
            errors.append(f"{name}: 缺少 SKILL.md")
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        fields, body = parse_frontmatter(text)
        if fields is None:
            errors.append(f"{name}: 缺少 YAML frontmatter")
            continue
        if fields.get("name") != name:
            errors.append(f"{name}: frontmatter name={fields.get('name')!r} 与目录名不一致")
        desc = fields.get("description", "")
        if len(desc) < MIN_DESCRIPTION:
            errors.append(f"{name}: description 长度 {len(desc)} < {MIN_DESCRIPTION}，请写清用途与触发场景")
        if len(body.strip()) < MIN_BODY:
            errors.append(f"{name}: 正文长度 {len(body.strip())} < {MIN_BODY}，不许空壳技能")
    return errors


def main():
    errors = validate()
    skills = [d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d))]
    if errors:
        print(f"❌ 校验失败（{len(errors)} 个问题）：")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"✅ 校验通过：{len(skills)} 个技能 frontmatter 与内容均达标")
    return 0


if __name__ == "__main__":
    sys.exit(main())
