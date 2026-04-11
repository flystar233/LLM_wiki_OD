---
type: concept
tags:
  - deep-learning
  - autoencoder
  - neural-network
  - reconstruction
last_updated: 2026-04-10
sources:
  - 异常检测综合笔记集合
  - PyOD 2 论文
confidence: high
---

# 自编码器 AE

## 概述

AutoEncoder（自编码器，简称 AE）是一种无监督式学习模型，也是神经网络的一种。本质上它使用一个神经网络来产生高维输入的低维表示。

## 核心结构

自编码器包含两个主要部分：

1. **Encoder（编码器）**
   - 作用：发现给定数据的压缩表示
   - 将高维输入映射到低维潜在空间（latent space）

2. **Decoder（解码器）**
   - 作用：重建原始输入
   - 从低维表示重建回原始高维数据

```
输入 (高维) → Encoder → 压缩表示 (coder层) → Decoder → 输出 (重建输入)
```

**示例：**
- 原始数据维度：10
- Encoder 和 Decoder：各两层
- 中间 coder 层：3 个节点
- 结果：原始数据被降到 3 维

## 工作原理

在训练时，Decoder 强迫 AutoEncoder 选择最有信息量的特征，最终保存在压缩表示中。从 Input 到 Output 的这个过程中，AutoEncoder 实际上也起到了**降噪**的作用。

## 在异常检测中的应用

### 基本假设

- 正常点服从某种分布，可以被较好地重建
- 异常点服从不同的分布，难以被重建

### 方法

1. **仅使用正常数据训练** AutoEncoder
2. **计算重建误差**：
   - 对于正常样本，重建误差较小
   - 对于异常样本，重建误差较大

3. **设定阈值**：
   - 重建误差 > 阈值 → 异常
   - 重建误差 ≤ 阈值 → 正常

### 损失函数

如果样本的特征都是数值变量，可以使用：
- **MSE（均方误差）**
- **MAE（平均绝对误差）**

## PyOD 中的 AE

PyOD 2 包含 AutoEncoder 作为其 12 个深度学习模型之一。

| 特性 | 描述 |
|------|------|
| **类型** | 自编码器 |
| **年份** | 2015 |
| **骨干网络** | AutoEncoder |
| **用途** | 通过重建误差检测异常 |

## 优缺点

| 优点 | 缺点 |
|------|------|
| 可以捕捉非线性特征 | 需要设置异常阈值 |
| 无监督学习，不需要标签 | 对不同类型的数据难以统一阈值 |
| 可以降维和降噪 | 训练可能比较复杂 |
| 适合高维数据 | 计算成本较高 |

## 相关概念

- [异常检测](异常检测.md)
- [变分自编码器 VAE](variational-autoencoder-vae.md)
- [生成对抗网络 GAN](generative-adversarial-network-gan.md)
- [PyOD 库](../entities/pyod-library.md)
- [深度学习](深度学习.md)

## 参考来源

- [异常检测综合笔记集合](../sources/anomaly-detection-notes-collection.md)
- [PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection](../sources/pyod-2-paper.md)
- Charu C Aggarwal. (2015). Outlier analysis. In Data mining. Springer, 75-79.
