#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
合并指定文件夹内所有 .txt 文件为一个总文件，
每个 txt 之间用 "---   文   章   分   界   线   ---" 分割。
"""

import os
import sys
import argparse


SEPARATOR = "---   文   章   分   界   线   ---"


def merge_txt_files(input_dir: str, output_file: str, recursive: bool = False) -> None:
    """
    将 input_dir 下所有 .txt 文件合并到 output_file。

    Args:
        input_dir:  源文件夹路径
        output_file: 输出的合并文件路径
        recursive:   是否递归子文件夹
    """
    # 收集所有 .txt 文件
    txt_files: list[str] = []
    if recursive:
        for root, dirs, files in os.walk(input_dir):
            for f in files:
                if f.lower().endswith(".txt"):
                    txt_files.append(os.path.join(root, f))
    else:
        for f in os.listdir(input_dir):
            if f.lower().endswith(".txt"):
                txt_files.append(os.path.join(input_dir, f))

    # 按文件名排序，保证顺序稳定
    txt_files.sort()

    if not txt_files:
        print(f"⚠️  在「{input_dir}」中没有找到任何 .txt 文件。")
        return

    total_written = 0
    with open(output_file, "w", encoding="utf-8") as out:
        for idx, txt_path in enumerate(txt_files):
            rel_path = os.path.relpath(txt_path, input_dir)
            try:
                with open(txt_path, "r", encoding="utf-8") as f:
                    content = f.read()
            except Exception as e:
                print(f"❌  读取失败 ({rel_path}): {e}")
                continue

            # 写入文件头（来源文件名）
            out.write(f"# 来源: {rel_path}\n\n")
            out.write(content)
            out.write("\n\n")

            # 最后一份之后不加分隔线
            if idx < len(txt_files) - 1:
                out.write(SEPARATOR + "\n\n")

            total_written += 1
            print(f"✅  已合并: {rel_path}")

    print(f"\n🎉  合并完成！共合并 {total_written} 个文件。")
    print(f"📄  输出文件: {os.path.abspath(output_file)}")


def main():
    parser = argparse.ArgumentParser(
        description="将文件夹内所有 txt 文件合并为一个总文件。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
示例:
  %(prog)s -i ./articles -o all_articles.txt
  %(prog)s -i ./articles -o all_articles.txt -r
        """,
    )
    parser.add_argument("-i", "--input", required=True, help="源文件夹路径")
    parser.add_argument("-o", "--output", default="merged.txt", help="输出文件路径（默认: merged.txt）")
    parser.add_argument(
        "-r", "--recursive", action="store_true", help="是否递归子文件夹（默认不递归）"
    )
    args = parser.parse_args()

    if not os.path.isdir(args.input):
        print(f"❌  错误: 路径「{args.input}」不存在或不是一个文件夹。")
        sys.exit(1)

    merge_txt_files(args.input, args.output, args.recursive)


if __name__ == "__main__":
    main()
