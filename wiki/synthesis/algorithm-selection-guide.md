---
type: synthesis
last_updated: 2026-04-10
sources: [异常检测综合笔记集合]
confidence: medium
---

# 异常检测算法选择指南

## 快速决策树

```
开始
  │
  ├─ 有标签吗？
  │  ├─ 是 → 监督学习：KNN、RF、GBDT、SVM、XGBoost
  │  │
  │  └─ 否 → 有正常数据吗？
  │           ├─ 只有正常 → 半监督学习
  │           │              ├─ 需要高召回？→ One-Class SVM
  │           │              └─ 平衡较好？→ LOF (novelty=True)
  │           │
  │           └─ 正常和异常都有 → 无监督学习
  │                          ├─ 快速探索？→ Isolation Forest
  │                          ├─ 高维数据？→ Isolation Forest
  │                          └─ 密度聚类？→ DBSCAN
  │
  └─ 只需要阈值方法？
     ├─ 正态分布 → Z-score
     ├─ 有异常值 → MAD（推荐通用）
     ├─ 重尾分布 → KDE-Weighted
     └─ 小样本统计严谨 → MTT
```

---

## 详细对比表

### 无监督算法（有正常和异常，无标签）

| 算法 | 测试准确率 | 优点 | 缺点 | 推荐度 |
|------|-----------|------|------|--------|
| **Isolation Forest** | 86% | 高效、高维友好、效果好 | | ⭐⭐⭐⭐⭐ |
| DBSCAN | 77% | 可发现任意形状簇 | 参数敏感、需调参 | ⭐⭐ |
| LOF (novelty=False) | 72% | - | 效果糟糕 | ⭐ |

### 半监督算法（只有正常数据）

| 算法 | 测试准确率 | 异常召回率 | 特点 | 推荐度 |
|------|-----------|-----------|------|--------|
| **LOF (novelty=True)** | 87% | 88% | 平衡较好 | ⭐⭐⭐⭐ |
| **One-Class SVM** | 85% | 97% | 高召回、更多误报 | ⭐⭐⭐⭐ |

### 阈值方法

| 方法 | 鲁棒性 | 速度 | 适用场景 |
|------|--------|------|----------|
| Z-score | 低 | 很快 | 正态分布、无异常值 |
| **MAD** | 很高 | 快 | 大多数场景（推荐） |
| KDE-Weighted | 高 | 中 | 重尾分布 |
| MTT | 中 | 慢 | 小样本、需统计严谨 |

---

## 场景化推荐

### 场景 1：快速探索

**目标：** 快速了解数据中的异常情况

| 步骤 | 方法 |
|------|------|
| 1 | Z-score 或 Isolation Forest |
| 2 | 可视化异常分数分布 |
| 3 | 检查检测到的样本是否合理 |

### 场景 2：生产环境部署

**目标：** 稳定、可靠、低维护

| 需求 | 推荐 |
|------|------|
| 阈值确定 | **MAD**（鲁棒稳定）|
| 无监督检测 | **Isolation Forest** |
| 只有正常数据 | **LOF (novelty=True)** |

**理由：**
- MAD：鲁棒性高，很少失效
- Isolation Forest：高效，对高维数据友好
- LOF：半监督模式表现稳定

### 场景 3：研究论文 / 统计严谨

**目标：** 需要统计保证、可解释性

| 需求 | 推荐 |
|------|------|
| 阈值方法 | **MTT**（基于 t 分布）|
| 评估指标 | F1-score、ROC-AUC、精确率、召回率 |

### 场景 4：金融风控 / 高风险领域

**目标：** 尽可能少漏检异常

| 需求 | 推荐 |
|------|------|
| 阈值 | **MAD** 或 **MTT** |
| 算法 | **One-Class SVM**（高召回率 97%）|
| 策略 | 组合多个方法，取并集 |

**注意：** One-Class SVM 虽然误报较多，但漏检很少。

---

## 评估指标选择

由于异常检测通常面临**样本不平衡**问题：

| 场景 | 关注指标 |
|------|----------|
| **需要高精确率**（误报代价高）| Precision → 预测为异常中真正异常的比例 |
| **需要高召回率**（漏检代价高）| Recall → 真正异常中被发现的比例 |
| **平衡两者** | F1-score → 精确率和召回率的调和平均 |
| **整体性能** | ROC-AUC |

---

## 通用工作流

```
1. 目标确立
   ├─ 做什么？
   ├─ 为什么做？
   └─ 应用场景是什么？

2. 数据准备
   ├─ 数据库数据
   ├─ CSV/Excel 文件
   ├─ 网络爬虫
   └─ 开放平台数据

3. 数据分析处理
   ├─ 数据清洗
   ├─ 特征工程
   └─ 标准化（重要！）

4. 模型选择（参考本指南）

5. 模型训练与评估
   ├─ 混淆矩阵
   ├─ 精确率、召回率、F1
   └─ ROC-AUC

6. 模型部署（如需要）
   └─ Flask 等

7. 维护更新
   └─ 持续监控和优化
```

---

## 实用技巧

### 数据预处理

1. **标准化/归一化**：基于距离的算法（SVM、LOF、DBSCAN）对尺度非常敏感
2. **特征选择**：高维数据中，Isolation Forest 表现较好

### 参数调优

| 算法 | 关键参数 |
|------|----------|
| Isolation Forest | `n_estimators`（树的数量）|
| DBSCAN | `eps`、`min_samples`（难调！）|
| LOF | `n_neighbors`（邻居数）|
| One-Class SVM | `nu`、`gamma` |
| MAD | `mad_multiplier`（通常 3）|

### 组合策略

```python
# 1. 快速筛选（宽松）
screen1 = set_anomaly_threshold(model, method="zscore", zscore_threshold=1.5)

# 2. 鲁棒验证（中等）
screen2 = set_anomaly_threshold(model, method="mad", mad_multiplier=2.5)

# 3. 严格确认（严格）
final = set_anomaly_threshold(model, method="mtt", mtt_alpha=0.01)

# 取交集：只有通过所有筛选的才是异常
confirmed_anomalies = screen1 & screen2 & final
```

---

## 总结：最简推荐

| 情况 | 首选方法 |
|------|----------|
| 不知道选什么阈值 | **MAD** (multiplier=3) |
| 无监督异常检测 | **Isolation Forest** |
| 只有正常数据 | **LOF (novelty=True)** 或 **One-Class SVM** |

## 相关页面

- [异常检测](../concepts/异常检测.md)
- [阈值方法](../concepts/阈值方法.md)
- [孤立森林](../entities/孤立森林.md)
- [局部异常因子 LOF](../entities/local-outlier-factor-lof.md)
- [单类 SVM](../entities/one-class-svm.md)
- [DBSCAN](../entities/DBSCAN.md)
- [评估指标](../concepts/评估指标.md)

## 参考来源

- [异常检测综合笔记集合](../sources/anomaly-detection-notes-collection.md)
