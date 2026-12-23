# Awesome Training-Free Inference

Acceleration and inference-time performance improvement for VLA, WAM, VGGT, multimodal language models, video generators, and language models.

[![Training-free papers](https://img.shields.io/badge/Papers-Training--free-146044?labelColor=3d454b)](https://harbinzzy.github.io/Awesome-Training-Free-Inference/) [![Training-required papers](https://img.shields.io/badge/Papers-Training--required-8d4b30?labelColor=3d454b)](https://harbinzzy.github.io/Awesome-Training-Free-Inference/training.html) [![Benchmark tables](https://img.shields.io/badge/Metrics-Benchmark_tables-465c77?labelColor=3d454b)](https://harbinzzy.github.io/Awesome-Training-Free-Inference/benchmarks.html)

## Training-free

<details>
<summary><strong>Performance improvement</strong></summary>

#### VLA

| Method | Technique | Publication |
| --- | --- | --- |
| [Action Token Steering](https://arxiv.org/abs/2606.15021) | Action decoding | [CoRL 2026](https://openreview.net/forum?id=3KzmpJQUpy) |
| [COAST](https://arxiv.org/abs/2605.17144) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2605.17144) |
| [Instruction Write-Back](https://arxiv.org/abs/2612.14234) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2612.14234) |
| [VLA Activation Steering](https://arxiv.org/abs/2509.00328) | Activation steering | [CoRL 2025](https://proceedings.mlr.press/v305/haon25a.html) |
| [DuAG](https://arxiv.org/abs/2612.03855) | Attention intervention | [arXiv 2026](https://arxiv.org/abs/2612.03855) |
| [Do What You Say](https://arxiv.org/abs/2510.16281) | Candidate verification | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696392) |
| [Embodied Veto](https://arxiv.org/abs/2612.12911) | Candidate verification | [arXiv 2026](https://arxiv.org/abs/2612.12911) |
| [Likelihood-Guided Action Sampling](https://arxiv.org/abs/2612.08129) | Candidate verification · Contrastive decoding | [arXiv 2026](https://arxiv.org/abs/2612.08129) |
| [MG-Select (masking)](https://arxiv.org/abs/2510.05681) | Candidate verification | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009251) |
| [Selected Diffusion Noise](https://arxiv.org/abs/2606.14084) | Candidate verification | [arXiv 2026](https://arxiv.org/abs/2606.14084) |
| [VLA-Pilot](https://arxiv.org/abs/2511.14178) | Candidate verification | [IEEE RA-L 2026](https://doi.org/10.1109/LRA.2026.3678455) |
| [Policy Contrastive Decoding](https://arxiv.org/abs/2505.13255) | Contrastive decoding | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009706) |
| [PreFlight](https://arxiv.org/abs/2612.12919) | Geometric action guidance | [arXiv 2026](https://arxiv.org/abs/2612.12919) |
| [ReGuide](https://arxiv.org/abs/2609.38616) | Geometric action guidance | [arXiv 2026](https://arxiv.org/abs/2609.38616) |
| [Infer–Diagnose–Refine](https://arxiv.org/abs/2607.25516) | Observation intervention | [arXiv 2026](https://arxiv.org/abs/2607.25516) |
| [BYOVLA](https://arxiv.org/abs/2410.01971) | Observation intervention | [ICRA 2025](https://arxiv.org/abs/2410.01971) |
| [Generative Policy Composition](https://arxiv.org/abs/2510.01068) | Policy composition | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009283) |
| [MIKU](https://arxiv.org/abs/2612.00519) | Retrieval-guided sampling | [arXiv 2026](https://arxiv.org/abs/2612.00519) |
| [RAGu](https://arxiv.org/abs/2611.10894) | Retrieval-guided sampling | [arXiv 2026](https://arxiv.org/abs/2611.10894) |
| [Residual Velocity Steering](https://arxiv.org/abs/2612.18383) | Retrieval-guided sampling | [arXiv 2026](https://arxiv.org/abs/2612.18383) |
| [Retrieve-then-Steer](https://arxiv.org/abs/2605.10094) | Retrieval-guided sampling | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154552) |
| [VLS](https://arxiv.org/abs/2602.03973) | Reward-guided sampling | [CoRL 2026](https://vision-language-steering.github.io/webpage/) |
| [Action Coherence Guidance](https://arxiv.org/abs/2510.22201) | Trajectory guidance | [ICRA 2026](https://arxiv.org/abs/2510.22201) |
| [Flow Control](https://arxiv.org/abs/2606.10180) | Trajectory guidance | [CoRL 2026](https://arxiv.org/abs/2606.10180) |
| [FreeBar](https://arxiv.org/abs/2610.14997) | Trajectory guidance · Asynchronous execution | [CoRL 2026](https://openreview.net/forum?id=uHhNEb0OSW) |
| [SAPS](https://arxiv.org/abs/2606.15568) | Trajectory guidance | [arXiv 2026](https://arxiv.org/abs/2606.15568) |

#### WAM

| Method | Technique | Publication |
| --- | --- | --- |
| [Causal-history recovery](https://arxiv.org/abs/2609.18016) | History intervention | [arXiv 2026](https://arxiv.org/abs/2609.18016) |
| [Future Consensus](https://arxiv.org/abs/2605.07514) | Rollout consensus | [arXiv 2026](https://arxiv.org/abs/2605.07514) |
| [Completion Aware Guidance](https://arxiv.org/abs/2610.01559) | Trajectory guidance | [arXiv 2026](https://arxiv.org/abs/2610.01559) |

#### VGGT / 3D

| Method | Technique | Publication |
| --- | --- | --- |
| [Keystone](https://arxiv.org/abs/2611.39121) | Bundle adjustment | [arXiv 2026](https://arxiv.org/abs/2611.39121) |
| [Stream4D](https://arxiv.org/abs/2610.31320) | Geometric refinement | [ACM MM 2026](https://arxiv.org/abs/2610.31320) |
| [Uncertainty-aware 4D geometry](https://arxiv.org/abs/2604.09366) | Geometric refinement | [arXiv 2026](https://arxiv.org/abs/2604.09366) |
| [PointVGGT](https://arxiv.org/abs/2610.11612) | Geometric registration | [arXiv 2026](https://arxiv.org/abs/2610.11612) |
| [VGGT-CD](https://arxiv.org/abs/2605.16859) | Geometric registration | [arXiv 2026](https://arxiv.org/abs/2605.16859) |
| [VGGT-360](https://arxiv.org/abs/2603.18943) | Geometry-guided attention | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yuan_VGGT-360_Geometry-Consistent_Zero-Shot_Panoramic_Depth_Estimation_CVPR_2026_paper.html) |
| [LoopVGGT](https://arxiv.org/abs/2611.38227) | Layer repetition | [arXiv 2026](https://arxiv.org/abs/2611.38227) |
| [VGGT-SLAM 2.0](https://arxiv.org/abs/2601.19887) | Loop-closure verification | [RSS 2026](https://roboticsconference.org/2026/program/papers/51/) |
| [Fixed-root scale anchoring](https://arxiv.org/abs/2611.06308) | Pose graph optimization | [arXiv 2026](https://arxiv.org/abs/2611.06308) |
| [VGGT-Motion](https://arxiv.org/abs/2602.05508) | Pose graph optimization | [ICML 2026](https://icml.cc/virtual/2026/poster/65079) |
| [VGGT-SLAM](https://arxiv.org/abs/2505.12549) | Pose graph optimization | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/119817) |
| [TTT3R](https://arxiv.org/abs/2509.26645) | Recurrent memory | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008709) |
| [RobustVGGT](https://arxiv.org/abs/2512.04012) | View partitioning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Emergent_Outlier_View_Rejection_in_Visual_Geometry_Grounded_Transformers_CVPR_2026_paper.html) |

#### MLLM

| Method | Technique | Publication |
| --- | --- | --- |
| [InVEST](https://arxiv.org/abs/2612.20913) | Activation steering | [AAAI 2027](https://arxiv.org/abs/2612.20913) |
| [AIMS](https://arxiv.org/abs/2610.11907) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2610.11907) |
| [DARES](https://arxiv.org/abs/2611.38994) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2611.38994) |
| [Denoising Residuals](https://arxiv.org/abs/2612.11920) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2612.11920) |
| [FADE](https://arxiv.org/abs/2606.29431) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2606.29431) |
| [FoRSE](https://arxiv.org/abs/2612.32055) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2612.32055) |
| [GGSS](https://arxiv.org/abs/2608.25375) | Activation steering | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.259/) |
| [IRI](https://arxiv.org/abs/2511.05923) | Activation steering | [AAAI 2026](https://arxiv.org/abs/2511.05923) |
| [MLLMEraser](https://arxiv.org/abs/2510.04217) | Activation steering | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155572) |
| [Textual steering vectors (mean shift)](https://arxiv.org/abs/2505.14071) | Activation steering | [ACL 2026](https://aclanthology.org/2026.acl-long.1861/) |
| [Activation Steering Decoding](https://aclanthology.org/2025.acl-long.634/) | Activation steering · Contrastive decoding | [ACL 2025](https://aclanthology.org/2025.acl-long.634/) |
| [MemVR](https://proceedings.mlr.press/v267/zou25e.html) | Activation steering | [ICML 2025](https://proceedings.mlr.press/v267/zou25e.html) |
| [ONLY](https://openaccess.thecvf.com/content/ICCV2025/html/Wan_ONLY_One-Layer_Intervention_Sufficiently_Mitigates_Hallucinations_in_Large_Vision-Language_Models_ICCV_2025_paper.html) | Activation steering | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wan_ONLY_One-Layer_Intervention_Sufficiently_Mitigates_Hallucinations_in_Large_Vision-Language_Models_ICCV_2025_paper.html) |
| [VISTA](https://proceedings.mlr.press/v267/li25ca.html) | Activation steering | [ICML 2025](https://proceedings.mlr.press/v267/li25ca.html) |
| [Visual and Textual Intervention](https://arxiv.org/abs/2410.15778) | Activation steering | [ICLR 2025](https://openreview.net/forum?id=LBl7Hez0fF) |
| [TTAug](https://arxiv.org/abs/2510.03574) | Adaptive self-consistency | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007164) |
| [CAST](https://arxiv.org/abs/2605.04641) | Attention intervention | [arXiv 2026](https://arxiv.org/abs/2605.04641) |
| [CausalLens](https://openaccess.thecvf.com/content/CVPR2026/html/Ji_CausalLens_Sensitivity-Guided_Multi-Head_Causal_Intervention_for_Hallucination_Mitigation_in_Large_CVPR_2026_paper.html) | Attention intervention | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Ji_CausalLens_Sensitivity-Guided_Multi-Head_Causal_Intervention_for_Hallucination_Mitigation_in_Large_CVPR_2026_paper.html) |
| [GuardAlign](https://arxiv.org/abs/2602.24027) | Attention intervention | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008879) |
| [HAVAE](https://aclanthology.org/2026.acl-long.1782/) | Attention intervention | [ACL 2026](https://aclanthology.org/2026.acl-long.1782/) |
| [LAD](https://aclanthology.org/2026.acl-long.1327/) | Attention intervention | [ACL 2026](https://aclanthology.org/2026.acl-long.1327/) |
| [PAR](https://aclanthology.org/2026.acl-long.1065/) | Attention intervention | [ACL 2026](https://aclanthology.org/2026.acl-long.1065/) |
| [VGA](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_Tell_Model_Where_to_Look_Mitigating_Hallucinations_in_MLLMs_by_CVPR_2026_paper.html) | Attention intervention | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_Tell_Model_Where_to_Look_Mitigating_Hallucinations_in_MLLMs_by_CVPR_2026_paper.html) |
| [VLI](https://aclanthology.org/2026.acl-long.1784/) | Attention intervention | [ACL 2026](https://aclanthology.org/2026.acl-long.1784/) |
| [CausalMM](https://arxiv.org/abs/2410.04780) | Attention intervention | [ICLR 2025](https://arxiv.org/abs/2410.04780) |
| [SPIN](https://aclanthology.org/2025.emnlp-main.631/) | Attention intervention | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.631/) |
| [DAMRO](https://aclanthology.org/2024.emnlp-main.439/) | Attention intervention | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.439/) |
| [OPERA](https://arxiv.org/abs/2311.17911) | Attention intervention · Decoding search | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Huang_OPERA_Alleviating_Hallucination_in_Multi-Modal_Large_Language_Models_via_Over-Trust_CVPR_2024_paper.html) |
| [PROVE (reranking)](https://arxiv.org/abs/2612.14308) | Candidate verification | [AAAI 2027](https://arxiv.org/abs/2612.14308) |
| [ABC](https://arxiv.org/abs/2612.21914) | Contrastive decoding · Attention intervention | [AAAI 2027](https://arxiv.org/abs/2612.21914) |
| [ASCD](https://arxiv.org/abs/2506.14766) | Contrastive decoding · Attention intervention | [AAAI 2026](https://arxiv.org/abs/2506.14766) |
| [EnAR](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_Envision_Attend_Then_Respond_Counterfactual_Hallucination_Mitigation_in_Large_Vision-Language_CVPR_2026_paper.html) | Contrastive decoding | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_Envision_Attend_Then_Respond_Counterfactual_Hallucination_Mitigation_in_Large_Vision-Language_CVPR_2026_paper.html) |
| [PND](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_Breaking_the_Illusion_When_Positive_Meets_Negative_in_Multimodal_Decoding_CVPR_2026_paper.html) | Contrastive decoding | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang_Breaking_the_Illusion_When_Positive_Meets_Negative_in_Multimodal_Decoding_CVPR_2026_paper.html) |
| [RoCA](https://arxiv.org/abs/2612.16296) | Contrastive decoding · Visual evidence retrieval | [arXiv 2026](https://arxiv.org/abs/2612.16296) |
| [SEASON](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_SEASON_Mitigating_Temporal_Hallucination_in_Video_Large_Language_Models_via_CVPR_2026_paper.html) | Contrastive decoding | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_SEASON_Mitigating_Temporal_Hallucination_in_Video_Large_Language_Models_via_CVPR_2026_paper.html) |
| [SVC-CRC](https://openaccess.thecvf.com/content/CVPR2026/html/Fa_One_Token_Two_Fates_A_Unified_Framework_via_Vision_Token_CVPR_2026_paper.html) | Contrastive decoding | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Fa_One_Token_Two_Fates_A_Unified_Framework_via_Vision_Token_CVPR_2026_paper.html) |
| [AGLA](https://arxiv.org/abs/2406.12718) | Contrastive decoding | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/An_Mitigating_Object_Hallucinations_in_Large_Vision-Language_Models_with_Assembly_of_CVPR_2025_paper.html) |
| [ConVis](https://arxiv.org/abs/2408.13906) | Contrastive decoding | [AAAI 2025](https://arxiv.org/abs/2408.13906) |
| [MINT](https://arxiv.org/abs/2502.00717) | Contrastive decoding | [arXiv 2025](https://arxiv.org/abs/2502.00717) |
| [SID](https://arxiv.org/abs/2408.02032) | Contrastive decoding | [ICLR 2025](https://arxiv.org/abs/2408.02032) |
| [Contrastive Region Guidance](https://arxiv.org/abs/2403.02325) | Contrastive decoding | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10172_ECCV_2024_paper.php) |
| [HALC](https://proceedings.mlr.press/v235/chen24bi.html) | Contrastive decoding | [ICML 2024](https://proceedings.mlr.press/v235/chen24bi.html) |
| [VCD](https://arxiv.org/abs/2311.16922) | Contrastive decoding | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Leng_Mitigating_Object_Hallucinations_in_Large_Vision-Language_Models_through_Visual_Contrastive_CVPR_2024_paper.html) |
| [CounterSign](https://arxiv.org/abs/2612.33263) | Decoding search · Visual evidence verification | [arXiv 2026](https://arxiv.org/abs/2612.33263) |
| [INTER](https://openaccess.thecvf.com/content/ICCV2025/html/Dong_INTER_Mitigating_Hallucination_in_Large_Vision-Language_Models_by_Interaction_Guidance_ICCV_2025_paper.html) | Guided decoding | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Dong_INTER_Mitigating_Hallucination_in_Large_Vision-Language_Models_by_Interaction_Guidance_ICCV_2025_paper.html) |
| [M3ID](https://arxiv.org/abs/2403.14003) | Guided decoding | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Favero_Multi-Modal_Hallucination_Control_by_Visual_Information_Grounding_CVPR_2024_paper.html) |
| [ResDec](https://arxiv.org/abs/2602.01047) | Layerwise decoding | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Residual_Decoding_Mitigating_Hallucinations_in_Large_Vision-Language_Models_via_History-Aware_CVPR_2026_paper.html) |
| [DeCo (dynamic correction decoding)](https://arxiv.org/abs/2410.11779) | Layerwise decoding | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/24079b91da7257cb78805262996152b8-Abstract-Conference.html) |
| [VaLiD](https://arxiv.org/abs/2411.15839) | Layerwise decoding | [arXiv 2024](https://arxiv.org/abs/2411.15839) |
| [REVIVE](https://arxiv.org/abs/2612.12422) | Memory compression | [AAAI 2027](https://arxiv.org/abs/2612.12422) |
| [GTHM](https://aclanthology.org/2024.emnlp-main.998/) | Multi-view decoding | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.998/) |
| [MPCAR](https://arxiv.org/abs/2508.12400) | Multi-view prompting | [arXiv 2025](https://arxiv.org/abs/2508.12400) |
| [VIG-Sampler](https://arxiv.org/abs/2608.26580) | Parallel decoding | [arXiv 2026](https://arxiv.org/abs/2608.26580) |
| [Woodpecker](https://arxiv.org/abs/2310.16045) | Post-generation verification | [SCIS 2024](https://arxiv.org/abs/2310.16045) |
| [RVSD](https://arxiv.org/abs/2609.02731) | Retrieval-guided decoding | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2009/) |
| [Pensieve](https://arxiv.org/abs/2403.14401) | Retrieval-guided decoding | [arXiv 2024](https://arxiv.org/abs/2403.14401) |
| [SHARP](https://arxiv.org/abs/2612.34553) | Token pruning | [AAAI 2027](https://arxiv.org/abs/2612.34553) |
| [RTP](https://arxiv.org/abs/2612.21645) | Visual evidence retrieval | [AAAI 2027](https://arxiv.org/abs/2612.21645) |
| [DeepScan](https://arxiv.org/abs/2603.03857) | Visual evidence retrieval | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_DeepScan_A_Training-Free_Framework_for_Visually_Grounded_Reasoning_in_Large_CVPR_2026_paper.html) |
| [Entropy-Gradient Grounding](https://arxiv.org/abs/2604.08456) | Visual evidence retrieval | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3559) |
| [FOVEA](https://arxiv.org/abs/2605.01345) | Visual evidence retrieval | [ICML 2026](https://arxiv.org/abs/2605.01345) |
| [LookWise](https://arxiv.org/abs/2603.00171) | Visual evidence retrieval | [IEEE TCSVT 2026](https://doi.org/10.1109/tcsvt.2026.3752110) |
| [RIVEL](https://arxiv.org/abs/2612.10960) | Visual evidence retrieval | [arXiv 2026](https://arxiv.org/abs/2612.10960) |
| [SISS](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_See_It_Say_It_Sorted_An_Iterative_Training-Free_Framework_for_CVPR_2026_paper.html) | Visual evidence retrieval | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_See_It_Say_It_Sorted_An_Iterative_Training-Free_Framework_for_CVPR_2026_paper.html) |
| [MARINE](https://proceedings.mlr.press/v267/zhao25j.html) | Visual evidence retrieval | [ICML 2025](https://proceedings.mlr.press/v267/zhao25j.html) |
| [ZoomEye](https://arxiv.org/abs/2411.16044) | Visual evidence retrieval | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.335/) |
| [HARM-VEED](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Same_Attention_Different_Truths_Put_Logit-Lens_over_Visual_Attention_to_CVPR_2026_paper.html) | Visual evidence verification | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Same_Attention_Different_Truths_Put_Logit-Lens_over_Visual_Attention_to_CVPR_2026_paper.html) |
| [Visual Sketchpad](https://arxiv.org/abs/2406.09403) | Visual tool use | [NeurIPS 2024](https://arxiv.org/abs/2406.09403) |

#### Video generation

| Method | Technique | Publication |
| --- | --- | --- |
| [SocialDirector](https://arxiv.org/abs/2605.10079) | Attention intervention | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155006) |
| [SwitchCraft](https://arxiv.org/abs/2602.23956) | Attention intervention | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_SwitchCraft_Training-Free_Multi-Event_Video_Generation_with_Attention_Controls_CVPR_2026_paper.html) |
| [LongDiff](https://arxiv.org/abs/2503.18150) | Frame selection | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_LongDiff_Training-Free_Long_Video_Generation_in_One_Go_CVPR_2025_paper.html) |
| [GeoSVS](https://arxiv.org/abs/2612.28176) | Geometry-guided attention | [arXiv 2026](https://arxiv.org/abs/2612.28176) |
| [Rig Attention](https://arxiv.org/abs/2612.14551) | Geometry-guided attention | [arXiv 2026](https://arxiv.org/abs/2612.14551) |
| [MemRoPE](https://arxiv.org/abs/2603.12513) | KV cache compression | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3215) |
| [SedimentKV](https://arxiv.org/abs/2612.04959) | KV cache compression | [arXiv 2026](https://arxiv.org/abs/2612.04959) |
| [Attention-Mass and Blended Low-Pass Guidance](https://arxiv.org/abs/2612.16660) | Latent optimization · Sampling guidance | [arXiv 2026](https://arxiv.org/abs/2612.16660) |
| [Frame Guidance](https://arxiv.org/abs/2506.07177) | Latent optimization | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006602) |
| [FreeInit](https://arxiv.org/abs/2312.07537) | Noise / sampling guidance | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/423_ECCV_2024_paper.php) |
| [FreeNoise](https://arxiv.org/abs/2310.15169) | Noise / sampling guidance | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/15ce8e7afe5ee95bad56e3b9be28d3d1-Abstract-Conference.html) |
| [StereoGraft](https://arxiv.org/abs/2612.29130) | Sampling guidance | [arXiv 2026](https://arxiv.org/abs/2612.29130) |
| [Spatiotemporal Skip Guidance](https://arxiv.org/abs/2411.18664) | Sampling guidance | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Hyung_Spatiotemporal_Skip_Guidance_for_Enhanced_Video_Diffusion_Sampling_CVPR_2025_paper.html) |
| [VideoGuide](https://arxiv.org/abs/2410.04364) | Teacher-guided sampling | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_VideoGuide_Improving_Video_Diffusion_Models_without_Training_Through_a_Teachers_CVPR_2025_paper.html) |
| [FreqSync](https://arxiv.org/abs/2611.26098) | Temporal attention guidance | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148279) |
| [RePhase Forcing](https://arxiv.org/abs/2612.15158) | Temporal attention guidance | [arXiv 2026](https://arxiv.org/abs/2612.15158) |
| [FreeLong++](https://arxiv.org/abs/2507.00162) | Temporal attention guidance | [arXiv 2025](https://arxiv.org/abs/2507.00162) |
| [MotionClone](https://arxiv.org/abs/2406.05338) | Temporal attention guidance | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29159) |
| [ControlVideo](https://arxiv.org/abs/2305.13077) | Temporal attention guidance | [ICLR 2024](https://iclr.cc/virtual/2024/poster/19424) |
| [FreeLong](https://arxiv.org/abs/2407.19918) | Temporal attention guidance | [NeurIPS 2024](https://neurips.cc/virtual/2024/poster/94789) |
| [FreeSpec](https://arxiv.org/abs/2605.06509) | Temporal frequency guidance | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149836) |
| [QWERTY](https://arxiv.org/abs/2607.01869) | Trajectory guidance | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4226) |
| [Time-to-Move](https://arxiv.org/abs/2511.08633) | Trajectory guidance | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009734) |
| [CamTrol](https://arxiv.org/abs/2406.10126) | Trajectory guidance | [ICLR 2025](https://iclr.cc/virtual/2025/poster/30066) |
| [FreeTraj](https://arxiv.org/abs/2406.16863) | Trajectory guidance | [arXiv 2024](https://arxiv.org/abs/2406.16863) |
| [MOFT](https://arxiv.org/abs/2405.14864) | Trajectory guidance | [NeurIPS 2024](https://neurips.cc/virtual/2024/poster/94604) |
| [IAMFlow](https://arxiv.org/abs/2605.18733) | Visual evidence retrieval | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152023) |

#### LLM

| Method | Technique | Publication |
| --- | --- | --- |
| [ActivationSMC](https://arxiv.org/abs/2612.29686) | Activation steering · Adaptive computation | [ICLR 2027](https://arxiv.org/abs/2612.29686) |
| [In-context Vectors](https://arxiv.org/abs/2311.06668) | Activation steering | [ICML 2024](https://proceedings.mlr.press/v235/liu24bx.html) |
| [CliGen](https://arxiv.org/abs/2612.20920) | Contrastive decoding | [AAAI 2027](https://arxiv.org/abs/2612.20920) |
| [DoLa](https://arxiv.org/abs/2309.03883) | Contrastive decoding | [ICLR 2024](https://arxiv.org/abs/2309.03883) |
| [Order-Space Exploration](https://arxiv.org/abs/2612.30508) | Decoding search | [ICLR 2027](https://arxiv.org/abs/2612.30508) |
| [ReTrace](https://arxiv.org/abs/2612.13589) | Decoding search | [arXiv 2026](https://arxiv.org/abs/2612.13589) |
| [Suppress-Release Decoding](https://arxiv.org/abs/2612.16437) | Parallel decoding | [AAAI 2027](https://arxiv.org/abs/2612.16437) |
| [CAPDEC](https://arxiv.org/abs/2612.08309) | Parallel decoding | [arXiv 2026](https://arxiv.org/abs/2612.08309) |
| [SHORE](https://arxiv.org/abs/2612.20394) | Parallel decoding | [arXiv 2026](https://arxiv.org/abs/2612.20394) |
| [Self-Refine](https://arxiv.org/abs/2303.17651) | Post-generation verification | [NeurIPS 2023](https://neurips.cc/virtual/2023/poster/71632) |

</details>

<details>
<summary><strong>Acceleration</strong></summary>

#### VLA

| Method | Technique | Publication |
| --- | --- | --- |
| [Adaptive Action Chunking](https://arxiv.org/abs/2604.04161) | Action chunking | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_Adaptive_Action_Chunking_at_Inference-time_for_Vision-Language-Action_Models_CVPR_2026_paper.html) |
| [IGAC](https://arxiv.org/abs/2612.16123) | Action chunking | [arXiv 2026](https://arxiv.org/abs/2612.16123) |
| [KPE-AC](https://arxiv.org/abs/2612.10401) | Action chunking | [arXiv 2026](https://arxiv.org/abs/2612.10401) |
| [Real-Time Chunking](https://arxiv.org/abs/2506.07339) | Action chunking · Asynchronous execution | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/117747) |
| [ActionCache](https://arxiv.org/abs/2607.06370) | Action reuse | [arXiv 2026](https://arxiv.org/abs/2607.06370) |
| [FlashVLA](https://arxiv.org/abs/2505.21200) | Action reuse · Token pruning | [arXiv 2025](https://arxiv.org/abs/2505.21200) |
| [ProbeFlow](https://arxiv.org/abs/2603.17850) | Adaptive sampling | [arXiv 2026](https://arxiv.org/abs/2603.17850) |
| [TTF-VLA](https://arxiv.org/abs/2508.19257) | Feature caching · Token merging | [AAAI 2026](https://arxiv.org/abs/2508.19257) |
| [VLA-Cache](https://arxiv.org/abs/2502.02175) | Feature caching · Dynamic routing | [NeurIPS 2025](https://doi.org/10.52202/085713-5484) |
| [One-Step VLA (frozen checkpoint)](https://arxiv.org/abs/2606.05737) | Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2606.05737) |
| [Embodied.cpp](https://arxiv.org/abs/2607.02501) | Inference systems | [arXiv 2026](https://arxiv.org/abs/2607.02501) |
| [Stage](https://arxiv.org/abs/2612.20552) | Inference systems | [arXiv 2026](https://arxiv.org/abs/2612.20552) |
| [VLA-DPS](https://arxiv.org/abs/2612.28082) | Inference systems · Parallel inference | [arXiv 2026](https://arxiv.org/abs/2612.28082) |
| [VLA-PIM](https://arxiv.org/abs/2612.34230) | Inference systems | [arXiv 2026](https://arxiv.org/abs/2612.34230) |
| [vla-hip](https://arxiv.org/abs/2612.13120) | Inference systems | [arXiv 2026](https://arxiv.org/abs/2612.13120) |
| [vla.cpp](https://arxiv.org/abs/2606.08094) | Inference systems | [arXiv 2026](https://arxiv.org/abs/2606.08094) |
| [Real-time VLA inference](https://arxiv.org/abs/2510.26742) | Inference systems · Asynchronous execution | [arXiv 2025](https://arxiv.org/abs/2510.26742) |
| [Gated VLA-Cache](https://arxiv.org/abs/2608.10824) | KV caching · Dynamic routing | [IROS 2026](https://arxiv.org/abs/2608.10824) |
| [OxyGen](https://arxiv.org/abs/2603.14371) | KV caching · Pipelined serving | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149556) |
| [TRIAGE](https://arxiv.org/abs/2610.34519) | KV caching · Token pruning | [arXiv 2026](https://arxiv.org/abs/2610.34519) |
| [EfficientVLA](https://arxiv.org/abs/2506.10100) | Layer and step skipping · Token pruning and merging · Feature caching | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/117949) |
| [PD-VLA](https://arxiv.org/abs/2503.02310) | Parallel decoding | [IROS 2025](https://arxiv.org/abs/2503.02310) |
| [Kairos](https://arxiv.org/abs/2605.11381) | Pipelined serving · Action chunking | [arXiv 2026](https://arxiv.org/abs/2605.11381) |
| [ROSA](https://arxiv.org/abs/2607.01088) | Pipelined serving | [arXiv 2026](https://arxiv.org/abs/2607.01088) |
| [DA-PTQ](https://arxiv.org/abs/2604.11572) | Quantization | [arXiv 2026](https://arxiv.org/abs/2604.11572) |
| [DyQ-VLA](https://arxiv.org/abs/2603.07904) | Quantization · Dynamic routing | [arXiv 2026](https://arxiv.org/abs/2603.07904) |
| [EASE](https://arxiv.org/abs/2612.19715) | Quantization | [arXiv 2026](https://arxiv.org/abs/2612.19715) |
| [HBVLA](https://arxiv.org/abs/2602.13710) | Quantization | [arXiv 2026](https://arxiv.org/abs/2602.13710) |
| [HoloQ-VLA](https://arxiv.org/abs/2605.28803) | Quantization | [arXiv 2026](https://arxiv.org/abs/2605.28803) |
| [Mix-QVLA](https://arxiv.org/abs/2606.19565) | Quantization | [arXiv 2026](https://arxiv.org/abs/2606.19565) |
| [QVLA](https://arxiv.org/abs/2602.03782) | Quantization · Weight pruning | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009282) |
| [QbD-VLA](https://arxiv.org/abs/2610.38661) | Quantization | [arXiv 2026](https://arxiv.org/abs/2610.38661) |
| [QuantVLA](https://arxiv.org/abs/2602.20309) | Quantization | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_QuantVLA_Scale-Calibrated_Post-Training_Quantization_for_Vision-Language-Action_Models_CVPR_2026_paper.html) |
| [SQAP-VLA](https://arxiv.org/abs/2509.09090) | Quantization · Token pruning | [arXiv 2025](https://arxiv.org/abs/2509.09090) |
| [FedVLA](https://arxiv.org/abs/2612.16070) | Sparse attention · Inference systems | [IEEE INFOCOM 2027](https://arxiv.org/abs/2612.16070) |
| [DepthCache](https://arxiv.org/abs/2603.10469) | Token merging · Feature caching | [IROS 2026](https://doi.org/10.1109/IROS61738.2026.11777372) |
| [ST-Merge](https://arxiv.org/abs/2606.29350) | Token merging | [IROS 2026](https://2026.ieee-iros.org/program/paper_index/#pi-nojs-2882) |
| [TEAM-VLA](https://arxiv.org/abs/2512.09927) | Token merging | [IEEE RA-L 2026](https://doi.org/10.1109/lra.2026.3703265) |
| [PCP](https://arxiv.org/abs/2612.06518) | Token pruning | [AAAI 2027](https://arxiv.org/abs/2612.06518) |
| [ActPrune](https://arxiv.org/abs/2611.08827) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2611.08827) |
| [CP-VLA](https://arxiv.org/abs/2612.22363) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.22363) |
| [HorizonPrune](https://arxiv.org/abs/2612.21026) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.21026) |
| [IAprune](https://arxiv.org/abs/2603.22991) | Token pruning · Dynamic routing | [arXiv 2026](https://arxiv.org/abs/2603.22991) |
| [JPT-Pruner](https://arxiv.org/abs/2612.05108) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.05108) |
| [ProgPrune](https://arxiv.org/abs/2612.22290) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.22290) |
| [SAFE-Pruner](https://arxiv.org/abs/2605.29662) | Token pruning · Feature caching | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5092) |
| [SAPrune](https://arxiv.org/abs/2610.05273) | Token pruning | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151346) |
| [SIFT-VLA](https://arxiv.org/abs/2612.23894) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.23894) |
| [SpecPrune-VLA](https://arxiv.org/abs/2509.05614) | Token pruning · Dynamic routing | [ICML 2026](https://icml.cc/virtual/2026/poster/64525) |
| [T3R](https://arxiv.org/abs/2611.08413) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2611.08413) |
| [TIES](https://arxiv.org/abs/2603.24941) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2603.24941) |
| [TauPrune-VLA](https://arxiv.org/abs/2611.31954) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2611.31954) |
| [VLA-ADP (Action-aware Dynamic Pruning)](https://arxiv.org/abs/2509.22093) | Token pruning · Dynamic routing | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008304) |
| [VLA-InfoEntropy](https://arxiv.org/abs/2604.05323) | Token pruning | [ICME 2026](https://doi.org/10.1109/icme66108.2026.11790950) |
| [VLA-Pruner](https://arxiv.org/abs/2511.16449) | Token pruning | [arXiv 2025](https://arxiv.org/abs/2511.16449) |
| [KGOT-VLA](https://arxiv.org/abs/2612.26459) | Token pruning and merging | [arXiv 2026](https://arxiv.org/abs/2612.26459) |
| [GLUESTICK](https://arxiv.org/abs/2510.08464) | Weight pruning | [CoRL 2026](https://openreview.net/forum?id=ZyLuLA1Tsy) |
| [MoOP](https://arxiv.org/abs/2611.31240) | Weight pruning | [arXiv 2026](https://arxiv.org/abs/2611.31240) |

#### WAM

| Method | Technique | Publication |
| --- | --- | --- |
| [WM-Horizon](https://arxiv.org/abs/2612.24268) | Action chunking · Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2612.24268) |
| [Asynchronous WAM execution (action blending)](https://arxiv.org/abs/2608.01880) | Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2608.01880) |
| [SAVE-WAM](https://arxiv.org/abs/2611.36361) | Asynchronous execution · Speculative inference | [arXiv 2026](https://arxiv.org/abs/2611.36361) |
| [C³ache](https://arxiv.org/abs/2606.08962) | Feature caching | [CoRL 2026](https://openreview.net/forum?id=T3IOHvur0R) |
| [ReActWAM](https://arxiv.org/abs/2611.27372) | Feature caching · Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2611.27372) |
| [RealtimeWAM (adaptive compute)](https://arxiv.org/abs/2610.10079) | Feature caching · Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2610.10079) |
| [WAMachine](https://arxiv.org/abs/2609.34608) | Feature caching · Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2609.34608) |
| [CliffStop](https://arxiv.org/abs/2612.02072) | Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2612.02072) |
| [Diagnose Before You Distill](https://arxiv.org/abs/2612.17052) | Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2612.17052) |
| [σ-Shift](https://arxiv.org/abs/2612.18007) | Few-step sampling · Action reuse | [arXiv 2026](https://arxiv.org/abs/2612.18007) |
| [WAMJET](https://arxiv.org/abs/2610.03797) | Inference systems | [arXiv 2026](https://arxiv.org/abs/2610.03797) |
| [WAM-Cache](https://arxiv.org/abs/2610.11401) | KV caching | [arXiv 2026](https://arxiv.org/abs/2610.11401) |
| [MARS](https://arxiv.org/abs/2610.17141) | Layer and step skipping · Feature caching · Dynamic routing | [ICLR 2027](https://github.com/PKU-VaLuE-Lab/MARS) |
| [LAQ](https://arxiv.org/abs/2611.25614) | Quantization · KV caching | [arXiv 2026](https://arxiv.org/abs/2611.25614) |
| [QuantWAMs](https://arxiv.org/abs/2607.28405) | Quantization | [arXiv 2026](https://arxiv.org/abs/2607.28405) |
| [Spec-WAM](https://arxiv.org/abs/2612.29141) | Speculative inference · Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2612.29141) |
| [Speculative Action Generation](https://arxiv.org/abs/2611.36009) | Speculative inference | [arXiv 2026](https://arxiv.org/abs/2611.36009) |
| [WAMotor](https://arxiv.org/abs/2611.25413) | Speculative inference | [arXiv 2026](https://arxiv.org/abs/2611.25413) |
| [CF-Prune](https://arxiv.org/abs/2610.19957) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2610.19957) |
| [Sparse-WAM](https://arxiv.org/abs/2609.38984) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2609.38984) |

#### VGGT / 3D

| Method | Technique | Publication |
| --- | --- | --- |
| [HALO-VGGT](https://neurips.cc/virtual/2026/poster/148613) | Adaptive computation | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148613) |
| [XStreamVGGT](https://arxiv.org/abs/2601.01204) | Feature caching · Quantization | [JSID 2026](https://doi.org/10.1002/jsid.70086) |
| [MemWin](https://arxiv.org/abs/2612.10626) | Frame selection · Geometric refinement | [arXiv 2026](https://arxiv.org/abs/2612.10626) |
| [Relay3R](https://arxiv.org/abs/2612.32227) | Frame selection · Geometric refinement | [arXiv 2026](https://arxiv.org/abs/2612.32227) |
| [FrameVGGT](https://arxiv.org/abs/2603.07690) | KV cache compression | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154230) |
| [IncVGGT](https://openreview.net/forum?id=CezA1eLa1Y) | KV cache compression · View partitioning | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10010837) |
| [InfiniteVGGT](https://arxiv.org/abs/2601.02281) | KV cache compression | [arXiv 2026](https://arxiv.org/abs/2601.02281) |
| [OVGGT](https://arxiv.org/abs/2603.05959) | KV cache compression | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3719) |
| [OVGGT++](https://arxiv.org/abs/2612.08657) | KV cache compression | [arXiv 2026](https://arxiv.org/abs/2612.08657) |
| [RegVGGT](https://arxiv.org/abs/2609.23286) | KV cache compression | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4644) |
| [STAC](https://arxiv.org/abs/2603.20284) | KV cache compression | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_STAC_Plug-and-Play_Spatio-Temporal_Aware_Cache_Compression_for_Streaming_3D_Reconstruction_CVPR_2026_paper.html) |
| [SampleVGGT](https://arxiv.org/abs/2612.29870) | KV cache compression | [arXiv 2026](https://arxiv.org/abs/2612.29870) |
| [StreamCacheVGGT](https://arxiv.org/abs/2604.15237) | KV cache compression | [arXiv 2026](https://arxiv.org/abs/2604.15237) |
| [Evict3R](https://arxiv.org/abs/2509.17650) | KV cache compression | [arXiv 2025](https://arxiv.org/abs/2509.17650) |
| [Eco3R](https://arxiv.org/abs/2611.18099) | KV caching | [arXiv 2026](https://arxiv.org/abs/2611.18099) |
| [SVD³](https://arxiv.org/abs/2612.00946) | Low-rank compression | [arXiv 2026](https://arxiv.org/abs/2612.00946) |
| [GeoPrune](https://arxiv.org/abs/2612.33895) | Model pruning · Sparse attention | [arXiv 2026](https://arxiv.org/abs/2612.33895) |
| [QVGGT](https://arxiv.org/abs/2605.31124) | Quantization | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Pan_QVGGT_Post-Training_Quantized_Visual_Geometry_Grounded_Transformer_CVPR_2026_paper.html) |
| [QuantVGGT](https://arxiv.org/abs/2509.21302) | Quantization | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008925) |
| [RAWATTA](https://arxiv.org/abs/2611.17629) | Quantization | [arXiv 2026](https://arxiv.org/abs/2611.17629) |
| [TAPTQ](https://arxiv.org/abs/2602.01741) | Quantization | [arXiv 2026](https://arxiv.org/abs/2602.01741) |
| [VersaQ-3D](https://arxiv.org/abs/2601.20317) | Quantization | [arXiv 2026](https://arxiv.org/abs/2601.20317) |
| [AVGGT](https://arxiv.org/abs/2512.02541) | Sparse attention · Layer and step skipping | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_AVGGT_Rethinking_Global_Attention_for_Accelerating_VGGT_CVPR_2026_paper.html) |
| [BlazeVGGT](https://arxiv.org/abs/2610.29454) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2610.29454) |
| [HeSS](https://arxiv.org/abs/2603.25336) | Sparse attention | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Kim_HeSS_Head_Sensitivity_Score_for_Sparsity_Redistribution_in_VGGT_CVPR_2026_paper.html) |
| [LMSA](https://arxiv.org/abs/2611.23554) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2611.23554) |
| [ReSS](https://arxiv.org/abs/2609.35593) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2609.35593) |
| [SAF3R](https://arxiv.org/abs/2607.03612) | Sparse attention | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4083) |
| [SparSelect](https://arxiv.org/abs/2610.01013) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2610.01013) |
| [Sparse-VGGT](https://arxiv.org/abs/2509.07120) | Sparse attention | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Block-Sparse_Global_Attention_for_Efficient_Multi-View_Geometry_Transformers_CVPR_2026_paper.html) |
| [Zebra3D (closed-form)](https://arxiv.org/abs/2610.12727) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2610.12727) |
| [Good Token Hunting](https://arxiv.org/abs/2605.23892) | Token pruning | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149416) |
| [FastVGGT](https://arxiv.org/abs/2509.02560) | Token pruning and merging | [ICLR 2026](https://github.com/mystorm16/FastVGGT) |
| [HTTM](https://arxiv.org/abs/2511.21317) | Token pruning and merging | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_HTTM_Head-wise_Temporal_Token_Merging_for_Faster_VGGT_CVPR_2026_paper.html) |
| [LiteVGGT](https://arxiv.org/abs/2512.04939) | Token pruning and merging · Feature caching | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Shu_LiteVGGT_Boosting_Vanilla_VGGT_via_Geometry-aware_Cached_Token_Merging_CVPR_2026_paper.html) |
| [RegimeVGGT](https://arxiv.org/abs/2606.18439) | Token pruning and merging · Sparse attention | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155954) |
| [Spark3R](https://arxiv.org/abs/2605.06270) | Token pruning and merging | [arXiv 2026](https://arxiv.org/abs/2605.06270) |
| [DiversityVP](https://arxiv.org/abs/2607.01885) | View partitioning | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5571) |
| [LASER](https://arxiv.org/abs/2512.13680) | View partitioning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Ding_LASER_Layer-wise_Scale_Alignment_for_Training-Free_Streaming_4D_Reconstruction_CVPR_2026_paper.html) |
| [RetrieveVGGT](https://arxiv.org/abs/2605.09644) | View partitioning · Feature caching | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150300) |
| [S-VGGT](https://arxiv.org/abs/2603.17625) | View partitioning | [ICME 2026](https://arxiv.org/abs/2603.17625) |
| [VGGT-Long](https://arxiv.org/abs/2507.16443) | View partitioning | [ICRA 2026](https://arxiv.org/abs/2507.16443) |

#### MLLM

| Method | Technique | Publication |
| --- | --- | --- |
| [M³MoE](https://arxiv.org/abs/2612.33424) | Dynamic routing | [ICLR 2027](https://arxiv.org/abs/2612.33424) |
| [Q Cache](https://arxiv.org/abs/2602.01901) | Feature caching | [AAAI 2026](https://arxiv.org/abs/2602.01901) |
| [Streaming Token Compression](https://arxiv.org/abs/2512.00891) | Feature caching · Token pruning and merging | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Accelerating_Streaming_Video_Large_Language_Models_via_Hierarchical_Token_Compression_CVPR_2026_paper.html) |
| [ASA-Prune](https://arxiv.org/abs/2612.25709) | Frame selection · Token pruning | [AAAI 2027](https://arxiv.org/abs/2612.25709) |
| [FOCUS](https://arxiv.org/abs/2510.27280) | Frame selection | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011835) |
| [Q-Frame](https://arxiv.org/abs/2506.22139) | Frame selection · Adaptive resolution | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Q-Frame_Query-aware_Frame_Selection_and_Multi-Resolution_Adaptation_for_Video-LLMs_ICCV_2025_paper.html) |
| [VideoTree](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_VideoTree_Adaptive_Tree-based_Video_Representation_for_LLM_Reasoning_on_Long_CVPR_2025_paper.html) | Frame selection · Retrieval | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_VideoTree_Adaptive_Tree-based_Video_Representation_for_LLM_Reasoning_on_Long_CVPR_2025_paper.html) |
| [CapKV](https://arxiv.org/abs/2612.19683) | KV cache compression · Retrieval | [arXiv 2026](https://arxiv.org/abs/2612.19683) |
| [HybridKV](https://arxiv.org/abs/2604.05887) | KV cache compression | [ACL 2026](https://aclanthology.org/2026.acl-long.594/) |
| [MuKV](https://arxiv.org/abs/2605.22269) | KV cache compression | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xiao_MuKV_Multi-Grained_KV_Cache_Compression_for_Long_Streaming_Video_Question-Answering_CVPR_2026_paper.html) |
| [AirCache](https://arxiv.org/abs/2503.23956) | KV cache compression | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Huang_AirCache_Activating_Inter-modal_Relevancy_KV_Cache_Compression_for_Efficient_Large_ICCV_2025_paper.html) |
| [InfiniPot-V](https://arxiv.org/abs/2506.15745) | KV cache compression | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/116667) |
| [MadaKV](https://aclanthology.org/2025.acl-long.652/) | KV cache compression | [ACL 2025](https://aclanthology.org/2025.acl-long.652/) |
| [ReKV](https://arxiv.org/abs/2503.00540) | KV cache compression · Retrieval | [ICLR 2025](https://iclr.cc/virtual/2025/poster/30750) |
| [SparseMM](https://arxiv.org/abs/2506.05344) | KV cache compression | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_SparseMM_Head_Sparsity_Emerges_from_Visual_Concept_Responses_in_MLLMs_ICCV_2025_paper.html) |
| [VL-Cache](https://arxiv.org/abs/2410.23317) | KV cache compression | [ICLR 2025](https://iclr.cc/virtual/2025/poster/30231) |
| [Elastic Cache](https://doi.org/10.1007/978-3-031-72643-9_4) | KV cache compression | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2528_ECCV_2024_paper.php) |
| [LAMP](https://arxiv.org/abs/2612.12010) | KV caching · Token merging | [arXiv 2026](https://arxiv.org/abs/2612.12010) |
| [REFILL](https://arxiv.org/abs/2612.14464) | KV caching · Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.14464) |
| [SwiftVLM](https://arxiv.org/abs/2602.03134) | Layer skipping · Token pruning and merging | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150961) |
| [Short-LVLM](https://arxiv.org/abs/2507.23362) | Layer skipping | [ACM MM 2025](https://arxiv.org/abs/2507.23362) |
| [Skip-Vision](https://arxiv.org/pdf/2503.21817) | Layer skipping | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zeng_Skip-Vision_Efficient_and_Scalable_Acceleration_of_Vision-Language_Models_via_Adaptive_ICCV_2025_paper.html) |
| [LifeStream](https://neurips.cc/virtual/2026/poster/150799) | Memory compression · Token pruning | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150799) |
| [CalibQuant](https://arxiv.org/abs/2502.14882) | Quantization · KV cache compression | [arXiv 2025](https://arxiv.org/abs/2502.14882) |
| [VidKV](https://arxiv.org/abs/2503.16257) | Quantization · KV cache compression | [arXiv 2025](https://arxiv.org/abs/2503.16257) |
| [MMInference](https://arxiv.org/abs/2504.16083) | Sparse attention | [ICML 2025](https://arxiv.org/abs/2504.16083) |
| [SparseDFlash](https://arxiv.org/abs/2612.30324) | Speculative decoding · Sparse attention | [ICLR 2027](https://arxiv.org/abs/2612.30324) |
| [SP²ec](https://arxiv.org/abs/2610.18735) | Speculative decoding | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150441) |
| [SpecVLM (verifier-guided pruning)](https://arxiv.org/abs/2508.16201) | Speculative decoding · Token pruning and merging | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.366/) |
| [PPE](https://arxiv.org/abs/2510.22936) | Token merging | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009775) |
| [CLASP](https://arxiv.org/abs/2612.19141) | Token pruning | [AAAI 2027](https://arxiv.org/abs/2612.19141) |
| [MIGPruner](https://arxiv.org/abs/2612.20431) | Token pruning | [AAAI 2027](https://arxiv.org/abs/2612.20431) |
| [PLD-Prune](https://arxiv.org/abs/2612.10826) | Token pruning | [AAAI 2027](https://arxiv.org/abs/2612.10826) |
| [ReCaP](https://arxiv.org/abs/2612.10361) | Token pruning | [AAAI 2027](https://arxiv.org/abs/2612.10361) |
| [SMVP](https://arxiv.org/abs/2612.06846) | Token pruning | [AAAI 2027](https://arxiv.org/abs/2612.06846) |
| [StreamViT-Prune](https://arxiv.org/abs/2612.05508) | Token pruning · Feature caching | [AAAI 2027](https://arxiv.org/abs/2612.05508) |
| [AnchorPrune](https://arxiv.org/abs/2607.07033) | Token pruning | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4172) |
| [ApET](https://arxiv.org/abs/2602.19870) | Token pruning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Ma_ApET_Approximation-Error_Guided_Token_Compression_for_Efficient_VLMs_CVPR_2026_paper.html) |
| [BtsPruner](https://arxiv.org/abs/2611.04537) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2611.04537) |
| [CLSE](https://arxiv.org/abs/2606.24165) | Token pruning | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3609) |
| [CoIn](https://openaccess.thecvf.com/content/CVPR2026/html/Du_CoIn_Coverage_and_Informativeness-Guided_Token_Reduction_for_Efficient_Large_Multimodal_CVPR_2026_paper.html) | Token pruning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Du_CoIn_Coverage_and_Informativeness-Guided_Token_Reduction_for_Efficient_Large_Multimodal_CVPR_2026_paper.html) |
| [CoRePrune](https://arxiv.org/abs/2609.26484) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2609.26484) |
| [CoverPrune](https://arxiv.org/abs/2608.13226) | Token pruning | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5259) |
| [E2S-Pruner](https://arxiv.org/abs/2608.23253) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2608.23253) |
| [FlashVLM](https://arxiv.org/abs/2512.20561) | Token pruning | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4782) |
| [HAWK](https://arxiv.org/abs/2604.07812) | Token pruning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_HAWK_Head_Importance-Aware_Visual_Token_Pruning_in_Multimodal_Models_CVPR_2026_paper.html) |
| [IVC-Prune](https://arxiv.org/abs/2602.03060) | Token pruning | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011579) |
| [PruneSID](https://arxiv.org/abs/2603.09480) | Token pruning | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008000) |
| [SPIDER](https://arxiv.org/abs/2609.34977) | Token pruning · Layer skipping | [TPAMI 2026](https://doi.org/10.1109/TPAMI.2026.3734987) |
| [SToP](https://arxiv.org/abs/2604.20937) | Token pruning | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5652) |
| [SepPrune](https://arxiv.org/abs/2607.25818) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2607.25818) |
| [S²Prune](https://arxiv.org/abs/2609.01224) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2609.01224) |
| [TransPrune](https://arxiv.org/abs/2507.20630v1) | Token pruning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_TransPrune_Token_Transition_Pruning_for_Efficient_Large_Vision-Language_Model_CVPR_2026_paper.html) |
| [Trend-aware Pruning](https://arxiv.org/abs/2607.28341) | Token pruning | [ACM MM 2026](https://doi.org/10.1145/3767308.3834978) |
| [V²Drop](https://arxiv.org/pdf/2509.01552) | Token pruning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Variation-aware_Vision_Token_Dropping_for_Faster_Large_Vision-Language_Models_CVPR_2026_paper.html) |
| [FEATHER](https://arxiv.org/pdf/2412.13180) | Token pruning | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Endo_Feather_the_Throttle_Revisiting_Visual_Token_Pruning_for_Vision-Language_Model_ICCV_2025_paper.html) |
| [G-Search](https://arxiv.org/pdf/2412.00556) | Token pruning | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_Accelerating_Multimodal_Large_Language_Models_by_Searching_Optimal_Vision_Token_CVPR_2025_paper.html) |
| [Script](https://arxiv.org/abs/2512.01949) | Token pruning | [TMLR 2025](https://dblp.org/rec/journals/tmlr/YangXPY25) |
| [TopV](https://arxiv.org/pdf/2503.18278) | Token pruning | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_TopV_Compatible_Token_Pruning_with_Inference_Time_Optimization_for_Fast_CVPR_2025_paper.html) |
| [3DZip](https://arxiv.org/abs/2608.01185) | Token pruning and merging | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5396) |
| [AgilePruner](https://arxiv.org/abs/2603.01236) | Token pruning and merging | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011749) |
| [CoGCo](https://arxiv.org/abs/2612.32460) | Token pruning and merging | [arXiv 2026](https://arxiv.org/abs/2612.32460) |
| [CoverPruner](https://arxiv.org/abs/2609.03158) | Token pruning and merging | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.349/) |
| [DASH](https://arxiv.org/abs/2603.15685) | Token pruning and merging | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4843) |
| [DSTP](https://arxiv.org/abs/2604.12358) | Token pruning and merging · KV cache compression | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5552) |
| [EarlyTom](https://arxiv.org/abs/2605.30010) | Token pruning and merging | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_EarlyTom_Early_Token_Compression_Completes_Fast_Video_Understanding_CVPR_2026_paper.html) |
| [FlashVID](https://arxiv.org/abs/2602.08024) | Token pruning and merging | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10010430) |
| [Hi-Lo Prune](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_Hi-Lo_Prune_Look_at_What_Youll_Lose_before_Pruning_with_CVPR_2026_paper.html) | Token pruning and merging | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_Hi-Lo_Prune_Look_at_What_Youll_Lose_before_Pruning_with_CVPR_2026_paper.html) |
| [Nüwa](https://arxiv.org/abs/2602.02951) | Token pruning and merging | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10010883) |
| [OccamToken](https://arxiv.org/abs/2605.29657) | Token pruning and merging | [arXiv 2026](https://arxiv.org/abs/2605.29657) |
| [OmniZip](https://arxiv.org/abs/2511.14582) | Token pruning and merging | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Tao_OmniZip_Audio-Guided_Dynamic_Token_Compression_for_Fast_Omnimodal_Large_Language_CVPR_2026_paper.html) |
| [SIEVE](https://arxiv.org/abs/2608.10489) | Token pruning and merging | [arXiv 2026](https://arxiv.org/abs/2608.10489) |
| [ST-GridPool](https://arxiv.org/abs/2605.22078) | Token pruning and merging | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009937) |
| [StreamingTOM](https://arxiv.org/abs/2510.18269) | Token pruning and merging · KV cache compression | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_StreamingTOM_Streaming_Token_Compression_for_Efficient_Video_Understanding_CVPR_2026_paper.html) |
| [Unified Spatiotemporal Token Compression](https://arxiv.org/abs/2603.21957) | Token pruning and merging | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Du_Unified_Spatiotemporal_Token_Compression_for_Video-LLMs_at_Ultra-Low_Retention_CVPR_2026_paper.html) |
| [VisionTrim](https://arxiv.org/abs/2601.22674) | Token pruning and merging | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011500) |
| [YOYO](https://arxiv.org/abs/2612.10203) | Token pruning and merging | [arXiv 2026](https://arxiv.org/abs/2612.10203) |
| [AIM](https://arxiv.org/abs/2412.03248) | Token pruning and merging | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhong_AIM_Adaptive_Inference_of_Multi-Modal_LLMs_via_Token_Merging_and_ICCV_2025_paper.html) |
| [Balanced Token Pruning](https://arxiv.org/abs/2505.22038) | Token pruning and merging | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/115558) |
| [CDPruner](https://arxiv.org/abs/2506.10967) | Token pruning and merging | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/119383) |
| [DART](https://arxiv.org/abs/2502.11494) | Token pruning and merging | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.505/) |
| [DivPrune](https://openaccess.thecvf.com/content/CVPR2025/html/Alvar_DivPrune_Diversity-based_Visual_Token_Pruning_for_Large_Multimodal_Models_CVPR_2025_paper.html) | Token pruning and merging | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Alvar_DivPrune_Diversity-based_Visual_Token_Pruning_for_Large_Multimodal_Models_CVPR_2025_paper.html) |
| [DyCoke](https://openaccess.thecvf.com/content/CVPR2025/html/Tao_DyCoke_Dynamic_Compression_of_Tokens_for_Fast_Video_Large_Language_CVPR_2025_paper.html) | Token pruning and merging · KV cache compression | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Tao_DyCoke_Dynamic_Compression_of_Tokens_for_Fast_Video_Large_Language_CVPR_2025_paper.html) |
| [FOLDER (plug-in)](https://arxiv.org/abs/2501.02430) | Token pruning and merging | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_FOLDER_Accelerating_Multi-Modal_Large_Language_Models_with_Enhanced_Performance_ICCV_2025_paper.html) |
| [FastVID](https://arxiv.org/abs/2503.11187) | Token pruning and merging | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/120084) |
| [FitPrune](https://doi.org/10.1609/aaai.v39i21.34366) | Token pruning and merging | [AAAI 2025](https://doi.org/10.1609/aaai.v39i21.34366) |
| [FrameFusion](https://arxiv.org/abs/2501.01986) | Token pruning and merging | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Fu_FrameFusion_Combining_Similarity_and_Importance_for_Video_Token_Reduction_on_ICCV_2025_paper.html) |
| [G-Prune](https://doi.org/10.1609/aaai.v39i4.32427) | Token pruning and merging | [AAAI 2025](https://doi.org/10.1609/aaai.v39i4.32427) |
| [HIVTP](https://arxiv.org/abs/2509.23663) | Token pruning and merging | [arXiv 2025](https://arxiv.org/abs/2509.23663) |
| [HoliTom](https://arxiv.org/abs/2505.21334) | Token pruning and merging | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/119772) |
| [LLaVA-PruMerge (plug-in)](https://arxiv.org/abs/2403.15388) | Token pruning and merging | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Shang_LLaVA-PruMerge_Adaptive_Token_Reduction_for_Efficient_Large_Multimodal_Models_ICCV_2025_paper.html) |
| [LLaVA-Scissor](https://arxiv.org/abs/2506.21862) | Token pruning and merging | [arXiv 2025](https://arxiv.org/abs/2506.21862) |
| [PACT](https://arxiv.org/pdf/2504.08966) | Token pruning and merging | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Dhouib_PACT_Pruning_and_Clustering-Based_Token_Reduction_for_Faster_Visual_Language_CVPR_2025_paper.html) |
| [PyramidDrop (inference-only)](https://arxiv.org/abs/2410.17247) | Token pruning and merging | [CVPR 2025](https://arxiv.org/abs/2410.17247) |
| [ST3](https://doi.org/10.1609/aaai.v39i10.33201) | Token pruning and merging | [AAAI 2025](https://doi.org/10.1609/aaai.v39i10.33201) |
| [STTM](https://arxiv.org/abs/2507.07990) | Token pruning and merging | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Hyun_Multi-Granular_Spatio-Temporal_Token_Merging_for_Training-Free_Acceleration_of_Video_LLMs_ICCV_2025_paper.html) |
| [SparseVILA](https://arxiv.org/abs/2510.17777) | Token pruning and merging · KV cache compression | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Khaki_SparseVILA_Decoupling_Visual_Sparsity_for_Efficient_VLM_Inference_ICCV_2025_paper.html) |
| [SparseVLM](https://arxiv.org/abs/2410.04417) | Token pruning and merging · Dynamic routing | [ICML 2025](https://proceedings.mlr.press/v267/zhang25s.html) |
| [ToSA](https://arxiv.org/abs/2506.20066) | Token pruning and merging | [IROS 2025](https://arxiv.org/abs/2506.20066) |
| [TokenCarve](https://arxiv.org/abs/2503.10501) | Token pruning and merging | [arXiv 2025](https://arxiv.org/abs/2503.10501) |
| [VFlowOpt](https://arxiv.org/abs/2508.05211) | Token pruning and merging | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_VFlowOpt_A_Token_Pruning_Framework_for_LMMs_with_Visual_Information_ICCV_2025_paper.html) |
| [VidCom2](https://arxiv.org/abs/2505.14454) | Token pruning and merging | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.98/) |
| [VisPruner](https://arxiv.org/abs/2412.01818) | Token pruning and merging | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Beyond_Text-Visual_Attention_Exploiting_Visual_Cues_for_Effective_Token_Pruning_ICCV_2025_paper.html) |
| [VisionZip (plug-in)](https://arxiv.org/abs/2412.04467) | Token pruning and merging | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_VisionZip_Longer_is_Better_but_Not_Necessary_in_Vision_Language_CVPR_2025_paper.html) |
| [FastV](https://arxiv.org/abs/2403.06764) | Token pruning and merging | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10478_ECCV_2024_paper.php) |
| [ATV-Pruning](https://arxiv.org/abs/2603.16001) | Weight pruning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Mostly_Text_Smart_Visuals_Asymmetric_Text-Visual_Pruning_for_Large_Vision-Language_CVPR_2026_paper.html) |
| [MAEP](https://arxiv.org/abs/2611.05927) | Weight pruning | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148334) |
| [PORTA](https://arxiv.org/abs/2608.06901) | Weight pruning | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5854) |

#### Video generation

| Method | Technique | Publication |
| --- | --- | --- |
| [Spectral Progressive Diffusion](https://neurips.cc/virtual/2026/poster/151007) | Adaptive resolution | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151007) |
| [RhymeFlow](https://arxiv.org/abs/2606.06309) | Adaptive sampling | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5329) |
| [AVCache](https://arxiv.org/abs/2612.11383) | Feature caching | [AAAI 2027](https://arxiv.org/abs/2612.11383) |
| [PACE](https://arxiv.org/abs/2612.29356) | Feature caching | [ICLR 2027](https://arxiv.org/abs/2612.29356) |
| [ARCache](https://openaccess.thecvf.com/content/CVPR2026/html/Nan_Accelerating_Autoregressive_Video_Diffusion_via_History-Guided_Cache_and_Residual_Correction_CVPR_2026_paper.html) | Feature caching | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Nan_Accelerating_Autoregressive_Video_Diffusion_via_History-Guided_Cache_and_Residual_Correction_CVPR_2026_paper.html) |
| [AlignSpan](https://arxiv.org/abs/2611.38065) | Feature caching | [arXiv 2026](https://arxiv.org/abs/2611.38065) |
| [BWCache](https://arxiv.org/abs/2509.13789) | Feature caching | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011445) |
| [D2Cache](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_D2Cache_Second-Order_Delta_Caching_for_Higher_Video_Diffusion_Acceleration_CVPR_2026_paper.html) | Feature caching · Feature forecasting | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_D2Cache_Second-Order_Delta_Caching_for_Higher_Video_Diffusion_Acceleration_CVPR_2026_paper.html) |
| [DiCache](https://arxiv.org/abs/2508.17356) | Feature caching | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007759) |
| [DnA](https://arxiv.org/abs/2612.06310) | Feature caching · Token pruning and merging | [arXiv 2026](https://arxiv.org/abs/2612.06310) |
| [FlowCache](https://arxiv.org/abs/2602.10825) | Feature caching · KV cache compression | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006788) |
| [HetCache](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Accelerating_Diffusion-based_Video_Editing_via_Heterogeneous_Caching_Beyond_Full_Computing_CVPR_2026_paper.html) | Feature caching | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Accelerating_Diffusion-based_Video_Editing_via_Heterogeneous_Caching_Beyond_Full_Computing_CVPR_2026_paper.html) |
| [MotionCache](https://arxiv.org/abs/2605.01725) | Feature caching | [ICML 2026](https://icml.cc/virtual/2026/poster/64709) |
| [NaviCache](https://arxiv.org/abs/2606.26795) | Feature caching | [ICML 2026](https://icml.cc/virtual/2026/poster/63954) |
| [PRICE](https://arxiv.org/abs/2612.33015) | Feature caching | [arXiv 2026](https://arxiv.org/abs/2612.33015) |
| [WorldCache (content-aware caching)](https://arxiv.org/abs/2603.22286) | Feature caching | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5908) |
| [WorldCache (heterogeneous tokens)](https://arxiv.org/abs/2603.06331) | Feature caching | [ICML 2026](https://arxiv.org/abs/2603.06331) |
| [X-Cache](https://arxiv.org/abs/2604.20289) | Feature caching | [arXiv 2026](https://arxiv.org/abs/2604.20289) |
| [AdaCache](https://arxiv.org/abs/2411.02397) | Feature caching | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Kahatapitiya_Adaptive_Caching_for_Faster_Video_Generation_with_Diffusion_Transformers_ICCV_2025_paper.html) |
| [EasyCache](https://arxiv.org/abs/2507.02860) | Feature caching | [arXiv 2025](https://arxiv.org/abs/2507.02860) |
| [FasterCache](https://arxiv.org/abs/2410.19355) | Feature caching | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/518046d86bbc41a0707727c38301ad8e-Abstract-Conference.html) |
| [MagCache](https://arxiv.org/abs/2506.09045) | Feature caching | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/118625) |
| [OmniCache](https://arxiv.org/abs/2508.16212) | Feature caching | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Chu_OmniCache_A_Trajectory-Oriented_Global_Perspective_on_Training-Free_Cache_Reuse_for_ICCV_2025_paper.html) |
| [Profiling-based feature reuse](https://openaccess.thecvf.com/content/ICCV2025/html/Ma_Model_Reveals_What_to_Cache_Profiling-Based_Feature_Reuse_for_Video_ICCV_2025_paper.html) | Feature caching | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Ma_Model_Reveals_What_to_Cache_Profiling-Based_Feature_Reuse_for_Video_ICCV_2025_paper.html) |
| [Pyramid Attention Broadcast](https://arxiv.org/abs/2408.12588) | Feature caching · Parallel inference | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/092c2d45005ea2db40fc24c470663416-Abstract-Conference.html) |
| [QuantCache](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_QuantCache_Adaptive_Importance-Guided_Quantization_with_Hierarchical_Latent_and_Layer_Caching_ICCV_2025_paper.html) | Feature caching · Quantization | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_QuantCache_Adaptive_Importance-Guided_Quantization_with_Hierarchical_Latent_and_Layer_Caching_ICCV_2025_paper.html) |
| [SpeCa](https://arxiv.org/abs/2509.11628) | Feature caching · Speculative decoding | [ACM MM 2025](https://arxiv.org/abs/2509.11628) |
| [TeaCache](https://arxiv.org/abs/2411.19108) | Feature caching | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Timestep_Embedding_Tells_Its_Time_to_Cache_for_Video_Diffusion_CVPR_2025_paper.html) |
| [DARC](https://arxiv.org/abs/2612.29444) | Feature forecasting · Feature caching | [ICLR 2027](https://arxiv.org/abs/2612.29444) |
| [TaylorSeer](https://arxiv.org/abs/2503.06923) | Feature forecasting | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_From_Reusing_to_Forecasting_Accelerating_Diffusion_Models_with_TaylorSeers_ICCV_2025_paper.html) |
| [MOSAICache](https://arxiv.org/abs/2612.23678) | KV cache compression | [arXiv 2026](https://arxiv.org/abs/2612.23678) |
| [SuBitKV](https://arxiv.org/abs/2612.15740) | KV cache compression · Quantization | [arXiv 2026](https://arxiv.org/abs/2612.15740) |
| [Deep Forcing](https://arxiv.org/abs/2512.05081) | KV caching | [ICML 2026](https://icml.cc/virtual/2026/poster/62407) |
| [FAST-AR](https://arxiv.org/abs/2602.01801) | KV caching · Sparse attention | [ICML 2026](https://icml.cc/virtual/2026/poster/63654) |
| [Focused Forcing](https://arxiv.org/abs/2605.18346) | KV caching | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148676) |
| [Quant VideoGen](https://arxiv.org/abs/2602.02958) | KV caching · Quantization | [ICML 2026](https://icml.cc/virtual/2026/poster/61341) |
| [AsymHP](https://neurips.cc/virtual/2026/poster/151792) | Parallel inference · Sparse attention | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151792) |
| [Video-Infinity](https://arxiv.org/abs/2406.16260) | Parallel inference · Efficient attention | [arXiv 2024](https://arxiv.org/abs/2406.16260) |
| [xDiT](https://arxiv.org/abs/2411.01738) | Parallel inference | [arXiv 2024](https://arxiv.org/abs/2411.01738) |
| [DVD-Quant](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3bd28dd5cc4e15f9e019da13cc0c4844-Abstract-Conference.html) | Quantization | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011667) |
| [CalibAtt](https://arxiv.org/abs/2603.05503) | Sparse attention | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3436) |
| [Frame Attention](https://arxiv.org/abs/2612.16349) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2612.16349) |
| [GlanceAttn](https://arxiv.org/abs/2612.08952) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2612.08952) |
| [HyperVAttention](https://arxiv.org/abs/2607.03012) | Sparse attention | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153122) |
| [QUASAR](https://arxiv.org/abs/2612.14231) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2612.14231) |
| [RAPID](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_RAPID_Reusing_Attention_Sparsity_with_Inter-step_Adaptation_for_Efficient_Video_CVPR_2026_paper.html) | Sparse attention · Feature caching | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_RAPID_Reusing_Attention_Sparsity_with_Inter-step_Adaptation_for_Efficient_Video_CVPR_2026_paper.html) |
| [SPADE](https://arxiv.org/abs/2612.33740) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2612.33740) |
| [SVOO](https://arxiv.org/abs/2603.18636) | Sparse attention | [ICML 2026](https://icml.cc/virtual/2026/poster/61965) |
| [SemCurve](https://arxiv.org/abs/2612.05158) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2612.05158) |
| [StripeAttn](https://arxiv.org/abs/2612.12344) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2612.12344) |
| [TASC](https://arxiv.org/abs/2612.09221) | Sparse attention · Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2612.09221) |
| [AdaSpa](https://arxiv.org/abs/2502.21079) | Sparse attention | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Xia_Training-free_and_Adaptive_Sparse_Attention_for_Efficient_Long_Video_Generation_ICCV_2025_paper.html) |
| [Radial Attention (base)](https://papers.neurips.cc/paper_files/paper/2025/hash/18a367688479c1b08b001584218a4443-Abstract-Conference.html) | Sparse attention | [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/18a367688479c1b08b001584218a4443-Abstract-Conference.html) |
| [Sliding Tile Attention (base)](https://arxiv.org/abs/2502.04507) | Sparse attention | [ICML 2025](https://proceedings.mlr.press/v267/zhang25m.html) |
| [SpargeAttn](https://arxiv.org/abs/2502.18137) | Sparse attention | [ICML 2025](https://proceedings.mlr.press/v267/zhang25ch.html) |
| [Sparse VideoGen](https://proceedings.mlr.press/v267/xi25c.html) | Sparse attention | [ICML 2025](https://proceedings.mlr.press/v267/xi25c.html) |
| [Sparse VideoGen2](https://arxiv.org/abs/2505.18875) | Sparse attention | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/117598) |
| [XAttention](https://arxiv.org/abs/2503.16428) | Sparse attention | [ICML 2025](https://proceedings.mlr.press/v267/xu25ag.html) |
| [Importance-based token merging](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_Importance-Based_Token_Merging_for_Efficient_Image_and_Video_Generation_ICCV_2025_paper.html) | Token merging | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_Importance-Based_Token_Merging_for_Efficient_Image_and_Video_Generation_ICCV_2025_paper.html) |
| [Astraea](https://arxiv.org/abs/2506.05096) | Token pruning · Sparse attention | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008349) |
| [Jenga](https://arxiv.org/abs/2505.16864) | Token pruning · Sparse attention | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/75b2a6632ab7b9196e9cb93750986e45-Abstract-Conference.html) |

#### LLM

| Method | Technique | Publication |
| --- | --- | --- |
| [Lock Settled Tokens](https://arxiv.org/abs/2612.32271) | Adaptive computation · Parallel decoding | [arXiv 2026](https://arxiv.org/abs/2612.32271) |
| [FlashAttention-2](https://arxiv.org/abs/2307.08691) | Efficient attention | [ICLR 2024](https://iclr.cc/virtual/2024/poster/17889) |
| [FlashAttention](https://arxiv.org/abs/2205.14135) | Efficient attention | [NeurIPS 2022](https://neurips.cc/virtual/2022/poster/54008) |
| [H₂O](https://arxiv.org/abs/2306.14048) | Feature caching | [NeurIPS 2023](https://doi.org/10.52202/075280-1506) |
| [Spec-MK](https://arxiv.org/abs/2612.30452) | Inference systems · Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2612.30452) |
| [PagedAttention](https://arxiv.org/abs/2309.06180) | Inference systems | [SOSP 2023](https://doi.org/10.1145/3600006.3613165) |
| [DEFECT](https://arxiv.org/abs/2612.22714) | KV cache compression · Quantization | [AAAI 2027](https://arxiv.org/abs/2612.22714) |
| [FitKV](https://arxiv.org/abs/2612.17470) | KV cache compression | [arXiv 2026](https://arxiv.org/abs/2612.17470) |
| [SnapKV](https://arxiv.org/abs/2404.14469) | KV cache compression | [NeurIPS 2024](https://neurips.cc/virtual/2024/poster/93531) |
| [StreamingLLM](https://arxiv.org/abs/2309.17453) | KV cache compression | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18794) |
| [SurroKV](https://arxiv.org/abs/2612.32638) | KV caching | [ICLR 2027](https://arxiv.org/abs/2612.32638) |
| [TideCache](https://arxiv.org/abs/2612.26137) | KV caching | [AAAI 2027](https://arxiv.org/abs/2612.26137) |
| [Coda](https://arxiv.org/abs/2612.22688) | KV caching · Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2612.22688) |
| [RIPPLE](https://arxiv.org/abs/2612.09434) | Parallel decoding | [arXiv 2026](https://arxiv.org/abs/2612.09434) |
| [Skeleton-of-Thought](https://arxiv.org/abs/2307.15337) | Parallel decoding | [ICLR 2024](https://iclr.cc/virtual/2024/poster/17880) |
| [KIVI](https://arxiv.org/abs/2402.02750) | Quantization · KV cache compression | [ICML 2024](https://proceedings.mlr.press/v235/liu24bz.html) |
| [KVQuant](https://arxiv.org/abs/2401.18079) | Quantization · KV cache compression | [NeurIPS 2024](https://neurips.cc/virtual/2024/poster/96936) |
| [SqueezeLLM](https://arxiv.org/abs/2306.07629) | Quantization | [ICML 2024](https://proceedings.mlr.press/v235/kim24f.html) |
| [GPTQ](https://arxiv.org/abs/2210.17323) | Quantization | [ICLR 2023](https://openreview.net/forum?id=tcbBPnfwxS) |
| [SmoothQuant](https://arxiv.org/abs/2211.10438) | Quantization | [ICML 2023](https://proceedings.mlr.press/v202/xiao23c.html) |
| [Throughput-Optimized Draft Trees](https://arxiv.org/abs/2612.18604) | Speculative decoding | [AAAI 2027](https://arxiv.org/abs/2612.18604) |
| [LoopLattice](https://arxiv.org/abs/2612.33353) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2612.33353) |
| [LoopMax](https://arxiv.org/abs/2612.11533) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2612.11533) |
| [QuotaAccept](https://arxiv.org/abs/2612.31275) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2612.31275) |
| [SPIRIT](https://arxiv.org/abs/2612.08211) | Speculative decoding · Layer skipping | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155523) |
| [WETAP](https://arxiv.org/abs/2612.21876) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2612.21876) |
| [Draft & Verify](https://arxiv.org/abs/2309.08168) | Speculative decoding · Layer and step skipping | [ACL 2024](https://aclanthology.org/2024.acl-long.607/) |
| [Lookahead Decoding](https://arxiv.org/abs/2402.02057) | Speculative decoding · Parallel decoding | [ICML 2024](https://proceedings.mlr.press/v235/fu24a.html) |
| [Speculative decoding](https://arxiv.org/abs/2211.17192) | Speculative decoding | [ICML 2023](https://proceedings.mlr.press/v202/leviathan23a.html) |

</details>

## Training-required

<details>
<summary><strong>Performance improvement</strong></summary>

#### VLA

| Method | Technique | Publication |
| --- | --- | --- |
| [Affordance Steering](https://arxiv.org/abs/2612.35018) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2612.35018) |
| [Feature observers and controllers](https://arxiv.org/abs/2603.05487) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2603.05487) |
| [RoboIRS](https://arxiv.org/abs/2610.04681) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2610.04681) |
| [AfterImage](https://arxiv.org/abs/2612.34384) | Attention intervention | [ICLR 2027](https://arxiv.org/abs/2612.34384) |
| [MPCoT](https://arxiv.org/abs/2606.06245) | Candidate verification | [arXiv 2026](https://arxiv.org/abs/2606.06245) |
| [TapSampling](https://arxiv.org/abs/2605.25547) | Candidate verification | [ICML 2026](https://arxiv.org/abs/2605.25547) |
| [VGAS](https://arxiv.org/abs/2602.07399) | Candidate verification | [IJCAI 2026](https://www.ijcai.org/proceedings/2026/569) |
| [VLA-ATTC](https://arxiv.org/abs/2605.01194) | Candidate verification | [ICML 2026](https://icml.cc/virtual/2026/poster/61157) |
| [RoVer](https://arxiv.org/abs/2510.10975) | Candidate verification | [arXiv 2025](https://arxiv.org/abs/2510.10975) |
| [RoboMonkey](https://arxiv.org/abs/2506.17811) | Candidate verification | [CoRL 2025](https://proceedings.mlr.press/v305/kwok25a.html) |
| [Verify, Act, Distill](https://arxiv.org/abs/2610.14885) | Distillation · Candidate verification | [arXiv 2026](https://arxiv.org/abs/2610.14885) |
| [AM-TEC](https://arxiv.org/abs/2612.07450) | Dynamic routing | [AAAI 2027](https://arxiv.org/abs/2612.07450) |
| [GeoRefiner](https://arxiv.org/abs/2612.16438) | Geometric action guidance | [arXiv 2026](https://arxiv.org/abs/2612.16438) |
| [Align-Then-Steer](https://arxiv.org/abs/2509.02055) | Latent-noise steering | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009354) |
| [UniSteer](https://arxiv.org/abs/2605.10821) | Latent-noise steering | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152531) |
| [RL²-VLA](https://arxiv.org/abs/2607.26991) | Policy composition | [arXiv 2026](https://arxiv.org/abs/2607.26991) |
| [MAP-VLA](https://arxiv.org/abs/2511.09516) | Retrieval-guided prompting | [ICRA 2026](https://doi.org/10.1109/icra57385.2026.11697046) |
| [RA-VLA](https://arxiv.org/abs/2608.25585) | Retrieval-guided prompting | [ICML 2026](https://icml.cc/virtual/2026/poster/60980) |
| [ProgressVLA](https://arxiv.org/abs/2603.27670) | Reward-guided sampling | [arXiv 2026](https://arxiv.org/abs/2603.27670) |
| [EXPLORE](https://arxiv.org/abs/2612.12304) | Test-time adaptation | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153607) |
| [TT-VLA](https://arxiv.org/abs/2601.06748) | Test-time adaptation | [ACL 2026](https://aclanthology.org/2026.acl-long.1863/) |
| [TTT-VLA](https://arxiv.org/abs/2606.03127) | Test-time adaptation | [arXiv 2026](https://arxiv.org/abs/2606.03127) |
| [T²VLA](https://arxiv.org/abs/2606.29892) | Test-time adaptation | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3299) |
| [VANE](https://arxiv.org/abs/2608.09448) | Test-time adaptation | [arXiv 2026](https://arxiv.org/abs/2608.09448) |
| [EVOLVE-VLA](https://arxiv.org/abs/2512.14666) | Test-time adaptation | [arXiv 2025](https://arxiv.org/abs/2512.14666) |
| [Dune](https://arxiv.org/abs/2611.25400) | Test-time optimization | [arXiv 2026](https://arxiv.org/abs/2611.25400) |
| [Cairn](https://arxiv.org/abs/2611.34914) | Trajectory guidance | [arXiv 2026](https://arxiv.org/abs/2611.34914) |
| [CAL-LBLP](https://arxiv.org/abs/2611.39337) | Value guidance / reranking | [arXiv 2026](https://arxiv.org/abs/2611.39337) |
| [V-GPS](https://arxiv.org/abs/2410.13816) | Value guidance / reranking | [CoRL 2024](https://proceedings.mlr.press/v270/nakamoto25a.html) |
| [ForeAct](https://arxiv.org/abs/2602.12322) | Visual foresight conditioning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_ForeAct_Steering_Your_VLA_with_Efficient_Visual_Foresight_Planning_CVPR_2026_paper.html) |

#### WAM

| Method | Technique | Publication |
| --- | --- | --- |
| [RARE](https://arxiv.org/abs/2612.03768) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2612.03768) |
| [WA-LQR](https://arxiv.org/abs/2607.14943) | Activation steering | [arXiv 2026](https://arxiv.org/abs/2607.14943) |
| [Safe-Guard (WAtcher)](https://arxiv.org/abs/2611.34124) | Candidate verification | [arXiv 2026](https://arxiv.org/abs/2611.34124) |
| [World-Coherent Decoding](https://arxiv.org/abs/2609.02159) | Candidate verification | [arXiv 2026](https://arxiv.org/abs/2609.02159) |
| [CKT-WAM](https://arxiv.org/abs/2605.06247) | Distillation | [arXiv 2026](https://arxiv.org/abs/2605.06247) |
| [MECo-WAM](https://arxiv.org/abs/2607.05468) | Distillation | [arXiv 2026](https://arxiv.org/abs/2607.05468) |
| [AMiND](https://arxiv.org/abs/2612.24836) | KV caching · History intervention | [arXiv 2026](https://arxiv.org/abs/2612.24836) |
| [LoRN](https://arxiv.org/abs/2611.23628) | Latent-noise steering | [arXiv 2026](https://arxiv.org/abs/2611.23628) |
| [MIRAI](https://arxiv.org/abs/2612.16972) | Rollout consensus · Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2612.16972) |
| [LoCo-WAM](https://arxiv.org/abs/2611.26853) | Test-time adaptation | [arXiv 2026](https://arxiv.org/abs/2611.26853) |
| [WAM-TTT](https://arxiv.org/abs/2607.06988) | Test-time adaptation | [CoRL 2026](https://openreview.net/forum?id=oX3ErTz3rv) |
| [AuxGeoWAM](https://arxiv.org/abs/2612.21728) | Visual foresight conditioning | [arXiv 2026](https://arxiv.org/abs/2612.21728) |
| [RAS-WAM](https://arxiv.org/abs/2612.18449) | Visual foresight conditioning | [arXiv 2026](https://arxiv.org/abs/2612.18449) |
| [SG-WAM](https://arxiv.org/abs/2608.08839) | Visual foresight conditioning | [arXiv 2026](https://arxiv.org/abs/2608.08839) |
| [MA-WAM](https://arxiv.org/abs/2609.31281) | World-model planning | [arXiv 2026](https://arxiv.org/abs/2609.31281) |

#### VGGT / 3D

| Method | Technique | Publication |
| --- | --- | --- |
| [EventVGGT](https://arxiv.org/abs/2603.09385) | Distillation | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5713) |
| [SFE-VGGT](https://arxiv.org/abs/2609.36929) | Distillation | [arXiv 2026](https://arxiv.org/abs/2609.36929) |
| [DiFF3R](https://arxiv.org/abs/2612.15485) | Geometric refinement | [arXiv 2026](https://arxiv.org/abs/2612.15485) |
| [LingBot-Map 2.0](https://arxiv.org/abs/2611.36099) | Geometric refinement · KV caching | [arXiv 2026](https://arxiv.org/abs/2611.36099) |
| [ZIPP](https://arxiv.org/abs/2612.33552) | Geometric refinement · Bundle adjustment | [arXiv 2026](https://arxiv.org/abs/2612.33552) |
| [PAGE-4D](https://openreview.net/forum?id=Nfmzp5PBzr) | Geometry-guided attention | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009841) |
| [Co-VGGT](https://eccv.ecva.net/virtual/2026/poster/5911) | Loop-closure verification | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5911) |
| [StereoVGGT](https://arxiv.org/abs/2603.29368) | Model composition | [arXiv 2026](https://arxiv.org/abs/2603.29368) |
| [LORE](https://arxiv.org/abs/2612.26849) | Recurrent memory | [arXiv 2026](https://arxiv.org/abs/2612.26849) |
| [AdaVGGT](https://arxiv.org/abs/2612.03732) | Test-time adaptation | [arXiv 2026](https://arxiv.org/abs/2612.03732) |
| [RayTun3R](https://arxiv.org/abs/2607.02711) | Test-time adaptation | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151667) |
| [Self-Geometry](https://arxiv.org/abs/2608.10708) | Test-time adaptation | [arXiv 2026](https://arxiv.org/abs/2608.10708) |
| [VGGT-Align](https://arxiv.org/abs/2608.15260) | Test-time adaptation | [ACM MM 2026](https://doi.org/10.1145/3767308.3836543) |
| [VGGT-Long++](https://arxiv.org/abs/2611.41137) | Test-time adaptation | [arXiv 2026](https://arxiv.org/abs/2611.41137) |
| [LoopT³](https://arxiv.org/abs/2612.03196) | Test-time optimization · Geometric refinement | [arXiv 2026](https://arxiv.org/abs/2612.03196) |
| [StreamTTO](https://arxiv.org/abs/2603.01765) | Test-time optimization | [arXiv 2026](https://arxiv.org/abs/2603.01765) |
| [Test3R](https://arxiv.org/abs/2506.13750) | Test-time optimization | [NeurIPS 2025](https://doi.org/10.52202/085713-3360) |

#### MLLM

| Method | Technique | Publication |
| --- | --- | --- |
| [SaySee](https://arxiv.org/abs/2612.07587) | Activation steering · Guided decoding | [AAAI 2027](https://arxiv.org/abs/2612.07587) |
| [AutoSteer](https://arxiv.org/abs/2507.13255) | Activation steering | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.41/) |
| [AVIS](https://arxiv.org/abs/2606.11576) | Adaptive self-consistency | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150182) |
| [COHPB](https://arxiv.org/abs/2612.22157) | Attention intervention | [AAAI 2027](https://arxiv.org/abs/2612.22157) |
| [Dynamic Attention Calibration](https://arxiv.org/abs/2502.01969) | Attention intervention | [arXiv 2025](https://arxiv.org/abs/2502.01969) |
| [Decoupling Contrastive Decoding](https://arxiv.org/abs/2504.08809) | Contrastive decoding | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/118235) |
| [StreamDuo](https://arxiv.org/abs/2612.26075) | Distillation | [arXiv 2026](https://arxiv.org/abs/2612.26075) |
| [TTAdapt](https://arxiv.org/abs/2510.03574) | Test-time adaptation | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007164) |

#### Video generation

| Method | Technique | Publication |
| --- | --- | --- |
| [DECODE](https://arxiv.org/abs/2612.18615) | Distillation | [arXiv 2026](https://arxiv.org/abs/2612.18615) |
| [JAG](https://arxiv.org/abs/2612.21014) | Distillation · Recurrent memory | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154561) |
| [MultiLive](https://arxiv.org/abs/2612.33958) | Distillation | [arXiv 2026](https://arxiv.org/abs/2612.33958) |
| [PALA](https://arxiv.org/abs/2612.11706) | Reward-guided sampling | [arXiv 2026](https://arxiv.org/abs/2612.11706) |

#### LLM

| Method | Technique | Publication |
| --- | --- | --- |
| [SPAS](https://arxiv.org/abs/2612.21710) | Activation steering | [AAAI 2027](https://arxiv.org/abs/2612.21710) |

</details>

<details>
<summary><strong>Acceleration</strong></summary>

#### VLA

| Method | Technique | Publication |
| --- | --- | --- |
| [FibVLA](https://arxiv.org/abs/2607.29596) | Action chunking · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2607.29596) |
| [Mixture of Horizons](https://arxiv.org/abs/2511.19433) | Action chunking · Parallel decoding | [ICML 2026](https://icml.cc/virtual/2026/poster/66600) |
| [WeavePace](https://arxiv.org/abs/2612.33332) | Action chunking | [arXiv 2026](https://arxiv.org/abs/2612.33332) |
| [FAST action tokenizer](https://arxiv.org/abs/2501.09747) | Action tokenization | [arXiv 2025](https://arxiv.org/abs/2501.09747) |
| [FASTer](https://arxiv.org/abs/2512.04952) | Action tokenization | [arXiv 2025](https://arxiv.org/abs/2512.04952) |
| [OmniSAT](https://arxiv.org/abs/2510.09667) | Action tokenization | [arXiv 2025](https://arxiv.org/abs/2510.09667) |
| [FASTER](https://arxiv.org/abs/2603.19199) | Adaptive sampling · Asynchronous execution | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/156001) |
| [WM4VLA](https://arxiv.org/abs/2612.17132) | Asynchronous execution · Feature forecasting | [arXiv 2026](https://arxiv.org/abs/2612.17132) |
| [FiS-VLA](https://arxiv.org/abs/2506.01953) | Asynchronous execution | [arXiv 2025](https://arxiv.org/abs/2506.01953) |
| [AWARE](https://arxiv.org/abs/2612.05733) | Distillation · Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2612.05733) |
| [Fast-ThinkAct](https://arxiv.org/abs/2601.09708) | Distillation · Latent reasoning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_Fast-ThinkAct_Efficient_Vision-Language-Action_Reasoning_via_Verbalizable_Latent_Planning_CVPR_2026_paper.html) |
| [Hidden-state recovery for pruned VLAs](https://arxiv.org/abs/2609.19579) | Distillation · Layer skipping | [arXiv 2026](https://arxiv.org/abs/2609.19579) |
| [Shallow-π](https://arxiv.org/abs/2601.20262) | Distillation · Layer skipping | [IROS 2026](https://doi.org/10.1109/IROS61738.2026.11776376) |
| [SnapFlow](https://arxiv.org/abs/2604.05656) | Distillation · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2604.05656) |
| [ActDistill](https://arxiv.org/abs/2511.18082) | Distillation | [arXiv 2025](https://arxiv.org/abs/2511.18082) |
| [SP-VLA](https://arxiv.org/abs/2506.12723) | Dynamic routing · Token pruning | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009455) |
| [AVA-VLA](https://arxiv.org/abs/2606.15099) | Early exit · Latent reasoning | [ICML 2026](https://icml.cc/virtual/2026/poster/61571) |
| [LoopVLA](https://arxiv.org/abs/2605.09948) | Early exit · Latent reasoning | [arXiv 2026](https://arxiv.org/abs/2605.09948) |
| [DeeR-VLA](https://arxiv.org/abs/2411.02359) | Early exit | [NeurIPS 2024](https://neurips.cc/virtual/2024/poster/95242) |
| [MambaAct](https://arxiv.org/abs/2610.22951) | Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2610.22951) |
| [TurboVLA](https://arxiv.org/abs/2607.27205) | Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2607.27205) |
| [VLA-Adapter](https://arxiv.org/abs/2509.09372) | Efficient architecture | [AAAI 2026](https://doi.org/10.1609/aaai.v40i22.38931) |
| [HyperVLA](https://arxiv.org/abs/2510.04898) | Efficient architecture | [arXiv 2025](https://arxiv.org/abs/2510.04898) |
| [SmolVLA](https://arxiv.org/abs/2506.01844) | Efficient architecture · Asynchronous execution | [arXiv 2025](https://arxiv.org/abs/2506.01844) |
| [TinyVLA](https://arxiv.org/abs/2409.12514) | Efficient architecture | [IEEE RA-L 2025](https://doi.org/10.1109/LRA.2025.3544909) |
| [Learnable Adaptive Caching](https://arxiv.org/abs/2602.00686) | Feature caching · Dynamic routing | [arXiv 2026](https://arxiv.org/abs/2602.00686) |
| [CF-VLA](https://arxiv.org/abs/2604.24622) | Few-step sampling | [ACM MM 2026](https://doi.org/10.1145/3767308.3836126) |
| [One-Step VLA (noise-biased training)](https://arxiv.org/abs/2606.05737) | Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2606.05737) |
| [KV-Efficient VLA](https://arxiv.org/abs/2509.21354) | KV cache compression | [arXiv 2025](https://arxiv.org/abs/2509.21354) |
| [Efficient Embodied Reasoning](https://arxiv.org/abs/2505.08243) | Latent reasoning | [CoRL 2025](https://proceedings.mlr.press/v305/chen25a.html) |
| [MoLe-VLA](https://arxiv.org/abs/2503.20384) | Layer skipping | [AAAI 2026](https://doi.org/10.1609/aaai.v40i22.38945) |
| [FLOWER](https://arxiv.org/abs/2509.04996) | Layer skipping · Efficient architecture | [CoRL 2025](https://arxiv.org/abs/2509.04996) |
| [BlockVLA](https://arxiv.org/abs/2605.13382) | Parallel decoding · KV caching | [arXiv 2026](https://arxiv.org/abs/2605.13382) |
| [Discrete Diffusion VLA](https://arxiv.org/abs/2508.20072) | Parallel decoding | [ICML 2026](https://icml.cc/virtual/2026/poster/62902) |
| [CEED-VLA](https://arxiv.org/abs/2506.13725) | Parallel decoding · Early exit | [arXiv 2025](https://arxiv.org/abs/2506.13725) |
| [OpenVLA-OFT](https://arxiv.org/abs/2502.19645) | Parallel decoding · Action chunking | [RSS 2025](https://arxiv.org/abs/2502.19645) |
| [BitVLA](https://arxiv.org/abs/2506.07530) | Quantization · Distillation | [CoRL 2026](https://openreview.net/forum?id=mHCqiRUiHi) |
| [Two Bits per Weight, One Demo per Task](https://arxiv.org/abs/2611.41603) | Quantization · Distillation | [arXiv 2026](https://arxiv.org/abs/2611.41603) |
| [SARA-RT](https://arxiv.org/abs/2312.01990) | Sparse attention | [ICRA 2024](https://doi.org/10.1109/icra57147.2024.10611597) |
| [TrailBlazer-R](https://arxiv.org/abs/2611.36064) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2611.36064) |
| [Trailblazer](https://arxiv.org/abs/2612.01806) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2612.01806) |
| [VSpark](https://arxiv.org/abs/2611.22666) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2611.22666) |
| [Spec-VLA](https://arxiv.org/abs/2507.22424) | Speculative decoding | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1367/) |
| [Compressor-VLA](https://arxiv.org/abs/2511.18950) | Token merging | [arXiv 2025](https://arxiv.org/abs/2511.18950) |
| [APS-VLA](https://arxiv.org/abs/2611.13030) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2611.13030) |
| [BFA++](https://arxiv.org/abs/2602.20566) | Token pruning | [IEEE RA-L 2026](https://doi.org/10.1109/lra.2026.3673974) |
| [GridS](https://arxiv.org/abs/2605.11817) | Token pruning | [ICML 2026](https://icml.cc/virtual/2026/poster/65010) |
| [POKE](https://arxiv.org/abs/2611.21033) | Token pruning · Distillation | [arXiv 2026](https://arxiv.org/abs/2611.21033) |
| [SeamPrune](https://arxiv.org/abs/2612.25979) | Token pruning · Distillation | [arXiv 2026](https://arxiv.org/abs/2612.25979) |
| [SemanticVLA](https://arxiv.org/abs/2511.10518) | Token pruning | [AAAI 2026](https://doi.org/10.1609/aaai.v40i22.38904) |
| [VLA-ACL](https://arxiv.org/abs/2610.08133) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2610.08133) |
| [CogVLA](https://arxiv.org/abs/2508.21046) | Token pruning · Parallel decoding | [NeurIPS 2025](https://arxiv.org/abs/2508.21046) |
| [FocalRoute](https://arxiv.org/abs/2612.16444) | Token pruning and merging · Dynamic routing | [arXiv 2026](https://arxiv.org/abs/2612.16444) |
| [LightVLA](https://arxiv.org/abs/2509.12594) | Token pruning and merging | [ICRA 2026](https://github.com/LiAutoAD/LightVLA) |
| [SPAR](https://arxiv.org/abs/2610.26487) | Weight pruning | [arXiv 2026](https://arxiv.org/abs/2610.26487) |

#### WAM

| Method | Technique | Publication |
| --- | --- | --- |
| [AdaWAM](https://arxiv.org/abs/2606.07089) | Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2606.07089) |
| [Bind-WAM](https://arxiv.org/abs/2611.15368) | Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2611.15368) |
| [DyWAM](https://arxiv.org/abs/2612.01719) | Adaptive computation · Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.01719) |
| [FFDC](https://arxiv.org/abs/2605.06222) | Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2605.06222) |
| [FlexWAM](https://arxiv.org/abs/2611.30024) | Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2611.30024) |
| [KIWI](https://arxiv.org/abs/2612.08995) | Adaptive computation · Visual foresight conditioning | [arXiv 2026](https://arxiv.org/abs/2612.08995) |
| [TempoWAM](https://arxiv.org/abs/2608.09492) | Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2608.09492) |
| [AHA-WAM](https://arxiv.org/abs/2606.09811) | Asynchronous execution · KV caching | [arXiv 2026](https://arxiv.org/abs/2606.09811) |
| [Asynchronous WAM execution (prefix conditioning)](https://arxiv.org/abs/2608.01880) | Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2608.01880) |
| [DualWAM](https://arxiv.org/abs/2609.24868) | Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2609.24868) |
| [GlanceWAM](https://arxiv.org/abs/2608.23927) | Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2608.23927) |
| [Rolling-WAM](https://arxiv.org/abs/2609.30247) | Asynchronous execution · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2609.30247) |
| [X-WAM](https://arxiv.org/abs/2604.26694) | Asynchronous execution · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2604.26694) |
| [Anchored Path Matching](https://arxiv.org/abs/2611.22592) | Distillation · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2611.22592) |
| [DriftWAM](https://arxiv.org/abs/2611.33797) | Distillation · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2611.33797) |
| [Flash-WAM](https://arxiv.org/abs/2606.05254) | Distillation · Layer and step skipping | [arXiv 2026](https://arxiv.org/abs/2606.05254) |
| [LeanWAM (latent student)](https://arxiv.org/abs/2611.31740) | Distillation · Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2611.31740) |
| [LoopedWAM-E](https://arxiv.org/abs/2611.25595) | Distillation · Early exit | [arXiv 2026](https://arxiv.org/abs/2611.25595) |
| [OSWAM](https://arxiv.org/abs/2610.35850) | Distillation · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2610.35850) |
| [RealtimeWAM (one-step asynchronous)](https://arxiv.org/abs/2610.06617) | Distillation · Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2610.06617) |
| [S-VAM](https://arxiv.org/abs/2603.16195) | Distillation · Few-step sampling | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3407) |
| [PAD-WAM](https://arxiv.org/abs/2612.14844) | Dynamic routing · Visual foresight conditioning | [arXiv 2026](https://arxiv.org/abs/2612.14844) |
| [WE-Dream](https://arxiv.org/abs/2612.10741) | Dynamic routing | [arXiv 2026](https://arxiv.org/abs/2612.10741) |
| [Looped-WAM (adaptive depth)](https://arxiv.org/abs/2611.36219) | Early exit · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2611.36219) |
| [Faster-WAM (single-layer action head)](https://arxiv.org/abs/2608.02365) | Efficient architecture | [ICLR 2027](https://teamfasterwam.github.io/Faster-WAM/) |
| [AR-WAM](https://arxiv.org/abs/2611.21851) | Efficient architecture · Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2611.21851) |
| [BiWAM](https://arxiv.org/abs/2612.01138) | Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2612.01138) |
| [Efficient-WAM](https://arxiv.org/abs/2606.10040) | Efficient architecture · Layer and step skipping | [arXiv 2026](https://arxiv.org/abs/2606.10040) |
| [Fast-WAM](https://arxiv.org/abs/2603.16666) | Efficient architecture · Action chunking | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149922) |
| [Faster-WAM (sparse future conditioning)](https://arxiv.org/abs/2608.04404) | Efficient architecture · KV caching | [arXiv 2026](https://arxiv.org/abs/2608.04404) |
| [FlowPilot](https://arxiv.org/abs/2608.00635) | Efficient architecture · Latent world modeling | [IEEE RA-L 2026](https://arxiv.org/abs/2608.00635) |
| [Light-WAM](https://arxiv.org/abs/2606.08242) | Efficient architecture · Parallel decoding | [CoRL 2026](https://openreview.net/forum?id=kB0KO1Wife) |
| [Metis](https://arxiv.org/abs/2606.15869) | Efficient architecture · Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2606.15869) |
| [TurboWAM](https://arxiv.org/abs/2610.33941) | Efficient architecture · Adaptive computation | [arXiv 2026](https://arxiv.org/abs/2610.33941) |
| [1Step-WAM](https://arxiv.org/abs/2610.15625) | Few-step sampling · Parallel decoding | [arXiv 2026](https://arxiv.org/abs/2610.15625) |
| [Drift-WAM](https://arxiv.org/abs/2612.29867) | Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2612.29867) |
| [EdgeWAM](https://arxiv.org/abs/2612.08581) | Few-step sampling · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2612.08581) |
| [L1FT](https://arxiv.org/abs/2612.27170) | Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2612.27170) |
| [Simple-WAM](https://arxiv.org/abs/2609.34981) | Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2609.34981) |
| [SwiftWAM](https://arxiv.org/abs/2612.29342) | Few-step sampling · Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2612.29342) |
| [VITA-WAM](https://arxiv.org/abs/2611.31195) | Few-step sampling · Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2611.31195) |
| [DuplexWAM](https://arxiv.org/abs/2612.20826) | KV caching · Recurrent memory | [arXiv 2026](https://arxiv.org/abs/2612.20826) |
| [ImageWAM](https://arxiv.org/abs/2606.19531) | KV caching · Latent world modeling | [CoRL 2026](https://openreview.net/forum?id=ntHuqgjrgs) |
| [CoLa-WAM](https://arxiv.org/abs/2612.26488) | Latent compression · Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2612.26488) |
| [RAPID-WAM](https://arxiv.org/abs/2612.08628) | Latent compression · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2612.08628) |
| [DINO-WAM](https://arxiv.org/abs/2611.41489) | Latent world modeling · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2611.41489) |
| [G0.7](https://arxiv.org/abs/2611.31822) | Latent world modeling · Memory compression | [arXiv 2026](https://arxiv.org/abs/2611.31822) |
| [GaLaDrive](https://arxiv.org/abs/2612.22137) | Latent world modeling · Latent compression | [arXiv 2026](https://arxiv.org/abs/2612.22137) |
| [GigaWorld-Policy](https://arxiv.org/abs/2603.17240) | Latent world modeling · Efficient architecture | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4887) |
| [LAWA](https://arxiv.org/abs/2608.24882) | Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2608.24882) |
| [La-JEPA](https://arxiv.org/abs/2611.08156) | Latent world modeling · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2611.08156) |
| [LaWAM](https://arxiv.org/abs/2606.15768) | Latent world modeling | [CoRL 2026](https://arxiv.org/abs/2606.15768) |
| [MoWAM](https://arxiv.org/abs/2609.20709) | Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2609.20709) |
| [SLAP](https://arxiv.org/abs/2612.24777) | Latent world modeling · Latent compression | [arXiv 2026](https://arxiv.org/abs/2612.24777) |
| [SV-WAM](https://arxiv.org/abs/2609.03602) | Latent world modeling · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2609.03602) |
| [WAM4D](https://arxiv.org/abs/2606.14048) | Latent world modeling · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2606.14048) |
| [iWAM](https://arxiv.org/abs/2611.33141) | Latent world modeling · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2611.33141) |
| [CliffStop+R](https://arxiv.org/abs/2612.02072) | Layer skipping · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2612.02072) |
| [FGA-WAM](https://arxiv.org/abs/2612.12151) | Layer skipping · Feature caching | [arXiv 2026](https://arxiv.org/abs/2612.12151) |
| [MemE-WAM](https://arxiv.org/abs/2612.03426) | Memory compression | [arXiv 2026](https://arxiv.org/abs/2612.03426) |
| [MemoryWAM](https://arxiv.org/abs/2606.20562) | Memory compression | [arXiv 2026](https://arxiv.org/abs/2606.20562) |
| [M²-WAM](https://arxiv.org/abs/2611.33710) | Memory compression | [arXiv 2026](https://arxiv.org/abs/2611.33710) |
| [SANA-Robot](https://arxiv.org/abs/2611.28943) | Memory compression · Asynchronous execution | [arXiv 2026](https://arxiv.org/abs/2611.28943) |
| [SReWAM](https://arxiv.org/abs/2611.36798) | Memory compression · Test-time optimization | [arXiv 2026](https://arxiv.org/abs/2611.36798) |
| [Streaming visual memory](https://arxiv.org/abs/2611.40433) | Memory compression · KV caching | [arXiv 2026](https://arxiv.org/abs/2611.40433) |
| [SteerQuant](https://arxiv.org/abs/2609.39056) | Quantization | [arXiv 2026](https://arxiv.org/abs/2609.39056) |
| [WorldMemory](https://arxiv.org/abs/2612.18403) | Recurrent memory · Latent world modeling | [arXiv 2026](https://arxiv.org/abs/2612.18403) |
| [Progressive Sparse Forcing](https://arxiv.org/abs/2612.30683) | Sparse attention · Dynamic routing | [ICLR 2027](https://arxiv.org/abs/2612.30683) |
| [SpecWAM](https://arxiv.org/abs/2612.05210) | Speculative inference · Distillation | [arXiv 2026](https://arxiv.org/abs/2612.05210) |

#### VGGT / 3D

| Method | Technique | Publication |
| --- | --- | --- |
| [Lite3R](https://arxiv.org/abs/2605.11354) | Distillation | [arXiv 2026](https://arxiv.org/abs/2605.11354) |
| [Zebra3D (post-trained)](https://arxiv.org/abs/2610.12727) | Distillation | [arXiv 2026](https://arxiv.org/abs/2610.12727) |
| [eVGGT](https://arxiv.org/abs/2509.15880) | Distillation | [IROS 2026](https://arxiv.org/abs/2509.15880) |
| [VGGT-Prime](https://arxiv.org/abs/2609.23733) | Dynamic routing | [AAAI 2027](https://arxiv.org/abs/2609.23733) |
| [SensitiveSplat](https://arxiv.org/abs/2612.21270) | Efficient architecture | [AAAI 2027](https://arxiv.org/abs/2612.21270) |
| [D4RT](https://arxiv.org/abs/2512.08924) | Efficient architecture | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Efficiently_Reconstructing_Dynamic_Scenes_One_D4RT_at_a_Time_CVPR_2026_paper.html) |
| [FlashVGGT](https://arxiv.org/abs/2512.01540) | Efficient architecture | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_FlashVGGT_Efficient_and_Scalable_Visual_Geometry_Transformers_with_Compressed_Descriptor_CVPR_2026_paper.html) |
| [HD-VGGT](https://arxiv.org/abs/2603.27222) | Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2603.27222) |
| [ReDT](https://arxiv.org/abs/2610.25517) | Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2610.25517) |
| [STream3R](https://arxiv.org/abs/2508.10893) | Efficient architecture | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009487) |
| [StreamVGGT](https://arxiv.org/abs/2507.11539) | Efficient architecture · Feature caching · Distillation | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011495) |
| [VGGM-Nexus](https://arxiv.org/abs/2612.22103) | Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2612.22103) |
| [VGGT-Ω](https://arxiv.org/abs/2605.15195) | Efficient architecture | [CVPR 2026](https://arxiv.org/abs/2605.15195) |
| [VGGT-μ](https://arxiv.org/abs/2611.36151) | Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2611.36151) |
| [LingBot-Map](https://arxiv.org/abs/2604.14141) | KV cache compression | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3493) |
| [Fast3R](https://arxiv.org/abs/2501.13928) | Parallel reconstruction | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Fast3R_Towards_3D_Reconstruction_of_1000_Images_in_One_Forward_CVPR_2025_paper.html) |
| [FGQ](https://arxiv.org/abs/2605.15828) | Quantization | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151378) |
| [QuantStream3D](https://arxiv.org/abs/2611.27901) | Quantization | [arXiv 2026](https://arxiv.org/abs/2611.27901) |
| [Delta3R](https://arxiv.org/abs/2612.31363) | Recurrent memory · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2612.31363) |
| [LinearVGGT](https://arxiv.org/abs/2611.33650) | Recurrent memory | [arXiv 2026](https://arxiv.org/abs/2611.33650) |
| [Mamba-VGGT](https://arxiv.org/abs/2605.17478) | Recurrent memory | [arXiv 2026](https://arxiv.org/abs/2605.17478) |
| [ReMemSplat](https://arxiv.org/abs/2612.17335) | Recurrent memory · Retrieval | [arXiv 2026](https://arxiv.org/abs/2612.17335) |
| [TTT-Drive](https://arxiv.org/abs/2612.04347) | Recurrent memory · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2612.04347) |
| [ZipMap](https://arxiv.org/abs/2603.04385) | Recurrent memory | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jin_ZipMap_Linear-Time_Stateful_3D_Reconstruction_via_Test-Time_Training_CVPR_2026_paper.html) |
| [CUT3R](https://arxiv.org/abs/2501.12387) | Recurrent memory | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Continuous_3D_Perception_Model_with_Persistent_State_CVPR_2025_paper.html) |
| [Point3R](https://openreview.net/forum?id=yk1iqV9Etr) | Recurrent memory | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/115114) |
| [Calibrated BC attention](https://arxiv.org/abs/2610.09274) | Sparse attention | [IJCNN 2026](https://arxiv.org/abs/2610.09274) |
| [LoG-VGGT](https://arxiv.org/abs/2609.21437) | Sparse attention | [arXiv 2026](https://arxiv.org/abs/2609.21437) |
| [TurboVGGT](https://arxiv.org/abs/2605.14315) | Sparse attention | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151960) |
| [WorldMirror 3](https://arxiv.org/abs/2612.30758) | Sparse attention · Efficient architecture | [arXiv 2026](https://arxiv.org/abs/2612.30758) |
| [VGG-T³](https://arxiv.org/abs/2602.23361) | Test-time optimization | [CVPR 2026](https://arxiv.org/abs/2602.23361) |
| [PrePARE (PaceVGGT)](https://arxiv.org/abs/2605.08371) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2605.08371) |
| [Co-Me](https://arxiv.org/abs/2511.14751) | Token pruning and merging · Distillation | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Co-Me_Confidence_Guided_Token_Merging_for_Visual_Geometric_Transformers_CVPR_2026_paper.html) |

#### MLLM

| Method | Technique | Publication |
| --- | --- | --- |
| [ERGO](https://arxiv.org/abs/2509.21991) | Adaptive resolution | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008298) |
| [ViCO](https://arxiv.org/abs/2510.12793) | Adaptive resolution · Learned visual projection | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150712) |
| [VisionThink](https://arxiv.org/abs/2507.13348) | Adaptive resolution | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/118060) |
| [ResiSight](https://arxiv.org/abs/2612.16368) | Distillation · Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.16368) |
| [VoCo-LLaMA](https://arxiv.org/pdf/2406.12275) | Distillation | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ye_VoCo-LLaMA_Towards_Vision_Compression_with_Large_Language_Models_CVPR_2025_paper.html) |
| [p-MoD](https://arxiv.org/pdf/2412.04449) | Dynamic routing | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_p-MoD_Building_Mixture-of-Depths_MLLMs_via_Progressive_Ratio_Decay_ICCV_2025_paper.html) |
| [FastVLM (FastViTHD)](https://openaccess.thecvf.com/content/CVPR2025/html/Vasu_FastVLM_Efficient_Vision_Encoding_for_Vision_Language_Models_CVPR_2025_paper.html) | Efficient vision encoding | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Vasu_FastVLM_Efficient_Vision_Encoding_for_Vision_Language_Models_CVPR_2025_paper.html) |
| [ConvLLaVA](https://arxiv.org/abs/2405.15738) | Efficient vision encoding | [arXiv 2024](https://arxiv.org/abs/2405.15738) |
| [Frame-Voyager](https://arxiv.org/abs/2410.03226) | Frame selection | [ICLR 2025](https://iclr.cc/virtual/2025/poster/30004) |
| [M-LLM frame selection](https://openaccess.thecvf.com/content/CVPR2025/html/Hu_M-LLM_Based_Video_Frame_Selection_for_Efficient_Video_Understanding_CVPR_2025_paper.html) | Frame selection | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Hu_M-LLM_Based_Video_Frame_Selection_for_Efficient_Video_Understanding_CVPR_2025_paper.html) |
| [StreamingVLM](https://arxiv.org/abs/2510.09608) | KV cache compression · Efficient architecture | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008145) |
| [Video-XL](https://arxiv.org/pdf/2409.14485) | KV cache compression | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Shu_Video-XL_Extra-Long_Vision_Language_Model_for_Hour-Scale_Video_Understanding_CVPR_2025_paper.html) |
| [EfficientStream](https://arxiv.org/abs/2612.17232) | KV caching · Inference systems | [arXiv 2026](https://arxiv.org/abs/2612.17232) |
| [HiDrop](https://arxiv.org/abs/2602.23699) | Layer skipping | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011723) |
| [Braco](https://arxiv.org/abs/2609.35232) | Learned visual projection | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151663) |
| [Dynamic-VLM](https://arxiv.org/abs/2412.09530) | Learned visual projection | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_Dynamic-VLM_Simple_Dynamic_Visual_Token_Compression_for_VideoLLM_ICCV_2025_paper.html) |
| [PVC](https://arxiv.org/abs/2412.09613) | Learned visual projection · Token pruning and merging | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_PVC_Progressive_Visual_Token_Compression_for_Unified_Image_and_Video_CVPR_2025_paper.html) |
| [Honeybee](https://arxiv.org/abs/2312.06742) | Learned visual projection | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Cha_Honeybee_Locality-enhanced_Projector_for_Multimodal_LLM_CVPR_2024_paper.html) |
| [LLaMA-VID](https://arxiv.org/abs/2311.17043) | Learned visual projection | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6290_ECCV_2024_paper.php) |
| [BLIP-2](https://proceedings.mlr.press/v202/li23q.html) | Learned visual projection | [ICML 2023](https://proceedings.mlr.press/v202/li23q.html) |
| [QuRe](https://arxiv.org/abs/2612.12571) | Model pruning · Distillation | [arXiv 2026](https://arxiv.org/abs/2612.12571) |
| [VideoNSA](https://arxiv.org/abs/2510.02295) | Sparse attention | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006481) |
| [CATS](https://neurips.cc/virtual/2026/poster/154883) | Speculative decoding · Distillation | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154883) |
| [LinearSpec](https://arxiv.org/abs/2612.02985) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2612.02985) |
| [LoFT](https://arxiv.org/abs/2612.34850) | Speculative decoding · Distillation | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152441) |
| [MMFlash](https://arxiv.org/abs/2611.18482) | Speculative decoding | [arXiv 2026](https://arxiv.org/abs/2611.18482) |
| [SpecFLASH](https://arxiv.org/abs/2505.12728) | Speculative decoding | [ACM MM 2026](https://doi.org/10.1145/3767308.3835955) |
| [MSD](https://arxiv.org/abs/2505.14260) | Speculative decoding | [arXiv 2025](https://arxiv.org/abs/2505.14260) |
| [SpecVLM (elastic compressor)](https://arxiv.org/abs/2509.11815) | Speculative decoding | [arXiv 2025](https://arxiv.org/abs/2509.11815) |
| [ViSpec](https://arxiv.org/abs/2509.15235) | Speculative decoding · Learned visual projection | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/115277) |
| [HTC-VLM](https://arxiv.org/abs/2512.08240) | Token compression | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Hybrid_Token_Compression_for_Vision-Language_Models_CVPR_2026_paper.html) |
| [Ansight](https://arxiv.org/abs/2612.29796) | Token pruning · Distillation | [ICLR 2027](https://arxiv.org/abs/2612.29796) |
| [DiFiT](https://arxiv.org/abs/2611.15069) | Token pruning · Distillation | [arXiv 2026](https://arxiv.org/abs/2611.15069) |
| [FocusUI](https://arxiv.org/abs/2601.03928) | Token pruning | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Ouyang_FocusUI_Efficient_UI_Grounding_via_Position-Preserving_Visual_Token_Selection_CVPR_2026_paper.html) |
| [LearnPruner](https://arxiv.org/abs/2604.23950) | Token pruning | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10010731) |
| [Puget](https://arxiv.org/abs/2612.19674) | Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.19674) |
| [DUET-VLM](https://arxiv.org/abs/2602.18846) | Token pruning and merging | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Singh_DUET-VLM_Dual_stage_Unified_Efficient_Token_reduction_for_VLM_Training_CVPR_2026_paper.html) |
| [EvoComp](https://arxiv.org/abs/2604.17087) | Token pruning and merging | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Song_EvoComp_Learning_Visual_Token_Compression_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html) |
| [VideoChat-Flash](https://arxiv.org/abs/2501.00574) | Token pruning and merging | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009941) |
| [ATP-LLaVA](https://openaccess.thecvf.com/content/CVPR2025/html/Ye_ATP-LLaVA_Adaptive_Token_Pruning_for_Large_Vision_Language_Models_CVPR_2025_paper.html) | Token pruning and merging | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ye_ATP-LLaVA_Adaptive_Token_Pruning_for_Large_Vision_Language_Models_CVPR_2025_paper.html) |
| [LLaVA-Mini](https://arxiv.org/abs/2501.03895) | Token pruning and merging · Efficient architecture | [ICLR 2025](https://arxiv.org/abs/2501.03895) |
| [TokenPacker](https://arxiv.org/abs/2407.02392) | Token pruning and merging · Efficient architecture | [IJCV 2025](https://doi.org/10.1007/s11263-025-02491-7) |
| [EfficientLLaVA](https://arxiv.org/abs/2503.15369) | Weight pruning | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Liang_EfficientLLaVA_Generalizable_Auto-Pruning_for_Large_Vision-language_Models_CVPR_2025_paper.html) |
| [UPop](https://arxiv.org/abs/2301.13741) | Weight pruning | [ICML 2023](https://proceedings.mlr.press/v202/shi23e.html) |

#### Video generation

| Method | Technique | Publication |
| --- | --- | --- |
| [Adaptive Video Distillation](https://arxiv.org/abs/2603.21864) | Distillation · Few-step sampling | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/You_Adaptive_Video_Distillation_Mitigating_Oversaturation_and_Temporal_Collapse_in_Few-Step_CVPR_2026_paper.html) |
| [AnyFlow](https://arxiv.org/abs/2605.13724) | Distillation · Few-step sampling | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/5144) |
| [BLADE](https://arxiv.org/abs/2508.10774) | Distillation · Sparse attention | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009809) |
| [Causal Forcing](https://arxiv.org/abs/2602.02214) | Distillation · Efficient architecture | [ICML 2026](https://icml.cc/virtual/2026/poster/65646) |
| [Causal PDD](https://arxiv.org/abs/2612.27215) | Distillation · KV cache compression | [arXiv 2026](https://arxiv.org/abs/2612.27215) |
| [DDMD-V](https://arxiv.org/abs/2612.06298) | Distillation · Few-step sampling | [arXiv 2026](https://arxiv.org/abs/2612.06298) |
| [Diagonal Distillation](https://arxiv.org/abs/2603.09488) | Distillation | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009003) |
| [FlashMotion](https://openaccess.thecvf.com/content/CVPR2026/html/Li_FlashMotion_Few-Step_Controllable_Video_Generation_with_Trajectory_Guidance_CVPR_2026_paper.html) | Distillation · Few-step sampling | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_FlashMotion_Few-Step_Controllable_Video_Generation_with_Trajectory_Guidance_CVPR_2026_paper.html) |
| [Phased DMD](https://arxiv.org/abs/2510.27684) | Distillation · Few-step sampling | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_Phased_DMD_Few-step_Distribution_Matching_Distillation_via_Score_Matching_within_CVPR_2026_paper.html) |
| [Reward Forcing](https://arxiv.org/abs/2512.04678) | Distillation · KV caching | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_Reward_Forcing_Efficient_Streaming_Video_Generation_with_Rewarded_Distribution_Matching_CVPR_2026_paper.html) |
| [Rolling Forcing](https://arxiv.org/abs/2509.25161) | Distillation · KV caching · Step reduction | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10010326) |
| [SGMD](https://arxiv.org/abs/2605.30116) | Distillation | [ICML 2026](https://icml.cc/virtual/2026/poster/61821) |
| [StreamDiT](https://openaccess.thecvf.com/content/CVPR2026/html/Kodaira_StreamDiT_Real-Time_Streaming_Text-to-Video_Generation_CVPR_2026_paper.html) | Distillation · Parallel inference | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Kodaira_StreamDiT_Real-Time_Streaming_Text-to-Video_Generation_CVPR_2026_paper.html) |
| [Transition Matching Distillation](https://arxiv.org/abs/2601.09881) | Distillation | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Nie_Transition_Matching_Distillation_for_Fast_Video_Generation_CVPR_2026_paper.html) |
| [VDOT](https://arxiv.org/abs/2512.06802) | Distillation · Few-step sampling | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_VDOT_Efficient_Unified_Video_Creation_via_Optimal_Transport_Distillation_CVPR_2026_paper.html) |
| [Adversarial Post-Training](https://proceedings.mlr.press/v267/lin25m.html) | Distillation · Few-step sampling | [ICML 2025](https://proceedings.mlr.press/v267/lin25m.html) |
| [CausVid](https://arxiv.org/abs/2412.07772) | Distillation · Efficient architecture | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yin_From_Slow_Bidirectional_to_Fast_Autoregressive_Video_Diffusion_Models_CVPR_2025_paper.html) |
| [DOLLAR](https://arxiv.org/abs/2412.15689) | Distillation · Few-step sampling | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Ding_DOLLAR_Few-Step_Video_Generation_via_Distillation_and_Latent_Reward_Optimization_ICCV_2025_paper.html) |
| [OSV](https://openaccess.thecvf.com/content/CVPR2025/html/Mao_OSV_One_Step_is_Enough_for_High-Quality_Image_to_Video_CVPR_2025_paper.html) | Distillation · Few-step sampling | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Mao_OSV_One_Step_is_Enough_for_High-Quality_Image_to_Video_CVPR_2025_paper.html) |
| [Self Forcing](https://arxiv.org/abs/2506.08009) | Distillation · Efficient architecture | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f4823f831af67a3ef15e41a85434422a-Abstract-Conference.html) |
| [T2V-Turbo-v2](https://arxiv.org/abs/2410.05677) | Distillation · Step reduction | [ICLR 2025](https://iclr.cc/virtual/2025/poster/30564) |
| [Turbo2K](https://openaccess.thecvf.com/content/ICCV2025/html/Ren_Turbo2K_Towards_Ultra-Efficient_and_High-Quality_2K_Video_Synthesis_ICCV_2025_paper.html) | Distillation · Latent compression | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Ren_Turbo2K_Towards_Ultra-Efficient_and_High-Quality_2K_Video_Synthesis_ICCV_2025_paper.html) |
| [TurboDiffusion](https://arxiv.org/abs/2512.16093) | Distillation · Sparse attention · Quantization | [arXiv 2025](https://arxiv.org/abs/2512.16093) |
| [V.I.P.](https://arxiv.org/abs/2508.03254) | Distillation · Model pruning | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Kim_V.I.P.__Iterative_Online_Preference_Distillation_for_Efficient_Video_Diffusion_ICCV_2025_paper.html) |
| [Motion Consistency Model](https://arxiv.org/abs/2406.06890) | Distillation | [NeurIPS 2024](https://neurips.cc/virtual/2024/poster/95405) |
| [T2V-Turbo](https://arxiv.org/abs/2405.18750) | Distillation · Step reduction | [NeurIPS 2024](https://neurips.cc/virtual/2024/poster/96616) |
| [VideoLCM](https://arxiv.org/abs/2312.09109) | Distillation · Step reduction | [arXiv 2023](https://arxiv.org/abs/2312.09109) |
| [M4V](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_M4V_Multimodal_Mamba_for_Efficient_Text-to-Video_Generation_CVPR_2026_paper.html) | Efficient architecture | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_M4V_Multimodal_Mamba_for_Efficient_Text-to-Video_Generation_CVPR_2026_paper.html) |
| [SplitMoE](https://arxiv.org/abs/2609.38140) | Efficient architecture | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152515) |
| [SnapGen-V](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_SnapGen-V_Generating_a_Five-Second_Video_within_Five_Seconds_on_a_CVPR_2025_paper.html) | Efficient architecture · Distillation | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_SnapGen-V_Generating_a_Five-Second_Video_within_Five_Seconds_on_a_CVPR_2025_paper.html) |
| [Attention Surgery](https://openaccess.thecvf.com/content/CVPR2026/html/Ghafoorian_Attention_Surgery_An_Efficient_Recipe_to_Linearize_Your_Video_Diffusion_CVPR_2026_paper.html) | Efficient attention · Distillation | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Ghafoorian_Attention_Surgery_An_Efficient_Recipe_to_Linearize_Your_Video_Diffusion_CVPR_2026_paper.html) |
| [LinVideo](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_LinVideo_A_Post-Training_Framework_towards_On_Attention_in_Efficient_Video_CVPR_2026_paper.html) | Efficient attention · Distillation | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_LinVideo_A_Post-Training_Framework_towards_On_Attention_in_Efficient_Video_CVPR_2026_paper.html) |
| [DisCa](https://arxiv.org/abs/2602.05449) | Feature caching · Distillation | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zou_DisCa_Accelerating_Video_Diffusion_Transformers_with_Distillation-Compatible_Learnable_Feature_Caching_CVPR_2026_paper.html) |
| [VideoMLA](https://arxiv.org/abs/2605.30351) | KV caching · Efficient architecture | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153411) |
| [Helios](https://arxiv.org/abs/2603.04379) | Latent compression · Few-step sampling | [TPAMI 2026](https://doi.org/10.1109/tpami.2026.3750238) |
| [LTX-Video](https://arxiv.org/abs/2501.00103) | Latent compression · Efficient architecture | [arXiv 2025](https://arxiv.org/abs/2501.00103) |
| [MobileVD](https://openaccess.thecvf.com/content/ICCV2025/html/Yahia_Mobile_Video_Diffusion_ICCV_2025_paper.html) | Model pruning · Distillation | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Yahia_Mobile_Video_Diffusion_ICCV_2025_paper.html) |
| [Pyramid Flow](https://arxiv.org/abs/2410.05954) | Progressive resolution · Efficient architecture | [ICLR 2025](https://iclr.cc/virtual/2025/poster/30909) |
| [TangentQuant](https://arxiv.org/abs/2612.32942) | Quantization | [AAAI 2027](https://arxiv.org/abs/2612.32942) |
| [LongLive-2.0](https://arxiv.org/abs/2605.18739) | Quantization · Parallel inference · Step reduction | [arXiv 2026](https://arxiv.org/abs/2605.18739) |
| [Q-ARVD](https://arxiv.org/abs/2605.21072) | Quantization | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152660) |
| [QuantSparse](https://arxiv.org/abs/2509.23681) | Quantization · Sparse attention | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011552) |
| [Q-VDiT](https://arxiv.org/abs/2505.22167) | Quantization · Distillation | [ICML 2025](https://proceedings.mlr.press/v267/feng25q.html) |
| [S²Q-VDiT](https://proceedings.neurips.cc/paper_files/paper/2025/hash/31ed129feae64a7e44a15b148c15558d-Abstract-Conference.html) | Quantization · Distillation | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/31ed129feae64a7e44a15b148c15558d-Abstract-Conference.html) |
| [DASA (distilled)](https://arxiv.org/abs/2610.26262) | Sparse attention · KV caching | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154629) |
| [DynamicRad](https://arxiv.org/abs/2604.20470) | Sparse attention · Adaptive computation | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150232) |
| [F²Edit](https://arxiv.org/abs/2612.13358) | Sparse attention · Token pruning | [arXiv 2026](https://arxiv.org/abs/2612.13358) |
| [Light Forcing](https://arxiv.org/abs/2602.04789) | Sparse attention | [ICML 2026](https://arxiv.org/abs/2602.04789) |
| [LongLive](https://arxiv.org/abs/2509.22622) | Sparse attention · KV caching | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007501) |
| [VMonarch](https://arxiv.org/abs/2601.22275) | Sparse attention | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_VMonarch_Efficient_Video_Diffusion_Transformers_with_Structured_Attention_CVPR_2026_paper.html) |
| [Veda](https://arxiv.org/abs/2605.30325) | Sparse attention · Distillation | [ICML 2026](https://arxiv.org/abs/2605.30325) |
| [FPSAttention](https://arxiv.org/abs/2506.04648) | Sparse attention · Quantization | [NeurIPS 2025](https://proceedings.nips.cc/paper_files/paper/2025/hash/ca5cfc233a6ae15e62589650ca26718c-Abstract-Conference.html) |
| [Radial Attention (long-video LoRA)](https://papers.neurips.cc/paper_files/paper/2025/hash/18a367688479c1b08b001584218a4443-Abstract-Conference.html) | Sparse attention | [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/18a367688479c1b08b001584218a4443-Abstract-Conference.html) |
| [Sliding Tile Attention (fine-tuned)](https://arxiv.org/abs/2502.04507) | Sparse attention | [ICML 2025](https://proceedings.mlr.press/v267/zhang25m.html) |
| [VSA](https://proceedings.neurips.cc/paper_files/paper/2025/hash/dfc310e81992d2e4cedc09ac47eff13e-Abstract-Conference.html) | Sparse attention | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/dfc310e81992d2e4cedc09ac47eff13e-Abstract-Conference.html) |
| [FramePack](https://arxiv.org/abs/2504.12626) | Token compression · Efficient architecture | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2bde8fef08f7ebe42b584266cbcfc909-Abstract-Conference.html) |
| [DynaPatch](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Content-Aware_Dynamic_Patchification_for_Efficient_Video_Diffusion_CVPR_2026_paper.html) | Token merging · Adaptive computation | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Content-Aware_Dynamic_Patchification_for_Efficient_Video_Diffusion_CVPR_2026_paper.html) |

#### LLM

| Method | Technique | Publication |
| --- | --- | --- |
| [REPRISE](https://arxiv.org/abs/2612.34146) | Distillation · KV caching | [ICLR 2027](https://arxiv.org/abs/2612.34146) |
| [Dynamic Memory Compression](https://arxiv.org/abs/2403.09636) | KV cache compression | [ICML 2024](https://proceedings.mlr.press/v235/nawrot24a.html) |
| [LayerSkip](https://arxiv.org/abs/2404.16710) | Layer and step skipping · Speculative decoding | [ACL 2024](https://aclanthology.org/2024.acl-long.681/) |
| [LoopPrune](https://arxiv.org/abs/2612.32834) | Model pruning · Layer repetition | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153561) |
| [EAGLE](https://arxiv.org/abs/2401.15077) | Speculative decoding | [ICML 2024](https://proceedings.mlr.press/v235/li24bt.html) |
| [Medusa](https://arxiv.org/abs/2401.10774) | Speculative decoding · Parallel decoding | [ICML 2024](https://proceedings.mlr.press/v235/cai24b.html) |
| [SCOUT](https://arxiv.org/abs/2612.33368) | Weight pruning | [ICLR 2027](https://arxiv.org/abs/2612.33368) |
| [LLM-Pruner](https://arxiv.org/abs/2305.11627) | Weight pruning | [NeurIPS 2023](https://neurips.cc/virtual/2023/poster/72074) |

</details>
