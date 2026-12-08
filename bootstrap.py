#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""本地引导：从环境变量 UXP_ARCHIVE_PASS 读取密码，解密解压 7z，再运行脚本。

用法：
  set UXP_ARCHIVE_PASS=密码
  python bootstrap.py ci_check_updates.py --apps basilisk-55

解压目标：脚本同级的 .runtime/（每次覆盖，幂等）。
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARCHIVE = os.path.join(HERE, "uxp-l10n-enc.7z")
RUNTIME = os.path.join(HERE, ".runtime")


def main():
    pw = os.environ.get("UXP_ARCHIVE_PASS")
    if not pw:
        sys.exit("错误：请先设置环境变量 UXP_ARCHIVE_PASS")

    import py7zr
    os.makedirs(RUNTIME, exist_ok=True)
    with py7zr.SevenZipFile(ARCHIVE, "r", password=pw) as z:
        z.extractall(RUNTIME)

    if len(sys.argv) < 2 or sys.argv[1] in ("--list", "-l", "list"):
        print("解压完成。可用脚本：")
        for f in sorted(f for f in os.listdir(RUNTIME) if f.endswith(".py")):
            print("  ", f)
        print("用法：python bootstrap.py <脚本名> [参数...]")
        return 0

    if sys.argv[1].startswith("-"):
        sys.exit("错误：第一个参数必须是脚本名（用 --list 查看可用脚本）")

    target = os.path.join(RUNTIME, sys.argv[1])
    if not os.path.isfile(target):
        sys.exit("找不到脚本：%s" % target)
    cmd = [sys.executable, target] + sys.argv[2:]
    return subprocess.call(cmd, cwd=RUNTIME)


if __name__ == "__main__":
    sys.exit(main())
