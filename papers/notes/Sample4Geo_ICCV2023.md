# Sample4Geo (ICCV 2023) 精读笔记与论文引用卡片

- **标题**：*Sample4Geo: Hard Negative Sampling For Cross-View Geo-Localisation*
- **作者**：Fabian Deuser, Konrad Habel, Norbert Oswald
- **发表会议**：**ICCV 2023**
- **链接**：[arXiv:2303.11851](https://arxiv.org/abs/2303.11851) · [本地全文 PDF](../pdfs/2023_ICCV_Sample4Geo_Hard_Negative_Sampling.pdf) · [官方代码仓库 (Skyy93/Sample4Geo)](https://github.com/Skyy93/Sample4Geo)

---

## 一、核心贡献与原文对“重叠切块 vs 无重叠干扰 R@1”的经典表述

作者使用极简对称 InfoNCE（带 `0.1` label smoothing）配合两类批内难负例采样——**地理近邻采样（GPS Sampling）**与**动态特征相似度采样（Dynamic Similarity Sampling, DSS）**，在无重叠基准（`CVUSA`、`CVACT`）与重叠滑窗基准（`VIGOR`）上全面刷新 SOTA。

### 写论文可直接引用的原文论断（第 4.1.3 节 VIGOR）
> *"Due to these three semi-positive images for each satellite image, it is difficult to achieve a high R@1 score. To determine the performance without semi-positive images, the hit rate is calculated. The hit rate is understood here as the R@1 with masked semi-positives, as these serve as a distraction."*

作者明确指出：由于滑窗重叠产生的 3 个半正邻居切块与真值切块共享大量地物特征，严格一对一 `R@1` 天然受到近邻歧义压制；因此除了汇报含重叠干扰的严格 `R@1`，必须同时汇报**屏蔽半正重叠干扰后的 `R@1`（Hit Rate）**以及在**无重叠中心对齐数据集（`CVUSA` / `CVACT`）**上的 `R@1`。

---

## 二、原文关键实验对比表（表 1、表 3、表 5）

### 1. 同一模型在“无重叠库”与“重叠滑窗库”上的真实 `R@1` 落差

| 数据集与划分 | 是否存在滑窗重叠 | `SAFA` R@1 | `TransGeo` R@1 | `SAIG-D` R@1 | **`Sample4Geo` R@1** | **`Sample4Geo` 无重叠干扰 Hit Rate** |
|---|---|---:|---:|---:|---:|---:|
| **CVUSA**（中心对齐） | 无重叠 | 89.84% | 94.08% | 96.34% | **98.68%** | — |
| **CVACT_test**（跨区域测试） | 无重叠 | 55.50% | 65.00% | 67.49% | **71.51%** | — |
| **VIGOR Same-Area**（同城） | **50% 滑窗重叠** | 33.93% | 61.48% | 65.23% | **77.86%** | **89.82%**（**+11.96%**） |
| **VIGOR Cross-Area**（跨城未见域） | **50% 滑窗重叠** | **8.20%** | **18.99%** | **33.05%** | **61.70%** | **69.87%**（**+8.17%**） |

### 2. 同源近邻采样的显著增益（表 5，`VIGOR`）
- 随机采样（`Random`）：同城 `R@1 = 65.23%`，跨城 `R@1 = 36.38%`；
- 仅按空间坐标抽近邻进同一 Batch（`GPS`）：同城涨至 `74.69%`，**跨城暴涨 +20.79 个百分点至 `57.17%`**；
- `GPS + DSS` 联合：同城 **`77.86%`**，跨城 **`61.70%`**（这直接验证了我们蜂巢项目 `IntraSourceBatchSampler` 同脾采样构造批内困难负例的必要性）。

---

## 三、在细粒度蜂巢切片图文检索中的引用切入点

1. **评测协议权威背书**：引用 `Sample4Geo` 在重叠库与无重叠库之间 `8%~12%`（基线甚至超 `45%`）的 `R@1` 差距，论证我们在蜂巢测试集上同时汇报 **全量重叠库 `R@1`（2,141 块）**、**`Overlap-Aware R@1`** 与 **无重叠网格子集 `R@1`（497 块）** 的严谨性。
2. **批采样器设计支撑**：支撑训练期按原图（`Intra-Source`）组织 Batch 让模型充分学习同脾局部布局差异的设计。

---

## 四、BibTeX 引用

```bibtex
@inproceedings{deuser2023sample4geo,
  title={Sample4Geo: Hard Negative Sampling For Cross-View Geo-Localisation},
  author={Deuser, Fabian and Habel, Konrad and Oswald, Norbert},
  booktitle={Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)},
  pages={16847--16856},
  year={2023}
}
```
