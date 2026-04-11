# Wiki Index

Last updated: 2026-04-11

## Overview

This is the entry point to the LLM-powered wiki about Anomaly Detection.

## Entities

- [孤立森林](entities/孤立森林.md) - 高效的无监督异常检测算法，基于随机划分
- [局部异常因子 LOF](entities/local-outlier-factor-lof.md) - 基于密度的异常检测，支持无监督和半监督模式
- [单类 SVM](entities/one-class-svm.md) - 半监督异常检测，只有正常数据时使用
- [DBSCAN](entities/DBSCAN.md) - 基于密度的聚类算法，可用于异常检测
- [PyOD 库](entities/pyod-library.md) - Python 异常检测库，包含 45+ 算法

## Concepts

### 异常检测核心
- [异常检测](concepts/异常检测.md) - 识别数据集中异常或不寻常模式的技术
- [评估指标](concepts/评估指标.md) - 精确率、召回率、F1-score、ROC-AUC 等

### 统计方法
- [阈值方法](concepts/阈值方法.md) - Z-score、MAD、KDE-Weighted、MTT 四种阈值确定方法
- [3σ准则](concepts/3σ准则.md) - 基于正态分布的传统异常检测方法
- [四分位法](concepts/四分位法.md) - 基于四分位数和箱线图的鲁棒异常检测方法
- [Z-score](concepts/Z-score.md) - 基于均值和标准差的标准化分数
- [MAD (Median Absolute Deviation)](concepts/MAD.md) - 中位数绝对偏差，鲁棒的离散度度量

### 机器学习范式
- [监督学习](concepts/监督学习.md) - 使用完全标记数据的学习范式
- [无监督学习](concepts/无监督学习.md) - 使用未标记数据的学习范式，离群点检测
- [半监督学习](concepts/半监督学习.md) - 只有正常数据的学习范式，新奇点检测
- [聚类](concepts/聚类.md) - 将数据分组，可用于异常检测

### 具体算法
- [随机森林](concepts/随机森林.md) - 集成学习方法，多棵决策树组合
- [支持向量机 SVM](concepts/support-vector-machine-svm.md) - 最大间隔分类器，包括 One-Class 变体
- [核方法](concepts/核方法.md) - 通过核函数隐式映射到高维空间

### 深度学习基础
- [深度学习](concepts/深度学习.md) - 基于多层神经网络的表示学习
- [注意力机制](concepts/注意力机制.md) - 使网络专注于输入相关部分的机制
- [长短期记忆网络 LSTM](concepts/long-short-term-memory-lstm.md) - 特殊的 RNN，解决长序列问题
- [门控循环单元 GRU](concepts/gated-recurrent-unit-gru.md) - LSTM 的简化版本

### 深度学习异常检测方法
- [深度学习异常检测方法](concepts/深度学习异常检测方法.md) - 深度学习异常检测方法分类综述（重建、预测、混合）
- [自编码器 AE](concepts/autoencoder-ae.md) - 通过重建误差检测异常的神经网络
- [变分自编码器 VAE](concepts/variational-autoencoder-vae.md) - 概率化的自编码器变体
- [生成对抗网络 GAN](concepts/generative-adversarial-network-gan.md) - 对抗训练的生成模型
- [扩散模型](concepts/扩散模型.md) - 基于逐步去噪的生成模型
- [Transformer](concepts/Transformer.md) - 基于注意力机制的序列模型
- [图神经网络 GNN](concepts/graph-neural-network-gnn.md) - 处理图结构数据的神经网络

### 传统与深度学习融合
- [归一化流](concepts/归一化流.md) - 概率框架，通过可逆变换建模分布
- [支持向量数据描述 SVDD](concepts/support-vector-data-description-svdd.md) - 单类分类方法，定义正常数据边界

## Sources

- [异常检测综合笔记集合](sources/anomaly-detection-notes-collection.md) - 包含 7 篇异常检测学习笔记的综合资料
- [Isolation-Based Anomaly Detection 论文](sources/isolation-forest-paper.md) - 孤立森林原始论文 (Liu et al., 2012)
- [PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection](sources/pyod-2-paper.md) - PyOD 2 库论文 (Chen et al., 2024)
- [Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey](sources/deep-learning-anomaly-detection-survey-2024.md) - 深度学习异常检测最新进展综述 (Huang et al., 2024)

## Synthesis

- [异常检测算法选择指南](synthesis/algorithm-selection-guide.md) - 异常检测算法选择的快速决策指南

## Scores

- [Wiki Scores](scores.md) - 页面质量和重要性排名（基于被引用数、内容充实度、confidence、被查询数）

## Comparisons

*(No comparisons yet)*

---

## How to Use This Wiki

1. **Ingest sources**: Add documents to `raw/` and ask the LLM to "ingest" them
2. **Ask questions**: Query the wiki about the knowledge it contains
3. **Lint periodically**: Ask the LLM to check for consistency and gaps
4. **Update scores**: Run `python scripts/calculate_scores.py` to refresh page rankings

See [CLAUDE.md](../CLAUDE.md) for full documentation on the wiki structure and workflows.
