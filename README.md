# Awesome Training-Free Inference

面向基础模型的推理加速与推理引导（steering）论文目录。覆盖 VLA、WAM、MLLM、VGGT / 3D、视频生成、图像生成、LLM 与视觉分割。

[免训练方法](https://harbinzzy.github.io/Awesome-Training-Free-Inference/) · [需要训练的方法](https://harbinzzy.github.io/Awesome-Training-Free-Inference/training.html) · [指标对照](https://harbinzzy.github.io/Awesome-Training-Free-Inference/benchmarks.html) · [综述与公开榜单](https://harbinzzy.github.io/Awesome-Training-Free-Inference/resources.html)

核对日期 2026-12-04。共 61 篇方法论文、62 个配置与 7 组同协议对照。

免训练配置可使用校准样本和额外前向。训练类配置包括蒸馏、微调、学习辅助网络和测试时参数优化。下表保留各方法的技术标签和出处，网站另提供中文方法摘要、训练条件及作者。

## 免训练

### VLA

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [Policy Contrastive Decoding](https://arxiv.org/abs/2505.13255) | 对比解码 | Steering | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009706) |
| [EfficientVLA](https://arxiv.org/abs/2506.10100) | 层与步数裁剪 · Token 剪枝与合并 · 缓存复用 | Acceleration | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/117949) |
| [PD-VLA](https://arxiv.org/abs/2503.02310) | 并行解码 | Acceleration | [IROS 2025](https://arxiv.org/abs/2503.02310) |
| [VLA Activation Steering](https://arxiv.org/abs/2509.00328) | 激活干预 | Steering | [CoRL 2025](https://proceedings.mlr.press/v305/haon25a.html) |
| [VLA-Cache](https://arxiv.org/abs/2502.02175) | 缓存复用 · 动态路由 | Acceleration | [NeurIPS 2025](https://doi.org/10.52202/085713-5484) |

### WAM

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [MARS](https://arxiv.org/abs/2610.17141) | 层与步数裁剪 · 缓存复用 · 动态路由 | Acceleration | [arXiv 2026](https://arxiv.org/abs/2610.17141) |
| [C³ache](https://arxiv.org/abs/2606.08962) | 缓存复用 | Acceleration | [arXiv 2026](https://arxiv.org/abs/2606.08962) |

### MLLM

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [PruneVid](https://aclanthology.org/2025.findings-acl.1024/) | Token 剪枝与合并 | Acceleration | [Findings of ACL 2025](https://aclanthology.org/2025.findings-acl.1024/) |
| [SparseVLM](https://arxiv.org/abs/2410.04417) | Token 剪枝与合并 · 动态路由 | Acceleration | [ICML 2025](https://proceedings.mlr.press/v267/zhang25s.html) |
| [FastV](https://arxiv.org/abs/2403.06764) | Token 剪枝与合并 | Acceleration | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10478_ECCV_2024_paper.php) |
| [ASCD](https://arxiv.org/abs/2506.14766) | 对比解码 · 注意力干预 | Steering | [AAAI 2026](https://arxiv.org/abs/2506.14766) |
| [VCD](https://arxiv.org/abs/2311.16922) | 对比解码 | Steering | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Leng_Mitigating_Object_Hallucinations_in_Large_Vision-Language_Models_through_Visual_Contrastive_CVPR_2024_paper.html) |
| [SPIN](https://aclanthology.org/2025.emnlp-main.631/) | 注意力干预 | Steering | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.631/) |
| [OPERA](https://arxiv.org/abs/2311.17911) | 注意力干预 · 解码搜索 | Steering | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Huang_OPERA_Alleviating_Hallucination_in_Multi-Modal_Large_Language_Models_via_Over-Trust_CVPR_2024_paper.html) |
| [Activation Steering Decoding](https://aclanthology.org/2025.acl-long.634/) | 激活干预 · 对比解码 | Steering | [ACL 2025](https://aclanthology.org/2025.acl-long.634/) |

### VGGT / 3D

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [FastVGGT](https://arxiv.org/abs/2509.02560) | Token 剪枝与合并 | Acceleration | [ICLR 2026](https://github.com/mystorm16/FastVGGT) |
| [HTTM](https://arxiv.org/abs/2511.21317) | Token 剪枝与合并 | Acceleration | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_HTTM_Head-wise_Temporal_Token_Merging_for_Faster_VGGT_CVPR_2026_paper.html) |
| [LiteVGGT](https://arxiv.org/abs/2512.04939) | Token 剪枝与合并 · 缓存复用 | Acceleration | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Shu_LiteVGGT_Boosting_Vanilla_VGGT_via_Geometry-aware_Cached_Token_Merging_CVPR_2026_paper.html) |
| [RegimeVGGT](https://arxiv.org/abs/2606.18439) | Token 剪枝与合并 · 高效注意力 | Acceleration | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155954) |
| [Spark3R](https://arxiv.org/abs/2605.06270) | Token 剪枝与合并 | Acceleration | [arXiv 2026](https://arxiv.org/abs/2605.06270) |
| [DiversityVP](https://arxiv.org/abs/2607.01885) | 检索与视图组织 | Acceleration | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5571) |
| [RetrieveVGGT](https://arxiv.org/abs/2605.09644) | 检索与视图组织 · 缓存复用 | Acceleration | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150300) |
| [RobustVGGT](https://arxiv.org/abs/2512.04012) | 检索与视图组织 | Steering | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Emergent_Outlier_View_Rejection_in_Visual_Geometry_Grounded_Transformers_CVPR_2026_paper.html) |
| [XStreamVGGT](https://arxiv.org/abs/2601.01204) | 缓存复用 · 量化 | Acceleration | [arXiv 2026](https://arxiv.org/abs/2601.01204) |
| [AVGGT](https://arxiv.org/abs/2512.02541) | 高效注意力 · 层与步数裁剪 | Acceleration | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_AVGGT_Rethinking_Global_Attention_for_Accelerating_VGGT_CVPR_2026_paper.html) |
| [Sparse-VGGT](https://arxiv.org/abs/2509.07120) | 高效注意力 | Acceleration | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Block-Sparse_Global_Attention_for_Efficient_Multi-View_Geometry_Transformers_CVPR_2026_paper.html) |

### 视频生成

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [FreeInit](https://arxiv.org/abs/2312.07537) | 噪声与采样引导 | Steering | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/423_ECCV_2024_paper.php) |
| [FreeNoise](https://arxiv.org/abs/2310.15169) | 噪声与采样引导 | Steering | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/15ce8e7afe5ee95bad56e3b9be28d3d1-Abstract-Conference.html) |
| [FasterCache](https://arxiv.org/abs/2410.19355) | 缓存复用 | Acceleration | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/518046d86bbc41a0707727c38301ad8e-Abstract-Conference.html) |
| [TeaCache](https://arxiv.org/abs/2411.19108) | 缓存复用 | Acceleration | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Timestep_Embedding_Tells_Its_Time_to_Cache_for_Video_Diffusion_CVPR_2025_paper.html) |

### 图像生成

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [DPM-Solver](https://arxiv.org/abs/2206.00927) | 数值求解与少步采样 | Acceleration | [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html) |
| [Attend-and-Excite](https://arxiv.org/abs/2301.13826) | 注意力干预 · 噪声与采样引导 | Steering | [SIGGRAPH 2023](https://arxiv.org/abs/2301.13826) |
| [SpeCa](https://arxiv.org/abs/2509.11628) | 缓存复用 · 推测验证 | Acceleration | [ACM MM 2025](https://arxiv.org/abs/2509.11628) |
| [DeepCache](https://arxiv.org/abs/2312.00858) | 缓存复用 | Acceleration | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_DeepCache_Accelerating_Diffusion_Models_for_Free_CVPR_2024_paper.html) |

### LLM

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [DoLa](https://arxiv.org/abs/2309.03883) | 对比解码 | Steering | [ICLR 2024](https://arxiv.org/abs/2309.03883) |
| [Draft & Verify](https://arxiv.org/abs/2309.08168) | 推测验证 · 层与步数裁剪 | Acceleration | [ACL 2024](https://aclanthology.org/2024.acl-long.607/) |
| [Lookahead Decoding](https://arxiv.org/abs/2402.02057) | 推测验证 · 并行解码 | Acceleration | [ICML 2024](https://proceedings.mlr.press/v235/fu24a.html) |
| [H₂O](https://arxiv.org/abs/2306.14048) | 缓存复用 | Acceleration | [NeurIPS 2023](https://doi.org/10.52202/075280-1506) |
| [AWQ](https://arxiv.org/abs/2306.00978) | 量化 | Acceleration | [MLSys 2024](https://arxiv.org/abs/2306.00978) |

### 视觉分割

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [PerSAM](https://arxiv.org/abs/2305.03048) | 条件控制 · 注意力干预 | Steering | [ICLR 2024](https://iclr.cc/virtual/2024/poster/19398) |

## 需要训练

### VLA

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [LightVLA](https://arxiv.org/abs/2509.12594) | Token 剪枝与合并 | Acceleration | [ICRA 2026](https://github.com/LiAutoAD/LightVLA) |
| [V-GPS](https://arxiv.org/abs/2410.13816) | 价值引导与重排 | Steering | [CoRL 2024](https://proceedings.mlr.press/v270/nakamoto25a.html) |
| [OpenVLA-OFT](https://arxiv.org/abs/2502.19645) | 并行解码 · 动作分块 | Acceleration | [RSS 2025](https://arxiv.org/abs/2502.19645) |
| [SARA-RT](https://arxiv.org/abs/2312.01990) | 高效注意力 | Acceleration | [ICRA 2024](https://doi.org/10.1109/icra57147.2024.10611597) |

### WAM

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [Cosmos Policy](https://arxiv.org/abs/2601.16163) | 价值引导与重排 · 条件控制 | Steering | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006732) |
| [Flash-WAM](https://arxiv.org/abs/2606.05254) | 蒸馏 · 层与步数裁剪 | Acceleration | [arXiv 2026](https://arxiv.org/abs/2606.05254) |
| [Efficient-WAM](https://arxiv.org/abs/2606.10040) | 高效架构 · 层与步数裁剪 | Acceleration | [arXiv 2026](https://arxiv.org/abs/2606.10040) |
| [Fast-WAM](https://arxiv.org/abs/2603.16666) | 高效架构 · 动作分块 | Acceleration | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149922) |

### MLLM

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [LLaVA-Mini](https://arxiv.org/abs/2501.03895) | Token 剪枝与合并 · 高效架构 | Acceleration | [ICLR 2025](https://arxiv.org/abs/2501.03895) |
| [TokenPacker](https://arxiv.org/abs/2407.02392) | Token 剪枝与合并 · 高效架构 | Acceleration | [IJCV 2025](https://doi.org/10.1007/s11263-025-02491-7) |

### VGGT / 3D

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [Co-Me](https://arxiv.org/abs/2511.14751) | Token 剪枝与合并 · 蒸馏 | Acceleration | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Co-Me_Confidence_Guided_Token_Merging_for_Visual_Geometric_Transformers_CVPR_2026_paper.html) |
| [Test3R](https://arxiv.org/abs/2506.13750) | 测试时优化 | Steering | [NeurIPS 2025](https://doi.org/10.52202/085713-3360) |
| [StreamVGGT](https://arxiv.org/abs/2507.11539) | 高效架构 · 缓存复用 · 蒸馏 | Acceleration | [arXiv 2025](https://arxiv.org/abs/2507.11539) |

### 视频生成

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [CausVid](https://arxiv.org/abs/2412.07772) | 蒸馏 · 高效架构 | Acceleration | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yin_From_Slow_Bidirectional_to_Fast_Autoregressive_Video_Diffusion_Models_CVPR_2025_paper.html) |
| [Self Forcing](https://arxiv.org/abs/2506.08009) | 蒸馏 · 高效架构 | Acceleration | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f4823f831af67a3ef15e41a85434422a-Abstract-Conference.html) |

### 图像生成

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [ControlNet](https://arxiv.org/abs/2302.05543) | 条件控制 | Steering | [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Zhang_Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models_ICCV_2023_paper.html) |
| [Consistency Models](https://arxiv.org/abs/2303.01469) | 蒸馏 · 数值求解与少步采样 | Acceleration | [ICML 2023](https://proceedings.mlr.press/v202/song23a.html) |

### LLM

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [LayerSkip](https://arxiv.org/abs/2404.16710) | 层与步数裁剪 · 推测验证 | Acceleration | [ACL 2024](https://aclanthology.org/2024.acl-long.681/) |
| [EAGLE](https://arxiv.org/abs/2401.15077) | 推测验证 | Acceleration | [ICML 2024](https://proceedings.mlr.press/v235/li24bt.html) |
| [Medusa](https://arxiv.org/abs/2401.10774) | 推测验证 · 并行解码 | Acceleration | [ICML 2024](https://proceedings.mlr.press/v235/cai24b.html) |

### 视觉分割

| 方法 | 技术 | 目标 | 出处 |
| --- | --- | --- | --- |
| [PerSAM-F](https://arxiv.org/abs/2305.03048) | 条件控制 · 测试时优化 | Steering | [ICLR 2024](https://iclr.cc/virtual/2024/poster/19398) |
| [EfficientSAM](https://arxiv.org/abs/2312.00863) | 蒸馏 · 高效架构 | Acceleration | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Xiong_EfficientSAM_Leveraged_Masked_Image_Pretraining_for_Efficient_Segment_Anything_CVPR_2024_paper.html) |

## 数据与维护

编辑 [论文数据](data/papers.json)、[指标数据](data/benchmarks.json) 或 [资源数据](data/resources.json)，运行 `python build.py` 生成网页及此目录。直接打开 `index.html` 即可离线浏览已收录数据。
