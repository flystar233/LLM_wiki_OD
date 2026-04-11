---
type: concept
tags: [deep-learning, rnn, lstm, time-series]
last_updated: 2026-04-11
sources: [深度学习异常检测综述论文 2024]
confidence: high
---

# 长短期记忆网络 LSTM

## 概述

长短期记忆网络（Long Short-Term Memory，LSTM）是一种特殊的循环神经网络（RNN），专门设计用于解决长序列训练过程中的梯度消失和梯度爆炸问题。

## 核心结构

### LSTM 单元

LSTM 用 LSTM 块替换了 RNN 的隐藏层，LSTM 块包含三个门：

1. **输入门（Input Gate）**：控制多少新信息进入细胞状态
2. **输出门（Output Gate）**：控制多少细胞状态输出到隐藏状态
3. **遗忘门（Forget Gate）**：控制哪些旧信息从细胞状态中丢弃

### 数学公式

对于时间步 \( t \) 的输入 \( \boldsymbol{x}_t \)：

**遗忘门：**
$$
\boldsymbol{f}_t = \sigma\left(\boldsymbol{W}^{xf} \boldsymbol{x}_t + \boldsymbol{W}^{hf} \boldsymbol{h}_{t-1} + \boldsymbol{b}^f\right)
$$

**输入门：**
$$
\boldsymbol{i}_t = \sigma\left(\boldsymbol{W}^{xi} \boldsymbol{x}_t + \boldsymbol{W}^{hi} \boldsymbol{h}_{t-1} + \boldsymbol{b}^i\right)
$$

**候选细胞状态：**
$$
\tilde{\boldsymbol{c}}_t = \tanh\left(\boldsymbol{W}^{x\tilde{c}} \boldsymbol{x}_t + \boldsymbol{W}^{h\tilde{c}} \boldsymbol{h}_{t-1} + \boldsymbol{b}^{\tilde{c}}\right)
$$

**细胞状态更新：**
$$
\boldsymbol{c}_t = \boldsymbol{f}_t \boldsymbol{c}_{t-1} + \boldsymbol{i}_t \tilde{\boldsymbol{c}}_t
$$

**输出门：**
$$
\boldsymbol{o}_t = \sigma\left(\boldsymbol{W}^{xo} \boldsymbol{x}_t + \boldsymbol{W}^{ho} \boldsymbol{h}_{t-1} + \boldsymbol{b}^o\right)
$$

**隐藏状态：**
$$
\boldsymbol{h}_t = \boldsymbol{o}_t \tanh\left(\boldsymbol{c}_t\right)
$$

## 在异常检测中的应用

### 基本思想

1. 使用时间序列数据（从 \( t-w \) 到 \( t-1 \)）作为输入
2. 预训练的神经网络使用这些时间有序数据预测单步或多步未来值
3. 如果实际值和预测值之间的差异低于阈值，则未检测到异常
4. 如果差异超过阈值，则检测到异常并识别异常的时空位置

### 优势

| 优势 | 说明 |
|------|------|
| **捕获长期依赖** | 有效缓解梯度消失问题 |
| **建模复杂序列** | 学习复杂的时间行为 |
| **灵活的架构** | 可与其他模型组合（AE、VAE、GAN、CNN） |

### 代表工作

- 铁路交通数据异常检测
- CAN 总线异常检测
- 心电图异常检测
- 互联网监控数据异常检测
- 工业控制系统传感器数据异常检测

## 与其他序列模型对比

| 模型 | 优势 | 劣势 |
|------|------|------|
| **RNN** | 简单、轻量 | 梯度消失/爆炸、难以处理长序列 |
| **LSTM** | 捕获长期依赖、缓解梯度问题 | 顺序计算、训练较慢 |
| **GRU** | 简化 LSTM、计算更快 | 仍为顺序处理 |
| **Transformer** | 并行计算、捕获全局依赖 | 数据不足时易过拟合、计算量大 |

## 相关概念

- [门控循环单元 GRU](gated-recurrent-unit-gru.md)
- [Transformer](Transformer.md)
- [注意力机制](注意力机制.md)
- [自编码器 AE](autoencoder-ae.md)
- [变分自编码器 VAE](variational-autoencoder-vae.md)
- [生成对抗网络 GAN](generative-adversarial-network-gan.md)
- [异常检测](异常检测.md)

## 参考来源

- [Deep Learning Advancements in Anomaly Detection: A Comprehensive Survey](../sources/deep-learning-anomaly-detection-survey-2024.md)
