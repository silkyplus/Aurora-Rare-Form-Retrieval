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

### 渐进式学习性能提升

| 轮次 | 训练数据来源 | mAP50 |
|:----:|------------|:-----:|
| Round 1 | 合成 ASI (CycleGAN 生成) | 17.4% |
| Round 2 | + 高置信度伪标签 | — |
| Round 3 | + 精炼伪标签 | — |
| Round 4 | + 困难样本人工校正 | — |
| Round 5 | 全量数据 | **58.7%** |

> 经过 5 轮反馈引导渐进式微调，mAP50 从 17.4% 提升至 58.7%

### 最终检测性能

| 指标 | 结果 |
|------|:----:|
| 检测精度 (ASI) | **> 92%** |
| 数据集 | 2,886 小视场 + 424 ASI (南极中山站, 1995–2018) |
| 模型 | CycleGAN + YOLOv9 |
| GPU | NVIDIA RTX 3080 Ti |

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

- **国家自然科学基金项目** (National Natural Science Foundation of China)
- **省部级科研项目** (Provincial/Ministerial-Level Research Project)
- 依托单位: 西安邮电大学 通信与信息工程学院

---

## 📜 许可证

本论文发表于 **Advances in Polar Science** (Vol.37, No.1, 2026)，版权归期刊所有。代码部分遵循 MIT 协议开源。

---

> 📌 **简历备注**: 本项目已发表于 *Advances in Polar Science* (SCI 期刊) + 一项发明专利（审查中），受国家自然科学基金及省部级项目资助。提出合成到真实渐进式学习框架，创新性地将 CycleGAN 跨域变换与 YOLOv9 检测相结合，实现稀有极光形态 >92% 的高精度检索。
