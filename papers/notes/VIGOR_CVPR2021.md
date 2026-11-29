# VIGOR (CVPR 2021) 精读笔记与论文引用卡片

- **标题**：*VIGOR: Cross-View Image Geo-Localization beyond One-to-One Retrieval*
- **作者**：Sijie Zhu, Taojiannan Yang, Chen Chen
- **发表会议**：**CVPR 2021**
- **链接**：[arXiv:2011.12172](https://arxiv.org/abs/2011.12172) · [本地全文 PDF](../pdfs/2021_CVPR_VIGOR_Beyond_One_to_One_Retrieval.pdf) · [官方代码与数据集仓库 (Jeff-Zilence/VIGOR)](https://github.com/Jeff-Zilence/VIGOR)

---

## 一、核心动机：为什么高分辨率大图不能无重叠硬切，且重叠切块会击穿一对一 `R@1`？

传统跨视角检索基准（如 `CVUSA`、`CVACT`）人工假设“查询位置恰好位于某张航拍图的正中心”，属于理想化的 **无重叠一对一（1-to-1）检索**。作者在正文第 3 节与图 1 中明确指出，真实大图建库面临两个物理约束：
1. **无重叠网格会导致边界截断（Boundary Severance）**：若对大图做无重叠切块，落在切缝边缘的查询目标在参考块内最多只保留一半场景，缺乏足够视觉证据与负样本区分；
2. **无缝覆盖必须引入滑窗重叠（50% Overlap）與半正样本（Semi-Positives）**：作者对 4 座城市（90,618 张航拍图、105,214 张街景查询）采用 50% 滑窗重叠采样，使得任意查询点同时被 **4 张航拍切块**覆盖——距中心最近的 1 张定义为 **Positive**（$\mathrm{IoU} > 0.39$，典型值 $0.62$），其余 3 张偏心覆盖块定义为 **Semi-Positive**（$\mathrm{IoU} \in [0.14, 0.39]$）。

### 同一个模型在“无重叠 vs 重叠滑窗”下的断崖对比（原文实证）
- 在无重叠一对一基准 `CVUSA` 上，主流方法 `SAFA` 的 `Top-1 (R@1)` 高达 **~90%**；
- 迁移到 50% 滑窗重叠的 `VIGOR` 上，同一 `SAFA` 的严格 `R@1` 直接跌至同城 **`33.9%`**、跨城 **`8.2%`**（表 3）。

---

## 二、核心方法与评测协议

### 1. 双指标评测协议：严格 `R@1` + 重叠覆盖命中率 `Hit Rate`
除严格一对一 `Top-k` 召回率外，作者定义了 **Hit Rate**：只要 Top-1 检索到的参考切块在空间上覆盖了查询目标（无论命中中心 Positive 还是周围 Semi-Positive），即计为一次有效命中（对应我们蜂巢项目中的 `R1_overlap_aware`）。

### 2. IoU 比例半正样本约束损失（公式 2）
原文表 4 证明：若直接把重叠的半正样本标为正例（`Positive`），同城 `R@1` 会从基线 `38.0%` **暴跌至 `20.3%`**（跨城从 `9.2%` 跌至 `2.7%`），因为模型丧失了中心与边缘的区分能力。作者提出按空间交并比约束相似度比例：

$$
\mathcal{L}_{\mathrm{IoU}} = \left(\frac{S_{\mathrm{semi}}}{S_{\mathrm{pos}}} - \frac{\mathrm{IoU}_{\mathrm{semi}}}{\mathrm{IoU}_{\mathrm{pos}}}\right)^2
$$

使同城严格 `R@1` 提升至 **`41.1%`**（`Hit Rate = 44.8%`），跨城提升至 **`11.0%`**（`Hit Rate = 11.6%`）。

---

## 三、在细粒度蜂巢切片图文检索中的引用切入点

1. **支撑滑窗重叠切图的必要性**：引用 VIGOR 图 1 的无缝覆盖论证，解释为何蜂巢大图不能用 `stride=224` 无重叠硬切（防止单间 `60~90px` 巢房被切缝腰斩）。
2. **支撑双轨评测指标**：引用 VIGOR 的 `Top-1 + Hit Rate` 双指标设计，解释为何在重叠滑窗候选库上应同时汇报严格 `1-to-1 R@1` 与 `Overlap-Aware R@1`。
3. **支撑二阶段严守唯一正例**：引用 VIGOR 表 4（把半正例当正例导致 `R@1` 暴跌近半），佐证为何精排阶段不能将偏移邻居混淆为主正例。

---

## 四、BibTeX 引用

```bibtex
@inproceedings{zhu2021vigor,
  title={VIGOR: Cross-View Image Geo-Localization beyond One-to-One Retrieval},
  author={Zhu, Sijie and Yang, Taojiannan and Chen, Chen},
  booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  pages={3640--3649},
  year={2021}
}
```
