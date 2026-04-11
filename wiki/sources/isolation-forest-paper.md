---
type: source
original_path: raw/papers/isolation_forest.pdf
date_added: 2026-04-10
author: Fei Tony Liu, Kai Ming Ting, Zhi-Hua Zhou
tags: [paper, isolation-forest, anomaly-detection, research]
confidence: high
---

# Isolation-Based Anomaly Detection 论文

## 概述

这是孤立森林（Isolation Forest）算法的原始论文，发表于 ACM Transactions on Knowledge Discovery from Data (TKDD) 2012 年。

**作者：**
- Fei Tony Liu (Monash University)
- Kai Ming Ting (Monash University)
- Zhi-Hua Zhou (Nanjing University)

## 核心思想

### 异常的两个关键性质

1. **异常是少数**（few）- 由很少的实例组成
2. **异常是不同的**（different）- 具有与正常实例非常不同的属性值

### Isolation（孤立）机制

论文提出，异常点由于"少数且不同"的特性，更容易被孤立（isolation）。

**核心洞察：**
- 异常点在随机生成的二叉树中，路径长度更短
- 正常点需要更多次划分才能被孤立，路径长度更长
- 通过构建森林（ensemble of iTrees），计算平均路径长度来识别异常

## 与现有方法的根本区别

| 特性 | 传统方法 | iForest |
|------|----------|---------|
| 基础 | 距离或密度度量 | 孤立机制 |
| 计算 | 需要距离计算 | 无需距离/密度 |
| 复杂度 | 接近线性 | **线性时间** |
| 内存 | 较高 | **很小** |

## iForest 算法

### 训练阶段

1. 从数据中**子采样**（subsample）ψ 个实例
2. 构建**孤立树**（iTree）：
   - 随机选择一个属性 q
   - 随机选择一个分割值 p（在属性 q 的最大/最小值之间）
   - 递归分割，直到节点只有一个实例或所有值相同
3. 重复构建 t 棵树，形成森林

**参数：**
- `t`：树的数量
- `ψ`：子采样大小（默认建议 256）

### 评估阶段

1. 将测试实例通过每棵 iTree
2. 计算**路径长度** h(x)：从根节点到外部节点的边数
3. 计算**异常分数** s(x, ψ)
4. 异常点具有更短的平均路径长度

## 关键优势

### 1. 子采样的威力

iForest 能够充分利用子采样，这是现有方法无法做到的：
- 小样本量已足够区分异常和正常点
- 降低计算时间和内存需求
- 有效处理**淹没效应**（swamping）和**遮蔽效应**（masking）

### 2. 无需距离计算

消除了所有基于距离和密度方法中的主要计算成本。

### 3. 线性时间复杂度

- 训练时间和空间复杂度恒定
- 内存需求随 ψ 线性增长
- 可扩展到超大数据集和高维问题

### 4. 处理无关属性

在包含大量无关属性的高维问题中表现良好。

## 实验结果

论文对比了 iForest 与以下方法：
- ORCA
- One-Class SVM
- LOF
- Random Forests

**iForest 在以下方面表现更优：**
- AUC（Area Under ROC Curve）
- 处理时间
- 对淹没和遮蔽效应的鲁棒性

## 与密度/距离方法的对比

### 传统方法的假设

| 方法 | 假设 |
|------|------|
| **基于密度** | 正常点在密集区域，异常在稀疏区域 |
| **基于距离** | 正常点靠近邻居，异常远离邻居 |

### 问题

这些假设存在例外：
- 高密度和短距离不一定意味着正常
- 低密度和长距离不一定意味着异常
- 局部密度高的点在全局上下文中可能是异常

### iForest 的优势

路径长度基于孤立的度量能够正确处理这些情况，因为：
- 路径长度在自适应上下文中生长
- 从整个数据集的上下文开始
- 到局部数据点的上下文结束

## 相关概念

- [孤立森林](../entities/孤立森林.md)
- [异常检测](../concepts/异常检测.md)
- [局部异常因子 LOF](../entities/local-outlier-factor-lof.md)
- [单类 SVM](../entities/one-class-svm.md)

## 参考来源

- Liu, F. T., Ting, K. M., and Zhou, Z.-H. (2012). Isolation-based anomaly detection. ACM Trans. Knowl. Discov. Data 6, 1, Article 3 (March 2012), 39 pages.
