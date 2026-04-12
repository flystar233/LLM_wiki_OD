# LLM_wiki_OD

LLM wiki for Anomaly Detection - 一个用 LLM 增量构建和维护的异常检测领域知识库。

---

## 项目简介

这是一个基于 **LLM Wiki 模式**的实战项目，专注于异常检测（Anomaly Detection）领域。与传统 RAG 不同，LLM Wiki 不是每次查询都从原始文档重新检索，而是让 LLM 增量构建并维护一个持久化的、结构化的、互链的 Markdown 文件集合。构建基础 [Andrej Karpathy's Gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

**核心价值：**
- ✅ **知识积累** - 知识被编译一次，持续更新
- ✅ **交叉引用** - 关联已经存在，矛盾已经标记
- ✅ **零维护成本** - LLM 做所有繁琐工作
- ✅ **人类专注高阶** - 只需要策划、提问、思考

---

## 目录结构

```
LLM_wiki_OD/
├── CLAUDE.md                      # Schema - 定义结构和规范
├── LLM Wiki.md                    # 原始创意文档
├── LLM Wiki 构建培训文档.md       # 详细的构建培训文档
├── README.md                       # 本文档
├── scripts/                        # 辅助脚本
│   ├── calculate_scores.py        # 计算页面分数和排名
│   ├── convert_links.py           # 转换链接格式
│   ├── migrate_query_stats.py     # 迁移 query_count 到统一文件
│   ├── rename_files.py            # 批量重命名文件
│   ├── init.py                    # 初始化 wiki 框架
│   └── clean.py                   # 清理低质量页面
├── raw/                            # 原始资料（不可修改）
│   ├── articles/
│   ├── papers/                    # 学术论文（PDF 转 Markdown）
│   ├── notes/                     # 个人笔记
│   └── assets/
└── wiki/                           # LLM 生成的 Wiki（可修改）
    ├── index.md                   # 内容索引
    ├── log.md                     # 操作日志
    ├── scores.md                  # 页面质量排名（自动生成）
    ├── query-stats.md             # 查询统计（集中管理）
    ├── entities/                  # 实体页面
    ├── concepts/                  # 概念页面
    ├── sources/                   # 源文件摘要
    └── synthesis/                 # 综合分析
```

---

## 与原始 LLM Wiki 模式的差异与改进

本项目在原始 LLM Wiki 理念基础上进行了多项实用改进：

| 方面 | 原始 LLM Wiki 理念 | 本项目实现 | 改进说明 |
|------|-------------------|-----------|---------|
| **链接格式** | Obsidian 风格 `[[Page Title]]` | 标准 Markdown `[Title](relative/path.md)` | ✅ 在 VSCode、GitHub 等任意 Markdown 阅读器中都能正常跳转 |
| **文件命名** | 未明确规范 | **强制无空格**，使用小写连字符 | ✅ 避免空格导致的链接跳转问题 |
| **打分系统** | 无 | ✅ 有（scripts/calculate_scores.py） | 自动评估页面重要性和质量，4 维度加权：<br>- 被引用数 (35%)<br>- 内容充实度 (25%)<br>- Confidence (25%)<br>- 被查询数 (15%) |
| **Confidence 字段** | 无 | ✅ 有（high/medium/low） | 人工标注内容可信度，用于质量评估 |
| **Query Count 管理** | 无（或在各页面 frontmatter） | ✅ 集中在 `wiki/query-stats.md` | 避免每次查询都修改多个文件，节省 token，简化 git 历史 |
| **Log 记录策略** | 每次 query 都记录 | ✅ 仅在有实质影响时记录 | 减少 log 噪音，仅记录：新页面、内容修改、链接变更 |
| **Skill 命令** | 无 | ✅ 6 个 skill 命令 | `/init`, `/ingest`, `/query`, `/lint`, `/score`, `/clean` |
| **辅助脚本** | 无 | ✅ 6 个 Python 脚本 | 自动化常见维护任务 |

---

## Wiki 页面类型

| 类型 | 目录 | 用途 | 示例 |
|------|------|------|------|
| **Entity** | `wiki/entities/` | 具体的工具、算法、库 | [孤立森林](wiki/entities/孤立森林.md), [PyOD 库](wiki/entities/pyod-library.md) |
| **Concept** | `wiki/concepts/` | 抽象的想法、理论、方法 | [异常检测](wiki/concepts/异常检测.md), [阈值方法](wiki/concepts/阈值方法.md) |
| **Source** | `wiki/sources/` | 原始资料的摘要 | [Isolation Forest 论文](wiki/sources/isolation-forest-paper.md) |
| **Synthesis** | `wiki/synthesis/` | 跨多个资料的综合分析 | [异常检测算法选择指南](wiki/synthesis/algorithm-selection-guide.md) |

---

## 工作流

### 1. Ingest Workflow（添加资料）

```
Input: 新资料放入 raw/ 对应目录
Steps:
  1. 保存原始资料到 raw/（不可修改）
  2. 读取并讨论关键要点
  3. 创建源摘要 → wiki/sources/
  4. 更新实体页面 → wiki/entities/
  5. 更新概念页面 → wiki/concepts/
  6. 创建综合分析（如需要）→ wiki/synthesis/
  7. 更新 wiki/index.md
  8. 追加 wiki/log.md
```

### 2. Query Workflow（查询）

```
Input: 用户问题
Steps:
  1. 读取 wiki/index.md 找到相关页面
  2. 读取相关 wiki 页面
  3. 综合答案，引用 wiki 页面
  4. **Increment query_count** 在 wiki/query-stats.md 中（+1）
  5. 如果答案有价值，创建新的 synthesis 页面
  6. 更新 wiki/index.md（如需要）
  7. **追加 wiki/log.md** - 仅当有实质性改变时
```

### 3. Lint Workflow（健康检查）

```
Trigger: 定期或按需
Steps:
  1. 检查页面之间的矛盾
  2. 查找被新资料覆盖的过时声明
  3. 识别孤儿页面（没有入站链接的页面）
  4. 查找提到但缺失页面的重要概念
  5. 检查交叉引用
  6. 建议新的问题和资料来源
  7. 追加 wiki/log.md
```

### 4. Score Workflow（打分）

```
Trigger: 页面变更后或按需
Steps:
  1. 计算每个页面的入站链接数
  2. 计算内容充实度分数
  3. 转换 confidence 为数值分数
  4. 从 wiki/query-stats.md 读取查询数
  5. 计算加权总分
  6. 更新 wiki/scores.md
```

### 5. Clean Workflow（清理）

```
Trigger: 按需或 wiki 大小超过限制
Steps:
  1. 统计 entities/、concepts/、sources/、synthesis/ 目录下的 wiki 页面总数
  2. 如果页面数 ≤ max-pages（默认 500）：报告并退出，无需操作
  3. 如果页面数 > max-pages：
     - 读取 wiki/scores.md 获取总排名
     - 识别要删除的最低分页面（N = 总数 - max-pages）
     - 删除这些 wiki 页面文件
     - 对所有剩余 wiki 页面：移除指向被删页面的链接
     - 更新 wiki/index.md - 从索引中移除被删页面
     - 更新 wiki/query-stats.md - 移除被删页面的条目
     - 追加 wiki/log.md - 记录清理操作和被删页面列表
```

---

## Skill 命令

项目提供了 6 个 skill 命令来自动化常见工作流：

| 命令 | 说明 | 示例用法 |
|------|------|---------|
| **`/init`** | 初始化新的 LLM wiki 框架 | `/init` 或 `/init --domain "Machine Learning"` |
| **`/ingest`** | 摄入新资料到 wiki | `/ingest raw/articles/my-article.md` |
| **`/query`** | 查询知识库 | `/query What is Isolation Forest?` |
| **`/lint`** | 检查 wiki 质量问题 | `/lint` |
| **`/score`** | 运行评分系统更新排名 | `/score` |
| **`/clean`** | 清理低质量页面（保留 N 页） | `/clean` 或 `/clean --max-pages 100 --dry-run` |

---

## 当前统计

（截至 2026-04-12）

| 指标 | 数量 |
|------|------|
| **Wiki 页面总数** | 37 |
| - Entity 页面 | 5 |
| - Concept 页面 | 27 |
| - Source 页面 | 4 |
| - Synthesis 页面 | 1 |
| **Skill 命令** | 6 个 |
| - `/init`, `/ingest`, `/query` |
| - `/lint`, `/score`, `/clean` |
| **辅助脚本** | 6 个 |
| **原始资料** | 10 份 |
| - 笔记 | 7 篇 |
| - 论文 | 3 篇 |
| **最高排名页面** | [异常检测](wiki/concepts/异常检测.md) (76.1 分) |

---

## 快速开始

### 浏览 Wiki

1. 用 Obsidian 打开本仓库（推荐，最佳图视图）
2. 或用任意 Markdown 阅读器打开 `wiki/index.md`
3. 查看 `wiki/scores.md` 了解页面排名

### 构建你自己的 LLM Wiki

1. 复制本框架
2. 使用 `/init` 命令初始化：
   - 纯初始化：`/init`
   - 自定义领域：`/init --domain "Your Domain Name"`
3. 把第一批资料放入 `raw/`
4. 使用 `/ingest` 命令摄入资料：
   - `/ingest raw/articles/your-article.md`

详细步骤请参考：[LLM Wiki 构建培训文档.md](LLM%20Wiki%20构建培训文档.md)

---

## 相关文档

- [LLM Wiki.md](LLM%20Wiki.md) - 原始创意文档
- [LLM Wiki 构建培训文档.md](LLM%20Wiki%20构建培训文档.md) - 详细的构建教程
- [CLAUDE.md](CLAUDE.md) - Schema 配置文档
- [wiki/index.md](wiki/index.md) - Wiki 内容索引
- [wiki/log.md](wiki/log.md) - 操作日志
- [wiki/scores.md](wiki/scores.md) - 页面排名

---

## 致谢

本项目基于 LLM Wiki 模式，灵感来自：
- Vannevar Bush's Memex (1945)
- Obsidian
- 与 Claude 的对话

---

*Happy wiki building!* 🚀
