#!/usr/bin/env python3
"""脱敏检查 / privacy check. 合并前必须通过。
用法: PRIVACY_DENYLIST=<仓库外的私有词表> python3 -I tools/privacy_check.py [要额外检查的文本文件，如 PR 正文 ...]
检查：所有已跟踪和未忽略的文件（内容与文件名）、全部提交说明、作者与提交者邮箱、额外文本。
私有词表每行一个词（不区分大小写，# 开头为注释），不进仓库。没有词表时直接失败，不会静默放行。
命中时只打印位置和规则名，不打印内容，避免在日志里二次泄露。
"""
import os
import re
import subprocess
import sys

RULES = {
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}",
    "private-ip": r"(?<![\d.])(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01])|169\.254|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d{1,3}(?:\.\d{1,3})?(?![\d.])",
    "mac-address": r"\b(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}\b",
    "home-or-volume-path": r"(?:/Users/|/home/|/Volumes/|C:\\Users\\)[^\s/\\]+",
    "local-hostname": r"\b[\w-]+\.(?:local|lan|ts\.net)\b",
    "token": r"\b(?:sk-|hf_|gh[pousr]_|github_pat_|xox[abprs]-|AKIA|AIza)[A-Za-z0-9_-]{8,}",
    "bearer": r"[Bb]earer\s+(?![<$\"'])[A-Za-z0-9._-]{12,}",
    "private-key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "long-secret-like": r"\b(?=[A-Za-z0-9_]*\d)(?=[A-Za-z0-9_]*[A-Za-z])[A-Za-z0-9_]{32,}\b",
    "uuid": r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
    "phone": r"(?<!\d)(?:\+\d{1,3}[ -]?\d{2,4}[ -]\d{3,4}[ -]\d{3,4}|1[3-9]\d{9}|0\d{1,3}-\d{3,4}-\d{4})(?!\d)",
}
ALLOW_EMAIL = re.compile(r"(?:users\.noreply\.github\.com|noreply@github\.com|noreply@anthropic\.com)$")


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, check=True).stdout


def main():
    path = os.environ.get("PRIVACY_DENYLIST", "")
    if not os.path.isfile(path):
        sys.exit("FAIL: 需要 PRIVACY_DENYLIST 指向私有词表")
    words = [w.strip() for w in open(path, encoding="utf-8") if w.strip() and not w.startswith("#")]
    if not words:
        sys.exit("FAIL: 私有词表是空的")
    os.chdir(git("rev-parse", "--show-toplevel").decode().strip())
    items, bad = [], []
    for f in sorted(set(git("ls-files", "-z", "--cached", "--others", "--exclude-standard").decode().split("\0")) - {""}):
        if not os.path.isfile(f):
            continue
        items.append(("filename " + f, f))
        try:
            items.append((f, open(f, "rb").read().decode("utf-8")))
        except UnicodeDecodeError:
            bad.append((f, 0, "binary-file: 二进制文件（图片可能带元数据）需要人工处理"))
    if subprocess.run(["git", "rev-parse", "-q", "--verify", "HEAD"], capture_output=True).returncode == 0:
        items.append(("git-log", git("log", "--all", "--format=%h %B").decode()))
        for line in sorted(set(git("log", "--all", "--format=%ae%n%ce").decode().split())):
            if not ALLOW_EMAIL.search(line):
                bad.append(("git-author", 0, "email"))
    for f in sys.argv[1:]:
        items.append((f, open(f, encoding="utf-8").read()))
    for name, text in items:
        for n, line in enumerate(text.splitlines(), 1):
            for rule, rx in RULES.items():
                if name == "tools/privacy_check.py" and rule in ("home-or-volume-path", "private-key", "token"):
                    continue
                for m in re.finditer(rx, line):
                    if rule == "email" and ALLOW_EMAIL.search(m[0]):
                        continue
                    bad.append((name, n, rule))
            low = line.lower()
            for i, w in enumerate(words, 1):
                if w.lower() in low:
                    bad.append((name, n, f"denylist 第 {i} 个词"))
    for b in sorted(set(bad)):
        print("HIT %s:%s  %s" % b)
    print(f"检查了 {len(items)} 项，词表 {len(words)} 个词，命中 {len(set(bad))} 处")
    sys.exit(1 if bad else 0)


main()
