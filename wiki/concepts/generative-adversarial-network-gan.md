---
type: concept
tags: [deep-learning, gan, generative-adversarial-network, generative-model]
last_updated: 2026-04-10
sources: [异常检测综合笔记集合, PyOD 2 论文]
confidence: high
---

# 生成对抗网络 GAN

## 概述

GAN（Generative Adversarial Network，生成对抗网络）是一种深度学习生成模型，由 Ian Goodfellow 等人于 2014 年提出。

## 核心结构

GAN 由两个神经网络组成，它们相互对抗训练：

1. **Generator（生成器）**
   - 目标：生成"看起来像真实数据"的假数据
   - 输入：随机噪声
   - 输出：合成的数据样本

2. **Discriminator（判别器）**
   - 目标：判断输入数据是"真实的"还是"生成的"
   - 输入：数据样本（真实或生成）
   - 输出：概率值（0=假，1=真）

## 训练过程

GAN 的训练是一个**极小极大博弈**过程：

```
同时训练：
├─ 生成器试图欺骗判别器（让假数据看起来像真的）
└─ 判别器试图不被欺骗（区分真数据和假数据）
```

**目标：** 达到纳什均衡 —— 生成器生成的数据足够真实，判别器无法区分真假。

## 在异常检测中的应用

### 基本思想

1. 用**正常数据**训练 GAN
2. 生成器学会生成类似正常数据的样本
3. 对于测试样本，计算其与 GAN 学习的正常分布的偏离程度
4. 偏离大的样本被认为是异常

### PyOD 中的 GAN 相关模型

PyOD 2 包含多个基于 GAN 的异常检测模型：

| 模型 | 描述 | 类型 | 年份 |
|------|------|------|------|
| AnoGAN | 利用 GAN 建模正态分布，识别偏离的异常 | GAN | 2017 |
| ALAD | 采用双向 GAN 映射数据到潜在空间并返回 | GAN | 2018 |
| MO-GAAL | 使用多个 GAN 生成器生成多样化的合成异常 | GAN | 2019 |
| SO-GAAL | 使用单个 GAN 生成器直接生成潜在异常 | GAN | 2019 |

## 优缺点

| 优点 | 缺点 |
|------|------|
| 可以生成高质量的合成样本 | 训练不稳定，难以收敛 |
| 可以捕捉复杂的数据分布 | 模式崩溃（Mode Collapse） |
| 不需要明确建模数据分布 | 需要大量计算资源 |
| 适合无监督学习 | 评估困难 |

## 相关概念

- [异常检测](异常检测.md)
- [自编码器 AE](autoencoder-ae.md)
- [变分自编码器 VAE](variational-autoencoder-vae.md)
- [PyOD 库](../entities/pyod-library.md)
- [深度学习](深度学习.md)

## 参考来源

- [异常检测综合笔记集合](../sources/anomaly-detection-notes-collection.md)
- [PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection](../sources/pyod-2-paper.md)
- Ian Goodfellow, et al. (2020). Generative adversarial networks. Commun. ACM 63, 11, 139-144.
