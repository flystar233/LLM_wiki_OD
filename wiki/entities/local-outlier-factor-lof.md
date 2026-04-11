---
type: entity
tags: [algorithm, LOF, local-outlier-factor, density-based]
last_updated: 2026-04-10
sources: [异常检测综合笔记集合]
confidence: high
---

# 局部异常因子 LOF

## 概述

局部异常因子（Local Outlier Factor，LOF）是一个很特殊的异常检测算法，因为它既可以对数据进行无监督学习，还可以进行半监督学习。

## 核心思想

每个样本的异常分数称为**局部异常因子**。它测量给定样本相对于其邻居的密度的局部偏差。

**通俗解释：**
> 一个样本点周围的样本点所处位置的平均密度比上该样本点所在位置的密度。比值越大于 1，则该点所在位置的密度越小于其周围样本所在位置的密度。

更确切地说，局部性由 k 近邻给出，其距离用于估计局部密度。通过将样本的局部密度与其邻居的局部密度进行比较，可以识别密度明显低于其邻居的样本，这些被认为是异常值。

## 两种模式

LOF 通过 `novelty` 参数支持两种模式：

| 方法 | 离群点检测 `novelty=False` | 新奇点检测 `novelty=True` |
|------|----------------------------|----------------------------|
| `fit_predict` | 可用 | 不可用 |
| `predict` | 不可用 | 只能用于新数据 |
| `decision_function` | 不可用 | 只能用于新数据 |
| `score_samples` | 使用 `negative_outlier_factor_` | 只能用于新数据 |

---

## 模式一：无监督学习（novelty=False）

### 适用场景
- 正常数据和异常数据都存在且没有标签
- 称为**离群点检测**

### Scikit-learn 参数

```python
sklearn.neighbors.LocalOutlierFactor(
    n_neighbors=20,        # 邻居数量
    algorithm='auto',       # 近邻算法
    leaf_size=30,           # 叶子大小
    metric='minkowski',     # 距离度量
    p=2,                    # Minkowski 参数
    contamination='auto',   # 异常比例
    novelty=False,          # 关键参数：False=无监督
    n_jobs=None
)
```

### 实验结果

**训练集表现（无监督模式）：**
- 异常召回率：仅 0.26%（几乎检测不到异常）
- 正常召回率：99.99%
- **结论：效果糟糕**

**测试集表现：**
- 异常召回率：仅 1%
- 整体准确率：72%
- **结论：不适合无监督模式**

---

## 模式二：半监督学习（novelty=True）

### 适用场景
- **只有正常数据，没有异常数据**
- 称为**新奇点检测**

### Scikit-learn 参数

```python
sklearn.neighbors.LocalOutlierFactor(
    n_neighbors=100,
    algorithm='auto',
    leaf_size=10,
    metric='minkowski',
    p=3,
    contamination='auto',
    novelty=True,           # 关键参数：True=半监督
    n_jobs=-1
).fit(X)  # X 只包含正常数据
```

### 实验结果

**训练集（只有正常数据）：**
- 样本：49,999 个，全部正常

**测试集表现：**
- 样本：701 个（正常 502，异常 199）
- 异常召回率：88%
- 正常召回率：87%
- 整体准确率：**87%**
- 异常精确率：73%
- F1-score：0.80
- AUC：良好

---

## 总结比较

| 模式 | novelty | 适用场景 | 测试准确率 | 推荐度 |
|------|---------|----------|-----------|--------|
| 无监督 | False | 有正常和异常，无标签 | 72% | ⭐ |
| 半监督 | True | 只有正常数据 | 87% | ⭐⭐⭐⭐ |

## 相关概念

- [异常检测](../concepts/异常检测.md)
- [单类 SVM](one-class-svm.md)
- [DBSCAN](DBSCAN.md)
- [半监督学习](../concepts/半监督学习.md)
- [无监督学习](../concepts/无监督学习.md)

## 参考来源

- [异常检测综合笔记集合](../sources/anomaly-detection-notes-collection.md)
