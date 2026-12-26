#!/usr/bin/env python3
"""检查每篇 X.md 都有 X.en.md 和 X.ja.md、三份数字一致、相对链接有效。用法: python3 -I tools/check_i18n.py"""
import collections
import glob
import os
import re
import sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
bad = 0
allmd = sorted(glob.glob("*.md") + glob.glob("docs/*.md") + glob.glob("reports/*.md"))
base = [f for f in allmd if not re.search(r"\.(en|ja)\.md$", f)]


def nums(f):
    t = open(f, encoding="utf-8").read()
    t = re.sub(r"\]\([^)]*\)", "]", t)
    return collections.Counter(x.replace(",", "") for x in re.findall(r"\d+(?:,\d{3})*(?:\.\d+)*", t))


for f in base:
    for lang in ("en", "ja"):
        g = f[:-3] + f".{lang}.md"
        if not os.path.exists(g):
            print("缺少", g)
            bad += 1
            continue
        a, b = nums(f), nums(g)
        if a != b:
            print(f"数字不一致 {g}: 少 {dict(a - b)} 多 {dict(b - a)}")
            bad += 1
for f in allmd:
    for l in re.findall(r"\]\(([^)#]+)[^)]*\)", open(f, encoding="utf-8").read()):
        if not l.startswith("http") and not os.path.exists(os.path.join(os.path.dirname(f), l)):
            print("链接失效", f, l)
            bad += 1
print(f"{len(base)} 篇 × 3 种语言，问题 {bad} 处")
sys.exit(1 if bad else 0)
