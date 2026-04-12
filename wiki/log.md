# Wiki Log

Chronological record of wiki operations.

---

## [2026-04-12] clean | Wiki cleanup

- Deleted 1 lowest-scoring pages (max pages: 37)
- Deleted pages:
  - [test-dummy-concept](concepts/test-dummy-concept-2.md) (score: 10.1)


---

## [2026-04-11] update | 添加 .gitignore 文件

- Created [.gitignore](../.gitignore) with standard ignore rules:
  - Python: __pycache__, *.pyc, venv/, etc.
  - IDE: .idea/, .vscode/, *.swp
  - Obsidian: .obsidian/
  - OS: .DS_Store, Thumbs.db
  - Temporary files: *.tmp, *.bak, *.log
- Pages modified: [.gitignore](../.gitignore)

---

## [2026-04-11] update | 补充 README.md - 添加 Lint Workflow

- Added **Lint Workflow** section to [README.md](../README.md)
- Workflows now complete: Ingest → Query → Lint → Score
- Pages modified: [README.md](../README.md)

---

## [2026-04-11] update | 完善 README.md - 记录项目改进

- **Filled out complete [README.md](../README.md)** with:
  - Project overview and core value proposition
  - Full directory structure
  - **Comparison table** - differences from original LLM Wiki pattern
  - Page type documentation
  - Workflow descriptions
  - Current statistics
  - Quick start guide
- **Key improvements documented** vs original LLM Wiki pattern:
  - Link format: standard Markdown `[Title](path)` instead of Obsidian `[[...]]`
  - File naming: no spaces, hyphenated lowercase
  - **Scoring system** - 4-dimensional weighted ranking
  - **Confidence field** - human-annotated credibility rating
  - **Centralized query-stats.md** - avoids modifying many files on query
  - **Selective logging** - only log when there's substantive change
  - **Helper scripts** - 4 Python scripts for automation
- Pages modified: [README.md](../README.md)

---

## [2026-04-11] update | 更新 Query Workflow - 无实质影响则不记录 log

- Updated [CLAUDE.md](../CLAUDE.md) Query Workflow:
  - Added note: only append to log.md if there was a substantive change to the wiki
  - Defined "substantive change": new pages, modified content, link changes
  - Query operations that only increment query_count do not need to be logged
- Updated [Wiki Log](log.md) Usage section with the same guidance
- **Why**: Keep log.md focused on meaningful wiki changes, reduce noise from simple queries

---

## [2026-04-11] update | 简化 calculate_scores.py

- **Simplified `scripts/calculate_scores.py`** - removed redundant title matching logic
- Now only resolves links by path (all links are standard Markdown `[text](path)` format)
- Removed `[[...]]` link detection (no pages use this format anymore)
- Verified inbound link counts remain correct (e.g., [异常检测](concepts/异常检测.md) still has 36 inbound links)

---

## [2026-04-11] update | 迁移 query_count 到统一文件

- **Migrated query_count from individual page frontmatter to centralized `wiki/query-stats.md`**
- Created `wiki/query-stats.md` with all current query counts from 37 pages
- **Removed `query_count` field from frontmatter of all wiki pages**
- Updated [CLAUDE.md](../CLAUDE.md):
  - Updated Query Workflow step 4: increment query_count in query-stats.md
  - Updated Score Workflow step 4: retrieve query_count from query-stats.md
  - Updated Frontmatter documentation - removed query_count from template
  - Added Query Statistics section documenting query-stats.md format
- **Why**: Avoid modifying many files on every query, save token cost, cleaner git history
- Note: `scripts/calculate_scores.py` needs update to read from query-stats.md

---

## [2026-04-11] update | 修改 Query Workflow - 移除默认 Score Workflow

- Updated Query Workflow in [CLAUDE.md](../CLAUDE.md):
  - Removed "Run Score Workflow" from mandatory steps
  - Moved to optional step 8, labeled "(Optional)"
  - Added note: "only when explicitly requested"
- **Why**: Avoid frequent rankings updates on every query; score updates should be intentional

---

## [2026-04-11] update | 重命名 Wiki 文件（移除空格）

- **Renamed 16 files** to remove spaces and use hyphens:
  - entities/: `PyOD 库.md` → `pyod-library.md`, `单类 SVM.md` → `one-class-svm.md`, `局部异常因子 LOF.md` → `local-outlier-factor-lof.md`
  - concepts/: `图神经网络 GNN.md` → `graph-neural-network-gnn.md`, `支持向量数据描述 SVDD.md` → `support-vector-data-description-svdd.md`, `支持向量机 SVM.md` → `support-vector-machine-svm.md`, `生成对抗网络 GAN.md` → `generative-adversarial-network-gan.md`, `自编码器 AE.md` → `autoencoder-ae.md`, `长短期记忆网络 LSTM.md` → `long-short-term-memory-lstm.md`, `门控循环单元 GRU.md` → `gated-recurrent-unit-gru.md`, `变分自编码器 VAE.md` → `variational-autoencoder-vae.md`
  - sources/: `Isolation Forest 论文.md` → `isolation-forest-paper.md`, `PyOD 2 论文.md` → `pyod-2-paper.md`, `异常检测综合笔记集合.md` → `anomaly-detection-notes-collection.md`, `深度学习异常检测综述论文 2024.md` → `deep-learning-anomaly-detection-survey-2024.md`
  - synthesis/: `算法选择指南.md` → `algorithm-selection-guide.md`
- **Updated links in all 40 wiki files** to point to the new filenames
- **Updated [CLAUDE.md](../CLAUDE.md)** to add strong filename naming convention: **no spaces allowed, use lowercase hyphenated names**
- **Backup saved to `wiki_backup_2/`**
- **Why**: Filenames with spaces break Markdown link navigation in VSCode and other editors

---

## [2026-04-11] update | 修复 Wiki Scores 的 query_count

- Fixed `calculate_scores.py` to properly include query_count in:
  - Total score calculation (15% weight, no longer hardcoded to 0)
  - The ranking table (added "被查询" column)
- Updated [Wiki Scores](scores.md) with corrected rankings and query_count display
- Notable changes: [孤立森林](entities/孤立森林.md) rose to #3 due to query_count=2

---

## [2026-04-11] query | 最常用的异常检测方式是什么

- Answered user question about most commonly used anomaly detection methods
- Cited pages: [异常检测](concepts/异常检测.md), [阈值方法](concepts/阈值方法.md), [MAD (Median Absolute Deviation)](concepts/MAD.md), [Z-score](concepts/Z-score.md), [四分位法](concepts/四分位法.md), [孤立森林](entities/孤立森林.md), [局部异常因子 LOF](entities/local-outlier-factor-lof.md), [单类 SVM](entities/one-class-svm.md), [DBSCAN](entities/DBSCAN.md), [自编码器 AE](concepts/autoencoder-ae.md), [长短期记忆网络 LSTM](concepts/long-short-term-memory-lstm.md), [Transformer](concepts/Transformer.md), [生成对抗网络 GAN](concepts/generative-adversarial-network-gan.md), [深度学习异常检测方法](concepts/深度学习异常检测方法.md), [异常检测算法选择指南](synthesis/algorithm-selection-guide.md)
- Updated `query_count` for all 15 cited pages
- Summary: Covered threshold methods (MAD most recommended), traditional ML (Isolation Forest most used), and deep learning methods (AE, LSTM, Transformer, GAN)

---

## [2026-04-11] update | 完善 Query Workflow

- Updated Query Workflow in [CLAUDE.md](../CLAUDE.md) to include:
  - Step 4: Increment `query_count` for all cited wiki pages (+1)
  - Step 7: Run Score Workflow to update rankings after query
- This ensures query statistics are automatically tracked and rankings are kept current

---

## [2026-04-11] query | 孤立森林是什么

- Answered user question about 孤立森林
- Cited pages: [孤立森林](entities/孤立森林.md), [Isolation-Based Anomaly Detection 论文](sources/isolation-forest-paper.md)
- Manually updated `query_count` from 0 to 1 for both pages
- Note: Need to implement automated query_count increment in query workflow

---

## [2026-04-11] update | 实现 Wiki 打分系统

- Added scoring system documentation to [CLAUDE.md](../CLAUDE.md)
- Created `scripts/calculate_scores.py` - Python script to calculate page scores
- Added `query_count` field to frontmatter of all 37 wiki pages
- Generated [Wiki Scores](scores.md) with:
  - **总排名** - weighted composite score (35% inbound links, 25% content richness, 25% confidence, 15% query count)
  - **分项排名** - separate rankings for each metric
  - **详细数据** - per-page breakdown of all components
- Top 5 pages:
  1. [异常检测](concepts/异常检测.md) (69.2) - most referenced (36 inbound links)
  2. [阈值方法](concepts/阈值方法.md) (57.8) - highest content richness (100)
  3. [异常检测综合笔记集合](sources/anomaly-detection-notes-collection.md) (49.0)
  4. [孤立森林](entities/孤立森林.md) (47.4)
  5. [单类 SVM](entities/one-class-svm.md) (46.8)
- Updated [Wiki Index](index.md) to include scores page link
- Pages modified: [CLAUDE.md](../CLAUDE.md), [Wiki Index](index.md), all wiki pages (added query_count)

---

## [2026-04-11] update | 批量添加 Confidence 字段到所有页面

- Added `confidence` field to **all 40 wiki pages**:
  - 5 entity pages: all `high` (mature algorithms and libraries)
  - 29 concept pages:
    - 26 `high` (mature ML/DL concepts: AE, VAE, GAN, LSTM, GRU, Transformer, GNN, etc.)
    - 3 `medium` (newer/hybrid methods: 扩散模型, 归一化流, 支持向量数据描述 SVDD, 深度学习异常检测方法)
  - 4 source pages:
    - 3 `high` (peer-reviewed papers: Isolation Forest, PyOD 2, 深度学习综述)
    - 1 `medium` (综合笔记集合)
  - 1 synthesis page: `medium` (算法选择指南)
- Confidence assignment based on: maturity, source authority, consensus, and verification
- Pages modified: all wiki/entities/*.md, wiki/concepts/*.md, wiki/sources/*.md, wiki/synthesis/*.md

---

## [2026-04-11] update | 添加 Confidence 字段到 Schema

- Added `confidence` field to wiki page frontmatter in [CLAUDE.md](../CLAUDE.md)
- Updated all page templates (entity, concept, source, synthesis)
- Added confidence level documentation:
  - **high** - 成熟理论、教科书知识、多方验证
  - **medium** - 单一权威来源、较新但有一定验证的研究
  - **low** - 初步猜想、未经验证的观点、有争议的主张
- Defined 5 judgment criteria: source authority, cross-validation, evidence strength, consensus, timeliness
- Pages modified: [CLAUDE.md](../CLAUDE.md)

---

## [2026-04-11] update | 完善 CLAUDE.md 文档

- Updated [CLAUDE.md](../CLAUDE.md) with comprehensive agent schema and conventions
- Reference: LLM4Rec wiki's AGENTS.md structure
- Added sections:
  - Domain Scope - clearly define anomaly detection focus
  - Page Conventions - frontmatter standards, writing style
  - LLM Behavior Guidelines - 8 key principles for agent behavior
  - Quality Standards - quality control checklist
- Enhanced existing sections with more structure and clarity
- Pages modified: [CLAUDE.md](../CLAUDE.md)

---

## [2026-04-11] lint | 健康检查与修复

- Checked all internal cross-references
- Found and created 8 missing pages:
  - [Z-score](concepts/Z-score.md) - 基于均值和标准差的标准化分数
  - [MAD (Median Absolute Deviation)](concepts/MAD.md) - 中位数绝对偏差，鲁棒的离散度度量
  - [监督学习](concepts/监督学习.md) - 使用完全标记数据的学习范式
  - [注意力机制](concepts/注意力机制.md) - 使网络专注于输入相关部分的机制
  - [长短期记忆网络 LSTM](concepts/long-short-term-memory-lstm.md) - 特殊的 RNN，解决长序列问题
  - [门控循环单元 GRU](concepts/gated-recurrent-unit-gru.md) - LSTM 的简化版本
  - [核方法](concepts/核方法.md) - 通过核函数隐式映射到高维空间
  - [深度学习](concepts/深度学习.md) - 基于多层神经网络的表示学习
- Updated [Wiki Index](index.md) with all new concepts
- Checked for orphan pages - all pages have inbound links
- Verified consistency between pages - no contradictions found
- Identified knowledge gaps for future exploration:
  - Real-world industrial case studies
  - Performance benchmarks on public datasets
  - Implementation tutorials for deep learning methods

---

## [2026-04-11] ingest | 深度学习异常检测综述论文 2024

- Ingested comprehensive survey paper on deep learning for anomaly detection (2019-2024)
- Created source summary: [Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey](sources/deep-learning-anomaly-detection-survey-2024.md)
- Created new concept pages:
  - [深度学习异常检测方法](concepts/深度学习异常检测方法.md) - 三大类方法：重建、预测、混合
  - [扩散模型](concepts/扩散模型.md) - 基于逐步去噪的生成模型
  - [Transformer](concepts/Transformer.md) - 基于注意力机制的序列模型
  - [图神经网络 GNN](concepts/graph-neural-network-gnn.md) - 处理图结构数据的神经网络
  - [归一化流](concepts/归一化流.md) - 概率框架，通过可逆变换建模分布
  - [支持向量数据描述 SVDD](concepts/support-vector-data-description-svdd.md) - 单类分类方法
- Updated [Wiki Index](index.md) with all new pages
- Updated last_updated date in index.md

---

## [2026-04-10] lint | 修复缺失页面

- Identified 11 missing pages via lint check
- Created concept pages:
  - [评估指标](concepts/评估指标.md) - Precision, Recall, F1-score, ROC-AUC
  - [自编码器 AE](concepts/autoencoder-ae.md) - Autoencoder for anomaly detection
  - [变分自编码器 VAE](concepts/variational-autoencoder-vae.md) - Variational Autoencoder
  - [生成对抗网络 GAN](concepts/generative-adversarial-network-gan.md) - Generative Adversarial Network
  - [3σ准则](concepts/3σ准则.md) - 3-sigma rule for normal distribution
  - [四分位法](concepts/四分位法.md) - IQR method with box plots
  - [随机森林](concepts/随机森林.md) - Random Forest ensemble method
  - [无监督学习](concepts/无监督学习.md) - Unsupervised learning paradigm
  - [聚类](concepts/聚类.md) - Clustering for anomaly detection
  - [半监督学习](concepts/半监督学习.md) - Semi-supervised / novelty detection
  - [支持向量机 SVM](concepts/support-vector-machine-svm.md) - SVM and One-Class SVM
- Updated [Wiki Index](index.md) with all new concepts
- All internal links now working!

---

## [2026-04-10] ingest | Isolation Forest & PyOD 论文

- Ingested 2 converted papers from `raw/papers/`
- Created source summary: [Isolation-Based Anomaly Detection 论文](sources/isolation-forest-paper.md)
- Created source summary: [PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection](sources/pyod-2-paper.md)
- Created entity page: [PyOD 库](entities/pyod-library.md)
- Updated [孤立森林](entities/孤立森林.md) with original paper theory and algorithm details
- Updated [Wiki Index](index.md) with new pages

---

## [2026-04-10] ingest | 异常检测综合笔记集合

- Ingested 7 notes from `raw/notes/` about anomaly detection
- Created source summary: [异常检测综合笔记集合](sources/anomaly-detection-notes-collection.md)
- Created concept pages: [异常检测](concepts/异常检测.md), [阈值方法](concepts/阈值方法.md)
- Created entity pages: [孤立森林](entities/孤立森林.md), [局部异常因子 LOF](entities/local-outlier-factor-lof.md), [单类 SVM](entities/one-class-svm.md), [DBSCAN](entities/DBSCAN.md)
- Created synthesis page: [异常检测算法选择指南](synthesis/algorithm-selection-guide.md)
- Updated [Wiki Index](index.md) with all new pages

---

## [2026-04-10] init | Wiki Framework Setup

- Initialized LLM Wiki framework
- Created directory structure: `raw/` and `wiki/` with subdirectories
- Created [CLAUDE.md](../CLAUDE.md) - schema and configuration document
- Created [Wiki Index](index.md) - wiki content index
- Created this log file
- Wiki is ready for source ingestion!

---

## Usage

Entries follow this format:

```markdown
## [YYYY-MM-DD] {operation} | {title}

- Details about what was done
- Pages modified: [[Page1]], [[Page2]]
```

Operations:
- `init` - Initial setup
- `ingest` - Adding a new source
- `query` - Answering a user question (only when there's a substantive wiki change)
- `lint` - Health-checking the wiki
- `update` - Updating existing pages

**Note**: Query operations that only increment `query_count` without modifying wiki content, structure, or links do not need to be logged.

## [2026-04-12] clean | Wiki cleanup

- Deleted 1 lowest-scoring pages (max pages: 37)
- Deleted pages:
  - [test-dummy-concept](concepts/test-dummy-concept.md) (score: 10.1)
