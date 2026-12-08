#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把脚本与 langpack_template 打包成带密码的 uxp-l10n-enc.7z。

密码**不写在文件里**，从环境变量 UXP_ARCHIVE_PASS 读取：
  PowerShell:  $env:UXP_ARCHIVE_PASS = '在这里填密码'
  bash:        export UXP_ARCHIVE_PASS='在这里填密码'
  python pack_archive.py <源目录> <输出7z>

源目录默认是本脚本同级，但通常用 -s 指向开发目录。
"""
import argparse
import os
import sys

import py7zr

ALLOWED_FILES = {
    "add_compat.py", "build_basilisk.py", "build_langpack.py",
    "check_updates.py", "ci_check_updates.py", "fill_basilisk_gaps.py",
    "rebuild_langpack.py", "repair_langpack.py",
    "verify_dtd2.py", "verify_dtd2.txt", "verify_repair.py", "verify_repair.txt",
}
ALLOWED_DIRS = {"langpack_template"}


def collect(src):
    items = []
    for name in sorted(os.listdir(src)):
        p = os.path.join(src, name)
        if name in ALLOWED_DIRS and os.path.isdir(p):
            items.append((p, name))
        elif name in ALLOWED_FILES and os.path.isfile(p):
            items.append((p, name))
    return items


def main():
    ap = argparse.ArgumentParser(description="打包加密的 uxp-l10n-enc.7z")
    ap.add_argument("src", nargs="?", default=os.path.dirname(os.path.abspath(__file__)),
                    help="源目录（含脚本与 langpack_template）")
    ap.add_argument("out", nargs="?", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "uxp-l10n-enc.7z"),
        help="输出 7z 路径")
    args = ap.parse_args()

    pw = os.environ.get("UXP_ARCHIVE_PASS")
    if not pw:
        sys.exit("错误：请先设置环境变量 UXP_ARCHIVE_PASS")

    src = os.path.abspath(args.src)
    out = os.path.abspath(args.out)
    items = collect(src)
    if not items:
        sys.exit("错误：源目录没有可打包内容：%s" % src)

    with py7zr.SevenZipFile(out, "w", password=pw) as z:
        for path, arcname in items:
            if os.path.isdir(path):
                z.writeall(path, arcname)
            else:
                z.write(path, arcname)
    print("已生成：%s（%d 字节，%d 个顶层项）" %
          (out, os.path.getsize(out), len(items)))


if __name__ == "__main__":
    main()
