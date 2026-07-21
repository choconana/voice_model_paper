# DiffSinger：通过浅扩散机制进行歌声合成

> **论文**：Liu, Jinglin; Li, Chengxi; Ren, Yi; Chen, Feiyang; Zhao, Zhou (2022), *DiffSinger: Singing Voice Synthesis via Shallow Diffusion Mechanism*。
>
> **Bibkey**：`liu2022diffsinger` · **项目位置**：`paper/README.md` 推荐阅读路径 P3「生成层」首位；`CVT_EVT_LITERATURE_SURVEY.md` §13、§16.8 及扩散 SVS 架构索引。
>
> **本笔记模式**：guided-standard；证据状态严格标为 **Reported（论文/权威资源明确报告）**、**Derived（由公式或结果直接推导）**、**Unverified（当前材料不能核实或论文未报告）**。
>
> **校正提示**：用户任务中给出的作者串“Liu, Cheng, Yang, Lin, Huang, Ling, Zhang”与权威 AAAI PDF、arXiv 及官方项目页不一致。权威版本作者为 **Jinglin Liu、Chengxi Li、Yi Ren、Feiyang Chen、Zhou Zhao** 五人；项目中的 BibTeX 条目也把作者字段写成了另一组七人，需要后续单独修订，但本次不修改 BibTeX 文件。

---

## §0 · 元信息卡、来源与证据规则

### 0.1 论文与文件

| 字段 | 已核验内容 |
|---|---|
| 英文标题 | *DiffSinger: Singing Voice Synthesis via Shallow Diffusion Mechanism* |
| 中文标题 | 《DiffSinger：通过浅扩散机制进行歌声合成》 |
| 作者 | Jinglin Liu, Chengxi Li, Yi Ren, Feiyang Chen, Zhou Zhao |
| 机构 | Zhejiang University（浙江大学） |
| 发表 venue | The Thirty-Sixth AAAI Conference on Artificial Intelligence（AAAI-22） |
| 正式页码 | 11020–11028；PDF 共 9 页，包含附录 A–E |
| DOI | `10.1609/aaai.v36i10.21350` |
| AAAI 官方 PDF | <https://cdn.aaai.org/ojs/21350/21350-13-25363-1-2-20220628.pdf> |
| arXiv 预印本 | <https://arxiv.org/abs/2105.02446>；PDF：<https://arxiv.org/pdf/2105.02446> |
| 本地 PDF | `d:\projects\codes\voice_models\paper\notes\_pdfs\liu2022diffsinger.pdf` |
| 文件大小 | **2,771,634 bytes**（约 2.64 MiB；约 2.77 MB） |
| SHA-1 | **`9ECFE98A3D70C27946F9F5F776DBC3F4CFC720B3`** |
| 论文版权 | PDF 元数据及正文版权声明：**Copyright © 2022, Association for the Advancement of Artificial Intelligence；All rights reserved** |
| 官方代码 | <https://github.com/MoonInTheRiver/DiffSinger> |
| 代码许可证 | 官方仓库 `LICENSE` 为 **MIT License**；这不等同于论文正文的许可 |
| 音频示例 | <https://diffsinger.github.io> |

**版本判断【Reported】**：本笔记以 AAAI 官方出版 PDF 为主要证据源，以 arXiv HTML/PDF 及官方 GitHub 作为交叉核验。AAAI 版的正文、附录、表格和页码均可读取；没有把官方代码后续加入的 OpenCpop/PNDM 工程更新倒灌为原论文实验结果。

### 0.2 许可证与正文翻译决策

- **论文正文**：AAAI 官方 PDF 明确为 AAAI 保留版权，并非论文页面上的 CC-BY 许可。
- **篇幅**：正式 PDF 为 9 页（印刷页 11020–11028），超过本任务政策中“通常不超过 8 页”的完整正文翻译阈值。
- **决策**：**不提供正文逐句全文翻译**。本笔记提供完整摘要逐句翻译、每个主章节与附录的细致总结、必要的公式转述和短句翻译。这样既覆盖论文全部论证内容，又不把 AAAI 保留版权的全文重译作为交付物。
- **代码与数据许可须分开看**：代码为 MIT；PopCS 数据在官方申请表中要求同意 **CC BY-NC-SA 4.0（非商业）**及不转发下载链接等附加承诺。OpenCpop 与 M4Singer 具有各自独立的数据许可，不能由 DiffSinger 代码许可证推断。

### 0.3 证据标记

- **Reported**：论文直接写出、表格直接给出、官方数据页/仓库明确说明。
- **Derived**：使用论文公式或表中已报告数字计算，或对模型信息流作不超出文本的逻辑推导；会说明推导依据。
- **Unverified**：论文没有给出、当前访问材料无法确认，或只见于后续代码/第三方页面而不能归因给原论文。

---

## 1 · 一句话判断

**DiffSinger 首次把扩散概率模型用作歌声合成的 mel-spectrogram 声学模型，并用一个 FastSpeech 2 风格的 L1 辅助解码器提供“浅扩散”起点：在单歌手、中文流行歌曲 PopCS 上，浅扩散相对朴素扩散将 MOS 从 3.71 提升至 3.85、声学模型 RTF 从 0.348 降至 0.191，但“浅”不是无代价的加速开关——它依赖辅助解码器与真实分布在中间噪声层的重合、依赖全数据集单一边界步数，并没有证明对多歌手、CVT 模式切换或跨数据集部署稳定。**

**校准结论**：**supported with important caveats（有重要保留的支持）**。论文对“扩散 mel 声学模型可行”和“浅扩散在 PopCS 上兼顾质量与速度”提供了中等到较强的直接听感证据；但对“泛化到多歌手/多风格”“mode-aware 条件控制”“优于 VISinger”均不能从原论文直接推出。

---

## 2 · 论文信息与研究定位

### 2.1 研究问题

SVS 的输入是歌词、音高和时长等音乐乐谱，输出是带有自然音色、谐波细节、表达性和正确旋律的歌声。论文将问题拆为：

1. **声学模型的过平滑**：L1/L2 重建损失往往学到条件分布的平均 mel-spectrogram，使相邻谐波之间的细节被抹平。
2. **GAN 训练不稳定**：GAN-SVS 可以补细节，但判别器训练偶发失败，稳定性不足。
3. **扩散采样慢**：标准扩散从高斯白噪声开始，必须从 $T$ 逐步反向去噪到 0。
4. **已有的简单解码器知识被浪费**：L1 解码器虽然模糊，却仍保留与真实歌声一致的“骨架”，例如谐波结构。

### 2.2 核心主张

- **模型主张**：DiffSinger 是一种以扩散概率模型为基础的条件 mel-spectrogram 声学模型。
- **机制主张**：真实 mel $M$ 与辅助解码器预测 mel $\widetilde M$ 分别经过同一前向扩散后，在某个 $k<T$ 的中间层变得难以区分，因此可以从 $\widetilde M_k$ 开始反向去噪，而不是从 $M_T$ 的高斯噪声开始。
- **工程主张**：边界预测器可以找到合理的 $k$；减少反向迭代可同时提升听感并降低 RTF。
- **外推主张**：相同思路可以迁移到 TTS，形成 DiffSpeech。

### 2.3 论文贡献（原文范围）

1. 提出 DiffSinger，论文声称其为**首个用于 SVS 声学模型的扩散概率模型**（§1，AAAI PDF p.1–2）。
2. 提出浅扩散机制，利用简单损失解码器的先验知识改善质量并加速推理（§1、§3.2，p.1–4）。
3. 提出边界预测方法，自适应定位扩散轨迹的交会边界（§3.3，p.4）。
4. 用 DiffSpeech 在 LJSpeech 上验证方法可迁移到 TTS（§4.3，p.5–6）。

**范围校正**：论文没有声称 CVT/EVT 模式控制、跨歌手泛化、M4Singer 实验或 VISinger 直接比较；这些是本项目需要进一步验证的工程问题。

---

## 3 · 论文正文结构概览

| 顺序 | 章节 | 作用 | 关键对象/证据 |
|---|---|---|---|
| §1 | Introduction | 定义 SVS 声学建模困难，提出 DiffSinger 与浅扩散 | 过平滑、GAN 不稳、MOS/RTF teaser，p.1–2 |
| §2 | Diffusion Model | 给出前向扩散、反向扩散、ELBO 与噪声预测目标 | Eq. (1)–(6)，p.2–3 |
| §3 | DiffSinger | 将扩散模型条件化到音乐乐谱 | §3.1–§3.4，Figure 2–4，Algorithm 1–2 |
| §3.1 | Naive Version of DiffSinger | 标准从高斯白噪声反向去噪 | $T$ 次推理，p.3 |
| §3.2 | Shallow Diffusion Mechanism | 用辅助 L1 mel 预测建立中间起点 | Eq. (7)、Figure 3–4，p.3–4 |
| §3.3 | Boundary Prediction | 训练分类器检测真实/辅助轨迹何时接近 | 交叉熵、95% 规则、$k$，p.4 |
| §3.4 | Model Structures | 说明 encoder、step embedding、辅助解码器、denoiser、BP | Transformer、FFT、非因果 WaveNet、ResNet，p.4 |
| §4 | Experiments | 在 PopCS 做 SVS，在 LJSpeech 做 TTS | 数据、训练设置、主表，p.4–6 |
| §4.1 | Experimental Setup | 数据集、特征、模型和训练/推理流程 | PopCS 5.89 h；$T=100$；$k=54$，p.4–5 |
| §4.2 | Main Results and Analysis | MOS、mel 图、RTF、CMOS 消融 | Table 1–2、Figure 5，p.5 |
| §4.3 | Extensional Experiments on TTS | 在 LJSpeech 检查迁移到 TTS | Table 3；$k=70$，p.5–6 |
| §5 | Related Work | SVS 与 DDPM 文献定位 | p.6–7 |
| §6 | Conclusion | 总结主张并承认未来需要直接波形合成 | p.7 |
| App. A | Theoretical Proof of Intersection | 证明两个高斯前向分布的 KL 随 $t$ 增大而降低 | Eq. (A.1)–(A.3)，p.7 |
| App. B | Easier Trick for Boundary Prediction | 用验证集 KL 直接选 $k$ | Eq. (B.1)，p.7 |
| App. C | Details of Model Structure and Supplementary Configurations | 补充网络结构与 FFT 配置 | Figure 6–7，p.8 |
| App. D | Model Size | 比较参数量 | Table 4，p.8 |
| App. E | Details of Training and Inference | GPU、batch、优化器、耗时和 RTF | p.8 |

**论证流**：

`L1/L2 过平滑、GAN 不稳 → DDPM 能稳定学习多峰/细节分布 → 但从白噪声开始推理慢 → 简单解码器保留真实谐波骨架 → 两条前向扩散轨迹在中间层接近 → 从 k<T 的辅助轨迹样本开始反向去噪 → PopCS MOS/RTF 与消融支持 → LJSpeech 验证方法可迁移到 TTS，但不等于跨歌手/跨模式泛化。`

---

## 4 · 摘要全文翻译

### 4.1 原文摘要【Reported】

> Singing voice synthesis (SVS) systems are built to synthesize high-quality and expressive singing voice, in which the acoustic model generates the acoustic features (e.g., mel-spectrogram) given a music score. Previous singing acoustic models adopt a simple loss (e.g., L1 and L2) or generative adversarial network (GAN) to reconstruct the acoustic features, while they suffer from over-smoothing and unstable training issues respectively, which hinder the naturalness of synthesized singing. In this work, we propose DiffSinger, an acoustic model for SVS based on the diffusion probabilistic model. DiffSinger is a parameterized Markov chain that iteratively converts the noise into mel-spectrogram conditioned on the music score. By implicitly optimizing variational bound, DiffSinger can be stably trained and generate realistic outputs. To further improve the voice quality and speed up inference, we introduce a shallow diffusion mechanism to make better use of the prior knowledge learned by the simple loss. Specifically, DiffSinger starts generation at a shallow step smaller than the total number of diffusion steps, according to the intersection of the diffusion trajectories of the ground-truth mel-spectrogram and the one predicted by a simple mel-spectrogram decoder. Besides, we propose boundary prediction methods to locate the intersection and determine the shallow step adaptively. The evaluations conducted on a Chinese singing dataset demonstrate that DiffSinger outperforms state-of-the-art SVS work. Extensional experiments also prove the generalization of our methods on text-to-speech task (DiffSpeech). Audio samples: https://diffsinger.github.io. Codes: https://github.com/MoonInTheRiver/DiffSinger.

### 4.2 逐句完整中文翻译

1. **歌声合成（SVS）系统旨在合成高质量且具有表现力的歌声；在这类系统中，声学模型根据音乐乐谱生成声学特征（例如 mel-spectrogram）。**
2. **以往的歌声声学模型采用简单损失（例如 L1 和 L2）或生成对抗网络（GAN）来重建声学特征，但它们分别存在过度平滑和训练不稳定的问题，从而阻碍了合成歌声的自然度。**
3. **在本文中，我们提出 DiffSinger——一种基于扩散概率模型的 SVS 声学模型。**
4. **DiffSinger 是一个参数化的马尔可夫链，在音乐乐谱条件下，迭代地把噪声转换为 mel-spectrogram。**
5. **通过隐式地优化变分界，DiffSinger 可以稳定训练并生成逼真的输出。**
6. **为了进一步提高歌声质量并加快推理速度，我们引入浅扩散机制，以更充分地利用由简单损失学习到的先验知识。**
7. **具体而言，DiffSinger 根据真实 mel-spectrogram 与简单 mel-spectrogram 解码器预测结果的扩散轨迹交会点，在一个小于扩散总步数的浅层步骤开始生成。**
8. **此外，我们提出边界预测方法，用于定位交会点并自适应地确定这个浅层步骤。**
9. **在中文歌声数据集上进行的评估表明，DiffSinger 优于当时的最先进 SVS 工作。**
10. **扩展实验还证明，我们的方法可以泛化到文本到语音任务（DiffSpeech）。**
11. **音频示例：<https://diffsinger.github.io>。**
12. **代码：<https://github.com/MoonInTheRiver/DiffSinger>。**

### 4.3 用大白话说

- **问题**：普通 L1/L2 声学模型容易把歌声细节平均掉；GAN 虽能补细节却可能不稳定；标准扩散又太慢。
- **做法**：先用一个简单 FFT/L1 解码器做出模糊但有“骨架”的 mel，再给它加到第 $k$ 步的噪声，从这个中间状态启动扩散反向去噪。
- **发现**：在 PopCS 上，浅扩散 DiffSinger 的 MOS 为 3.85，高于朴素 DiffSinger 的 3.71，RTF 由 0.348 降到 0.191。
- **重要限制**：论文只在一位女性歌手、一个中文数据集上系统评测；“自适应”最终落实为全数据集选择一个平均 $k$，不是每个样本都动态选不同的反向深度。

---

## 5 · 正文全文翻译或翻译范围说明

### 5.1 决策

**不提供正文全文翻译，采用“摘要全文翻译 + 全文逐节细致总结 + 公式/算法解释”的方式。**

### 5.2 理由

1. 正式 AAAI PDF 为 **9 页**，超出政策中通常不超过 8 页的正文全文翻译范围。
2. PDF 版权声明为 **AAAI 2022，All rights reserved**，不是明确的 CC-BY 论文许可。
3. 论文正文包含大量公式、表格和附录；在保留严谨性前提下，逐节总结比片段式重译更适合可审计精读。
4. 代码是 MIT，数据是单独的 CC BY-NC-SA 4.0 申请制资源；代码/数据许可不能授权 AAAI 正文翻译。

### 5.3 覆盖保证

以下 §6 覆盖 §1–§6、附录 A–E、Algorithm 1–2、Table 1–4 和 Figure 1–7 的含义；每个核心数字均给出章节、表/图或页码锚点。没有把“总结”伪装成“全文翻译”。

---

## 6 · 正文逐节细致总结

### 6.1 §1 Introduction【Reported + Derived；AAAI PDF p.1–2，印刷页 11020–11021】

**目的**：把 SVS 声学建模放进“重建损失 vs GAN vs 扩散”三条路线中，并提出浅扩散作为速度/质量折中。

**论证步骤**：

1. SVS 通常由声学模型和声码器组成；声学模型根据 music score 生成 mel-spectrogram 等特征，声码器将特征转成波形。脚注定义 music score 包含歌词、音高和时长。
2. L1/L2 被解释为对单峰分布的隐含假设：当真实条件分布存在多个合理声学细节时，平均化输出会模糊相邻谐波之间的结构。
3. GAN 可以通过判别器推动细节，但判别器不稳定会导致训练偶发失败。
4. DDPM 通过前向加噪和反向去噪建模复杂分布，训练时可通过 ELBO 稳定优化，不需要对抗反馈。
5. 关键观察是：L1 解码器的输出 $\widetilde M$ 虽过平滑，仍有和真实 $M$ 相连接的谐波“骨架”；对两者施加相同前向扩散，足够大的中间 $t$ 会使其分布接近，但不能大到完全成为无结构白噪声。
6. 因而推理可以从 $\widetilde M_k$ 启动，在 $k$ 次而非 $T$ 次反向迭代中完成。

**主要数字**：摘要在 §1 直接预告 PopCS 上浅扩散带来的 **0.14 MOS gain、0.5 CMOS gain、45.1% speedup**；正式表格分别给出 3.85 vs 3.71、Table 2 的 -0.500 CMOS、RTF 0.191 vs 0.348（Table 1–2，p.5）。

**节末判断**：问题—机制链条清楚，但 §1 的“轨迹交会”首先是经验观察，严格保证被推迟到 Appendix A；“真实分布得到匹配”仍需要听感实验而非公式单独证明。

### 6.2 §2 Diffusion Model【Reported；AAAI PDF p.2–3，11021–11022】

**目的**：给出 DiffSinger 所依赖的 DDPM 数学组件。论文明确说完整证明来自 Ho et al. 等前作，本文主要采用并适配这些结果，而不是重新提出 DDPM 理论。

#### 前向扩散

数据 $\mathbf y_0\sim q(\mathbf y_0)$，通过固定参数的 Markov chain 逐步加高斯噪声：

\[
q(\mathbf y_{1:T}|\mathbf y_0)=\prod_{t=1}^{T}q(\mathbf y_t|\mathbf y_{t-1}),
\]

\[
q(\mathbf y_t|\mathbf y_{t-1})=\mathcal N\left(\mathbf y_t;\sqrt{1-\beta_t}\mathbf y_{t-1},\beta_t\mathbf I\right).
\]

通过 $\alpha_t=1-\beta_t$、$\bar\alpha_t=\prod_{s=1}^{t}\alpha_s$，可直接采样：

\[
q(\mathbf y_t|\mathbf y_0)=\mathcal N\left(\mathbf y_t;\sqrt{\bar\alpha_t}\mathbf y_0,(1-\bar\alpha_t)\mathbf I\right). \tag{1}
\]

**解释**：$t$ 越大，原始 mel 的信号系数 $\sqrt{\bar\alpha_t}$ 越小，噪声协方差 $(1-\bar\alpha_t)\mathbf I$ 越大；当 $T$ 足够大且 schedule 合理，$y_T$ 接近各向同性高斯。

#### 反向扩散

真实反向条件分布难以直接计算，于是用共享参数的神经网络近似：

\[
p_\theta(\mathbf y_{t-1}|\mathbf y_t)=\mathcal N(\mathbf y_{t-1};\boldsymbol\mu_\theta(\mathbf y_t,t),\sigma_t^2\mathbf I). \tag{2}
\]

完整反向链为：

\[
p_\theta(\mathbf y_{0:T})=p(\mathbf y_T)\prod_{t=1}^{T}p_\theta(\mathbf y_{t-1}|\mathbf y_t).
\]

#### ELBO 与噪声预测目标

论文以负对数似然的变分上界 $\mathbb L$ 作为训练基础，并将单步 KL 项写成：

\[
\mathbb L_{t-1}=D_{\mathrm{KL}}\left(q(\mathbf y_{t-1}|\mathbf y_t,\mathbf y_0)\|p_\theta(\mathbf y_{t-1}|\mathbf y_t)\right). \tag{3}
\]

在后验均值参数化和重参数化后，得到加权噪声预测损失：

\[
\mathbb E_{\mathbf y_0,\boldsymbol\epsilon}\left[
\frac{\beta_t^2}{2\sigma_t^2\alpha_t(1-\bar\alpha_t)}
\left\|\boldsymbol\epsilon-\boldsymbol\epsilon_\theta\left(\sqrt{\bar\alpha_t}\mathbf y_0+\sqrt{1-\bar\alpha_t}\boldsymbol\epsilon,t\right)\right\|_2^2
\right]. \tag{6}
\]

其中 $\boldsymbol\epsilon\sim\mathcal N(0,I)$，最终令 $\sigma_t^2=\widetilde\beta_t$。

**关键边界**：论文在 §5.2 说 DDPM 与 denoising score matching 存在等价联系，但本文真正实现和写出的目标是 **epsilon prediction 的加权 MSE**，不是显式写出的 score network loss。把它直接称为“本文优化 score matching”属于需要注明转换关系的 Derived 表述，而不是原文公式。

### 6.3 §3 DiffSinger 总览【Reported；AAAI PDF p.3，11022】

SVS 建模的是条件分布 $p_\theta(M_0|x)$，其中 $x$ 是乐谱，$M$ 是 mel-spectrogram。DiffSinger 将 $x$ 加入 denoiser 的反向过程，并分三步介绍：

1. §3.1：从高斯白噪声开始的朴素 DiffSinger。
2. §3.2：用辅助 decoder 的预测 mel 建立浅扩散起点。
3. §3.3：用 Boundary Predictor（BP）寻找交会边界 $k$。

Figure 2 把训练和推理并排画出：普通路径从 $M_T$ 开始；浅扩散路径先由 auxiliary decoder 产生 $\widetilde M$，再得到 $\widetilde M_k$，然后进行 $k$ 次反向去噪。

### 6.4 §3.1 Naive Version of DiffSinger【Reported；AAAI PDF p.3，11022】

**训练**：取真实 mel 在第 $t$ 步的加噪版本 $M_t$，denoiser 以 $M_t$、音乐乐谱 $x$、步骤 $t$ 为条件预测加入的噪声 $\epsilon_\theta$。

**推理**：

1. $M_T\sim\mathcal N(0,I)$。
2. 从 $t=T$ 到 $1$，预测噪声。
3. 按 Eq. (2)、Eq. (5) 得到 $M_{t-1}$，并在 $t>1$ 时加入 $\sigma_t z$。
4. $t=1$ 时令 $z=0$，输出 mel-spectrogram。

每次反向迭代都包含一次 denoiser 前向和随机项，因此当 $T=100$ 时，声学模型要执行约 100 个去噪步。注意这里的“朴素”不是独立的模型类别，而是同一扩散框架去掉浅扩散虚线模块后的对照版本。

### 6.5 §3.2 Shallow Diffusion Mechanism【Reported + Derived；AAAI PDF p.3–4，11022–11023】

#### 经验观察

Figure 3 展示真实 $M$ 与辅助解码器 $\widetilde M$ 的扩散轨迹：

- $t=0$：$M$ 有丰富的谐波间细节，$\widetilde M$ 过平滑。
- 中间 $t$：二者都加入越来越多高斯噪声，差异减小。
- 更深的 $t$：两者都接近无结构的 Gaussian noise，继续往深处并不能提供有意义的起点。

论文脚注的细化是：辅助样本未必保留可变的非周期参数，但通常保留与真实数据匹配的谐波骨架。

#### 推理公式

辅助解码器根据音乐条件产生 $\widetilde M$，并使用 Eq. (1) 的闭式形式加噪：

\[
\widetilde M_k(\widetilde M,\epsilon)=
\sqrt{\bar\alpha_k}\widetilde M+
\sqrt{1-\bar\alpha_k}\epsilon,
\qquad \epsilon\sim\mathcal N(0,I). \tag{7}
\]

然后令 $M_k=\widetilde M_k$，从 $t=k$ 反向到 $1$。

#### “浅”的精确定义

- 总深度为 $T$。
- 浅扩散起点满足 **$k<T$**。
- 本文 PopCS 的 $T=100$、预测边界为 **$k=54$**（Table 2，p.5），因此反向 denoising 步数从约 100 降为 54。
- LJSpeech 的 DiffSpeech 采用 **$k=70$**（§4.3，p.6）。
- 这不是“把扩散网络层数变浅”，而是**把反向采样链的起始时间从 $T$ 截断到 $k$**；同时 Algorithm 1 把训练时抽取的 $t$ 限制到 $1,03c, a0k$。

#### 与 full-depth diffusion 的 trade-off

| 维度 | full-depth / naive diffusion | shallow diffusion |
|---|---|---|
| 起点 | 纯高斯白噪声 $M_T$ | 辅助 L1 解码器产生的 $\widetilde M_k$ |
| 反向步数 | $T$ | $k<T$ |
| 训练时间步覆盖 | 标准版本覆盖完整 $1\ldots T$（论文正文未单独列出完整实现细节） | Algorithm 1 明确从 $1\ldots k$ 均匀抽样 |
| 先验 | 只靠扩散 denoiser | 额外依赖 auxiliary decoder 的粗骨架 |
| 优点 | 生成链定义完整，理论起点统一 | 更快；有较好的条件起点；PopCS 听感更好 |
| 代价 | 慢 | 需训练额外 decoder/BP；$k$、noise schedule 和数据分布敏感；可能把辅助 decoder 的错误或平均风格带入起点 |
| 原论文证据 | Naive MOS 3.71、RTF 0.348 | MOS 3.85、RTF 0.191；Table 1 |

**重要校正**：论文说 boundary prediction “adaptive”，但其具体流程是：对训练集样本检测每个样本的 $k'$，然后取平均作为整个数据集使用的 $k$；论文还明确说 $k$ 可以在验证集上暴力搜索。因此原论文并未证明真正的**逐样本动态采样深度**。这是浅扩散部署时必须保留的边界。

### 6.6 §3.3 Boundary Prediction【Reported；AAAI PDF p.4，11023】

BP 包含一个分类器和根据 Eq. (1) 加噪的模块。对任意 $t\in[0,T]$：

- 将真实扩散样本 $M_t$ 标为 1。
- 将辅助扩散样本 $\widetilde M_t$ 标为 0。
- 用二元交叉熵训练 BP 判断输入来自哪条轨迹。

\[
\mathcal L_{BP}=-\mathbb E_{M\in\mathcal Y,t\in[0,T]}
[\log BP(M_t,t)+\log(1-BP(\widetilde M_t,t))].
\]

确定 $k$ 的规则是：对每个 $M$，找到最早的 $k'$，使从 $k'$ 到 $T$ 的步骤中有 **95%** 满足 BP 两类预测概率的 margin 小于阈值；再取所有 $k'$ 的平均得到 $k$。PopCS 实验阈值为 **0.4**（§4.1，p.4）。

论文还提供一个更简单的验证集 KL 技巧（Appendix B），或者直接在 validation set 上搜索 $k$。

**证据评价**：BP 的训练目标和选择规则是 Reported；但论文没有给 BP 的分类准确率、每个样本 $k'$ 的分布、跨歌手/跨风格稳定性，也没有比较逐样本 $k$ 与全局平均 $k$。这些都是 Unverified。

### 6.7 §3.4 Model Structures【Reported；AAAI PDF p.4，11023】

#### Encoder

1. lyrics encoder：将 phoneme ID 映射到 embedding，经 Transformer blocks 得到 linguistic hidden sequence。
2. length regulator：根据 duration 将音素级序列扩展到 mel 帧级长度。
3. pitch encoder：将 pitch ID 映射到 pitch embedding。
4. 将 linguistic sequence 与 pitch sequence 相加，形成 music condition sequence $E_m$。

#### Step embedding

将离散扩散步骤 $t$ 经 sinusoidal position embedding，再过两层 linear，得到 $C$ 通道的 $E_t$。

#### Auxiliary decoder

由堆叠的 feed-forward Transformer/FFT blocks 构成，结构与 FastSpeech 2 的 mel decoder 相同；用 L1 生成模糊 mel $\widetilde M$。它既是一个 baseline 风格的简单声学模型，又是浅扩散的推理起点提供者。

#### Denoiser

采用非因果 WaveNet 风格结构：

- $1\times1$ convolution 把 $H_m$ 个 mel 通道投影到 $C$ 通道。
- 每个 residual block 将 $E_t$ 加到隐藏序列。
- 非因果卷积把 $C$ 通道变成 $2C$。
- $1\times1$ convolution 将 $E_m$ 变成 $2C$。
- gate unit 融合输入与条件。
- residual block 拆出 residual 和 skip hidden。

论文实现将每层 dilation 设为 1，即没有使用扩张卷积；脚注建议可以增大 dilation 来扩大 receptive field（§4.1，p.4）。

#### Boundary Predictor

由 step embedding、堆叠卷积层的 ResNet 和线性层组成，输入 $M_t/\widetilde M_t$ 与 $E_t$，输出样本来自哪条轨迹的分类概率。

### 6.8 §4.1 Experimental Setup【Reported；AAAI PDF p.4–5，11023–11024】

#### PopCS 数据与预处理

- 117 首中文普通话流行歌曲。
- 约 **5.89 小时**有歌词歌声。
- 一位合格/专业女性歌手；录音棚录音。
- 24 kHz、16-bit。
- 通过句子切分得到最终 **1,651 个 song pieces**，大多为 10–13 秒。
- 用 MFA 获得音素级对齐；用 Parselmouth 从波形提取 F0。
- 论文报告随机选择 2 首歌用于 validation 和 testing，但没有在正文明确拆出每个集合分别几首；不应自行补写精确划分比例。

#### 模型与特征

- hop size = 128，frame size = 512。
- mel bins $H_m=80$。
- mel-spectrogram 线性缩放到 $[-1,1]$。
- F0 零均值、单位方差归一化。
- phoneme vocabulary = 61。
- phoneme embedding = 256；pitch lookup table = 300；pitch embedding = 256。
- denoiser channel $C=256$。
- denoiser convolution blocks/layers $N=20$，kernel size = 3，dilation = 1。
- diffusion $T=100$。
- $\beta_t$ 从 $\beta_1=10^{-4}$ 线性增加到 $\beta_T=0.06$。
- BP convolution layers = 5；threshold = 0.4。

#### 两阶段训练

1. **Warmup**：auxiliary decoder 与 music score encoder 单独训练 160k steps；然后用辅助解码器训练 BP 30k steps 得到 $k$。
2. **Main stage**：按照 Algorithm 1 训练 denoiser 160k steps，直到收敛。
3. 推理时，SVS 实验统一使用预训练 Parallel WaveGAN（PWG）将 mel 转为 waveform，并加入 F0-driven source excitation。

Appendix E 补充：1 张 NVIDIA V100，batch size 48，Adam，learning rate $10^{-3}$；warmup 约 16 小时，main stage 约 12 小时；声学模型 SVS RTF = 0.191，TTS RTF = 0.121（p.8）。

### 6.9 §4.2 SVS 主结果与分析【Reported；AAAI PDF p.5，11024–11025】

#### Table 1：MOS

| 系统 | MOS（95% CI） |
|---|---:|
| GT | 4.30 ± 0.09 |
| GT (Mel + PWG) | 4.04 ± 0.11 |
| FFT-NPSS (WORLD) | 1.75 ± 0.17 |
| FFT-Singer (Mel + PWG) | 3.67 ± 0.11 |
| GAN-Singer (Mel + PWG) | 3.74 ± 0.12 |
| DiffSinger Naive (Mel + PWG) | 3.71 ± 0.10 |
| DiffSinger (Mel + PWG) | **3.85 ± 0.11** |

18 位合格听者对测试集歌声样本评分。GT (Mel + PWG) 被作者视为 acoustic model + vocoder 的上限，分数为 4.04 ± 0.11。

**Derived 数字**：

- 浅扩散 vs Naive：$3.85-3.71=+0.14$ MOS。
- 浅扩散 vs GAN-Singer：$3.85-3.74=+0.11$ MOS。
- 浅扩散 vs FFT-Singer：$3.85-3.67=+0.18$ MOS。
- DiffSinger 相对 GT(Mel+PWG) 仍低 $0.19$ MOS，说明它没有达到声学模型/声码器上限。

**如何读图 5**：DiffSinger 与 GAN-Singer 的 mel 图在谐波之间保留了比 FFT-Singer 更多的细节；作者认为 DiffSinger 在中低频区域更具竞争力，同时高频区域保持接近 GAN-Singer 的质量。Figure 5 是单个可视化示例，不是全测试集统计。

#### RTF 与步数

- Naive RTF = **0.348**。
- Shallow Diffusion RTF = **0.191**。
- 论文报告 speedup = **45.1%**（§4.2，p.5）。
- Table 2 给出 $T=100,k=54$。

**Derived**：若只按迭代次数估算，$100\to54$ 是约 46% 的步数减少；与实测 RTF 45.1% 接近，但不能把两者当成完全相同，因为 auxiliary decoder、噪声构造和其他固定开销也占用时间。

#### Table 2：消融与 CMOS

| 编号 | $C$ | $L$ | shallow | $k$ | CMOS |
|---:|---:|---:|:---:|---:|---:|
| 1 | 256 | 20 | ✓ | 54 | 0.000 |
| 2 | 256 | 20 | × | – | -0.500 |
| 3 | 256 | 20 | ✓ | 25 | -0.053 |
| 4 | 128 | 20 | ✓ | 54 | -0.071 |
| 5 | 512 | 20 | ✓ | 54 | -0.044 |
| 6 | 256 | 10 | ✓ | 54 | -0.293 |
| 7 | 256 | 30 | ✓ | 54 | -0.445 |

作者解释：

- 去掉浅扩散造成 **-0.500 CMOS**，支持浅机制的质量贡献。
- 使用 $k=25$ 而不是 BP 选出的 $k=54$，下降 **-0.053 CMOS**，支持边界选择的重要性。
- $C=256,L=20$ 优于较小/较大的配置；但 $L=30$ 反而比 $L=20$ 差，说明简单增加容量并不保证更好。

**审计边界**：表中没有给出每个 CMOS 条件的样本数、听者数、置信区间、随机种子或统计显著性检验；因此“验证了”更准确地写成“与机制一致并提供支持”，不能写成强因果证明。

### 6.10 §4.3 TTS 扩展 DiffSpeech【Reported；AAAI PDF p.5–6，11025】

LJSpeech：13,100 个英语音频片段，总计约 24 小时；沿用 FastSpeech 2 的 train/val/test、mel 预处理和 G2P。DiffSpeech 在 DiffSinger 基础上加入 pitch predictor 和 duration predictor，并采用 $k=70$。

| 系统 | MOS（95% CI） |
|---|---:|
| GT | 4.22 ± 0.07 |
| GT (Mel + HiFi-GAN) | 4.15 ± 0.07 |
| Tacotron 2 | 3.54 ± 0.05 |
| BVAE-TTS | 3.48 ± 0.06 |
| FastSpeech 2 | 3.68 ± 0.06 |
| Glow-TTS | 3.69 ± 0.07 |
| DiffSpeech Naive | 3.69 ± 0.05 |
| DiffSpeech | **3.92 ± 0.06** |

10 位 Amazon Mechanical Turk 测试者参与听感评测；所有系统使用 HiFi-GAN。

**Derived**：

- DiffSpeech vs FastSpeech 2：$3.92-3.68=+0.24$ MOS。
- DiffSpeech vs Glow-TTS：$3.92-3.69=+0.23$ MOS。
- DiffSpeech vs Naive：$3.92-3.69=+0.23$ MOS。
- RTF：0.121 vs 0.171，论文报告 **29.2% speedup**。

这支持“浅扩散思路不只适用于歌声”的迁移性，但这是 **TTS 任务迁移**，不是歌手/歌曲/声乐风格迁移。

### 6.11 §5 Related Work【Reported；AAAI PDF p.6–7，11026–11027】

#### §5.1 Singing Voice Synthesis

论文将既有 SVS 分为：拼接式、HMM 参数化、DNN 条件映射、web 数据挖掘、feed-forward Transformer、GAN-SVS、多歌手系统和高采样率神经声码器。DiffSinger 被定位为与 FFT-Singer、GAN-Singer、WORLD 参数化系统互补的 mel 声学模型，而非端到端波形模型。

#### §5.2 DDPM

论文回顾 Sohl-Dickstein 2015、DDPM、score matching、WaveGrad、DiffWave、HiFi-GAN 等，强调 DDPM 训练稳定和表达复杂分布的优势；也提到 DDIM 等更快采样路线。本文的主要区别是把扩散模型放在 **SVS acoustic model**，而不是仅用于 neural vocoder。

**定位边界**：§5 没有列出 VISinger，也没有提供 DiffSinger 与 VISinger 的同数据集、同声码器直接比较。把本文解释为“打败 VISinger”没有论文证据。

### 6.12 §6 Conclusion【Reported；AAAI PDF p.7，11026】

结论重申：$M$ 与 $\widetilde M$ 的扩散轨迹在中间步骤接近；从交会点 $k$ 而非深层 $T$ 启动反向过程，可以降低负担、改善质量并加速推理。PopCS 支持 DiffSinger 优于既有 SVS；LJSpeech 支持 DiffSpeech 的 TTS 效果。作者明确把“无需声码器的直接波形合成”列为未来工作。

**关键保留**：论文结论中的“superiority”受限于 PopCS 的单歌手设置、测试歌曲拆分、PWG 声码器和主观 MOS；它不是对所有 SVS 数据集或所有声码器的普遍定理。

### 6.13 Appendix A：交会点理论证明【Reported + Derived；AAAI PDF p.7，11027】

对给定 $M_0$ 和对应的 $\widetilde M_0$：

\[
q(M_t|M_0)=\mathcal N(M_t;\sqrt{\bar\alpha_t}M_0,(1-\bar\alpha_t)I),
\]

\[
q(\widetilde M_t|\widetilde M_0)=\mathcal N(\widetilde M_t;\sqrt{\bar\alpha_t}\widetilde M_0,(1-\bar\alpha_t)I).
\]

因为两者协方差相同，高斯 KL 化为：

\[
D_{KL}(\mathcal N(M_t)\|\mathcal N(\widetilde M_t))
=\frac{\bar\alpha_t}{2(1-\bar\alpha_t)}
\|\widetilde M_0-M_0\|_2^2. \tag{A.3}
\]

随着 $t$ 增大，$\bar\alpha_t$ 下降，前面的系数迅速趋近 0，因此条件高斯分布的 KL 下降，支持两条扩散轨迹在统计意义上接近。

**这证明了什么**：如果原始 $M_0$ 与辅助输出 $\widetilde M_0$ 的距离有限，前向扩散会衰减它们均值差异。

**这没有证明什么**：它没有证明 denoiser 在从 $\widetilde M_k$ 出发时一定能恢复真实 $M_0$，也没有证明某个经验阈值（如 $k=54$）对新歌手/新模式仍然最优。论文还说 $\widetilde M_k$ 不必与 $M_k$ 完全相同，只需接近 $q(M_k|M_0)$ 的 mode 附近；这是对 score matching/Langevin 直觉的使用，工程有效性仍依靠实验。

### 6.14 Appendix B：KL 边界选择技巧【Reported；AAAI PDF p.7，11027】

验证集上选择最小 $t$，使两条轨迹的平均 KL 不超过原始 $M_T$ 与标准高斯先验之间的 KL：

\[
\mathbb E_{M\in\mathcal Y'}
\left[\frac{\bar\alpha_t}{2(1-\bar\alpha_t)}
\|\widetilde M_0-M_0\|_2^2\right]
\leq
\mathbb E_{M\in\mathcal Y'}
[D_{KL}(\mathcal N(M_T)\|\mathcal N(0,I))].
\]

直觉是：选出的浅起点至少不比原始白噪声先验更差。对 DiffSpeech，附录指出用 ground-truth F0 contour 与 duration 生成辅助 $\widetilde M_t$ 更合理，这说明边界选择依赖条件输入质量。

### 6.15 Appendix C：结构与补充配置【Reported；AAAI PDF p.8，11027–11028】

- Figure 6：Encoder 和 Auxiliary Decoder 的细节。
- Figure 7：Denoiser 的细节；由非因果 WaveNet 派生，但把 dilation 换成普通 convolution。
- 每个 FFT block：4 个 FFT layers。
- self-attention hidden size = 256。
- attention heads = 2。
- 两层 convolution kernel size = 9 和 1。

### 6.16 Appendix D：模型大小【Reported；AAAI PDF p.8，11028】

| 模型 | 可学习参数 |
|---|---:|
| DiffSinger（SVS） | 26.744 M |
| FFT-Singer | 24.254 M |
| GAN-Singer generator | 24.254 M |
| GAN-Singer discriminator | 0.963 M |
| DiffSinger（TTS） | 27.722 M |
| Tacotron 2 | 28.193 M |
| BVAE-TTS | 15.991 M |
| FastSpeech 2 | 24.179 M |
| Glow-TTS | 28.589 M |

**Derived**：SVS DiffSinger 比 FFT-Singer 多约 2.49M 参数，约 10.3%；因此 MOS gain 不能简单归因于“同等规模仅换 loss”，但规模差不大。训练阶段还额外包含 auxiliary decoder 和 BP，实际训练计算量不等于 Table 4 单一参数量。

### 6.17 Appendix E：训练和推理细节【Reported；AAAI PDF p.8，11028】

- NVIDIA V100 × 1。
- batch size = 48。
- Adam，learning rate = $10^{-3}$。
- warmup 约 16 小时。
- main stage 约 12 小时。
- SVS acoustic model RTF = 0.191。
- TTS acoustic model RTF = 0.121。

论文没有报告完整随机种子、代码提交 hash、每个听者/样本清单、测试歌曲的具体名称、早停规则、每种 CMOS 的置信区间等，因此精确数值复现仍有空白。

---

## 7 · 名词术语清单

| Original term | 中文 | 零基础定义 | 本文角色 | 容易混淆 |
|---|---|---|---|---|
| SVS | 歌声合成 | 根据歌词与乐谱生成歌声 | 任务 | TTS；SVS 额外受音高/时长/旋律约束 |
| acoustic model | 声学模型 | 把条件输入变成 mel/WORLD 等声学特征 | DiffSinger 所处模块 | vocoder；DiffSinger 不直接输出波形 |
| mel-spectrogram | Mel 频谱图 | 用 Mel 频率刻度表示时间-频率能量 | 主要生成目标 $M_0$ | linear spectrogram、WORLD 特征 |
| diffusion process | 前向扩散 | 从真实数据逐步加高斯噪声 | 构造训练输入与浅起点 | reverse/denoising process |
| reverse process | 反向扩散/去噪过程 | 从噪声逐步恢复 mel | 推理核心 | vocoder 的生成过程 |
| DDPM | 去噪扩散概率模型 | 用固定加噪链和学习反向链做生成 | 理论基础 | score SDE、DDIM；本文采用 DDPM 式离散链 |
| $T$ | 总扩散步数 | 从数据到近似噪声的总时间步 | PopCS 设为 100 | 训练 steps；不是训练迭代次数 |
| $k$ | 浅扩散边界/起始步 | 反向采样从哪一步开始 | PopCS 54，TTS 70 | 不是网络层数，也不是歌曲帧数 |
| shallow diffusion | 浅扩散 | 从 $\widetilde M_k$ 而非 $M_T$ 开始反向扩散 | 论文核心机制 | 少步采样/蒸馏；本文仍保留辅助 decoder |
| auxiliary decoder | 辅助解码器 | FastSpeech 2 风格 FFT + L1 的 mel 预测器 | 提供模糊先验 $\widetilde M$ | 最终 DiffSinger denoiser；二者不是同一个网络 |
| simple loss | 简单损失 | 此处主要是 L1 mel 重建 | 形成“模糊但有骨架”的 prior | “简单”不代表没有信息 |
| noise prediction | 噪声预测 | 网络预测被加入的 $\epsilon$ | Eq. (6) 的训练目标 | 直接预测 clean mel 或显式 score |
| score matching | score 匹配 | 学习数据密度对输入的梯度 | 论文只提及与 DDPM 的等价联系 | 本文没有直接写 score loss |
| ELBO | 证据下界/变分界 | 对数据对数似然的可优化上界/下界关系 | DDPM 稳定训练的理论表达 | 不能等于听感保证 |
| denoiser | 去噪器 | 根据 $M_t,t,x$ 预测噪声 | 非因果 WaveNet | vocoder denoiser |
| music score | 音乐乐谱/条件 | 歌词、音高、时长等符号条件 | encoder 输入 $x$ | 仅 MIDI；原始 PopCS 路径使用 GT F0/时长 |
| F0 | 基频 | 声带周期振动的基本频率 | pitch 条件或额外预测 | note pitch；歌唱中的 vibrato 会使两者不同 |
| pitch encoder | 音高编码器 | 将 pitch ID 转为帧条件 | 与歌词条件相加形成 $E_m$ | F0 predictor |
| length regulator | 长度调节器 | 按 duration 把音素序列扩到帧级 | 对齐 lyrics 与 mel | MFA 对齐工具 |
| BP | Boundary Predictor | 区分真实轨迹与辅助轨迹 | 选择 $k$ | 真正逐样本自适应预测器；本文最终取平均 $k$ |
| RTF | Real-Time Factor | 生成 1 秒音频所需秒数 | 0.191 表示约 0.191 秒/秒 | speedup 百分比；还受固定开销影响 |
| MOS | Mean Opinion Score | 听者对自然度/质量的平均评分 | 主指标，1–5 | MOS-Q/MOS-P、CMOS |
| CMOS | Comparative MOS | 相对参考系统的比较评分 | Table 2 消融 | 绝对 MOS；表中基线设为 0 |
| PWG | Parallel WaveGAN | 将 mel 转成波形的并行神经声码器 | 所有 SVS Table 1 系统的重要共同组件 | HiFi-GAN；TTS 表使用 HiFi-GAN |
| GAN-Singer | 对抗训练 SVS | 用多个随机窗口判别器补 mel 细节 | SVS baseline | DiffSinger 的 denoiser；二者生成机制不同 |
| VISinger | VITS 风格端到端 SVS | 直接建模端到端歌声生成 | 论文外部对照对象 | 原论文没有直接比较 |

---

## 8 · 零基础背景课

### 8.1 生活类比

把一首歌的 mel-spectrogram 想成一张高分辨率的“歌声地图”：

- **L1/L2** 像根据很多张地图画平均图：主干道路还在，但细小纹理被平均掉。
- **GAN** 像让一个挑剔的审图员不断指出“这张图不够像真的”，细节可能变好，但审图员和画图员可能互相失控。
- **标准扩散** 像先把地图完全打碎成雪花，再一步一步恢复，可靠但需要很多轮。
- **浅扩散** 先用平均图画出道路骨架，再加一点雪花，从“有骨架的中间状态”开始修复，轮次更少。

### 8.2 SVS 与 TTS 的差别

TTS 主要根据文字生成语音；SVS 还必须处理：

- 音符基频与实际 F0 的关系。
- 音符时长、音素时长、连音和起音。
- vibrato、portamento、气息、音色和高频谐波。
- 歌词的音素序列与帧级 mel 的时间对齐。

因此一个在 LJSpeech 上成功的 DiffSpeech 结果不能自动证明 DiffSinger 能正确处理 CVT 模式或歌唱技巧。

### 8.3 L1 为什么会过平滑

当同一个乐谱条件允许多个合理的声学实现时，L1 近似在学习一种条件中位数，L2 近似条件均值。假设同一条件下有两个可能 mel 值 $a$ 和 $b$，模型输出它们之间的平均值，通常既不像 $a$，也不像 $b$ 的真实细节。对歌声而言，结果表现为谐波之间的纹理和非周期成分被抹掉。

**注意**：这只是解释模型行为的直觉，不是论文对真实歌声条件分布的统计证明。

### 8.4 扩散模型为何能补细节

训练阶段看到不同噪声级别的 $M_t$，网络学习“当前状态中混入了什么噪声”；推理时逐步扣除噪声。由于反向链不是直接回归一个平均 mel，而是学习逐步的条件分布，它有机会生成多个合理的局部细节。

### 8.5 shallow 与 full-depth 的核心差别

“浅”不意味着扩散模型本身更浅，而是让辅助解码器负责低频/骨架层面，让 denoiser 主要负责从中间层恢复细节。浅得太少（$k$ 太小）会使 denoiser 没有足够步骤修正辅助 decoder；浅得太深（$k$ 接近 $T$）则速度优势变小，且辅助 prior 的贡献降低。

### 8.6 为什么这个问题和 voice_models 有关

voice_models 的 CVT mode 不是单纯的音高标签，而是与声门闭合、谐波结构、能量和声道配置有关的高层表达控制。DiffSinger 的 mel 生成器可以作为“给定歌词/音高/时长/模式条件，生成声学细节”的候选后端，但必须验证：

1. L1 auxiliary decoder 是否会把不同 mode 的特征平均掉。
2. 浅扩散是否有足够反向步数恢复 mode-specific 的非周期与高频细节。
3. mode 切换边界是否出现突变、拖尾或错误的 mode 混合。

---

## 9 · 论文逻辑地图与贡献拆解

### 9.1 Logic map

```text
问题：L1/L2 mel 重建过平滑，GAN-SVS 训练不稳，标准 diffusion 从白噪声开始太慢
  ↓
缺口：既要扩散模型的分布建模能力，又要利用已有简单 decoder 的结构先验
  ↓
方法：DiffSinger = 条件 DDPM acoustic model + L1 auxiliary decoder + shallow start + boundary predictor
  ↓
机制：当 t 足够大但未完全白噪声化时，q(M_t|M_0) 与 q(M~_t|M~_0) 的 KL 下降；从 M~_k 开始只需 k 次反向去噪
  ↓
证据：PopCS Table 1 MOS 3.85 vs naive 3.71；RTF 0.191 vs 0.348；Table 2 shallow removal -0.500 CMOS
  ↓
扩展：LJSpeech DiffSpeech MOS 3.92 vs FastSpeech 2 3.68，RTF 0.121 vs 0.171
  ↓
结论边界：支持 PopCS/TTS 条件下的浅扩散；不支持跨歌手、CVT mode、VISinger 直接胜出等更强主张
```

### 9.2 Claimed vs supported

| 论文主张 | 直接证据 | 支持程度 | 边界 |
|---|---|---|---|
| DiffSinger 可用扩散模型生成 SVS mel | §3 + PopCS Table 1 | Strong | 单歌手中文 PopCS、PWG 声码器 |
| 比 L1/FFT-Singer 更自然 | Table 1：3.85 vs 3.67 | Moderate–Strong | 共同/相近 mel+PWG 条件，但实现规模不同 |
| 比 GAN-Singer 更自然 | Table 1：3.85 vs 3.74 | Moderate | 无完整显著性检验与样本明细 |
| 浅扩散改善质量 | Naive 3.71 → 3.85；Table 2 -0.500 CMOS | Moderate–Strong | 同一数据/配置，仍是主观指标 |
| 浅扩散加速 | RTF 0.348 → 0.191，45.1% | Strong for measured setup | 依赖 GPU、实现和固定辅助开销 |
| BP 能找到合理 $k$ | $k=54$；$k=25$ CMOS -0.053 | Moderate | 未报告逐样本边界分布、跨域稳定性 |
| 可迁移到 TTS | LJSpeech Table 3 | Moderate | TTS 与 SVS 的任务/数据分布不同 |
| 优于 FastSpeech 2 | DiffSpeech 3.92 vs 3.68 | Moderate | 仅 TTS；不是 SVS 直接对比 |
| 优于 VISinger | 原文无 VISinger 表格/实验 | Not assessable | 需要同数据、同声码器、同听者协议比较 |
| 可迁移到 OpenCpop | 官方仓库后续有 pipeline | Unverified as paper result | OpenCpop 在论文接受后发布，官方仓库说明是后续支持 |
| 可迁移到 M4Singer | M4Singer 后续 benchmark 报告 DiffSinger | Moderate external | 外部复评，不是本文实验；设置可能不同 |
| 适合作为 CVT mode backend | 架构上可条件化 | Unverified | 没有 mode label、mode MOS 或 mode classifier 证据 |

---

## 10 · 方法精读

### 10.1 完整信息流

#### 训练主链

```text
歌词/音高/时长 x
  → lyrics encoder + Transformer
  → length regulator 对齐到 mel 帧
  → pitch encoder
  → 相加形成音乐条件 E_m

真实 mel M_0
  → 采样 t（浅版本 t∈{1,...,k}）与 ε~N(0,I)
  → M_t = sqrt(alpha_bar_t) M_0 + sqrt(1-alpha_bar_t) ε
  → non-causal WaveNet denoiser( M_t, E_m, E_t )
  → 预测 ε_theta
  → weighted epsilon MSE
```

辅助链：

```text
x → 同一音乐条件 encoder → FFT auxiliary decoder → M~
M 与 M~ 的多 t 加噪样本 → Boundary Predictor → 全局 k
```

#### 推理主链

```text
x → auxiliary decoder → M~
M~ + Gaussian noise at step k → M~_k
M~_k → denoiser reverse steps k,k-1,...,1 → generated mel
generated mel + F0-driven PWG → waveform
```

### 10.2 公式卡 A：前向扩散 Eq. (1)

**目的**：不用逐步执行 $t$ 次加噪，就直接得到第 $t$ 步输入。

\[
q(y_t|y_0)=
\mathcal N\left(y_t;\sqrt{\bar\alpha_t}y_0,(1-\bar\alpha_t)I\right).
\]

**符号**：

- $y_0$：干净数据；在 DiffSinger 中对应 mel-spectrogram $M_0$。
- $y_t$：第 $t$ 个噪声状态。
- $\beta_t$：第 $t$ 步加入的噪声方差参数。
- $\alpha_t=1-\beta_t$。
- $\bar\alpha_t=\prod_{s=1}^{t}\alpha_s$。
- $I$：与 mel 维度相同的单位矩阵。

**逐项读法**：保留原信号的强度是 $\sqrt{\bar\alpha_t}$，噪声强度是 $\sqrt{1-\bar\alpha_t}$。两者平方加起来为 1。

**小例子【Derived】**：若假设某一维 $y_0=2$、$\bar\alpha_t=0.75$、$\epsilon=1$，则一次采样为

\[
y_t=\sqrt{0.75}\times2+\sqrt{0.25}\times1
\approx1.732+0.5=2.232.
\]

当 $\bar\alpha_t$ 更小，2 的影响下降，随机噪声的影响上升。

**边界**：$t=0$ 时近似保持原始 mel；$t=T$ 时若 $\bar\alpha_T$ 接近 0，则接近标准高斯。这个“接近”取决于 beta schedule，不能仅凭 $T=100$ 自动保证。

### 10.3 公式卡 B：噪声预测 Eq. (6)

**目的**：训练网络从加噪 mel 和条件中预测这次加入的噪声。

\[
\mathcal L_{\epsilon}=
\mathbb E_{y_0,\epsilon}
\left[w_t\left\|\epsilon-
\epsilon_\theta(\sqrt{\bar\alpha_t}y_0+\sqrt{1-\bar\alpha_t}\epsilon,t)
\right\|_2^2\right],
\]

\[
w_t=\frac{\beta_t^2}{2\sigma_t^2\alpha_t(1-\bar\alpha_t)}.
\]

论文设置 $\sigma_t^2=\widetilde\beta_t$，其中

\[
\widetilde\beta_t=\frac{1-\bar\alpha_{t-1}}{1-\bar\alpha_t}\beta_t.
\]

**为什么不是直接 L1 mel loss**：网络学习的是每个噪声层的恢复方向，避免把全部可能细节直接压成一个 clean mel 平均值；但最终 mel 的自然度仍由 denoiser、条件、schedule 和 vocoder 共同决定。

**方差变化审计【Derived】**：

1. 前向状态的条件协方差是 $(1-\bar\alpha_t)I$，随 $t$ 增大而增加。
2. epsilon 目标 $\epsilon\sim N(0,I)$，在 epsilon parameterization 中其目标方差不随 $t$ 改变；变化主要体现在输入 $y_t$ 的信噪比和损失权重 $w_t$。
3. 若改写成条件 score，利用高斯分布可得
   
   \[
   \nabla_{y_t}\log q(y_t|y_0)
   =-\frac{\epsilon}{\sqrt{1-\bar\alpha_t}}.
   \]
   
   因而 score 目标的条件方差按 $1/(1-\bar\alpha_t)$ 缩放：在非常早的低噪声步骤，score 数值方差会很大；在深噪声步骤，数值尺度降低。这是从 Eq. (1) 推出的关系，论文没有单独给出方差曲线。
4. 代入 $\sigma_t^2=\widetilde\beta_t$，可将权重化简为
   
   \[
   w_t=\frac{\beta_t}{2\alpha_t(1-\bar\alpha_{t-1})},
   \]
   
   这是代数推导，不是论文明确写出的新目标。它说明不同时间步并非未加权等价：beta schedule 和历史累计噪声会影响梯度贡献。
5. shallow 训练在 Algorithm 1 中把 $t$ 从 $1\ldots T$ 限制到 $1\ldots k$。因此它不是简单地“推理少走几步”，还改变了训练时间步的支持范围；论文没有报告完整 $T$ 训练与 $k$ 训练的单独梯度方差或收敛曲线。

**不能声称的结论**：论文没有做“noise prediction vs score matching”的方差实验，也没有报告不同 $t$ 的梯度方差、loss variance、信噪比曲线或 schedule sweep。任何“浅训练显著降低方差”的说法在本论文中均为 Unverified。

### 10.4 公式卡 C：浅起点 Eq. (7)

\[
\widetilde M_k=
\sqrt{\bar\alpha_k}\widetilde M+
\sqrt{1-\bar\alpha_k}\epsilon.
\]

**目的**：把辅助解码器的 clean 预测送到和真实 mel 相同的扩散时间坐标。

**为什么有效的条件**：如果 $\widetilde M$ 与 $M$ 在条件分布上足够接近，且 $k$ 使两者的 forward distributions 足够重合，那么 denoiser 可把 $\widetilde M_k$ 当作真实 $M_k$ 附近的起点。

**风险**：若辅助 decoder 把某种歌手/技巧/模式平均掉，$\widetilde M_k$ 会成为一个带偏先验；反向链需要在有限的 $k$ 步内补回被平均掉的信息。论文只在单歌手 PopCS 上验证，未验证 mode-specific prior。

### 10.5 公式卡 D：Appendix A KL

\[
D_{KL}=
\frac{\bar\alpha_t}{2(1-\bar\alpha_t)}
\|\widetilde M_0-M_0\|_2^2.
\]

**目的**：说明为什么加噪会让真实轨迹和辅助轨迹接近。

**推导来源**：同协方差高斯分布 KL 的均值差项；论文从高斯 KL 通式得到它。

**数值直觉**：假设 $\|\widetilde M_0-M_0\|_2^2=4$：

- $\bar\alpha_t=0.8$ 时，KL $=0.8/[2(0.2)]\times4=8$。
- $\bar\alpha_t=0.1$ 时，KL $=0.1/[2(0.9)]\times4\approx0.222$。

所以更深的噪声层让轨迹更接近，但如果太深，二者都接近普通白噪声，起点携带的可用结构也少。

### 10.6 训练目标与推理目标不完全相同

- 训练：从真实 $M_0$ 加噪，要求 denoiser 预测真实加入的 $\epsilon$。
- 推理：从辅助 $\widetilde M$ 加噪得到 $\widetilde M_k$，把它当作真实 $M_k$ 附近的样本，再用 denoiser 反向恢复。

这存在一个分布偏移：训练输入的 $M_t$ 来自真实 mel；浅推理输入的 $\widetilde M_k$ 来自辅助 decoder。论文通过轨迹接近的假设和听感结果支持这种替换，但没有报告 teacher-forcing 训练辅助起点、输入扰动敏感性或 domain-gap 量化。

### 10.7 CVT mode 条件的适配推理【Derived + Unverified】

如果把 CVT mode one-hot 或 embedding 加到 $E_m$：

- lyrics/pitch/duration 负责“唱什么、何时唱”。
- mode condition 负责“以何种声乐模式唱”。
- auxiliary decoder 也必须接收 mode condition，否则它可能生成 mode-neutral 的平均起点。
- denoiser 要在同一 $k$ 内恢复 mode-specific 的谐波、噪声和声门源细节。

**潜在代价**：

1. **L1 平均化**：同一句歌词/音高在不同 mode 下的 mel 差异可能被 auxiliary decoder 平均，起点削弱 mode 对比。
2. **有限修复预算**：$k$ 太小，扩散链更像是在细化平均风格而非重新选择模式。
3. **切换边界**：mode 在音素/帧边界切换时，$\widetilde M$ 的时序平滑可能造成过渡拖尾；全局 $k$ 无法针对难切换片段增加预算。
4. **条件泄漏**：若 mode 与音高、歌手、强度共线，模型可能以 pitch/energy shortcut 代替真正 mode 建模。
5. **多样性与一致性折中**：浅起点提供更强先验，可能提高自然度，但也可能减少模式内样本多样性；本文没有 mode diversity 指标。

这些是项目设计风险，不是 DiffSinger 论文已验证的负结果。

---

## 11 · 实验逐项详解

### 11.1 实验卡 A：PopCS 主观自然度

| 字段 | 审计内容 |
|---|---|
| Question | 扩散 mel 声学模型是否比 FFT/L1 和 GAN-Singer 产生更自然的歌声？浅扩散是否优于从白噪声开始？ |
| Inputs | PopCS 中文歌声、歌词/音高/时长条件；一位女性歌手；测试歌曲；mel + PWG |
| Changed variable | acoustic model：FFT-Singer、GAN-Singer、DiffSinger Naive、DiffSinger shallow；另有 GT 上限 |
| Controls | Table 1 的 Mel+PWG 系统使用 PWG；GT(Mel+PWG) 估计声码器上限 |
| Baselines | FFT-NPSS(WORLD)、FFT-Singer、GAN-Singer、DiffSinger Naive |
| Split/protocol | 论文报告随机选取 2 首歌曲用于 validation/testing；18 位合格听者；测试样本明细未公开 |
| Metric | 1–5 MOS，表中给 95% CI |
| Result | DiffSinger 3.85 ± .11；Naive 3.71 ± .10；GAN 3.74 ± .12；FFT 3.67 ± .11 |
| Done well | 有 GT、声码器上限、L1 baseline、GAN baseline 和同框架 naive ablation |
| Weakness | 一位歌手；听者/片段数量不足以独立审计；没有按歌手/音域/风格分层；未报告显著性检验 |
| Improvement | 多歌手 GroupKFold；按歌曲、音域、音素和 mode 分层；报告听者-样本的混合效应模型和每条件置信区间 |

### 11.2 实验卡 B：浅扩散速度

**问题**：起点从 $T=100$ 改为 $k=54$ 是否减少真实推理时间？

- 输入和模型基本同 Table 1。
- 对照为 Naive diffusion。
- RTF 从 0.348 降到 0.191，论文报告 45.1% speedup。
- 该结果直接测量的是作者实现与硬件环境下的声学模型 RTF，不包括完整数据预处理与可能不同的 vocoder 版本。
- 改进实验应报告：batch size、GPU、warmup、aux decoder 固定开销、不同歌曲时长、p50/p95 延迟、只改变 $k$ 的速度曲线。

### 11.3 实验卡 C：$k$ 消融

**问题**：BP 选择的 $k=54$ 是否比任意更浅的 $k=25$ 更好？

- 固定 $T=100,C=256,L=20$。
- $k=54$ 为 0 CMOS；$k=25$ 为 -0.053 CMOS；去 shallow 则 -0.500。
- 这支持“存在质量-速度折中，$k$ 不能任意小”。
- 但只测了一个替代 $k$，不能形成完整 $k$–MOS–RTF 曲线；没有 $k=40,60,70,80,100$ 等系统 sweep。

### 11.4 实验卡 D：网络容量消融

固定 shallow、$k=54$、$T=100$：

- $C=128$：-0.071 CMOS。
- $C=512$：-0.044 CMOS。
- $L=10$：-0.293 CMOS。
- $L=30$：-0.445 CMOS。
- $C=256,L=20$ 最好。

**审计**：这不能推出“更大模型更差”的一般规律，因为没有参数量等价的学习率、正则化、训练时长和多随机种子复核；只能说明在本文配置下，$C=256,L=20$ 的结果最高。

### 11.5 实验卡 E：DiffSpeech TTS 泛化

**问题**：浅扩散是否依赖歌声任务？

- 数据：LJSpeech，13,100 clips、约 24 h、英语。
- Baseline：Tacotron 2、BVAE-TTS、FastSpeech 2、Glow-TTS、DiffSpeech Naive。
- 共同 vocoder：HiFi-GAN。
- Result：DiffSpeech 3.92，FastSpeech 2 3.68，Glow-TTS 3.69，Naive 3.69；RTF 0.121 vs .171。
- 该实验较好地排除了“只有 PopCS 的歌声频谱才有效”的一种解释，但没有排除作者团队实现、训练时长、预处理或声码器细节造成的差异。
- 它说明的是**生成范式可迁移到另一种条件声学任务**，不说明能迁移到陌生歌手或 CVT mode。

### 11.6 FastSpeech 2、GAN-SVS、VISinger 的专门比较

#### FastSpeech 2

- **直接 SVS 对照**：论文用 `FFT-Singer`，其 auxiliary/mel decoder 与 FastSpeech 2 的 mel decoder 同类，而不是在 Table 1 中列出名为 FastSpeech 2 的 TTS 系统。FFT-Singer 3.67，DiffSinger 3.85。
- **直接 TTS 对照**：LJSpeech 上 FastSpeech 2 3.68，DiffSpeech 3.92，差 +0.24 MOS；这是论文对 FastSpeech 2 的真正直接比较（Table 3，p.6）。
- **公平性**：DiffSinger 多约 2.49M SVS 参数，并有扩散多步采样与额外 BP；所以不能把差异解释成“同样模型只替换一个 loss”。

#### GAN-SVS / GAN-Singer

- Table 1：GAN-Singer 3.74 ± .12，DiffSinger 3.85 ± .11，差 +.11 MOS。
- 优点：同一 PopCS、mel+PWG 框架、直接听感比较。
- 限制：GAN-Singer 的判别器、训练随机性、训练预算和最终 checkpoint 选择没有在本文完整展开；MOS 区间有重叠；没有报告 paired test 或多次独立训练。
- 结论：DiffSinger 在这个设置下有支持性优势，但不能宣称在所有 GAN-SVS 上普遍更好。

#### VISinger

- 原论文没有 VISinger 的 Table/figure/baseline，也未将其列为 related-work direct comparator。
- VISinger 是端到端、VITS/variational inference + adversarial learning 路线；DiffSinger 是级联 acoustic model + vocoder 路线，输入、输出和误差来源不同。
- 因而本论文无法回答“DiffSinger 是否优于 VISinger”。需要同一数据、同一 singer split、同一 vocoder/端到端输出、同一听者协议和 objective metrics 的重新实验。

---

## 12 · 数据集与开放资源卡

### 12.1 PopCS：原论文直接数据集

| Field | Content |
|---|---|
| Name | PopCS，Chinese Mandarin pop songs dataset |
| Canonical source | 原论文 §4.1；官方仓库申请说明：<https://github.com/MoonInTheRiver/DiffSinger/blob/master/resources/apply_form.md> |
| Unit | song / sentence-level song piece；最终 1,651 pieces |
| Population | 1 位合格/专业女性歌手；中文普通话流行歌曲 |
| Size | 117 songs；约 5.89 h with lyrics；pieces mostly 10–13 s |
| Recording | studio；24 kHz；16-bit |
| Annotation | lyrics、MFA phoneme alignment、Parselmouth F0；原论文没有报告独立标注者一致性 |
| Split | 随机选择 2 首歌曲用于 validation/testing 的表述；精确 train/val/test 歌曲清单未在论文正文给出 |
| Access | 申请制；官方申请表要求使用 institution email 联系作者 |
| License | **CC BY-NC-SA 4.0（NonCommercial）**，并附带不向他人转发下载链接、承担使用责任等条款 |
| Privacy/ethics | 歌唱声音属于生物特征/版权敏感音频；官方申请文本要求对使用负责 |
| Bias | 单歌手、单语言、单录音环境、流行歌曲；不能检验 singer diversity 或 mode diversity |
| Reproduction status | 当前材料确认仓库、申请流程和配置；没有下载 PopCS 数据本体，因此未核验本地文件大小/哈希 |

**关于“105.67 小时”**：原论文 PopCS 的明确数字是 **约 5.89 小时**，不是 105.67 小时。当前权威检索没有找到 DiffSinger/PopCS 的 105.67 小时版本；该数字不能写进本论文数据卡。后续代码仓库另有约 70 小时 singing vocoder dataset 的描述，也不能与 PopCS 5.89 h 相加后冒充论文训练集。

### 12.2 OpenCpop：后续官方仓库支持，不是原论文实验

| Field | Content |
|---|---|
| Canonical source | <https://wenet-e2e.github.io/opencpop/>；<https://github.com/wenet-e2e/opencpop> |
| Size | 100 首普通话歌曲，约 5.2 h；3,756 utterances |
| Singers | 1 位专业女性歌手 |
| Recording | studio；44.1 kHz |
| Annotation | utterance/note/phoneme boundaries、pitch types、音乐乐谱 |
| License | CC BY-NC-ND 4.0；非商业、禁止衍生，商业使用需联系团队 |
| DiffSinger status | 官方仓库在论文接受后加入 OpenCpop cascade/e2e pipeline；README 明确说 OpenCpop 于 2022-01-20、论文发表/接受流程之后发布 |
| Critical caveat | 官方仓库说明其 HifiGAN-Singing vocoder 使用约 70 h singing data 和 PopCS 训练，OpenCpop 是 unseen speaker/out-of-domain，可能造成音质下降 |
| Evidence status | **Reported as later engineering support；Unverified as original paper result** |

**可迁移性判断**：OpenCpop 与 PopCS 都是单女性歌手，跨数据集并没有真正提供多歌手测试；差异主要来自录音采样率、标注与歌曲内容。若只在 OpenCpop 上微调 acoustic model，不能把结果解释成 singer generalization。

### 12.3 M4Singer：后续多歌手外部 benchmark

| Field | Content |
|---|---|
| Canonical source | <https://m4singer.github.io/>；<https://github.com/M4Singer/M4Singer>；NeurIPS 2022 paper |
| Size | 29.77 h；20,942 utterances；700 songs |
| Singers | 20 位专业歌手，10 male + 10 female；覆盖 soprano/alto/tenor/bass（SATB） |
| Recording | studio；44.1 kHz；24-bit WAV |
| Annotation | 手工 alignment、手工 musical score、音素/音符边界；额外检查 25% 标注数据 |
| Style/diversity | 多歌手、多 SATB 类型、vibrato/portamento 等歌唱技巧；比 PopCS 明显更适合做 diversity audit |
| License | CC BY-NC-SA 4.0；非商业；因歌声属于敏感生物特征，访问会受审核 |
| External DiffSinger result | M4Singer Table 3 报告 DiffSinger MOS-Q 3.92 ± .13、MOS-P 3.72 ± .15；使用 GT F0 时 MOS-Q 3.97 ± .10、MOS-P 4.02 ± .11，F0-MAE 1.7061、V/UV 0.9856 |
| Status | 这是 M4Singer 论文的外部重评/benchmark，不是 Liu et al. 2022 原始实验；实现与声码器条件需按 M4Singer 论文核对 |

**可迁移性判断**：M4Singer 外部结果是比 PopCS 更有价值的支持，因为它至少包含 20 位歌手和 SATB，但仍不是 leave-one-singer-out 的全面审计；M4Singer Table 3 选择了 4 位 singer 做测试，不能把 3.92 直接理解为对所有 20 位歌手的无偏泛化。

### 12.4 官方代码与预训练资源

- GitHub：<https://github.com/MoonInTheRiver/DiffSinger>。
- Code license：MIT。
- 官方仓库支持 PopCS、OpenCpop 的多种 pipeline；后续还加入 PNDM plugin。
- PopCS pretrained DiffSinger、FFT-Singer、HifiGAN-Singing 权重通过 GitHub releases 提供；权重文件较大，当前任务未下载，因此不报告本地 hash。
- 官方仓库的可运行性不等于数据可商用：PopCS、OpenCpop、M4Singer 各自的数据许可和申请制度必须单独遵守。

---

## 13 · 主张—证据矩阵（Universal / Empirical Audit）

| # | Claim | Evidence anchor | Evidence type | Directness | Alternatives not ruled out | Boundary | Resolution |
|---:|---|---|---|---|---|---|---|
| 1 | DiffSinger 能改善普通 mel 重建过平滑 | Table 1：3.85 vs FFT-Singer 3.67；Figure 5 | 主观实验/可视化 | Direct but proxy | 参数量、训练预算、vocoder 细节 | 单歌手 PopCS | 同参数/同训练预算、多 seed、客观谱细节指标 |
| 2 | DiffSinger 优于 GAN-Singer | Table 1：3.85 vs 3.74 | 主观实验 | Direct for measured setup | GAN 调参/随机性/听者差异 | PopCS + PWG | paired listener test、相同训练预算、多次重训 |
| 3 | 浅扩散提高质量 | Naive 3.71→3.85；Table 2 shallow removal -0.500 | ablation + MOS | Direct | auxiliary decoder、训练 t 范围、checkpoint 差异 | $T=100,k=54$ | 完整 $k$ sweep、同 seed paired ablation、objective metrics |
| 4 | 浅扩散加速 | RTF .348→.191，45.1% | 运行时实验 | Direct | 固定开销、硬件、实现优化 | V100/作者实现 | 多 GPU、按音频长度报告 p50/p95、拆分模块耗时 |
| 5 | BP 选出的 $k$ 合理 | $k=54$；$k=25$ CMOS -0.053 | 消融 | Moderate | $k=54$ 可能只是 validation overfit | PopCS | 逐样本 $k$、$k$ 曲线、跨歌手/歌曲验证 |
| 6 | KL 证明交会 | Appendix A Eq. A.3 | 数学推导 | Direct for Gaussian conditional distributions | 真实数据分布、denoiser mismatch | 固定对应 $M_0,\widetilde M_0$ | 分析辅助误差与反向恢复误差 |
| 7 | 训练稳定性优于 GAN | §1 理论动机；无训练失败统计 | 论述/间接 | Indirect | GAN 可通过更好 recipe 稳定 | 论文比较设置 | 报告多次 GAN 重训失败率、训练曲线和方差 |
| 8 | DiffSinger 优于 FastSpeech 2 | DiffSpeech Table 3：3.92 vs 3.68 | TTS MOS | Direct in TTS | 模型参数/训练预算 | LJSpeech | SVS 同数据直接比较，固定 vocoder |
| 9 | 方法泛化到 TTS | DiffSpeech Table 3 | 跨任务实验 | Direct but limited | 仍可能是 TTS-specific | 英语 LJSpeech | 多语言、多说话人、多风格 TTS |
| 10 | 方法可泛化到 OpenCpop | 后续官方仓库 pipeline | 工程 artifact | Not direct to paper | 只支持运行，不代表效果 | 单歌手 unseen speaker | 发布 OpenCpop test MOS/F0/RTF 与官方 split |
| 11 | 方法可泛化到 M4Singer | M4Singer Table 3 DiffSinger row | 外部 benchmark | Moderate external | 外部重实现、4 singer test、声码器差异 | 20-singer corpus 的子集 | 统一 recipe、leave-one-singer-out、报告所有 singer |
| 12 | DiffSinger 优于 VISinger | 原论文无直接比较 | None | Not assessable | 架构、声码器、数据 split 不同 | 不可从本文推出 | 同一数据、同一协议 head-to-head |
| 13 | DiffSinger 可用于 CVT mode 控制 | 条件 encoder 架构可扩展 | 设计推导 | Indirect | mode 被 L1 prior 平均；shortcut | 无 mode label 的原论文 | mode-conditioned dataset + F1/MOS-Q/MOS-mode + switch test |
| 14 | PopCS 支持 singer diversity | 论文只报告 1 位歌手 | None / contradicted for diversity | Directly not supported | 后续 vocoder 70 h ≠ PopCS | 仅一位女性歌手 | M4Singer/多歌手 leave-one-singer-out |

### 13.1 Empirical / universal audit 小结

- **设计能力**：可以回答“在 PopCS 条件下，扩散和浅扩散是否有听感/速度收益”。
- **数据切分**：按歌曲划分可避免同一歌曲片段直接泄漏，但论文未完整公开清单；单歌手意味着不能测试 singer generalization。
- **比较公平性**：有 FFT、GAN、naive 和 GT，对照较完整；但参数量、训练预算、checkpoint 选择和 vocoder 的全部细节不充分。
- **指标**：MOS/CMOS 有 95% CI（Table 1/3），但没有 objective mel distance、F0、V/UV、pitch accuracy 或统计检验细节。
- **机制隔离**：去 shallow 的 ablation 较直接，但浅版本同时引入 auxiliary decoder 和 $t\le k$ 训练范围，未完全隔离“起点”“训练时间范围”“额外 decoder”三个因素。
- **可迁移性**：TTS 迁移有直接证据；OpenCpop/M4Singer 需要区分后续工程支持和外部 benchmark，不能归到原论文。

---

## 14 · 局限、反例与改进方案

### 14.1 结论可能改变的主要问题

#### 限制 1：单歌手导致 singer diversity 不可审计

- **Issue**：PopCS 仅一位女性歌手。
- **Anchor**：§4.1，p.4；PopCS 数据卡。
- **Consequence**：模型可能把歌手固定音色、录音环境和歌曲风格当成条件分布的一部分；不能判断在新歌手上 $k=54$ 是否仍为交会边界。
- **Fix**：使用 M4Singer/多歌手数据，按 singer 做 leave-one-singer-out；每个 singer 单独报告 MOS、F0、V/UV 和 RTF。
- **Expected information**：区分浅扩散机制收益与单歌手记忆收益。

#### 限制 2：浅扩散的机制消融不完全

- **Issue**：shallow 版本相对 naive 同时改变了推理起点和 Algorithm 1 的训练时间步范围；并且多了 auxiliary decoder/BP。
- **Anchor**：Algorithm 1、§3.2、Table 2。
- **Consequence**：-0.500 CMOS 不能完全归因于“从 $M_T$ 改从 $\widetilde M_k$”。
- **Fix**：做四因素 factorial ablation：
  1. full-$T$ training + full-$T$ inference；
  2. shallow-$t\le k$ training + full-$T$ inference；
  3. full-$T$ training + auxiliary $k$ inference；
  4. shallow training + shallow inference。
- **Expected information**：分离训练支持范围、起点先验、额外网络和推理步数的独立贡献。

#### 限制 3：缺少完整的质量—步数曲线

- **Issue**：只给出 $k=54$、$k=25$ 和 naive；没有密集 sweep。
- **Anchor**：Table 2。
- **Consequence**：无法知道 45.1% speedup 是接近 Pareto 最优，还是可以用更少步骤达到相近质量。
- **Fix**：固定 checkpoint，测 $k\in\{10,20,30,40,50,54,60,70,80,100\}$，报告 MOS、CMOS、F0-MAE、谱距离、RTF。
- **Expected information**：找到 voice_models 实际部署的质量/延迟 Pareto 前沿。

#### 限制 4：mode 切换代价未知

- **Issue**：原论文无 CVT/EVT mode condition，也无模式切换实验。
- **Consequence**：辅助 L1 decoder 可能把 mode 作为平均音色；浅起点可能减少模式边界处的可修复预算。
- **Fix**：构造同一歌词、音高、时长下的 4-mode paired samples；分别比较 full-depth、shallow-$k$ 和不同 $k$ 的 mode classifier F1、模式间 embedding distance、模式内 MOS、切换边界的 spectral discontinuity。
- **Expected information**：判断浅扩散是否保留 CVT mode contrast，而非只提升总体自然度。

#### 限制 5：主观指标不足以验证旋律/音素正确性

- **Issue**：Table 1/2 主要是 MOS/CMOS。
- **Consequence**：自然度升高可能伴随 pitch 漂移、V/UV 错误或歌词可懂度下降。
- **Fix**：增加 F0-MAE/RMSE、V/UV accuracy、note-pitch accuracy、MCD/log-spectral distance、ASR WER/CER、mode classification accuracy，并分音域报告。
- **Expected information**：区分“听起来更自然”和“真正更符合乐谱/模式”。

#### 限制 6：声码器耦合

- **Issue**：SVS Table 1 依赖 PWG；OpenCpop 后续 pipeline 的 vocoder 还混用了 PopCS/约 70 h singing 数据。
- **Consequence**：声码器可能放大或掩盖 acoustic model 差异，跨数据集音质下降不一定是 DiffSinger acoustic model 的错。
- **Fix**：固定同一 NSF-HiFiGAN/PWG，另加 GT mel upper bound；分别在 in-domain 和 out-of-domain vocoder 上测试。
- **Expected information**：分离 mel 生成质量与 waveform reconstruction 质量。

#### 限制 7：BP 的“自适应”实际是全局平均

- **Issue**：每个样本先有 $k'$，最终取平均 $k$；未报告 per-sample dynamic inference。
- **Consequence**：难片段和易片段共享相同反向预算，模式过渡、起音、长音可能需要不同 $k$。
- **Fix**：保留 sample-wise $k'$，并设置 $k$ 的上限/下限；按音素、音高、mode、歌手评估收益和延迟。
- **Expected information**：验证真正动态 $k$ 是否比平均 $k$ 有额外收益。

### 14.2 非致命的报告缺口

- 未报告随机种子和多次训练均值。
- 未报告测试歌名、样本数量和每位听者的评分分布。
- 未报告 PopCS train/validation/test 的完整歌曲清单。
- 未报告 BP 分类准确率和 boundary $k'$ 方差。
- 未报告 noise schedule 的系统消融。
- 未给出代码 commit hash；代码后续版本包含论文发表后新增的 OpenCpop/PNDM 逻辑，复现时必须锁定版本。

---

## 15 · 复现路线

### 15.1 最小复现材料

1. DiffSinger 官方代码与确定 commit。
2. PopCS 申请并接受 CC BY-NC-SA 4.0 条款；不可将下载链接或数据复制到不允许的位置。
3. MFA、pypinyin、Parselmouth、mel 提取和 24 kHz/512 frame/128 hop 预处理。
4. 1 张 NVIDIA V100 级别 GPU 或等效显存/算力。
5. 预训练/自训 PWG 或与论文一致的 F0-driven PWG。
6. 训练配置：$T=100$、beta 从 $10^{-4}$ 到 0.06、$C=256$、$N=20$、$k=54$、Adam lr $10^{-3}$、batch 48。
7. 评测：固定测试歌曲，18 位听者或公开的逐样本评分协议；仅拿到 MOS 均值不能重建 CI。

### 15.2 有序步骤

1. 锁定官方 AAAI 论文与官方代码版本；记录 Python/PyTorch/CUDA/GPU。
2. 获取 PopCS，检查文件结构和官方申请约束；保留数据许可记录。
3. 按论文与仓库脚本生成 phoneme alignment、F0、mel，并核对帧数、80 mel bins、24 kHz。
4. 训练 FastSpeech 2 风格 auxiliary decoder 160k steps。
5. 训练 BP 30k steps；同时保存每个样本的 $k'$，不要只保留平均值。
6. 按 Algorithm 1 训练 denoiser 160k steps；记录 $t$ 采样分布，确认浅版本是否为 $1	o k$。
7. 分别运行 naive $T=100$ 与 shallow $k=54$；拆分 auxiliary、denoiser、PWG 的时间。
8. 对 $k$ 做完整 sweep，至少包含 25、40、54、70、100。
9. 在相同测试歌曲和相同 PWG 下计算 MOS/CMOS、F0-MAE、V/UV、mel 距离和 RTF。
10. 用 M4Singer 做跨歌手外部验证；用 leave-one-singer-out 而不是只随机切片。
11. 若加入 CVT mode，增加 mode condition 到 auxiliary decoder 和 denoiser，并测试 mode classifier、模式切换和 mode-specific $k$。

### 15.3 复现风险

| 风险 | 影响 | 缓解 |
|---|---|---|
| PopCS 申请制、版权音频不可公开 | 无法完全复核数据 | 保存许可证与申请凭证；只发布脚本/统计，不发布音频 |
| 官方代码后续变化 | 论文数字与仓库行为不一致 | 锁定 commit，记录配置和依赖 |
| F0/MFA 预处理差异 | pitch/对齐误差影响 mel | 逐文件核对帧数、F0 均值方差和 alignment |
| PWG 版本/训练集不一致 | MOS 受 vocoder 影响 | 使用论文一致 PWG，并报告 GT(Mel+PWG) upper bound |
| 单次训练随机性 | CMOS/MOS 不稳定 | 至少 3–5 个 seed，报告均值、SD、CI |
| 评测样本/听者不可得 | 无法严格复现主观表 | 发布样本清单和听者协议；补客观指标 |
| 新模式标签稀疏 | auxiliary prior 平均 mode | paired mode 数据、mode-balanced split、mode-aware k |

### 15.4 资源估算

- 论文报告：1× NVIDIA V100；warmup 约 16 h；main stage 约 12 h；共约 28 h（Appendix E，p.8）。
- **Reported/Unverified 区分**：这是作者环境和配置下的报告，不是 Windows 11、现代 CUDA 或其他 GPU 的保证。
- voice_models 若只做方法可行性验证，可先用预训练 acoustic/vocoder 和小规模 4-mode 子集；若要做正式比较，应保留完整多歌手训练和多 seed 预算。

---

## 16 · 带走的知识与待追问问题

### 16.1 带走的知识

1. **DiffSinger 的核心不是“扩散本身”，而是“扩散 + 一个会画出粗骨架的辅助解码器”**。浅扩散利用的是 decoder 的可用结构先验，而不是简单裁剪 DDPM 步数。
2. **浅扩散的数学依据是条件高斯 KL 下降**：随着噪声增加，真实 mel 与辅助 mel 的差异在 forward distribution 中被衰减；但这只证明输入轨迹接近，不保证 denoiser 一定恢复正确细节。
3. **浅扩散同时改变训练与推理**：Algorithm 1 让 $t$ 只在 $1\ldots k$ 采样，因此需要把“训练时间范围”和“推理起点”分开消融。
4. **PopCS 证据是单歌手证据**：117 首歌、约 5.89 h、1 位女性歌手，不能支持 singer diversity 或 style diversity 结论。
5. **论文的直接优势是对 FFT/L1 和 GAN-Singer 的 PopCS 听感对照，以及 RTF 加速**；FastSpeech 2 直接比较属于 DiffSpeech 的 TTS Table 3。
6. **VISinger 没有被原论文直接比较**；两者分别代表 cascaded acoustic diffusion 和 end-to-end variational/adversarial 路线，不能跨表格比较。
7. **OpenCpop 支持是论文之后的官方工程扩展**；M4Singer 的 DiffSinger 数字是外部 benchmark，不应写成 Liu et al. 2022 原始结果。
8. **扩散噪声预测的 epsilon 目标具有固定标准高斯方差，但输入信噪比和时间步权重会变化**；论文没有报告 score/noise target 的方差实验。
9. **对 CVT mode，最大的未知不是“能否加一个 one-hot”，而是 L1 auxiliary prior 是否会把 mode 平均掉，以及有限 $k$ 是否足够恢复 mode-specific 细节。**

### 16.2 对作者的追问

1. BP 的每个样本 $k'$ 分布是什么？为什么最终使用平均 $k$ 而不是逐样本 $k'$？
2. 训练 shallow denoiser 时只采 $t\le k$，与完整 $1\ldots T$ 训练相比，loss/梯度方差和最终多样性如何变化？
3. $k$ 在不同音高、音素、歌手和歌曲长度上是否稳定？
4. Table 2 的 CMOS 每个条件有多少样本和听者？置信区间、显著性检验和 seed 方差是多少？
5. 如果 auxiliary decoder 预测错误但仍具有“平均骨架”，浅扩散是否会把错误骨架固化？
6. mode condition 若在同一长句内切换，是否需要不同的 $k$ 或局部边界 predictor？
7. 是否能用 diffusion 的中间状态做 mode uncertainty/多样性估计，而不是只输出单个样本？

### 16.3 对 voice_models 的 3 个可执行结论

#### 结论一：DiffSinger 值得列为 P3 生成层候选 back-end，但应先作为“受控 mel 声学基线”，不是最终方案

**建议动作**：

1. 在 P3 建立 DiffSinger baseline：`lyrics + note/F0 + duration + CVT mode -> mel -> NSF-HiFiGAN/PWG`。
2. 保留官方浅扩散和 naive/full-depth 两条路径。
3. 在同一数据、同一声码器、同一 singer split 下与 NNSVS、VISinger/后续端到端模型比较。
4. 第一阶段只评估自然度、F0、V/UV、mode F1 和 RTF，不把 PopCS 的 MOS 直接移植到 voice_models。

**判断**：**值得纳入候选**，原因是代码公开、结构清晰、mel 声学模型可替换、浅扩散具有明确速度收益；但它不能单独承担 CVT 模式真实性证明。

#### 结论二：浅扩散对 mode 切换的代价是“更强的先验偏置 + 固定修复预算”，需要 mode-aware auxiliary decoder 和 mode-specific $k$ 审计

**建议动作**：

1. mode embedding 同时注入 auxiliary decoder、denoiser 和 BP，避免起点不带 mode 信息。
2. 对四个 CVT mode 做相同歌词/音高/时长的 paired generation。
3. 逐步比较 $k=25,40,54,70,100$ 的 mode F1、模式间距离、模式内自然度和切换边界连续性。
4. 若某些 mode 在 $k=54$ 下被平均，允许按 mode/音域/起音类型使用动态 $k$，而不是坚持全局一个边界。

**判断**：原论文没有证明浅扩散会损害 mode switching，但从 L1 prior 与有限反向步数机制可推导出该风险；在没有上述实验前，不应把 shallow 直接用于模式切换生产链路。

#### 结论三：先用 M4Singer 做跨歌手压力测试，再用 CVT 数据做真正的 mode 控制验证；不要把 OpenCpop 单歌手结果当作泛化

**建议动作**：

1. M4Singer：按 singer 留一测试，覆盖 SATB、vibrato/portamento 和不同音域；记录 DiffSinger 的 MOS-Q/MOS-P、F0-MAE、V/UV、RTF。
2. CVT 数据：在 Hinrichs/自建多歌手 CVT 标注数据上，增加 mode-balanced split 和 singer-held-out split。
3. 对比三种训练：full-depth、shallow global-$k$、shallow dynamic-$k$。
4. 最终把 `mode accuracy + naturalness + pitch fidelity + singer generalization + latency` 作为 P3 选择矩阵，而不是只看 MOS。

**判断**：M4Singer 是验证 singer/style diversity 的合理外部压力测试；OpenCpop 仍主要是另一套单歌手中文数据和后续工程 pipeline，不能替代跨歌手评估。

### 16.4 最终 calibrated verdict

**supported with important caveats（有重要保留的支持）**。Liu et al. 2022 在 AAAl-22 的正式实验中清楚展示了一个可运行的扩散 mel 声学模型，并在 PopCS 上用 Table 1、Table 2 和 RTF 结果支持浅扩散的质量/速度收益：3.85 vs 3.71 MOS、0.191 vs 0.348 RTF、去除浅机制 -0.500 CMOS；DiffSpeech 在 LJSpeech 上进一步支持了跨到 TTS 的方法迁移。Appendix A 的高斯 KL 推导为“中间轨迹接近”提供了正确的数学解释，但并没有证明逐样本恢复、跨歌手泛化或 CVT 模式保持。原论文单歌手、单数据集、主要依赖 MOS、缺少 noise/score 方差实验、没有 VISinger 直比，且后续 OpenCpop/M4Singer 证据不能回填为原始实验。因此，DiffSinger **值得作为 voice_models P3 生成层的候选 back-end 和扩散基线**，但 mode-aware 生产或科学结论必须补多歌手、mode-conditioned auxiliary prior、full-vs-shallow factorial ablation、动态 $k$ 和客观模式指标。

---

## 自检清单

- [x] §0 元信息卡含 URL、文件大小、SHA-1、论文版权与代码/数据许可区分。
- [x] 16 个 deep-read 部分齐全（§1–§16；另有必需的 §0 元信息卡）。
- [x] 摘要逐句完整翻译，保留数字、限定语和链接。
- [x] 正文翻译决策明确：9 页 + AAAI 保留版权，因此不做正文逐句全文翻译。
- [x] 覆盖 §1–§6、Appendix A–E、Algorithm 1–2、Table 1–4、Figure 1–7。
- [x] 明确区分 Reported / Derived / Unverified。
- [x] 审计 shallow diffusion 定义、$T/k$ 深度、full-depth trade-off、训练目标和方差变化。
- [x] 审计 mel loss、FastSpeech 2、GAN-Singer、VISinger 的直接性与不可比之处。
- [x] 审计 PopCS、OpenCpop、M4Singer 的歌手多样性、许可和论文/后续工程边界。
- [x] 明确指出 PopCS 是约 5.89 小时、1 位女性歌手；未把无法核实的 105.67 小时写入论文事实。
- [x] 每个核心数字给出 section/table/figure/page 锚点。
- [x] 给出 voice_models 的 3 个可执行结论。
- [x] 无 TODO、无占位符、无杜撰的论文实验数字。
- [x] 本次仅写入目标笔记并落盘 PDF；未修改其他论文笔记，未 git commit。
