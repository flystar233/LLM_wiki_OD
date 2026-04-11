---
type: concept
tags: [deep-learning, rnn, gru, time-series]
last_updated: 2026-04-11
sources: [深度学习异常检测综述论文 2024]
confidence: high
---

# 门控循环单元 GRU

## 概述

门控循环单元（Gated Recurrent Unit，GRU）是 LSTM 的简化版本，只包含两个门：更新门和重置门，仅使用隐藏状态来表示短期和长期信息。

## 核心结构

### GRU 门控机制

GRU 将 LSTM 的输入门和遗忘门合并为一个**更新门**，同时使用**重置门**控制历史信息的使用。

| 门 | 作用 |
|----|------|
| **更新门（Update Gate）** | 控制多少过去信息传递到未来 |
| **重置门（Reset Gate）** | 控制如何组合新输入与过去记忆 |

## 在异常检测中的应用

### 优势

相比 LSTM，GRU 具有以下优势：

| 优势 | 说明 |
|------|------|
| **架构更精简** | 计算复杂度更低 |
| **训练和执行更快** | 门的数量更少 |
| **在某些简单序列上表现更好** | 适合不太复杂的序列数据 |

### 应用场景

- 工业控制系统传感器数据的可解释性增强
- 与自编码器（AE）或变分自编码器（VAE）结合，在编码器-解码器架构中缓解噪声和异常的影响
- 多变量时间序列异常检测

## 与 LSTM 对比

| 特性 | LSTM | GRU |
|------|------|-----|
| **门的数量** | 3（输入、输出、遗忘） | 2（更新、重置） |
| **细胞状态** | 有（单独的细胞状态） | 无（只有隐藏状态） |
| **参数量** | 较多 | 较少 |
| **训练速度** | 较慢 | 较快 |
| **长序列表现** | 通常更好 | 类似或稍差 |
| **复杂度** | 较高 | 较低 |

## 相关概念

- [长短期记忆网络 LSTM](long-short-term-memory-lstm.md)
- [Transformer](Transformer.md)
- [自编码器 AE](autoencoder-ae.md)
- [变分自编码器 VAE](variational-autoencoder-vae.md)
- [异常检测](异常检测.md)

## 参考来源

- [Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey](../sources/deep-learning-anomaly-detection-survey-2024.md)
