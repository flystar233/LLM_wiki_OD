#!/usr/bin/env python3
"""
Convert Obsidian-style [[Page Title]] links to standard Markdown [Page Title](path.md) links.
Uses filename matching for more robust conversion.
"""

import os
import re
from pathlib import Path


WIKI_DIR = Path("wiki")
BACKUP_DIR = Path("wiki_backup")


def get_all_wiki_pages():
    """Get all wiki pages with their titles and paths."""
    pages = []
    subdirs = ["entities", "concepts", "sources", "synthesis"]

    # Also include root wiki files
    for md_file in WIKI_DIR.glob("*.md"):
        pages.append(md_file)

    # Include subdirectories
    for subdir in subdirs:
        page_dir = WIKI_DIR / subdir
        if page_dir.exists():
            for md_file in page_dir.glob("*.md"):
                pages.append(md_file)

    return pages


def extract_title_from_file(file_path):
    """Extract page title from # header."""
    content = file_path.read_text(encoding='utf-8')
    # Try to find first # header
    header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if header_match:
        return header_match.group(1).strip()
    # Fallback to filename
    return file_path.stem


def build_link_maps(pages):
    """Build maps for link conversion: title -> path and stem -> (title, path)."""
    title_to_path = {}
    stem_to_info = {}

    for page_path in pages:
        title = extract_title_from_file(page_path)
        title_to_path[title] = page_path.resolve()
        stem_to_info[page_path.stem] = (title, page_path.resolve())

    return title_to_path, stem_to_info


def get_relative_path(from_path, to_path):
    """Calculate relative path from one file to another."""
    from_dir = from_path.parent
    rel_path = os.path.relpath(to_path, from_dir)
    # Convert Windows backslashes to forward slashes
    return rel_path.replace('\\', '/')


def replace_wiki_links(content, from_file, title_to_path, stem_to_info):
    """Replace [[Page Title]] with [Page Title](relative/path.md)."""

    # Function to replace each match
    def replace_match(match):
        link_text = match.group(1)

        # First try exact title match
        if link_text in title_to_path:
            to_path = title_to_path[link_text]
            rel_path = get_relative_path(from_file, to_path)
            return f'[{link_text}]({rel_path})'

        # Try stem match (for cases where title != stem)
        if link_text in stem_to_info:
            title, to_path = stem_to_info[link_text]
            rel_path = get_relative_path(from_file, to_path)
            return f'[{title}]({rel_path})'

        # Special case: if link_text is a filename with .md
        if link_text.endswith('.md'):
            # Look for this file in wiki
            potential_path = WIKI_DIR / link_text
            if potential_path.exists():
                rel_path = get_relative_path(from_file, potential_path.resolve())
                title = extract_title_from_file(potential_path)
                return f'[{title}]({rel_path})'

        # If not found, leave as-is but warn
        print(f"  Warning: Title not found: [[{link_text}]]")
        return match.group(0)

    # Skip code blocks - replace them with placeholders temporarily
    code_blocks = []
    def save_code_block(match):
        code_blocks.append(match.group(0))
        return f"__CODE_BLOCK_{len(code_blocks)-1}__"

    # Save code blocks
    content = re.sub(r'```[\s\S]*?```', save_code_block, content)

    # Replace wiki links (not in code blocks)
    content = re.sub(r'\[\[([^\]]+)\]\]', replace_match, content)

    # Restore code blocks
    for i, code_block in enumerate(code_blocks):
        content = content.replace(f"__CODE_BLOCK_{i}__", code_block)

    return content


def backup_wiki():
    """Backup wiki directory before conversion."""
    import shutil
    if BACKUP_DIR.exists():
        shutil.rmtree(BACKUP_DIR)
    shutil.copytree(WIKI_DIR, BACKUP_DIR)
    print(f"Backed up wiki to {BACKUP_DIR}")


def main():
    print("=" * 60)
    print("Wiki Link Converter v2")
    print("=" * 60)

    # Get all pages
    pages = get_all_wiki_pages()
    print(f"\nFound {len(pages)} wiki pages")

    # Build title map and stem map
    title_to_path, stem_to_info = build_link_maps(pages)
    print(f"\nBuilt maps:")
    print(f"  - Titles: {len(title_to_path)}")
    print(f"  - Stems: {len(stem_to_info)}")

    # Print some debug info
    print("\nStem mappings:")
    for stem, (title, path) in sorted(stem_to_info.items())[:10]:
        print(f"  [{stem}] -> {title}")

    # Backup first
    print("\nBacking up wiki...")
    backup_wiki()

    # Convert each file
    print("\nConverting links...")
    converted_count = 0

    for page_path in pages:
        content = page_path.read_text(encoding='utf-8')

        # Check if there are any wiki links
        if '[[' not in content:
            continue

        print(f"\nProcessing {page_path}:")
        new_content = replace_wiki_links(content, page_path, title_to_path, stem_to_info)

        if new_content != content:
            page_path.write_text(new_content, encoding='utf-8')
            converted_count += 1
            print(f"  Converted links in {page_path}")

    print(f"\n{'=' * 60}")
    print(f"Done! Converted {converted_count} files")
    print(f"Backup saved to {BACKUP_DIR}")
    print('=' * 60)


if __name__ == "__main__":
    main()
