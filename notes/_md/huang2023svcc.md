# THE SINGING VOICE CONVERSION CHALLENGE 2023

Wen-Chin Huang1, Lester Phillip Violeta1, Songxiang Liu2, Jiatong Shi3, Tomoki Toda1

1Nagoya University, Japan 2Tencent AI Lab   
3Carnegie Mellon University, USA   
svcc2023@vc-challenge.org

## ABSTRACT

We present the latest iteration of the voice conversion challenge (VCC) series, a bi-annual scientific event aiming to compare and understand different voice conversion (VC) systems based on a common dataset. This year we shifted our focus to singing voice conversion (SVC), thus named the challenge the Singing Voice Conversion Challenge (SVCC). A new database was constructed for two tasks, namely in-domain and cross-domain SVC. The challenge was run for two months, and in total we received 26 submissions, including 2 baselines. Through a large-scale crowd-sourced listening test, we observed that for both tasks, although human-level naturalness was achieved by the top system, no team was able to obtain a similarity score as high as the target speakers. Also, as expected, cross-domain SVC is harder than in-domain SVC, especially in the similarity aspect. We also investigated whether existing objective measurements were able to predict perceptual performance, and found that only few of them could reach a significant correlation.

Index Terms— voice conversion, voice conversion challenge, singing voice conversion

## 1. INTRODUCTION

Voice conversion (VC) refers to the task of converting one kind of speech to another without changing the linguistic contents [1,2]. VC has a wide range of applications covering from medical solutions to entertainment, such as speaking aid devices for patients [3, 4], computer-assisted language learning leveraging accent conversion [5], personalized expressive voice assistants [6] and silent speech interfaces [7]. It was believed that the underlying VC techniques are although shared but difficult to be compared, because of the various applications and the consequent datasets that are being used.

In light of this, the Voice Conversion Challenge (VCC) was first launched in 2016 [8], followed by there precedent versions in 2018 [9] and 2020 [10]. The objective of the VCC series was to better understand different VC techniques by looking at a common goal and dataset, and to share views about unsolved problems and challenges faced by current VC techniques. In the past three VCCs, speaker conversion, the transformation of speaker identity, which is long considered the most fundamental problem in VC, has been chosen as the main task. While the task remains unchanged, we gradually increased the difficulty, from parallel (supervised) training, nonparallel (unsupervised) training to cross-lingual conversion. In the latest challenge [10], it was shown that in terms of naturalness and speaker similarity, two important evaluation aspects in VC, the top system scored nearly as high as the ground truth of the target speakers. As described in Section 2, as VC techniques have significantly improved through the activities of these challenges, we decided to move on to a more challenging setting.

![](images/be87b93766e09da933744c26fe04f4df3c3aca3ce35688ef4076bac61c38ab43.jpg)

Task1  
![](images/74cd23124d6f700a8c25a0b081c8b8509750e221049913429ef32c17623a9cd0.jpg)  
Task2  
Fig. 1: Scatter plots of naturalness and similarity percentage for task 1 (in-domain) and task 2 (cross-domain) from English listeners.

In 2023, we launched the fourth edition of the VCC, and by shifting our focus to singing voices, we renamed it the Singing Voice Conversion Challenge (SVCC). Singing voice conversion (SVC) is considered more challenging because: (1) compared to normal speech, it involves a wider range of varieties in pitch, energies, expressions, and singing style, (2) from the pitch information perspective, while the generated singing voice needs to follow the notes of the song, the singing style can vary from singer to singer, thus the level of disentanglement needs to be properly modeled. In the following sections, we describe the organization of the challenge and present the evaluation results of the submitted systems, where Figure 1 shows a quick overview of the subjective results.

## 2. RELATED WORKS

## 2.1. Past voice conversion challenges

VCC2016 [8] was held as a special session at INTERSPEECH 2016, and attracted 17 participants. A parallel VC database consisted of two source and two target native American English speakers (two females and two males), each of whom spoke 162 parallel sentences, was constructed for the only task in VCC2016. It was reported that the best system in VCC 2016 obtained an average naturalness score of 3.0 and a similarity score of 70%1. However, it was obvious that there was a huge gap between the target natural speech and the converted speech.

VCC2018 [9] was held as a special session of the ISCA Speaker Odyssey Workshop 2018 and attracted 32 participants. The two tasks were based on a newly constructed but smaller parallel VC database and a non-parallel VC database. There were four native speakers of American English (two females and two males) for both the target and source speakers, each of whom uttered 80 sentences. The same evaluation methodology in VCC 2016 was adopted for the 2018 challenge, and we observed significant progress. The best system performed well in both parallel and non-parallel tasks and obtained an average of 4.1 in naturalness and about 80% in similarity. However, it was confirmed that there were still statistically significant differences between the target natural speech and the best converted speech in terms of both naturalness and speaker similarity.

VCC2020 [10] was held in a joint workshop with the Blizzard Challenge [11] and attracted 30 participants. There was a semiparallel intra-lingual conversion task and a cross-lingual conversion task, with two corresponding datasets newly built. For more details, please refer to [10]. The listening test results first showed that for the intra-lingual semi-parallel task, the speaker similarity scores of several systems were as high as the target speakers, while none of them achieved human-level naturalness. For the relatively harder crosslingual task, although the overall naturalness and similarity scores were lower, the best systems had naturalness scores higher than 4.0 and similarity scores above 70%.

## 2.2. Singing voice conversion

The task of SVC aims at converting the singing voice of a source singer to that of a target singer without changing the contents. Mainstream SVC models can be categorized into two classes: 1) parallel spectral feature matching models and 2) information disentanglement based models. Early works on SVC use parametric statistical models, such as Gaussian mixture models (GMMs), to model source-target spectral conversion function leveraging parallel singing data [12, 13]. Parallel approaches based on generative adversarial networks (GANs) have also been proposed to improve conversion performance [14]. Since parallel singing data is expensive to collect on a large scale, especially in multi-singer applications, researchers have investigated the use of non-parallel data for SVC. Both implicit and explicit information disentanglement methods have been studied to decompose voice identity, pitch, and linguistic content from a singing voice. CycleGAN and StarGAN-based SVC models [15,16] use adversarial training and cycle consistency loss to implicitly disentangle voice identity from other information including linguistic content, pitch information, etc. The encoder-decoder framework is another hot topic in the research of SVC, which explicitly use either domain confusion loss or textual supervision to obtain pitch-invariant and singer-invariant content representation. An auto-encoder-based unsupervised SVC model is studied, which uses speaker confusion techniques to disentangle singer information from the encoder output [17]. Based on this model, PitchNet [18] employs an additional adversarial pitch confusion term to extract pitch-invariant and singer-invariant features from the encoder. Rather than relying on domain confusion losses, various models separately train a content encoder model and an informationfusion decoder model to tackle the task of SVC. The encoder uses text supervision to obtain singer-invariant content features, either through phonetic posteriorgrams (PPGs) [19] or features extracted from some intermediate layer in an ASR acoustic model [20, 21]. To increase the expressiveness of the model, it is likely that the decoder incorporates generative modeling, such as auto-regressive models [19], GANs [20–22], or denoising diffusion probabilistic models (DDPMs) [23].

It is worthwhile to note that the SVC open-source community has been extremely active recently. The most popular project, sovits-svc, has over 15k stars on its Github repository2. It is a collective effort of over 30 contributors, providing training scripts on a variety of encoders, acoustic models, and vocoders.

## 3. TASKS, DATABASES, AND TIMELINE FOR SINGING VOICE CONVERSION CHALLENGE 2023

Similar to the past VCC iterations, the primary objective is to conduct speaker conversion. For SVCC 2023, we separate the challenge into two any-to-one tasks: in-domain SVC and cross-domain SVC. The organizers developed a dedicated challenge dataset for the challenge and released the dataset in a manner that gave the participants around two months to train their models.

Task 1: In-domain SVC: For Task 1, the main task was to convert to a target speaker, by using the target speakers’ singing voices as training data. Compared to speech, the prosody of singing voices mostly follows musical notes rather than that of the spoken language. Although some previous VC methods could be directly applied to singing datasets, the main point of the task was to verify which methods could effectively replicate how the target singer sings the musical notes.

Task 2: Cross-domain SVC: For Task 2, the main task was to convert to a target speaker, by using the target speakers’ speech data. Compared to Task 1, Task 2 is generally considered harder as the model does not see how the target speaker’s singing voice sounds, as the pitch range in the dataset is narrower compared to the one in Task 1. Moreover, a person’s singing style cannot be seen from their speech alone. Although a more challenging task, it is important to note that Task 2 may be a more realistic and generalizable setting, as not all humans have the formal training to control their vocal cords and sing songs in the correct notes or key.

## 3.1. Dataset construction

The SVCC 2023 database is a subset of the NUS-HLT Speak-Sing (NHSS) dataset [24]. The original database is parallel in the sense that it contains a speaker’s singing and speech data. Each speaker records 10 songs from a selection of 20 songs, making the dataset semi-parallel. For both tasks, we use six songs from each speaker as the training data. For the evaluation data, we used six phrases from each of the remaining four songs. We labeled the target singers for Task 1 with ”ID” and the target speakers ”CD” for Task 2. On the other hand, the source speakers were labeled with ”S”. Male speakers were labeled with ”M”, while female speakers were labeled with ”F”. An overview of the dataset’s details is shown in Table 1. An open-sourced script3 can be used to generate the SVCC 2023 dataset from the NHSS dataset. Aside from the SVCC 2023 dataset, we allowed participants to use other external datasets, provided that these were open-sourced to allow reproducible experiments.

Table 1: An overview of the SVCC 2023 dataset.
<table><tr><td>SVCC 2023 ID</td><td>NHSS ID</td><td>Minutes</td><td>No. of phrases</td></tr><tr><td>IDM1</td><td>M04</td><td>11.84</td><td>150</td></tr><tr><td>IDF1</td><td>F01</td><td>12.72</td><td>159</td></tr><tr><td>CDM1</td><td>M03</td><td>4.31</td><td>161</td></tr><tr><td>CDF1</td><td>F02</td><td>6.75</td><td>150</td></tr><tr><td>SM1</td><td>M02</td><td>2.35</td><td>24</td></tr><tr><td>SF1</td><td>F04</td><td>2.39</td><td>24</td></tr></table>

Table 2: List of participant affiliations of SVCC 2023 in random order. In addition, five participants did not identify themselves.
<table><tr><td rowspan=1 colspan=4>Affiliation</td><td rowspan=1 colspan=3>Task 1</td><td rowspan=1 colspan=1>Task 2</td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=2 colspan=3>YY</td><td rowspan=2 colspan=1>YY</td></tr><tr><td></td><td rowspan=2 colspan=3></td><td rowspan=1 colspan=1></td></tr><tr><td></td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1></td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1></td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1></td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3></td><td rowspan=2 colspan=1>NYY</td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3>Y</td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3>Y</td><td rowspan=3 colspan=1>YYY</td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3>Y</td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3>Y</td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3>Y</td><td rowspan=1 colspan=1></td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3></td><td rowspan=2 colspan=1></td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=3></td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=1 colspan=2>V</td><td rowspan=1 colspan=2></td><td rowspan=1 colspan=1>Y</td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td rowspan=2 colspan=3>YYYYYYYY</td><td rowspan=2 colspan=1>Y</td></tr><tr><td></td><td></td><td></td><td></td></tr></table>

## 3.2. Timeline

The challenge was first announced and promoted on January 19, 2023. Training data was released on February 17, 2023, while the evaluation data was released on April 21, 2023, giving participants around two months to develop their models. Participants were then asked to submit their converted results on April 28, 2023, along with a brief description of their systems.

## 4. PARTICIPANTS AND SUBMITTED SYSTEMS

## 4.1. Challenge participants

Table 2 shows the participant affiliations and in which tasks they participated, listed in random order. In total, we have 24 submissions and 2 baselines systems, ending up with 25 and 24 systems in Tasks 1 and 2, respectively. As in previous VCCs, we anonymized each team with a unique team ID (T01 to T24 for the participants and B01 and B02 for the baseline systems), and informed each team of their own team ID except for five participants who did not submit system descriptions despite repeated warnings from the organizers. The ordering is random and different from that in Table 2.

Table 3: Details of participating systems in SVCC 2023.
<table><tr><td>ID</td><td>ContentFeature</td><td>VAE</td><td>Vocoder</td></tr><tr><td>B01</td><td>PPG</td><td>N</td><td>HiFi-GAN</td></tr><tr><td>B02</td><td>HuBERT</td><td>N</td><td>HN-uSFGAN</td></tr><tr><td>T01</td><td>PPG</td><td>N</td><td>HiFi-GAN + BigVGAN*</td></tr><tr><td>T02</td><td>HuBERT</td><td>Y</td><td>DSPGAN</td></tr><tr><td>T03</td><td>HuBERT</td><td>Y</td><td>HiFi-GAN</td></tr><tr><td>T04</td><td colspan="3">Unknown</td></tr><tr><td>T05</td><td>PPG</td><td>N</td><td>HiFi-GAN</td></tr><tr><td>T06</td><td>ContentVec</td><td>Y</td><td>N/A (nsf-HiFi-GAN)‡</td></tr><tr><td>T07</td><td>HuBERT</td><td>Y</td><td>N/A (HiFi-GAN)‡</td></tr><tr><td>T08</td><td colspan="3">Unknown</td></tr><tr><td>T09</td><td>Uncertain</td><td>Y</td><td>nsf-HiFi-GAN</td></tr><tr><td>T10</td><td>WavLM</td><td>N</td><td>BigVGAN</td></tr><tr><td>T11</td><td>PPG</td><td>N</td><td>HiFi-GAN</td></tr><tr><td>T12</td><td>HuBERT</td><td>N</td><td>HiFi-GAN</td></tr><tr><td>T13</td><td>ContentVec</td><td>N</td><td>SiFi-GAN</td></tr><tr><td>T14</td><td colspan="3">Unknown</td></tr><tr><td>T15</td><td>None (Melspec)t</td><td>N</td><td>nsf-HiFi-GAN</td></tr><tr><td>T16</td><td>PPG</td><td>N</td><td>BigVGAN</td></tr><tr><td>T17</td><td>HuBERT</td><td>N</td><td>nsf-HiFi-GAN</td></tr><tr><td>T18</td><td colspan="3">Unknown</td></tr><tr><td>T19</td><td>None (Melspec)t</td><td></td><td>HiFi-GAN</td></tr><tr><td>T20</td><td>HuBERT</td><td></td><td>nsf-HiFi-GAN</td></tr><tr><td>T21</td><td>ContentVec</td><td></td><td>nsf-HiFi-GAN</td></tr><tr><td>T22</td><td>PPG+ContentVec</td><td>NYYNY</td><td>BigVGAN</td></tr><tr><td>T23</td><td>PPG</td><td></td><td>DSPGAN</td></tr><tr><td>T24</td><td>Unknown</td><td></td><td></td></tr></table>

”Unknown” implies teams who did not submit their system description.  
∗: BigVGAN was used as a postfilter.  
†: No content feature as only the melspectrogram was used.  
‡: No vocoder was used since the decoder outputs waveform.

## 4.2. Baseline systems

B01 (DiffSVC System): The first baseline system is similar to the system presented in the DiffSVC paper [23], which was considered state-of-the-art as we organized this challenge. The detailed description is presented in Appendix D.

B02 (Decomposed FastSVC System): The second baseline system aims to provide a simple open-sourced baseline4 for the challenge. The network is similar to FastSVC [21], but decomposed into an acoustic model and a vocoder to reduce training time. A detailed description of the system is found in Appendix E.

## 4.3. Description of the submitted systems

## 4.3.1. Common components

Most systems this year adopt the recognition-synthesis (rec-syn) framework5, where several encoders (or recognizer) are first used to extract a set of features, including a content feature which contains compact linguistic or phonetic information from the input, and prosodic related features such as f0, energy, etc. Then, conversion is mostly carried out by a decoder (or synthesizer) to inject target information. The content feature encoder is usually trained to be speaker-independent, thus is assumed to be capable of handling any unseen speaker. The decoder training is often conducted by pre-training on a multi-speaker/singer dataset, and then fine-tuned on the target dataset or directly uses a speaker embedding to control the identity. Exceptions are T15 and T19, both of whom adopted StarGANv2-VC [16] which jointly trains the encoders and decoder. Finally, we noticed that most teams did not develop special techniques for individual tasks.

## 4.3.2. Taxonomy

While the VCC 2020 analysis paper [10] analyzed the submitted systems by the feature conversion model and the vocoder, we found that the viewpoint should advance along with the development of VC techniques. This year, we base our analysis on three aspects that give the largest variations among different systems: content feature type, use of variational autoencoders (VAEs), and vocoder type. Note that the goal of this section is not to derive meaningful tendencies or scientific differences, but rather a trend of popular techniques used in the current moment.

Content feature type. The content feature plays an important role in rec-syn based VC. A good content feature should be rich in content but contains little to no speaker information [25]. To facilitate this property, the PPG is a straightforward choice as it is derived from an ASR model which is trained in a supervised fashion to extract linguistic information. A total of 7 teams used PPGs. In recent years, self-supervised learning (SSL) based speech representations are drawing attention in VC as they benefit from large-scale unlabeled corpora and are shown to be able to disentangle speaker information. Among the 12 teams that used SSL speech representations, popular choices included HuBERT [26], WavLM [27] and ContentVec [28].

Use of VAEs. Introducing the VAE probabilistic framework in conditional generative models improves the generalization ability to unseen condition combinations [29, 30], which is essential in low-resource tasks like SVC. This is backed by the fact that, among the 8 teams that adopted VAE, many of them ranked in the top three in Tasks 1 and 2, as we will show in later sections.

Vocoder type. Despite the development of end-to-end SVC systems [17], we observed that most teams still adopt a two-stage framework such that a converted acoustic feature (mostly mel spectrogram) is first generated, and then a vocoder is used to generate the final waveform. Exceptions are T06 and T07, who directly trained their decoders to generate the converted waveform. All vocoders used by this year’s teams are still based on GANs, showing that these are still the most popular choice when it comes to vocoders, despite the progress in other generative frameworks like flow-based models or DDPMs. While 8 teams used the original HiFi-GAN [31], 5 teams used its neural source filter (NSF) extension, which combines NSF [32] to improve the generalization ability. Other popular choices include BiGVGAN [33], SiFi-GAN [34] and DSPGAN [35]. We noticed that both T23 and T02, the top systems for Tasks 1 and 2 in naturalness, respectively, adopted DSPGAN. However, this sample size is too small to conclude that DSPGAN is the ideal choice for SVC.

Other notable observations. Due to the scarcity of singing voice datasets, many teams included speech data to train their models. For example, T07 used more than 1000 hours of speech training data. While 7 teams applied DDPMs, most teams still used classical deep learning frameworks like VAEs or GANs. Finally, 5 teams mentioned that they directly based their system on the so-vits-svc project.

## 5. SUBJECTIVE EVALUATION

As in the previous VCCs, the perceptual study is considered the main evaluation method in SVCC 2023. Here we present, to our knowledge, by far the first large-scale subjective evaluation for SVC. In the following sections, we consider the results of the English subjects’ main results.

## 5.1. Listening test setup

Two common aspects of VC are evaluated in this challenge, namely naturalness and similarity. The protocol was basically consistent with that in the previous VCCs, where listeners were asked to evaluate the naturalness on a five-point scale, and for conversion similarity, a natural target speech and a converted speech were presented, and listeners were asked to judge whether the two samples were produced by the same speaker on a four-point scale. For more details, please refer to the VCC 2020 paper [10].

Crowdsourcing on platforms like Amazon Mechanical Turk has been attractive in recent years thanks to its efficiency; however, it suffers from listener quality variations and trustworthy issues. Considering budget constraints, we followed the same protocol in VCC 2020 and outsourced the recruiting of listeners to two companies. Specifically, English and Japanese listeners were recruited by the Inter Group Corporation and Koto Ltd., respectively. The two sets of perceptual evaluation required a total of more than ¥700,000 Japanese yen. Each evaluation set contained 53 webpages (25 systems for Task 1, 24 systems for Task 2, and source/target for Tasks 1 and 2), each of which contained one naturalness and one similarity question to evaluate the same sample. The numbers of total and average scores per system from the English/Japanese listeners are 12720/38160 and 120/360, respectively.

## 5.2. Main results on English listeners

## 5.2.1. Naturalness

Figure 2 shows the boxplot of the naturalness evaluation results of Tasks 1 and 2. First, baseline B01 was outperformed by around half and one-thirds of the teams in Tasks 1 and 2, respectively, showing that the SVC field has made significant progress in naturalness since DiffSVC was proposed. The top system in Task 1 was T23, which ranked second in Task 2. On the other hand, T02, the top system in Task 2, ranked fifth in Task 1. Although no system had a mean score higher than those of the source and target, Figures 3a and 3c show that T23, T07, and T02 are in fact not significantly different from the natural samples, showing that the top systems have reached human-level naturalness. Finally, we can see that in Task 2, only 8 teams scored more than 3.0, compared to the 14 teams in Task 1, showing that cross-domain SVC is indeed harder than in-domain SVC.

## 5.2.2. Similarity

Figure 4 shows the results for the similarity evaluation results of Tasks 1 and 2. The similarity percentage is defined as the sum of the percentages from the “same (not sure)” and “same (sure)” categories, and the averaged scores are also shown. First, different from the naturalness results, baseline B01 ranked the fifth and the first in Tasks 1 and 2, respectively. T14, the top system in Task 1, ranked the second in Task 2. In contrast to naturalness, there is a clear gap (around 0.4 points) between the target samples and the top system in both tasks. This can also be observed from Figures 3b and 3d, which show that the target samples were significantly better than all other systems in terms of similarity. In conclusion, when it comes to similarity in SVC, there is still a large room for improvement.

Similar to naturalness, there is a significant similarity degradation in Task 2. To our surprise, even the target samples suffer from such a drop (3.4 v.s. 3.0). As we manually inspected the natural samples, we found that due to the high variation of singing voices, different phrases of the same singer in the same song can sound like different people. We hypothesize that this makes the evaluation more difficult, as we observe that, from Figures 3b and 3d, when it comes to similarity, it is harder for listeners to distinguish between different teams (more red dots compared to Figures 3a and 3c).

![](images/24d78f7a97ba0031aae4487148aa419cd54d6451551f7455b7f7e43a65719599.jpg)  
Fig. 2: Naturalness results for Tasks 1 and 2. MOS scores are arranged in accordance with their mean (red dot). SOU and TAR represents the source and target samples, respectively.

Figure 1 shows the scatter plots of naturalness and similarity percentage of both tasks. It can be clearly observed that there is a trade-off between naturalness and similarity for most systems, i.e. no team is dominant in both naturalness and similarity. This implies that all teams need to improve either similarity or naturalness.

## 5.3. Do Japanese listeners make similar judgments compared with English listeners?

We investigate whether non-native listeners (Japanese listeners in our case) perceive naturalness and similarity in SVC differently compared to English listeners. First, the linear correlation coefficients of the scores from English and Japanese listeners are 0.985, 0.975, 0.985 and 0.924 in Task 1 naturalness, Task 1 similarity, Task 2 naturalness and Task 2 similarity, respectively. Despite the high correlation, to examine whether there exists biases between English and Japanese listeners, we show their scatter plots in Figure 10. In general, we found that Japanese listeners tend to give higher scores in naturalness, and English listeners tend to give higher scores in similarity. Consequently, Japanese listeners can hardly distinguish natural singing voices from the converted ones by the top systems. Our second observation is based on Figures 3 and 9. Since the total number of scores received from English listeners is smaller, it is expected that it will be harder for them to distinguish between different systems (that is, more red dots should be observed). While this hypothesis somehow stands for similarity, it is surprising to see that for naturalness, English listeners can reach a similar level of confidence with only one-third of the scores. This result somehow implies that native listeners are more confident in evaluating naturalness.

![](images/140d90d2338d22eebc7891ef92aa66b96ca0346d2e4bdab5efed6d72b07dc320.jpg)  
(c) Task 2, naturalness  
(d) Task 2, similarity  
Fig. 3: Pairwise significance between systems, calculated with Wilcoxon signed-rank tests. Blue dots: significantly different; Red dots: no significant difference.

## 6. OBJECTIVE EVALUATION

## 6.1. Objective metrics

Similar to the previous VCCs, we investigate objective evaluation metrics for SVC submissions to motivate future evaluation of SVC research. Specifically for this year, we adopt objective metrics focusing on spectrogram distortion, F0, intelligibility, singer similarity, and neural predictors for naturalness.

Spectrogram distortion: We use mel cepstral distortion (MCD) for the evaluation of spectrogram distortion following previous works [12, 14, 23, 36–39]. The implementation follows [40, 41].

F0 metrics: F0-related metrics have been widely used in previous SVC works [13, 18–20, 22, 23, 42]. For this challenge, we select F0 Root Mean Square Error (RMSE) and correlation coefficient (CORR) as our objective metrics.

Intelligibility: Lyrics are an important component of singing voices. Previous investigations in voice conversion challenges [10] have shown that speech recognition error rate could be an essential indicator of the system’s performance. In this work, we utilize two Automatic Speech Recognition (ASR) models to conduct lyrics recognition and use the Character Error Rate (CER) as the evaluation metric. Specifically, we adopt a pre-trained HuBERT-based Conformer-based model trained over dsing corpus6 [43] with

Table 4: Spearman correlation between objective and subjective metrics. Highlights in red indicate the highest correlation with corresponding subjective metrics among the objective metrics. CER metric refers to Conformer-based speech recognition results, while CER+ refers to Whisper results. Significance levels are shown by \* (Significance levels: \*\*\*p <0.01, \*\*p <0.05, \*p <0.1).
<table><tr><td>Sub. Score</td><td>Listener</td><td>MCD</td><td>FORMSE</td><td>FOCORR</td><td>CER</td><td>CER+</td><td> $D _ { \mathbf { E m b e d } }$ </td><td>UTMOS</td><td> SSL-MOS</td></tr><tr><td rowspan="2">Task 1 MOS</td><td>JPN</td><td>-0.28</td><td>-0.41**</td><td>0.48**</td><td> $- 0 . 6 2 ^ { \ast \ast \ast \ast }$ </td><td>-0.80***</td><td> $- 0 . 5 8 ^ { \ast \ast \ast \ast }$ </td><td> $0 . 7 7 ^ { \ast \ast \ast }$ </td><td>0.53***</td></tr><tr><td>ENG</td><td>-0.24</td><td>-0.28</td><td> $0 . 4 5 ^ { * * }$ </td><td> $- 0 . 5 7 ^ { \ast \ast \ast \ast }$ </td><td> $- 0 . 7 3 ^ { \ast \ast \ast \ast }$ </td><td> $- 0 . 4 5 ^ { * * }$ </td><td> $0 . 7 2 ^ { \ast \ast \ast }$ </td><td>0.42</td></tr><tr><td rowspan="2">Task 1 SIM</td><td>JPN</td><td>-0.62***</td><td>-0.26</td><td>0.37*</td><td> $- 0 . 4 2 ^ { * * }$ </td><td> $- 0 . 4 0 ^ { * * }$ </td><td> $- 0 . 8 3 ^ { \ast \ast \ast \ast }$ </td><td>0.49**</td><td>0.30</td></tr><tr><td>ENG</td><td>-0.45**</td><td>-0.10</td><td>0.21</td><td>-0.26</td><td>-0.27</td><td>-0.63***</td><td>0.38*</td><td>0.13</td></tr><tr><td rowspan="2">Task 2 MOS</td><td>JPN</td><td>-0.38*</td><td>-0.27</td><td>0.10</td><td> $- 0 . 6 2 ^ { \ast \ast \ast \ast }$ </td><td> $- 0 . 7 7 ^ { * * * }$ </td><td> $- 0 . 5 8 ^ { \ast \ast \ast \ast }$ </td><td>0.60***</td><td>0.15</td></tr><tr><td>ENG</td><td>-0.29</td><td>-0.06</td><td>-0.16</td><td> $- 0 . 6 0 ^ { * * * }$ </td><td> $- 0 . 7 3 ^ { \ast \ast \ast \ast }$ </td><td> $- 0 . 4 5 ^ { * * }$ </td><td>0.49**</td><td>0.11</td></tr><tr><td rowspan="2">Task 2 SIM</td><td>JPN</td><td>-0.38*</td><td>-0.67***</td><td>0.03</td><td>-0.25</td><td> $- 0 . 5 3 ^ { \ast \ast \ast \ast }$ </td><td> $- 0 . 6 7 ^ { * * * }$ </td><td>-0.08</td><td>-0.27</td></tr><tr><td>ENG</td><td>-0.29</td><td>-0.22</td><td>-0.37*</td><td>-0.11</td><td>-0.28</td><td> $- 0 . 4 1 ^ { \ast \ast }$ </td><td>-0.20</td><td>-0.23</td></tr></table>

![](images/2bb873df8c2c2c6f81ea2bf7169de46c7a3b8fbd3042b42bae97695ca3ff796e.jpg)  
Task1

![](images/7009b3499312c843d468af1f8b0a7ab66d3e9de24ee5ac036af7bec66f460e19.jpg)  
Fig. 4: Similarity results for Tasks 1 and 2. Similarity scores are arranged in accordance with their mean value (red dot). SOU and TAR represents the source and target samples, respectively.

ESPnet+S3PRL [44–46] and the whisper-large ASR model7 [47]. Speaker similarity: Previous works in SVC have explored using a singer identification/verification model to estimate singer conversion accuracy [17, 20, 48]. Some other works also estimate the singer similarity with pre-trained singer embedding [21, 22]. In this work, we adopt RawNet-3 based speaker embedding [49] to estimate the singer similarity by calculating their cosine similarity (i.e., Dembed). Neural MOS predictor: As a previous work also use Neural MOS predictor [22], we also examine the performance of pretrained neural MOS predictor with the baseline system (SSL-MOS) and best system (UTMOS) in VoiceMOS Challenge 2022 [50, 51].

## 6.2. Analysis with subjective evaluation

In order to examine the relationship between subjective and objective evaluation metrics, we computed the Spearman correlation coefficients for each metric. The detailed results can be found in Table 4. (1) In most cases, metrics related to spectrogram and fundamental frequencies do not exhibit a significant correlation with subjective evaluation, which diverges from the findings of previous studies on VC in speech. (2) Speech recognition measures, both for the Conformer-based recognizer and Whisper, demonstrate a noteworthy correlation with the subjective MOS. (3) Currently, it is challenging to accurately assess singer similarity using objective metrics. The singer embedding cosine distance performs the best among the metrics, showing statistical significance for both Task 1 and Task 2 evaluations among Japanese and English speakers. However, even this metric yields insignificant results when assessing the similarity of Task 2 subjective measures with native speakers. (4) Despite being trained on speech corpora, the existing MOS predictor, UTMOS, exhibits a moderate correlation with subjective measures of naturalness, indicating its generalization capability.

## 7. CONCLUSION

The singing voice conversion challenge 2023 is the fourth edition of the voice conversion challenge series, held to compare and understand different VC systems built on a common dataset. We introduced two tasks, namely any-to-one in-domain SVC and any-to-one cross-domain SVC, and curated a database which is essentially a subset of the NHSS dataset. After giving participants two and a half months to train their SVC systems, we received a total of 26 submissions, including 2 baselines. As the first large-scale listening test for SVC, we observed that the top SVC systems in both tasks have achieved human-level naturalness. However, we also confirmed that there is a significantly large gap between the similarity scores of the target and all submitted systems. In addition, we confirmed that the cross-domain task is indeed a more difficult task, as the overall naturalness and similarity scores were lower. Finally, we showed that as few objective evaluation metrics can moderately correlate with the subjective scores, even the metric that best correlates with the similarity scores only yields a weak correlation, showing that objective assessment for SVC still has a lot to improve.

## 8. ACKNOWLEDGMENTS

This work was partly supported by JSPS KAKENHI Grant Number 21J20920, and JST CREST Grant Number JPMJCR19A3. We

thank Yusuke Yasuda from Nagoya University for his assistance in conducting the listening test.

## 9. REFERENCES

[1] S. H. Mohammadi and A. Kain, “An overview of voice conversion systems,” Speech Communication, vol. 88, pp. 65–82, 2017.

[2] B. Sisman, J. Yamagishi, S. King, and H. Li, “An overview of voice conversion and its challenges: From statistical modeling to deep learning,” IEEE/ACM TASLP, vol. 29, pp. 132–157, 2021.

[3] K. Nakamura, T. Toda, H. Saruwatari, and K. Shikano, “Speaking-aid systems using gmm-based voice conversion for electrolaryngeal speech,” Speech Communication, vol. 54, no. 1, pp. 134–146, 2012.

[4] T. Toda, “Augmented speech production based on real-time statistical voice conversion,” in IEEE Global Conference on Signal and Information Processing (GlobalSIP), 2014, pp. 592–596.

[5] K. Probst, Y. Ke, and M. Eskenazi, “Enhancing foreign language tutors – in search of the golden speaker,” Speech Communication, vol. 37, no. 3, pp. 161–173, 2002.

[6] J. Latorre, V. Wan, and K. Yanagisawa, “Voice expression conversion with factorised hmm-tts models,” in Proc. Interspeech, 2014, pp. 1514–1518.

[7] T. Toda, M. Nakagiri, and K. Shikano, “Statistical voice conversion techniques for body-conducted unvoiced speech enhancement,” IEEE/ACM TASLP, vol. 20, no. 9, pp. 2505–2517, 2012.

[8] T. Toda, L.-H. Chen, D. Saito, F. Villavicencio, M. Wester, Z. Wu, and J. Yamagishi, “The voice conversion challenge 2016,” in Proc. Interspeech, 2016, pp. 1632–1636.

[9] J. Lorenzo-Trueba, J. Yamagishi, T. Toda, D. Saito, F. Villavicencio, T. Kinnunen, and Z. Ling, “The voice conversion challenge 2018: Promoting development of parallel and nonparallel methods,” in Proc. Odyssey The Speaker and Language Recognition Workshop, 2018, pp. 195–202.

[10] Y. Zhao, W.-C. Huang, X. Tian, J. Yamagishi, R. K. Das, T. Kinnunen, Z. Ling, and T. Toda, “Voice Conversion Challenge 2020 - Intra-lingual semi-parallel and cross-lingual voice conversion -,” in Proc. Joint Workshop for the BC and VCC 2020, 2020, pp. 80–98.

[11] X. Zhou, Z.-H. Ling, and S. King, “The Blizzard Challenge 2020,” in Proc. Joint Workshop for the Blizzard Challenge and Voice Conversion Challenge 2020, 2020, pp. 1–18.

[12] K. Kobayashi, T. Toda, G. Neubig, S. Sakti, and S. Nakamura, “Statistical singing voice conversion with direct waveform modification based on the spectrum differential,” in Proc. Interspeech, 2014.

[13] K. Kobayashi, T. Toda, G. Neubig, S. Sakti, and S. Nakamura, “Statistical singing voice conversion based on direct waveform modification with global variance,” in Proc. Interspeech, 2015.

[14] B. Sisman, K. Vijayan, M. Dong, and H. Li, “Singan: Singing voice conversion with generative adversarial networks,” in Proc. APSIPA ASC), 2019, pp. 112–118.

[15] B. Sisman and H. Li, “Generative Adversarial Networks for Singing Voice Conversion with and without Parallel Data,” in Proc. Odyssey The Speaker and Language Recognition Workshop, 2020, pp. 238–244.

[16] Y. A. Li, A. Zare, and N. Mesgarani, “StarGANv2-VC: A Diverse, Unsupervised, Non-Parallel Framework for Natural-Sounding Voice Conversion,” in Proc. Interspeech, 2021, pp. 1349–1353.

[17] E. Nachmani and L. Wolf, “Unsupervised singing voice conversion,” in Proc. Interspeech, 2019.

[18] C. Deng, C. Yu, H. Lu, C. Weng, and D. Yu, “Pitchnet: Unsupervised singing voice conversion with pitch adversarial network,” in Proc. ICASSP, 2020, pp. 7749–7753.

[19] Z. Li, B. Tang, X. Yin, Y. Wan, L. Xu, C. Shen, and Z. Ma, “Ppg-based singing voice conversion with adversarial representation learning,” in Proc. ICASSP, 2021, pp. 7073–7077.

[20] A. Polyak, L. Wolf, Y. Adi, and Y. Taigman, “Unsupervised cross-domain singing voice conversion,” in Proc. Interspeech, 2020.

[21] S. Liu, Y. Cao, N. Hu, D. Su, and H. Meng, “FastSVC: Fast cross-domain singing voice conversion with feature-wise linear modulation,” in Proc. ICME, 2021, pp. 1–6.

[22] Y. Zhou and X. Lu, “HiFi-SVC: Fast High Fidelity Cross-Domain Singing Voice Conversion,” in Proc. ICASSP, 2022, pp. 6667–6671.

[23] S. Liu, Y. Cao, D. Su, and H. Meng, “Diffsvc: A diffusion probabilistic model for singing voice conversion,” in Proc, ASRU, 2021, pp. 741–748.

[24] B. Sharma, X. Gao, K. Vijayan, X. Tian, and H. Li, “NHSS: A speech and singing parallel database,” Speech Communication, vol. 133, pp. 9–22, 2021.

[25] W.-C. Huang, S.-W. Yang, T. Hayashi, and T. Toda, “A comparative study of self-supervised speech representation based voice conversion,” IEEE Journal of Selected Topics in Signal Processing, vol. 16, no. 6, pp. 1308–1318, 2022.

[26] W.-N. Hsu, Y.-H. Hubert Tsai, B. Bolte, R. Salakhutdinov, and A. Mohamed, “HuBERT: How Much Can a Bad Teacher Benefit ASR Pre-Training?,” in Proc. ICASSP, 2021, pp. 6533– 6537.

[27] S. Chen, C. Wang, Z. Chen, Y. Wu, S. Liu, Z. Chen, J. Li, N. Kanda, T. Yoshioka, X. Xiao, J. Wu, L. Zhou, S. Ren, Y. Qian, Y. Qian, J. Wu, M. Zeng, X. Yu, and F. Wei, “WavLM: Large-Scale Self-Supervised Pre-Training for Full Stack Speech Processing,” IEEE Journal of Selected Topics in Signal Processing, vol. 16, no. 6, pp. 1505–1518, 2022.

[28] K. Qian, Y. Zhang, H. Gao, J. Ni, C.-I Lai, D. Cox, M. Hasegawa-Johnson, and S. Chang, “ContentVec: An improved self-supervised speech representation by disentangling speakers,” in Proc. ICML, Jul 2022, vol. 162, pp. 18003– 18017.

[29] Y. Ren, J. Liu, and Z. Zhao, “PortaSpeech: Portable and High-Quality Generative Text-to-Speech,” in Proc. NeruIPS, 2021, vol. 34, pp. 13963–13974.

[30] J. Kim, J. Kong, and J. Son, “Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech,” in Proc. ICML, Jul 2021, vol. 139, pp. 5530–5540.

[31] J. Kong, J. Kim, and J. Bae, “HiFi-GAN: Generative Adversarial Networks for Efficient and High Fidelity Speech Synthesis,” in Proc. NeurIPS, 2020, vol. 33, pp. 17022–17033.

[32] X. Wang, S. Takaki, and J. Yamagishi, “Neural Source-Filter Waveform Models for Statistical Parametric Speech Synthesis,” IEEE/ACM TASLP, vol. 28, pp. 402–415, 2020.

[33] S. g. Lee, W. Ping, B. Ginsburg, B. Catanzaro, and S. Yoon, “BigVGAN: A universal neural vocoder with large-scale training,” in Proc. ICLR, 2023.

[34] R. Yoneyama, Y.-C. Wu, and T. Toda, “Source-Filter HiFi-GAN: Fast and Pitch Controllable High-Fidelity Neural Vocoder,” in Proc. ICASSP, 2023, pp. 1–5.

[35] K. Song, Y. Zhang, Y. Lei, J. Cong, H. Li, L. Xie, G¿ He, and J. Bai, “DSPGAN: A Gan-Based Universal Vocoder for High-Fidelity TTS by Time-Frequency Domain Supervision from DSP,” in Proc. ICASSP, 2023, pp. 1–5.

[36] F. Villavicencio and J. Bonada, “Applying voice conversion to concatenative singing-voice synthesis,” in Proc. Interspeech, 2010.

[37] H. Doi, T. Toda, T. Nakano, M. Goto, and S. Nakamura, “Singing voice conversion method based on many-to-many eigenvoice conversion and training data generation using a singing-to-singing synthesis system,” in Proc. APSIPA ASC, 2012, pp. 1–6.

[38] J. Lu, K. Zhou, B. Sisman, and H. Li, “VAW-GAN for singing voice conversion with non-parallel training data,” in Proc. AP-SIPA ASC, 2020, pp. 514–519.

[39] J. Shi, S. Guo, T. Qian, N. Huo, T. Hayashi, Y. Wu, F. Xu, X. Chang, H. Li, P. Wu, S. Watanabe, and Q. Jin, “Muskits: an end-to-end music processing toolkit for singing voice synthesis,” in Proc. Interspeech, 2022, pp. 4277–4281.

[40] W.-C. Huang, T. Hayashi, Y.-C. Wu, H. Kameoka, and T. Toda, “Voice transformer network: Sequence-to-sequence voice conversion using transformer with text-to-speech pretraining,” Proc. Interspeech, pp. 4676–4680, 2020.

[41] W.-C. Huang, T. Hayashi, Y.-C. Wu, H. Kameoka, and T. Toda, “Pretraining techniques for sequence-to-sequence voice conversion,” IEEE/ACM TASLP, vol. 29, pp. 745–755, 2021.

[42] D. G Rajpura, J. Shah, M. Patel, H. Malaviya, K. Phatnani, and H. A Patil, “Effectiveness of transfer learning on singing voice conversion in the presence of background music,” in Proc. International Conference on Signal Processing and Communications (SPCOM), 2020, pp. 1–5.

[43] G. Roa Dabike and J. Barker, “Automatic lyric transcription from karaoke vocal tracks: Resources and a baseline system,” in Proc. Interspeech, 2019.

[44] S. Watanabe, T. Hori, S¿ Karita, T. Hayashi, J. Nishitoba, Y. Unno, N.-E. Y. Soplin, J. Heymann, M. Wiesner, N. Chen, et al., “ESPnet: End-to-end speech processing toolkit,” Proc. Interspeech, pp. 2207–2211, 2018.

[45] P. Guo, F. Boyer, X. Chang, T. Hayashi, Y. Higuchi, H. Inaguma, N. Kamo, C. Li, D. Garcia-Romero, J. Shi, et al., “Recent developments on espnet toolkit boosted by conformer,” in Proc. ICASSP, 2021, pp. 5874–5878.

[46] S.-W. Yang, P.-H. Chi, Y.-S. Chuang, C.-I J. Lai, K. Lakhotia, Y. Y. Lin, A. T. Liu, J. Shi, X. Chang, G.-T. Lin, T.-H. Huang, W.-C. Tseng, K. t. Lee, D.-R. Liu, Z. Huang, S. Dong, S.-W.

Li, S. Watanabe, A. Mohamed, and H.-Yi Lee, “SUPERB: Speech processing Universal PERformance Benchmark,” in Proc. Interspeech, 2021, pp. 1194–1198.

[47] A. Radford, J. W. Kim, T. Xu, G. Brockman, C. McLeavey, and I. Sutskever, “Robust speech recognition via large-scale weak supervision,” arXiv preprint arXiv:2212.04356, 2022.

[48] Y.-J. Luo, C.-C. Hsu, K. Agres, and D. Herremans, “Singing voice conversion with disentangled representations of singer and vocal technique using variational autoencoders,” in Proc. ICASSP, 2020, pp. 3277–3281.

[49] J.-w. Jung, Y. J. Kim, H.-S. Heo, B.-J. Lee, Y. Kwon, and J. S. Chung, “Pushing the limits of raw waveform speaker recognition,” Proc. Interspeech, 2022.

[50] E. Cooper, W.-C. Huang, T. Toda, and J. Yamagishi, “Generalization ability of mos prediction networks,” in Proc. ICASSP, 2022, pp. 8442–8446.

[51] T. Saeki, D. Xin, W. Nakata, T. Koriyama, S. Takamichi, and H. Saruwatari, “UTMOS: UTokyo-SaruLab System for Voice-MOS Challenge 2022,” in Proc. Interspeech, 2022, pp. 4521– 4525.

[52] G. Chen, S. Chai, G. Wang, J. Du, W.-Q. Zhang, C. Weng, D. Su, D. Povey, J. Trmal, J. Zhang, et al., “Gigaspeech: An evolving, multi-domain asr corpus with 10,000 hours of transcribed audio,” arXiv preprint arXiv:2106.06909, 2021.

[53] Y. Wang, X. Wang, P. Zhu, J. Wu, H. Li, H. Xue, Y. Zhang, L. Xie, and M. Bi, “OpenCPop: A High-Quality Open Source Chinese Popular Song Corpus for Singing Voice Synthesis,” in Proc. Interspeech, 2022, pp. 4242–4246.

[54] R. Huang, F. Chen, Y. Ren, J. Liu, C. Cui, and Z. Zhao, “Multisinger: Fast multi-singer singing voice vocoder with a largescale corpus,” in Proc. ACM MM, 2021, pp. 3945–3954.

[55] C. Veaux, J. Yamagishi, K. MacDonald, et al., “Cstr vctk corpus: English multi-speaker corpus for cstr voice cloning toolkit,” University of Edinburgh. The Centre for Speech Technology Research (CSTR), 2017.

[56] Z. Duan, H. Fang, B. Li, K. C. Sim, and Y. Wang, “The NUS sung and spoken lyrics corpus: A quantitative comparison of singing and speech,” in Proc. APSIPA ASC, 2013, pp. 1–9.

[57] L. Zhang, R. Li, S. Wang, L. Deng, J. Liu, Y. Ren, J. He, R. Huang, J. Zhu, X. Chen, and Z. Zhao, “M4singer: A multi-style, multi-singer and musical score provided mandarin singing corpus,” in Proc. NeruIPS: Datasets and Benchmarks Track, 2022.

[58] J. Shen, R. Pang, R. J. Weiss, M. Schuster, N. Jaitly, Z. Yang, Z. Chen, Y. Zhang, Y. Wang, RJ Skerrv-Ryan, R. A. Saurous, Y. Agiomvrgiannakis, and Y. Wu, “Natural TTS Synthesis by Conditioning Wavenet on MEL Spectrogram Predictions,” in Proc. ICASSP, 2018, pp. 4779–4783.

[59] R. Yoneyama, Y.-C. Wu, and T. Toda, “Unified Source-Filter GAN with Harmonic-plus-Noise Source Excitation Generation,” in Proc. Interspeech, 2022, pp. 848–852.

[60] B. van Niekerk, M.-A. Carbonneau, J. Za¨ıdi, M. Baas, H. Seute, and H. Kamper, “A comparison of discrete and soft ´ speech units for improved voice conversion,” in Proc. ICASSP, 2022.

[61] J. Chen, X. Tan, J. Luan, T. Qin, and T.-Y. Liu, “HiFiSinger: Towards high-fidelity neural singing voice synthesis,” arXiv preprint arXiv:2009.01776, 2020.

## A. LISTENER DETAILS

We recruited 40 unique English listeners (17 female, 22 male, and 1 unknown), and Figure 5 shows the accent and age distributions of the English and Japanese listeners. Half of the English participants were in their 30s or 40s, and most of them had an American accent. For Japanese listeners, we had a total of 319 unique valid listeners (162 male and 157 female). Figure 5 also shows that most of the Japanese listeners were in their 30s or 40s.

![](images/9b73c49f3522c5399fde8c5cc00e724f5fa2f9f0976707e466ba7d8592cd3646.jpg)

![](images/b23c1b6524ba6beabea69ffe76ca0e39dcebdd4300455d51c7603545c823e597.jpg)

![](images/91bfd13fbe4d45d6da3bce064c49eadcc3f26d650fc59930164c7aea305aceac.jpg)  
Fig. 5: Age and accent distribution of English and Japanese listeners.

## B. EVALUATION RESULTS FROM JAPANESE LISTENERS

## B.1. Naturalness

Figure 6 shows the boxplot of the naturalness evaluation results of Tasks 1 and 2 from the Japanese listeners. In both tasks, baseline B01 was outperformed by around half of the teams. T23 was the top system in both tasks. Surprisingly, different from the finding from the English listener results that no team was on average better than the natural samples (TAR, SOU), three teams (T23, T07, T02) and one team (T23) received a naturalness score higher than the natural samples in Tasks 1 and 2, respectively. Furthermore, the pairwise significance test results in Figures 9a and 9c show that the natural samples are not significantly different with six teams (T23, T07, T02, T06, T14, T20) and two teams (T23, T02) in Tasks 1 and 2, respectively. These findings are in line with our finding that Japanese listeners tend to give higher scores than those given by English listeners. Finally, we can also observe that the scores received in Task 2 are generally lower than those received in Task 1, again showing that cross-domain SVC is indeed harder than in-domain SVC.

![](images/31f1685da96371f539831cad86a9cde4e498e8804b70a6725324cbd14301aaa5.jpg)

![](images/551a0bbb0ecbb99bbd52a11d52b8437f36f3c67f44ec8b62e656340990b07965.jpg)  
Fig. 6: Japanese listeners’ naturalness results for Tasks 1 and 2. MOS scores are arranged in accordance with their mean (red dot). SOU and TAR represent the source and target samples, respectively.

## B.2. Similarity

Figure 7 shows the results for the similarity evaluation results of Tasks 1 and 2 from the Japanese listeners. Again, the similarity percentage is defined as the sum of the percentages from the “same (not sure)” and “same (sure)” categories, and the averaged scores are also shown. The baseline B01 received a stronger ranking from Japanese listeners, ranking second in both tasks. The top system in Task 1, T14, ranked third in Task 2, while the top system in Task 2, T02, ranked fourth in Task 1. Similar to English listeners’ results, there is also a clear gap (around 0.4 points) between the target samples and the top system in both tasks. This can also be observed from Figures 9b and 9d, which show that the target samples were significantly better than all other systems in terms of similarity. The conclusion is therefore similar to that of the English listeners: there is still a lot to work on for similarity.

![](images/7c79a996a9745f04a67e7242158843dad0947d9746ebfe85fb72370ca8119e76.jpg)

![](images/25392493a8ffa6570c6ffb0b4d5c8a6a0591dfb352034cbe42c28842a5d83bb3.jpg)  
Fig. 7: Japanese listeners similarity results for Tasks 1 and 2. Similarity scores are arranged in accordance with their mean value (red dot). SOU and TAR represents the source and target samples, respectively.

Figure 8 shows the scatter plots of naturalness and similarity percentage of both tasks from Japanese listeners. Similar to English listeners results, there is a trade-off between naturalness and similarity for most systems, i.e. no team is dominant in both naturalness and similarity. Again, all teams need to improve either similarity or naturalness.

## C. COMPARISON BETWEEN ENGLISH AND JAPANESE LISTENERS

Figure 10 shows the scatter plots from Japanese and English listeners, and it can be observed that Japanese listeners tend to give higher scores in naturalness, and English listeners tend to give higher scores in similarity.

We made a hypothesis in Section 5.3 that the larger the number of scores, the easier it is to observe statistically significant differences between systems, which means fewer red dots should be observed in Figures Figure 9 and 3. However, by comparing Figure 9 (Japanese listeners) and Figure 3 (English listeners), we observed that while this hypothesis somehow stands for similarity, it is surprising to see that for naturalness, English listeners can reach a similar level of confidence with only one-thirds of scores.

We further examine whether the above-mentioned hypothesis implies the following statement: the larger the number of scores, the smaller the system-level variance. We therefore plotted the systemlevel variance from Japanese and English listeners in Figure 11. However, we did not observe any obvious tendency, thus the abovementioned statement was not implied in this challenge.

![](images/9cacf22bf1e13817634e1aa4579537e0c21efc194f958a20b13ee90e5098322b.jpg)

Task2,Scatter plot of naturalness and similarity percentage, Japanese listeners  
![](images/311259818416c731b4b88de971f9ae55367d8fdf4127ab46362d64f2ee27680a.jpg)  
Fig. 8: Scatter plots of naturalness and similarity percentage for task 1 (in-domain) and task 2 (cross-domain), from Japanese listeners.

## D. DETAILS OF THE B01 DIFFSVC BASELINE SYSTEM

The first baseline system is much similar to the system presented in the DiffSVC paper [23]. We use a different PPG model, which is a Conformer-based phoneme recognizer containing 7 conformer blocks. The encoder dimension is 256. In total, the PPG model contains 31.2 million trainable parameters. The training data is a combination of a random half from the WenetSpeech dataset (Mandarin Chinese) 8 and a random half from the GigaSpeech dataset (English) [52], which in total has 10k hours speech data. We take the feature from the last hidden layer as the content feature.

The PPG-to-Mel-spectrogram model has the same network structure as that presented in [23]. We extend the model to support multi-singer generation by adding a speaker/singer embedding vector to every residual block. The training set is a mixture of the SVCC 2023 dataset, OpenCPOP dataset [53], MultiSinger [54], VCTK [55], NUS-48N [56] and M4Singer [57]. In total, the training set contains 116 hours of speech and singing data from 221 speakers or singers. We do not conduct any finetuning procedure for the target singers and use the multi-singer model directly for evaluation. We use a HiFi-GAN V1 [31] to convert the generated Mel spectrogram to a waveform, which is trained with the same training set.

![](images/7ed944e34ec381fff6298d5f9fe67de023bd5f5fcf55b5642a999a43b82d6d08.jpg)

![](images/8d9cb2ceaa3361ef321768ee23951d01e92694605cd008069a38ae60540ea105.jpg)  
(b) Task 1, similarity

![](images/0001af8e9f42a7b91948a1a3548f948ed46065acdb55e2bdf4d000c67c7556b1.jpg)  
(c) Task 2, naturalness

![](images/32e3484abb5fc1e88a52b6e67dd4366a42a4d780d101f61b1d8380e56534de35.jpg)  
(d) Task 2, similarity  
Fig. 9: Japanese listeners pairwise significance between systems, calculated with Wilcoxon signed-rank tests. Blue dots: significantly different; Red dots: no significant difference.

During conversion, for the task of in-domain SVC (i.e., Task 1), we shift the source pitch by multiplying a ratio, which is computed as the ratio of the median of the target pitch and the median of a source phrase. For the task of cross-domain SVC (i.e., Task 2), we shift the source pitch down by an octave in female-to-male conversion and shift the source pitch up by an octave in male-to-female conversion, respectively.

## E. DETAILS OF THE B02 DECOMPOSED FASTSVC BASELINE SYSTEM

For the acoustic model, we use Tacotron 2 [58] encoder, along with an autoregressive decoder due to its success in [10]. The Tacotron 2 encoder consists of two stacks of one-dimension convolutional layers and a bidirectional long short-term memory (BLSTM) layer. On the other hand, the decoder is an autoregressive network, due to its proven ability in the previous challenge [10]. To implement the autoregressive loop, the previous output is consumed by the first long short-term memory with projection (LSTMP) layer at each time step. The acoustic model predicts the concatenated mel-cepstral coefficients (mcep) and band-aperiodicity (bap), which are used as inputs of the hn-uSFGAN vocoder. For the vocoder, we use HNuSFGAN [59] as is due to its ability to synthesize waveforms outside the training pitch range.

![](images/477790bd7a65d56a45b86515d18c8d4d9ae81a5d2d96c1ffae8b493073eab159.jpg)

![](images/ec23d2c858058c606d76a51d30487517f51b115f302d1aa7b3644f86994f9223.jpg)

(a) Naturalness  
![](images/bb089f9388446ef124c8c5d7d26d1b0522a72f68cf1d2f7e3446311411c791f9.jpg)

![](images/ca3ca0d956c8935ea14b19947c1b5c8916d8ca2d71c249af4873519de047c137.jpg)  
(b) Similarity  
Fig. 10: Scatter plots of scores from Japanese listeners and English listeners.

The network is trained with the SVCC 2023 dataset, along with the large-scale speech dataset VCTK [55], and large-scale singing datasets M4Singer [57], MultiSinger [54], OpenCPOP [53], and NUS-48E [56]. To handle the multilingual datasets, we replace the PPG encoder with HuBERT soft features due to its proven ability in cross-lingual VC [60]. To optimize the acoustic model, we use two loss functions: 1) an L2 reconstruction loss and 2) a subfrequency discriminator, which was introduced in [61], to improve the predicted mcep/bap features. To shift the pitch, we use linear transformation by using the mean-variance transformation.

## F. BREAKDOWN USING DIFFERENT TECHNIQUES

Although we mentioned in Sec. 4.3.2 that the goal of the taxonomy analysis is not to derive meaningful tendencies or scientific differences, we still tried to find certain techniques that contribute to a high performance. In light of this, we created variants of the scatter plot in Figure 1 by coloring each system with the technique used in that system. The results are shown in Figure 12.

We did not find particular trends for the content feature, vocoder, and the use of so-vits-svc. We would like to emphasize that, despite the seeming success of so-vits-svc, SVC systems based on that toolkit did not necessarily perform better. On the other hand, many of the VAE-based systems had high rankings in Task 1, which somehow shows that VAE can be a promising framework for SVC.

![](images/82c74be3490d02989993ae2f0a7a524c839e08e18a26f7d782999fbea68eb387.jpg)  
Fig. 11: Scatter plots of system-level variance from Japanese and English listeners.

## G. DETAILED OBJECTIVE EVALUATION RESULTS AND ANALYSIS

Detailed results of the objective evaluation for each team can be found in Table 5 and Table 6. In general, it is challenging to identify a universally accepted objective measure that correlates strongly with subjective evaluation. This observation is consistent with the findings presented in Table 4 and Table 7. To further assess performance, we conducted linear regression modeling to examine the impact of different objective measures.

For Task 1, we excluded variables that exhibited high collinearity based on variance inflation factors (VIF). However, for Task 2, we included all variables since no strong collinearity was observed among the different factors. Nonetheless, as shown in Table 8 and Table 9, although the R-squared values are relatively high, there is limited consensus across different metrics and listening types. One possible reason for the unsuccessful regression could be the limited sample size used in the analysis. But at the same time, these results emphasize the need for further research to identify effective objective evaluation metrics for the challenging SVC task.

![](images/2f418067f4a92bbd0eed441c607f32cb01ddc0e81fc16c61975206d859bf8207.jpg)

![](images/b7215078b6c0b62187a2a751d4361b362802db91e9eb03c61c7c8ca11d374689.jpg)  
(a) Content feature

![](images/7a2e78c2582afc8e25a6450697c388b2a8602f9945acabd1ca45a94c58396b37.jpg)

![](images/cca704f88d28907401a1c388999e71e0c8d3b78aab8b5ca77421a6c36f646f79.jpg)  
(b) Vocoder

![](images/34de40a7d1e8798be0c4aa4d4c36e40f4591b6d155692f84857f2b18269ac1a2.jpg)

(c) Using VAE or not  
![](images/b317a9e588abe9a6469e43e4f98cda19262a81a0f28078cd555351620ce8b218.jpg)

![](images/3a6edbf2ec41a0847145ee0f8d1a60c622e927849f164988bf19f3947385e7ed.jpg)

![](images/9bc9a83b8ad0bb3f041d95fa412bc9f24d2a432db0f41bf2a0b5acd1f2830327.jpg)  
(d) Based on so-vits-svc or not  
Fig. 12: Scatter plots of naturalness and similarity in tasks 1 and 2 from English listeners, colored on basis of different techniques.

Table 5: Detailed objective evaluation results for each team in Task 1.
<table><tr><td>Team ID</td><td>MCD(↓)</td><td>FORMSE(↓)</td><td>FOCORR(↑)</td><td>CER(Conformer)(↓)</td><td>CER(Whisper)(↓)</td><td>DEmbed(↓)</td><td>UTMOS(↑)</td><td>SSL-MOS(↑)</td></tr><tr><td>B01</td><td>11.856</td><td>70.018</td><td>0.655</td><td>34.8</td><td>23.6</td><td>0.734</td><td>1.595</td><td>0.784</td></tr><tr><td>B02</td><td>10.409</td><td>59.028</td><td>0.664</td><td>31.3</td><td>18.5</td><td>0.454</td><td>2.028</td><td>1.072</td></tr><tr><td>T01</td><td>11.880</td><td>59.165</td><td>0.633</td><td>27.1</td><td>16.2</td><td>0.355</td><td>2.399</td><td>1.162</td></tr><tr><td>T02</td><td>8.524</td><td>56.187</td><td>0.722</td><td>29.8</td><td>16.1</td><td>0.439</td><td>2.345</td><td>1.112</td></tr><tr><td>T03</td><td>9.287</td><td>78.748</td><td>0.599</td><td>38.4</td><td>33.3</td><td>0.419</td><td>1.893</td><td>1.080</td></tr><tr><td>T05</td><td>15.867</td><td>66.427</td><td>0.671</td><td>53.4</td><td>62.0</td><td>0.647</td><td>1.917</td><td>1.275</td></tr><tr><td>T06</td><td>11.206</td><td>54.839</td><td>0.676</td><td>29.0</td><td>18.1</td><td>0.379</td><td>2.526</td><td>1.173</td></tr><tr><td>T07</td><td>9.427</td><td>60.757</td><td>0.680</td><td> 27.7</td><td>15.0</td><td>0.357</td><td>2.420</td><td>1.193</td></tr><tr><td>T08</td><td>9.333</td><td>57.048</td><td>0.716</td><td>28.5</td><td>18.4</td><td>0.446</td><td>2.070</td><td>1.081</td></tr><tr><td>T09</td><td>12.155</td><td>73.416</td><td>0.587</td><td>35.0</td><td>21.4</td><td>0.477</td><td>2.598</td><td>1.145</td></tr><tr><td>T10</td><td>12.307</td><td>65.586</td><td>0.679</td><td>36.0</td><td>30.4</td><td>0.560</td><td>1.573</td><td>0.976</td></tr><tr><td>T11</td><td>9.160</td><td>67.867</td><td>0.671</td><td>28.8</td><td>19.1</td><td>0.428</td><td>2.246</td><td>1.113</td></tr><tr><td>T12</td><td>12.622</td><td>61.391</td><td>0.667</td><td>28.5</td><td>18.3</td><td>0.494</td><td>2.101</td><td>1.149</td></tr><tr><td>T13</td><td>10.111</td><td>68.034</td><td>0.692</td><td>30.0</td><td>18.4</td><td>0.464</td><td>2.228</td><td>1.183</td></tr><tr><td>T14</td><td>9.762</td><td>75.901</td><td>0.686</td><td>28.7</td><td>15.6</td><td>0.448</td><td>2.057</td><td>0.999</td></tr><tr><td>T15</td><td>10.941</td><td>61.391</td><td>0.601</td><td>34.2</td><td>25.3</td><td>0.624</td><td>1.631</td><td>0.963</td></tr><tr><td>T16</td><td>10.299</td><td>55.229</td><td>0.707</td><td> 24.7</td><td>12.6</td><td>0.537</td><td>2.657</td><td>1.201</td></tr><tr><td>T17</td><td>9.454</td><td>62.937</td><td>0.657</td><td>33.3</td><td>23.1</td><td>0.427</td><td>2.082</td><td>1.109</td></tr><tr><td>T18</td><td>14.136</td><td>75.119</td><td>0.616</td><td>30.2</td><td>18.9</td><td>0.515</td><td>2.061</td><td>1.040</td></tr><tr><td>T19</td><td>10.606</td><td>75.214</td><td>0.673</td><td>33.2</td><td>23.8</td><td>0.544</td><td>1.758</td><td>0.979</td></tr><tr><td>T20</td><td>14.229</td><td>99.252</td><td>0.643</td><td>29.9</td><td>16.2</td><td>0.484</td><td>2.313</td><td>0.971</td></tr><tr><td>T21</td><td>12.361</td><td>98.740</td><td>0.611</td><td>31.2</td><td>16.0</td><td>0.469</td><td>2.174</td><td>1.116</td></tr><tr><td>T22</td><td>11.324</td><td>57.878</td><td>0.692</td><td>26.8</td><td>15.4</td><td>0.523</td><td>2.037</td><td>1.048</td></tr><tr><td>T23</td><td>11.536</td><td>57.784</td><td>0.678</td><td>26.8</td><td>14.5</td><td>0.423</td><td> 2.717</td><td>1.323</td></tr><tr><td>T24</td><td>11.730</td><td>94.873</td><td>0.531</td><td>29.7</td><td>19.2</td><td>0.508</td><td>1.578</td><td>0.870</td></tr></table>

Table 6: Detailed objective evaluation results for each team in Task 2.
<table><tr><td rowspan=1 colspan=1>Team ID</td><td rowspan=1 colspan=11>MCD(↓) FORMSE(↓) FOCORR(↑) CER(Conformer)(↓) CER(Whisper)(↓)   $D _ { \mathbf { E m b e d } } ( \downarrow )$  UTMOS(↑) SSL-MOS(↑)</td></tr><tr><td rowspan=1 colspan=1>B01</td><td rowspan=1 colspan=1>12.495</td><td rowspan=1 colspan=2>85.693       0.243</td><td rowspan=1 colspan=2>36.3</td><td rowspan=1 colspan=2>25.0</td><td rowspan=1 colspan=1>0.761</td><td rowspan=1 colspan=2>1.679       1.023</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>B02</td><td rowspan=1 colspan=1>11.835</td><td rowspan=1 colspan=1>51.866</td><td rowspan=1 colspan=1>0.478</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>33.9</td><td rowspan=1 colspan=2>22.7</td><td rowspan=1 colspan=1>0.552</td><td rowspan=1 colspan=1>1.893</td><td rowspan=1 colspan=1>1.092</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T01</td><td rowspan=1 colspan=1>12.218</td><td rowspan=1 colspan=1>52.841</td><td rowspan=1 colspan=1>0.391</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>25.9</td><td rowspan=1 colspan=2>26.7</td><td rowspan=1 colspan=1>0.501</td><td rowspan=1 colspan=1>2.468</td><td rowspan=1 colspan=1>1.405</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T02</td><td rowspan=1 colspan=1>10.278</td><td rowspan=1 colspan=1>64.436</td><td rowspan=1 colspan=1>0.254</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>30.5</td><td rowspan=1 colspan=2>15.5</td><td rowspan=1 colspan=1>0.551</td><td rowspan=1 colspan=1>2.415</td><td rowspan=1 colspan=1>1.223</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T03</td><td rowspan=1 colspan=1>10.608</td><td rowspan=1 colspan=1>64.821</td><td rowspan=1 colspan=1>0.205</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>39.6</td><td rowspan=1 colspan=2>30.1</td><td rowspan=1 colspan=1>0.560</td><td rowspan=1 colspan=1>1.971</td><td rowspan=1 colspan=1>1.242</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T04</td><td rowspan=1 colspan=1>12.317</td><td rowspan=1 colspan=1>63.237</td><td rowspan=1 colspan=1>0.302</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>31.3</td><td rowspan=1 colspan=2>20.2</td><td rowspan=1 colspan=1>0.630</td><td rowspan=1 colspan=1>1.811</td><td rowspan=1 colspan=1>0.979</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T06</td><td rowspan=1 colspan=1>10.651</td><td rowspan=1 colspan=1>82.362</td><td rowspan=1 colspan=1>0.356</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>28.1</td><td rowspan=1 colspan=2>21.4</td><td rowspan=1 colspan=1>0.577</td><td rowspan=1 colspan=1>2.870</td><td rowspan=1 colspan=1>1.792</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T07</td><td rowspan=1 colspan=1>11.034</td><td rowspan=1 colspan=1>58.759</td><td rowspan=1 colspan=1>0.277</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>27.8</td><td rowspan=1 colspan=2>14.6</td><td rowspan=1 colspan=1>0.525</td><td rowspan=1 colspan=1>2.383</td><td rowspan=1 colspan=1>1.220</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T08</td><td rowspan=1 colspan=1>10.188</td><td rowspan=1 colspan=1>66.720</td><td rowspan=1 colspan=1>0.355</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>29.3</td><td rowspan=1 colspan=2>23.4</td><td rowspan=1 colspan=1>0.592</td><td rowspan=1 colspan=1>2.199</td><td rowspan=1 colspan=1>1.379</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T09</td><td rowspan=1 colspan=1>12.448</td><td rowspan=1 colspan=1>69.065</td><td rowspan=1 colspan=1>0.322</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>35.5</td><td rowspan=1 colspan=2>24.5</td><td rowspan=1 colspan=1>0.584</td><td rowspan=1 colspan=1>2.715</td><td rowspan=1 colspan=1>0.969</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T10</td><td rowspan=1 colspan=1>14.236</td><td rowspan=1 colspan=1>63.071</td><td rowspan=1 colspan=1>0.336</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>36.6</td><td rowspan=1 colspan=2>28.3</td><td rowspan=1 colspan=1>0.651</td><td rowspan=1 colspan=1>1.840</td><td rowspan=1 colspan=1>1.282</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T11</td><td rowspan=1 colspan=1>10.642</td><td rowspan=1 colspan=1> 53.160</td><td rowspan=1 colspan=1>0.373</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>29.6</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>20.1</td><td rowspan=1 colspan=1>0.544</td><td rowspan=1 colspan=1>2.159</td><td rowspan=1 colspan=1>1.093</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T12</td><td rowspan=1 colspan=1>13.281</td><td rowspan=1 colspan=1>84.585</td><td rowspan=1 colspan=1>0.351</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>28.5</td><td rowspan=1 colspan=2>16.4</td><td rowspan=1 colspan=1>0.576</td><td rowspan=1 colspan=1>2.084</td><td rowspan=1 colspan=1>1.178</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T13</td><td rowspan=1 colspan=1>11.498</td><td rowspan=1 colspan=1>66.228</td><td rowspan=1 colspan=1>0.358</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>32.5</td><td rowspan=1 colspan=2>21.2</td><td rowspan=1 colspan=1>0.578</td><td rowspan=1 colspan=1>2.424</td><td rowspan=1 colspan=1>1.518</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T14</td><td rowspan=1 colspan=1>11.863</td><td rowspan=1 colspan=1>65.375</td><td rowspan=1 colspan=1>0.248</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1> 27.6</td><td rowspan=1 colspan=2> 15.2</td><td rowspan=1 colspan=1>0.508</td><td rowspan=1 colspan=1>2.076</td><td rowspan=1 colspan=1>1.041</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T15</td><td rowspan=1 colspan=1>13.331</td><td rowspan=1 colspan=1>84.585</td><td rowspan=1 colspan=1>0.284</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>38.8</td><td rowspan=1 colspan=2>29.0</td><td rowspan=1 colspan=1>0.776</td><td rowspan=1 colspan=1>1.986</td><td rowspan=1 colspan=1>1.476</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T16</td><td rowspan=1 colspan=1>10.267</td><td rowspan=1 colspan=1>78.880</td><td rowspan=1 colspan=1>0.368</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>25.8</td><td rowspan=1 colspan=2>15.9</td><td rowspan=1 colspan=1>0.652</td><td rowspan=1 colspan=1>2.964</td><td rowspan=1 colspan=1>1.640</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T17</td><td rowspan=1 colspan=1>10.654</td><td rowspan=1 colspan=1>81.299</td><td rowspan=1 colspan=1>0.281</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>30.2</td><td rowspan=1 colspan=2>28.4</td><td rowspan=1 colspan=1>0.617</td><td rowspan=1 colspan=1>2.540</td><td rowspan=1 colspan=1>1.645</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T18</td><td rowspan=1 colspan=1>13.983</td><td rowspan=1 colspan=1>70.474</td><td rowspan=1 colspan=1>0.260</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>29.1</td><td rowspan=1 colspan=2>19.8</td><td rowspan=1 colspan=1>0.566</td><td rowspan=1 colspan=1>2.416</td><td rowspan=1 colspan=1>1.200</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T19</td><td rowspan=1 colspan=1>13.349</td><td rowspan=1 colspan=1>69.981</td><td rowspan=1 colspan=1>0.386</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>36.6</td><td rowspan=1 colspan=2>31.4</td><td rowspan=1 colspan=1>0.694</td><td rowspan=1 colspan=1>1.785</td><td rowspan=1 colspan=1>1.315</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T20</td><td rowspan=1 colspan=1>14.213</td><td rowspan=1 colspan=1>71.723</td><td rowspan=1 colspan=1>0.288</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>29.0</td><td rowspan=1 colspan=2>21.8</td><td rowspan=1 colspan=1>0.594</td><td rowspan=1 colspan=1>2.576</td><td rowspan=1 colspan=1>1.152</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T22</td><td rowspan=1 colspan=1>12.314</td><td rowspan=1 colspan=1>60.867</td><td rowspan=1 colspan=1>0.252</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>27.1</td><td rowspan=1 colspan=2>15.4</td><td rowspan=1 colspan=1>0.549</td><td rowspan=1 colspan=1>1.966</td><td rowspan=1 colspan=1>1.020</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T23</td><td rowspan=1 colspan=1>12.365</td><td rowspan=1 colspan=1>63.348</td><td rowspan=1 colspan=1>0.264</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1> 27.2</td><td rowspan=1 colspan=2>15.3</td><td rowspan=1 colspan=1>0.534</td><td rowspan=1 colspan=1>2.675</td><td rowspan=1 colspan=1>1.331</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>T24</td><td rowspan=1 colspan=1>13.236</td><td rowspan=1 colspan=1>90.349</td><td rowspan=1 colspan=1>-0.013</td><td rowspan=1 colspan=2>34.9</td><td rowspan=1 colspan=2>28.0</td><td rowspan=1 colspan=1>0.585</td><td rowspan=1 colspan=1>1.457</td><td rowspan=1 colspan=1>1.037</td><td rowspan=1 colspan=1></td></tr></table>

Table 7: Pearson correlation between objective and subjective metrics. Red highlights indicate the highest correlation with corresponding subjective metrics among the objective metrics. CER metric refers to Conformer-based speech recognition results, while CER+ refers to Whisper results. Significance levels are shown by \*.
<table><tr><td>Sub. Score</td><td>Listener</td><td>MCD</td><td>FORMSE</td><td>FOCORR</td><td>CER</td><td>CER+</td><td> $D _ { \mathbf { E m b e d } }$ </td><td>UTMOS</td><td> SSL-MOS</td></tr><tr><td>Task 1 MOS</td><td>JPN ENG</td><td>-0.33 -0.28</td><td>-0.23 -0.15</td><td> $0 . 4 1 ^ { \ast \ast }$  0.39*</td><td> $- 0 . 5 7 ^ { \ast \ast \ast \ast }$   $- 0 . 5 5 ^ { \ast \ast \ast \ast }$ </td><td> $- 0 . 5 8 ^ { * * * }$  -0.57***</td><td> $- 0 . 6 8 ^ { \ast \ast \ast \ast }$  -0.36*</td><td> $0 . 8 2 ^ { * * * }$  0.66***</td><td>0.58*** 0.30</td></tr><tr><td>Task 1 SIM</td><td>JPN ENG</td><td>-0.59*** -0.43**</td><td>-0.19 -0.16</td><td>0.27 0.27</td><td>-0.51** -0.41**</td><td>-0.47**  $- 0 . 4 0 ^ { * * }$ </td><td>-0.89***  $- 0 . 4 6 ^ { * * }$ </td><td>0.51** 0.37*</td><td>0.35* 0.04</td></tr><tr><td>Task 2 MOS</td><td>JPN ENG</td><td>-0.39* -0.37*</td><td>-0.37* -0.10</td><td>0.37* 0.10</td><td>-0.71*** -0.65***</td><td>-0.77*** -0.75***</td><td>-0.64*** -0.38*</td><td>0.69*** 0.59***</td><td>0.18 0.14</td></tr><tr><td>Task 2 SIM</td><td>JPN ENG</td><td>-0.30 -0.23</td><td>-0.69*** -0.20</td><td>0.17 -0.26</td><td>-0.35* -0.14</td><td>-0.53*** -0.25</td><td>-0.71*** -0.27</td><td>-0.06 -0.19</td><td>-0.36* -0.32</td></tr></table>

Table 8: Task 1 linear regression models over subjective metrics with objective metrics as inputs. Highlights in orange are coefficients with statistical significance. CER metric refers to Conformerbased speech recognition results.
<table><tr><td>Sub. Score Listener</td><td colspan="2">Task1MOS</td><td colspan="2">Task 1 SIM</td></tr><tr><td></td><td>JPN</td><td>ENG</td><td>JPN</td><td>ENG</td></tr><tr><td>Intercept</td><td>3.211***</td><td>-3.227</td><td>-1.143</td><td>2.478*</td></tr><tr><td>MCD</td><td>-0.266</td><td>-0.094</td><td>-0.024</td><td>-0.034</td></tr><tr><td>FORMSE</td><td>0.002</td><td>0.016</td><td>0.010</td><td>0.002</td></tr><tr><td>FOCORR</td><td>1.196</td><td>4.122</td><td>4.435*</td><td>1.004</td></tr><tr><td>CER</td><td>-1.757e-4</td><td>-0.037</td><td>-0.021</td><td>-0.005</td></tr><tr><td>DEmbed</td><td>-2.422***</td><td>2.637</td><td>-1.758</td><td>-0.540</td></tr><tr><td>UTMOS</td><td>-0.054</td><td>1.531***</td><td>1.241***</td><td>0.104</td></tr><tr><td> $R ^ { 2 }$ </td><td>0.855</td><td>0.634</td><td>0.794</td><td>0.332</td></tr><tr><td>Adjust  $R ^ { 2 }$ </td><td>0.807</td><td>0.511</td><td>0.726</td><td>0.109</td></tr><tr><td>F Significance</td><td>&lt;le-3</td><td>0.003</td><td>&lt;1e-3</td><td>0.237</td></tr></table>

Significance Levels: \*\*\*p <0.01, \*\*p <0.05, \*p <0.1

Table 9: Task 2 linear regression models over subjective metrics with objective metrics as inputs. Highlights in orange are coefficients with statistical significance. CER metric refers to Conformerbased speech recognition results, while CER+ refers to Whisper results.
<table><tr><td rowspan="2">Sub. Score Listener</td><td colspan="2">Task1MOS</td><td colspan="2">Task1 SIM</td></tr><tr><td>JPN</td><td>ENG</td><td>JPN</td><td>ENG</td></tr><tr><td>Intercept</td><td>3.376**</td><td>3.702</td><td>4.930***</td><td>4.771***</td></tr><tr><td>MCD</td><td>0.138</td><td>-0.071</td><td>-0.033</td><td>-0.068</td></tr><tr><td>FORMSE</td><td>0.006</td><td>0.002</td><td>-0.006</td><td>-0.005</td></tr><tr><td>FOCORR</td><td>2.392</td><td>-0.571</td><td>0.652</td><td>-0.884</td></tr><tr><td>CER</td><td>0.049</td><td>-0.006</td><td>0.018</td><td>-0.014</td></tr><tr><td>CER+</td><td>-0.099***</td><td>-0.085**</td><td>-0.030**</td><td>-0.002</td></tr><tr><td>DEmbed</td><td>-5.179**</td><td>0.690</td><td>-2.517***</td><td>0.230</td></tr><tr><td>UTMOS</td><td>0.609*</td><td>0.683</td><td>-0.363**</td><td>-0.154</td></tr><tr><td>SSL-MOS</td><td>0.501</td><td>-0.068</td><td>0.086</td><td>-0.235</td></tr><tr><td>R²</td><td>0.887</td><td>0.678</td><td>0.828</td><td>0.343</td></tr><tr><td>Adjust R²</td><td>0.827</td><td>0.506</td><td>0.736</td><td>-0.007</td></tr><tr><td>F Significance</td><td>&lt;1e-3</td><td>0.011</td><td>&lt;1e-3</td><td>0.488</td></tr></table>

Significance Levels: \*\*\*p <0.01, \*\*p <0.05, \*p <0.1