---
type: concept
tags: [deep-learning, graph-neural-network, gnn, prediction]
last_updated: 2026-04-11
sources: [深度学习异常检测综述论文 2024]
confidence: high
---

# 图神经网络 GNN

## 概述

图神经网络（Graph Neural Networks，GNN）是专门为处理图结构数据而设计的神经网络模型。在异常检测任务中，许多类型的数据可以自然地表示为图结构。

## 核心结构

### 图定义

图 \( \boldsymbol{G} = (V, E) \) 包含：
- **节点 \( V \)**：表示数据集中的单个元素（序列中的数据点、多变量数据中的传感器读数、关系数据集中的实体）
- **边 \( \boldsymbol{\mathcal{E}} \)**：捕获这些元素之间的关系或依赖（时间相关性、空间依赖性、抽象关系连接）

### 消息传递和聚合

GNN 训练中的主要操作是**消息传递**和**聚合**，用于更新和学习节点特征。

#### 消息传递

对于节点 \( v \)，消息传递公式为：

$$
\boldsymbol{m}_v^{(k)} = \sum_{u \in \mathcal{N}(v)} \text{MSG}\left(\boldsymbol{h}_u^{(k-1)}, \boldsymbol{h}_v^{(k-1)}, \boldsymbol{e}_{uv}\right)
$$

其中：
- \( \mathcal{N}(v) \) 表示节点 \( v \) 的邻居节点集合
- \( \boldsymbol{h}_u \) 和 \( \boldsymbol{h}_v \) 是节点 \( u \) 和 \( v \) 在第 \( k \) 层的特征
- \( e_{uv} \) 表示边特征

#### 聚合和更新

将接收到的消息与当前节点状态聚合，并更新节点特征：

$$
\boldsymbol{h}_v^{(k)} = \text{UPDATE}\left(\boldsymbol{h}_v^{(k-1)}, \boldsymbol{m}_v^{(k)}\right)
$$

## 在异常检测中的应用

### 基本思想

以多变量时间序列数据为例：
1. 将多变量时间序列中的每个变量视为一个节点
2. 捕获不同维度之间的复杂关系
3. 基于**预测误差**或**图结构差异**做出最终决策
4. **重建误差**作为补充指标

### 优势

- **建模复杂依赖**：在时间步或传感器之间建模复杂依赖关系
- **灵活性强**：灵活处理各种时间序列结构中的静态和动态关系
- **同时支持重建和预测**：既可以用于基于预测的方法，也可以用于基于重建的方法

### 挑战

- **大规模图上计算复杂度高**
- **构建最优边和图配置困难**

### 代表工作

#### 基于预测的 GNN

| 模型 | 描述 | 特点 |
|------|------|------|
| **GDN** | 结构学习方法 + GNN + 注意力权重 | 预测时间序列值 |
| **GTA** | 图注意力机制 | 捕获时空依赖 |
| **CST-GL** | 对比学习 + 图学习 | 增强特征表示 |
| **GNN 对比学习模型** | 从高维属性和局部结构生成预测分数 | 在 7 个基准数据集上优于 SOTA |

#### 基于重建的 GNN

| 模型 | 描述 | 特点 |
|------|------|------|
| **MTAD-GAT** | 图注意力网络作为时空编码器 | 学习变量和时间之间的依赖 |
| **VGCRN** | 变分图卷积循环网络 | 概率建模 |
| **FuSAGNet** | 融合时空注意力图网络 | 多尺度特征融合 |

## 相关概念

- [Transformer](Transformer.md)
- [注意力机制](注意力机制.md)
- [聚类](聚类.md)
- [异常检测](异常检测.md)
- [归一化流](归一化流.md)
- [支持向量数据描述 SVDD](support-vector-data-description-svdd.md)

## 参考来源

- [Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey](../sources/deep-learning-anomaly-detection-survey-2024.md)
