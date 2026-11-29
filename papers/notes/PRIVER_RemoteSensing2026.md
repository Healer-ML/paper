# PRIVER (Remote Sensing 2026) 精读笔记与论文引用卡片

- **标题**：*PRIVER: Prompt-Stable Reciprocal Inter-Scale Visual Evidence Reranking for High-Resolution Remote-Sensing Imagery*
- **作者**：Zhengwei Shen, Jianwei Yin, Xiaoyu Zhang, Yongheng Shang（浙江大学）
- **发表期刊**：***Remote Sensing*, 2026**, 18(20), 3476
- **链接**：[DOI: 10.3390/rs18203476](https://doi.org/10.3390/rs18203476) · [期刊页面](https://www.mdpi.com/2072-4292/18/20/3476)

---

## 一、核心协议：与蜂巢项目完全一致的“25% 重叠滑窗 + 零重叠对照”

针对高分辨率遥感大图（DOTA-v1.5 与 SODA-A 小目标密集数据集）无法直接全局喂入视觉语言模型的问题，作者建立了标准的局部滑窗切片证据检索协议：

1. **25% 重叠率滑窗切块（Section 3.7.1）**：
   - 将原图切分为 `512×512`（步长 `384px`）与 `1024×1024`（步长 `768px`）窗口，**重叠率严格设为 25%**（与我们蜂巢切片 `224×224` 窗口、步长 `168px`、重叠 `56px = 25%` 完全一致），并过滤有效面积占比 `< 0.25` 的边缘残片；
   - 按原始大图（Source-image level）严格隔离开发集与测试集，杜绝跨切片同源泄露。
2. **固定子集上的“25% 重叠 vs 名义零重叠（Nominal Zero Overlap）”对照与 NMS 消融**：
   - 在每个数据集的 64 张哈希固定源图像子集上，专门保持查询不变，对比 **25% 重叠滑窗**与**零重叠网格（nominal zero overlap）**，并在候选池上评测不同 IoU 阈值 `{0.1, 0.3, 0.5, 0.7}` 的贪心 NMS 去重抑制。
3. **互惠跨尺度图重排与去重评测**：
   - 使用 **IoM（Intersection over Minimum area）** 构建互惠邻域支持图并做对称度归一化（防止高密度重叠中心块霸榜）；
   - 同时汇报 `Hit@1/5/10`、`Precision@10`（DOTA-v1.5 从 `0.567` 提升至 `0.625`，SODA-A 从 `0.414` 提升至 `0.502`）、`nDCG@10`（`0.647 → 0.730`）以及去重后的独立目标覆盖率 `Object Recall@10`（`0.773 → 0.873`）。

---

## 二、BibTeX 引用

```bibtex
@article{shen2026priver,
  title={PRIVER: Prompt-Stable Reciprocal Inter-Scale Visual Evidence Reranking for High-Resolution Remote-Sensing Imagery},
  author={Shen, Zhengwei and Yin, Jianwei and Zhang, Xiaoyu and Shang, Yongheng},
  journal={Remote Sensing},
  volume={18},
  number={20},
  pages={3476},
  year={2026},
  doi={10.3390/rs18203476}
}
```
