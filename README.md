# Aurora Rare-Form Retrieval: Synthetic-to-Real Progressive Learning

<div align="center">

[![Paper](https://img.shields.io/badge/📄-Paper_DOI-10.12429/j.advps.2025.0042-blue)](https://doi.org/10.12429/j.advps.2025.0042)
[![Journal](https://img.shields.io/badge/Journal-Advances_in_Polar_Science-green)](https://aps.chinare.org.cn/)
[![Published](https://img.shields.io/badge/Published-March_2026-orange)]()
[![License](https://img.shields.io/badge/License-MIT-lightgrey)]()

**从全天空图像中检索稀有极光形态 —— 合成到真实的渐进式学习框架**

</div>

---

## 📋 简介

本项目针对**全天空极光图像中稀有极光形态检索**的难题，提出了一种**合成到真实渐进式学习（Synthetic-to-Real Progressive Learning）**框架。极光中的精细尺度结构（如碎片状极光发射 FAEs、螺旋形态等）对理解磁层-电离层耦合过程至关重要，但由于其出现频率低、空间尺度小、标注样本稀缺，传统检测方法难以有效识别。

创新性地融合 **GAN 跨视场变换 + YOLO 目标检测 + 反馈引导的渐进式学习**，实现了 >92% 的 ASI 稀有极光检索精度。

## 📄 论文信息

| 项目 | 详情 |
|------|------|
| **标题** | Retrieving rare aurora forms from all-sky images via synthetic-to-real progressive learning |
| **作者** | **Chaoqiang ZHAI**, Qian WANG* |
| **机构** | 西安邮电大学 通信与信息工程学院 |
| **期刊** | *Advances in Polar Science* (March 2026, Vol.37 No.1: 70-80) |
| **DOI** | [10.12429/j.advps.2025.0042](https://doi.org/10.12429/j.advps.2025.0042) |
| **收录日期** | 2025-11-04 投稿; 2026-02-22 接收; 2026-03-30 在线发表 |
| **相关专利** | 审查中 |

---

## 🎯 研究动机

极光中的**稀有精细结构**（如 FAEs、螺旋形态）是研究磁层-电离层耦合、局部能量沉积和等离子体不稳定性的关键窗口。然而：

- ❌ 出现频率极低，持续时间短
- ❌ 空间范围有限，在全天空图像中容易被背景淹没
- ❌ 标注数据严重不足，正负样本极度不平衡
- ❌ 小视场高分辨率图像与全天空图像的视场不匹配

传统的人工分析和自动化检测均难以应对这些挑战。

---

## 🏗️ 方法框架

```
                    ┌─────────────────────────────┐
                    │  Small-FOV Rare Aurora Images │
                    │  (高分辨率, 含稀有极光形态)    │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │   GAN Cross-FOV Transform    │ ◄── CycleGAN
                    │   小视场 ──→ 全天空视场       │
                    │   保持形态 + 辐射一致性        │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │   Synthetic ASI Dataset      │
                    │   大量合成的全天空极光样本      │
                    │   (含稀有形态 + 伪标签)        │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │   YOLO Object Detector        │ ◄── 初始训练
                    │   在合成数据上训练检测器        │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │   Feedback-Guided Learning   │ ◄── 迭代优化
                    │   ┌─────────────────────┐    │
                    │   │ 对真实ASI推理        │    │
                    │   │ 累积高置信度检测结果  │    │
                    │   │ 加入训练集微调模型    │    │
                    │   └─────────────────────┘    │
                    │   循环迭代 → 逐步适应真实分布  │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                         ┌─────────────────┐
                         │  > 92% Accuracy │
                         │  on Real ASI    │
                         └─────────────────┘
```

---

## ✨ 核心创新

### 1. GAN 跨视场变换（Cross-FOV Transformation）

- 利用 **CycleGAN / GAN** 在小视场图像和全天空图像之间进行**无配对跨域变换**
- 将小视场中稀有极光结构的**形态学特征**嵌入到全天空图像的视觉-语义空间
- 生成大量含稀有极光结构的合成全天空图像，有效解决了**数据稀缺和类别不平衡**问题

### 2. YOLO 稀有极光检测

- 基于 **YOLO 目标检测架构**，针对稀有极光形态进行检测模型设计
- 多尺度特征金字塔处理极光结构的**跨尺度差异**
- 在合成数据上预训练，获得稀有形态的初始检测能力

### 3. 反馈引导渐进式学习（Feedback-Guided Progressive Learning）

- **合成→真实渐进迁移**：合成数据初始训练 → 真实 ASI 推理 → 高置信度检测结果回注训练集 → 迭代微调
- 无需大量人工标注，模型在**自监督反馈循环**中持续改进
- 逐步适应真实全天空数据的分布特征，泛化能力显著提升

---

## 📊 实验结果

| 指标 | 结果 |
|------|:----:|
| 检测精度 (ASI) | **> 92%** |
| 方法特性 | Training-free on real data |
| 数据需求 | 仅需少量小视场标注 + 无标注 ASI |

> 📌 详细实验数据请参阅[论文](https://doi.org/10.12429/j.advps.2025.0042) Section 4

---

## 🔑 关键词

`fine-scale auroral structures` · `rare auroral forms` · `cross-FOV retrieval` · `Generative Adversarial Network (GAN)` · `synthetic-to-real progressive learning` · `feedback-guided learning` · `YOLO`

---

## 📁 项目结构

```
aurora-rare-form-retrieval/
├── README.md                    # 项目说明与论文摘要
└── assets/                      # 论文图片资源
```

> ⚠️ 本项目代码暂未公开，论文详细方法请参阅 [Advances in Polar Science](https://doi.org/10.12429/j.advps.2025.0042)

---

## 📚 引用

```bibtex
@article{zhai2026retrieving,
  title={Retrieving rare aurora forms from all-sky images via 
         synthetic-to-real progressive learning},
  author={Zhai, Chaoqiang and Wang, Qian},
  journal={Advances in Polar Science},
  volume={37},
  number={1},
  pages={70--80},
  year={2026},
  doi={10.12429/j.advps.2025.0042}
}
```

---

## 📜 License

MIT

---

> 📌 **简历备注**: 本项目已发表一篇 SCI 论文 + 一项发明专利（审查中），提出了合成到真实渐进式学习框架，创新性地将 GAN 跨域变换与 YOLO 检测相结合，实现了稀有极光形态的高精度检索（>92%）。
