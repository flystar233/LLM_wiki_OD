---
type: entity
tags: [library, pyod, python, outlier-detection, software]
last_updated: 2026-04-10
sources: [PyOD 2 论文]
confidence: high
---

# PyOD 库

## 概述

PyOD（Python Outlier Detection）是最广泛采用的开源异常检测 Python 库。

**统计数据：**
- 8,500+ GitHub stars
- 2500 万+ 下载量
- 1000+ 学术引用
- 45+ 异常检测算法（PyOD 2）

## PyOD 2 的主要改进

### 1. 扩展的深度学习支持

整合 12 个最先进的深度学习 OD 模型，全部重构到统一的 PyTorch 框架中。

### 2. 统一的 PyTorch 框架

所有神经模型现在在统一的 PyTorch 框架上运行，实现：
- 一致的执行
- 简化的调试
- 高效整合新方法
- GPU 加速支持

### 3. 标准化的深度学习架构

引入基类 `base_dl`，为所有深度学习模型提供标准结构。

### 4. LLM 驱动的自动化模型选择

首个 LLM 驱动的 OD 模型选择管道。

## 包含的算法

### 经典算法（原版 PyOD）
- 基于邻近度的方法
- 线性模型
- 神经方法
- 集成技术

### 新增深度学习模型（PyOD 2）

| 模型 | 类型 | 年份 |
|------|------|------|
| AutoEncoder (AE) | 自编码器 | 2015 |
| Variational AE (VAE) | 变分自编码器 | 2015 |
| AnoGAN | GAN 基础 | 2017 |
| DeepSVDD | 单类深度 | 2018 |
| ALAD | 双向 GAN | 2018 |
| MO-GAAL | 多生成器 GAN | 2019 |
| SO-GAAL | 单生成器 GAN | 2019 |
| AE1SVM | AE + SVM | 2019 |
| DevNet | 偏差网络 | 2019 |
| LUNAR | 自监督学习 | 2022 |

## LLM 自动化模型选择管道

### 三步流程

1. **编码模型的符号元数据**
   - 分析模型论文和代码
   - 提取优势和劣势

2. **生成数据集概况**
   - 计算描述性统计：维度、偏度、峰度、噪声水平
   - 转换为标准化标签

3. **符号-神经推理**
   - 匹配模型与数据集
   - LLM 细化选择

### 优势

- **可解释性**：显式记录选择理由
- **灵活性**：处理复杂数据集
- **自动化**：最小化人工干预

## 使用示例

### 基础使用（LUNAR 模型）

```python
from pyod.models.lunar import LUNAR

clf = LUNAR()
clf.fit(X_train)

# 获取异常分数
y_train_scores = clf.decision_scores_
y_test_scores = clf.decision_function(X_test)
```

### 自动化模型选择

```python
selector = AutoModelSelector(
    dataset=X_train,
    api_key=api_key,
    additional_notes=additional_notes
)

# 获取选择的模型和理由
selected_model, reason = selector.model_AUTO_select()

# 初始化并训练
clf = selector.get_top_clf()
clf.fit(X_train)
```

## 特性

- JIT 优化
- 并行化
- 跨平台兼容
- 广泛的测试
- 统一的 API
- GPU 加速（PyTorch）

## 项目信息

- **GitHub**: https://github.com/yzhao062/pyod
- **论文**: PyOD 2 (2024)
- **原论文**: Zhao et al. (2019) JMLR

## 相关概念

- [异常检测](../concepts/异常检测.md)
- [孤立森林](孤立森林.md)
- [局部异常因子 LOF](local-outlier-factor-lof.md)
- [单类 SVM](one-class-svm.md)
- [自编码器 AE](../concepts/autoencoder-ae.md)
- [变分自编码器 VAE](../concepts/variational-autoencoder-vae.md)
- [生成对抗网络 GAN](../concepts/generative-adversarial-network-gan.md)

## 参考来源

- [PyOD 2: A Python Library for Outlier Detection with LLM-powered Model Selection](../sources/pyod-2-paper.md)
- Zhao, Y., Nasrullah, Z., & Li, Z. (2019). PyOD: A python toolbox for scalable outlier detection. JMLR 20, 96, 1-7.
