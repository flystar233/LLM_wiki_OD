#!/usr/bin/env python3
"""
Wiki Scoring System
Calculates scores for all wiki pages based on:
- Inbound links (35%)
- Content richness (25%)
- Confidence (25%)
- Query count (15%) - read from query-stats.md
"""

import os
import re
from pathlib import Path
from collections import defaultdict
from datetime import datetime


WIKI_DIR = Path("wiki")
ENTITIES_DIR = WIKI_DIR / "entities"
CONCEPTS_DIR = WIKI_DIR / "concepts"
SOURCES_DIR = WIKI_DIR / "sources"
SYNTHESIS_DIR = WIKI_DIR / "synthesis"


def get_all_wiki_pages():
    pages = []
    for page_dir in [ENTITIES_DIR, CONCEPTS_DIR, SOURCES_DIR, SYNTHESIS_DIR]:
        if page_dir.exists():
            for md_file in page_dir.glob("*.md"):
                pages.append(md_file)
    return pages


def extract_title_from_frontmatter(content):
    header_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if header_match:
        return header_match.group(1).strip()
    return None


def extract_frontmatter(content):
    fm = {}
    if content.startswith('---'):
        end = content.find('---', 3)
        if end != -1:
            fm_content = content[3:end]
            for line in fm_content.split('\n'):
                line = line.strip()
                if ':' in line:
                    key, value = line.split(':', 1)
                    key = key.strip()
                    value = value.strip()
                    if value.startswith(('"', "'")) and value.endswith(('"', "'")):
                        value = value[1:-1]
                    if value.startswith('[') and value.endswith(']'):
                        value = [v.strip() for v in value[1:-1].split(',') if v.strip()]
                    elif value.isdigit():
                        value = int(value)
                    fm[key] = value
    return fm


def calculate_content_richness(content):
    main_content = content
    if content.startswith('---'):
        end = content.find('---', 3)
        if end != -1:
            main_content = content[end+3:]

    words = re.findall(r'\S+', main_content)
    word_count = len(words)

    if word_count <= 200:
        base_score = (word_count / 200) * 20
    elif word_count <= 500:
        base_score = 20 + ((word_count - 200) / 300) * 20
    elif word_count <= 1000:
        base_score = 40 + ((word_count - 500) / 500) * 10
    else:
        base_score = 50

    code_blocks = len(re.findall(r'```[\s\S]*?```', main_content))
    table_lines = re.findall(r'^\|.*\|$', main_content, re.MULTILINE)
    tables = len(table_lines) // 3 if len(table_lines) >= 3 else 0
    math_formulas = len(re.findall(r'\$\$[\s\S]*?\$\$|\$[^\$]+\$', main_content))
    sections = len(re.findall(r'^##+\s+.+$', main_content, re.MULTILINE))
    cross_refs = set(re.findall(r'\[([^\]]+)\]\(([^)]+)\)', main_content))

    richness = base_score + (code_blocks * 5) + (tables * 10) + \
               (math_formulas * 3) + (sections * 2) + len(cross_refs)

    return richness, {
        'word_count': word_count,
        'code_blocks': code_blocks,
        'tables': tables,
        'math_formulas': math_formulas,
        'sections': sections,
        'cross_refs': len(cross_refs)
    }


def confidence_to_score(confidence):
    if confidence == 'high':
        return 100
    elif confidence == 'medium':
        return 60
    elif confidence == 'low':
        return 30
    return 50


def load_query_stats():
    query_stats = {}
    query_stats_path = WIKI_DIR / "query-stats.md"
    if not query_stats_path.exists():
        return query_stats
    content = query_stats_path.read_text(encoding='utf-8')
    in_table = False
    for line in content.split('\n'):
        if line.startswith('| 页面路径 | 标题 | query_count |'):
            in_table = True
            continue
        if in_table and line.startswith('|----------|------|-------------|'):
            continue
        if in_table and line.strip() == '':
            break
        if in_table and line.startswith('|'):
            parts = [p.strip() for p in line.split('|')[1:-1]]
            if len(parts) >= 3:
                rel_path = parts[0]
                qc_str = parts[2]
                if qc_str.isdigit():
                    query_stats[rel_path] = int(qc_str)
    return query_stats


def main():
    print("=" * 60)
    print("Wiki Scoring System")
    print("=" * 60)

    print("\nLoading query stats...")
    query_stats = load_query_stats()
    print(f"Loaded query counts for {len(query_stats)} pages")

    pages = get_all_wiki_pages()
    print(f"\nFound {len(pages)} wiki pages")

    page_data = {}
    title_to_path = {}
    rel_path_to_page = {}

    for page_path in pages:
        content = page_path.read_text(encoding='utf-8')
        fm = extract_frontmatter(content)
        title = extract_title_from_frontmatter(content)
        if not title:
            title = page_path.stem.replace('-', ' ').title()
        rel_path = str(page_path.relative_to(WIKI_DIR)).replace('\\', '/')
        page_data[page_path] = {
            'path': page_path,
            'rel_path': rel_path,
            'title': title,
            'content': content,
            'frontmatter': fm,
        }
        title_to_path[title] = page_path
        rel_path_to_page[rel_path] = page_path

    # Count inbound links
    inbound_links = defaultdict(int)

    for page_path, data in page_data.items():
        content = data['content']

        # Look for Markdown links: [title](path)
        md_links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
        for link_text, link_path in md_links:
            # Skip external URLs
            if link_path.startswith(('http://', 'https://', 'mailto:')):
                continue

            # Calculate absolute path of the link
            try:
                from_dir = page_path.parent
                ref_path_abs = (from_dir / link_path).resolve()
                # Check if this is one of our wiki pages
                for possible_path in pages:
                    if possible_path.resolve() == ref_path_abs:
                        if possible_path != page_path:
                            inbound_links[possible_path] += 1
                        break
            except:
                pass

    # Calculate content richness
    richness_scores = {}
    richness_details = {}
    for page_path, data in page_data.items():
        score, details = calculate_content_richness(data['content'])
        richness_scores[page_path] = score
        richness_details[page_path] = details

    # Find max values for normalization
    max_inbound = max(inbound_links.values()) if inbound_links else 1
    max_richness = max(richness_scores.values()) if richness_scores else 1

    # Get all query counts for normalization
    all_query_counts = []
    for page_path, data in page_data.items():
        rel_path = data['rel_path']
        qc = query_stats.get(rel_path, 0)
        all_query_counts.append(qc)
    max_query_count = max(all_query_counts) if max(all_query_counts) > 0 else 1

    # Calculate final scores
    final_scores = {}

    for page_path, data in page_data.items():
        fm = data['frontmatter']
        rel_path = data['rel_path']

        # 1. Inbound links (35%)
        raw_inbound = inbound_links.get(page_path, 0)
        norm_inbound = (raw_inbound / max_inbound) * 100

        # 2. Content richness (25%)
        raw_richness = richness_scores[page_path]
        norm_richness = (raw_richness / max_richness) * 100

        # 3. Confidence (25%)
        conf_score = confidence_to_score(fm.get('confidence', 'medium'))

        # 4. Query count (15%) - from query-stats.md
        query_count = query_stats.get(rel_path, 0)
        norm_query = (query_count / max_query_count) * 100

        # Calculate total
        total = (norm_inbound * 0.35) + (norm_richness * 0.25) + \
                (conf_score * 0.25) + (norm_query * 0.15)

        final_scores[page_path] = {
            'title': data['title'],
            'type': fm.get('type', 'unknown'),
            'total_score': round(total, 1),
            'inbound_links': raw_inbound,
            'inbound_score': round(norm_inbound, 1),
            'richness_raw': raw_richness,
            'richness_score': round(norm_richness, 1),
            'richness_details': richness_details[page_path],
            'confidence': fm.get('confidence', 'medium'),
            'confidence_score': conf_score,
            'query_count': query_count,
        }

    # Sort by total score
    sorted_pages = sorted(final_scores.items(), key=lambda x: x[1]['total_score'], reverse=True)

    # Generate scores.md
    scores_path = WIKI_DIR / "scores.md"

    with open(scores_path, 'w', encoding='utf-8') as f:
        f.write("# Wiki Scores\n\n")
        f.write(f"Last updated: {datetime.now().strftime('%Y-%m-%d')}\n\n")
        f.write("## Overview\n\n")
        f.write("Wiki 页面质量和重要性排名，基于以下指标加权计算（总分 100 分）：\n\n")
        f.write("| 指标 | 权重 | 说明 |\n")
        f.write("|------|------|------|\n")
        f.write("| 被引用数 | 35% | 其他页面引用该页面的次数 |\n")
        f.write("| 内容充实度 | 25% | 内容深度、代码块、表格、公式等 |\n")
        f.write("| Confidence | 25% | 内容可信度 |\n")
        f.write("| 被查询数 | 15% | 用户查询时被引用的次数（来自 query-stats.md）|\n\n")

        f.write("---\n\n")
        f.write("## 总排名\n\n")
        f.write("| 排名 | 页面 | 类型 | 总分 | 被引用 | 充实度 | Confidence | 被查询 |\n")
        f.write("|------|------|------|------|--------|--------|------------|--------|\n")

        for idx, (page_path, data) in enumerate(sorted_pages, 1):
            title = data['title']
            rel_path_for_link = str(page_path.relative_to(WIKI_DIR)).replace('\\', '/')
            f.write(f"| {idx} | [{title}]({rel_path_for_link}) | {data['type']} | {data['total_score']} | {data['inbound_links']} | {data['richness_score']} | {data['confidence']} | {data['query_count']} |\n")

    print(f"\nGenerated {scores_path}")
    print("\n" + "=" * 60)
    print("Done!")
    print("=" * 60)


if __name__ == "__main__":
    main()
