---
type: concept
tags: [deep-learning, vae, variational-autoencoder, generative-model]
last_updated: 2026-04-10
sources: [异常检测综合笔记集合, PyOD 2 论文]
confidence: high
---

# 变分自编码器 VAE

## 概述

Variational AutoEncoder（变分自编码器，简称 VAE）跟传统 AutoEncoder 关系并不大，只是思想及架构上也有 Encoder 和 Decoder 两个结构而已。

VAE 理论涉及的主要背景知识包括：
- 隐变量模型（Latent Variable Models）
- 变分推理（Variational Inference）
- 重参数化技巧（Reparameterization Trick）

## 核心结构

VAE 的整个过程：

1. **Encoder**：得到输入 \( x \) 的隐变量分布参数
2. **采样**：从隐变量分布中采样得到隐变量 \( z \)
3. **Decoder**：利用隐变量恢复 \( x \)

```
输入 x → Encoder → 隐变量分布参数 → 采样 z → Decoder → 重建 x
```

## 与 AE 的主要区别

| 特性 | AutoEncoder (AE) | Variational AutoEncoder (VAE) |
|------|------------------|-------------------------------|
| **隐变量** | 确定性的压缩表示 | 概率分布（均值和方差）|
| **采样** | 不需要 | 需要（从分布中采样）|
| **随机性** | 无 | 有（允许隐变量存在噪声）|
| **正则化** | 无显式 | 有（类似正则化，防止过拟合）|

## 在异常检测中的应用

### 方法

基于 VAE 的异常检测方法跟 AutoEncoder 基本一致：
1. 使用正常数据训练 VAE
2. 计算**重构误差**来判断异常

### 缺陷

基于 AutoEncoder 和 VAE 模型在工业界上的使用面临的最大问题是：

**需要设置异常阈值！**

因为检测异常是通过对比重构后的结果与原始输入的差距，而这个差距多少就算是异常需要人为定义。对于大量的不同类型的数据，很难去统一设置阈值。

虽然在某些论文中，采用的是重构概率而不是重构误差来判断异常，然而重构概率也需要设置阈值才能得到比较精确的结果。

## PyOD 中的 VAE

PyOD 2 包含 Variational AE 作为其 12 个深度学习模型之一。

| 特性 | 描述 |
|------|------|
| **类型** | 变分自编码器 |
| **年份** | 2015 |
| **骨干网络** | AutoEncoder |
| **用途** | 通过重构概率检测异常 |

## 优缺点

| 优点 | 缺点 |
|------|------|
| 可以生成新数据 | 需要设置异常阈值 |
| 有正则化效果，不易过拟合 | 训练复杂 |
| 可以处理不确定性 | 计算成本高 |
| 适合生成任务 | 阈值难以统一 |

## 相关概念

- [异常检测](异常检测.md)
- [自编码器 AE](autoencoder-ae.md)
- [生成对抗网络 GAN](generative-adversarial-network-gan.md)
- [PyOD 库](../entities/pyod-library.md)
- [深度学习](深度学习.md)

## 参考来源

- [异常检测综合笔记集合](../sources/anomaly-detection-notes-collection.md)
- [PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection](../sources/pyod-2-paper.md)
- Diederik P Kingma and Max Welling. (2013). Auto-Encoding Variational Bayes. arXiv:1312.6114.
