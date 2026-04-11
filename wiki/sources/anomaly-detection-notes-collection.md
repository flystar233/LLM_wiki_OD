---
type: source
original_path: raw/notes/
date_added: 2026-04-10
author: 多位作者
tags: [anomaly-detection, machine-learning, algorithms]
confidence: medium
---

# 异常检测综合笔记集合

## 概述

这是一组关于异常检测（Anomaly Detection）的综合学习笔记，涵盖了从统计方法到机器学习、深度学习的各类算法，以及 Python 实现示例。

## 包含的笔记文件

1. **异常检测summary.md** - 项目流程和整体介绍
2. **异常值检测算法总结-半监督算法.md** - 半监督学习算法（LOF、One-Class SVM）
3. **异常检测(Anomaly Detection)方法与Python实现.md** - Python 实现教程
4. **Threshold Methods for Anomaly Detection.md** - 阈值确定方法（Z-score、MAD、KDE-Weighted、MTT）
5. **随机森林构建过程.md** - 随机森林算法详解
6. **异常值检测算法总结-无监督算法.md** - 无监督学习算法（IsolationForest、DBSCAN、LOF）
7. **异常值检测算法总结-统计方法.md** - 统计方法（3σ准则、四分位法）

## 关键主题

### 1. 异常检测概述

异常检测的目标是识别数据集中的异常或不寻常模式。应用场景包括：
- 欺诈检测
- 工业生产质量控制
- 数据中心计算机监控
- 医疗诊断
- 物流异常识别

### 2. 算法分类体系

| 类别 | 适用场景 | 主要算法 |
|------|----------|----------|
| **统计方法** | 正态分布数据 | 3σ准则、四分位法、Z-score、MAD |
| **无监督学习** | 有正常和异常数据，无标签 | IsolationForest、DBSCAN、LOF |
| **半监督学习** | 只有正常数据 | LOF (novelty=True)、One-Class SVM |
| **监督学习** | 有完整标签 | KNN、RF、GBDT、SVM、XGBoost |
| **深度学习** | 复杂非线性数据 | AE、VAE、GAN |

### 3. 阈值确定方法

四种主要的阈值方法：

| 方法 | 原理 | 优点 | 缺点 |
|------|------|------|------|
| **Z-score** | 基于正态分布的均值和标准差 | 简单快速 | 对异常值敏感 |
| **MAD** | 基于中位数的鲁棒统计 | 高鲁棒性 | 假设对称分布 |
| **KDE-Weighted** | 核密度估计加权 | 密度感知 | 计算复杂 |
| **MTT** | 修正 Thompson Tau 检验 | 统计严谨 | 计算慢 |

### 4. 主要算法总结

#### Isolation Forest（孤立森林）
- 原理：通过随机划分隔离异常点
- 优点：高效、适合高维数据
- 实践效果：测试集准确率 86%，AUC 0.92

#### DBSCAN
- 原理：基于密度的聚类
- 优点：无需指定簇数
- 缺点：参数敏感（eps、min_samples）

#### LOF（Local Outlier Factor）
- 原理：比较局部密度
- 无监督模式：效果一般
- 半监督模式（novelty=True）：效果较好，测试集准确率 87%

#### One-Class SVM
- 原理：单类支持向量机
- 优点：适合高维数据
- 测试集表现：准确率 85%，异常召回率 97%

### 5. 评估指标

由于异常检测通常面临样本不平衡问题，使用：
- **Precision（精确率）**：预测为异常中真正异常的比例
- **Recall（召回率）**：真正异常中被发现的比例
- **F1-score**：精确率和召回率的调和平均
- **ROC-AUC**：模型整体性能

## 实用建议

### 算法选择

| 场景 | 推荐算法 |
|------|----------|
| 快速探索 | Z-score、Isolation Forest |
| 生产环境 | MAD（鲁棒稳定）|
| 统计严谨 | MTT |
| 只有正常数据 | One-Class SVM、LOF (novelty=True) |
| 高维数据 | Isolation Forest |

### 通用工作流

1. **目标确立** - 明确做什么、为什么做
2. **数据准备** - 数据库、CSV、爬虫、开放数据
3. **数据分析处理** - 清洗、标准化、特征工程
4. **模型算法** - 选择合适的算法
5. **模型部署** - Flask 等平台
6. **维护更新** - 持续监控和优化

## 代码示例亮点

笔记中包含完整的 Python 实现：
- 统计方法的 NumPy 实现
- Scikit-learn 算法调用示例
- 混淆矩阵、分类报告、ROC 曲线绘制
- Autoencoder 的 Keras 实现（信用卡欺诈检测项目）

## 相关概念

- [异常检测](../concepts/异常检测.md)
- [孤立森林](../entities/孤立森林.md)
- [局部异常因子 LOF](../entities/local-outlier-factor-lof.md)
- [单类 SVM](../entities/one-class-svm.md)
- [DBSCAN](../entities/DBSCAN.md)
- [阈值方法](../concepts/阈值方法.md)
- [评估指标](../concepts/评估指标.md)
