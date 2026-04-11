---
type: concept
tags: [traditional-method, svdd, one-class-classification, hybrid]
last_updated: 2026-04-11
sources: [深度学习异常检测综述论文 2024]
confidence: medium
---

# 支持向量数据描述 SVDD

## 概述

支持向量数据描述（Support Vector Data Description，SVDD）是一种传统机器学习方法，用于定义正常数据点周围的边界，有效区分正常数据和异常数据。与二分类不同，SVDD 特别适用于**单类分类任务**，即只有正常数据可用的情况。

## 核心原理

### 基本思想

SVDD 的目标是找到一个能够包围所有（或尽可能多）正常数据点的最小超球体。超球体由中心 \( \mathbf{c} \) 和半径 \( R \) 定义。

对于新的数据点 \( \mathbf{x} \)：
- 如果 \( \|\mathbf{x} - \mathbf{c}\| \leq R \) → 正常
- 如果 \( \|\mathbf{x} - \mathbf{c}\| > R \) → 异常

### 核技巧

与 SVM 类似，SVDD 可以使用核技巧将数据映射到高维特征空间，从而处理非线性边界。常用的核函数包括：
- 线性核
- RBF（高斯）核
- 多项式核

## 在异常检测中的应用

### 优势

- **计算效率高**
- **可解释性强**：提供正常和异常点之间的清晰边界
- **适用于单类场景**：只需要正常数据进行训练

### 与深度学习融合

通过将 SVDD 与深度学习集成，研究人员可以基于神经网络提取的高维特征增强边界定义，得到一个结合 SVDD 边界精度和深度学习特征丰富性的模型。这种混合模型在边界清晰度和可解释性至关重要的场景中非常有效，如工业监控或欺诈检测。

### 代表工作

| 模型 | 技术 | 特点 | 数据类型 | 年份 |
|------|------|------|----------|------|
| **Deep SVDD-VAE** | VAE + SVDD 联合优化 | 确保正常和异常实例的可分性 | MNIST、CIFAR-10、GTSRB | 2020 |
| **LSTM-SVDD** | LSTM + SVDD 联合优化 | 扩展到 GRU 架构，支持无监督/半监督/监督 | 可变长度时间序列 | 2020 |
| **DSPSVDD** | 深度结构保持 SVDD | 同时最小化超球体体积和网络重建误差 | MNIST、MVTec AD | 2021 |

## 相关概念

- [支持向量机 SVM](support-vector-machine-svm.md)
- [聚类](聚类.md)
- [归一化流](归一化流.md)
- [异常检测](异常检测.md)
- [变分自编码器 VAE](variational-autoencoder-vae.md)
- [长短期记忆网络 LSTM](long-short-term-memory-lstm.md)

## 参考来源

- [Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey](../sources/deep-learning-anomaly-detection-survey-2024.md)
