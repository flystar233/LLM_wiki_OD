# LLM Wiki 构建培训文档

> 作者：基于与 Claude 的对话记录  
> 日期：2026-04-10

---

## 目录

1. [什么是 LLM Wiki](#1-什么是-llm-wiki)
2. [核心架构设计](#2-核心架构设计)
3. [从零开始构建步骤](#3-从零开始构建步骤)
4. [工作流演示](#4-工作流演示)
5. [实战案例：异常检测知识库](#5-实战案例异常检测知识库)
6. [Lint 检查与维护](#6-lint-检查与维护)
7. [最佳实践](#7-最佳实践)

---

## 1. 什么是 LLM Wiki

### 核心理念

LLM Wiki 是一个**用 LLM 增量构建并维护的持久化知识库**模式。

**与传统 RAG 的区别：**

| 传统 RAG | LLM Wiki |
|---------|----------|
| 每次查询都从原始文档重新检索 | LLM 增量构建并维护一个持久化的 Wiki |
| 每次都重新发现知识 | 知识被编译一次，持续更新 |
| 没有积累 | 有积累，交叉引用已存在 |

**关键洞察：**
> "Wiki 是一个持久化的、不断积累的产物。交叉引用已经在那里了，矛盾已经被标记出来了，综合已经反映了你读过的一切。"

---

## 2. 核心架构设计

### 三层架构

```
项目根目录/
├── CLAUDE.md              # Schema - 定义结构和规范
├── raw/                   # 原始资料（不可修改）
│   ├── articles/
│   ├── papers/
│   ├── notes/
│   └── assets/
└── wiki/                  # LLM 生成的 Wiki（可修改）
    ├── index.md          # 内容索引
    ├── log.md            # 操作日志
    ├── entities/         # 实体页面
    ├── concepts/         # 概念页面
    ├── sources/          # 源文件摘要
    ├── synthesis/        # 综合分析
    └── comparisons/      # 对比表格
```

### 各层说明

| 层 | 用途 | 是否可修改 |
|----|------|-----------|
| **raw/** | 原始资料的真实来源 | ❌ 不可修改（保持原样）|
| **wiki/** | LLM 生成和维护的内容 | ✅ LLM 可修改 |
| **CLAUDE.md** | Schema 配置文档 | ✅ 可演化 |

---

## 3. 从零开始构建步骤

### 步骤 1：创建目录结构

```bash
mkdir -p raw/articles raw/papers raw/notes raw/assets
mkdir -p wiki/entities wiki/concepts wiki/sources
mkdir -p wiki/synthesis wiki/comparisons
```

### 步骤 2：创建 CLAUDE.md（Schema）

这是最关键的配置文件，定义：

- 目录结构
- 页面类型和格式
- 索引和日志规范
- 工作流（Ingest、Query、Lint）
- 约定和规范

**核心部分示例：**

```markdown
## Page Types

### Entity Pages (`wiki/entities/`)
- Files: `wiki/entities/{name}.md`
- Purpose: Describe specific people, organizations, tools, etc.

### Concept Pages (`wiki/concepts/`)
- Files: `wiki/concepts/{name}.md`
- Purpose: Explain ideas, techniques, theories

### Source Summaries (`wiki/sources/`)
- Files: `wiki/sources/{title}.md`
- Purpose: Summarize raw sources with key takeaways

## Workflows

### Ingest Workflow
1. Save raw source to `raw/`
2. Read and discuss key takeaways
3. Create source summary
4. Update entity/concept pages
5. Update index.md and log.md
```

### 步骤 3：创建 index.md（索引）

内容索引，包含所有页面的目录。

### 步骤 4：创建 log.md（日志）

按时间顺序记录所有操作（init、ingest、query、lint、update）。

---

## 4. 工作流演示

### 工作流 1：Ingest（添加资料）

**何时使用：** 有新的资料要添加到知识库

**完整流程：**

```
1. 用户把资料放入 raw/ 对应目录
   ├─ 文章 → raw/articles/
   ├─ 论文 → raw/papers/
   └─ 笔记 → raw/notes/

2. 用户告诉 LLM："请 ingest 这个资料"

3. LLM 执行：
   a. 读取原始资料
   b. 讨论关键要点
   c. 创建源摘要 → wiki/sources/
   d. 创建/更新实体页面 → wiki/entities/
   e. 创建/更新概念页面 → wiki/concepts/
   f. 创建综合分析（如需要）→ wiki/synthesis/
   g. 更新 index.md
   h. 追加 log.md

4. 完成！
```

**关键点：**
- 原始资料永远不会被修改（raw/ 是只读的）
- LLM 只修改 wiki/ 目录
- 每次 ingest 都要更新索引和日志

---

### 工作流 2：Query（查询）

**何时使用：** 对知识库提问

**流程：**

```
1. 用户提问

2. LLM 执行：
   a. 先读取 index.md 找到相关页面
   b. 读取相关的 wiki 页面（不是原始资料）
   c. 综合答案，引用 wiki 页面
   d. 如果答案有价值，创建新的 synthesis 页面归档
   e. 更新 index.md（如需要）
   f. 追加 log.md

3. 完成！
```

**关键点：**
- 查询时优先读 wiki，不是原始资料
- 好的答案可以归档回 wiki，知识持续积累

---

### 工作流 3：Lint（检查）

**何时使用：** 定期健康检查，或怀疑有问题时

**检查内容：**

```
1. 检查页面之间的矛盾
2. 检查被新资料覆盖的过时声明
3. 查找孤儿页面（没有入站链接的页面）
4. 查找提到但缺失页面的重要概念
5. 检查缺失的交叉引用
6. 发现可以用网络搜索填补的数据空白
7. 建议新的问题和新的资料来源
```

---

## 5. 实战案例：异常检测知识库

让我们用本次对话作为案例，展示完整的构建过程。

### 阶段 1：初始化框架

**输入：** LLM Wiki.md 原始创意文档

**输出：**
```
CLAUDE.md          ✓ Schema 配置
wiki/index.md       ✓ 索引
wiki/log.md         ✓ 日志（第一条：init）
```

**log.md 记录：**
```markdown
## [2026-04-10] init | Wiki Framework Setup
- Initialized LLM Wiki framework
- Created directory structure
- Created [[CLAUDE.md]]
- Created [[index.md]] and [[log.md]]
```

---

### 阶段 2：第一批次 Ingest（7 篇笔记）

**输入：** `raw/notes/` 下的 7 篇 Markdown 笔记

**输出（创建的页面）：**

| 类型 | 页面 |
|------|------|
| **Source** | [[异常检测综合笔记集合]] |
| **Concept** | [[异常检测]], [[阈值方法]] |
| **Entity** | [[孤立森林]], [[局部异常因子 LOF]], [[单类 SVM]], [[DBSCAN]] |
| **Synthesis** | [[算法选择指南]] |

**log.md 记录：**
```markdown
## [2026-04-10] ingest | 异常检测综合笔记集合
- Ingested 7 notes from `raw/notes/`
- Created source summary: [[异常检测综合笔记集合]]
- Created concept pages: [[异常检测]], [[阈值方法]]
- Created entity pages: [[孤立森林]], [[局部异常因子 LOF]], ...
- Created synthesis page: [[算法选择指南]]
```

---

### 阶段 3：第二批次 Ingest（2 篇论文）

**输入：** `raw/papers/` 下的 2 篇 PDF 转换的 Markdown

**输出（创建的页面）：**

| 类型 | 页面 |
|------|------|
| **Source** | [[Isolation Forest 论文]], [[PyOD 2 论文]] |
| **Entity** | [[PyOD 库]] |
| **Update** | [[孤立森林]]（添加原始论文内容） |

**log.md 记录：**
```markdown
## [2026-04-10] ingest | Isolation Forest & PyOD 论文
- Ingested 2 converted papers from `raw/papers/`
- Created source summaries: [[Isolation Forest 论文]], [[PyOD 2 论文]]
- Created entity page: [[PyOD 库]]
- Updated [[孤立森林]] with original paper theory
```

---

### 阶段 4：Lint 检查与修复

**发现的问题：** 11 个缺失的页面（被链接但不存在）

**缺失页面列表：**
1. [[评估指标]]
2. [[自编码器 AE]]
3. [[变分自编码器 VAE]]
4. [[生成对抗网络 GAN]]
5. [[3σ准则]]
6. [[四分位法]]
7. [[随机森林]]
8. [[无监督学习]]
9. [[聚类]]
10. [[半监督学习]]
11. [[支持向量机 SVM]]

**修复方案：** 创建这 11 个缺失的概念页面

**log.md 记录：**
```markdown
## [2026-04-10] lint | 修复缺失页面
- Identified 11 missing pages via lint check
- Created concept pages: [[评估指标]], [[自编码器 AE]], ...
- Updated [[index.md]] with all new concepts
- All internal links now working!
```

---

### 最终成果

**完整的 Wiki 结构：**

```
wiki/
├── index.md              ✓ 完整索引
├── log.md                ✓ 完整操作日志
├── sources/              ✓ 3 个源摘要
│   ├── 异常检测综合笔记集合.md
│   ├── Isolation Forest 论文.md
│   └── PyOD 2 论文.md
├── concepts/             ✓ 13 个概念页面
│   ├── 异常检测.md
│   ├── 阈值方法.md
│   ├── 评估指标.md
│   ├── 3σ准则.md
│   ├── 四分位法.md
│   ├── 随机森林.md
│   ├── 无监督学习.md
│   ├── 聚类.md
│   ├── 半监督学习.md
│   ├── 支持向量机 SVM.md
│   ├── 自编码器 AE.md
│   ├── 变分自编码器 VAE.md
│   └── 生成对抗网络 GAN.md
├── entities/             ✓ 5 个实体页面
│   ├── 孤立森林.md
│   ├── 局部异常因子 LOF.md
│   ├── 单类 SVM.md
│   ├── DBSCAN.md
│   └── PyOD 库.md
└── synthesis/            ✓ 1 个综合分析
    └── 算法选择指南.md
```

**统计：**
- 总计：23 个 wiki 页面
- 所有内部链接正常工作
- 没有孤儿页面
- 完整的操作日志

---

## 6. Lint 检查与维护

### 何时进行 Lint

- 每次 ingest 之后
- 定期（如每周一次）
- 发现链接失效时
- 准备分享给他人之前

### Lint 检查清单

| 检查项 | 说明 |
|--------|------|
| ✅ **缺失页面** | 被 `[[链接]]` 但文件不存在 |
| ✅ **孤儿页面** | 存在但没有任何其他页面链接到它 |
| ⚠️ **内容矛盾** | 不同页面说法不一致 |
| ⚠️ **过时声明** | 新资料覆盖了旧说法 |
| ⚠️ **缺失交叉引用** | 应该链接但没有链接 |

### 如何修复孤儿页面

**问题：** 页面存在，但没有被任何其他页面链接

**解决方案：**
1. 在 index.md 中添加该页面
2. 在相关的概念/实体页面中添加链接
3. 如果确实不需要，可以考虑归档或删除

---

## 7. 最佳实践

### 资料组织最佳实践

```
raw/
├── articles/      # 网络文章
├── papers/        # 学术论文（PDF 转 Markdown）
├── notes/         # 个人笔记
└── assets/        # 图片、附件等
```

**为什么 PDF 要转 Markdown？**
- LLM 无法直接读取 PDF
- 使用工具（如 MinerU）转换为 Markdown
- 转换后放在 raw/papers/ 中

---

### 页面类型使用指南

| 场景 | 使用页面类型 |
|------|-------------|
| 一个具体的工具、算法、人物 | **Entity**（实体）|
| 一个抽象的想法、理论、方法 | **Concept**（概念）|
| 一份原始资料的摘要 | **Source**（源摘要）|
| 跨多个资料的综合分析 | **Synthesis**（综合）|
| 多个事物的对比 | **Comparison**（对比）|

---

### 链接约定

> **重要：推荐使用相对路径链接，而非 Obsidian `[[]]` 语法**
>
> 虽然 `[[页面名称]]` 是 Obsidian 的特色语法，但使用相对路径（如 `[文本](./path/file.md)`）更加通用，能让文档在任何 Markdown 阅读器、GitHub、VS Code 等环境中都能正常跳转。

| 约定 | 示例 |
|------|------|
| **推荐：相对路径链接** | `[异常检测](./concepts/异常检测.md)` |
| **文件名** | 小写、连字符分隔：`anomaly-detection.md` |
| **页面标题** | 中文，清晰描述 |
| **日期格式** | ISO 格式：`2026-04-10` |

**链接格式对比：**
- ✅ **推荐**：`[异常检测](./concepts/异常检测.md)` — 通用、可跨平台跳转
- ⚠️ **Obsidian 专用**：`[[异常检测]]` — 仅 Obsidian 支持

---

### Index.md 组织建议

按类别分组，便于浏览：

```markdown
## Entities
- [[孤立森林]] - 一句话描述
- [[局部异常因子 LOF]] - 一句话描述

## Concepts
- [[异常检测]] - 一句话描述
- [[阈值方法]] - 一句话描述

## Sources
- [[异常检测综合笔记集合]] - 一句话描述

## Synthesis
- [[算法选择指南]] - 一句话描述
```

---

### Log.md 记录规范

**条目格式：**

```markdown
## [YYYY-MM-DD] {operation} | {title}

- 详细描述做了什么
- 修改的页面：[[Page1]], [[Page2]]
```

**Operation 类型：**
- `init` - 初始化
- `ingest` - 添加资料
- `query` - 回答问题
- `lint` - 健康检查
- `update` - 更新现有页面

---

### 用户 vs LLM 职责分工

| 用户 | LLM |
|------|-----|
| ✅ 策划资料来源 | ✅ 所有的簿记和维护工作 |
| ✅ 指导 LLM 强调什么 | ✅ 摘要和交叉引用 |
| ✅ 提出好问题 | ✅ 保持 wiki 一致和最新 |
| ✅ 审查更新并提供反馈 | ✅ 每次操作都更新 index 和 log |
| ✅ 思考这一切意味着什么 | ✅ 根据需要创建和更新页面 |

**关键洞察：**
> "人类的工作是策划来源、指导分析、提出好问题、思考这一切意味着什么。LLM 的工作是其他所有事情——摘要、交叉引用、归档、更新，所有那些让知识库真正有用但人类懒得做的繁琐工作。"

---

## 附录

### A. 推荐工具

| 用途 | 工具 |
|------|------|
| **Wiki 浏览** | Obsidian（最佳图视图）|
| **PDF 转 Markdown** | MinerU |
| **Markdown 幻灯片** | Marp |
| **动态查询** | Dataview（Obsidian 插件）|

---

### B. 相关资源

- **原始创意文档**：[[LLM Wiki.md]]（本项目根目录）
- **Schema 配置**：[[CLAUDE.md]]
- **Obsidian**：https://obsidian.md
- **Vannevar Bush's Memex**：1945 年的原始灵感

---

## 总结

LLM Wiki 的核心价值：

1. **知识积累**：不是每次重新发现，而是持续积累
2. **交叉引用**：关联已经存在，矛盾已经标记
3. **维护成本为零**：LLM 做所有繁琐工作
4. **人类专注高阶**：人类只需要策划、提问、思考

**开始你自己的 LLM Wiki：**
1. 复制这个框架
2. 修改 CLAUDE.md 以适应你的领域
3. 把第一批资料放入 raw/
4. 告诉 LLM："Ingest these!"

祝你构建愉快！🚀

---

*本培训文档基于与 Claude 的真实对话记录生成*
