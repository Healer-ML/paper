# 多模态情感分析 · 2026

[返回论文库](../README.md#msa) · [12 月预印本](#dec) · [正式发表](#published) · [ICLR 专题](#iclr) · [检索增补](#retrieval) · [作者与全文](#sources)

更新于 2026-12-18。精选 12 篇多模态情感分析（MSA）论文和 5 篇相关的 ICLR 2026 主会论文。文末另列 10 篇跨模态检索增补，单独计数。

**同一句“真不错”，怎样判断是真心称赞还是反讽？** 如果尾音拉长、说话人同时翻白眼，关键是定位这些动作和语气发生的时刻，再判断它们是否改变了文字含义。IERA 处理时序和语境，UAER 判断加入声画后是否更有用，HCG-MoE 分解不同模态组合对预测的贡献。若画面缺失，DEAR 进一步检查重建出的线索是否值得信任。

<a id="dec"></a>
## 1. 12 月预印本 · 4 篇

按 arXiv 首次提交日倒序排列。日期均为 2026 年。

| 论文 | 解决的问题与方法 | 来源 | 资源 |
|---|---|---|---|
| [HCG-MoE: A Harsanyi Coalition Game Framework for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.29280) | HCG-MoE 将文本、声音和画面视作三个参与者，用 Möbius 反演分解单模态、两两交互和三方交互的贡献，校准时保留贡献的正负号。 | arXiv 12-17 | — |
| [Utility-Aware Adaptive Expert Routing for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.20910) | UAER 用 MPE 估计不确定性，UAR 比较各模态组合对当前样本的效用，PFC 将偏好校准为融合权重。可检验低置信度线索是否仍有补充价值。 | arXiv 12-13 | [仓库](https://github.com/And-Ocean/UAER) |
| [Interactive Evidence Resolution for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.09731) | IERA 先在多个时间尺度编码语调和动作，再用语言上下文解释非语言线索，最后保留文本并选择性引入声画证据，区分同一笑容在不同语境中的含义。 | arXiv 12-06 | — |
| [SMCF: Brain-Inspired Spiking Multi-Compartment Fusion for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.08880) | SMCF 把三种信号送入不同的脉冲神经元隔室，减少强文本信号对细微语调和表情的压制。轻量 GRU 保留连续状态，支持强度回归。 | arXiv 12-05 | — |

### 实验结果怎么读

- **UAER** 在 CMU-MOSI、CMU-MOSEI 和 CH-SIMS 上报告的 MAE 依次为 0.6817、0.5079、0.3503。MAE 越低越好，跨数据集的量表和样本分布不同，应在同一数据集内比较。
- **SMCF** 在 CMU-MOSI 上报告 Acc-7 为 50.45%，五个随机种子的均值为 49.48%。在 CH-SIMS 上，Acc-5 分别为 49.55% 和 47.48%。这两项任务的类别数不同，复现实验时还应区分单项报告值与五次均值。
- **IERA** 报告相对论文所选基线，MOSI 和 MOSEI 的 MAE 分别下降 6.5% 和 4.4%。这是相对降幅，不能当成绝对 MAE 使用。

以上数值来自对应论文摘要，未经独立复现。

<a id="published"></a>
## 2. ACL 与 EMNLP 2026 · 8 篇

### 缺失模态、重建可靠性与局部去噪

| 论文 | 解决的问题与方法 | 来源 | 资源 |
|---|---|---|---|
| [HyDRA: Hyperbolic Damage-aware Recovery and Adaptation for Robust Multimodal Sentiment Analysis with Incomplete Data](https://aclanthology.org/2026.emnlp-main.2492/) | HyDRA 按情感信息受损程度在庞加莱球中定位样本，借助文本引导恢复，再调整校正幅度。相同缺失率下，漏掉否定词与漏掉停顿的影响可能不同。 | EMNLP 2026 | — |
| [Robust Multimodal Sentiment Analysis with Incomplete Modalities via Semantic-aware Completeness based Reconstruction](https://aclanthology.org/2026.findings-emnlp.17/) | 先估计剩余输入保留了多少情感语义，再用完整度指导重建。联合训练完整度估计和情感预测，避免仅按缺失帧数分配恢复强度。 | Findings of EMNLP 2026 | — |
| [DEAR: Distributional Error-Aware Reliability for Robust Multimodal Sentiment Analysis with Missing Modalities](https://aclanthology.org/2026.findings-acl.1517/) | DEAR 用 HDCR 约束重建特征的分布，再用 SURE 评估恢复质量，降低失真特征对最终判断的影响。 | Findings of ACL 2026 | — |
| [QA-MoE: Towards a Continuous Reliability Spectrum with Quality-Aware Mixture of Experts for Robust Multimodal Sentiment Analysis](https://aclanthology.org/2026.acl-long.1461/) | QA-MoE 把完全缺失与不同程度的质量下降放在连续尺度上，用自监督估计的偶然不确定性指导专家选择。 | ACL 2026 | — |
| [MoLAN: A Unified Modality-Aware Noise Dynamic Editing Framework for Multimodal Sentiment Analysis](https://aclanthology.org/2026.findings-acl.1225/) | MoLAN 将每种模态切分成特征块，依据噪声和语义信息分别调节去噪强度，避免整段降噪抹掉局部情感线索。 | Findings of ACL 2026 | — |

**实验建议**　固定缺失比例，分别遮挡情感关键词所在片段和随机片段。按遮挡位置报告 MAE 与相关系数，再比较原始缺失输入、直接重建和可靠性加权重建。这样可以检验性能提升是否来自恢复关键证据。

### 证据选择、图文冲突与半监督学习

| 论文 | 解决的问题与方法 | 来源 | 资源 |
|---|---|---|---|
| [Fast Retrieval and Slow Reasoning for Explainable Multimodal Sentiment Analysis](https://aclanthology.org/2026.findings-acl.1519/) | FRSR 的快速路径用上下文卷积和辅助监督筛选 Top-K 线索，慢速路径对入选证据做跨模态推理。可以单独检查证据是否选对。 | Findings of ACL 2026 | — |
| [Beyond Correlation-Driven Fusion: Sample-Adaptive Causal Evidence Learning for Multimodal Sentiment Analysis](https://aclanthology.org/2026.findings-emnlp.2319/) | CCF-SACE 在图像条件下选文本证据，反向再选视觉证据，用协方差刻画一致与冲突，减少背景共现对情感判断的干扰。 | Findings of EMNLP 2026 | — |
| [Beyond Static Alignment: Adaptive Arbitration for Semantic Incongruence in Semi-Supervised Multimodal Sentiment Analysis](https://aclanthology.org/2026.acl-long.1904/) | A2SI 用可靠文本引导视觉表示对齐，再按多视角证据置信度校准伪标签，降低半监督训练中图文冲突造成的错误累积。 | ACL 2026 | — |

FRSR 最接近检索中的“召回后重排”。它选取的是当前样本内部的线索。做消融时，可固定推理模块，比较随机选择、Top-K 和全部线索。对于图文冲突样本，应另行检查反讽，避免把有效冲突一律当作错误配对。

<a id="iclr"></a>
## 3. ICLR 2026 主会 · 5 篇

以下论文均有 [ICLR 正式论文集](https://proceedings.iclr.cc/paper_files/paper/2026) 条目。它们关注情绪类别、诱因、解释或视觉判断。若研究目标是 MOSI 情感强度回归，可借用证据核查方式，不能把情绪问答得分并入回归排名。

### 视听证据与推理训练

| 论文 | 解决的问题与方法 | 来源 | 资源 |
|---|---|---|---|
| [AVERE: Improving Audiovisual Emotion Reasoning with Preference Optimization](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1787533e171dcc8549cc2eb5a4840eec-Abstract-Conference.html) | AVERE 用 EmoReAlM 检查声画线索、情绪关联和模态一致性。AVEm-DPO 通过偏好对和正则项减少仅凭文本猜测语气或表情的现象。 | ICLR 2026 | — |
| [Unveiling the Cognitive Compass: Theory-of-Mind–Guided Multimodal Emotion Reasoning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/89ab43b626b480347dbaccda7be8aedb-Abstract-Conference.html) | HitEmotion 考查人物心理状态与情绪的关系。TMPO 把中间心理状态用作过程监督，可检查模型是否从情境推导出合理动机。 | ICLR 2026 | — |

### 评测与错误诊断

| 论文 | 解决的问题与方法 | 来源 | 资源 |
|---|---|---|---|
| [MME-Emotion: A Holistic Evaluation Benchmark for Emotional Intelligence in Multimodal Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/50d277e84b2bcbaadcd84548a87e8cc4-Abstract-Conference.html) | MME-Emotion 在超过 6,000 个视频片段上设计八类任务，分别评估情绪识别和原因推理，区分标签正确与解释可信。 | ICLR 2026 | — |
| [EmotionHallucer: Evaluating Emotion Hallucinations in Multimodal Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a80546907c520409ce3c0e226c1f7e5f-Abstract-Conference.html) | EmotionHallucer 区分情绪感知错误和心理知识错误，并用 PEP-MEK 改进幻觉检测。适合检查解释中是否虚构了表情或动作。 | ICLR 2026 | — |
| [Customizing Visual Emotion Evaluation for MLLMs: An Open-vocabulary, Multifaceted, and Scalable Approach](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9bf12308ece130daa083fb21f7faf1b6-Abstract-Conference.html) | MVEI 使用 Emotion Statement Judgment 判断情绪陈述是否合理，允许多种合理表述，检验视觉语境和观察者主观性对判断的影响。 | ICLR 2026 | [项目](https://github.com/wdqqdw/MVEI) |

**如何组合评测**　先按原任务报告 MAE、相关系数或分类 F1，并记录二分类是否排除中性样本。再抽取预测正确但解释可疑的样本，分别检查画面是否出现所述动作、音频是否支持所述语调、情境是否支持所述动机。将三类错误分开统计，避免一个正确标签掩盖错误推理。

<a id="retrieval"></a>
## 附录 A · 跨模态检索新增 10 篇

已同步到[年度目录](../README.md#year-2026)。2026 年检索条目由 94 篇增至 104 篇。以下六篇按 arXiv 公开年份纳入。TIPS 作者注明获 AAAI 2027 接收，按此处口径保留 2026 预印本记录。

### 遥感、文本行人与一般图文检索（各 2 篇）

| 论文 | 解决的问题与方法 | 来源 | 资源 |
|---|---|---|---|
| [HierGeo: Place-Aware Image-Text Retrieval for Earth Observation](https://arxiv.org/abs/2612.29418) | HierGeo 先约束国家或城市，再按语义排序。可避免将地物相似但地点不符的图像排在前面。 | arXiv 2612.29418 | [项目](https://mbzuai-oryx.github.io/HierGeo/) |
| [Efficient Remote Sensing Image-Text Retrieval via Interaction-Free Recall and Text-Guided Reranking](https://arxiv.org/abs/2610.36756) | FTF 先用预计算的多粒度特征召回，再用无参数 BTIB 按文本重排候选，减少全库细粒度交互开销。 | arXiv 2610.36756 | — |
| [Fully Automated Text-Image Synthesis for Robust Text-Based Person Retrieval](https://arxiv.org/abs/2612.12379) | TIPS 用 SPG 生成初始人物，IDPG 保持身份，再用多模态模型筛选合成图文对，补充低资源场景中的训练样本。 | arXiv 2612.12379 | — |
| [STaG: Human-Annotation-Free Unsupervised Domain Adaptation for Text-Based Person Retrieval](https://arxiv.org/abs/2611.18172) | STaG 用 SATA 分离机器描述风格和身份语义，再以 HGMA 对齐跨域邻域，适用于目标域只有无标注图像的场景。 | arXiv 2611.18172 | — |
| [Accuracy Is Not a Threshold: Image-Text Matching Decisions on Retrieved Pairs](https://arxiv.org/abs/2612.20600) | 对比匹配分数重排与硬阈值过滤。两种匹配头的分类准确率相近，在人工复核的候选集上却产生相反的首位命中变化。 | arXiv 2612.20600 | — |
| [Rebalance to Retrieve: Closed-Loop Semantic Supplementation for Image-Text Matching](https://arxiv.org/abs/2612.04324) | CLoSS 用 Coverage-Balance Estimator 测量图文覆盖差异，选择性补充信息不足的一侧，降低描述粒度差异对相似度的影响。 | arXiv 2612.04324 | — |

### ICLR 2026 主会 · 检索与表示学习

| 论文 | 解决的问题与方法 | 来源 | 资源 |
|---|---|---|---|
| [Think Then Embed: Generative Context Improves Multimodal Embedding](https://proceedings.iclr.cc/paper_files/paper/2026/hash/057405fd73dd7ba7f32a7cb34fb7c7f5-Abstract-Conference.html) | TTE 先生成复杂查询的推理上下文，再由编码器据此生成向量，帮助处理需要组合多个条件的检索指令。 | ICLR 2026 | — |
| [Seeing Through Words: Controlling Visual Retrieval Quality with Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/243697ace81f57daef8737ff2c5cffd3-Abstract-Conference.html) | QCQC 用语言模型补充短查询中缺少的视觉细节，并显式表达图像质量偏好，减少同一句话对应多个视觉意图的歧义。 | ICLR 2026 | [仓库](https://github.com/Jianglin954/QCQC) |
| [Beyond Text-Only: Towards Multimodal Table Retrieval in Open-World](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7422317f84e8c83e4c1ad2ff87e1e88e-Abstract-Conference.html) | TaR-ViR 直接检索表格图像，保留表头层级和单元格布局，避免线性化文本破坏结构。 | ICLR 2026 | [数据](https://github.com/Trustworthy-Information-Access/Tab-ViR) |
| [OmniCVR: A Benchmark for Omni-Composed Video Retrieval with Vision, Audio, and Text](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b6c0e8e7cc029eed4253e3fda4ea958f-Abstract-Conference.html) | OmniCVR 区分视觉主导、音频主导和联合查询。AudioVLM2Vec 引入声音语义，区分画面相似但语音或环境声不同的视频。 | ICLR 2026 | — |

<a id="sources"></a>
## 附录 B · 作者与全文入口

2026-12-18 检索 arXiv、ACL Anthology 与 ICLR Proceedings。题名检索词包括 multimodal sentiment analysis、emotion、multimodal embedding、image-text retrieval、text-based person retrieval、remote sensing image-text retrieval。按题名、摘要和来源标识核对，已在年度目录出现的工作不重复增补。仅将正式论文集可查的 ICLR 工作标为主会。未核实的投稿不计入。

下表沿用正文顺序。作者按来源顺序列出。PDF 为来源页提供的入口，未下载核验。资源栏“—”表示本次未确认作者资源。未统一核验引用数，故不列数值。

| 论文 | 作者 | 标识与全文 |
|---|---|---|
| [HCG-MoE: A Harsanyi Coalition Game Framework for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.29280) | Zhe Li、Wei Liu、Yongyi Wan、Hao Yan、Yanpeng Sun、Wei Tang | arXiv 2612.29280 · [PDF](https://arxiv.org/pdf/2612.29280) |
| [Utility-Aware Adaptive Expert Routing for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.20910) | Haiyang He、Jianwei Zhang、Junfeng Wang、Wenchao Du | arXiv 2612.20910 · [PDF](https://arxiv.org/pdf/2612.20910) |
| [Interactive Evidence Resolution for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.09731) | Xiaohua Huang、Bingrui Lei、Xiuyan Shao、Xiaopeng Hong、Yuan Zong、Ling Zhou、Wenming Zheng | arXiv 2612.09731 · [PDF](https://arxiv.org/pdf/2612.09731) |
| [SMCF: Brain-Inspired Spiking Multi-Compartment Fusion for Multimodal Sentiment Analysis](https://arxiv.org/abs/2612.08880) | JinHe Lai、Huamin Wang、Hangchi Shen、Yong Wang | arXiv 2612.08880 · [PDF](https://arxiv.org/pdf/2612.08880) |
| [HyDRA: Hyperbolic Damage-aware Recovery and Adaptation for Robust Multimodal Sentiment Analysis with Incomplete Data](https://aclanthology.org/2026.emnlp-main.2492/) | Yun Luo、Zejiang He、Zhen Huang、Zhiliang Tian、Yanzhou Ma、Menglong Lu、Jingyuan Huang、Shanshan Liu、Faying Wu、Dongsheng Li | 10.18653/2026.emnlp-main.2492 · [PDF](https://aclanthology.org/2026.emnlp-main.2492.pdf) |
| [Robust Multimodal Sentiment Analysis with Incomplete Modalities via Semantic-aware Completeness based Reconstruction](https://aclanthology.org/2026.findings-emnlp.17/) | Han-Jun Choi、Byunggill Joe、Saim Shin、Jin Yea Jang | 10.18653/2026.findings-emnlp.17 · [PDF](https://aclanthology.org/2026.findings-emnlp.17.pdf) |
| [DEAR: Distributional Error-Aware Reliability for Robust Multimodal Sentiment Analysis with Missing Modalities](https://aclanthology.org/2026.findings-acl.1517/) | Shihao Zou、Wei Wei、Yongshuo Zhang | 10.18653/v1/2026.findings-acl.1517 · [PDF](https://aclanthology.org/2026.findings-acl.1517.pdf) |
| [QA-MoE: Towards a Continuous Reliability Spectrum with Quality-Aware Mixture of Experts for Robust Multimodal Sentiment Analysis](https://aclanthology.org/2026.acl-long.1461/) | Yitong Zhu、Yuxuan Jiang、Guanxuan Jiang、Bojing Hou、Peng Yuan Zhou、Ge Lin、Yuyang Wang | 10.18653/v1/2026.acl-long.1461 · [PDF](https://aclanthology.org/2026.acl-long.1461.pdf) |
| [MoLAN: A Unified Modality-Aware Noise Dynamic Editing Framework for Multimodal Sentiment Analysis](https://aclanthology.org/2026.findings-acl.1225/) | Xingle Xu、Yongkang Liu、Dexian Cai、Shi Feng、Xiaocui Yang、Daling Wang、Yifei Zhang | 10.18653/v1/2026.findings-acl.1225 · [PDF](https://aclanthology.org/2026.findings-acl.1225.pdf) |
| [Fast Retrieval and Slow Reasoning for Explainable Multimodal Sentiment Analysis](https://aclanthology.org/2026.findings-acl.1519/) | Aoqiang Zhu、Min Hu、Yan Xing | 10.18653/v1/2026.findings-acl.1519 · [PDF](https://aclanthology.org/2026.findings-acl.1519.pdf) |
| [Beyond Correlation-Driven Fusion: Sample-Adaptive Causal Evidence Learning for Multimodal Sentiment Analysis](https://aclanthology.org/2026.findings-emnlp.2319/) | Gaifang Luo、Hao Zhang、Yanan Liu、Haomin Tan、Guochuan Wu、Dan Xu | 10.18653/2026.findings-emnlp.2319 · [PDF](https://aclanthology.org/2026.findings-emnlp.2319.pdf) |
| [Beyond Static Alignment: Adaptive Arbitration for Semantic Incongruence in Semi-Supervised Multimodal Sentiment Analysis](https://aclanthology.org/2026.acl-long.1904/) | Huicong Li、Xiangbo Ji、Wei Wu | 10.18653/v1/2026.acl-long.1904 · [PDF](https://aclanthology.org/2026.acl-long.1904.pdf) |
| [AVERE: Improving Audiovisual Emotion Reasoning with Preference Optimization](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1787533e171dcc8549cc2eb5a4840eec-Abstract-Conference.html) | Ashutosh Chaubey、Jiacheng Pang、Maksim Siniukov、Mohammad Soleymani | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1787533e171dcc8549cc2eb5a4840eec-Paper-Conference.pdf) |
| [Unveiling the Cognitive Compass: Theory-of-Mind–Guided Multimodal Emotion Reasoning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/89ab43b626b480347dbaccda7be8aedb-Abstract-Conference.html) | Meng Luo、Bobo Li、Shanqing Xu、Shize Zhang、Qiuchan Chen、Menglu Han、Wenhao Chen、Yanxiang Huang、Hao (Scofield) Fei、Mong-Li Lee、Wynne Hsu | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/89ab43b626b480347dbaccda7be8aedb-Paper-Conference.pdf) |
| [MME-Emotion: A Holistic Evaluation Benchmark for Emotional Intelligence in Multimodal Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/50d277e84b2bcbaadcd84548a87e8cc4-Abstract-Conference.html) | Fan Zhang、Zebang Cheng、Chong Deng、Haoxuan Li、Zheng Lian、Qian Chen、Huadai Liu、Wen Wang、YiFan Zhang、Renrui Zhang、Ziyu Guo、Zhihong Zhu、Hao Wu、Haixin Wang、Yefeng Zheng、Xiaojiang Peng、Xian Wu、Kun Wang、Xiangang Li、Jieping Ye、Pheng-Ann Heng | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/50d277e84b2bcbaadcd84548a87e8cc4-Paper-Conference.pdf) |
| [EmotionHallucer: Evaluating Emotion Hallucinations in Multimodal Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a80546907c520409ce3c0e226c1f7e5f-Abstract-Conference.html) | Bohao Xing、Xin Liu、Guoying Zhao、Chengyu Liu、Xiaolan Fu、Heikki Kälviäinen | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/a80546907c520409ce3c0e226c1f7e5f-Paper-Conference.pdf) |
| [Customizing Visual Emotion Evaluation for MLLMs: An Open-vocabulary, Multifaceted, and Scalable Approach](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9bf12308ece130daa083fb21f7faf1b6-Abstract-Conference.html) | Daiqing Wu、Dongbao Yang、Sicheng Zhao、Can Ma、Yu ZHOU | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/9bf12308ece130daa083fb21f7faf1b6-Paper-Conference.pdf) |
| [HierGeo: Place-Aware Image-Text Retrieval for Earth Observation](https://arxiv.org/abs/2612.29418) | Shubham Patle、Muhammad Zaigham Zaheer、Salman Khan | arXiv 2612.29418 · [PDF](https://arxiv.org/pdf/2612.29418) |
| [Efficient Remote Sensing Image-Text Retrieval via Interaction-Free Recall and Text-Guided Reranking](https://arxiv.org/abs/2610.36756) | Xi Chen、Xu Chen、Xiamgyang Jia、Wei Wang、Xu Zhang、Zhenyuan Shun | arXiv 2610.36756 · [PDF](https://arxiv.org/pdf/2610.36756) |
| [Fully Automated Text-Image Synthesis for Robust Text-Based Person Retrieval](https://arxiv.org/abs/2612.12379) | Delong Liu、Haiwen Li、Zhaohui Hou、Weishu Chen、Fei Su、Zhicheng Zhao | arXiv 2612.12379 · [PDF](https://arxiv.org/pdf/2612.12379) |
| [STaG: Human-Annotation-Free Unsupervised Domain Adaptation for Text-Based Person Retrieval](https://arxiv.org/abs/2611.18172) | Ji Yucheng、Bai Yang、Li Yang、Zhou Xinyu、Cao Min | arXiv 2611.18172 · [PDF](https://arxiv.org/pdf/2611.18172) |
| [Accuracy Is Not a Threshold: Image-Text Matching Decisions on Retrieved Pairs](https://arxiv.org/abs/2612.20600) | Ivana Beňová、Michal Gregor、Jaroslav Kopčan、Marián Šimko | arXiv 2612.20600 · [PDF](https://arxiv.org/pdf/2612.20600) |
| [Rebalance to Retrieve: Closed-Loop Semantic Supplementation for Image-Text Matching](https://arxiv.org/abs/2612.04324) | Guangyuan Dong、Xuanbo Su、Yufei Luo、Haodong Jing、Jiaye Lin、Yuchao Hou、Rongchao Zhang、Jiaxin Liu、Jiayu Fang、Yangchen Zeng、Xiaojian Lin、Shuang Chen、Zhen Tian、Jiachen Luo | arXiv 2612.04324 · [PDF](https://arxiv.org/pdf/2612.04324) |
| [Think Then Embed: Generative Context Improves Multimodal Embedding](https://proceedings.iclr.cc/paper_files/paper/2026/hash/057405fd73dd7ba7f32a7cb34fb7c7f5-Abstract-Conference.html) | Xuanming Cui、Jianpeng Cheng、Hong-You Chen、Satya Narayan Shukla、Abhijeet Awasthi、Xichen Pan、Chaitanya Ahuja、Shlok Mishra、Taipeng Tian、Qi Guo、Ser-Nam Lim、Aashu Singh、Xiangjun Fan | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/057405fd73dd7ba7f32a7cb34fb7c7f5-Paper-Conference.pdf) |
| [Seeing Through Words: Controlling Visual Retrieval Quality with Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/243697ace81f57daef8737ff2c5cffd3-Abstract-Conference.html) | Jianglin Lu、Simon Jenni、Kushal Kafle、Jing Shi、Handong Zhao、Yun Fu | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/243697ace81f57daef8737ff2c5cffd3-Paper-Conference.pdf) |
| [Beyond Text-Only: Towards Multimodal Table Retrieval in Open-World](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7422317f84e8c83e4c1ad2ff87e1e88e-Abstract-Conference.html) | Da Li、Keping Bi、Jiafeng Guo、Wei Yuan、Fan Yang、Tingting Gao、Xueqi  Cheng | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/7422317f84e8c83e4c1ad2ff87e1e88e-Paper-Conference.pdf) |
| [OmniCVR: A Benchmark for Omni-Composed Video Retrieval with Vision, Audio, and Text](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b6c0e8e7cc029eed4253e3fda4ea958f-Abstract-Conference.html) | Junyang Ji、Shengjun Zhang、Da Li、Yuxiao Luo、Yan Wang、Di Xu、Biao Yang、Wei Yuan、Fan Yang、Zhihai He、Wenming Yang | ICLR 2026 · [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/b6c0e8e7cc029eed4253e3fda4ea958f-Paper-Conference.pdf) |
