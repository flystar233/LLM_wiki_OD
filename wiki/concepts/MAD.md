---
type: concept
tags: [statistical-method, threshold, mad, robust-statistics]
last_updated: 2026-04-11
sources: [异常检测综合笔记集合]
confidence: high
---

# MAD (Median Absolute Deviation)

## 概述

MAD（中位数绝对偏差）是一种鲁棒的统计离散度度量方法，用于衡量数据的变异程度。与标准差相比，MAD 对异常值不敏感。

## 计算公式

### 基本 MAD

$$
\text{MAD} = \text{median}(|x_i - \text{median}(x)|)
$$

### 标准化 MAD（与标准差可比）

为了使 MAD 可以与标准差在正态分布下比较，通常乘以 1.4826：

$$
\text{MAD}_\text{normalized} = 1.4826 \times \text{MAD}
$$

其中 1.4826 是正态分布的校正因子。

## 在异常检测中的应用

### 基本思想

1. 计算数据的中位数 \( \tilde{x} \)
2. 计算 MAD
3. 对于每个数据点 \( x_i \)，计算：

$$
\text{Modified Z-score} = \frac{0.6745 \times (x_i - \tilde{x})}{\text{MAD}}
$$

4. 设定阈值（通常为 3），超过阈值的视为异常

### 常用参数

| 参数 | 推荐值 | 说明 |
|------|--------|------|
| **MAD multiplier** | 3 | 通用推荐阈值 |
| **校正因子** | 1.4826 | 使 MAD 与标准差可比 |
| **Modified Z-score 阈值** | 3.5 | 另一种常用选择 |

## 优缺点

| 优点 | 缺点 |
|------|------|
| **鲁棒性极高** | 计算相对复杂 |
| **不受异常值影响** | 对于小样本可能不够敏感 |
| **适合重尾分布** |  |
| **工业界推荐首选** |  |

## 与 Z-score 对比

| 特性 | Z-score | MAD |
|------|---------|-----|
| 中心趋势 | 均值 | 中位数 |
| 离散度 | 标准差 | MAD |
| 鲁棒性 | 低（受异常影响） | 高（不受异常影响） |
| 分布假设 | 正态分布 | 无（或弱） |
| 推荐场景 | 干净数据、正态分布 | 含异常值、任意分布 |

## 相关概念

- [Z-score](Z-score.md)
- [3σ准则](3σ准则.md)
- [阈值方法](阈值方法.md)
- [四分位法](四分位法.md)
- [异常检测](异常检测.md)

## 参考来源

- [异常检测综合笔记集合](../sources/anomaly-detection-notes-collection.md)
- [Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey](../sources/deep-learning-anomaly-detection-survey-2024.md)
