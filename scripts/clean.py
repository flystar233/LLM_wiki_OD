#!/usr/bin/env python3
"""
Wiki Clean Script
Cleans the wiki by removing lowest-scoring pages when exceeding N pages.
"""

import os
import re
import sys
import argparse
from pathlib import Path
from datetime import datetime
from collections import defaultdict


WIKI_DIR = Path("wiki")
ENTITIES_DIR = WIKI_DIR / "entities"
CONCEPTS_DIR = WIKI_DIR / "concepts"
SOURCES_DIR = WIKI_DIR / "sources"
SYNTHESIS_DIR = WIKI_DIR / "synthesis"


def get_all_wiki_pages():
    """Get all wiki pages from the four main directories."""
    pages = []
    for page_dir in [ENTITIES_DIR, CONCEPTS_DIR, SOURCES_DIR, SYNTHESIS_DIR]:
        if page_dir.exists():
            for md_file in page_dir.glob("*.md"):
                pages.append(md_file)
    return pages


def load_scores():
    """Load scores from scores.md and return a list sorted by total score ascending."""
    scores_path = WIKI_DIR / "scores.md"
    if not scores_path.exists():
        print("Error: scores.md not found. Please run /score first.")
        return None

    content = scores_path.read_text(encoding='utf-8')
    page_scores = []

    in_table = False
    for line in content.split('\n'):
        if line.startswith('| 排名 | 页面 | 类型 | 总分 |'):
            in_table = True
            continue
        if in_table and line.startswith('|------|------|------|------|'):
            continue
        if in_table and line.strip() == '':
            break
        if in_table and line.startswith('|'):
            parts = [p.strip() for p in line.split('|')[1:-1]]
            if len(parts) >= 8:
                # Extract the link path from the markdown link
                page_match = re.search(r'\[([^\]]+)\]\(([^)]+)\)', parts[1])
                if page_match:
                    title, rel_path = page_match.groups()
                    total_score = float(parts[3])
                    page_scores.append({
                        'rel_path': rel_path,
                        'title': title,
                        'total_score': total_score,
                        'type': parts[2]
                    })

    # Sort by total score ascending (lowest first)
    page_scores.sort(key=lambda x: x['total_score'])
    return page_scores


def remove_links_to_deleted_pages(remaining_pages, deleted_rel_paths):
    """Remove all links to deleted pages from remaining pages."""
    # Build a map of absolute paths for remaining pages
    remaining_abs_paths = set(p.resolve() for p in remaining_pages)

    for page_path in remaining_pages:
        content = page_path.read_text(encoding='utf-8')
        original_content = content

        # Find all markdown links: [text](path)
        def replace_link(match):
            link_text = match.group(1)
            link_path = match.group(2)

            # Skip external URLs
            if link_path.startswith(('http://', 'https://', 'mailto:')):
                return match.group(0)

            # Calculate absolute path of the link
            try:
                from_dir = page_path.parent
                ref_path_abs = (from_dir / link_path).resolve()
                ref_rel_path = str(ref_path_abs.relative_to(WIKI_DIR)).replace('\\', '/')

                # If this links to a deleted page, remove the link
                if ref_rel_path in deleted_rel_paths:
                    return link_text  # Just keep the text, no link
            except:
                pass

            return match.group(0)

        # Replace links
        content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', replace_link, content)

        # Write back if changed
        if content != original_content:
            page_path.write_text(content, encoding='utf-8')
            print(f"  Updated links in: {page_path.relative_to(WIKI_DIR)}")


def update_index(deleted_rel_paths):
    """Remove deleted pages from index.md."""
    index_path = WIKI_DIR / "index.md"
    if not index_path.exists():
        return

    content = index_path.read_text(encoding='utf-8')
    original_content = content

    # Remove links to deleted pages
    for del_path in deleted_rel_paths:
        # Pattern to match links to this path
        pattern = rf'- \[[^\]]+\]\({re.escape(del_path)}\)[^\n]*\n?'
        content = re.sub(pattern, '', content)

    if content != original_content:
        index_path.write_text(content, encoding='utf-8')
        print("  Updated index.md")


def update_query_stats(deleted_rel_paths):
    """Remove deleted pages from query-stats.md."""
    stats_path = WIKI_DIR / "query-stats.md"
    if not stats_path.exists():
        return

    content = stats_path.read_text(encoding='utf-8')
    original_content = content
    lines = content.split('\n')
    new_lines = []

    in_table = False
    for line in lines:
        if line.startswith('| 页面路径 | 标题 | query_count |'):
            in_table = True
            new_lines.append(line)
            continue

        if in_table and line.startswith('|----------|------|-------------|'):
            new_lines.append(line)
            continue

        if in_table and line.strip() == '':
            in_table = False
            new_lines.append(line)
            continue

        if in_table and line.startswith('|'):
            parts = [p.strip() for p in line.split('|')[1:-1]]
            if len(parts) >= 1 and parts[0] in deleted_rel_paths:
                continue  # Skip this line

        new_lines.append(line)

    content = '\n'.join(new_lines)
    if content != original_content:
        stats_path.write_text(content, encoding='utf-8')
        print("  Updated query-stats.md")


def append_to_log(deleted_pages, max_pages):
    """Append the clean operation to log.md (insert after the header)."""
    log_path = WIKI_DIR / "log.md"
    if not log_path.exists():
        return

    content = log_path.read_text(encoding='utf-8')
    timestamp = datetime.now().strftime('%Y-%m-%d')

    log_entry = f"\n---\n\n## [{timestamp}] clean | Wiki cleanup\n\n"
    log_entry += f"- Deleted {len(deleted_pages)} lowest-scoring pages (max pages: {max_pages})\n"
    log_entry += "- Deleted pages:\n"
    for page in deleted_pages:
        log_entry += f"  - [{page['title']}]({page['rel_path']}) (score: {page['total_score']})\n"
    log_entry += "\n"

    # Insert after the header section:
    # # Wiki Log
    #
    # Chronological record of wiki operations.
    #
    header_marker = "Chronological record of wiki operations.\n"
    insert_pos = content.find(header_marker)
    if insert_pos != -1:
        insert_pos += len(header_marker)
        new_content = content[:insert_pos] + log_entry + content[insert_pos:]
    else:
        # Fallback: append to end
        new_content = content + log_entry

    log_path.write_text(new_content, encoding='utf-8')
    print("  Updated log.md")


def main(dry_run=False, max_pages=500):
    print("=" * 60)
    print("Wiki Clean Script")
    print("=" * 60)

    # Get all wiki pages
    all_pages = get_all_wiki_pages()
    print(f"\nTotal wiki pages: {len(all_pages)}")
    print(f"Maximum pages to keep: {max_pages}")

    if len(all_pages) <= max_pages:
        print(f"\nWiki has {max_pages} or fewer pages. No cleanup needed.")
        return

    # Need to delete some pages
    num_to_delete = len(all_pages) - max_pages
    print(f"\nWiki exceeds {max_pages} pages. Need to delete {num_to_delete} pages.")

    # Load scores
    print("\nLoading scores...")
    page_scores = load_scores()
    if page_scores is None:
        return

    # Build a map from rel_path to absolute path
    rel_path_to_abs = {}
    for page_path in all_pages:
        rel_path = str(page_path.relative_to(WIKI_DIR)).replace('\\', '/')
        rel_path_to_abs[rel_path] = page_path

    # Filter to only existing pages in scores
    existing_page_scores = []
    for ps in page_scores:
        if ps['rel_path'] in rel_path_to_abs:
            existing_page_scores.append(ps)

    # Get the lowest-scoring pages to delete
    pages_to_delete = existing_page_scores[:num_to_delete]

    print(f"\nPages to delete (lowest {num_to_delete} scores):")
    for i, page in enumerate(pages_to_delete, 1):
        print(f"  {i}. [{page['title']}]({page['rel_path']}) - score: {page['total_score']}")

    if dry_run:
        print("\nDry run complete. No changes made.")
        return

    # Confirm deletion
    response = input(f"\nAre you sure you want to delete these {num_to_delete} pages? (yes/no): ")
    if response.lower() != 'yes':
        print("Aborted.")
        return

    # Delete the pages
    print("\nDeleting pages...")
    deleted_rel_paths = set()
    deleted_pages_info = []
    for page in pages_to_delete:
        abs_path = rel_path_to_abs[page['rel_path']]
        abs_path.unlink()
        deleted_rel_paths.add(page['rel_path'])
        deleted_pages_info.append(page)
        print(f"  Deleted: {page['rel_path']}")

    # Get remaining pages
    remaining_pages = get_all_wiki_pages()

    # Remove links to deleted pages
    print("\nRemoving links to deleted pages...")
    remove_links_to_deleted_pages(remaining_pages, deleted_rel_paths)

    # Update index.md
    print("\nUpdating index.md...")
    update_index(deleted_rel_paths)

    # Update query-stats.md
    print("\nUpdating query-stats.md...")
    update_query_stats(deleted_rel_paths)

    # Append to log.md
    print("\nUpdating log.md...")
    append_to_log(deleted_pages_info, max_pages)

    print("\n" + "=" * 60)
    print("Cleanup complete!")
    print("Note: Please run /score now to update scores.md.")
    print("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Clean wiki by removing lowest-scoring pages')
    parser.add_argument('--max-pages', type=int, default=500,
                        help='Maximum number of pages to keep (default: 500)')
    parser.add_argument('--dry-run', action='store_true',
                        help='Show what would be deleted without making changes')
    args = parser.parse_args()

    main(dry_run=args.dry_run, max_pages=args.max_pages)
