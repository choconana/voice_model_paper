# `wang2022opencpop` · OpenCpop 中文精读笔记

> **论文**：Yu Wang, Xinsheng Wang, Pengcheng Zhu, Jie Wu, Hanzhao Li, Heyang Xue, Yongmao Zhang, Lei Xie, Mengxiao Bi (2022). *Opencpop: A High-Quality Open Source Chinese Popular Song Corpus for Singing Voice Synthesis*. Interspeech 2022, pp. 4242–4246. DOI: `10.21437/Interspeech.2022-48`。  
> **定位**：Tier A 核心库 · F 类公开数据集 · 中文 SVS 单歌手乐谱对齐基准。  
> **阅读模式**：`guided-standard`，并采用 deep-read skill 的 **Dataset and benchmark papers + universal claim-evidence audit**。  
> **核验日期**：2026-07-20。  
> **证据状态约定**：**【Reported】**=论文或权威页面明示；**【Derived】**=依据明示数字计算或紧邻推论，给出推导；**【Unverified】**=现有权威材料无法确认，绝不补猜。

---

## 1 · 一句话判断

> **OpenCpop 把“可用乐谱驱动训练的普通话流行歌声”做成了一个干净、紧凑且社区影响很大的单歌手事实基准：100 首歌、3,756 个片段、约 5.2 小时、44.1 kHz/24 bit，并用“音频反推 MIDI + MFA 粗对齐 + 专业人员在 Logic Pro/Praat 人工修订 + 全流程复核”提供音符—音节—音素边界；但它只能证明一位年轻专业女歌手、普通话流行歌曲、既定音域内的单音色 SVS 可学性，不能支撑 singer diversity、跨流派、跨性别或 cross-system phonation 的结论，而且论文没有给出任何对齐误差或一致性统计。**

**Calibrated verdict：supported with important caveats（有重要限定的支持）**。

- 对“OpenCpop 是一份可训练中文 SVS 的精细对齐语料”这一窄主张，数据生产链、公开格式和基线结果构成**中等偏强**支持。
- 对“3.70 MOS 因而证明数据集可靠”这一宽主张，证据仅为**中等**：MOS 同时受模型、声码器、实现与听测协议影响，不能单独隔离数据质量。
- 对“高质量对齐”“全面评测”“可泛化中文歌声”等更强表述，现有证据不够：缺少毫秒级边界误差、标注者一致性、跨歌手/跨流派测试和不确定性审计。

---

## 2 · 论文信息

### 2.1 权威书目信息

| 字段 | 核验结果 | 证据锚点 |
|---|---|---|
| `bibkey` | `wang2022opencpop` | `cvt_evt_literature.bib` entry |
| 正式标题 | *Opencpop: A High-Quality Open Source Chinese Popular Song Corpus for Singing Voice Synthesis* | ISCA Archive / DOI |
| 正式作者 | Yu Wang, Xinsheng Wang, Pengcheng Zhu, Jie Wu, Hanzhao Li, Heyang Xue, Yongmao Zhang, Lei Xie, Mengxiao Bi | Interspeech 元数据；论文 p. 4242 |
| 共同贡献 | Yu Wang、Xinsheng Wang | 论文首页 `*` |
| 通讯作者 | Pengcheng Zhu、Jie Wu | 论文首页 `†` |
| 机构 | 同济大学；上海视觉艺术学院；西北工业大学 ASLP；网易伏羲 AI Lab | 论文 p. 4242 |
| 正式发表 | Interspeech 2022，Incheon, Korea，2022-09-18 至 22 | 论文页眉 p. 4242 |
| 页码 | 4242–4246，共 5 页 | ISCA Archive |
| DOI | `10.21437/Interspeech.2022-48` | ISCA Archive |
| arXiv | `2201.07429v2`，首发 2022-01-19，v2 2022-01-20 | arXiv API |
| arXiv 状态 | 预印本注释为 “will be submitted to Interspeech 2022” | arXiv API |
| 正式 PDF | https://www.isca-archive.org/interspeech_2022/wang22b_interspeech.pdf | ISCA |
| arXiv PDF | https://arxiv.org/pdf/2201.07429v2 | arXiv |
| 官方项目页 | https://wenet-e2e.github.io/opencpop/ | OpenCpop Team |
| 官方 GitHub | https://github.com/wenet-e2e/opencpop | WeNet |
| 官方申请页 | https://wenet-e2e.github.io/opencpop/download/ | OpenCpop Team |
| 官方许可页 | https://wenet-e2e.github.io/opencpop/liscense/ | OpenCpop Team；页面路径保留原拼写 `liscense` |

### 2.2 书目信息纠错

用户任务标题中的“**Wang, Yi, He, Lu & Sun 2022**”与权威元数据**不匹配**。本篇正式作者是上表九人；项目 BibTeX `wang2022opencpop` 的作者序与 ISCA 一致。本文也**不是 ICASSP 论文**：当前检索到的同题正式版本只有 **Interspeech 2022**，未发现同题 ICASSP 正式全文。后文统一按 ISCA 正式版本引用。

### 2.3 版本、附录与补充材料核验

- **【Reported】** Interspeech 正式版为 5 页，正文含 Abstract、§1、§2（2.1–2.5）、§3（3.1–3.3）、§4、Acknowledgements、References。
- **【Reported】** arXiv 当前为 v2，正文内容与正式版核心数字和表图一致。
- **【Unverified】** 未发现单独 appendix、supplementary PDF、附加实验协议、标注手册或 datasheet；官方项目页提供格式、分布图、歌单和合成 demo，但不等于论文附录。
- **【Reported】** 论文 PDF 标明 `Copyright © 2022 ISCA`；未发现论文正文采用允许改编/翻译的 Creative Commons 声明。
- **重要区分**：数据集的 CC BY-NC-ND 4.0 **不自动覆盖论文版权**。

---

## 3 · 论文正文结构概览

| 顺序 | 章节 | 本节作用 | 与论证链的连接 |
|---|---|---|---|
| 1 | Abstract（p. 4242） | 概括 100 首普通话流行歌、单女歌手、44.1 kHz、人工边界、SVS 基线与 3.70 MOS | 先给数据集、方法和结果的最短闭环 |
| 2 | §1 Introduction（p. 4242–4243） | 说明 TTS 只需音频+文本，而 SVS 还需乐谱；OpenSinger/PopCS 缺准确乐谱 | 从“中文 SVS 有研究”推进到“可对齐公开语料仍缺” |
| 3 | §2 The creation of Opencpop（p. 4243–4244） | 数据集论文主体：选歌、录音、MIDI/TextGrid 标注、切分、统计 | 回答数据从哪里来、如何成为训练样本 |
| 3.1 | §2.1 Songs and the singer（p. 4243） | 从 300 首候选筛到 100 首；描述一位年轻专业女歌手 | 建立语料覆盖与人口边界 |
| 3.2 | §2.2 Recording（p. 4243） | 专业录音棚、干声、耳机伴奏、44.1 kHz/24 bit | 建立音频质量与可训练性 |
| 3.3 | §2.3 Labeling（p. 4243–4244） | 列出音符、音素、音节、词、句、连音和换气标签 | 建立“精细对齐”的操作定义 |
| 3.3.1 | §2.3.1 MIDI annotation（p. 4243） | Logic Pro 从录音生成初始 MIDI，专业人员手调 | 避免把原谱误当成实际演唱 |
| 3.3.2 | §2.3.2 TextGrid annotation（p. 4243–4244） | MFA 粗对齐，Praat 人工修正；音符边界再贴合音节边界 | 融合乐谱层与语音层 |
| 3.4 | §2.4 Post processing（p. 4244） | 句级切分、8 秒上限、95/5 歌曲级 train/test split | 把长录音转成模型样本和基准协议 |
| 3.5 | §2.5 Statistics（p. 4244–4245） | BPM、片段时长、音高、音素分布 | 论证覆盖范围，而非泛化范围 |
| 4 | §3 Baseline systems and experiments（p. 4245–4246） | TFSing、CFSing、CpopSing + HiFi-GAN；客观与 MOS 评测 | 给数据集做“可训练性” sanity check |
| 4.1 | §3.1 Methods（p. 4245） | FastSpeech 2 改为乐谱条件；Conformer 与对抗损失变体 | 定义三条基线 |
| 4.2 | §3.2 Implementation details（p. 4245） | 降采样至 22.05 kHz、80-bin mel、12.5 ms 帧移 | 给出少量复现参数 |
| 4.3 | §3.3 Results（p. 4245–4246） | F0-RMSE、F0-PCC、duracc、MOS | 支撑数据可用性，但不能隔离标注质量 |
| 5 | §4 Conclusions（p. 4246） | 重申首个开放可访问、人工标注的高质量普通话歌声语料 | 回扣论文缺口 |
| 6 | Acknowledgements / References（p. 4246） | 交代 WeNet 维护与音乐专业支持；列 37 篇参考文献 | 说明生态来源，不增加新实证 |

**论证链**：

`中文 SVS 需要音频+歌词+准确乐谱 → 既有公开中文语料缺精确乐谱 → 录制一位专业女歌手的 100 首流行歌 → 从实际录音反推并人工修订 MIDI/音素边界 → 歌曲级切分与基线训练 → MOS/F0/时长结果显示数据可用于单歌手 SVS → 发布为社区基准`

**薄弱链条**：最后一步把“一个具体模型能在此数据上学出可听歌声”扩成“数据可靠”，但没有用独立标注审计隔离数据质量，也没有跨歌手或跨流派证据。

---

## 4 · 摘要全文翻译

### 4.1 忠实中文翻译【Reported：Abstract, p. 4242】

本文介绍 **OpenCpop**，一套面向歌声合成（singing voice synthesis, SVS）的、公开可获取的高质量普通话歌唱语料库。该语料库由 **100 首普通话流行歌曲**构成，由一位专业女歌手演唱。音频文件以录音棚质量、**44,100 Hz** 采样率录制，并提供相应的歌词与乐谱。所有歌唱录音都进行了音系标注，包括**音素边界**和**音节（音符）边界**。为了展示所发布数据的可靠性，并为未来研究提供基线，我们构建了基于深度神经网络的 SVS 基线模型，并同时采用客观指标和主观平均意见分（mean opinion score, MOS）进行评估。实验结果表明，在本数据库上训练得到的最佳 SVS 模型取得了 **3.70 MOS**，这表明所提供语料库具有可靠性。OpenCpop 已发布到开源社区 **WeNet**；语料库以及合成示例可在项目主页找到。

### 4.2 用大白话说

- **问题**：中文歌声合成不能只靠“歌词—音频”，还需要知道每个字、音素和音符在时间轴上的准确位置。
- **做了什么**：录一位专业女歌手唱 100 首中文流行歌，再由软件给出初稿、专业人员逐步修正 MIDI 和 TextGrid。
- **发现了什么**：三种基线中 CpopSing 的预测时长 MOS 为 3.70；真实录音 MOS 为 4.51。
- **为什么重要**：它成为 DiffSinger 等中文 SVS 工作广泛采用的标准单歌手语料格式和测试集。
- **最大限制**：它验证的是“一个歌手的一种语料能否训练”，不是“模型能否跨歌手、跨性别、跨流派或识别发声体系”。

---

## 5 · 正文全文翻译或翻译范围说明

**翻译决策：不提供正文逐段全文翻译；提供覆盖每个 section/subsection 的细致中文总结。**

理由如下：

1. **长度条件满足**：正式论文仅 5 页，低于 deep-read skill 通常采用的 8 页阈值。
2. **完整文本可得**：ISCA 正式 PDF 与 arXiv v2 均可阅读。
3. **许可条件不满足全文改编的稳健标准**：正式 PDF 标明 `Copyright © 2022 ISCA`，未发现允许翻译/改编的开放许可。
4. 数据集的 **CC BY-NC-ND 4.0** 许可不能外推到论文；而且 `ND` 本身禁止公开分发改编材料。
5. 因此按 skill 政策，保留用户明确要求的**摘要完整忠实翻译**，正文则对每个小节给出细粒度总结、数字锚点、方法解释和审计，不做可能越过版权边界的整篇译文。

---

## 6 · 正文逐节细致总结

### 6.1 §1 Introduction（p. 4242–4243）

**目的**：建立中文 SVS 的数据缺口。

**推理步骤**：

1. **【Reported】** SVS 的输入是文本和乐谱信息，例如音符与速度；应用包括虚拟形象和艺术创作。
2. **【Reported】** 端到端 TTS 通常可以仅凭音频和文字转写训练；论文以 LJ-Speech、VCTK、AISHELL-3、DiDiSpeech 为例。
3. **【Reported】** SVS 不同：除了歌词，还需要音符、音符边界等乐谱信息。
4. **【Reported】** OpenSinger 与 PopCS 虽然是中文歌唱数据，但缺少准确乐谱，需要自动 F0 算法估计粗略音高，作者据此认为它们难以满足高质量 SVS。
5. **【Reported】** 歌手即使依据已有乐谱演唱，也很难逐时刻完全对齐原谱；所以必须由音乐专业人员做声音修形或乐谱重标，这使语料建设比 TTS 昂贵。
6. **【Reported】** OpenCpop 的方案是：100 首普通话流行歌、一个专业女歌手、44.1 kHz、约 5.2 h、人工修订的音素化乐谱，再用基线系统验证。

**本节做得好的地方**：准确指出“原始创作乐谱 ≠ 实际演唱乐谱”，这是 SVS 数据集与普通 TTS 语料的核心差异。

**本节未解决的地方**：

- “高质量”的操作定义主要是录音棚、专业歌手、人工修订和合成 MOS，没有独立的音频/标注质量阈值。
- “首个可访问公开高质量普通话语料”的优先权主张依赖作者对既有资源的筛选标准；论文没有系统检索协议。
- 文中一次出现 `Mandarin SAS corpus`，结合全文应为 `SVS` 的排版错误。

**过渡**：问题从“缺数据”转到 §2“怎样生产这份数据”。

### 6.2 §2 The creation of Opencpop（p. 4243–4245）

#### 6.2.1 §2.1 Songs and the singer（p. 4243）

**选歌流程【Reported】**：

1. 根据若干中国流行音乐榜单建立 **300 首**候选歌本；论文未给榜单名称、抓取日期和排名区间。
2. 删除歌词含非中文字符的歌曲。
3. 统计 BPM，优先选择候选集中较少见的 BPM。
4. 类似地优先选择含低频音素的歌曲。
5. 最后补入能覆盖尽可能多音素的歌曲，形成 **100 首**录音清单。

**歌手【Reported】**：一位“年轻、专业”的女歌手，其音域能够演唱全部入选歌曲。论文未报告年龄、声部、训练年限、方言背景、音域端点、录音总天数或声音健康筛查。

**覆盖审计**：

- **Singer diversity**：1 人；性别单一；不存在跨歌手独立样本。
- **Genre balance**：选样框明确是“China Pop songs”，官方歌单也只给歌名、拍号与 BPM，**没有民歌、美声、戏曲、摇滚子类或演唱法标签**。
- 因而稳健表述是“100 首被项目归为普通话流行歌曲的曲目”；不能把歌名中带古风意象的作品重新推断为民歌，也不能据歌手“专业”推断为美声唱法。
- **【Derived】** 官方 100 首歌单中，97 首为 4/4，3 首为 3/4（ID 005、076、097）；这是节拍结构，不是流派多样性。

#### 6.2.2 §2.2 Recording（p. 4243）

**【Reported】**：

- 在混响足够小的专业录音棚录制。
- 每条音频是独立干声轨，不含背景伴奏。
- 歌手通过耳机听伴奏，以维持音高与节奏稳定。
- WAV，**44,100 Hz / 24 bit**。

**未报告【Unverified】**：麦克风型号、音频接口、麦距、房间 RT60、实际 SNR、峰值电平、动态处理、去噪/修音链、录音日期与批次效应。故“studio quality”是场景描述，不是可复现的声学规格。

#### 6.2.3 §2.3 Labeling 总览（p. 4243–4244；Fig. 1–2）

**人工标注维度【Reported】**：

- note pitch / note boundary
- phoneme boundary
- syllable boundary
- word boundary
- utterance boundary
- slur indicator
- breath/aspirate boundary
- silence/rest

Fig. 1 的关键说明是：为图面简洁，quality assurance 只画在 TextGrid 之后，**实践中每个流程都有人类 double check**。这是对“有人复核”的直接证据，但不是复核精度统计。

Fig. 2 展示同一片段的汉字、拼音音节、音符、音符时长、音素、连音标志。`rest` 对应 `SP`（silence）或 `AP`（aspirate）。

#### 6.2.4 §2.3.1 MIDI annotation（p. 4243）

**为什么不直接抄原谱**：专业歌手也不会与原谱严格逐帧一致，直接使用原谱会造成时长与音高错配。

**管线【Reported】**：

`录制音频 → Logic Pro 自动生成初始乐谱/MIDI → 专业标注者手动修正 → 在 TextGrid 阶段继续调整音符边界`

**方法学含义**：OpenCpop 的 MIDI 更接近“对这次实际表演的符号化描述”，而非保留作曲者意图的原始出版谱。它适合监督 SVS，但不适合研究“演唱相对原谱偏离多少”，因为原谱与表演谱没有作为一对同时保留并评测。

**未报告【Unverified】**：Logic Pro 版本、自动转写参数、音高量化规则、滑音/颤音如何归并为离散音符、标注者人数、每首耗时、返工率和 MIDI pitch error。

#### 6.2.5 §2.3.2 TextGrid annotation（p. 4243–4244）

**管线【Reported】**：

1. 从 MIDI 阶段取 note pitch 与 note duration。
2. 用 Montreal Forced Aligner（MFA）产生音素—音频粗边界。
3. 专业标注者在 Praat 中人工修订最终音素边界。
4. 由音素边界得到音节边界。
5. 调整 MIDI 音符边界，使其与音节边界一致。
6. 对连音造成的音素重复加 `slur` 标记；另标换气音。

**关键操作假设**：论文明确主张每个音节边界与一个音高边界对齐。多音拖腔通过重复音素/音符和 slur 指示来展开，而不是把一整个汉字只绑定一个长音符。

**对齐质量审计**：

- **已有人工作业与 double check【Reported】**。
- **没有 alignment accuracy【Unverified】**：未报告边界与专家金标准的平均绝对误差、±20/40 ms 命中率、音符 F1、音高错误率或标注者一致性。
- Table 1 的 `duracc=0.879–0.885` 是**模型预测音素时长的准确度**，不是人工标注准确度；二者不可混淆。
- “professional annotators”没有人数、资格或分工定义；无法判断同一条是否由第二位独立标注者盲审。

#### 6.2.6 §2.4.1 Audio segmentation（p. 4244）

**【Reported】**：

1. 先按句子及其人工边界切分。
2. 超过 **8 s** 的片段继续切。
3. 优先在片段内部 `SP` 的结束边界切；若没有 `SP`，在韵律分析所得边界切。
4. 删除纯静音片段。
5. 最终 **3,756 utterances，约 5.2 h**。

**【Derived】平均片段时长**：

\[
5.2\times 3600 / 3756 \approx 4.98\ \text{s/utterance}.
\]

这是用四舍五入后的 5.2 h 计算，因此只能写“约 4.98 s”。

#### 6.2.7 §2.4.2 Training set split（p. 4244；Fig. 3）

**【Reported】**：

- 测试集：手工挑选 5/100 首歌，共 206 utterances。
- 训练集：其余 95 首，共 3,550 utterances。
- Fig. 3 用小提琴图比较训练集与 5 首测试歌的音高；作者意图覆盖高、低、中音高情况。

**【Derived】**：

- 歌曲比例：训练 95%，测试 5%。
- utterance 比例：训练 \(3550/3756=94.52\%\)，测试 \(206/3756=5.48\%\)。
- 在论文所述切分下，同一首歌不会同时进入 train/test，因而避免了直接的**同曲片段泄漏**。

**文本内部问题**：论文把 Test-2100 同时写成“高音高”和“中音高”例子，显然至少一处标签有排版/指代错误；不能擅自推断作者本想写哪一首。

**与官网矛盾**：论文说 5 首是 **handpicked**，当前官方首页却说 **randomly chosen**。正式论文应优先作为协议依据；官网简述应视为不一致元数据，而非覆盖正式版。

#### 6.2.8 §2.5 Statistics（p. 4244–4245；Fig. 4–7）

**BPM【Reported】**：40–130；大多数歌曲落在 58–94。Fig. 4 给分箱分布。官方歌单逐曲列 BPM，但论文没有报告均值、中位数或 train/test 分层平衡。

**片段时长【Reported】**：最短 1.8 s，最长 8.0 s；多数在 3–7 s（Fig. 5）。

**【Derived】3–7 s 比例**：Fig. 5 对应 3–7 s 的八个分箱计数为 339、558、502、339、359、400、299、414，合计 3,210；因此

\[
3210/3756=85.46\%.
\]

**音高【Reported】**：Fig. 6 以 MIDI note number 作横轴并注明 A4=69=440 Hz；正文声称音符主要落在 56 到 70。

**重要内部数值纠错【Derived】**：正文把 MIDI 56 写成 “G#3, 196 Hz”，把 MIDI 70 写成 “B4, 494 Hz”。按其自己给出的 A4=69=440 Hz 和标准公式

\[
f(p)=440\times 2^{(p-69)/12},
\]

实际应为：

- MIDI 56 = G#3/Ab3 ≈ **207.65 Hz**；196.00 Hz 是 MIDI 55（G3）。
- MIDI 70 = A#4/Bb4 ≈ **466.16 Hz**；493.88 Hz 是 MIDI 71（B4）。

因此“主要 MIDI 56–70”可保留，但括号中的音名/频率整体错位一半音。Fig. 6 横轴画到 49–78；论文没有用文字明确这些端点是否都是稳定覆盖边界，所以不应把 49–78直接宣传为“有效音域保证”。

**音素【Reported】**：Fig. 7 展示音素计数；作者称覆盖全部普通话音素，最低频的 `iong` 也出现 **25 次**。

**音素覆盖边界**：这里的“全部”是 OpenCpop 拼音—音素映射表中的普通话 initial/final inventory，不等于覆盖所有方言音位、声调实现、连读变体或声乐发音变体。论文也未给 train/test 各自的音素频率，25 次总计并不能保证测试集包含该低频音素。

### 6.3 §3 Baseline systems and experiments（p. 4245–4246）

#### 6.3.1 §3.1 Methods（p. 4245）

**共同框架【Reported】**：二阶段 SVS，即 acoustic model 预测 mel spectrogram，HiFi-GAN 把 mel 重建为波形。

**TFSing**：以 FastSpeech 2 的 Transformer block 为基础；编码器输入是 phoneme embedding 与 note embedding 的拼接，不预测原 FastSpeech 2 的 energy/pitch 分支。

**Duration predictor**：除音素级损失外加入音符级 duration loss；输入还包括 note duration、slur、音素在音符内的位置和每音符音素数。

**CFSing**：把 Transformer block 换成 Conformer，以增强局部建模；mel 仍只用 L1 损失。

**CpopSing**：在 CFSing 上增加谱图对抗训练，参考 HiFiSinger 的子频带损失，并加入多长度谱图对抗损失。

**核心比较逻辑**：

- TFSing → CFSing：测试 Conformer 是否改善局部上下文。
- CFSing → CpopSing：测试对抗 mel 损失是否改善感知质量。

**复现缺口**：论文未给网络层数、hidden size、优化器、学习率、batch、步数、随机种子、判别器结构、损失权重和验证集策略。

#### 6.3.2 §3.2 Implementation details（p. 4245）

**【Reported】**：

- 原始 44.1 kHz 下采样至 **22.05 kHz**。
- 80-band mel spectrogram。
- frame shift **12.5 ms**，即每秒 80 帧。
- HiFi-GAN 先用真实音频—真实谱图对训练，再用合成谱图—真实音频对微调。

**未报告【Unverified】**：FFT size、window length、mel 上下限、F0 提取器、声码器具体配置、数据增强和硬件。

#### 6.3.3 §3.3 Results（p. 4245–4246；Table 1）

**客观评测【Reported】**：全部测试样本；F0-RMSE、F0-PCC、duration accuracy。为匹配长度，F0-RMSE/PCC 在使用**真实音素时长**合成的音频上计算，因此不是完全端到端预测时长条件。

**主观评测【Reported】**：从测试集随机取 30 个样本；MOS 1–5；每条音频由 20 位听者评分。论文没有报告独立听者总人数、招募背景、随机化、耳机筛查、盲测、置信区间计算方式或显著性检验。

**结果【Reported：Table 1, p. 4245】**：见 §11 逐项解释。

**作者结论【Reported】**：CpopSing 预测时长 MOS=3.70，接近“good”；Conformer 和 mel 对抗训练有效；长尾音高仍难，尤其是训练分布外音高。

**审计结论**：

- CpopSing 的主观分最好，但 CFSing 的 F0-RMSE 更低，TFSing/CFSing 的 duracc 也高于 CpopSing；没有单一模型统治所有指标。
- CpopSing 与 CFSing 的 MOS 差仅 0.03（预测时长）和 0.03（真实时长），论文未做显著性检验，不能断言差异可靠。
- 真实录音 MOS=4.51，CpopSing=3.70，仍差 **0.81**；数据可训练不等于已达到真实质量。
- 基线暴露了 pitch long tail，反而支持“音高覆盖并不均衡”的限定。

### 6.4 §4 Conclusions（p. 4246）

**【Reported】**：作者重申 OpenCpop 主要服务 SVS，录音具人工音素与音符边界，并在“据作者所知”的限定下称其为首个开放可访问、高质量、人工标注的普通话歌唱语料，能够开启更多 SVS 研究。

**审计**：结论没有重复 3.70 MOS，措辞比摘要更保守；但“first”与“high-quality”仍缺独立系统审计。结论应严格限于 2022 年作者定义的“可访问 + 普通话 + 人工乐谱/边界”组合。

### 6.5 Acknowledgements 与 References（p. 4246）

- **【Reported】** 感谢 WeNet 社区及 Binbin Zhang 协助发布。
- **【Reported】** 感谢网易雷火音频部门人员提供音乐基础方面指导。
- 参考文献覆盖 TTS、声码器、中文 SVS、既有歌唱语料、Praat、Conformer 与 Learn2Sing。
- 没有附录、标注者协议、数据卡、伦理声明或作者贡献表。

---

## 7 · 名词术语清单

| 原词 | 中文 | 初学者定义 | 本文角色 | 易混淆点 |
|---|---|---|---|---|
| SVS | 歌声合成 | 从歌词和乐谱生成歌声 | 数据集目标任务 | 不等于 SVC；SVC 是把现有歌声换音色 |
| TTS | 文本转语音 | 从文字生成说话声 | 对照任务 | TTS 通常不需要音符轨 |
| musical score | 乐谱 | 音符音高、时长、速度等符号描述 | SVS 条件 | OpenCpop 的 MIDI 是按实际表演修订，不是简单原谱 |
| MIDI | 乐器数字接口/符号乐谱 | 离散记录音符编号和时值 | 乐谱文件与 note labels | MIDI note 不是连续 F0 曲线 |
| F0 | 基频 | 声带周期振动的基本频率 | 客观音高评测 | note pitch 是离散目标，F0 含颤音/滑音 |
| TextGrid | Praat 标注文件 | 保存分层时间边界 | 音素、音节、词等边界 | 不是音频文件 |
| MFA | Montreal Forced Aligner | 用声学/词典模型给音素自动粗对齐 | 标注起点 | 论文最终边界经过人工修订 |
| phoneme | 音素 | 区分发音的最小语言单位 | 最细语言标签 | 普通话 initial/final 映射不等于完整语音学 allophone |
| syllable | 音节 | 普通话通常对应一个汉字读音 | 与 note 边界对齐 | 一音节可因 melisma 对应多音符 |
| slur | 连音/拖腔标志 | 一个音节跨多个音符时的延续关系 | Fig. 2 与标签第 7 列 | 不等于滑音 glissando |
| SP | silence/pause | 静音或停顿 | 切分优先点、rest 对应物 | 不等于换气声 |
| AP | aspirate | 换气/送气声段 | 明示的呼吸标签 | 不是普通辅音音素 |
| utterance | 片段 | 切分后用于训练的短音频 | 3,756 个样本 | 不是独立歌手或独立歌曲；独立歌曲只有 100 首 |
| FastSpeech 2 | 非自回归声学模型 | 并行预测谱图与时长 | TFSing 基础 | 论文移除了原版能量/音高预测方式 |
| Conformer | 注意力+卷积网络 | 同时建模长距离与局部模式 | CFSing/CpopSing | 模型名不是数据标注方法 |
| HiFi-GAN | 神经声码器 | 把 mel 谱变成波形 | 三个系统共用 | MOS 同时受其影响 |
| adversarial loss | 对抗损失 | 让生成谱图骗过判别器 | CpopSing 感知增强 | 不能据此证明数据标注更准 |
| MOS | 平均意见分 | 人听后按 1–5 打分取平均 | 主观自然度 | 不直接测对齐准确度 |
| F0-RMSE | F0 均方根误差 | 预测与真实 F0 差异尺度 | 客观音高指标 | 论文未明示单位；低为好 |
| F0-PCC | F0 皮尔逊相关 | 两条 F0 曲线形状同步程度 | 客观音高指标 | 高相关不代表绝对音高误差小 |
| duracc | 时长准确度 | 聚合比较预测与真实音素帧数 | 时长模型指标 | 不是 annotator accuracy |
| CC BY-NC-ND 4.0 | 署名-非商业-禁止演绎 | 可在署名、非商业条件下分享原样材料；不得公开分发改编物 | 当前数据许可 | 与 M4Singer/GTSinger 的 BY-NC-SA 不同 |

---

## 8 · 零基础背景课

### 8.1 日常类比

把 SVS 数据看成“卡拉 OK 字幕、五线谱和干声轨的统一工程文件”：

- 只有歌词，模型知道“唱什么字”，但不知道每个字唱多高、唱多久。
- 只有原谱，模型知道作曲者写什么，却不知道歌手实际提前、拖后、换气、颤音或把一个字拆成几音。
- OpenCpop 的工作就是把**实际干声**重新配上一份贴合表演的 MIDI 和多层时间轴。

### 8.2 为什么原谱不能直接作金标准

歌手会做颤音、滑音、抢拍、延长、换气和音区调整。原谱中的一个四分音符只是结构意图；实际 F0 是连续曲线，边界也未必落在理论拍点。OpenCpop 选择“从音频反推、再人工修订”的方案，牺牲了研究原谱偏差的能力，却提高了监督学习的时间一致性。

### 8.3 三种不同的“对齐准确”

1. **音素—音频边界准确**：人工时间点离真实发音变化多远。
2. **音符—音频准确**：离散音符是否代表实际主音高，边界是否覆盖演唱音符。
3. **跨层一致**：音节、音素和音符层是否互相兼容。

OpenCpop 对第 3 种给出了明确操作规则和人工复核，对前两种没有报告数值误差。

### 8.4 数据集论文与算法论文的不同

- **数据集论文**应首先交代来源、采样框、录音、标签、质量控制、切分、许可、伦理、版本与偏差；baseline 主要证明“能用”。
- **算法论文**应隔离方法增益，要求强基线、公平调参、消融、多随机种子、显著性和跨域泛化。
- OpenCpop 是“数据集 + 小型算法基线”的混合体，但核心贡献仍是数据。不能因为 CpopSing 有对抗损失，就把论文主要贡献误读为新 SVS 架构。
- 与 `proutskova2012phonation_dataset.md` 相比：Proutskova 2012 更纯粹地发布受控 phonation 数据，几乎不做 ML；其算法验证在 2013 姊妹论文。OpenCpop 则把数据发布与三个 SVS 基线放在同一篇 5 页论文中。

### 8.5 与 phonation research 的概念距离

OpenCpop 标注“唱什么音素、什么音高、持续多久”，并未标注“以什么发声模式唱”。CVT、EVT、Sundberg phonation、breathy/pressed、belt/falsetto 都不是它的标签维度。高采样率和干声有利于后续声学分析，但**没有标签就不能直接监督 cross-system phonation**。

---

## 9 · 论文逻辑地图与贡献拆解

### 9.1 `problem → gap → idea → mechanism → evidence → conclusion`

| 环节 | 内容 | 锚点 | 评估 |
|---|---|---|---|
| Problem | 中文 SVS 需要歌词、音符和准确时间边界 | §1, p. 4242–4243 | **Strong**：任务需求清楚 |
| Gap | OpenSinger/PopCS 缺准确乐谱；公开精标普通话 SVS 语料不足 | §1 | **Moderate**：合理但非系统综述 |
| Idea | 发布 100 首、单女歌手、5.2 h 的精标流行歌语料 | §1–2 | **Strong**：数据规格直接可查 |
| Mechanism | Logic Pro/MFA 粗标 + 专业人员 MIDI/Praat 修订 + 全流程 double check | Fig. 1；§2.3 | **Moderate**：流程清楚，精度未量化 |
| Evidence | 覆盖统计 + 三个 SVS baseline + 30 样本 MOS | Fig. 3–7；Table 1 | **Moderate**：证明可训练，不隔离数据质量 |
| Conclusion | 首个开放可访问的高质量人工标注普通话歌唱语料 | §4 | **Moderate**：限定到 2022 与作者定义才成立 |

### 9.2 声称贡献与实际支持

| 贡献 | 作者声称 | 支持情况 | 证据强度 |
|---|---|---|---|
| C1：普通话 SVS 公开语料 | 可公开获得 | 现有官网和申请表仍在线 | **Moderate**：可申请，未验证本次实际交付 |
| C2：高质量录音 | 专业棚、干声、44.1 kHz/24 bit | 录音场景明确 | **Moderate**：无设备/SNR/RT60 |
| C3：人工精细标注 | 音素、音节、音符等边界 | 半自动初稿+人工修订+double check | **Moderate**：无误差/一致性 |
| C4：覆盖普通话音素与多 BPM | `iong` 最少 25；BPM 40–130 | Fig. 4、7 | **Moderate**：总量覆盖，不等于 split 覆盖 |
| C5：数据可靠 | 最佳模型 3.70 MOS | Table 1 | **Weak–Moderate**：模型/声码器混杂 |
| C6：基线促进未来比较 | 三模型、固定 5 歌测试 | 结果表与 demo | **Moderate**：代码/超参不全，测试公开后可过拟合 |

### 9.3 真实创新是什么

真正创新不是一种全新的声学网络，而是把以下四件事组合为可公开复用的数据产品：

1. 按实际演唱反推 MIDI；
2. 把乐谱、语言和换气/连音层对齐；
3. 用歌曲级固定切分建立中文 SVS 常用协议；
4. 以 WeNet 页面公开格式与样例。

---

## 10 · 方法精读

### 10.1 可执行的数据生产管线

```text
中国流行榜单候选 300 首
  → 删除含非中文字符歌词
  → 稀有 BPM 优先
  → 稀有音素优先 + 最大化音素覆盖
  → 100 首
  → 一位年轻专业女歌手在专业棚听伴奏录干声（44.1 kHz/24 bit）
  → Logic Pro 从音频生成 MIDI 初稿
  → 专业人员修正音高/音符边界
  → MFA 生成音素粗边界
  → 专业人员在 Praat 修正音素/音节/词/句/换气边界
  → 再把 note boundary 对齐 syllable boundary
  → 每一步人工 double check
  → 句级切分；>8 s 再按 SP/韵律边界切
  → 3,756 utterances / ~5.2 h
  → 95 首训练、5 首测试
```

### 10.2 数据设计决策及代价

| 决策 | 收益 | 代价 |
|---|---|---|
| 单一专业女歌手 | 避免 timbre 混杂，适合单音色 SVS | 无法测 singer generalization |
| 只选普通话流行歌曲 | 任务集中、歌词与市场场景明确 | 无民歌/美声/戏曲平衡 |
| 从实际音频反推 MIDI | 乐谱更贴表演 | 不能直接研究表演偏离原谱 |
| MFA 后人工修订 | 比纯自动边界可信 | 成本高；精度仍未量化 |
| note boundary 对齐 syllable boundary | 简化跨层监督 | 可能把复杂辅音起始、滑音与音符转折压进规则 |
| 歌曲级切分 | 避免同曲 utterance 泄漏 | 同歌手、同录音链、同选曲风格仍完全共享 |
| 测试集手工挑音高 | 可覆盖高/中/低例子 | 不是随机无偏估计；官网又称随机 |

### 10.3 关键计算卡 1：MIDI 音高到频率

**目的**：把 Fig. 6 的 MIDI 编号转换为 Hz，并审计正文音名。

**来源**：标准十二平均律定义；论文给 A4=69=440 Hz，但未写公式。

\[
f(p)=440\times 2^{(p-69)/12}.
\]

- \(p\)：MIDI note number，整数时是半音音符。
- 69：A4 的 MIDI 编号。
- 440：A4 的频率，Hz。
- 每增加 12，频率翻倍。

**例**：\(p=56\)：

\[
440\times2^{-13/12}\approx207.65\text{ Hz}.
\]

这直接揭示论文把 MIDI 56 标成 196 Hz 的一半音错误。音高统计可用，括号音名需纠正。

### 10.4 关键计算卡 2：duration accuracy

OpenCpop 只说指标 follow [37]；公式来自其引用的 Learn2Sing，而非 OpenCpop 正文直接给出：

\[
\mathrm{duracc}=1-\frac{\sum_{i=1}^{N}|\hat d_i-d_i|}{\sum_{i=1}^{N}\max(\hat d_i,d_i)}.
\]

- \(N\)：测试集中全部音素数。
- \(\hat d_i\)：第 \(i\) 个音素的预测帧数。
- \(d_i\)：真实标注帧数。
- 1 表示完全一致；越低表示总时长偏差越大。

**小例子【Derived】**：真实帧数 `[8, 12]`，预测 `[10, 9]`，则误差和 5，分母 \(10+12=22\)，`duracc=1-5/22=0.773`。

**限制**：这是对所有音素聚合的相对误差；长音素占比大，且不显示边界偏差发生在哪类音素。

### 10.5 F0 指标为什么不能单独证明数据好

- F0-RMSE 低：绝对音高更接近。
- F0-PCC 高：走势更同步。
- 两者在**真实音素时长条件**下计算，回避了预测时长造成的错位。
- 它们同时依赖声学模型和 F0 提取过程；论文未给提取器与单位。
- 因而它们是系统性能指标，不是标注 gold quality 指标。

### 10.6 训练与推理的区分

**训练**：歌词音素、音符、真实边界等条件进入声学模型，学习 mel；HiFi-GAN 学 mel→waveform。

**推理**：给歌词+乐谱，由 duration predictor 预测音素时长，再合成 mel 和波形。Table 1 同时给 `predict dur` 与 `gt dur` MOS，后者是上界型条件，不代表真实部署。

---

## 11 · 实验逐项详解

### 11.1 实验 1：Transformer vs Conformer

| 字段 | 内容 |
|---|---|
| 问题 | Conformer 的局部卷积建模是否优于纯 Transformer？ |
| 输入 | 同一 OpenCpop train/test split、同类歌词/音符条件 |
| 改变量 | TFSing 的 Transformer block → CFSing 的 Conformer block |
| 控制 | 都用 L1 mel loss，声码器流程相同 |
| 指标 | F0-RMSE、F0-PCC、duracc、MOS |
| 结果 | TFSing 29.99/0.893/0.885/3.45；CFSing 26.72/0.903/0.884/3.67 |
| 做得好 | 结构变更相对明确；同时给客观与主观指标 |
| 弱点 | 无多随机种子、参数量、算力、显著性；duracc 没提升 |
| 改进 | 统一参数量与训练预算，至少 3 seeds；按音高分桶报告 |

**解释**：CFSing 的 F0-RMSE 改善 3.27，PCC +0.010，MOS +0.22，但 duracc -0.001。结果更像“声学局部建模改善音高/感知”，不是时长预测改善。

### 11.2 实验 2：是否加入 mel 对抗训练

| 字段 | 内容 |
|---|---|
| 问题 | 在 Conformer 上加子频带+多长度谱图对抗损失是否改善质量？ |
| 对比 | CFSing vs CpopSing |
| 结果 | CFSing：26.72/0.903/0.884/3.67；CpopSing：27.58/0.904/0.879/3.70 |
| 读法 | CpopSing PCC 与 MOS略高，但 RMSE、duracc 更差 |
| 结论强度 | **Weak–Moderate**：MOS +0.03，无显著性检验 |
| 改进 | 报 CMOS/ABX 偏好、置信区间定义、seed 方差和判别器消融 |

### 11.3 实验 3：预测时长 vs 真实时长

| 模型 | MOS：predict dur | MOS：gt dur | `gt - predict`【Derived】 |
|---|---:|---:|---:|
| TFSing | 3.45 ± 0.05 | 3.51 ± 0.05 | +0.06 |
| CFSing | 3.67 ± 0.04 | 3.73 ± 0.05 | +0.06 |
| CpopSing | 3.70 ± 0.05 | 3.76 ± 0.05 | +0.06 |
| Ground truth | 4.51 ± 0.03 | — | — |

**【Derived】** 三模型真实时长条件都一致提高 0.06，说明时长预测带来稳定但不巨大的感知损失。可是 `±` 的统计含义未说明，不能把 0.06 与 0.05 直接当显著差异。

### 11.4 Table 1 完整结果与正确读法【Reported】

| Method | F0-RMSE ↓ | F0-PCC ↑ | duracc ↑ | MOS predict dur ↑ | MOS gt dur ↑ |
|---|---:|---:|---:|---:|---:|
| TFSing | 29.99 | 0.893 | **0.885** | 3.45 ± 0.05 | 3.51 ± 0.05 |
| CFSing | **26.72** | 0.903 | 0.884 | 3.67 ± 0.04 | 3.73 ± 0.05 |
| CpopSing | 27.58 | **0.904** | 0.879 | **3.70 ± 0.05** | **3.76 ± 0.05** |
| Ground Truth | — | — | — | 4.51 ± 0.03 | — |

**不能忽略的例外**：

- CpopSing 不是所有列最优。
- 论文没有报告 F0-RMSE 单位；按常见用法可能是 Hz，但在本笔记中保持 **【Unverified】**。
- MOS 使用 30 样本×每样本 20 评分；若每个条件都完整评分则是每条件 600 个 sample-rating，但独立听者人数未知，不能把 600 当独立受试者数。
- 没有报告歌级聚合还是片段级聚合，可能存在同一首歌内相关性导致伪重复。

### 11.5 数据集质量验证是否充分

**充分之处**：基线能训练、客观指标合理、合成 demo 可试听、真实音频上界给出。

**不足之处**：没有与错误边界/自动边界版本对照，因而无法证明“人工标注”究竟贡献多少；没有随机抽样复核标注误差；没有跨歌手、跨录音批次或外部中文语料测试。

---

## 12 · 数据集与开放资源卡

### 12.1 OpenCpop 数据卡

| 字段 | 核验结果 |
|---|---|
| 名称 | OpenCpop / Opencpop |
| 创建者 | OpenCpop Team；论文九位作者；WeNet 社区维护 |
| 目的 | 乐谱驱动的普通话歌声合成 |
| 一条记录 | 一个切分后的歌唱 utterance；同时有歌曲级 MIDI/TextGrid/原始 WAV |
| 独立人口单位 | **1 位**年轻专业女歌手 |
| 独立曲目单位 | 100 首普通话流行歌 |
| 训练样本 | 3,550 utterances / 95 songs |
| 测试样本 | 206 utterances / 5 songs |
| 总量 | 3,756 utterances / 约 5.2 h |
| 音频 | 干声 WAV，44.1 kHz，24 bit |
| 录音 | 专业棚、低混响、耳机听伴奏；设备与 SNR 未报告 |
| 语言 | 普通话；初筛删除歌词含非中文字符的候选歌 |
| 流派 | 中国/普通话流行歌曲；无正式子流派标签 |
| 速度 | BPM 40–130；多数 58–94（§2.5, Fig. 4） |
| 片段时长 | 1.8–8.0 s；85.46% 在 3–7 s【Derived from Fig. 5】 |
| 音高 | 主要 MIDI 56–70；论文括号音名/Hz 有一半音错误 |
| 音素 | 项目 inventory 全覆盖；最低 `iong` 25 次（§2.5, Fig. 7） |
| 标签 | text、phoneme、note、note duration、phoneme duration、slur；原始 TextGrid 另有多级边界 |
| 对齐方法 | Logic Pro/MFA 初稿 + 专业人员 Logic Pro/Praat 修订 + 每流程 double check |
| 对齐误差 | **未报告** |
| 标注者人数/一致性 | **未报告** |
| 官方切分 | 歌曲级 95/5；论文称 handpicked，官网称 random，存在冲突 |
| 格式 | `midis/`, `textgrids/`, `wavs/`, `segments/wavs/`, `transcriptions.txt`, `train.txt`, `test.txt` |
| 数据版本号 | **未提供** |
| 压缩包大小/校验和 | **未提供** |
| 官方 DOI | 论文有 DOI；**数据集没有已核验 DOI** |
| 伦理/同意 | 论文未陈述歌手知情同意、IRB 或撤回机制 |
| 已知偏差 | 单歌手、单性别、单语言、流行歌、音高长尾、榜单来源不透明 |

### 12.2 当前访问状态核验（2026-07-20）

**结论：仍有可操作的官方“申请下载”入口，但不是匿名直链；本次没有提交个人申请，所以只能确认申请通道存活，不能确认邮件和压缩包实际交付成功。**

核验链：

1. **【Verified】** 官方下载页可访问，要求填写 Google Form、检查邮箱并按邮件说明下载；收不到邮件时联系 `zpcoftts@gmail.com`。
2. **【Verified】** Google Form 当前可打开，标题为 `Opencpop Application Form`，要求 email、姓名、机构、地址，并接受 access terms。
3. **【Reported】** 下载页称已有 `1500+` 申请，并特别提示邮件可能被归入垃圾箱。
4. **【Verified】** 官方 GitHub 仓库未归档；最近一次提交为 2025-12-10，内容是更新官网与下载页链接。
5. **【Verified】** GitHub 仓库本身只有 README，不含数据、release 或独立 LICENSE 文件；数据不是通过 git clone 获得。
6. **【Unverified】** 未在本次任务中以个人身份提交表单，因此未核实审核时长、邮件自动回复、下载 URL 是否失效、实际文件大小与 hash。

因此规范表述应是：**“截至 2026-07-20，OpenCpop 仍可通过官方表单申请；实际下载交付本次未验证。”** 不应写成“已直接下载验证”。

### 12.3 Zenodo 核验

- **【Verified】** 使用 Zenodo 官方 API 搜索 `opencpop`，返回 `total=0`。
- 未发现 OpenCpop Team/WeNet 发布的官方 Zenodo 数据集记录、版本 DOI、文件列表或 checksum。
- 搜索到的第三方 Hugging Face/模型衍生物不构成官方 Zenodo 归档，也不能替代原团队授权。
- 所以“Zenodo 数据集页面”这一要求的核验结果是：**目前不存在可确认的官方页面**；权威来源仍是 WeNet/OpenCpop 官网、申请表、许可页与 GitHub。

### 12.4 当前许可、商业使用与引用要求

**官方许可【Verified】**：**CC BY-NC-ND 4.0**。

- **BY / Attribution**：分享原样材料时必须保留创作者、版权、许可、免责信息与来源链接，并指明是否做过修改。
- **NC / NonCommercial**：不得用于以商业优势或金钱报酬为主要目的的用途。
- **ND / NoDerivatives**：可为非商业目的制作/使用改编物，但不得公开分享改编后的数据材料。仅做必要格式转换不必然构成改编；具体项目应做法律审查。
- **商业使用**：官方明确要求联系 `zpcoftts@gmail.com` 单独洽谈。未经额外书面授权，**不能认定商业可用**。
- **模型分发注意**：机器学习模型是否构成数据的“改编材料”在不同法域和具体模型中并非自动确定。OpenCpop 明确以 SVS 研究为目的，非商业研究训练与其意图一致；但公开分发衍生数据、重标版本、音频变体或商业模型时必须另行审查。此处不是法律意见。

**最稳妥的引用/署名最低集合**：

1. 正式引用 Wang et al. (2022) 论文及 DOI；
2. 在论文/项目页明确写“使用 OpenCpop 数据集”（官方下载页的明确请求）；
3. 链接官方数据页与 CC BY-NC-ND 4.0；
4. 标明 `Copyright remains with the original owners of OpenCpop Team`；
5. 若数据有内部转换，记录修改，但不要公开分发修改数据，除非另获许可。

推荐 BibTeX：

```bibtex
@inproceedings{wang2022opencpop,
  author    = {Wang, Yu and Wang, Xinsheng and Zhu, Pengcheng and Wu, Jie and Li, Hanzhao and Xue, Heyang and Zhang, Yongmao and Xie, Lei and Bi, Mengxiao},
  title     = {{Opencpop}: A High-Quality Open Source Chinese Popular Song Corpus for Singing Voice Synthesis},
  booktitle = {Proceedings of Interspeech},
  pages     = {4242--4246},
  year      = {2022},
  doi       = {10.21437/Interspeech.2022-48}
}
```

### 12.5 Singer diversity 与 genre balance

- **Singer diversity**：1 位年轻专业女歌手；0 男声；0 其他女性声部的明确标签；0 跨歌手测试。
- **Genre**：100 首普通话/中国流行歌曲；无民歌、美声、戏曲、民族唱法或跨流派分层标签。
- **结论**：OpenCpop 是“单歌手中文流行 SVS 数据集”，不是“中国歌唱总体样本”。
- “专业歌手”描述的是训练背景，不等于“美声唱法”；“流行歌曲中有古风作品”也不等于民歌覆盖。

### 12.6 Train/test leakage 风险

| 风险 | 状态 | 解释 |
|---|---|---|
| 同一歌曲片段跨 split | 低 | 论文按 95/5 不同歌曲切分 |
| 同一歌手跨 split | 必然 | 单歌手任务中不是错误，但无法测跨歌手泛化 |
| 同一录音室/设备跨 split | 必然 | 模型可利用固定声学链；外部泛化未知 |
| 相似歌曲/歌词/旋律模板 | 未审计 | 未做去重、旋律相似度或歌词 n-gram 检查 |
| 手工测试集选择 | 中 | 为覆盖音高而挑选，不是无偏随机抽样 |
| 测试集公开后的适应性过拟合 | 中 | 固定 test 与 demo 长期公开，社区模型可能反复调参 |
| 无 validation set | 高复现风险 | 论文只给 train/test，调参和早停数据来源未说明 |
| 低频音素 split 缺失 | 未审计 | 只给总体频率，不给 train/test 分布 |

### 12.7 与 NUS-48E / M4Singer / GTSinger 的可比性

| 数据集 | 歌手/语言 | 规模 | 音频 | 主要标签 | 适合比较什么 | 与 OpenCpop 的关键差异 |
|---|---|---:|---|---|---|---|
| NUS-48E | 12 人/英语 | 169 min 总录音；48 个歌唱录音、20 首独特歌；25,474 sung phone instances | 44.1 kHz/16 bit | sung phoneme duration；配对朗读 | speech↔singing、跨歌手音素时长 | 多歌手但更小；无可驱动 SVS 的人工乐谱；许可文档当前不如 OpenCpop 明确 |
| OpenCpop | 1 女/普通话 | 5.2 h；100 songs；3,756 utt | 44.1 kHz/24 bit | MIDI、音素/音节/词/句边界、slur/AP | 单歌手中文 score-based SVS | 本笔记主体 |
| M4Singer | 20（10M/10F）/普通话 | 29.77 h；700 songs；20,942 utt | 44.1 kHz/24 bit | 人工 alignment+score；SATB；glissando 等 | 多歌手、多音域中文 SVS/SVC/AMT | 约 5.7× 时长、20× 歌手；5 位专业人员复核 25% 数据；CC BY-NC-SA |
| GTSinger | 20/9 语 | 80.59 h singing +16.16 h speech；1,366 songs | 48 kHz/24 bit | 手工 alignment、realistic score、6 techniques、style、controlled group | 多语、多技巧、style transfer、STS | 有 technique/control/speech；CC BY-NC-SA；更适合 phonation 邻近问题 |

**可比性规则**：

- 四者都可比较“干声+语言边界”的一部分，但任务、独立单位和标签完全不同，不能只按小时数横排后宣称同等监督信息。
- NUS-48E 的 169 min 包含 sung+spoken；M4Singer/GTSinger 表中的 singing hours 口径不同。
- OpenCpop 和 M4Singer 都是普通话流行歌，M4Singer 的“multi-style”主要体现多歌手/SATB/演唱差异，不等于严格的民歌—美声—流行平衡。
- GTSinger 的六种 technique 与 CVT/EVT/Sundberg 也不是一一对应，但至少提供受控技巧组；OpenCpop 完全没有技巧标签。

### 12.8 与 Proutskova 2012 的针对性比较

| 维度 | Proutskova 2012 | OpenCpop 2022 |
|---|---|---|
| 论文类型 | 纯数据集奠基论文；算法在 2013 姊妹篇 | 数据集论文 + 三个 SVS baseline |
| 人口 | 1 位女高音 | 1 位年轻专业女歌手 |
| 内容 | 受控持续元音 | 完整普通话流行歌词片段 |
| 规模 | 论文约 700 条短元音；现存资源更复杂 | 3,756 utt / ~5.2 h / 100 songs |
| 音频 | 论文主述 96 kHz/24 bit；有设备/距离/SNR | 44.1 kHz/24 bit；无麦克风/SNR细节 |
| 主要标签 | Sundberg breathy/neutral/flow/pressed、元音、音高 | 音素、音节、词、音符、时长、slur、AP |
| 对齐 | 每条是受控稳定元音，不以歌词时间对齐为主 | MIDI/TextGrid 多层人工对齐 |
| Phonation 适用 | 直接有模式标签，但单歌手且 flow 类有后续警告 | 无 phonation/technique 标签，不能直接监督 |
| 许可 | CC BY-NC-SA | CC BY-NC-ND |

**能否支撑 cross-system phonation research？**

- **直接监督：不能。** OpenCpop 没有 CVT、EVT、Sundberg 或技巧标签，也没有 EGG/气流/声门源金标准。
- **跨歌手结论：不能。** 只有一位歌手。
- **跨流派结论：不能。** 只有流行歌采样框。
- **可作辅助：可以。** 44.1 kHz/24 bit 干声与精细音素/音符边界可用于普通话歌唱 SSL/声学预训练、音高/音素条件控制，或在获得许可后对小子集重新做 phonation 专家标注。
- **采样率判断【Derived】**：44.1 kHz 的 Nyquist 频率 22.05 kHz，足以覆盖常规可听频带和多数谱特征；但 cross-system phonation 的主要缺口不是采样率，而是标签、歌手多样性、声门测量与录音链文档。

### 12.9 伦理、版权与不适用用途

- 论文没有报告歌手的知情同意文本、声音身份保护、撤回机制或 IRB；只能记为 **【Unverified】**，不能推断“没有同意”。
- 歌单含大量商业流行歌曲；官方声称 corpus copyright 归 OpenCpop Team，但论文没有逐项说明歌词、曲谱、作品与表演权清理过程。商业或公开生成产品需额外权利审查。
- 不适合声称代表“中国歌手”“女性歌手”“中文民歌/美声”或临床嗓音群体。
- 不适合未经许可发布歌手克隆模型、重标数据包或改编音频。

---

## 13 · 主张—证据矩阵

| # | 主张 | 证据锚点 | 类型/直接性 | 强度 | 关键边界与替代解释 | 最能提高置信的补充 |
|---|---|---|---|---|---|---|
| C1 | 100 首普通话流行歌、单专业女歌手 | Abstract；§2.1 | 直接描述 | **Strong** | “流行”无子类标签 | 发布曲目元数据与筛选日志 |
| C2 | 5.2 h、3,756 utt | §2.4.1, p. 4244 | 直接计数 | **Strong** | 小时数约数；无 checksum/version | 发布 manifest、总采样数、hash |
| C3 | studio-quality 44.1 kHz/24 bit | §2.2, p. 4243 | 直接描述 | **Moderate** | 无设备、RT60、SNR | 设备清单与音质测量 |
| C4 | 人工精细对齐 | Fig. 1；§2.3.1–2.3.2 | 直接流程 | **Moderate** | professional/double check 未量化 | 双标子集、边界误差与 IAA |
| C5 | 覆盖全部普通话音素 | §2.5；Fig. 7 | 总体计数 | **Moderate** | 只对项目 inventory；split 未知 | train/test 音素表与音调/变体标签 |
| C6 | BPM 覆盖广 | §2.5；Fig. 4 | 直接统计 | **Moderate** | 40–130 不等于均衡；大多 58–94 | 分位数与 split 分布 |
| C7 | 测试集可全面评估高/中/低音高 | §2.4.2；Fig. 3 | 选择性证据 | **Weak** | 手挑、仅 5 歌；文本把 2100 写两次 | 预注册分层测试+外部集 |
| C8 | CpopSing 3.70 MOS 表明数据可靠 | Abstract；Table 1 | 间接代理 | **Weak–Moderate** | 模型/声码器/听测混杂 | 同模型比较人工标注 vs 自动/扰动标注 |
| C9 | Conformer 有效 | Table 1 | 算法对比 | **Moderate** | 无参数/seed/显著性 | 多 seed、公平预算、消融 |
| C10 | mel 对抗训练有效 | Table 1 | 算法对比 | **Weak** | MOS 仅 +0.03，RMSE/duracc 变差 | ABX/CMOS+显著性+seed |
| C11 | 首个开放可访问高质量人工标注普通话歌声语料 | §4 | 文献/优先权 | **Moderate** | 取决于定义与 2022 时间点 | 系统数据集检索 |
| C12 | 当前仍可下载 | 官方下载页/表单 | 当前现场核验 | **Moderate** | 仅验证申请入口，未验证邮件交付 | 完成一次获批下载并核 hash |
| C13 | 非商业、禁止公开改编 | 官方许可页；CC legal code | 直接法律文本 | **Strong** | 具体模型权利需个案判断 | 获得团队书面解释/商业许可 |

---

## 14 · 局限、反例与改进方案

### 14.1 可能改变结论的重要问题

| 级别 | 问题 | 后果 | 锚点 | 可执行修复 | 新增信息 |
|---|---|---|---|---|---|
| 重要泛化限制 | 单歌手、单性别 | 模型可能把 timbre 当作普通话歌声规律 | §2.1 | 加 ≥20 位、SATB/性别平衡，做 singer-disjoint split | 真正跨歌手泛化 |
| 重要领域限制 | 只有流行歌，无民歌/美声分层 | 不能用于流派平衡或唱法比较 | 选歌协议/歌单 | 建立 genre×singer 分层录音；由专家标唱法 | 跨流派结论 |
| 重要测量限制 | 无 alignment accuracy/IAA | “精细人工标注”质量未知 | §2.3 | 随机 10% 双盲重标，报 MAE、±20/40 ms、note F1、κ | 标签置信度 |
| 重要切分限制 | test 仅 5 首且手挑；无 dev | 易调参过拟合，测试方差大 | §2.4.2 | 固定 train/dev/test，发布多 fold 与隐藏 test | 稳定基准 |
| 重要统计限制 | 音高/音素长尾 | 低频音素和极端音高模型不稳 | Fig. 6–7；§3.3 | 分桶重采样；逐音高/音素报告；外推测试 | 长尾鲁棒性 |
| 复现缺口 | 无代码、完整超参、seed/硬件 | 不能精确重现 Table 1 | §3 | 发布官方训练仓、config、commit、权重 | 精确复现 |
| 当前访问限制 | 申请制、无版本/hash/DOI | 获取与引用不可审计 | 官网/GitHub | 发布 versioned manifest + DOI + checksum | 长期可追溯性 |
| 法律/伦理限制 | ND + 商业禁用；同意与作品权未详述 | 衍生物与商用风险 | 许可页；正文缺位 | 数据卡、歌手同意范围、作品权说明、模型分发 FAQ | 合规边界 |

### 14.2 对齐协议的具体改进

1. 保留**原谱、自动转写谱、最终表演谱**三层，而不是只发最终对齐结果。
2. 让两位标注者独立标 10%，第三位 adjudication。
3. 分别报告 consonant onset、vowel onset、syllable end、note onset/offset 误差。
4. 对 melisma、slur、glissando、breath、非标准发音建立书面决策树。
5. 对极端长音和高音长尾单独抽查。
6. 给每条边界附 confidence/source（auto/manual/reviewed）。

### 14.3 基线实验的改进

- 同一参数量、训练步数、调参预算；至少 3–5 个 seeds。
- 对每首歌先聚合，再报告均值与 bootstrap CI，避免同歌 utterance 伪重复。
- 加 `auto alignment only`、`manual alignment`、`boundary jitter` 三组，直接测人工标注价值。
- 加 M4Singer 或外部普通话集的跨数据集测试。
- 报测试音高/音素分桶误差和失败音频，不只给总均值。
- 听测使用 MUSHRA/ABX 或成对偏好，报告听者背景与质量控制。

### 14.4 论文内部的小问题

- MIDI 56/70 的音名与频率均错一半音（§2.5）。
- Test-2100 同时被称作高音和中音例子（§2.4.2）。
- 首页官网与论文分别称测试歌随机选择/手工选择。
- “all Mandarin phonemes”没有列 inventory 定义于论文正文；映射表只在官网。
- `±` 没说明是标准误、置信区间还是其他统计量。

---

## 15 · 复现路线

### 15.1 复现目标分级

1. **数据事实复核**：拿到数据后复算时长、片段数、split、BPM、音高和音素直方图。
2. **概念复现**：使用公开 DiffSinger/OpenCpop 配方训练一个 score-based SVS。
3. **论文精确复现**：重建 TFSing/CFSing/CpopSing 与 Table 1；由于代码/超参缺失，目前不可保证精确。

### 15.2 合规获取

1. 访问官方申请页。
2. 使用真实 email、姓名、机构和地址，并阅读/接受 access terms。
3. 保存获批邮件、下载日期、原始压缩包与许可页快照。
4. 计算本地 SHA-256；官方没有 checksum，故只能作为本项目内部 provenance。
5. 不把原始或修改数据提交 git，不向第三方转发。

### 15.3 数据完整性检查

- 核对 100 个 MIDI、TextGrid、原始 WAV 的一一映射。
- 核对 `segments/wavs` 为 3,756 条。
- `train.txt` 3,550 行，`test.txt` 206 行。
- train/test 歌曲 ID 不相交。
- 逐条检查 label 的七列长度一致：text/phoneme/note/note duration/phoneme duration/slur。
- 校验音符时长、音素时长之和与音频时长误差。
- 重算 1.8–8.0 s、3–7 s 比例、BPM 40–130、`iong=25`。
- 用标准 MIDI 公式纠正音高轴标签。

### 15.4 标注质量审计最小方案

- 随机抽取至少 5 首歌，按音高和片段长度分层。
- 两名具普通话语音学+音乐训练的标注者独立重标。
- 边界指标：MAE、median absolute error、P90、±20/40 ms hit rate。
- 音符指标：onset F1、offset F1、pitch accuracy、octave error。
- 分类标签：SP/AP/slur precision/recall。
- 把“模型 duracc”与“人工边界 accuracy”分开报告。

### 15.5 基线重实现依赖

| 组件 | 最低需求 | 论文充分性 |
|---|---|---|
| 数据 | OpenCpop 获批数据 | 可申请，但交付本次未验证 |
| 声学输入 | phoneme+note+duration+slur 等 | 公开格式充分 |
| mel | 22.05 kHz、80 bands、12.5 ms shift | 部分；FFT/window/fmin/fmax 缺失 |
| 模型 | FastSpeech2 / Conformer | 架构方向有，层数维度缺失 |
| 对抗损失 | 子频带+多长度谱图 | 细节/权重缺失 |
| 声码器 | HiFi-GAN，真实谱训练后合成谱微调 | 版本与参数缺失 |
| 优化 | optimizer/lr/batch/steps/seed | 未报告 |
| 评测 | F0-RMSE/PCC、duracc、MOS | 指标方向有，F0 extractor/单位与听测细节缺失 |
| 硬件/耗时 | GPU 型号、训练时长 | 未报告 |

### 15.6 风险与预期

- **精确重现 Table 1：高风险**，因为实现细节不足且无官方训练代码。
- **重现数据统计：低至中风险**，前提是申请成功并获得正确版本。
- **训练现代 DiffSinger 类基线：中风险**；第三方文档明确要求自行从 OpenCpop 获权，不能从第三方转发数据。
- **商业化：阻断**，除非 OpenCpop Team 单独书面授权。

---

## 16 · 带走的知识与待追问问题

### 16.1 最重要的三个数据集边界

1. **人口边界**：只有一位年轻专业女歌手；任何 singer-independent、性别或 SATB 结论都超出证据。
2. **领域边界**：只有普通话流行歌曲，没有民歌/美声/戏曲和 phonation/technique 标签；不能直接做 cross-system phonation。
3. **测量与基准边界**：人工修订流程可信但没有数值 accuracy/IAA；5 首手工测试歌且无 dev，3.70 MOS 只能证明可学，不能单独证明标签金标准质量。

### 16.2 对 `voice_models` 项目的三个可执行结论

1. **把 OpenCpop 用作“普通话音素+音符对齐的单歌手 SVS 预训练/管线回归集”，不要把它当 CVT/EVT 标签集。** 可预训练时长、音高和 mel 模块；CVT 分类必须用另有专家标签的数据。
2. **建立统一数据审计脚本和 singer/song-disjoint 评测。** 首次获批下载后立即生成 manifest、hash、音高/音素/时长分布，复核 95/5 歌曲无交叉；项目自身评测必须另留 dev，并用 M4Singer/GTSinger 或私有多歌手集做外部测试。
3. **合规隔离。** 将原始 OpenCpop 放在非 git、访问受控目录；训练配置记录数据许可与获取日期；研究报告按 DOI 引用并注明使用数据；任何商业模型、重标包或公开衍生音频先向 `zpcoftts@gmail.com` 取得书面授权。

### 16.3 长久有效的知识

- SVS 数据集最难的不是“有 MIDI”，而是让 MIDI 描述**实际演唱**。
- 总音素覆盖不等于每个 split、音高和上下文都有足够样本。
- “专业人员人工修订”是流程证据；只有误差、IAA 和独立抽查才是精度证据。
- 单歌手数据对单音色合成很有价值，但天然无法回答 singer diversity。
- 许可是数据事实的一部分：OpenCpop 的 `ND` 比 M4Singer/GTSinger 的 `SA` 更限制公开衍生物。

### 16.4 待追问作者/维护者

1. 当前申请成功后交付的是哪个版本？文件大小与 SHA-256 是什么？
2. 论文称 handpicked、官网称 randomly chosen，哪一个是最终 test 选择协议？
3. 标注者有多少人、何种资质？“double check”是否由独立第二人完成？
4. 是否保存原始创作乐谱、Logic Pro 自动稿和最终 MIDI 三层？
5. 对齐边界是否做过毫秒级抽查？是否有未发表的错误统计？
6. 歌手知情同意是否覆盖公开模型、声音克隆与后续衍生研究？
7. CC BY-NC-ND 下，团队如何解释非商业训练模型权重的公开分发？
8. 是否计划发布 DOI、版本清单、checksum 与正式 datasheet？
9. MIDI 56/70 的一半音标签错误是否会在官网统计图或后续版本修正？
10. 5 首测试歌的确切 song ID 与高/中/低音高角色是什么？

### 16.5 Journal club 讨论题

- 一个模型在某数据集上取得较好 MOS，最多能证明数据集的哪一种“质量”？
- 为了贴合演唱而修改乐谱，是提升标签真实性，还是改变了“真实乐谱”的定义？
- 对单歌手 SVS，歌手跨 split 是合理条件；何时它会变成不当泄漏？
- `ND` 许可与机器学习衍生模型的关系应由数据集作者如何写得更清楚？
- 如果只能新增一个审计，是优先做 alignment IAA、隐藏测试集，还是多歌手扩展？

### 16.6 最终自检

- [x] deep-read 16 个部分齐全。
- [x] guided-standard 模式；包含术语、背景、方法、实验、数据卡、主张—证据、局限和复现。
- [x] 摘要完整忠实翻译；正文依据 ISCA 版权不做全文翻译，所有实质 section/subsection 均有细致总结。
- [x] 正式 Interspeech 与 arXiv v2 已核验；未发现同题 ICASSP 版本或附录/补充。
- [x] 当前官网、申请表、许可、GitHub 维护状态已核验；未把“申请入口可用”夸大为“数据已下载”。
- [x] Zenodo 官方 API 检索无 OpenCpop 记录，明确标为不存在已核验官方数据集页面。
- [x] Reported / Derived / Unverified 严格区分。
- [x] 核心数字均给 section/table/figure/page 锚点；两处音高标签错误已按公式审计。
- [x] singer diversity、genre balance、音域/时长/音素、split leakage、许可/商用、MIDI/lyric 对齐均专项审计。
- [x] 与 NUS-48E、M4Singer、GTSinger 和 Proutskova 2012 完成可比性分析。
- [x] 未杜撰 alignment accuracy、标注者人数、F0-RMSE 单位、版本、文件大小或 checksum。
- [x] 内容完整；未修改其他论文笔记；未创建 git commit。

**最终 calibrated verdict：supported with important caveats。** OpenCpop 足以作为 2022 以来普通话单歌手、乐谱驱动 SVS 的紧凑标准集和管线事实基准；其数据生产逻辑可信、格式实用、社区延续性明确。但“高质量”仍主要由流程与间接合成结果支撑，缺少现代数据集论文应有的对齐误差、标注一致性、版本/校验和、伦理数据卡与跨歌手/跨流派独立验证。对 `voice_models`，它应被放在“对齐与 SVS 预训练”层，而不是“phonation/CVT 监督与泛化验证”层。
