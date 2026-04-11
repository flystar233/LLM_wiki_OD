---
type: entity
tags: [algorithm, dbscan, clustering, density-based]
last_updated: 2026-04-10
sources: [异常检测综合笔记集合]
confidence: high
---

# DBSCAN

## 概述

DBSCAN 是一种用于把数据聚成组的聚类算法，它同样也被用于单维或多维数据的基于密度的异常检测。

DBSCAN 是 **Density-Based Spatial Clustering of Applications with Noise** 的缩写。

## 核心原理

DBSCAN 是基于密度的聚类算法，重点是发现邻居的密度（MinPts）在 n 维球体的半径 ε 内。

### 参数

需要设定两个参数：
- **eps**：邻域的大小（半径）
- **min_samples**：邻域内最小点的个数

### 点的类型

DBSCAN 定义不同类型的点：

| 点类型 | 定义 |
|--------|------|
| **核心点** | 一个点的 ε 邻域内包含至少 MinPts 个点 |
| **边界点** | 位于某个簇中，但自身邻域内不足 MinPts 个点，但可被其他核心点"密度可达" |
| **离群点（异常）** | 不属于任何簇，既不是核心点也不是边界点，不被任何点"密度可达"或"密度连接" |

## 异常检测思路

将数据归分到不同的簇中，异常数据则是那些：
1. 属于小簇的数据点
2. 不属于任何一簇的数据点
3. 远离簇中心的数据点

对于异常检测：
- 不属于任何簇的点（标签 = -1）→ 异常
- 属于某个簇的点（标签 ≥ 0）→ 正常

## Scikit-learn 参数

```python
sklearn.cluster.DBSCAN(
    eps=0.5,              # 邻域半径
    min_samples=5,        # 核心点所需的最小样本数
    metric='euclidean',   # 距离度量
    metric_params=None,
    algorithm='auto',     # 近邻算法
    leaf_size=30,         # BallTree 或 KDTree 的叶子大小
    p=None,               # Minkowski 距离的参数
    n_jobs=None           # 并行作业数
)
```

## 实验结果

### 训练配置
- 样本：49,997 个（正常 44,998，异常 4,999）
- 参数：`eps=0.9, min_samples=5`

### 训练集表现
- 异常召回率：65%
- 正常召回率：85%
- 整体准确率：83%

### 测试集表现
- 样本：701 个（正常 502，异常 199）
- 异常召回率：80%
- 正常召回率：75%
- 整体准确率：**77%**
- 异常精确率：56%
- F1-score：0.66

## 优缺点

| 优点 | 缺点 |
|------|------|
| 当特征空间的值分布不是假设分布时，非常有效 | 特征空间中的值需要相应缩放 |
| 特征空间是多维时（3 维或更多）效果良好 | 选择最优参数 eps、MinPts 和度量可能很困难 |
| 无需指定簇的数量 | 对三个参数都非常敏感 |
| 可以发现任意形状的簇 | 无监督模型，每次分析新数据时需要重新校准 |

## 与其他算法比较

| 算法 | 测试准确率 | 特点 |
|------|-----------|------|
| Isolation Forest | 86% | 综合最优 |
| **DBSCAN** | 77% | 难调参 |
| LOF | 72% | 效果糟糕 |

## 使用示例

```python
from sklearn.cluster import DBSCAN
import numpy as np

# 训练
DB = DBSCAN(
    eps=0.9,
    min_samples=5,
    metric='euclidean',
    algorithm='auto',
    n_jobs=-1
).fit(X)

# 获取标签，-1 表示未分类（异常）
labels = DB.labels_

# 转换为二分类：-1（异常），1（正常）
labels[labels >= 0] = 1  # 属于簇的 → 正常
# 标签已经是 -1 的保持不变 → 异常

# 预测新数据
labels_test = DB.fit_predict(X_test)
labels_test[labels_test >= 0] = 1
```

## 相关概念

- [异常检测](../concepts/异常检测.md)
- [孤立森林](孤立森林.md)
- [局部异常因子 LOF](local-outlier-factor-lof.md)
- [无监督学习](../concepts/无监督学习.md)
- [聚类](../concepts/聚类.md)

## 参考来源

- [异常检测综合笔记集合](../sources/anomaly-detection-notes-collection.md)
