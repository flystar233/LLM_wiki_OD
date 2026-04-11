---
type: entity
tags: [algorithm, one-class-svm, svm, semi-supervised]
last_updated: 2026-04-10
sources: [异常检测综合笔记集合]
confidence: high
---

# 单类 SVM

## 概述

One-Class SVM（单类支持向量机）属于支持向量机大家族，但它和传统的基于监督学习的分类回归支持向量机不同，它是一种用于异常检测的半监督/无监督学习方法。

## 核心思想

### 为什么需要单分类？

常见的分类算法主要解决二分类和多分类问题。但在工业界，很多二分类问题很难找到负样本：
- 即使使用排除法筛选出负样本，负样本也会"不纯"
- 不能保证负样本中没有正样本

在**只能定义正样本，不能定义负样本**的场景中，使用单分类算法更合适。单分类算法只关注与样本的相似或者匹配程度，对于未知的部分不妄下结论。

### 工作原理

OneClassClassification 中的训练样本只有一类，训练出的分类器将不属于该类的所有其他样本判别为"不是"即可。

One Class SVM 采用一个**超球体**而不是超平面来做划分，该算法在特征空间中获得数据周围的球形边界，期望最小化这个超球体的体积，从而最小化异常点数据的影响。

## 适用场景

- **只有正常数据，没有异常数据**
- 称为**新奇点检测**（Novelty Detection）
- 负样本难以获取或无法保证纯度
- 高维数据异常检测

## Scikit-learn 参数

```python
sklearn.svm.OneClassSVM(
    kernel='rbf',          # 核函数，通常用 RBF
    degree=3,              # 多项式核的度数
    gamma='scale',         # RBF 核参数
    coef0=0.0,             # 核函数常数项
    tol=0.001,             # 容忍度
    nu=0.5,                # 训练误差的上界、支持向量的下界
    shrinking=True,        # 是否使用启发式
    cache_size=200,        # 缓存大小（MB）
    verbose=False,
    max_iter=-1            # 最大迭代次数，-1 表示无限
)
```

### 重要参数说明

| 参数 | 作用 | 推荐值 |
|------|------|--------|
| `kernel` | 核函数 | 'rbf'（径向基函数）|
| `nu` | 控制异常点比例 | 0.01 ~ 0.1 |
| `gamma` | RBF 核宽度 | 'scale' 或 'auto' |

## 实验结果

### 训练配置
- 训练集：49,999 个，全部正常
- 测试集：701 个（正常 502，异常 199）
- 参数：`kernel='rbf', nu=0.01, gamma=0.1`

### 测试集表现

| 指标 | 值 |
|------|-----|
| 整体准确率 | 85% |
| 异常召回率 | 97% |
| 正常召回率 | 81% |
| 异常精确率 | 67% |
| F1-score（异常） | 0.79 |

**混淆矩阵：**
```
              预测异常    预测正常
真实异常        193          6
真实正常         96        406
```

**特点：**
- 异常召回率很高（97%），很少漏检异常
- 但误报较多（正常被误判为异常）
- 适合需要高召回率的场景

## 与 LOF 半监督模式比较

| 算法 | 准确率 | 异常召回率 | 特点 |
|------|--------|-----------|------|
| **One-Class SVM** | 85% | 97% | 高召回，更多误报 |
| LOF (novelty=True) | 87% | 88% | 平衡较好 |

## 使用示例

```python
from sklearn.svm import OneClassSVM
from sklearn.preprocessing import StandardScaler

# 数据标准化（重要！SVM对尺度敏感）
X = StandardScaler().fit_transform(X)

# 训练（只用正常数据）
OSVM = OneClassSVM(
    kernel='rbf',
    degree=3,
    nu=0.01,           # 控制异常比例
    gamma=0.1,
    cache_size=5000,
    verbose=False
).fit(X)

# 预测
OSVM_predict = OSVM.predict(X)           # 返回 1（正常）或 -1（异常）
OSVM_decision = OSVM.decision_function(X_test)  # 决策函数值
```

## 相关概念

- [异常检测](../concepts/异常检测.md)
- [局部异常因子 LOF](local-outlier-factor-lof.md)
- [半监督学习](../concepts/半监督学习.md)
- [支持向量机 SVM](../concepts/support-vector-machine-svm.md)

## 参考来源

- [异常检测综合笔记集合](../sources/anomaly-detection-notes-collection.md)
