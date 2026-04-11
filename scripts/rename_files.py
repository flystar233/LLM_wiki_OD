#!/usr/bin/env python3
"""
Rename wiki files to remove spaces and update all links.
Simple and direct approach.
"""

import os
import re
import shutil
from pathlib import Path


WIKI_DIR = Path("wiki")


# Define file renaming map: old_path -> new_path
# Paths are relative to wiki/
FILE_RENAME_MAP = {
    # entities/
    "entities/PyOD 库.md": "entities/pyod-library.md",
    "entities/单类 SVM.md": "entities/one-class-svm.md",
    "entities/局部异常因子 LOF.md": "entities/local-outlier-factor-lof.md",

    # concepts/
    "concepts/图神经网络 GNN.md": "concepts/graph-neural-network-gnn.md",
    "concepts/支持向量数据描述 SVDD.md": "concepts/support-vector-data-description-svdd.md",
    "concepts/支持向量机 SVM.md": "concepts/support-vector-machine-svm.md",
    "concepts/生成对抗网络 GAN.md": "concepts/generative-adversarial-network-gan.md",
    "concepts/自编码器 AE.md": "concepts/autoencoder-ae.md",
    "concepts/长短期记忆网络 LSTM.md": "concepts/long-short-term-memory-lstm.md",
    "concepts/门控循环单元 GRU.md": "concepts/gated-recurrent-unit-gru.md",
    "concepts/变分自编码器 VAE.md": "concepts/variational-autoencoder-vae.md",

    # sources/
    "sources/Isolation Forest 论文.md": "sources/isolation-forest-paper.md",
    "sources/PyOD 2 论文.md": "sources/pyod-2-paper.md",
    "sources/异常检测综合笔记集合.md": "sources/anomaly-detection-notes-collection.md",
    "sources/深度学习异常检测综述论文 2024.md": "sources/deep-learning-anomaly-detection-survey-2024.md",

    # synthesis/
    "synthesis/算法选择指南.md": "synthesis/algorithm-selection-guide.md",
}


def get_all_wiki_pages():
    """Get all wiki markdown files."""
    pages = []
    for md_file in WIKI_DIR.rglob("*.md"):
        pages.append(md_file)
    return pages


def rename_files():
    """Rename all files according to FILE_RENAME_MAP."""
    renamed_count = 0

    for old_rel_path, new_rel_path in FILE_RENAME_MAP.items():
        old_path = WIKI_DIR / old_rel_path
        new_path = WIKI_DIR / new_rel_path

        if old_path.exists() and not new_path.exists():
            # Ensure parent directory exists
            new_path.parent.mkdir(parents=True, exist_ok=True)
            # Rename
            old_path.rename(new_path)
            print(f"Renamed: {old_rel_path} -> {new_rel_path}")
            renamed_count += 1
        elif old_path.exists():
            print(f"Skipped (new exists): {old_rel_path}")
        else:
            print(f"Not found: {old_rel_path}")

    return renamed_count


def build_path_map():
    """Build a map of all old absolute paths to new absolute paths."""
    path_map = {}
    for old_rel, new_rel in FILE_RENAME_MAP.items():
        old_abs = (WIKI_DIR / old_rel).resolve()
        new_abs = (WIKI_DIR / new_rel).resolve()
        path_map[old_abs] = new_abs
    return path_map


def update_links_in_file(file_path, path_map):
    """Update links in a single file."""
    content = file_path.read_text(encoding='utf-8')
    original_content = content

    from_dir = file_path.parent.resolve()

    # Check each link in the file
    # Pattern: [text](path)
    def replace_link(match):
        link_text = match.group(1)
        link_path = match.group(2)

        # Don't touch external URLs
        if link_path.startswith(('http://', 'https://', 'mailto:')):
            return match.group(0)

        # Try to resolve the linked path
        try:
            linked_path = (from_dir / link_path).resolve()

            # Check if this path needs to be updated
            if linked_path in path_map:
                new_path_abs = path_map[linked_path]
                new_path_rel = os.path.relpath(new_path_abs, from_dir).replace('\\', '/')
                return f'[{link_text}]({new_path_rel})'
        except:
            pass

        return match.group(0)

    # Replace all markdown links
    content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', replace_link, content)

    if content != original_content:
        file_path.write_text(content, encoding='utf-8')
        return True
    return False


def update_all_links(path_map):
    """Update links in all wiki files."""
    pages = get_all_wiki_pages()
    updated_count = 0

    for page_path in pages:
        if update_links_in_file(page_path, path_map):
            print(f"Updated links in: {page_path}")
            updated_count += 1

    return updated_count


def main():
    print("=" * 60)
    print("Wiki File Renamer & Link Updater")
    print("=" * 60)

    # First, build the path map from original files
    print("\nBuilding path map...")
    path_map = build_path_map()
    print(f"Path map has {len(path_map)} entries")

    # Rename files
    print("\nRenaming files...")
    renamed_count = rename_files()
    print(f"Renamed {renamed_count} files")

    # Update links
    print("\nUpdating links...")
    updated_count = update_all_links(path_map)
    print(f"Updated links in {updated_count} files")

    print("\n" + "=" * 60)
    print("Done!")
    print("=" * 60)


if __name__ == "__main__":
    main()
