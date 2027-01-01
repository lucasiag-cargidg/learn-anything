#!/usr/bin/env python3
"""学会一切 · 学习进度 CLI

管理学习主题、概念掌握度与间隔复习排期（1/3/7/14/30 天）。
数据存 JSON，默认路径 ~/.learn-anything.json，可用 --db 指定。

用法:
    python3 tools/learn.py init "Python" --goal "能写脚本处理实验数据"
    python3 tools/learn.py add "变量" --topic "Python"
    python3 tools/learn.py review            # 今天到期要复习的概念
    python3 tools/learn.py quiz "变量" --score 90
    python3 tools/learn.py status            # 进度报告
"""
import argparse
import json
import os
import sys
from datetime import date, timedelta

INTERVALS = [1, 3, 7, 14, 30]  # 间隔重复节点（天）
PASS_SCORE = 80  # quiz 达到此分数算通过，进入下一间隔
DEFAULT_DB = os.path.expanduser("~/.learn-anything.json")


def load_db(path):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {"topics": {}}


def save_db(path, db):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)


def cmd_init(db, args):
    if args.topic in db["topics"]:
        print(f"主题「{args.topic}」已存在，不重复创建。")
        return 1
    db["topics"][args.topic] = {
        "goal": args.goal or "",
        "created": date.today().isoformat(),
        "concepts": {},
    }
    print(f"已创建学习主题：{args.topic}" + (f"（目标：{args.goal}）" if args.goal else ""))
    return 0


def _get_topic(db, name):
    if name:
        if name not in db["topics"]:
            raise SystemExit(f"主题「{name}」不存在，先用 init 创建。")
        return name, db["topics"][name]
    if len(db["topics"]) == 1:
        name = next(iter(db["topics"]))
        return name, db["topics"][name]
    raise SystemExit("有多个主题，请用 --topic 指定。" if db["topics"] else "还没有主题，先用 init 创建。")


def cmd_add(db, args):
    name, topic = _get_topic(db, args.topic)
    if args.concept in topic["concepts"]:
        print(f"概念「{args.concept}」已在主题「{name}」中。")
        return 1
    today = date.today()
    topic["concepts"][args.concept] = {
        "learned": today.isoformat(),
        "stage": 0,  # 已通过的复习节点数，0..len(INTERVALS)
        "next_review": (today + timedelta(days=INTERVALS[0])).isoformat(),
        "scores": [],
        "graduated": False,
    }
    print(f"已添加概念「{args.concept}」到「{name}」，第一次复习：{topic['concepts'][args.concept]['next_review']}")
    return 0


def due_concepts(db, today=None):
    """返回今天到期（next_review <= today 且未毕业）的概念列表。"""
    today = today or date.today()
    due = []
    for tname, topic in db["topics"].items():
        for cname, c in topic["concepts"].items():
            if not c["graduated"] and date.fromisoformat(c["next_review"]) <= today:
                due.append((tname, cname, c))
    return due


def cmd_review(db, args):
    due = due_concepts(db)
    if not due:
        print("今天没有到期要复习的概念。去学新东西吧，或者休息。")
        return 0
    print(f"📚 今日复习清单（{len(due)} 个概念）：")
    for tname, cname, c in due:
        print(f"  - [{tname}] {cname}（第 {c['stage'] + 1} 次复习，应复习日 {c['next_review']}）")
    print("流程：先合上笔记复述 → 做题自测 → 用 quiz 记录分数。")
    return 0


def record_quiz(db, concept, score, topic_name=None, today=None):
    """记录一次自测分数，推进或重置复习间隔。返回结果说明字符串。"""
    today = today or date.today()
    _, topic = _get_topic(db, topic_name)
    if concept not in topic["concepts"]:
        raise SystemExit(f"概念「{concept}」不存在，先用 add 添加。")
    c = topic["concepts"][concept]
    c["scores"].append({"date": today.isoformat(), "score": score})
    if score >= PASS_SCORE:
        c["stage"] += 1
        if c["stage"] >= len(INTERVALS):
            c["graduated"] = True
            return f"🎓「{concept}」通过全部 {len(INTERVALS)} 个复习节点，毕业！已进入长期记忆。"
        c["next_review"] = (today + timedelta(days=INTERVALS[c["stage"]])).isoformat()
        return f"✅「{concept}」通过（{score} 分），下次复习：{c['next_review']}（{INTERVALS[c['stage']]} 天后）"
    c["stage"] = 0
    c["next_review"] = (today + timedelta(days=INTERVALS[0])).isoformat()
    return f"🔁「{concept}」未通过（{score} 分 < {PASS_SCORE}），间隔重置，明天再复习。这很正常，正是间隔重复的设计。"


def cmd_quiz(db, args):
    print(record_quiz(db, args.concept, args.score, args.topic))
    return 0


def cmd_status(db, args):
    if not db["topics"]:
        print("还没有学习主题。用 init 创建第一个吧。")
        return 0
    for tname, topic in db["topics"].items():
        concepts = topic["concepts"]
        total = len(concepts)
        graduated = sum(1 for c in concepts.values() if c["graduated"])
        due = len([1 for _, cn, _ in due_concepts(db) if cn in concepts])
        print(f"📖 {tname}" + (f"（目标：{topic['goal']}）" if topic["goal"] else ""))
        print(f"   概念总数 {total}｜已毕业 {graduated}｜今日到期 {due}")
        for cname, c in concepts.items():
            if c["graduated"]:
                state = "🎓 已毕业"
            else:
                state = f"复习进度 {c['stage']}/{len(INTERVALS)}，下次 {c['next_review']}"
            last = c["scores"][-1]["score"] if c["scores"] else "-"
            print(f"   - {cname}：{state}，最近分数 {last}")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="学会一切 · 学习进度管理")
    parser.add_argument("--db", default=DEFAULT_DB, help="数据文件路径（JSON）")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("init", help="创建学习主题")
    p.add_argument("topic")
    p.add_argument("--goal", default="")

    p = sub.add_parser("add", help="添加已学概念")
    p.add_argument("concept")
    p.add_argument("--topic", default=None)

    sub.add_parser("review", help="查看今日到期复习清单")

    p = sub.add_parser("quiz", help="记录自测分数（0-100）")
    p.add_argument("concept")
    p.add_argument("--score", type=int, required=True)
    p.add_argument("--topic", default=None)

    sub.add_parser("status", help="输出进度报告")

    args = parser.parse_args(argv)
    db = load_db(args.db)
    handler = {"init": cmd_init, "add": cmd_add, "review": cmd_review,
               "quiz": cmd_quiz, "status": cmd_status}[args.command]
    code = handler(db, args)
    if args.command in ("init", "add", "quiz"):
        save_db(args.db, db)
    return code


if __name__ == "__main__":
    sys.exit(main())
