# Aurora Rare-Form Retrieval: Synthetic-to-Real Progressive Learning

<div align="center">

[![Paper](https://img.shields.io/badge/Paper-Adv.Polar_Sci._37(1)_70--80-blue)](https://doi.org/10.12429/j.advps.2025.0042)
[![DOI](https://img.shields.io/badge/DOI-10.12429%2Fj.advps.2025.0042-orange)](https://doi.org/10.12429/j.advps.2025.0042)
[![Published](https://img.shields.io/badge/Published-2026--03--30-brightgreen)]()
[![Funding](https://img.shields.io/badge/Funding-NSFC_%26_Provincial-red)]()

**从全天空图像中检索稀有极光形态 —— 合成到真实的渐进式学习框架**

</div>

<p align="center">
  <img src="assets/figures/model.png" alt="SP-SAM Framework" width="90%">
</p>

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
| **期刊** | *Advances in Polar Science* (March 2026, Vol.37 No.1: 70-80) — Scopus 收录 |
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

<p align="center">
  <img src="assets/figures/model.png" alt="Framework Overview" width="90%">
</p>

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

### Table 1 — 先进检测模型在含 FAEs 的 ASI 上性能对比

| 模型 | Params/M | FLOPs/G | Precision/% | Recall/% | mAP50 | mAP50:95 |
|------|:-------:|:------:|:----------:|:-------:|:-----:|:--------:|
| RT-DETR-R34 | 31.0 | 92.0 | 94.0 | 95.1 | 95.3 | 56.7 |
| YOLOv5-L r7.0 | 46.5 | 109.1 | 93.8 | 94.6 | 95.2 | 56.5 |
| YOLOv7 | 36.9 | 104.7 | 92.7 | 91.5 | 94.9 | 50.6 |
| YOLOv8-M | 25.9 | 78.9 | 94.4 | 95.4 | 95.8 | 57.1 |
| **YOLOv9-C (Ours)** | **25.3** | **102.1** | **94.8** | **96.0** | **96.0** | **57.8** |
| YOLOv10-B | 20.1 | 98.7 | 94.2 | 95.6 | 95.7 | 57.5 |

> ✨ YOLOv9-C 在 mAP50 上达到 96.0%，Recall 96.0%，综合最优

### Table 2 — 消融实验: CycleGAN 跨视场合成 + 反馈引导渐进微调

| CycleGAN | Fine-tuning | Precision/% | Recall/% | mAP50 | mAP50:95 (test) |
|:--------:|:-----------:|:----------:|:-------:|:-----:|:----------------:|
| ✗ | ✗ | 39.4 | 40.8 | 17.4 | 5.5 |
| ✓ | ✗ | 47.7 | 49.1 | 21.4 | 20.6 |
| ✗ | ✓ | 95.5 | 96.4 | 58.7 | 31.7 |
| **✓** | **✓** | **95.5** | **96.4** | **58.7** | **57.9** |

> 🔬 CycleGAN 合成数据使 baseline mAP50:95 从 5.5 → 20.6；两者结合达到 57.9

### Table 3 — 渐进式学习轮次敏感性分析

| 轮次 | Precision/% | Recall/% | mAP50 | mAP50:95 (test) |
|:----:|:----------:|:-------:|:-----:|:----------------:|
| 0 | 39.4 | 40.8 | 42.1 | 17.4 / 16.6 |
| 1 | 70.7 | 69.2 | 69.9 | 36.3 / 36.0 |
| 2 | 84.8 | 85.4 | 86.1 | 50.5 / 49.8 |
| 3 | 90.2 | 89.1 | 89.7 | 56.4 / 56.0 |
| 4 | 94.8 | 94.7 | 95.5 | 58.1 / 57.6 |
| **5** | — | — | — | — |

> 📈 5 轮后 mAP50 从 42.1 → 95.5，mAP50:95 从 16.6 → 57.6；轮次 5 为最优配置

### 检测结果可视化

<p align="center">
  <img src="assets/figures/result1.png" alt="Detection Results" width="90%">
</p>

<p align="center">
  <img src="assets/figures/result2.png" alt="Detection Results 2" width="90%">
</p>

<p align="center">
  <img src="assets/figures/result3.png" alt="Detection Results 3" width="90%">
</p>

---

## 🔑 关键词

`fine-scale auroral structures` · `rare auroral forms` · `cross-FOV retrieval` · `Generative Adversarial Network (GAN)` · `synthetic-to-real progressive learning` · `feedback-guided learning` · `YOLO`

---

## 📁 项目结构

```
aurora-rare-form-retrieval/
├── README.md                                    # 项目说明与论文摘要
├── .gitignore
│
├── assets/figures/                              # 论文图片
│   ├── model.png                                # 方法框架图 (Generate-Adapt-Iterate)
│   ├── result1.png                              # 检测结果 — FAEs 时序检索
│   ├── result2.png                              # 检测结果 — 跨视场合成对比
│   └── result3.png                              # 检测结果 — 消融与性能分析
│
└── models/                                      # 核心模型代码
    ├── cyclegan_cross_fov.py                    # CycleGAN: small-FOV ⇄ ASI 跨视场变换
    │   (Generator, Discriminator, GAN/cycle losses)
    └── yolo_detector.py                         # YOLOv9: 稀有极光检测 + 渐进式学习
        (AuroraDetector: pretrain → progressive finetune → evaluate)
```

---

## 📚 引用

```bibtex
@article{zhai2026retrieving,
  title   = {Retrieving rare aurora forms from all-sky images via
             synthetic-to-real progressive learning},
  author  = {Zhai, Chaoqiang and Wang, Qian},
  journal = {Advances in Polar Science},
  volume  = {37},
  number  = {1},
  pages   = {70--80},
  year    = {2026},
  doi     = {10.12429/j.advps.2025.0042}
}
```

---

## 🏛️ 项目资助

- **国家自然科学基金项目** (NSFC Grant No. 41874173)
- **省部级科研项目** (Provincial/Ministerial-Level Research Project)
- 依托单位: 西安邮电大学 通信与信息工程学院
- 数据来源: 南极中山站 G-band (OI 557.7 nm), 1995–2018 连续观测

---

## 📜 许可证

本论文发表于 **Advances in Polar Science** (Vol.37, No.1, 2026)，版权归期刊所有。代码部分遵循 MIT 协议开源。

---

> 📌 **简历备注**: 本项目已发表于 *Advances in Polar Science* (Scopus 收录期刊, Vol.37 No.1, 2026) + 一项发明专利（审查中），受国家自然科学基金 (No.41874173) 及省部级项目资助。提出合成到真实渐进式学习框架，融合 CycleGAN 跨域变换与 YOLOv9 检测，实现稀有极光形态的高精度检索。
