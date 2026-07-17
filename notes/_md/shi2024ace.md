# Singing Voice Data Scaling-up: An Introduction to ACE-Opencpop and ACE-KiSing

Jiatong Shi1,∗, Yueqian Lin2,∗, Xinyi Bai3,4, Keyi Zhang, Yuning Wu5, Yuxun Tang5, Yifeng Yu6, Qin Jin5,  , Shinji Watanabe1

1 Carnegie Mellon University, 2 Duke Kunshan University, 3 Cornell University, 4 Multimodal Art Projection Community, 5 Renmin University of China, 6 Georgia Institute of Technology

jiatongs@cs.cmu.edu

## Abstract

In singing voice synthesis (SVS), generating singing voices from musical scores faces challenges due to limited data availability. This study proposes a unique strategy to address the data scarcity in SVS. We employ an existing singing voice synthesizer for data augmentation, complemented by detailed manual tuning, an approach not previously explored in data curation, to reduce instances of unnatural voice synthesis. This innovative method has led to the creation of two expansive singing voice datasets, ACE-Opencpop and ACE-KiSing, which are instrumental for large-scale, multi-singer voice synthesis. Through thorough experimentation, we establish that these datasets not only serve as new benchmarks for SVS but also enhance SVS performance on other singing voice datasets when used as supplementary resources. The corpora, pre-trained models, and their related training recipes are publicly available at ESPnet-Muskits (https://github.com/espnet/espnet).

Index Terms: singing voice synthesis, singing dataset, multisinger singing voice synthesis, transfer learning

## 1. Introduction

Singing voice synthesis (SVS) has emerged as an active research field within artificial intelligence-generated content (AIGC). The task focuses on synthesizing singing voices from provided musical scores, which includes aligning lyrics, pitch, and note duration [1–3]. In recent years, similar to textto-speech (TTS), non-autoregressive singing voice synthesis based on sequence-to-sequence models has become the dominant approach [4–10].

However, compared to TTS, SVS research often faces limited data availability due to strict copyright laws, the need for professional recording environments, and extensive annotation time. Various approaches to optimize training with limited datasets have been explored [7, 11–17]. Some studies utilize additional data sources, such as crawled data or corpora combinations [12, 13, 15–17], others construct specialized loss functions for training stabilization [7], and some apply data augmentation techniques for enhanced data diversity [11].

In addition to algorithmic advancements, several benchmarks for SVS have been proposed to address data scarcity. Early works primarily focused on single-singer corpora [18– 20].1 More recent efforts, such as M4Singer [21], provide multi-singer support but with limited data per singer. In [16], a multilingual-multi-singer corpus was compiled from six different sources, though this required additional fine-tuning on single-singer databases.

In practical applications, singing voices often undergo an editing process, including detailed manual tuning using digital signal processing techniques or parametric vocoders [22, 23]. As AI singing synthesizers have advanced, more amateur and professional musicians have started utilizing manual tuning to mitigate unnatural voices within musical signals. These tuning procedures offer valuable insights into the challenges of existing singing synthesis systems.

Building on the concept of manual voice editing, this paper introduces a novel data curation approach to create extensive singing voice corpora for SVS research. We employ manual tuning to mitigate unnatural voice outputs from the synthesizer, a method that has not been extensively investigated in previous studies. Utilizing ACE Studio, a widely recognized singing synthesizer, we execute this data curation process on source singing data from Opencpop [20] and KiSing [16]. The resultant corpora, ACE-Opencpop and ACE-KiSing, offer about 130 hours and 32.5 hours of singing from 30 and 34 vocalists, respectively. Through detailed experimentation with various models, we demonstrate that these corpora can significantly advance SVS research, acting as substantial large-scale SVS benchmarks. They also serve as valuable resources for augmenting other singing voice datasets, showing effectiveness in both in-domain and out-of-domain scenarios. Both ACE-Opencpop and ACE-KiSing are available under the CC-BY-NC-4.0 license. The key contributions of our study include:

• Introducing a unique data curation method that incorporates a singing synthesizer and manual tuning to develop new singing voice corpora for SVS research.

• Releasing two large-scale multi-singer singing voice databases, ACE-Opencpop and ACE-KiSing, established through our specialized data curation approach.2

• Thorough experimental validation shows that the proposed databases can serve as new SVS benchmarks or augment existing SVS datasets by transfer learning or joint-training.

## 2. The Corpora

## 2.1. Curation process

Both ACE-Opencpop and ACE-KiSing are synthesized using ACE Studio with additional manual tuning. The data curation process encompasses several major stages:

Data Preparation: Preparing the source data is essential for the data curation process, which involves preparing the singing voice of various artists and the corresponding musical scores. The musical score includes elements such as the sequence of musical notes, note durations, and syllable assignments for each note. Our approach also incorporates phone alignment of source singing voices within each syllable.

Table 1: Comparison between the proposed corpora and existing singing voice benchmarks. SVS and SVC denote whether the corresponding corpus can be used for synthesis or conversion purpose. NC denotes non-commercial, while ND denotes non-derivatives.
<table><tr><td>Dataset</td><td>Year</td><td>Language</td><td>#of Songs</td><td>Dur. (hour)</td><td>#of Singers</td><td>Dur./Singer (hour)</td><td>Score</td><td>SVS</td><td>SvC</td><td>License</td></tr><tr><td>NIT SONG070 F001 [18]</td><td>2015</td><td>JP</td><td>31</td><td>1.2</td><td>1</td><td>1.2</td><td>√</td><td>√</td><td>X</td><td>CC</td></tr><tr><td>JSUT Song [24]</td><td>2018</td><td>JP</td><td>27</td><td>0.4</td><td>1</td><td>0.4</td><td>√</td><td>√</td><td>X</td><td>CC-NC-ND</td></tr><tr><td>Kiritan [19]</td><td>2021</td><td>JP</td><td>50</td><td>1.0</td><td>1</td><td>1.0</td><td>√</td><td>√</td><td>X</td><td>Research-only</td></tr><tr><td>KiSing-v1[16]</td><td>2021</td><td>CN</td><td>14</td><td>0.7</td><td>1</td><td>0.7</td><td>√</td><td>√</td><td>X</td><td>CC-NC</td></tr><tr><td>Opencpop [20]</td><td>2022</td><td>CN</td><td>100</td><td>5.2</td><td>1</td><td>5.2</td><td>√</td><td>√</td><td>X</td><td>CC-NC-ND</td></tr><tr><td>PopCS[8]</td><td>2022</td><td>CN</td><td>117</td><td>5.9</td><td>1</td><td>5.9</td><td>X</td><td>X</td><td>X</td><td>CC-NC</td></tr><tr><td>NUS-48E [25]</td><td>2013</td><td>EN</td><td>48</td><td>1.9</td><td>12</td><td>0.2</td><td>X</td><td>×</td><td>√</td><td>Research-only</td></tr><tr><td>NHSS [26]</td><td>2019</td><td>EN</td><td>100</td><td>4.8</td><td>10</td><td>0.5</td><td>X</td><td>×</td><td>√</td><td>Research-only</td></tr><tr><td>JVS-MuSiC [27]</td><td>2020</td><td>JP</td><td>2</td><td>2.3</td><td>100</td><td>0.2</td><td>X</td><td>X</td><td>√</td><td>CC</td></tr><tr><td>OpenSinger [28]</td><td>2021</td><td>CN</td><td>1146</td><td>50.0</td><td>66</td><td>0.8</td><td>×</td><td>X</td><td>√</td><td>CC-NC</td></tr><tr><td>M4Singer [21]</td><td>2022</td><td>CN</td><td>700</td><td>29.8</td><td>20</td><td>1.5</td><td>√</td><td>√</td><td>√</td><td>CC-NC</td></tr><tr><td>SingStyle111 [29]</td><td>2023</td><td>CN/EN/IT</td><td>224</td><td>12.8</td><td>8</td><td>1.6</td><td>√</td><td>X</td><td>√</td><td>Restricted</td></tr><tr><td>ACE-Opencpop</td><td>2024</td><td>CN</td><td>100</td><td>128.9</td><td>30</td><td>4.3</td><td></td><td>√</td><td>√</td><td>CC-NC</td></tr><tr><td>ACE-KiSing</td><td>2024</td><td>CN/EN</td><td>23</td><td>32.5</td><td>34</td><td>1.0</td><td></td><td>√</td><td>√</td><td>CC-NC</td></tr></table>

Information Verification and Correction: This stage involves enlisting individuals with musical expertise to meticulously refine the music score, typically in MIDI format, ensuring it accurately aligns with the singing voice. These experts rectify any discrepancies found in the initial phone alignment of the source singing voice as well.

Tuning for Voice Match: This phase involves an iterative process of editing the synthesized voice to achieve an optimal match with the source voice, which contains several steps: selecting a virtual singer whose voice closely resembles the source, modifying the fundamental frequency (F0) contour, incorporating additional breathing sounds, adjusting the vibrato, and fine-tuning the syllable duration. These modifications aim to ensure that the synthesized voice faithfully replicates the original song in the source database.

Tuning for Singer Adaptation: This process is repeated for each singer included in our study. As the singing range is different across singers, we filter out phrases that include unnatural segments due to the singing range mismatch. For ACE-Opencpop, we feature 30 singers, whereas ACE-KiSing includes 33. All voices are generated using ACE Studio version 1.7.2, and the data format is consistent across both corpora: 48kHz, single channel, 16-bit PCM.

## 2.2. ACE-Opencpop

The ACE-Opencpop corpus is derived from the 5.2-hour Opencpop benchmark [20] and inherits its song list. We employ the MIDI music scores from the benchmark, adhering to the data curation stages described in Section 2.1. The voices in ACE-Opencpop are presented at song level (each song has a corresponding waveform), with the capability for segmentation aligning with the original Opencpop dataset’s configuration. Owing to the utilization of identical music scores, ACE-Opencpop exhibits the same statistical characteristics as the original Opencpop, including song duration, pitch distribution, and phonetic (phone) distribution.

## 2.3. ACE-KiSing

ACE-KiSing, an extension of the 2021 KiSing database [16], incorporates eight additional songs by singer Kiki Zhang, with corresponding music scores. Notably, this expansion introduces four English songs, rendering ACE-KiSing a bilingual singing voice corpus. Although bilingual singing synthesis is not the primary focus of this study, these data are included in our public release. A distinctive feature of ACE-KiSing, in comparison to previous works, is its emphasis on frequent melisma3 techniques. Approximately 27.0% of ACE-KiSing’s singing phrases exhibit melisma, a significant increase from that 1.5% observed in Opencpop.

## 2.4. Comparison to other corpora

As highlighted in Section 1, the field of singing voice processing has witnessed several significant contributions in opensource benchmarks. In Table 1, we summarize some representative corpora that incorporate singing voices in their collections.

A common limitation is that many databases featuring singing voices either lack explicit music score information or offer insufficient data per singer for robust SVS. These datasets are predominantly tailored for tasks like music information retrieval, singing voice conversion, or singing-focused vocoding [25–28, 30]. In SVS contexts, previous studies have mitigated these limitations by extracting pitch directly from the singing voice and using these pitch sequences as surrogate music score information [8]. However, this method inherently requires a reference singing voice for the synthesis process, aligning it more closely with singing voice conversion applications.

Databases that do provide comprehensive music score information are typically limited to single-singer recordings [8, 16, 18–20, 24]. In contrast, M4Singer [21] and SingStyle111 [29] feature 20 and 8 singers, respectively, but offer less than 2 hours of singing voice per artist.

In comparison, ACE-Opencpop and ACE-KiSing stand out with their coverage of approximately 30 singers each, representing the 3rd and 4th largest diversity of singers in SVS corpora, respectively. Moreover, ACE-Opencpop offers more than 100 hours of data, which is conducive to large-scale singing synthesis research. ACE-KiSing is particularly noteworthy for its focus on the melisma technique, offering a unique dimension to singing voice studies.

## 3. Experiments

## 3.1. Experimental tasks

To fully investigate the proposed corpora, we conduct three tasks in this work, including:

• Direct SVS: This task involves direct SVS using the proposed corpora, where we evaluate the performance of different SVS models. We opt for two emblematic models from ESPnet-Muskits [16], namely Xiaoice [5] and VISinger2 [10]. These models represent the two-stage SVS model (Xiaoice, comprising an acoustic model and a vocoder) and the end-to-end SVS model (VISinger2), respectively. Given VISinger2’s superior performance comapred to Xiaoice, it is selected for subsequent tasks.

• Transfer learning: This task leverages the pre-trained model from ACE-Opencpop, utilizing its substantial data volume (around 130 hours), to implement transfer learning on other smaller-scale singing synthesis benchmarks. We evaluate this in two contexts: an in-domain transfer (ACE-Opencpop to Opencpop) and an out-of-domain transfer (ACE-Opencpop to Kiritan). The latter presents a significant domain shift, with ACE-Opencpop centered on Mandarin Pop songs and Kiritan on Japanese Animation songs. This task also includes a comparative analysis with SVS systems trained exclusively on the original datasets.

• Joint training: In the joint training task, we merge the proposed corpus with other established SVS benchmarks, using it as an augmentation resource to enrich the training data. The original KiSing study [16] highlighted difficulties in synthesizing high-quality singing voices with the database. This is due in particular to the prevalent use of the melisma technique, which is also examined in Section 2.3. In this research, we aim to assess how our data curation approach for KiSing (i.e., the generated corpus, ACE-KiSing) can address these challenges. By incorporating ACE-KiSing for supplementary training alongside the original KiSing corpus, we intend to enhance the model’s learning experience and improve its performance. The effectiveness of this task is evaluated using the original KiSing test set, providing a measure of how our proposed corpus influences the quality of SVS (especially in contexts where complex vocal techniques like melisma are involved).

## 3.2. Experimental model details

As mentioned in Section 3.1, we use Xiaoice [5] and VISinger2 [10] for the experiments:

• Xiaoice: The Xiaoice model follows the XiaoiceSing2 [31] by using conformer blocks [32, 33] in both the encoder and decoder. Additionally, voice/unvoiced and log F0 prediction losses are added along with the Mel spectrogram prediction. For multi-singer SVS, the singer ID embedding is repeated along the time axis and concatenated with the hidden states before feeding to the decoder. The training and network hyperparameters align with the Xiaoice configuration detailed in the Opencpop recipe.4 A HiFi-GAN vocoder, pre-trained for 250k steps on the relevant corpora, is used for voice generation, with parameters sourced from the ParallelWaveGAN repository.5

Table 2: Direct SVS of ACE-Opencpop. 95% confidence intervals of MOS are presented in parentheses. $G . T . ^ { \# }$ are test samples in ACE-Opencpop test set. Source G.T. stands for the same singing phrases from the original Opencpop test set.

<table><tr><td>Model</td><td>MCD↓</td><td>S.Acc. ↑</td><td>F0RMSE↓</td><td>SECS↑</td><td>MOS↑</td></tr><tr><td>Xiaoice</td><td>5.81</td><td>64.33</td><td>0.162</td><td>0.75</td><td>3.53 (±0.05)</td></tr><tr><td>VISinger2</td><td>5.08</td><td>65.19</td><td>0.140</td><td>0.78</td><td>3.81(± 0.05)</td></tr><tr><td>G.T.</td><td>-</td><td>·</td><td>-</td><td>-</td><td>4.35 (± 0.06)</td></tr><tr><td>Source G.T.</td><td>=</td><td>-</td><td></td><td>-</td><td>4.69 (± 0.06)</td></tr></table>

Table 3: Direct SVS of ACE-KiSing. 95% confidence intervals of MOS are presented in parentheses. G.T.# are test samples in ACE-KiSing test set. Source G.T. are the same singing phrases from original KiSing test set.
<table><tr><td>Model</td><td>MCD↓</td><td>S.Acc. 个</td><td>FORMSE↓</td><td>SECS个</td><td>MOS个</td></tr><tr><td>Xiaoice</td><td>6.10</td><td>62.93</td><td>0.199</td><td>0.77</td><td>3.29 (±0.06)</td></tr><tr><td>VISinger2</td><td>5.24</td><td>64.50</td><td>0.185</td><td>0.80</td><td>3.64 (± 0.06)</td></tr><tr><td>G.T.</td><td>-</td><td>-</td><td>-</td><td>-</td><td>4.49 (± 0.05)</td></tr><tr><td>Source G.T.</td><td>-</td><td>-</td><td></td><td>=</td><td>4.51 (± 0.07)</td></tr></table>

• VISinger2: This model [10] advances the VISinger [9] by incorporating a differentiable digital signal processing (DDSP) vocoder. Mirroring the VITS model [34] in TTS, VISinger2 uses a conditional variational autoencoder, which is trained alongside adversarial objectives. It processes musical score input and employs a frame prior network with pitch prediction to enhance the flow learning process. The configuration for VISinger2 adheres to the specifications in ESPnet-Muskits. To facilitate multi-singer SVS, singer ID embeddings are integrated as global information within the VITS framework, affecting both the generator and discriminators.

To evaluate the models in different sampling rates, we conduct cascaded acoustic models with the vocoder (i.e., Xiaoice) in 24kHz and 44.1kHz for end-to-end SVS systems (i.e., VISinger2).

## 3.3. Evaluation metrics

In our study, we conduct both objective and subjective evaluations on the synthesized singing voice samples. For the objective assessment, we utilize Mel cepstral distortion (MCD), semitone accuracy (S. Acc.), and logarithmic F0 root mean square error (F0 RMSE) as our metrics, consistent with the standards in previous research [11, 16, 35, 36]. Given that the two SVS models employed have different output sampling rates, we resample all generated singing voices to 24kHz for the above metrics calculation to ensure a fair comparison. For direct SVS experiments, which support multi-singer synthesis, we introduce an additional objective metric, speaker embedding cosine similarity (SECS), using a pre-trained Rawnet3-based speaker embedding extractor [37] provided by ESPnet-SPK [38].

In the subjective evaluation, we conduct a Mean Opinion Score (MOS) test to evaluate the perceptual quality of the synthesized voices. We randomly select 30 synthesized samples from each system for this test. These samples are then evaluated by 30 listeners using a 5-point scale, where 1 indicates “unreasonable singing” and 5 signifies “natural singing comparable to human performance”. For all the experiments, we include ground truth (G.T.) MOS for comparison. In Direct SVS, the G.T. from our corpora (ACE-Opencpop and ACE-KiSing) is labeled as $\mathrm { { G . T . } ^ { \# } }$ . Additionally, for reference, we provide MOS results for the source audios from the original Opencpop and KiSing databases.

Table 4: In-domain transfer learning experiments with Opencpop. \* means using pre-trained ACE-Opencpop models. 95% confidence intervals of MOS are presented in parentheses.
<table><tr><td>Model</td><td>MCD↓</td><td>S. Acc. 个</td><td>FO RMSE↓</td><td>MOS↑</td></tr><tr><td>Xiaoice</td><td>9.26</td><td>59.22</td><td>0.185</td><td> $2 . 7 8 \left( \pm 0 . 0 3 \right)$ </td></tr><tr><td>Xiaoice*</td><td>8.78</td><td>60.72</td><td>0.182</td><td> $3 . 0 8 \left( \pm 0 . 0 5 \right)$ </td></tr><tr><td>VISinger2</td><td>7.54</td><td>64.50</td><td>0.172</td><td> $3 . 6 3 \ : ( \pm 0 . 0 7 )$ </td></tr><tr><td>VISinger2*</td><td>7.26</td><td>65.18</td><td>0.162</td><td> ${ \bf 3 . 6 6 } \left( \pm 0 . 0 6 \right)$ </td></tr><tr><td>G.T.</td><td>-</td><td>-</td><td>-</td><td> $4 . 6 9 \left( \pm 0 . 0 6 \right)$ </td></tr></table>

Table 5: Out-domain transfer learning experiments with Kiritan-singing. \* indicates the use of pre-trained ACE-Opencpop models. 95% confidence intervals of MOS are presented in parentheses.
<table><tr><td>Model</td><td>MCD↓</td><td>S.Acc. 个</td><td>F0 RMSE↓</td><td>MOS个</td></tr><tr><td>VISinger2</td><td>7.47</td><td>49.33</td><td>0.123</td><td> $3 . 5 8 \left( \pm 0 . 0 7 \right)$ </td></tr><tr><td>VISinger2*</td><td>7.54</td><td>50.88</td><td>0.122</td><td> ${ \bf 3 . 6 8 } \left( \pm \mathbf { 0 . 0 7 } \right)$ </td></tr><tr><td>G.T.</td><td>-</td><td>-</td><td>-</td><td> $4 . 5 7 \left( \pm 0 . 0 7 \right)$ </td></tr></table>

## 3.4. Results and discussion

Direct SVS: The results displayed in Tables 2 and 3 highlight the performance of direct SVS using the two corpora. We observe noticeable differences in MOS between the proposed ACE-Opencpop and original Opencpop, while the prior still have a relatively-high MOS of 4.35. Meanwhile, we do not find a significant gap in MOS between ACE-KiSing and KiSing. As we compare the proposed copora with Xiaoice and VISinger2 (see Tables 2 and 3) there is a significant disparity in the subjective score, suggesting the high quality of the two corpora. This finding indicates that ACE-Opencpop and ACE-KiSing can serve as valuable benchmarks for evaluating existing and future large-scale multi-singer SVS systems.

Moreover, VISinger2 consistently surpasses Xiaoice across both objective and subjective evaluations. This superior performance of VISinger2 demonstrates its effective generalization capabilities in the context of large-scale multi-singer SVS.

Transfer learning: Tables 4 and 5 display the results of the in-domain and out-domain transfer experiments with ACE-Opencpop, respectively. The data in Table 4 reveal that employing the pre-trained model from ACE-Opencpop enhances both objective and subjective performance metrics in SVS. Compared to two-stage approaches (i.e., Xiaoice), end-to-end methods like VISinger2 consistently yield superior results, confirming findings from previous studies [10]. Nevertheless, there still is a huge difference between the highest-quality synthesized voices and actual singing, suggesting that there is plenty of room for further advancements in SVS systems.

In the out-domain transfer learning experiments, as shown in Table 5, the application of the pre-trained model does not result in improvements in MCD metrics. However, we note reasonable enhancements in S. Acc, F0 RMSE, and subjective MOS. Given the substantial domain disparity between the two corpora, the pre-trained model evidently aids in generating more natural singing voices, as evidenced by significant improvements in metrics other than MCD.

Joint training: Table 6 presents the results from the ACE-KiSing joint-training scenario with original KiSing. Echoing the ACE-Opencpop experiments, models joint-trained with augmented voices consistently perform better or comparably in both objective and subjective evaluations. While the objective metrics show less pronounced improvements in aspects like F0

Table 6: Joint-training experiments of ACE-KiSing and KiSing. + means the model trained with both ACE-KiSing and KiSing. 95% confidence intervals of MOS are presented in parentheses.
<table><tr><td>Model</td><td>MCD↓</td><td>S. Acc. ↑</td><td>FO RMSE↓</td><td>MOS↑</td></tr><tr><td>VISinger2</td><td>5.55</td><td>68.12</td><td>0.168</td><td>3.58 (± 0.07)</td></tr><tr><td>VISinger2+</td><td>4.99</td><td>72.51</td><td>0.170</td><td>3.83 (± 0.10)</td></tr><tr><td>G.T.</td><td>-</td><td>-</td><td>-</td><td>4.51 (± 0.07)</td></tr></table>

Table 7: Comparison with models from M4Singer. \* indicates the use of pre-trained ACE-Opencpop models and △ indicates the use of pre-trained M4Singer models.
<table><tr><td>Model</td><td>MCD↓</td><td>S. Acc. 个</td><td>FO RMSE↓</td></tr><tr><td>VISinger2</td><td>7.54</td><td>64.50</td><td>0.172</td></tr><tr><td>VISinger2</td><td>8.51</td><td>60.54</td><td>0.195</td></tr><tr><td>VISinger2*</td><td>7.26</td><td>65.18</td><td>0.162</td></tr></table>

RMSE, the S. Acc. and MOS scores exhibit notable differences. This discrepancy may stem from the melisma technique prevalent in the ACE-KiSing dataset, which tends to impact subjective listening quality more significantly than objective scores in F0 RMSE.

## 3.5. Further discussion

Table 7 provides an objective evaluation of various pre-trained models. Notably, M4Singer, as cataloged in Table 1, was the most extensive SVS corpus available prior to the release of ACE-Opencpop. The results interestingly reveal that simply fine-tuning the model pre-trained on M4Singer does not uniformly enhance the objective metrics. In contrast, the model pre-trained on ACE-Opencpop consistently shows substantial improvements. This distinction underscores the significance of ACE-Opencpop, not just as a standalone corpus but as a valuable augmentation resource for SVS tasks.

## 4. Conclusion

In this study, we introduce a novel data curation approach that merges existing singing synthesizers with manual tuning. Utilizing this method, we develop two new corpora, ACE-Opencpop and ACE-KiSing, aimed at advancing research in SVS. These corpora are enhanced using ACE-Studio combined with manual tuning, which narrows the subjective quality gap with actual singing voices. Through comprehensive experiments, we demonstrate the effectiveness of ACE-Opencpop and ACE-KiSing in various SVS contexts, including direct singing synthesis, transfer learning, and joint training.

While our current work only focuses on these two corpora, our goal is to apply this curation strategy more broadly, creating additional datasets. This expansion could provide a more diverse and comprehensive set of resources, fostering innovation and development in the domain of singing synthesis.

## 5. Acknowledgements

Experiments of this work used the Bridges2 system at PSC and Delta system at NCSA through allocations CIS210014 and IRI120008P from the ACCESS program, supported by NSF grants #2138259, #2138286, #2138307, #2137603, and #2138296. This work was partially supported by the National Natural Science Foundation of China (No. 62072462). We would like to thank Shengyuan Xu and Pengcheng Zhu for their support in the data license. When utilizing singing voices from commercial software (e.g., ACE Studio) as training data for SVS, it is crucial to be aware of potential legal and ethical issues.

## 6. References

[1] P. R. Cook, “Singing voice synthesis: History, current work, and future directions,” Computer Music Journal, 1996.

[2] Y. Hono, K. Hashimoto, K. Oura, et al., “Sinsy: A deep neural network-based singing voice synthesis system,” Proc. TASLP, 2021.

[3] H. Kenmochi and H. Ohshita, “Vocaloid-commercial singing synthesizer based on sample concatenation.,” in Proc. Interspeech, 2007.

[4] Y. Gu, X. Yin, Y. Rao, Y. Wan, B. Tang, Y. Zhang, J. Chen, Y. Wang, and Z. Ma, “Bytesing: A Chinese singing voice synthesis system using duration allocated encoder-decoder acoustic models and WaveRNN vocoders,” in ISCSLP, 2021, pp. 1–5.

[5] P. Lu, J. Wu, J. Luan, et al., “XiaoiceSing: A high-quality and integrated singing voice synthesis system,” Proc. Interspeech, 2020.

[6] M. Blaauw and J. Bonada, “Sequence-to-sequence singing synthesis using the feed-forward transformer,” in Proc. ICASSP, 2020.

[7] J. Shi, S. Guo, N. Huo, et al., “Sequence-to-sequence singing voice synthesis with perceptual entropy loss,” in Proc. ICASSP, 2021.

[8] J. Liu, C. Li, Y. Ren, et al., “DiffSinger: Singing voice synthesis via shallow diffusion mechanism,” in Proc. AAAI, 2022.

[9] Y. Zhang, J. Cong, H. Xue, et al., “VISinger: Variational inference with adversarial learning for end-to-end singing voice synthesis,” in Proc. ICASSP, 2022.

[10] Y. Zhang, H. Xue, H. Li, L. Xie, T. Guo, R. Zhang, and C. Gong, “VISinger2: High-Fidelity End-to-End Singing Voice Synthesis Enhanced by Digital Signal Processing Synthesizer,” in Proc. Interspeech, 2023, pp. 4444–4448.

[11] S. Guo, J. Shi, T. Qian, et al., “SingAug: Data augmentation for singing voice synthesis with cycle-consistent training strategy,” in Proc. Interspeech, 2022.

[12] Y. Ren, X. Tan, T. Qin, et al., “Deepsinger: Singing voice synthesis with data mined from the web,” in Proc. SIGKDD, 2020.

[13] S. Choi and J. Nam, “A melody-unsupervision model for singing voice synthesis,” in Proc. ICASSP, 2022, pp. 7242–7246.

[14] Z. Hong, C. Cui, R. Huang, L. Zhang, J. Liu, J. He, and Z. Zhao, “Unisinger: Unified end-to-end singing voice synthesis with cross-modality information matching,” in Proc. ACMMM, 2023, pp. 7569–7579.

[15] H. Xue, S. Yang, Y. Lei, L. Xie, and X. Li, “Learn2sing: Target speaker singing voice synthesis by learning from a singing teacher,” in Proc. SLT, 2021, pp. 522–529.

[16] J. Shi, S. Guo, T. Qian, et al., “Muskits: An end-to-end music processing toolkit for singing voice synthesis,” in Proc. Interspeech, 2022.

[17] H. Zhou, Y. Lin, Y. Shi, et al., “BiSinger: Bilingual singing voice synthesis,” in Proc. ASRU, 2023.

[18] K. Saino, H. Zen, Y. Nankaku, et al., “An HMM-based singing voice synthesis system,” in Proc. SLT, 2006.

[19] I. Ogawa and M. Morise, “Tohoku Kiritan singing database: A singing database for statistical parametric singing synthesis using japanese pop songs,” Acoustical Science and Technology, vol. 42, no. 3, pp. 140–145, 2021.

[20] Y. Wang, X. Wang, P. Zhu, J. Wu, H. Li, H. Xue, Y. Zhang, L. Xie, and M. Bi, “Opencpop: A High-Quality Open Source Chinese Popular Song Corpus for Singing Voice Synthesis,” in Proc. Interspeech, 2022, pp. 4242–4246.

[21] L. Zhang, R. Li, S. Wang, L. Deng, J. Liu, Y. Ren, J. He, R. Huang, J. Zhu, X. Chen, et al., “M4Singer: A multi-style, multisinger and musical score provided mandarin singing corpus,” in Proc. NeurIPS, 2022, pp. 6914–6926.

[22] S. Langford, Digital audio editing: correcting and enhancing audio in Pro Tools, Logic Pro, Cubase, and Studio One. 2013.

[23] W. Jackson, Digital audio editing fundamentals. 2015.

[24] Jsut song corpus, Accessed: 2024-01-22.

[25] Z. Duan, H. Fang, B. Li, K. C. Sim, and Y. Wang, “The NUS sung and spoken lyrics corpus: A quantitative comparison of singing and speech,” in 2013 Asia-Pacific Signal and Information Processing Association Annual Summit and Conference, 2013, pp. 1–9.

[26] B. Sharma, X. Gao, K. Vijayan, X. Tian, and H. Li, “NHSS: A speech and singing parallel database,” Speech Communication, vol. 133, pp. 9–22, 2021.

[27] H. Tamaru, S. Takamichi, N. Tanji, and H. Saruwatari, “JVS-MuSiC: Japanese multispeaker singing-voice corpus,” arXiv preprint arXiv:2001.07044, 2020.

[28] R. Huang, F. Chen, Y. Ren, J. Liu, C. Cui, and Z. Zhao, “Multi-Singer: Fast multi-singer singing voice vocoder with a largescale corpus,” in Proceedings of the 29th ACM International Conference on Multimedia, ser. MM ’21, 2021, pp. 3945–3954.

[29] S. Dai, Y. Wu, S. Chen, R. Huang, and R. B. Dannenberg, “Singstyle111: A multilingual singing dataset with style transfer,” in Proc. ISMIR, 2023.

[30] C.-L. Hsu and J.-S. R. Jang, “On the improvement of singing voice separation for monaural recordings using the mir-1k dataset,” TASLP, vol. 18, no. 2, pp. 310–319, 2010.

[31] W. Chunhui, C. Zeng, and X. He, “Xiaoicesing 2: A High-Fidelity Singing Voice Synthesizer Based on Generative Adversarial Network,” in Proc. Interspeech, 2023, pp. 5401–5405.

[32] A. Gulati et al., “Conformer: Convolution-augmented Transformer for Speech Recognition,” in Proc. Interspeech, 2020, pp. 5036–5040.

[33] P. Guo, F. Boyer, X. Chang, T. Hayashi, Y. Higuchi, H. Inaguma, N. Kamo, C. Li, D. Garcia-Romero, J. Shi, et al., “Recent developments on espnet toolkit boosted by conformer,” in Proc. ICASSP, 2021, pp. 5874–5878.

[34] J. Kim, J. Kong, and J. Son, “Conditional variational autoencoder with adversarial learning for end-to-end text-to-speech,” in Proc. ICML, 2021, pp. 5530–5540.

[35] Y. Wu, J. Shi, T. Qian, D. Gao, and Q. Jin, “Phoneix: Acoustic feature processing strategy for enhanced singing pronunciation with phoneme distribution predictor,” in Proc. ICASSP, 2023, pp. 1–5.

[36] Y. Wu, Y. Yu, J. Shi, T. Qian, and Q. Jin, “A systematic exploration of joint-training for singing voice synthesis,” arXiv preprint arXiv:2308.02867, 2023.

[37] J.-w. Jung, S.-b. Kim, H.-j. Shim, J.-h. Kim, and H.-J. Yu, “Improved RawNet with feature map scaling for text-independent speaker verification using raw waveforms,” in Proc. Interspeech, 2020, pp. 1496–1500.

[38] J.-w. Jung, W. Zhang, J. Shi, Z. Aldeneh, T. Higuchi, B.-J. Theobald, A. H. Abdelaziz, and S. Watanabe, “ESPnet-SPK: Full pipeline speaker embedding toolkit with reproducible recipes, self-supervised front-ends, and off-the-shelf models,” arXiv preprint arXiv:2401.17230, 2024.