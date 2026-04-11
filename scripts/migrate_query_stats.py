#!/usr/bin/env python3
"""
Migrate query_count from frontmatter to a single query-stats.md file.
"""

import os
import re
from pathlib import Path
from datetime import datetime


WIKI_DIR = Path("wiki")


def get_all_wiki_pages():
    """Get all wiki markdown files."""
    pages = []
    subdirs = ["entities", "concepts", "sources", "synthesis"]

    # Include subdirectories
    for subdir in subdirs:
        page_dir = WIKI_DIR / subdir
        if page_dir.exists():
            for md_file in page_dir.glob("*.md"):
                pages.append(md_file)

    return pages


def extract_title_and_query_count(file_path):
    """Extract page title and query_count from file."""
    content = file_path.read_text(encoding='utf-8')

    # Extract title
    title = None
    header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if header_match:
        title = header_match.group(1).strip()

    # Extract query_count
    query_count = 0
    qc_match = re.search(r'^query_count:\s*(\d+)', content, re.MULTILINE)
    if qc_match:
        query_count = int(qc_match.group(1))

    # Get relative path from wiki dir
    rel_path = str(file_path.relative_to(WIKI_DIR)).replace('\\', '/')

    return rel_path, title, query_count, content


def remove_query_count_from_content(content):
    """Remove query_count line from frontmatter."""
    # Remove query_count line
    content = re.sub(r'^query_count:\s*\d+\s*$\n?', '', content, flags=re.MULTILINE)
    return content


def main():
    print("=" * 60)
    print("Query Stats Migration")
    print("=" * 60)

    # Get all pages
    pages = get_all_wiki_pages()
    print(f"\nFound {len(pages)} wiki pages")

    # Collect data
    print("\nCollecting query_count data...")
    query_data = []

    for page_path in pages:
        rel_path, title, qc, content = extract_title_and_query_count(page_path)
        query_data.append((rel_path, title, qc))
        if qc > 0:
            print(f"  {rel_path}: {qc}")

    # Create query-stats.md
    print("\nCreating wiki/query-stats.md...")
    query_stats_path = WIKI_DIR / "query-stats.md"

    with open(query_stats_path, 'w', encoding='utf-8') as f:
        f.write("# Query Statistics\n\n")
        f.write(f"Last updated: {datetime.now().strftime('%Y-%m-%d')}\n\n")
        f.write("## Overview\n\n")
        f.write("Centralized query count tracking for all wiki pages.\n")
        f.write("Update this file instead of modifying individual page frontmatter.\n\n")
        f.write("---\n\n")
        f.write("## Query Counts\n\n")
        f.write("| 页面路径 | 标题 | query_count |\n")
        f.write("|----------|------|-------------|\n")

        for rel_path, title, qc in sorted(query_data):
            f.write(f"| {rel_path} | {title or ''} | {qc} |\n")

    print(f"Created {query_stats_path}")

    # Remove query_count from all pages
    print("\nRemoving query_count from page frontmatter...")
    updated_count = 0

    for page_path in pages:
        rel_path, title, qc, content = extract_title_and_query_count(page_path)

        if 'query_count:' in content:
            new_content = remove_query_count_from_content(content)
            if new_content != content:
                page_path.write_text(new_content, encoding='utf-8')
                updated_count += 1
                print(f"  Updated: {rel_path}")

    print(f"Removed query_count from {updated_count} pages")

    print("\n" + "=" * 60)
    print("Done!")
    print("=" * 60)


if __name__ == "__main__":
    main()
