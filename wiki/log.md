# Wiki Log

Chronological record of wiki operations.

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
