# Wiki Log

Chronological record of wiki operations.

---

## [2026-04-11] update | 完善 CLAUDE.md 文档

- Updated [[CLAUDE.md]] with comprehensive agent schema and conventions
- Reference: LLM4Rec wiki's AGENTS.md structure
- Added sections:
  - Domain Scope - clearly define anomaly detection focus
  - Page Conventions - frontmatter standards, writing style
  - LLM Behavior Guidelines - 8 key principles for agent behavior
  - Quality Standards - quality control checklist
- Enhanced existing sections with more structure and clarity
- Pages modified: [[CLAUDE.md]]

---

## [2026-04-11] lint | 健康检查与修复

- Checked all internal cross-references
- Found and created 8 missing pages:
  - [[Z-score]] - 基于均值和标准差的标准化分数
  - [[MAD]] - 中位数绝对偏差，鲁棒的离散度度量
  - [[监督学习]] - 使用完全标记数据的学习范式
  - [[注意力机制]] - 使网络专注于输入相关部分的机制
  - [[长短期记忆网络 LSTM]] - 特殊的 RNN，解决长序列问题
  - [[门控循环单元 GRU]] - LSTM 的简化版本
  - [[核方法]] - 通过核函数隐式映射到高维空间
  - [[深度学习]] - 基于多层神经网络的表示学习
- Updated [[index.md]] with all new concepts
- Checked for orphan pages - all pages have inbound links
- Verified consistency between pages - no contradictions found
- Identified knowledge gaps for future exploration:
  - Real-world industrial case studies
  - Performance benchmarks on public datasets
  - Implementation tutorials for deep learning methods

---

## [2026-04-11] ingest | 深度学习异常检测综述论文 2024

- Ingested comprehensive survey paper on deep learning for anomaly detection (2019-2024)
- Created source summary: [[深度学习异常检测综述论文 2024]]
- Created new concept pages:
  - [[深度学习异常检测方法]] - 三大类方法：重建、预测、混合
  - [[扩散模型]] - 基于逐步去噪的生成模型
  - [[Transformer]] - 基于注意力机制的序列模型
  - [[图神经网络 GNN]] - 处理图结构数据的神经网络
  - [[归一化流]] - 概率框架，通过可逆变换建模分布
  - [[支持向量数据描述 SVDD]] - 单类分类方法
- Updated [[index.md]] with all new pages
- Updated last_updated date in index.md

---

## [2026-04-10] lint | 修复缺失页面

- Identified 11 missing pages via lint check
- Created concept pages:
  - [[评估指标]] - Precision, Recall, F1-score, ROC-AUC
  - [[自编码器 AE]] - Autoencoder for anomaly detection
  - [[变分自编码器 VAE]] - Variational Autoencoder
  - [[生成对抗网络 GAN]] - Generative Adversarial Network
  - [[3σ准则]] - 3-sigma rule for normal distribution
  - [[四分位法]] - IQR method with box plots
  - [[随机森林]] - Random Forest ensemble method
  - [[无监督学习]] - Unsupervised learning paradigm
  - [[聚类]] - Clustering for anomaly detection
  - [[半监督学习]] - Semi-supervised / novelty detection
  - [[支持向量机 SVM]] - SVM and One-Class SVM
- Updated [[index.md]] with all new concepts
- All internal links now working!

---

## [2026-04-10] ingest | Isolation Forest & PyOD 论文

- Ingested 2 converted papers from `raw/papers/`
- Created source summary: [[Isolation Forest 论文]]
- Created source summary: [[PyOD 2 论文]]
- Created entity page: [[PyOD 库]]
- Updated [[孤立森林]] with original paper theory and algorithm details
- Updated [[index.md]] with new pages

---

## [2026-04-10] ingest | 异常检测综合笔记集合

- Ingested 7 notes from `raw/notes/` about anomaly detection
- Created source summary: [[异常检测综合笔记集合]]
- Created concept pages: [[异常检测]], [[阈值方法]]
- Created entity pages: [[孤立森林]], [[局部异常因子 LOF]], [[单类 SVM]], [[DBSCAN]]
- Created synthesis page: [[算法选择指南]]
- Updated [[index.md]] with all new pages

---

## [2026-04-10] init | Wiki Framework Setup

- Initialized LLM Wiki framework
- Created directory structure: `raw/` and `wiki/` with subdirectories
- Created [[CLAUDE.md]] - schema and configuration document
- Created [[index.md]] - wiki content index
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
- `query` - Answering a user question
- `lint` - Health-checking the wiki
- `update` - Updating existing pages
