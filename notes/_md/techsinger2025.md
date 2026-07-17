# TechSinger: Technique Controllable Multilingual Singing Voice Synthesis via Flow Matching

Wenxiang Guo, Yu Zhang, Changhao Pan, Rongjie Huang, Li Tang, Ruiqi Li, Zhiqing Hong, Yongqi Wang, Zhou Zhao\*

Zhejiang University

{guowx314,yuzhang34,panch,zhaozhou}@zju.edu.cn

## Abstract

Singing voice synthesis has made remarkable progress in generating natural and high-quality voices. However, existing methods rarely provide precise control over vocal techniques such as intensity, mixed voice, falsetto, bubble, and breathy tones, thus limiting the expressive potential of synthetic voices. We introduce TechSinger, an advanced system for controllable singing voice synthesis that supports fve languages and seven vocal techniques. TechSinger leverages a fow-matching-based generative model to produce singing voices with enhanced expressive control over various techniques. To enhance the diversity of training data, we develop a technique detection model that automatically annotates datasets with phoneme-level technique labels. Additionally, our prompt-based technique prediction model enables users to specify desired vocal attributes through natural language, offering fne-grained control over the synthesized singing. Experimental results demonstrate that TechSinger signifcantly enhances the expressiveness and realism of synthetic singing voices, outperforming existing methods in terms of audio quality and technique-specifc control.

Code — https://github.com/gwx314/TechSinger Demo — https://tech-singer.github.io

## Introduction

Singing voice synthesis (SVS) aims to produce high-fdelity vocal performances that capture the nuances of human singing, including pitch, pronunciation, emotional expression, and vocal techniques. This feld has attracted considerable attention due to its potential to revolutionize music creation and expand the boundaries of artistic expression. In recent years, rapid advancements in deep learning and generative models have driven substantial progress in singing voice synthesis (Resna and Rajan 2023; Liu et al. 2022; Huang et al. 2022; Kim et al. 2023; Hong et al. 2023).

As singing voice synthesis technology advances, realworld applications, such as personalized virtual singers, content creation for multimedia platforms, and music production tools, highlight the growing need for controllable singing synthesis systems. However, challenges remain in achieving fne-grained control over specifc vocal techniques during synthesis. Techniques like vibrato, breathy, and other stylistic nuances require precise manipulation to elevate the artistic expressiveness of synthesized singing voices. While recent algorithms have enabled accurate reproduction of acoustic features like pitch and timbre (Kumar et al. 2021), further advancements are needed to integrate detailed control over vocal techniques. This capability is essential for meeting the personalized and creative demands of modern music production, offering artists and creators more expressive and versatile tools for their work.

Although the task of technique-controllable singing voice synthesis holds great promise to revolutionize how we create and interact with vocal performances, it faces several signifcant challenges: 1) Most existing SVS datasets, like M4Singer (Zhang et al. 2022a) and OpenCPOP (Wang et al. 2022), focus on basic features such as pitch and emotion but lack detailed annotations for singing techniques. Although Gtsinger (Zhang et al. 2024c) provides a dataset with several technique annotations, such datasets are still relatively rare. The absence of annotations for techniques limits models’ ability to perform singing techniques. 2) Achieving fnegrained control over various singing techniques remains a core challenge. While many studies have advanced expressive singing voice synthesis by controlling features like intensity, vibrato, and breathy, they still face limitations in fnely controlling multiple complex vocal techniques. Precisely modeling and reproducing various techniques while maintaining natural pitch and timbre variation is a current research focus. 3) Utilizing the prompts for more convenient and intuitive control of singing voice synthesis based on fne-grained phoneme-level annotations is an innovative research direction (Wang et al. 2024). The prompt mechanism allows users to instruct the model on the desired singing style and techniques using natural language, lowering the technical barrier and enhancing user experience. However, designing effective prompt representations, training models to understand and respond to these prompts, and achieving fexible technique control while ensuring high-quality generated singing voices require further research and practice.

To address these challenges, we employ various strategies. Firstly, we tackle the scarcity of technique-annotated datasets by training a technique detector to automatically annotate technique information in open-source singing voice data. Secondly, we introduce the frst fow-matchingbased singing voice synthesis, enabling fne-grained control of multiple singing techniques and enhancing generated singing voices’ realism and artistic expressiveness. To accurately model the complex relationship between pitch variations and technique expressions, we also use a fowmatching strategy to predict pitch. Lastly, we leverage pretrained language models GPT-4o to construct comprehensible prompts and train a technique predictor, allowing users to easily specify desired singing styles and techniques through natural language input, thereby simplifying the operational process, enhancing user experience, and further promoting the development of personalized and customized music creation. TechSinger achieves the best results, with subjective MOS 3.89 / 4.10 in terms of the quality and technique-expressive of the singing voice generation.

In summary, this paper makes the following signifcant contributions to the feld of singing voice synthesis:

• We introduce TechSinger, the frst multi-lingual singing voice synthesis model via fow matching that achieves fne-grained control over multiple techniques.

• To tackle the challenge of limited technique-annotated datasets, we develop an automatic technique detector for annotating singing techniques in open-source data.

• We unveil the Flow Matching Pitch Predictor (FMPP) and the Classifer-Free Guidance Flow Matching Mel-Spectrogram Postnet (CFGFMP) to improve quality.

• We leverage GPT-4o to create a prompt-based singing dataset and, based on this dataset, propose a technique predictor that allows for controlling singing techniques through natural language prompts.

• Experiments show that our model excels in generating high-quality, technique-controlled singing voices.

## Related Works

## Singing Voice Synthesis

Singing Voice Synthesis (SVS) has advanced signifcantly with deep learning, aiming to generate high-quality singing from musical scores and lyrics. Early models like XiaoiceSing (Lu et al. 2020) and DeepSinger (Ren et al. 2020b) utilize non-autoregressive and feed-forward transformers to synthesize singing voice. VISinger (Zhang et al. 2022b) employs the VITS (Kim, Kong, and Son 2021) architecture for end-to-end SVS. GANs have also been used for high-fdelity voice synthesis (Wu and Luan 2020; Huang et al. 2022), and DiffSinger (Liu et al. 2022) introduces diffusion for improved mel-spectrogram generation. Despite these advancements, precise control over singing techniques remains a challenge, which is essential for enhancing artistic expressiveness. Controllable SVS focuses on managing aspects like timbre, emotion, style, and techniques. Existing works often target specifc controls, such as Muse-SVS (Kim et al. 2023) for pitch and emotion, StyleSinger (Zhang et al. 2024a) and TCSinger (Zhang et al. 2024b) for style transfer, and models for vibrato control (Liu et al. 2021; Song et al. 2022; Ikemiya, Itoyama, and Okuno 2014). However, we advance technique controllable SVS by enabling control over seven techniques across fve languages.

## Prompt-guided Voice Generation

In terms of voice generation, previous controls rely on texts, scores, and feature labels. Prompt-based control is emerging as a simpler, more intuitive alternative and has achieved great success in text, image, and audio generation tasks (Brown et al. 2020; Ramesh et al. 2021; Kreuk et al. 2022) In speech generation, PromptTTS (Guo et al. 2023) and InstructTTS (Yang et al. 2023) use text descriptions to guide synthesis, offering precise control over style and content. In singing voice generation, Prompt-Singer (Wang et al. 2024) uses natural language prompts to control attributes like the singer’s gender and volume but lacks advanced technique control. This paper addresses this gap by integrating multiple techniques into prompt-based control, allowing for more sophisticated and expressive singing voice generation.

## Flow Matching Generative Models

Flow matching (Lipman et al. 2022) is an advanced generative modeling technique that optimizes the mapping between noise distributions and data samples by ensuring a smooth transport path, reducing sampling complexity. It has signifcantly improved audio generation tasks. Voicebox (Le et al. 2024) uses fow matching for high-quality text-tospeech synthesis, noise removal, and content editing. Audiobox (Vyas et al. 2023) leverages fow matching to enhance multi-modal audio generation with better controllability and effciency. Matcha-TTS (Mehta et al. 2024) applies optimal-transport conditional fow matching for highquality, fast, and memory-effcient text-to-speech synthesis. VoiceFlow (Guo et al. 2024) utilizes rectifed fow matching to generate superior mel-spectrograms with fewer steps. Inspired by these successes, we use fow matching for controllable singing voice synthesis to boost quality and effciency.

## Preliminary: Rectifed Flow Matching

Firstly, we introduce the preliminaries of the fow matching generative model (Liu, Gong et al. 2022). When constructing a generative model, the true data distribution is $q ( x _ { 1 } )$ which we can sample, but whose density function is inaccessible. Suppose there is a probability path $p _ { t } ( x _ { t } )$ , where $x _ { 0 } \sim p _ { 0 } ( x )$ is a known simple distribution (such as a standard Gaussian distribution), and $x _ { 1 } \sim p _ { 1 } ( x )$ approximates the realistic data distribution. The goal of fow matching is to directly model this probability path, which can be expressed in the form of an ordinary differential equation (ODE):

$$
\mathrm { d } x = u ( x , t ) \mathrm { d } t , t \in [ 0 , 1 ] ,\tag{1}
$$

where u represents the target vector feld, and t represents the time position. If the vector feld u is known, we can obtain the realistic data through reverse steps. We can regress the vector feld u using a vector feld estimator $v ( \cdot )$ with the fow matching objective:

$$
\mathcal { L } _ { \mathrm { F M } } ( \theta ) = \mathbb { E } _ { t , p _ { t } ( x ) } \left\| v ( x , t ; \theta ) - u ( x , t ) \right\| ^ { 2 } ,\tag{2}
$$

where $p _ { t } ( x )$ is the distribution of x at timestep t. To guide the regression by incorporating a condition $c ,$ we can use the conditional fow matching objective (Lipman et al. 2022):

$$
\mathcal { L } _ { \mathrm { C F M } } ( \theta ) = \mathbb { E } _ { t , p _ { 1 } ( x _ { 1 } ) , p _ { t } ( x | x _ { 1 } ) } \left\| v ( x , t | c ; \theta ) - u ( x , t | x _ { 1 } , c ) \right\| ^ { 2 } ,\tag{3}
$$

Flow matching proposes using a straight path to transform from noise to data. We adopt the linear interpolation schedule between the data $x _ { 1 }$ and a Gaussian noise sample $x _ { 0 }$ to get the sample $x _ { t } = ( 1 - t ) x _ { 0 } + t x _ { 1 }$ . Therefore, the conditional vector feld is $u ( x , t \vert x _ { 1 } , c ) = x _ { 1 } - x _ { 0 } ,$ , and the rectifed fow matching (RFM) loss used in gradient descent is:

$$
\left\| v ( x , t | c ; \theta ) - ( x _ { 1 } - x _ { 0 } ) \right\| ^ { 2 } ,\tag{4}
$$

If the vector feld u can be obtained, we can generate realistic data by propagating sampled Gaussian noise through various ODE solvers at discrete time steps. A common approach for the reverse fow is the Euler ODE:

$$
x _ { t + \epsilon } = x + \epsilon v ( x , t | c ; \theta ) .\tag{5}
$$

where ϵ is the step size. In this work, we use the notes, lyrics, and technique as condition c, while the data $x _ { 1 }$ is fundamental frequencies (F0) or mel-spectrograms.

## TechSinger

In this section, we outline the overall framework of TechSinger, followed by detailed descriptions of its key components, including the fow matching pitch predictor, classifer-free fow matching postnet, technique detector, and technique predictor. We conclude with an explanation of TechSinger’s two-stage training and inference process.

## Overview

The architecture of TechSinger is illustrated in Figure 1. Initially, the phoneme encoder processes the lyrics while the note encoder captures the musical rhythm by encoding note pitches, note durations, and note types. Technique information is provided by encoding a sequence of techniques, and for more precise control over the singing style, a technique predictor is utilized, which generates corresponding technique sequences from the natural language prompt. The technique embeddings, along with the musical information, are then used to predict durations and extend to produce frame-level intermediate features $E _ { p } .$ The fow matchingbased model employs $E _ { p }$ as the condition to generate fundamental frequencies (F0). Subsequently, the coarse mel decoder predicts coarse mel-spectrograms. Finally, the fow matching-based postnet refnes these predictions to generate high-quality mel-spectrograms. The process concludes with the use of HiFi-GAN vocoder (Kong, Kim, and Bae 2020), which converts the mel-spectrograms into audio signals.

## Flow Matching Pitch Predictor

Reconstructing fundamental frequencies (F0) using only L1 loss makes it diffcult to model the complex mapping between different techniques and F0. To precisely model the pitch contour variations across different techniques, we introduce the Flow Matching Pitch Predictor (FMPP). The fundamental frequency (F0) can be regarded as onedimensional continuous data. The corresponding condition c is the combination features $E _ { p }$ of the music score and technique sequence, and the sampled $x _ { 1 }$ is the F0 extracted by open-source tool RMVPE (Wei et al. 2023) as the target $f 0 _ { g }$

Inspired by Lipman et al. (2022), we perform linear interpolation between a F0 sample $x _ { 1 } = f 0 _ { g }$ and Gaussian noise $x _ { 0 }$ to create a conditional probability path $x _ { t } = ( 1 - t ) x _ { 0 } + t x _ { 1 }$ We then use the vector feld estimator $v _ { p }$ to predict the vector feld and train it using the $\boldsymbol { L _ { p f l o w } }$ loss:

$$
\underset { \theta } { \mathop { \operatorname* { m i n } } } \mathbb { E } _ { t , p _ { 1 } ( { \boldsymbol { x } } _ { 1 } | c ) , p _ { 0 } ( { \boldsymbol { x } } _ { 0 } ) } \left\| { \boldsymbol { v } } _ { p } ( { \boldsymbol { x } } , t | c ; \theta ) - ( { \boldsymbol { x } } _ { 1 } - { \boldsymbol { x } } _ { 0 } ) \right\| ^ { 2 }\tag{6}
$$

## CFG Flow Matching Postnet

During the frst stage, the mel-spectrogram decoder primarily leverages simple losses $( \mathrm { e . g . }$ , L1 or L2) to reconstruct the generated mel-spectrograms. Following FastSpeech2 (Ren et al. 2020a), we combine pitch and technique features as inputs and employ stacked FFT (Feed Forward Transformer) blocks with L2 loss for generation training:

$$
L _ { m e l } = \left\| m e l _ { p } - m e l _ { g } \right\| ^ { 2 } ,\tag{7}
$$

However, the generator optimized under the assumption of an unimodal distribution yields mel-spectrograms that lack naturalness and diversity. To further enhance the quality and expressiveness of the mel-spectrograms, we adopt the CFG fow matching mel postnet (CFGFMP). In this work, we utilize the coarsely generated mel-spectrograms $m e l _ { p }$ and the combined pitch and technique features $E _ { m }$ as conditioning information c to guide the training and generation of optimized mel-spectrograms $m e l _ { g }$ . The $L _ { m f l o w }$ loss is analogous to the $\boldsymbol { L _ { p f l o w } }$ loss, as shown in equation 6.

For the reverse process, we randomly sample noise and use the Euler solver to generate samples. To further control the quality of the generated singing voice and its alignment with the intended technique, we implement the classiferfree guidance (CFG) strategy. Specifcally, we introduce an unconditional label 2 alongside the conditional labels {0, 1}. During the frst two stages, we randomly drop the technique labels for entire phrases or partial phonemes at a rate of 0.1. During sampling, we modify the vector feld as follows:

$$
v _ { \mathrm { C F G } } ( x , t | c ; \theta ) = \gamma v _ { m } ( x , t | c ; \theta ) + ( 1 - \gamma ) v _ { m } ( x , t | \mathcal { D } ; \theta ) ,\tag{8}
$$

where $\gamma$ is the classifer free guidance scale. Additionally, since the technique detector output contains errors, this random drop approach ensures the generative model doesn’t blindly trust the labels, to enhance the robustness of the model. For the pseudo-code of the algorithm, please refer to Algorithm 1 and Algorithm 2 provided in Appendix B.1.

## Technique Predictor

For controllable singing synthesis, such as timbre and emotion, many approaches use deterministic labels or corresponding audio to control the generation (Liu et al. 2022; Zhang et al. 2024a). We use natural language as a more intuitive and convenient means to control singing techniques.

However, open-source datasets don’t provide corresponding prompts for each sample. Therefore, we devise a method to generate descriptions. Unlike Prompt-Singer (Wang et al. 2024), which focuses on simple controls like gender, vocal range, and volume, we need to control the singing techniques. We incorporate the singer’s identity (e.g., Alto,

![](images/0dbcd3f667ecaebebd5e8a721efaae4d5de5383cf3600f0ddc74b651d5996e2f.jpg)  
Figure 1: The overall architecture of TechSinger. In Figure (a), the technique predictor can predict technique sequences with natural language prompts. The fow matching pitch predictor (FMPP) conditions on the expanded input encoding $\bar { E _ { p } }$ to generate the F0 sequences. The mel decoder generates the coarse mel-spectrogram. The vector feld estimator infers the vector feld $v _ { m }$ In Figure (b), $v _ { m }$ is used to fow the standard Gaussian noise into a fne mel-spectrogram via an ODE solver. In Figure (c), the input of the technique predictor is prompt, note, and lyrics. The text encoder is a pre-trained language model.

Tenor), singing techniques, and language into prompt statements to annotate each sample. First, we collect the singer identity information and the global technique labels from the dataset. Then, we use GPT-4o to generate synonyms for each singer’s identity and singing technique. We create over 60 prompt templates, each containing placeholders for the song’s global technique label, language, and identity. We randomly select these templates and fll in the corresponding synonyms of techniques, identities, and languages to form prompt descriptions for each item. We provide the prompt templates and keywords in the appendix A.1.

As shown in Figure 1(c), our technique predictor comprises two components: a frozen natural language encoder for extracting semantic features and a technique decoder. For the natural language encoder, we evaluate both BERT (Devlin et al. 2018) and FLAN-T5 (Chung et al. 2022) encoders. For the technique decoder, we inject semantic conditions through cross-attention transformers, allowing the model to integrate linguistic cues more effectively. Finally, several classifcation heads are added to perform multi-task, multilabel classifcation for different techniques. Singing techniques are classifed into three categories: mixed-falsetto and intensity, and four binary categories: breathy, bubble, vibrato, and pharyngeal. The glissando technique can be identifed from the music score by determining if a word corresponds to multiple notes.The $L _ { \mathrm { t e c h } }$ classifcation loss is:

$$
\begin{array} { r l } & { L _ { \mathrm { C E } } ^ { ( i ) } = - \displaystyle \sum _ { k = 1 } ^ { 3 } y _ { k } ^ { ( i ) } \log ( p _ { k } ^ { ( i ) } ) } \\ & { L _ { \mathrm { B C E } } ^ { ( j ) } = - \left[ y ^ { ( j ) } \log ( p ^ { ( j ) } ) + ( 1 - y ^ { ( j ) } ) \log ( 1 - p ^ { ( j ) } ) \right] } \end{array}\tag{9}
$$

$$
L _ { \mathrm { t e c h } } = \sum _ { i = 1 } ^ { 2 } L _ { \mathrm { C E } } ^ { ( i ) } + \sum _ { j = 1 } ^ { 4 } L _ { \mathrm { B C E } } ^ { ( j ) }\tag{10}
$$

where $L _ { \mathrm { C E } } ^ { ( i ) }$ represents the cross-entropy loss for the i-th three-class technique group, and $L _ { \mathrm { B C E } } ^ { ( j ) }$ represents the binary cross entropy loss for the j-th binary technique group.

## Technique Detector

Due to the scarcity of technique-labeled singing voice synthesis datasets and the cost and complexity of annotating, we train a singing technique detector to obtain phone-level technique labels. We can also annotate the glissando technique sequence by the same rule as the technique predictor.

As shown in Figure 2, we start by extracting features from the audio, including the mel-spectrogram, fundamental frequency (F0), and other variances features (e.g., energy, and breathiness). These features are encoded and combined as the input feature. We then pass them through a U-Net architecture to extract frame-level intermediate features. To capture the high-level audio features, we utilize the Squeezeformer (Kim et al. 2022) network, one of the most popular ASR models. Inspired by ROSVOT (Li et al. 2024), rather than just using simple averaging or median operations to obtain phoneme-level audio features, we employ a weight prediction average approach. Suppose the frame-level output features are $\mathbf { \bar { \boldsymbol { E } } } _ { f } \ \in \ \mathbb { R } ^ { T \times C }$ , where T is the number of frames and C is the number of channels. We predict weights $W _ { f } = \sigma ( E _ { f } W _ { \mathrm { \scriptscriptstyle A } } )$ using a linear layer and the sigmoid operation, where $W _ { \mathrm { A } } \in \mathbb { R } ^ { C \times N }$ , N is the number of heads, and $W _ { f } \in \mathbb { R } ^ { T \times N }$ . We then apply the weights to element-wise multiply $E _ { f }$ to obtain weighted features $E _ { w f } = E _ { f } \odot W _ { f }$ Assume that phone i corresponds to a sequence starting from frame $j$ with a length of k. we perform a weighted average method across the frame-level embeddings to obtain the fnal phoneme-level features $E _ { w p } \mathrm { . }$

![](images/e545d7d4888974927276c335e149eecc39a382e70190a7638001ed27b65d636c.jpg)  
Figure 2: The architecture of the technique detector.

$$
E _ { w p } ^ { i } = { \frac { \sum _ { t = 1 } ^ { k } E _ { w f } ^ { i + j + t } } { \sum _ { t = 1 } ^ { k } W _ { f } ^ { i + j + t } } }\tag{11}
$$

where $E _ { w p } \in \mathbb { R } ^ { L \times C \times N }$ , L is the length of phones. Next, we average different heads to get the fnal phoneme-level features $\overline { { z } } \in \mathbb { R } ^ { L \times C }$ . Finally, we also use cross-entropy (CE) loss $L _ { p }$ to optimize the multi-task, multi-label technique classifcation task like the technique predictor.

## Training and Inference Procedures

The training process of TechSinger comprises two stages. During the frst stage, we optimize the entire model, excluding the post-processing fow-matching network, and use gradient descent to minimize the $L _ { 1 }$ loss:

$$
L _ { 1 } = L _ { p f l o w } + L _ { m e l } + L _ { d u r }\tag{12}
$$

where $L _ { p f l o w } , L _ { m e l }$ , and $L _ { d u r }$ represent the F0 fow matching, mel-spectrogram, and duration losses, respectively. During the second stage, we freeze the components trained in the frst phase and optimize the classifer-free fow matching postnet $( L _ { m f l o w } )$ using adding feature $E _ { m }$ of the predicted fundamental frequency, coarse mel-spectrogram, and technique encoding as the condition. During the inference generation process, we can get the technique sequence based on input or prompt statements, which are then combined with lyrics and notes to generate a coarse mel-spectrogram. Subsequently, the fow-matching network refnes this coarse mel-spectrogram to produce the fnal output.

## Experiments

## Experimental Setup

Dataset and Process Current singing synthesis datasets typically lack the diverse and detailed technique labels necessary for training high-quality models. We use the GTSinger dataset (Zhang et al. 2024c), focusing on its Chinese, English, Spanish, German, and French subsets. Additionally, we collect and annotate a 30-hour Chinese dataset with two singers and four technique annotations (e.g., intensity, mixed-falsetto, breathy, bubble) at the phone and sentence levels. Additionally, to further expand the dataset, we use a trained technique predictor and glissando judgment rule to annotate the M4Singer dataset at the phoneme level, which is used under the CC BY-NC-SA 4.0 license. Finally, we randomly select 804 segments covering different singers and techniques as a test set. The audio used for training has a sample rate of 48 kHz, with a window size of 1024, a hop size of 256, and 80 mel bins for the extracted mel-spectrograms. Chinese lyrics are phonemicized with pypinyin, English lyrics follow the ARPA standard, while Spanish, German, and French lyrics are phonemicized according to the Montreal Forced Aligner (MFA) standard.

Implementation Details In this experiment, the number of training steps for the F0 and Mel vector feld estimator is 100 steps. Their architectures are based on non-causal WaveNet architecture (van den Oord et al. 2016). The number of the technique detector Squeezeformer layers and the technique predictor Transformer layers are both 2. In the frst stage, training is performed for 200k steps with an NVIDIA 2080 Ti GPU, and in the second stage, for 120k steps. We train the technique detector and predictor for 120k and 80k steps. Further details are provided in the appendix B.2.

Evaluation Details For technique-controllable SVS experiments, we use both subjective and objective evaluation metrics. For objective evaluation, we use F0 Frame Error (FFE) to assess the accuracy of F0 prediction and Mean Cepstral Distortion (MCD) to measure the quality of the melspectrograms. For subjective evaluation, we use MOS-Q to assess the quality and naturalness of the audio and MOS-C to evaluate the expressiveness of the technique control. We use objective metrics precision, recall, F1, and accuracy to evaluate the technique predictor and the technique detector. More details are provided in the appendix D.2.

Baseline Models In this section, we compare our approach with state-of-the-art singing voice synthesis models. However, due to the limitations of current datasets, existing singing voice synthesis models are unable to control the techniques of the generation singing audio. Therefore, we augment these baseline systems with a phoneme-level technique embedding layer to enable technique control. The baseline systems we compared are as follows: 1) GT: The ground truth audio sample; 2) GT (vocoder): The original audio is converted to mel-spectrograms and then synthesized back to audio using the HiFi-GAN vocoder; 3) DiffSinger (Liu et al. 2022): A diffusion-based singing voice synthesis model; 4) VISinger2 (Zhang et al. 2022c): An end-to-end high-fdelity singing voice synthesis model; 5) StyleSinger (Zhang et al. 2024a): A style-controllable singing voice synthesis system; 6) TechSinger: The foundational singing voice synthesis system proposed in this paper.

<table><tr><td>Method</td><td>MOS-Q ↑</td><td>MOS-C ↑</td><td>FFE↓</td><td>MCD↓</td></tr><tr><td>Refernece</td><td> $4 . 5 4 \pm 0 . 0 5$ </td><td></td><td>-</td><td>1</td></tr><tr><td>Reference (vocoder)</td><td> $4 . 1 5 \pm 0 . 0 6$ </td><td> $4 . 3 0 \pm 0 . 0 9$ </td><td>0.034</td><td>0.919</td></tr><tr><td>DiffSinger</td><td> $3 . 5 9 \pm 0 . 0 7$ </td><td> $3 . 8 4 \pm 0 . 0 8$ </td><td>0.255</td><td>3.897</td></tr><tr><td>VISinger2</td><td> $3 . 5 2 \pm 0 . 0 5$ </td><td> $3 . 8 5 \pm 0 . 1 1$ </td><td>0.296</td><td>3.944</td></tr><tr><td>StyleSinger</td><td> $3 . 6 9 \pm 0 . 0 9$ </td><td> $3 . 9 3 \pm 0 . 0 8$ </td><td>0.328</td><td>3.981</td></tr><tr><td>TechSinger (ours)</td><td> ${ \bf 3 . 8 9 \pm 0 . 0 7 }$ </td><td> ${ \bf 4 . 1 0 \pm 0 . 0 8 }$ </td><td>0.245</td><td>3.823</td></tr></table>

Table 1: Technique controllable singing voice synthesis performance comparison with different systems. We employ MOS-Q and MOS-C for subjective measurement and use FFE and MCD for objective measurement.

![](images/d5aed698292527d029b393135b96c73be1d942467804e6ef812f61c5802243c3.jpg)  
(a) GT

![](images/1c000909c4099000ead6d14d5d3a2d3b99ee0e8c17031dd0436123c39a336105.jpg)  
(b） DiffSinger

![](images/5eea717154696006e4e29391da804b996375533c7c214bfde207217c779fdca6.jpg)  
(c） VISinger2

![](images/35beaf0b386a1d821ae59915897413ced051dbd0b6d5268baac26860987bbf92.jpg)  
(d） StyleSinger

![](images/5daff2ac6bd7718b4f0c872069eac71dc7f233f4b8b6defaef400b9e181595e0.jpg)  
(e） TechSinger  
Figure 3: Visualization of the mel-spectrograms and pitch contour of the ground-truth and results of different SVS systems.

## Main Results

Singing Voice Synthesis As shown in the Table 1, we can draw the following conclusions: (1) In terms of objective metrics, our FFE and MCD values are the lowest, which demonstrates that our TechSinger, through fow matching strategies, can better model pitch and mel-spectrograms under different singing techniques. (2) On the subjective metric MOS-Q, our TechSinger shows higher quality than other baseline models, indicating that our model generates audio with superior quality. Similarly, on the subjective metric MOS-C, our model also outperforms other models, proving that our generation model can faithfully generate corresponding singing voices based on technique conditions. This can be observed from Figure 3, where the F0 generated by our model exhibits more variation and details compared to the relatively fat F0 of other models. Additionally, our melspectrogram is closer to the ground truth mel-spectrograms, showcasing rich details in frequency bins between adjacent harmonics and high-frequency components. The above results demonstrate that our controllable singing voice generation model surpasses other models in terms of both quality and expressiveness in controlling technique generation.

Furthermore, to examine the technique controllability of our model, we present mel-spectrograms and F0 results for the same segments under different technique conditions. As shown in Figure 4, Figure (a) represents the control group without any technique, and Figure (b) displays the result for the bubble, showing more pronounced changes in F0 and mel-spectrograms with a stuttering effect, effectively refecting the ”cry-like” tone. Figure (c) shows the strong intensity, which appears brighter compared to the control group, enhancing the resonance and intensity of the singing. Figure (d) is the breathy tone result, where harmonics are less distinct and there is more noise, due to the vocal cords not fully closing as air passes through them, causing the breathy sound. From the fgures, it is evident that our generated melspectrograms can accurately understand and generate features corresponding to different techniques. More visualization results can be found in the Appendix D.3

<table><tr><td>Method</td><td>MOS-Q ↑</td><td>MOS-C↑</td></tr><tr><td>TechSinger(GT)</td><td> $3 . 8 9 \pm 0 . 0 7$ </td><td> $4 . 1 0 \pm 0 . 0 8$ </td></tr><tr><td>TechSinger(Rand)</td><td> $3 . 7 8 \pm 0 . 0 5$ </td><td> $3 . 7 6 \pm 0 . 0 8$ </td></tr><tr><td>TechSinger(Prompt)</td><td> $3 . 8 5 \pm 0 . 0 5$ </td><td> $4 . 0 4 \pm 0 . 0 7$ </td></tr></table>

Table 2: The quality and relevance to the technique controllablity via different controlling strategies.

<table><tr><td>Method</td><td>Precision</td><td>Recall</td><td>F1</td><td>Acc</td></tr><tr><td>bert-base-uncased</td><td>0.819</td><td>0.811</td><td>0.807</td><td>0.845</td></tr><tr><td>bert-large-uncased</td><td>0.809</td><td>0.789</td><td>0.786</td><td>0.827</td></tr><tr><td>flan-t5-small</td><td>0.814</td><td>0.808</td><td>0.802</td><td>0.837</td></tr><tr><td>flan-t5-base</td><td>0.828</td><td>0.826</td><td>0.817</td><td>0.851</td></tr><tr><td>flan-t5-large</td><td>0.825</td><td>0.836</td><td>0.818</td><td>0.846</td></tr></table>

Table 3: Objective metrics for different text representations, including precision, recall, F1-score, and accuracy.

Technique Predictor We employ different text encoders to encode prompts, incorporating their embeddings into the technique sequence prediction through a cross-attention mechanism, with the results shown in Table 3. Overall, the FLAN-T5 model’s performance tends to improve with the increasing size of the encoder. The choice of encoder also has an impact, with FLAN-T5 generally outperforming

![](images/bd70933bf2df21b2c4c0246608f04320505a945c8dc9c713728ab2dc98f03ed9.jpg)  
(a) Control

![](images/1fca6dc6975b1da4d79501d01d060b1eec7f71c3e16473b9488b178cd2f29e16.jpg)  
(b) Bubble

![](images/19bc2a5e0173fa82fa6fcd375ece0e4f8d754a30cc5d31a0da7814793cda3d2c.jpg)  
(c) Strong

![](images/dc854e01b4b206ffd5cde10a3b14f3b2f841913996730067cbca25211459ed0a.jpg)  
(d) Breathy

Figure 4: Visualization of the mel-spectrogram results generated by TechSinger under different techniques. The red box contains the fundamental pitch, and the yellow box contains the details of harmonics.
<table><tr><td>Setting</td><td>Precision 个</td><td>Recall 个</td><td>F1个</td><td>Acc </td></tr><tr><td>whole</td><td>0.815</td><td>0.761</td><td>0.770</td><td>0.833</td></tr><tr><td>ConvUnet</td><td>0.759</td><td>0.726</td><td>0.742</td><td>0.783</td></tr><tr><td>Average</td><td>0.807</td><td>0.756</td><td>0.763</td><td>0.831</td></tr></table>

Table 4: Ablation experiments for the technique detector.

BERT. Based on these observations, we select the FLAN-T5-Large model for the subsequent experiments. More results can be found in the Appendix A.2

To validate the effectiveness of the technique predictor, we compare several different methods of providing techniques for generating results. Among them, TechSinger (GT) represents the results obtained from the annotated technique sequences, TechSinger (Prompt) represents the results predicted by our predictor based on prompts, and TechSinger (Random) represents the results when no techniques are provided and the model generates them automatically. From Table 2, we can see that the mean opinion scores for quality (MOS-Q) and mean opinion scores for controllability (MOS-C) indicate that the ”Prompt” strategy signifcantly outperforms the ”Random” results and are very close to the ”GT” effect. This demonstrates that our singing voice synthesis model can achieve controllable technique generation through the natural language. Additionally, we can manually adjust the predicted sequences to control the technique used in the generation of singing voices further.

## Ablation Study

Technique Detector As shown in Table 4, we conduct ablation experiments on the methods used in our technique detector to prove their effectiveness. We evaluate the results using objective metrics—precision, recall, F1 score, and accuracy—on six techniques other than glissando, which can be determined by rule-based judgment. By comparing these, we fnd that the whole technique detector achieves the highest scores across all metrics. Specifcally, we replace the Squeezeformer structure with convolution and the multihead weight prediction method with averaging, conducting separate experiments for each. From the table, we can see that the full skill detector outperforms in all metrics, with an F1 score improvement of 0.5% over convolution and

<table><tr><td>Setting</td><td>CMOSQ ↑</td><td>CMOSC ↑</td><td>FFE↓</td></tr><tr><td>TechSinger</td><td>0.00</td><td>0.00</td><td>0.2448</td></tr><tr><td>w/o Pitch</td><td>-0.25</td><td>-0.23</td><td>0.2537</td></tr><tr><td>w/o Postnet</td><td>-0.33</td><td>-0.27</td><td>0.2680</td></tr><tr><td>w/o CFG</td><td>-0.10</td><td>-0.18</td><td>0.2453</td></tr></table>

Table 5: Ablation experiments for technique controllable singing voice synthesis with different settings.

2.8% over averaging, thus validating the effectiveness of the Squeezeformer and the multi-head weight prediction. For more detailed objective metric results of the individual techniques, please refer to Appendix C.

Singing Voice Synthesis As depicted in Table 5, in this experiment, we compare the results using CMOSQ, CMOSC, and FFE. As shown in the frst two rows of the table, when we remove the fow-matching pitch predictor, both the F0 prediction accuracy and the quality of the generated audio decline, making it diffcult to control the techniques effectively. Comparing the frst and third rows, we observe a noticeable decrease in the quality of the synthesized singing when the postnet is omitted. By contrasting the frst and fourth rows, we demonstrate that the classifer-free guidance strategy enhances the quality of the generated singing.

## Conclusion

In this paper, we introduce TechSinger, the frst multilingual, multi-technique controllable singing synthesis system built upon the fow-matching framework. We train a technique detector to effectively annotate and expand the dataset. To model the fundamental frequencies with high precision, we develop a Flow Matching Pitch Predictor (FMPP), which captures the nuances of diverse vocal techniques. Additionally, we employ Classifer-free Guidance Flow Matching Mel Postnet (CFGFMP) to refne the coarse mel-spectrograms into fne-grained representations, leading to more technique-controllable and expressive singing voice synthesis. Moreover, we train a prompt-based technique predictor to enable more intuitive interaction for controlling the singing techniques during synthesis. Extensive experiments demonstrate that our model can generate high-quality, expressive, and technique-controllable singing voices.

## Ethical Statement

TechSinger’s ability to synthesize singing voices with controllable techniques raises concerns about potential unfair competition and the possible displacement of professional singers in the music industry. Furthermore, its application in the entertainment sector, including short videos and other multimedia content, could lead to copyright issues. To address these concerns, we will implement restrictions on our code and models to prevent unauthorized use, ensuring that TechSinger is deployed ethically and responsibly.

## Acknowledgments

This work was supported in part by the National Natural Science Foundation of China under Grant No.62222211 and Grant No.U24A20326.

## References

Brown, T.; Mann, B.; Ryder, N.; Subbiah, M.; Kaplan, J. D.; Dhariwal, P.; Neelakantan, A.; Shyam, P.; Sastry, G.; Askell, A.; et al. 2020. Language models are few-shot learners. Advances in neural information processing systems, 33: 1877– 1901.

Chung, H. W.; Hou, L.; Longpre, S.; Zoph, B.; Tay, Y.; Fe-dus, W.; Li, E.; Wang, X.; Dehghani, M.; Brahma, S.; Web-son, A.; Gu, S. S.; Dai, Z.; Suzgun, M.; Chen, X.; Chowdh-ery, A.; Valter, D.; Narang, S.; Mishra, G.; Yu, A. W.; Zhao,V.; Huang, Y.; Dai, A. M.; Yu, H.; Petrov, S.; hsin Chi, E. H.;Dean, J.; Devlin, J.; Roberts, A.; Zhou, D.; Le, Q. V.; andWei, J. 2022. Scaling Instruction-Finetuned Language Mod-els. ArXiv, abs/2210.11416.

Devlin, J.; Chang, M.-W.; Lee, K.; and Toutanova, K. 2018. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. arXiv preprint arXiv:1810.04805.

Guo, Y.; Du, C.; Ma, Z.; Chen, X.; and Yu, K. 2024. Voice-Flow: Effcient Text-to-Speech with Rectifed Flow Matching. In ICASSP 2024-2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 11121–11125. IEEE.

Guo, Z.; Leng, Y.; Wu, Y.; Zhao, S.; and Tan, X. 2023. PromptTTS: Controllable text-to-speech with text descriptions. In ICASSP 2023-2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 1–5. IEEE.

Hong, Z.; Cui, C.; Huang, R.; Zhang, L.; Liu, J.; He, J.; and Zhao, Z. 2023. Unisinger: Unifed end-to-end singing voice synthesis with cross-modality information matching. In Proceedings of the 31st ACM International Conference on Multimedia, 7569–7579.

Huang, R.; Cui, C.; Chen, F.; Ren, Y.; Liu, J.; Zhao, Z.; Huai, B.; and Wang, Z. 2022. Singgan: Generative adversarial network for high-fdelity singing voice generation. In Proceedings of the 30th ACM International Conference on Multimedia, 2525–2535.

Ikemiya, Y.; Itoyama, K.; and Okuno, H. G. 2014. Transferring vocal expression of f0 contour using singing voice synthesizer. In Modern Advances in Applied Intelligence: 27th

International Conference on Industrial Engineering and Other Applications of Applied Intelligent Systems, IEA/AIE 2014, Kaohsiung, Taiwan, June 3-6, 2014, Proceedings, Part II 27, 250–259. Springer.

Kim, J.; Kong, J.; and Son, J. 2021. Conditional variational autoencoder with adversarial learning for end-to-end text-tospeech. In International Conference on Machine Learning, 5530–5540. PMLR.

Kim, S.; Gholami, A.; Shaw, A. E.; Lee, N.; Mangalam, K.; Malik, J.; Mahoney, M. W.; and Keutzer, K. 2022. Squeezeformer: An Effcient Transformer for Automatic Speech Recognition. ArXiv, abs/2206.00888.

Kim, S.; Kim, Y.; Jun, J.; and Kim, I. 2023. MuSE-SVS: Multi-Singer Emotional Singing Voice Synthesizer that Controls Emotional Intensity. IEEE/ACM Transactions on Audio, Speech, and Language Processing.

Kong, J.; Kim, J.; and Bae, J. 2020. Hif-GAN: Generative adversarial networks for effcient and high fdelity speech synthesis. 33: 17022–17033.

Kreuk, F.; Synnaeve, G.; Polyak, A.; Singer, U.; Defossez, ´ A.; Copet, J.; Parikh, D.; Taigman, Y.; and Adi, Y. 2022. Audiogen: Textually guided audio generation. arXiv preprint arXiv:2209.15352.

Kumar, N.; Goel, S.; Narang, A.; and Lall, B. 2021. Normalization Driven Zero-Shot Multi-Speaker Speech Synthesis. In Interspeech, 1354–1358.

Le, M.; Vyas, A.; Shi, B.; Karrer, B.; Sari, L.; Moritz, R.; Williamson, M.; Manohar, V.; Adi, Y.; Mahadeokar, J.; et al. 2024. Voicebox: Text-guided multilingual universal speech generation at scale. Advances in neural information processing systems, 36.

Li, R.; Zhang, Y.; Wang, Y.; Hong, Z.; Huang, R.; and Zhao, Z. 2024. Robust Singing Voice Transcription Serves Synthesis. arXiv:2405.09940.

Lipman, Y.; Chen, R. T.; Ben-Hamu, H.; Nickel, M.; and Le, M. 2022. Flow Matching for Generative Modeling. In The Eleventh International Conference on Learning Representations.

Liu, J.; Li, C.; Ren, Y.; Chen, F.; and Zhao, Z. 2022. Diffsinger: Singing voice synthesis via shallow diffusion mechanism. In Proceedings of the AAAI conference on artifcial intelligence, volume 36, 11020–11028.

Liu, R.; Wen, X.; Lu, C.; Song, L.; and Sung, J. S. 2021. Vibrato learning in multi-singer singing voice synthesis. In 2021 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU), 773–779. IEEE.

Liu, X.; Gong, C.; et al. 2022. Flow Straight and Fast: Learning to Generate and Transfer Data with Rectifed Flow. In The Eleventh International Conference on Learning Representations.

Lu, P.; Wu, J.; Luan, J.; Tan, X.; and Zhou, L. 2020. Xiaoicesing: A high-quality and integrated singing voice synthesis system. arXiv preprint arXiv:2006.06261.

Mehta, S.; Tu, R.; Beskow, J.; Szekely,´ E.; and Henter, G. E.´ 2024. Matcha-TTS: A fast TTS architecture with conditional fow matching. In ICASSP 2024-2024 IEEE Inter-

national Conference on Acoustics, Speech and Signal Processing (ICASSP), 11341–11345. IEEE.

Ramesh, A.; Pavlov, M.; Goh, G.; Gray, S.; Voss, C.; Radford, A.; Chen, M.; and Sutskever, I. 2021. Zero-shot text-toimage generation. In International Conference on Machine Learning, 8821–8831. PMLR.

Ren, Y.; Hu, C.; Tan, X.; Qin, T.; Zhao, S.; Zhao, Z.; and Liu, T.-Y. 2020a. Fastspeech 2: Fast and high-quality end-to-end text to speech. arXiv preprint arXiv:2006.04558.

Ren, Y.; Tan, X.; Qin, T.; Luan, J.; Zhao, Z.; and Liu, T.-Y. 2020b. Deepsinger: Singing voice synthesis with data mined from the web. In Proceedings of the 26th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining, 1979–1989.

Resna, S.; and Rajan, R. 2023. Multi-voice singing synthesis from lyrics. Circuits, Systems, and Signal Processing, 42(1): 307–321.

Song, Y.; Song, W.; Zhang, W.; Zhang, Z.; Zeng, D.; Liu, Z.; and Yu, Y. 2022. Singing voice synthesis with vibrato modeling and latent energy representation. In 2022 IEEE 24th International Workshop on Multimedia Signal Processing (MMSP), 1–6. IEEE.

van den Oord, A.; Dieleman, S.; Zen, H.; Simonyan, K.; Vinyals, O.; Graves, A.; Kalchbrenner, N.; Senior, A. W.; and Kavukcuoglu, K. 2016. WaveNet: A Generative Model for Raw Audio. In Speech Synthesis Workshop.

Vyas, A.; Shi, B.; Le, M.; Tjandra, A.; Wu, Y.-C.; Guo, B.; Zhang, J.; Zhang, X.; Adkins, R.; Ngan, W.; et al. 2023. Audiobox: Unifed audio generation with natural language prompts. arXiv preprint arXiv:2312.15821.

Wang, Y.; Hu, R.; Huang, R.; Hong, Z.; Li, R.; Liu, W.; You, F.; Jin, T.; and Zhao, Z. 2024. Prompt-Singer: Controllable Singing-Voice-Synthesis with Natural Language Prompt. arXiv preprint arXiv:2403.11780.

Wang, Y.; Wang, X.; Zhu, P.; Wu, J.; Li, H.; Xue, H.; Zhang, Y.; Xie, L.; and Bi, M. 2022. Opencpop: A high-quality open source chinese popular song corpus for singing voice synthesis. arXiv preprint arXiv:2201.07429.

Wei, H.; Cao, X.; Dan, T.; and Chen, Y. 2023. RMVPE: A Robust Model for Vocal Pitch Estimation in Polyphonic Music. arXiv preprint arXiv:2306.15412.

Wu, J.; and Luan, J. 2020. Adversarially trained multi-singer sequence-to-sequence singing synthesizer. arXiv preprint arXiv:2006.10317.

Yang, D.; Liu, S.; Huang, R.; Lei, G.; Weng, C.; Meng, H.; and Yu, D. 2023. Instructtts: Modelling expressive tts in discrete latent space with natural language style prompt. arXiv preprint arXiv:2301.13662.

Zhang, L.; Li, R.; Wang, S.; Deng, L.; Liu, J.; Ren, Y.; He, J.; Huang, R.; Zhu, J.; Chen, X.; et al. 2022a. M4singer: A multi-style, multi-singer and musical score provided mandarin singing corpus. Advances in Neural Information Processing Systems, 35: 6914–6926.

Zhang, Y.; Cong, J.; Xue, H.; Xie, L.; Zhu, P.; and Bi, M. 2022b. Visinger: Variational inference with adversarial learning for end-to-end singing voice synthesis. In ICASSP

2022-2022 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 7237–7241. IEEE.

Zhang, Y.; Huang, R.; Li, R.; He, J.; Xia, Y.; Chen, F.; Duan, X.; Huai, B.; and Zhao, Z. 2024a. StyleSinger: Style Transfer for Out-of-Domain Singing Voice Synthesis. In Proceedings of the AAAI Conference on Artifcial Intelligence, volume 38, 19597–19605.

Zhang, Y.; Jiang, Z.; Li, R.; Pan, C.; He, J.; Huang, R.; Wang, C.; and Zhao, Z. 2024b. TCSinger: Zero-Shot Singing Voice Synthesis with Style Transfer and Multi-Level Style Control. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, 1960–1975.

Zhang, Y.; Pan, C.; Guo, W.; Li, R.; Zhu, Z.; Wang, J.; Xu, W.; Lu, J.; Hong, Z.; Wang, C.; et al. 2024c. Gtsinger: A global multi-technique singing corpus with realistic music scores for all singing tasks. arXiv preprint arXiv:2409.13832.

Zhang, Y.; Xue, H.; Li, H.; Xie, L.; Guo, T.; Zhang, R.; and Gong, C. 2022c. VISinger 2: High-Fidelity End-to-End Singing Voice Synthesis Enhanced by Digital Signal Processing Synthesizer. ArXiv, abs/2211.02903.