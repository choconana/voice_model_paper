# NHSS: A Speech and Singing Parallel Database

Bidisha Sharma∗, Xiaoxue Gao, Karthika Vijayan, Xiaohai Tian, Haizhou Li

Department of Electrical and Computer Engineering, National University of Singapore, Singapore

## Abstract

We present a database of parallel recordings of speech and singing, collected and released by the Human Language Technology (HLT) laboratory at the National University of Singapore (NUS), that is called NUS-HLT Speak-Sing (NHSS) database. We release this database 1 to the public to support research activities, that include, but not limited to comparative studies of acoustic attributes of speech and singing signals, cooperative synthesis of speech and singing voices, and speech-to-singing conversion. This database consists of recordings of sung vocals of English pop songs, the spoken counterpart of lyrics of the songs read by the singers in their natural reading manner, and manually prepared utterance-level and word-level annotations. The audio recordings in the NHSS database correspond to 100 songs sung and spoken by 10 singers, resulting in a total of 7 hours of audio data. There are 5 male and 5 female singers, singing and reading the lyrics of 10 songs each. In this paper, we discuss the design methodology of the database, analyse the similarities and dissimilarities in characteristics of speech and singing voices, and provide some strategies to address relationships between these characteristics for converting one to another. We develop benchmark systems, which can be used as reference for speech-to-singing alignment, spectral mapping, and conversion using the NHSS database.

Keywords: NHSS database, speech and singing parallel database, speech-to-singing alignment, speech-to-singing conversion, singing voice conversion.

## 1. Introduction[

With the advent of deep learning, speech and singing technologies are often developed using neural networks that learn from large datasets. Apart from developing technology innovation, a proper database is the basis for analyzing the characteristics of signals. Analysis of audio signals generally assists in studying the characteristics of the vocal-tract system and the excitation source signal responsible for producing them. A fairly designed audio database can help us to solve many real-world signal processing problems and develop related realistic applications.

The widespread scope of developing technologies related to speech and singing has lead to several databases in the literature, where each of them is targeted towards a specific application. We present a brief review of some of the widespread speech and singing databases, along with the existing speech and singing parallel corpora to motivate our database development effort.

## 1.1. Speech Databases

We would like to start with a brief review of common speech databases and the design concepts to motivate our effort to develop a speech and singing parallel database.

One broadly used database for speech signal analysis is TIMIT corpus of read speech. It is designed to provide speech data for acoustic-phonetic studies, and for the development and evaluation of automatic speech recognition (ASR) systems [1]. In the same context, the Switchboard database is a long standing database used for speech research [2]. Although Switchboard was originally developed for speaker recognition, it is widely used for conversational and spontaneous speech analysis, speech alignment, and spoken language understanding systems.

Among the ASR related databases, the LibriSpeech corpus [3] is a sufficiently large publicly available database of 1,000 hours of read English speech. This corpus is extensively used in language modeling and acoustic modeling in ASR research and development [3]. Another significant speech corpora widely used for advancing ASR research is Wall Street Journal (WSJ) CSR corpus [4]. The AMI Corpus, Aurora and TIDIGITS are other such databases available for ASR research [5–7].

Research on text-independent speaker identification is strongly supported by the international benchmarking events organized by the NIST and a large amount of data is made available in this context [8]. VoxCeleb is a large scale audio-visual dataset [9] used in speaker identification. The RedDots dataset is another such publicly available database [10]. In the context of text-dependent speaker identification systems, RSR2015 database is designed for evaluation under different duration and lexical constraints [11].

The CMU ARCTIC corpus [12, 13] is one of the most popular databases for speech synthesis. The VCTK corpus [14] is another popular database for multi-speaker TTS. The LJspeech [15] speech includes 13,100 sentences, which is around 24 hours of audio and text from audiobooks read by a single speaker. The Blizzard Challenge 2011 (BC2011) [16] and Blizzard Challenge 2013 (BC2013) [17] corpora also provide a relatively large amount of read speech from a single speaker.

Apart from the above mentioned databases, there are numerous other speech corpora available for the community. Broadly, the design objective of these speech databases is focused on aspects such as applicability, appropriateness, amount of speech data, time aligned transcription, speaker, and lexical variability. The speech databases can be considered as a common platform that supports decades of research in speech recognition, speaker recognition, and speech synthesis, starting from traditional hidden Markov models to deep neural networks [1, 8].

## 1.2. Singing Databases

The long standing effort in the literature to characterize singing voice and development of technologies in the field of music information retrieval (MIR) result in several singing voice databases. We review some of the largely used databases related to different singing applications.

One widely used database in MIR is the large Dataset of synchronized Audio, LyrIcs and notes (DALI) [18], which stands as a reference database for various music related research directions including lyrics-to-audio alignment and automatic singing voice recognition. It contains 5,358 songs with background accompaniment, timealigned lyrics and time-aligned notes. With the increase in popularity of mobile phone karaoke applications, singing data collected from Smule’sSing! is made available for research, referred as digital archive of mobile performances (DAMP) dataset [19]. It contains more than 34K a capella (solo) singing recordings of 301 songs with textual lyrics. Gupta et al [20] made an effort to provide automatically time aligned lyrics for the DAMP dataset, which increases the usefulness of this large singing voice corpora.

Another important research in MIR is singing voice extraction from background accompaniment. The iKala dataset [21] is specifically designed for singing voice extraction, query by humming, and melodic extraction. The music accompaniment and the singing voice are provided along with the human-labeled pitch contours and timestamped lyrics. In a similar direction, the MUSDB18 dataset [22] comprises 150 full length music tracks ( 10 hours duration) of different genres along with their isolated drums, bass, vocals, and other.

The Million Song Dataset [23] is a freely available collection of audio features and metadata for a million contemporary popular music tracks, which can be used for different applications related to the MIR research. Other singing voice databases are targeted towards specific applications like music genre classification [24–26], singer recognition [23, 27–29] and music emotion recognition [30–32].

Apart from the above mentioned, there are several other databases with singing voice recordings. Most of these databases available for the MIR research can be used for the analysis of acoustic characteristics of singing voice, and to develop subsequent statistical models related to different technologies.

## 1.3. Speech and Singing Parallel Databases

Table 1: Comparison of speech and singing parallel databases in the literature and the proposed database (NHSS).
<table><tr><td rowspan=1 colspan=1>Database</td><td rowspan=1 colspan=1>NUS-48E</td><td rowspan=1 colspan=1>SLS</td><td rowspan=1 colspan=1>MIR-1K</td><td rowspan=1 colspan=1>RSS</td><td rowspan=1 colspan=1>NHSS(proposed)</td></tr><tr><td rowspan=1 colspan=1>Language</td><td rowspan=1 colspan=1>English</td><td rowspan=1 colspan=1>English</td><td rowspan=1 colspan=1>Chinese</td><td rowspan=1 colspan=1>Chinese</td><td rowspan=1 colspan=1>English</td></tr><tr><td rowspan=1 colspan=1>#Songs</td><td rowspan=1 colspan=1>48</td><td rowspan=1 colspan=1>90</td><td rowspan=1 colspan=1>110</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>100</td></tr><tr><td rowspan=1 colspan=1>#Singers</td><td rowspan=1 colspan=1>12</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>19</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>10</td></tr><tr><td rowspan=1 colspan=1>Duration (min)</td><td rowspan=1 colspan=1>169</td><td rowspan=1 colspan=1>560</td><td rowspan=1 colspan=1>133</td><td rowspan=1 colspan=1>172</td><td rowspan=1 colspan=1>421</td></tr><tr><td rowspan=1 colspan=1>Manual alignment</td><td rowspan=1 colspan=1>Yes</td><td rowspan=1 colspan=1>No</td><td rowspan=1 colspan=1>No</td><td rowspan=1 colspan=1>No</td><td rowspan=1 colspan=1>Yes</td></tr><tr><td rowspan=1 colspan=1>Professional singers</td><td rowspan=1 colspan=1>No</td><td rowspan=1 colspan=1>Yes</td><td rowspan=1 colspan=1>No</td><td rowspan=1 colspan=1>No</td><td rowspan=1 colspan=1>Yes</td></tr></table>

For applications like speech-to-singing conversion, speaker identity conversion, and singing voice conversion, a comparative study of speech and singing voice is required. This necessitates a multi-speaker speech and singing voice parallel database.

Despite many attempts, there are very few databases to support an effective comparative study of speech and singing voice. The NUS sung and spoken lyrics (NUS-48E) corpus [33] provides speech and singing parallel recordings. It is a phonetically annotated corpus with 48 English songs. The lyrics of each song are sung and spoken by 12 subjects representing a variety of voice types and accents. There are 20 unique songs, each of which is covered by at least one male and one female subject, with a total duration of 169 mins. Although the NUS-48E corpus is annotated in phone level, due to the very short length of phones and the presence of co-articulation effect specifically in singing, the manually identified phone boundaries may not be reliable. This corpus is also of limited size which restricts its applicability in developing statistical models or mapping schemes for related applications.

The MIR-1K database [34] consists of 1000 song clips, which are extracted from 110 recordings of Chinese pop songs sung by amateurs singers. This database also provides human-labeled pitch values, unvoiced sounds and vocal/nonvocal segments, lyrics, and the speech recordings of the lyrics for each clip. The MIR-1K database contains total 133 mins of sung audio along with music accompaniment in separate channels and is specifically designed for the research of singing voice separation. As the singing vocals in the MIR-1K [34] database are not sung by professional singers, this database may not be suitable for the speech-to-singing conversion research.

Another speech and singing parallel database in Chinese language, referred to as RSS database has been published in [35, 36]. The RSS database consists of parallel speech and singing data for 10 male and 10 female singers and is used in text-dependent speaker verification. However, this database does not provide any transcription or word/phoneme boundary information.

A primitive version of the database introduced in this paper is presented in [37], and referred as NUS-HLT Spoken Lyrics and Singing (SLS) corpus. The SLS corpus is the collection of the recordings of speech and singing for 100 songs without any manual intervention and annotation. A comparison of different speech and singing parallel databases is shown in Table 1.

A relatively large, well designed, multi-speaker, uniform, and precisely time-aligned publicly available speech and singing parallel database has crucial importance in the research of MIR. It would allow for a comparative, quantitative, and systematic study between speech and singing, and application-oriented statistical modeling.

## 1.4. Motivation

Speaking and singing voices are produced from the human vocal-tract system excited by the glottal excitation signal. Although both speaking and singing voices are generated by the same production system, they tend to produce two very different kinds of signals [38]. The major differences between speaking and singing voices lie in the loudness, pitch, duration and formant variations [38– 40]. Studying parallel utterances of spoken and sung voices can shed light on the different configurations of the vocaltract system and glottal excitation that rendered these two kinds of signals, even though the linguistic content remains the same. A coherent understanding of the human voice production mechanism behind speaking and singing can benefit numerous applications such as singing voice synthesis, conversion of voice identity of one singer to another, conversion of read lyrics to singing. These applications are under rapid development and soaring demand from the entertainment industry, which necessitate a well designed speech and singing parallel database [41].

In order to demonstrate the prevalent significance of a sufficiently large, manually annotated speech and singing parallel database on technology development, we broadly discuss the speech-to-singing conversion and its subcomponents. Speech-to-singing conversion is the process of converting natural speech to singing with the same lyrical content, by retaining the speaker characteristics and correct prosody structure as that of a high quality song. This technology allows the user to synthesize personalized singing just by reading lyrics of a song, which is very appealing to the general public [42–44].

The basic aspect of speech-to-singing conversion is to modify the prosodic features of user’s speech, with respect to reference singing, which is then used to generate the singing voice by retaining the user’s voice identity. To convert user’s speech to appropriate singing, the mapping of prosodic characteristics from speech to singing is very crucial. This mapping can be performed with alignment information between frames of speech and singing, which we refer to as speech-to-singing alignment. The quality of synthesized singing depends on the accuracy of the alignment to a significant extent. The alignment strategies require a comparative study between speech and singing. Despite several differences between speech and singing, such as duration, pitch, spectral energy content, the correct alignment can be achieved by comparing commonalities between the two. To study the speaker independent commonalities between speech and singing and evaluate the efficacy of such a temporal alignment method, a multispeaker speech and singing parallel database is of crucial importance.

Due to the prominent difference in the formant characteristics of speech and singing spectrum, the spectral transformation/mapping techniques are proposed to achieve better naturalness in the converted singing voice [45], while retaining the speaker information. This spectral mapping also necessitates a speech and singing parallel database with a sufficient amount of audio data.

Furthermore, the unique features in singing vocals [46, 47] and their perceptual effects [48, 49] are important research directions in the field of speech-to-singing conversion. The singing voice recorded from professional singers can also be used as the reference singing template for prosody generation, to apply in singing voice synthesis.

To precisely evaluate the effectiveness of an existing speech-to-singing conversion method, we can compare the converted singing obtained from the user’s speech to the user’s original singing. Therefore, evaluation of singing voice synthesis or singing voice conversion can be largely benefited from such a database.

Development of the above mentioned efficient statistical and adaptive systems requires databases of speech and singing parallel utterances. A database with professional singers’ singing and corresponding speech for multiple songs would facilitate the research in speech-tosinging conversion in terms of reference prosody generation, speech and singing alignment, spectral mapping, conversion methodology, and evaluation. As mentioned earlier, there are very few publicly available databases in this area to advance the research based on a common platform.

With this outlook of the importance of a speech and singing parallel database, we propose the NHSS database, which consists of spoken and sung lyrics of English popular songs along with their manually labeled utteranceand word-level annotations. In this work, we also conduct studies on speech-to-singing alignment, spectral mapping, and speech-to-singing conversion, where we aim to use existing methods to develop reference systems and report the findings. With the demonstration of these applications, we validate the usability of the NHSS database. This work may serve as a common platform for various applications that require parallel speech and singing recordings with the same lyrical content.

In [37], the ongoing effort to collect and design the NHSS database is explained briefly from the perspective of its significance in different research areas. The work presented here is significantly different from [37], in terms of the design of the complete database with manual intervention, time aligned word/utterance annotation, detailed statistical analysis, and evaluation of the related baseline systems, which can be seen from Table 1.

The rest of the paper is organized as follows. In Section 2, we explain the collection, processing, and organization of the NHSS database. The acoustic analysis and comparison of characteristics of speech and singing are described in Section 3. The methods for speech-to-singing alignment with respect to the NHSS database are presented and evaluated in Section 4. In Section 5, we present different approaches for spectral mapping followed by the development of speech-to-singing conversion systems. Finally, we draw conclusions of this work in Section 6.

## 2. NUS-HLT Speak-Sing (NHSS) Database

The NHSS database consists of 100 songs from 10 professional singers, each of them singing and speaking 10 songs. The database provides 4.75 hours of sung and 2.25 hours of spoken data. In total, we have 7 hours of audio data with manually annotated utterance and word boundaries.

In the design of this database, we emphasize several factors such as audio quality, singer selection, one-to-one correspondence of words/utterances between spoken and sung audio, accurate word boundary, usability for various applications, and organization. To achieve these objectives, and ensure quality, we pay special attention to data collection and data processing stages. We briefly explain each of these in the following sections. We also present the statistics and organization of the database in the subsequent sections.

## 2.1. Data Collection

We recruit professional singers who either have a diploma in vocal training or have experience of more than three years in public singing. The singers are selected through an audition process. We ensure that the singers can speak and sing in English without prominent mother tongue influence. We select 10 singers (5 male and 5 female), each of them singing/speaking 10 songs according to their singing convenience (total 100 songs), from a song list consisting of 20 unique English songs shown in Table 2. We select classic songs, so that they are well known across a wide range of population.

Before the actual recording of the songs, we have provided the original songs to the singers for practicing and listening. During the recording of singing vocals, the background accompaniment of the original song is played through headphones to the singers, and they are asked to sing in synchronization and the same key with the background accompaniment. They also need to maintain the same tempo, pitch, and lyrics to mimic the original singer. The singing vocals are verified by experts and re-recorded if there is any deviation from the original singing. The recording of the speech is performed by instructing the singers to read the lyrics of songs in their natural speaking manner, without taking long pauses in between. All recordings are performed with 48kHz sampling rate and 16 bits per sample.

Table 2: English song list with year of release included in the NHSS database.
<table><tr><td rowspan=1 colspan=1>Song ID</td><td rowspan=1 colspan=1>Song title</td></tr><tr><td rowspan=1 colspan=1>S01</td><td rowspan=1 colspan=1>Billie Jean</td></tr><tr><td rowspan=1 colspan=1>S02</td><td rowspan=1 colspan=1>Bridge Over Troubled Water</td></tr><tr><td rowspan=1 colspan=1>S03</td><td rowspan=1 colspan=1>Can’t Help Falling in Love</td></tr><tr><td rowspan=1 colspan=1>S04</td><td rowspan=1 colspan=1>Dancing Queen</td></tr><tr><td rowspan=1 colspan=1>S05</td><td rowspan=1 colspan=1>Hey Jude</td></tr><tr><td rowspan=1 colspan=1>S06</td><td rowspan=1 colspan=1>How Deep is Your Love</td></tr><tr><td rowspan=1 colspan=1>S07</td><td rowspan=1 colspan=1>How Do ILive</td></tr><tr><td rowspan=1 colspan=1>S08</td><td rowspan=1 colspan=1>Ill Be There</td></tr><tr><td rowspan=1 colspan=1>S09</td><td rowspan=1 colspan=1>Let it be</td></tr><tr><td rowspan=1 colspan=1>S10</td><td rowspan=1 colspan=1>Linger</td></tr><tr><td rowspan=1 colspan=1>S11</td><td rowspan=1 colspan=1>My Heart Will Go On</td></tr><tr><td rowspan=1 colspan=1>S12</td><td rowspan=1 colspan=1>Poker Face</td></tr><tr><td rowspan=1 colspan=1>S13</td><td rowspan=1 colspan=1>Stand by Me</td></tr><tr><td rowspan=1 colspan=1>S14</td><td rowspan=1 colspan=1>Staying Alive</td></tr><tr><td rowspan=1 colspan=1>S15</td><td rowspan=1 colspan=1>TakeMy Breath Away</td></tr><tr><td rowspan=1 colspan=1>S16</td><td rowspan=1 colspan=1>TotalEclipse of the Heart</td></tr><tr><td rowspan=1 colspan=1>S17</td><td rowspan=1 colspan=1>Yesterday</td></tr><tr><td rowspan=1 colspan=1>S18</td><td rowspan=1 colspan=1>You Light Up My Life</td></tr><tr><td rowspan=1 colspan=1>S19</td><td rowspan=1 colspan=1>Foolish Games</td></tr><tr><td rowspan=1 colspan=1>S20</td><td rowspan=1 colspan=1>I Will Always Love You</td></tr></table>

Table 3: Collection of song IDs sung/spoken by each singer in the NHSS database.
<table><tr><td rowspan=1 colspan=1>Singer ID</td><td rowspan=1 colspan=1>Song IDs</td></tr><tr><td rowspan=1 colspan=1>F01</td><td rowspan=1 colspan=1>S01,S03, S04,S05, S06, S06, S09, S11, S12, S15</td></tr><tr><td rowspan=1 colspan=1>F02</td><td rowspan=1 colspan=1>S04, S05, S06, S07, S09, S11, S15, S16, S17, S18</td></tr><tr><td rowspan=1 colspan=1>F03</td><td rowspan=1 colspan=1>S03, S04, S05, S06, S08, S09, S16, S18,S19,S20</td></tr><tr><td rowspan=1 colspan=1>F04</td><td rowspan=1 colspan=1>S03, S04, S05,S06,S09, S11,S12, S15,S16, S18</td></tr><tr><td rowspan=1 colspan=1>F05</td><td rowspan=1 colspan=1>S03, S05, S06, S08, S09, S10, S11, S12, S15, S18</td></tr><tr><td rowspan=1 colspan=1>M01</td><td rowspan=1 colspan=1>S01, S03, S04, S05,S06, S09, S13, S14, S16, S17</td></tr><tr><td rowspan=1 colspan=1>M02</td><td rowspan=1 colspan=1>S04, S05, S06, S06, S09, S10, S12, S15, S17, S18</td></tr><tr><td rowspan=1 colspan=1>M03</td><td rowspan=1 colspan=1>S03,,S05, S06, S09, S10, S11, S13,S15, S17, S18</td></tr><tr><td rowspan=1 colspan=1>M04</td><td rowspan=1 colspan=1>S03, S05, S06, S09, S10, S11, S12, S14, S15, S17</td></tr><tr><td rowspan=1 colspan=1>M05</td><td rowspan=1 colspan=1>S02, S03, S05, S07, S09, S10, S11, S12, S15, S18</td></tr></table>

In Table 3, we list down the 10 singers in our database and the songs each of them recorded. We denote the female singers as F01, F02,...F05, and male singers as M01, M02,...M05.

We record the sung and spoken audio of these songs in a studio environment using Neumann U87 microphone and RME Fireface UC SoundCard, under the supervision of a trained and experienced sound engineer.

![](images/8cd6d2b02103c93a8fccf5ae44f6a451e999fe7d197d56366edca34867e17e1a.jpg)  
Figure 1: Illustration of manual processing in Praat.

## 2.2. Data Processing

We process the collected audio data to further refine and obtain the utterance- and word-level annotations for both speech and singing. In order to ensure the preciseness of the word boundaries, we employ both automatic annotation and manual processing, followed by a post-processing stage to deal with the erroneous recordings.

## 2.2.1. Automatic Annotation

We perform automatic annotation for both speech and singing audio with respect to the corresponding lyrics to obtain initial word boundaries for all 100 songs in the NHSS database.

We use Montreal forced aligner (MFA) [50, 51] to obtain word boundaries by aligning speech utterances with corresponding lyrics. MFA uses a standard Gaussian mixture model (GMM)/hidden Markov model (HMM) architecture, that is built with Kaldi recipes [3, 52]. To build such a model, monophone GMMs are trained in an iterative manner and used to generate a basic alignment. Then, the triphone GMMs are trained to take surrounding phonetic context into account, along with the clustering of triphones to combat sparsity, which are used to generate the alignments. The triphone models are then used for learning acoustic feature transforms on a per-speaker basis, to make the models more applicable to speakers in other databases. In this work, we use the pre-trained English acoustic models available in [51], trained on the LibriSpeech corpus [3].

In view of the differences between speech and singing, it is not appropriate to use the same speech models to align singing vocals to the lyrics. We adapt the acoustic model of speech to singing voice using speaker adaptation methods [20, 53].

The baseline speech acoustic model is a tri-phone GMM-HMM trained on the LibriSpeech corpus [3] using mel frequency cepstral coefficients (MFCC) features on Kaldi toolkit [52]. To adapt these speech models to the singing voice, a semi-supervised speaker adaptive training method is applied, with the lyrics-aligned DAMP solo-singing dataset [19, 20]. The feature-space maximum likelihood linear regression is used for the adaptation of the speech models. These singing adapted models can be applied to lyrics-to-audio alignment [54]. We use these models to obtain the initial word boundaries of the singing utterances.

## 2.2.2. Manual Processing

Table 4: Inter-annotator deviation for singing and speech.
<table><tr><td rowspan=1 colspan=3>Boundary deviation(msec)</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>Word</td><td rowspan=1 colspan=1>Utterance</td></tr><tr><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>8.70</td><td rowspan=1 colspan=1>46.08</td></tr><tr><td rowspan=1 colspan=1>Speech</td><td rowspan=1 colspan=1>5.70</td><td rowspan=1 colspan=1>29.00</td></tr></table>

Table 5: Comparison of utterance and word boundaries obtained from automatic and manual annotations for singing and speech.
<table><tr><td rowspan=1 colspan=3>Boundary deviation(msec)</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>Word</td><td rowspan=1 colspan=1>Utterance</td></tr><tr><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>103.90</td><td rowspan=1 colspan=1>185.30</td></tr><tr><td rowspan=1 colspan=1>Speech</td><td rowspan=1 colspan=1>25.30</td><td rowspan=1 colspan=1>87.80</td></tr></table>

Table 6: Statistics of different types of errors detected in manual processing.
<table><tr><td rowspan=2 colspan=1>Error type</td><td rowspan=1 colspan=2>Entire database</td><td rowspan=1 colspan=2>Male</td><td rowspan=1 colspan=2>Female</td></tr><tr><td rowspan=1 colspan=1>#Utterances</td><td rowspan=1 colspan=1>Duration(sec)</td><td rowspan=1 colspan=1>#Utterances</td><td rowspan=1 colspan=1>Duration(sec)</td><td rowspan=1 colspan=1>#Utterances</td><td rowspan=1 colspan=1>Duration(sec)</td></tr><tr><td rowspan=1 colspan=1>Deletion</td><td rowspan=1 colspan=1>102</td><td rowspan=1 colspan=1>510.83</td><td rowspan=1 colspan=1>55</td><td rowspan=1 colspan=1>217.36</td><td rowspan=1 colspan=1>47</td><td rowspan=1 colspan=1>293.47</td></tr><tr><td rowspan=1 colspan=1>Insertion</td><td rowspan=1 colspan=1>21</td><td rowspan=1 colspan=1>108.74</td><td rowspan=1 colspan=1>11</td><td rowspan=1 colspan=1>40.47</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>68.27</td></tr><tr><td rowspan=1 colspan=1>Substitution</td><td rowspan=1 colspan=1>146</td><td rowspan=1 colspan=1>776.12</td><td rowspan=1 colspan=1>62</td><td rowspan=1 colspan=1>281.39</td><td rowspan=1 colspan=1>84</td><td rowspan=1 colspan=1>494.73</td></tr><tr><td rowspan=1 colspan=1>Total</td><td rowspan=1 colspan=1>269</td><td rowspan=1 colspan=1>23.26 min</td><td rowspan=1 colspan=1>128</td><td rowspan=1 colspan=1>8.99 min</td><td rowspan=1 colspan=1>141</td><td rowspan=1 colspan=1>14.27 min</td></tr></table>

The automatically obtained word boundaries for both speech and singing are further subjected to manual correction. To ensure correct word boundaries and one-to-one correspondence between words/utterances in spoken and sung audio, we perform two-level manual processing.

In the first level, the two annotators (Team1) are trained to correct automatically obtained word boundaries by listening to and observing the spectrogram of each word using Praat [55]. For each of the 100 songs, we have spoken and sung audio with corresponding label files. An example of manual processing in Praat is shown in Figure 1, with utterance- and word-level panels for annotation. Each of the two annotators performs manual processing for 50 songs corresponding to 5 singers. Each song is corrected by one subject only.

Apart from the annotation of word boundaries, the annotators also compare the number of words and utterances, assuring that there is a one-to-one correspondence between speech and singing. If a word is present in the audio and not present in the text, they mark the corresponding label and vice-versa as word<missing> and word<ins>, respectively. If a word present in the audio is different than that in the text, they mark the corresponding label as word<sub>.

The corrected word boundaries are further verified in the second level of manual processing by two different annotators (Team2). Unlike the first level manual processing, in this case, all 100 songs are corrected by both annotators.

We select the reliable annotator by manual intervention, where we first find the deviation in word boundaries annotated by the two annotators. We manually check word boundaries where the deviation between the two annotators is more, and the annotator with maximum correct boundaries is noted as a reliable annotator. We consider the boundaries corrected by the reliable annotator as final word boundaries to be included in the NHSS database. We note that the spoken and sung versions of a song are annotated by the same annotator. In Table 4, we show the average word and utterance boundary deviation between the annotations provided by both the annotators. The inter-annotator word boundary deviation is 8.70 msec for singing and 5.70 msec for speech.

Table 7: A summary of the statistics of the NHSS database.
<table><tr><td rowspan=2 colspan=1>Parameter</td><td rowspan=1 colspan=2>All data</td><td rowspan=1 colspan=2>Male singers’data</td><td rowspan=1 colspan=2>Female singers&#x27;data</td></tr><tr><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>Speech</td><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>Speech</td><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>Speech</td></tr><tr><td rowspan=1 colspan=1>#Singers/speakers</td><td rowspan=1 colspan=2>10</td><td rowspan=1 colspan=2>5</td><td rowspan=1 colspan=2>5</td></tr><tr><td rowspan=1 colspan=1>#Songs</td><td rowspan=1 colspan=2>100</td><td rowspan=1 colspan=2>50</td><td rowspan=1 colspan=2>50</td></tr><tr><td rowspan=1 colspan=1>#Unique songs</td><td rowspan=1 colspan=2>20</td><td rowspan=1 colspan=2>17</td><td rowspan=1 colspan=2>17</td></tr><tr><td rowspan=1 colspan=1>#Utterances</td><td rowspan=1 colspan=2>2,791</td><td rowspan=1 colspan=2>1,436</td><td rowspan=1 colspan=2>1,355</td></tr><tr><td rowspan=1 colspan=1>#Words</td><td rowspan=1 colspan=2>20,408</td><td rowspan=1 colspan=2>10,491</td><td rowspan=1 colspan=2>9,917</td></tr><tr><td rowspan=1 colspan=1>#Unique words</td><td rowspan=1 colspan=2>663</td><td rowspan=1 colspan=2>579</td><td rowspan=1 colspan=2>581</td></tr><tr><td rowspan=1 colspan=1>Average utterance duration</td><td rowspan=1 colspan=1>6.13 sec</td><td rowspan=1 colspan=1>2.93 sec</td><td rowspan=1 colspan=1>6.04 sec</td><td rowspan=1 colspan=1>2.82 sec</td><td rowspan=1 colspan=1>6.23 sec</td><td rowspan=1 colspan=1>3.04 sec</td></tr><tr><td rowspan=1 colspan=1>Average word duration</td><td rowspan=1 colspan=1>729 msec</td><td rowspan=1 colspan=1>295 msec</td><td rowspan=1 colspan=1>709 msec</td><td rowspan=1 colspan=1>277 msec</td><td rowspan=1 colspan=1>751 msec</td><td rowspan=1 colspan=1>316 msec</td></tr><tr><td rowspan=1 colspan=1>Total duration</td><td rowspan=1 colspan=1>285.24 min</td><td rowspan=1 colspan=1>136.12 min</td><td rowspan=1 colspan=1>144.62 min</td><td rowspan=1 colspan=1>67.53 min</td><td rowspan=1 colspan=1>140.61 min</td><td rowspan=1 colspan=1>68.59 min</td></tr></table>

In Table 5 we show the average word and utterance boundary deviation between the word boundaries obtained from automatic and manual annotations for both singing and speech. For speech, the average word boundary deviation is 25.30 msec, while for singing the same is 103.90 msec. This in turn shows better compatibility of the MFA. The utterance boundary deviation is comparatively large in both speech and singing, because of the long silence segments present at the beginning and end of the utterances.

## 2.2.3. Post-Processing

To ensure further correctness after manual processing, the post-processing stage is crucial. In the post-processing stage we analyse different types of errors, compare the number of words/utterances and one-to-one correspondence between speech and singing.

As mentioned in Section 2.2.2, in the manual processing the annotators identify deletion, insertion, and substitution errors while matching the speak-sing pairs. In the post-processing stage, we exclude the utterance pairs with these errors and we end up with 2,791 utterance pairs annotated in the final database. In Table 6, we show the number of utterances and duration affected due to such errors for the entire database. In total, we discard 269 utterances with a duration of 23.26 mins (including both speech and singing audio) from the database due to such errors.

Another important aspect of post-processing is to ensure one-to-one correspondence of all utterances/words between speech and singing. We believe that the postprocessed database is accurate in terms of utterance and word boundaries, and error free.

## 2.3. Statistics

![](images/0406d716f68c98663e055c17c0a02cbb36a1765785d5b3b3a125c1eca484fc5c.jpg)  
Figure 2: Histogram of number of words per utterance for the NHSS database.

In this section, we give a summary of the NHSS database in terms of the number of utterances, words, and their durations. In Table 7, we show the statistics of the entire database along with male and female singers’ data. As shown in Table 7, the database contains audio recordings of 10 singers, a total of 100 songs, and 20 unique songs. It contains 2,791 utterances and 20,408 words, for each singing and speech. In total, the database has 5,582 utterances and 40,816 words, with 663 unique words. The duration of sung and spoken audio in the NHSS database is 285.24 mins and 136.12 mins, respectively, resulting in a total of 421.36 mins (7 hours) of audio data.

We observe uniformity in average word duration and total duration between male and female singers’/speakers’ data. The total duration for male singing and speech is 144.62 mins and 67.53 min, respectively; the counterpart for female singing and speech audio is 140.61 mins and 68.59 min, respectively. In Figure 2, we show the histogram distribution of the number of words per utterance. We observe that in most of the utterances we have 6 to 8 words.

## 2.4. Organization

The organization of the NHSS database is shown in Figure 3. Under the Root directory, we have two folders Data and Docs. Under Docs, we provide ReadMe, Filelist, Doc and Licence. Inside the Data folder, we have 10 sub-folders for 10 singers. The 5 male singers are represented as M01, M02,..M05 and the 5 female singers are represented as F01, F02,..F05. The 20 unique songs are represented as S01, S02,...S20. In each singer’s folder, we have 10 sub-folders corresponding to 10 songs, where the folder name represents the song ID. Each song folder comprises 6 components, which are Speech.wav, Song.wav, Speech.TextGrid, Song.TextGrid, and two subfolders, namely Speech & Song. Speech.wav, Song.wav, Speech.TextGrid, Song.TextGrid represent audio files and label files for speech and singing of each song, respectively. The folders Speech and Song contain the wavfiles (.wav) and labfiles (.lab) corresponding to the split utterances of spoken and sung versions of each song.

![](images/3e4268db497cd20ead5ef1f617a2c15c2ce9ea64a4f0dc91da4a9e20c648f88f.jpg)  
Figure 3: Schematic representation of directory organization of the NHSS database.

## 3. Analysis of Acoustic Properties

In this section, we discuss and analyse different acoustic characteristics of speech and singing signals with reference to the NHSS database.

Singing is a form of art that is rich in the expression of emotions, providing exciting and soothing feelings to listeners. The expressiveness in singing is generally delivered by singers using a wide range of variations in energy, duration, pitch, and spectrum. A trained singer is able to maneuver the subglottal pressure efficiently, thereby controlling the rate of airflow at the glottis to cater to the required loudness and pitch for the melody, content, and genre of the song [56, 57]. The spectrum in singing voice gets modulated by the pitch, which makes it different from the speech spectrum. Furthermore, these observations in the literature can be quantified and subsequently applied in technology development, provided we have speech and singing audio signals for the same linguistic content.

Parallel utterances make a comparative study between speech and singing possible. The NHSS database features

English pop songs with parallel speech and singing audio, which is useful in the investigation of the properties of the vocal-tract system and excitation signal. Some of these properties stay invariant, while some others may vary while producing the same sound in speech and singing. Furthermore, the clean recordings in a studio environment help in analyzing the characteristics of the human voice production system responsible for generating speech and singing, without major interference from external factors.

The significant differences between speech and singing lie in prosody (energy, duration, and pitch), and timbre (spectrum) [39, 40]. We compare each of these characteristics of speech and singing with respect to the NHSS database in the subsequent sections. As duration, pitch, and spectrum of speech and singing vary over different classes of phonemes, we present a phoneme class specific analysis for these three aspects. In the following analysis, all utterances in the NHSS database are downsampled to 16 kHz.

## 3.1. Energy

An important characteristic that distinguishes between speech and singing is the variation in loudness, which can be approximated by energy [58–60]. In singing, the energy rendered by a singer follows the required melody for a song [61, 62]. In speech, the energy produced by a speaker is generally controlled by the natural speaking manner and emotional state of the speaker. Therefore, the temporal energy contours of parallel utterances of speech and singing signals exhibit significant differences. To study these differences, we compare the dynamic range and distributions of energy between speech and singing. Using the dynamic range of energy we show the extent of vocal loudness expressed by singers as they sing, in comparison with as they speak.

To study the temporal variation in energy between speech and singing signals in the NHSS database, we compute short-time energy (in dB) for the signal x[n] as follows. We normalize the signals with respect to their maximum amplitude before calculating the energy. We calculate energy in dB scale to relate to human perception.

Table 8: Comparison of dynamic range (DR) of short-time energy (in dB) between parallel utterances of singing and speech in the NHSS database.
<table><tr><td rowspan=1 colspan=1>Statistics of DR (dB)</td><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>Speech</td></tr><tr><td rowspan=1 colspan=1>Mean</td><td rowspan=1 colspan=1>33.60</td><td rowspan=1 colspan=1>30.95</td></tr><tr><td rowspan=1 colspan=1>Median</td><td rowspan=1 colspan=1>33.64</td><td rowspan=1 colspan=1>30.56</td></tr><tr><td rowspan=1 colspan=1>Standard deviation</td><td rowspan=1 colspan=1>3.73</td><td rowspan=1 colspan=1>3.14</td></tr></table>

![](images/1255a2a0b7e0cdc2f7007a5171e4dba519a98e5ee1c0fffe877366eb7c3e1b5b.jpg)  
Figure 4: Histogram distributions of energy for (a) singing, (b) speech for the NHSS database.

$$
E [ k ] = 1 0 \log ( \sum _ { n = 0 } ^ { N - 1 } x _ { k } ^ { 2 } [ n ] ) ,\tag{1}
$$

where, $x _ { k } [ n ]$ is the $k ^ { \mathrm { t h } }$ frame of the signal, N is framesize (25 msec) and k is the frame index. We consider a frameshift of 25 msec. We normalize the energy contour with respect to the maximum energy across frames and calculate the dynamic range of energy $( D R _ { E } )$ as follows.

$$
D R _ { E } [ k ] = m a x ( E [ k ] ) - m i n ( E [ k ] ) ,\tag{2}
$$

where, k = 1 to K, and K is the number of frames in an utterance of speech/singing.

In Figure 4 (a) and Figure 4 (b), we show the histograms of short-time energy of singing and speech over the entire NHSS database, respectively. We can observe that higher values of short-time energy significantly appear in singing than speech. In Table 8, we show the dynamic range of short-time energy per utterance and report the mean, median, and standard deviation of dynamic ranges for all speech and singing utterances in the NHSS database. We observe that the average dynamic range of energy for singing is considerably larger than that for speech. Also, the variation of the dynamic range of energy across singing utterances is greater than that of speech. The singing renditions in the NHSS database manifest a large variation in temporal energy as compared to the speech, which is motivated by the melody of songs that are absent while reading lyrics.

## 3.2. Duration

![](images/1547c9d0213d95df29c2b4450caaef6b493f31492a96484e75a1e997864a4b84.jpg)  
Figure 5: Histogram distributions of (a) singing utterance duration, (b) speech utterance duration, (c) singing word duration, (d) speech word duration for the NHSS database.

Table 9: Different classes of phonemes used in the comparative analysis of duration, pitch and spectrum for singing and speech.
<table><tr><td rowspan=1 colspan=1>Class</td><td rowspan=1 colspan=1>Phonemes</td></tr><tr><td rowspan=1 colspan=1>Vowels</td><td rowspan=1 colspan=1>AA,AE,AH,AO,AW,AY,EH,ER,EY, IH, IY, OW, OY, UH, UW</td></tr><tr><td rowspan=1 colspan=1>Glides</td><td rowspan=1 colspan=1>W, Y</td></tr><tr><td rowspan=1 colspan=1>Liquids</td><td rowspan=1 colspan=1>L,R</td></tr><tr><td rowspan=1 colspan=1>Nasals</td><td rowspan=1 colspan=1>M, N,NG</td></tr><tr><td rowspan=1 colspan=1>Aspirates</td><td rowspan=1 colspan=1>HH</td></tr><tr><td rowspan=1 colspan=1>Fricatives</td><td rowspan=1 colspan=1>DH, S, SH, F, TH, V, Z</td></tr><tr><td rowspan=1 colspan=1>Affricates</td><td rowspan=1 colspan=1>CH,JH</td></tr><tr><td rowspan=1 colspan=1>Stops</td><td rowspan=1 colspan=1>B,D,G,K,P,T</td></tr></table>

An important difference in the properties of singing over speech is the span of linguistic content with respect to the required melody. The duration of words in the lyrics of a song is stretched or compressed according to the musical notes to be delivered, whereas, in speech the words are pronounced with the normal speaking rate of the speaker. Any kind of analysis involving a comparative study of speech and singing should address the duration variation between the two. In this study, we analyse the utterance, word, and phoneme duration variation between speech and singing.

The statistics of the duration of utterances and words over the NHSS database are discussed in Section 2.3. To further analyse patterns of the duration of the speech and singing audio in the entire NHSS database, we show the histograms of utterance and word duration in Figure 5. We observe from Figure 5 (a) and Figure 5 (b) that the mean and variance of utterance duration for singing is significantly higher than that of speech. The distributions of word duration shown in Figure 5 (c) and Figure 5 (d) also indicate that words in singing are pronounced with larger duration variations than singing.

Table 10: Average values of duration of different classes of phonemes across singing and speech for the NHSS database.
<table><tr><td rowspan=2 colspan=1>Class</td><td rowspan=1 colspan=2>Duration(msec)</td></tr><tr><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>Speech</td></tr><tr><td rowspan=1 colspan=1>Vowels</td><td rowspan=1 colspan=1>830.5</td><td rowspan=1 colspan=1>148.0</td></tr><tr><td rowspan=1 colspan=1>Glides</td><td rowspan=1 colspan=1>486.8</td><td rowspan=1 colspan=1>102.8</td></tr><tr><td rowspan=1 colspan=1>Liquids</td><td rowspan=1 colspan=1>479.5</td><td rowspan=1 colspan=1>101.4</td></tr><tr><td rowspan=1 colspan=1>Nasals</td><td rowspan=1 colspan=1>586.2</td><td rowspan=1 colspan=1>103.5</td></tr><tr><td rowspan=1 colspan=1>Aspirates</td><td rowspan=1 colspan=1>168.0</td><td rowspan=1 colspan=1>117.7</td></tr><tr><td rowspan=1 colspan=1>Fricatives</td><td rowspan=1 colspan=1>217.5</td><td rowspan=1 colspan=1>116.7</td></tr><tr><td rowspan=1 colspan=1>Affricates</td><td rowspan=1 colspan=1>164.8</td><td rowspan=1 colspan=1>120.5</td></tr><tr><td rowspan=1 colspan=1>Stops</td><td rowspan=1 colspan=1>172.4</td><td rowspan=1 colspan=1>81.5</td></tr></table>

To study the phoneme specific relative characteristics of duration, we perform phoneme-level automatic alignment of speech and singing over the entire NHSS database. To avoid large errors in phoneme alignment, we consider the manual word labels as anchor points, and apply each word individually to the automatic alignment module. We use MFA [50, 51] and singing adapted models [54, 63] to obtain the phoneme alignments for speech and singing, respectively. Based on the similarity in production of sounds, we categorize the phonemes into 8 classes as shown in Table 9 [33, 64–66].

The average phoneme duration for different classes of phonemes is shown in Table 10. We can observe that all the phonemes are stretched in singing than in speech. Specifically, the vowels are observed to have highest stretching. Among the consonants the duration stretching in glides, liquids and nasals is more than other consonants. This shows that in singing the sonorant sounds (vowels, glides, liquids, nasals) could be sustained and articulated for a longer time than the non-sonorants (aspirates, fricatives, aspirates, stops).

## 3.3. Pitch

Pitch is another significant property of good quality singing. Trained singers render pitch transitions in singing by accurately controlling the subglottal pressure and consequently altering the vibration rate of vocal folds at glottis [38]. Also, the singers create fine variations in pitch contour, namely, vibrato, overshoot, and preparation, adding to the naturalness of singing voice [39]. This makes the characteristics of pitch of singing significantly different from speech [67].

Table 11: Average values of fundamental frequency (F0) of different classes of sounds across singing and speech.
<table><tr><td rowspan=2 colspan=1>Class</td><td rowspan=1 colspan=2>F0（Hz)</td></tr><tr><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>Speech</td></tr><tr><td rowspan=1 colspan=1>Vowels</td><td rowspan=1 colspan=1>268.67</td><td rowspan=1 colspan=1>170.73</td></tr><tr><td rowspan=1 colspan=1>Glides</td><td rowspan=1 colspan=1>207.94</td><td rowspan=1 colspan=1>153.63</td></tr><tr><td rowspan=1 colspan=1>Liquids</td><td rowspan=1 colspan=1>247.99</td><td rowspan=1 colspan=1>159.23</td></tr><tr><td rowspan=1 colspan=1>Nasals</td><td rowspan=1 colspan=1>237.96</td><td rowspan=1 colspan=1>167.11</td></tr></table>

To demonstrate the differences in pitch between speech and singing in the NHSS database, we report the phoneme class specific mean values of fundamental frequency (F0 in Hz) for speech and singing over the entire NHSS database. We use the pitch estimates from the autocorrelation-based pitch estimator in Praat [55, 68] with 25 msec framesize and 5 msec frameshift. The average pitch values for different classes of phonemes i.e. vowels, glides, liquids and nasals (Table 9) are shown in Table 11. We can observe that the mean F0 of singing is noticeably higher than that of speech for all the classes. Specifically, the vowels are rendered with relatively higher F0 in singing than in speech.

![](images/d3f94de4c6829b3d5613035837511e8d907cd629d7d5d36771cb491c7e6de171.jpg)  
Figure 6: Pitch histograms of (a) singing, (b) speech corresponding to one song.

To study the presence of well expressed musical notes in singing, as exhibited by pitch contours, we compare the pitch histograms of speech and singing. Pitch histogram is a global statistical representation of the pitch content of a musical piece [69].

To find the pitch histogram we follow the same approach explained in [70]. We first transform the F0 values from Hz to Cents. To compute the pitch histogram, it is necessary to remove the key of the song. We subtract the median of pitch values in a singing rendition and transpose all pitch values to a single octave. Then pitch histogram H is computed by placing the pitch values into their corresponding bins.

$$
H _ { p } = \sum _ { n = 1 } ^ { N } m _ { p } ,\tag{3}
$$

where, $H _ { p }$ is the $p ^ { \mathrm { t h } }$ bin count, N is the number of pitch values. $m _ { p } \ = \ 1$ if $c _ { p } ~ \leq ~ c _ { p + 1 }$ and $m _ { p } \ = \ 0$ otherwise, $( c _ { p } , c _ { p + 1 } )$ are bounds on $p ^ { \mathrm { t h } }$ bin. We divide each semitone into 10 bins, which results in 120 bins (12 semitones × 10 bins), each representing 10 cents.

We plot pitch histograms for singing and speech corresponding to one song rendered by a female singer. It can be observed from Figure 6(a) that the pitch histogram of the singing voice showcases prominent peaks, indicating that pitch values in some ranges are more frequently produced by the singer. This further points to the fact that singers deliver the dominant notes of the song frequently and consistently [70]. On the other hand, the pitch histogram of speech in Figure 6(b) is relatively flat, showing the absence of specific musical notes.

To further observe the behavior of pitch histogram across speech and singing over the entire NHSS database, we calculate the kurtosis and skew of the pitch histograms [70] for speech and singing corresponding to each song for all singers. We plot the average kurtosis and skew values over all the songs for each speaker in Figure 7. Kurtosis and skew can be used as statistical measures to approximate the sharpness of the pitch histogram, which exhibit higher values for good quality singing [70]. From Figure 7, we can observe that both kurtosis and skew show higher values in singing compared to that of speech for each singer.

A system that is designed for automatic synthesis/conversion of singing voice has to cater to the range of variations, naturalness, and overall quality of pitch renditions.

![](images/091eae7e08646f3a599d7bcde3caa3933698bf2805ab2cf399915e7b74265834.jpg)  
Figure 7: Average kurtosis and skew values of pitch histograms for singing and speech corresponding to all songs for each singer.

## 3.4. Spectrum

As the formants in the voice signals are generally decided by the sound being produced, parallel utterances of speech and singing corresponding to the same lyrics should exhibit the same formant frequencies. However, the formant trajectories of singing voice get modulated by the pitch of singing, and hence demonstrate fine variations from respective trajectories in speech. Also in some form of loud singing, like opera, the high frequency spectral region differs between speech and singing due to the presence of singing formant [40]. The loudness variation between speech and singing also contributes to differences in spectral energy between them. To show the spectral differences between speech and singing, we compare the spectral centroid, spectral energy, and first three formants between the two [71, 72].

The spectral centroid depicts the frequency of a shorttime spectrum where its center of mass is located. To calculate the spectral centroid, we first find the spectrum $( S [ \omega , k ] )$ for both speech and singing utterances with 25 msec framesize and 5 msec frameshift using linear prediction coding (LPC) analysis in Praat [55]. The spectral centroid (SC) is calculated as follows.

Table 12: Comparison of spectral characteristics (spectral centroid (SC) and dynamic range (DR)) of singing and speech in the NHSS database.
<table><tr><td rowspan=1 colspan=1>Characteristic</td><td rowspan=1 colspan=1>Singing (Hz)</td><td rowspan=1 colspan=1>Speech (Hz)</td></tr><tr><td rowspan=1 colspan=1>Mean of SC</td><td rowspan=1 colspan=1>967.57</td><td rowspan=1 colspan=1>843.98</td></tr><tr><td rowspan=1 colspan=1>Median of SC</td><td rowspan=1 colspan=1>618.99</td><td rowspan=1 colspan=1>507.61</td></tr><tr><td rowspan=1 colspan=1>DR of spectral energy (0-2 kHz)</td><td rowspan=1 colspan=1>56.38</td><td rowspan=1 colspan=1>50.47</td></tr><tr><td rowspan=1 colspan=1>DR of spectral energy (2-4 kHz)</td><td rowspan=1 colspan=1>56.99</td><td rowspan=1 colspan=1>31.29</td></tr></table>

$$
S C [ k ] = \frac { \sum _ { \omega = 0 } ^ { \pi } \omega S [ \omega , k ] } { \sum _ { \omega = 0 } ^ { \pi } S [ \omega , k ] } ,\tag{4}
$$

where, ω is the frequency, k=1,2,..K are frame indexes, and K is total number of frames in an utterance. We observe that the spectral centroid of singing is generally higher than that of speech.

The mean and median values of the spectral centroid of speech and singing over all utterances in the NHSS database are reported in Table 12. As suggested by the analysis of the spectral centroid, a significant difference in energy content between speech and singing spectra lies in higher frequency components. To explore this further, we study the spectral energy in the low frequency subband $\mathrm { ( 0 \mathrm { ~ - ~ } 2 k H z ) } \ \left( E _ { l } [ k ] \right)$ and high frequency subband (2 kHz - 4 kHz) $\left( E _ { h } [ k ] \right)$ . We compute the dynamic range of shorttime spectral energy from two subbands over all utterances of speech and singing in the NHSS database, as follows.

$$
E _ { l } [ k ] = \sum _ { \omega = 0 } ^ { \pi / 2 } S ^ { 2 } [ \omega , k ] , E _ { h } [ k ] = \sum _ { \omega = \pi / 2 } ^ { \pi } S ^ { 2 } [ \omega , k ] ,\tag{5}
$$

$$
D R _ { E _ { l } } [ k ] = 1 0 \log ( m a x ( E _ { l } [ k ] ) - m i n ( E _ { l } [ k ] ) ) ,\tag{6}
$$

$$
D R _ { E _ { h } } [ k ] = 1 0 \log ( m a x ( E _ { h } [ k ] ) - m i n ( E _ { h } [ k ] ) ) ,\tag{7}
$$

where, $D R _ { E _ { l } } [ k ]$ and $D R _ { E _ { h } } [ k ]$ represent the dynamic range of spectral energy corresponding to $k ^ { \mathrm { t h } }$ frame for low and high frequency subbands , respectively.

From Table 12, we observe that the subband spectral energy in singing manifests a larger dynamic range in comparison to that of speech. This observation is particularly more prominent in the higher subband. This large range of variation in higher subband energies between speech and singing may be attributed to the presence of singing formant.

To analyse the variation in formants between speech and singing signals, we report the average formant frequency values for the first (F1), second $\left( \mathrm { F } _ { 2 } \right)$ and third $\left( \mathrm { F _ { 3 } } \right)$ formants in Table 13 for singing and speech corresponding to different phoneme classes. The formants frequency values are obtained using LPC analysis in Praat with 25 msec framesize and 5 msec frameshift . We observe that all formants tend to exhibit larger value in singing as compared to their respective speech counterparts.

Table 13: Average of first three formant frequencies of different classes of sounds across singing and speech over NHSS database.
<table><tr><td rowspan=1 colspan=6>Formant frequency(Hz)</td></tr><tr><td rowspan=1 colspan=2>Class→Formants↓</td><td rowspan=1 colspan=1>Vowels</td><td rowspan=1 colspan=1>Glides</td><td rowspan=1 colspan=1>Liquids</td><td rowspan=1 colspan=1>Nasals</td></tr><tr><td rowspan=2 colspan=1> $F _ { 1 }$ </td><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>506.84</td><td rowspan=1 colspan=1>320.54</td><td rowspan=1 colspan=1>424.26</td><td rowspan=1 colspan=1>350.01</td></tr><tr><td rowspan=1 colspan=1>Speech</td><td rowspan=1 colspan=1>460.37</td><td rowspan=1 colspan=1>293.04</td><td rowspan=1 colspan=1>398.17</td><td rowspan=1 colspan=1>289.67</td></tr><tr><td rowspan=2 colspan=1> $F _ { 2 }$ </td><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>1145.70</td><td rowspan=1 colspan=1>958.84</td><td rowspan=1 colspan=1>1038.50</td><td rowspan=1 colspan=1>1048.10</td></tr><tr><td rowspan=1 colspan=1>Speech</td><td rowspan=1 colspan=1>1081.60</td><td rowspan=1 colspan=1>914.57</td><td rowspan=1 colspan=1>949.53</td><td rowspan=1 colspan=1>937.93</td></tr><tr><td rowspan=2 colspan=1> $F _ { 3 }$ </td><td rowspan=1 colspan=1>Singing</td><td rowspan=1 colspan=1>1931.70</td><td rowspan=1 colspan=1>1740.20</td><td rowspan=1 colspan=1>1716.80</td><td rowspan=1 colspan=1>1871.40</td></tr><tr><td rowspan=1 colspan=1>Speech</td><td rowspan=1 colspan=1>1896.20</td><td rowspan=1 colspan=1>1667.90</td><td rowspan=1 colspan=1>1622.70</td><td rowspan=1 colspan=1>1750.60</td></tr></table>

With a clear understanding of characteristic similarities and dissimilarities between speech and singing, we proceed to present two practically significant case studies using the NHSS database in the subsequent sections.

## 4. Speech-to-Singing Alignment

In this section, we discuss methods for speech-to-singing alignment and provide benchmark results on the NHSS database.

In order to study the relative characteristics between speech and singing and to facilitate conversion from one to another, we often need to establish a frame-level mapping between the two. This mapping between the frames of speech and singing is referred to as speech-to-singing alignment, which can be useful in speech-to-singing conversion. It has been observed that as the temporal alignment degrades, the perceptual quality of speech-to-singing converted samples drastically deteriorates [73].

Speech-to-singing alignment relies on the invariant information between the two signals. With the precise manual annotations of words in the NHSS database, we are able to study such invariant properties, and evaluate the existing techniques for speech-to-singing alignment.

The dynamic time warping (DTW) technique has been widely used in the literature to temporally align two speech signals [74]. In the context of speech-to-singing alignment, DTW is performed between the speech and singing signals of the same lyrical content [43]. DTW is generally operated over short-time features extracted from the two signals. In this section, we briefly discuss the following three state-of-the-art methods and establish benchmarks for speech-to-singing alignment on the NHSS database.

## 4.1. MFCC Features with DTW

The MFCCs are widely used features of speech signals for DTW-based temporal alignment with faithful performance. The same strategy of temporal alignment with DTW operating on the MFCC features extracted from speech and singing signals is used for speech-to-singing alignment [43, 75]. However, the MFCCs may not be the efficient set of features as speech and singing manifest different spectral characteristics [73]. It would be interesting to observe the impact of such disparity reflected in MFCC features.

## 4.2. Tandem Features with DTW

There has been a quest for the invariant properties between speech and singing. Based on the early version of NHSS, an idea of tandem features was formulated [73] and evaluated for speech-singing frame alignment. The tandem features include low-time cepstra, voiced-unvoiced decision, and cepstral coefficients from low frequency restricted spectra. The NHSS database facilitates such comparative studies between speech and singing.

## 4.3. Model-based Alignment with DTW

![](images/ac08e125f25431c91d382c1acca01014ea038cc317be32c0a8f5c21d373b1fad.jpg)  
Figure 8: Temporal alignment between speech and singing using model-based alignment with DTW.

The DTW technique compares MFCCs or tandem features numerically without referring to any prior knowledge, either spectral, phonetic, or linguistic. We call it the feature-based approach. The model-based approach is a speech recognition based technique that employs acoustic models from speech and singing to perform text-waveform alignment [76]. As depicted in Figure 8, we first obtain the speech and singing word boundaries from model-based alignment, we then apply feature-based DTW alignment to obtain the frame-level alignment.

We note that in this study, we do not use the available manual word boundaries as anchor points, instead we employ acoustic models to initially find the word boundaries. This generalizes the method to be applicable for any pair of parallel speech and singing signals, without any word boundary information.

The model-based forced alignment benefits from the acoustic model that is trained on large database to obtain a coarse alignment at word-level. This is followed by a feature-based DTW to obtain a fine alignment at frame level. The two-stage alignment strategy avoids the propagated error when applying DTW over long utterances. This study is reported in [76] using an earlier version of the NHSS database. The study suggests that speech-to-singing alignment relies on both adequate acoustic features and effective alignment techniques. Speech-tosinging alignment remains a challenge that is worthy of further research.

Table 14: Median word boundary deviation (MWBD) resulting from DTW in speech-to-singing alignment over the entire NHSS database.
<table><tr><td rowspan=1 colspan=1>DTW :alignment</td><td rowspan=1 colspan=1>Feature dim</td><td rowspan=1 colspan=1>MWBD (sec)</td></tr><tr><td rowspan=1 colspan=1>MFCC features</td><td rowspan=1 colspan=1>60</td><td rowspan=1 colspan=1>0.181</td></tr><tr><td rowspan=1 colspan=1>Tandem features</td><td rowspan=1 colspan=1>45</td><td rowspan=1 colspan=1>0.165</td></tr><tr><td rowspan=1 colspan=1>Model-based alignment</td><td rowspan=1 colspan=1>39</td><td rowspan=1 colspan=1>0.072</td></tr></table>

## 4.4. Experiments

For evaluation of the three alignment methods discussed above, we consider all speech and singing utterances in the NHSS database. Each of the above mentioned methods is applied to obtain the frame-level temporal alignment between the paired speech and singing utterances.

The alignment error is reported in terms of median word boundary deviation (MWBD). To compute the MWBD, we use the manually marked word labels for speech and singing in the NHSS database as ground-truth timestamps. To calculate MWBD, we first find the aligned frame of singing corresponding to each manually marked word boundary in speech. The difference between this aligned frame of singing and corresponding manually marked singing word boundary is referred to as word boundary deviation (WBD) [73, 76]. MWBD is obtained by calculating the median value of WBD over all the utterances. This speech-to-singing alignment error is significantly different from the word boundary deviation reported in Table 5.

We report the alignment errors in Table 14. We can observe a high MWBD of 0.181 sec with MFCC features. The performance improves to 0.165 with the tandem features. However, the model-based alignment with DTW gives the best performance among the three methods under consideration. We note that feature-based techniques are straightforward that give reasonable frame-level alignment, while the model-based technique is more accurate, that depends on external resources, such as speech recognition engines. The model-based technique typically only provides phoneme-level alignment. A combination of feature-based and model-based methods is therefore a promising solution.

With the recent advances of alignment techniques, temporally aligned parallel utterances can be employed for a multitude of applications, such as analysis of voice production mechanism behind speech and singing sounds, speechto-singing conversion, and speech/singing synthesis studies.

## 5. Speech-to-Singing Conversion

We carry out another experiment on NHSS for speechto-singing conversion , that serves as a reference system for readers. In speech-to-singing conversion, we convert the read speech by a user (user’s speech) into his/her singing with the same lyrical content. The basic idea of speech-tosinging conversion is to transform the prosody and spectral features from the user’s speech to those of the reference singing while preserving the speaker identity of the user. In this work, we particularly focus on template-based speechto-singing conversion, where we keep the prosody same as that of the reference singing.

As the NHSS database consists of parallel speech and singing data from multiple speakers, it facilitates the study of both speaker dependent and speaker independent spectral mapping/conversion from speech to singing. We perform neural network based spectral mapping to convert the spectral features of speech to that of the singing voice. Although the amount of data in the NHSS database limited, this database is sufficient for training a neural network model for spectral mapping [77]. The speech-to-singing conversion methods presented in this section are previously explored in [45]. The difference between the experiments presented in this work and in [45] is in terms of the amount of train and test data. In this work, we aim to use the entire NHSS database for the experiments to provide reference systems, and to demonstrate it’s application specific significance.

We compare three speech-to-singing conversion approaches, namely, zero-effort transfer, speaker-dependent spectral mapping, and speaker-independent spectral mapping. In all the methods, we use the manually annotated word boundaries and tandem features with DTW to obtain the alignment between the frames of speech and singing.

## 5.1. Zero-effort Transfer

Zero-effort transfer refers to the template-based speechto-singing conversion without spectral mapping. Figure 9 demonstrates the process of the zero-effort transfer approach. Given the user’s speech and template singing utterances, we first extract Mel cepstral coefficients (MCCs), F0, and aperiodic component (AP) from both. Then we employ DTW [73, 74] on the tandem features to obtain temporal alignment between the user’s speech and template singing, as discussed in Section 4.2. According to the frame-wise temporal alignment information, we align the speech MCCs to match the template singing duration. With aligned speech MCCs, and the F0 and AP of template singing, we generate the converted singing voice through the synthesis module.

![](images/29dfd5bee9c5715348a7c49b0d83e4e39b315358a4c97d28d4a8ed42168350c0.jpg)  
Figure 9: Block diagram of the zero-effort transfer method.

## 5.2. Speaker-Dependent Spectral Mapping

As discussed in Section 3.4, there exists significant differences between speech and singing spectrum, even for the same linguistic content. To improve the converted singing voice quality, we can use spectral mapping to accommodate singing specific attributes into the speech spectra while retaining the voice identity of the speaker. Speaker-dependent (SD) spectral mapping model learns the transformation to map speech spectra to singing for each user [45].

![](images/7855e3a005d7fdfb84826c4abd28c72836b183359e28a19925a72e340b4cafb8.jpg)  
Figure 10: Block diagram for the run-time conversion stage of the speaker-dependent (SD) spectral mapping. The SD model is trained as described in Section 5.2.

At the run-time conversion stage shown in Figure 10, given the user’s speech and template singing, we first obtain AP and F0 features from template singing and aligned speech MCCs from the user’s speech, as discussed in Section 5.1. The aligned speech MCCs are then taken as the input for the trained SD model to predict the singing MCCs. The converted singing sample is generated using the converted MCCs together with the template’s singing F0 and AP parameters.

## 5.3. Speaker-Independent Spectral Mapping

![](images/15d9c067a07c921b6855fcddb4a6276c72038f69233e20142df4dbafc841f33f.jpg)  
Figure 11: Block diagram for the run-time conversion stage of the speaker-independent (SI) spectral mapping. The SI model is trained as described in Section 5.3.

The parallel speech and singing voice recordings from multiple singers in the NHSS database facilitate to develop speaker-independent (SI) spectral mapping model for speech-to-singing conversion. In SI spectral mapping, we train an average transformation function with parallel speech and singing data from multiple speakers. While an i-vector is used to control the speaker identity of generated singing. During the training stage of SI spectral mapping, we use i-vectors as part of the input features to differentiate speakers during the SI model training [45]. Moreover, it is known that the amplitudes of the formants in singing voice are modulated in synchronization with the vibratos in singing F0 contours [39, 78–80]. Hence, we introduce the singing F0 and AP parameters as the joint input features with aligned speech MCCs and i-vectors to form the acoustic features to train the SI spectral mapping model.

The run-time conversion is similar to that of the speaker dependent spectral mapping except that the spectral mapping is now conditioned on the speaker’s i-vector as shown in Figure 11. The trained SI model is used to map the input features to the converted singing MCCs. The converted singing can be finally synthesized using the converted MCCs and template’s singing F0, AP parameters.

## 5.4. Experimental Setup

We now compare the three speech-to-singing conversion approaches through experiments on the NHSS database.

• Zero-effort: The template-based speech-to-singing conversion system without spectral mapping, as described in Section 5.1.

• SD: The template-based speech-to-singing conversion system with SD spectral mapping, as described in Section 5.2, where the input features vector (120-dim) consists of aligned speech MCCs (40-dim) and their delta and delta-delta coefficients.

• SI: The template-based speech-to-singing conversion system with SI spectral mapping using i-vectors, as described in Section 5.3. In this case, the input feature (187-dim), includes aligned speech MCCs (40-dim), singing log F 0 (1-dim), singing AP (1- dim) with their delta and delta-delta coefficients, the voiced/unvoiced flag (1-dim) and i-vectors (60-dim).

Table 15: Details of the NHSS database in the three speech-tosinging experiments.
<table><tr><td rowspan=1 colspan=5>Training stage</td></tr><tr><td rowspan=1 colspan=1>Method→</td><td rowspan=1 colspan=1>Zero-effort</td><td rowspan=1 colspan=2>SD</td><td rowspan=1 colspan=1>SI</td></tr><tr><td rowspan=1 colspan=1>Speakers/singers</td><td rowspan=1 colspan=1>N/A</td><td rowspan=1 colspan=1>M03</td><td rowspan=1 colspan=1>F03</td><td rowspan=1 colspan=1>All except M03&amp; F03</td></tr><tr><td rowspan=1 colspan=1>#Songs</td><td rowspan=1 colspan=1>N/A</td><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>80</td></tr><tr><td rowspan=1 colspan=1>#Utterances</td><td rowspan=1 colspan=1>N/A</td><td rowspan=1 colspan=1>240</td><td rowspan=1 colspan=1>226</td><td rowspan=1 colspan=1>2,212</td></tr><tr><td rowspan=1 colspan=5>Testing stage</td></tr><tr><td rowspan=1 colspan=1>Method→</td><td rowspan=1 colspan=4>Zero-effort/SD/SI</td></tr><tr><td rowspan=1 colspan=1>Speakers/singers</td><td rowspan=1 colspan=2>M03</td><td rowspan=1 colspan=2>F03</td></tr><tr><td rowspan=1 colspan=1>#Songs</td><td rowspan=1 colspan=2>2</td><td rowspan=1 colspan=2>2</td></tr><tr><td rowspan=1 colspan=1>#Utterances</td><td rowspan=1 colspan=2>47</td><td rowspan=1 colspan=2>55</td></tr></table>

## 5.4.1. Data Description

In Table 15, we present a summary of the data used for different experiments. We train two SD models on one male and one female singer, namely M03 and F03, with 8 songs of each singer. While an SI model is trained with 8 singers, including 4 male (M01, M02, M04, M05) and 4 female (F01, F02, F04, F05) singers. In total, the training data consists of 2,212 utterances from 80 songs. We use 102 non-overlapping utterances from M03 and F03 for the evaluation of all three models. All the objective and subjective evaluation results are reported based on the same test set. In this experiment, all the audio signals are downsampled to 16 kHz.

## 5.4.2. Feature Extraction

We use WORLD vocoder [81] to extract the spectrum (513-dim), AP (1-dim), and F0 (1-dim) for both speech and singing utterances with 25 ms framesize and 5 msec framehift. We compute 40-dimensional MCCs from the spectrum using the speech signal processing toolkit (SPTK) 2. The 60-dimensional i-vectors are extracted for each speaker as discussed in [82].

## 5.4.3. Network Configuration

We use the same neural network architecture for all the spectral mapping models. The network consists of two bidirectional long short-term memory (BLSTM) layers with 512 hidden units in each layer. The network output is 120-dimensional, including singing MCCs (40-dim) with their delta and delta-delta coefficients. Adam optimizer is used for model training with the learning rate and momentum of 0.002 and 0.9, respectively, and the minibatch size is 10. We use Merlin toolkit [83] for the training of all the models.

In the conversion phase, the maximum likelihood parameter generation (MLPG) algorithm is employed to refine the spectral parameter trajectory [84], followed by a spectral enhancement post-filtering in the cepstral domain.

## 5.5. Objective Evaluation

We employ Mel-cepstral distortion (MCD) as the objective measure, which is calculated as follows,

$$
\mathrm { M C D [ d B ] } = \frac { 1 0 } { \ln 1 0 } \sqrt { 2 \sum _ { d = 1 } ^ { D } ( c _ { d } - c _ { d } ^ { \mathrm { c o n v e r t e d } } ) ^ { 2 } } ,\tag{8}
$$

where $c _ { d }$ and $c _ { d } ^ { \mathrm { c o n v e r t e d } } \mathrm { a r e } d ^ { \mathrm { t h } }$ dimension of singing and the converted MCCs, respectively. D denotes the dimension of MCCs. A lower MCD value indicates a smaller distortion.

Table 16: Objective and subjective evaluation results in terms of Mel-cepstral distortion (MCD) and mean opinion score (MOS) with 95% confidence intervals, respectively, for the original singing and the synthesized singing outputs from SI, SD, and zero-effort systems.
<table><tr><td rowspan=1 colspan=1>Method ↓</td><td rowspan=1 colspan=1>Average MCD(dB)</td><td rowspan=1 colspan=1>MOS</td></tr><tr><td rowspan=1 colspan=1>Zero-effort</td><td rowspan=1 colspan=1>8.89</td><td rowspan=1 colspan=1>2.80</td></tr><tr><td rowspan=1 colspan=1>SD</td><td rowspan=1 colspan=1>7.28</td><td rowspan=1 colspan=1>2.92</td></tr><tr><td rowspan=1 colspan=1>SI</td><td rowspan=1 colspan=1>6.85</td><td rowspan=1 colspan=1>3.55</td></tr><tr><td rowspan=1 colspan=1>Original singing</td><td rowspan=1 colspan=1>N/A</td><td rowspan=1 colspan=1>4.53</td></tr></table>

We present the objective evaluation results in Table 16. From Table 16, we observe that the systems with spectral mapping (SD, SI) perform better with lower MCD values than the system without spectral mapping (zeroeffort) (8.89 dB). This suggests that the spectral mapping improves the speech-to-singing conversion. While comparing the performance of SD and SI, we observe that the SI model outperforms the SD model, with average MCD values of 6.85 dB and 7.28 dB, respectively. These observations indicate the effectiveness of the SI model utilizing multi-speaker speech and singing parallel data for speechto-singing conversion.

## 5.6. Subjective Evaluation

To further evaluate the quality and naturalness of the converted singing voice, we conduct three different subjective evaluations, which are mean opinion score (MOS), AB, and XAB preference tests. 25 listeners participate in all the three tests. For each test, 15 samples are randomly selected from each system, which results in 45 samples for individual listening test. In the MOS test, listeners are asked to rate the quality and naturalness ranging from 1 (poor) to 5 (excellent) for the samples of all three systems. In the AB preference test, one singing sample is picked from system A and another is from system B. A listener is asked to select the better sample in terms of the quality of synthesized singing. In the XAB preference test, given reference target singing X, listeners are asked to choose which one is more similar to X from samples of the systems A and $\mathrm { B } ,$ to evaluate the converted singing in terms of speaker similarity. We have provided the converted singing samples corresponding to different speech-to-singing conversion methods for listening in 3

1) Mean opinion score (MOS) test: In Table 16, we depict the MOS values of different speech-to-singing conversion systems with 95% confidence intervals. From Table 16, we can observe that the SI model (3.77) significantly outperforms the SD model (2.94) and zeroeffort (2.86) in terms of the naturalness of synthesized/converted singing voice. The better performance of the system with the SI model is expected due to the use of multi-speaker data for training the spectral conversion model. These results also resonate with the objective evaluation performance shown in Table 16.

![](images/a1fc2aff91d449fc9f7c37e8b991846a2a712206cb292acbffc428695e8dc65d.jpg)  
(a)AB

![](images/23268f1ecbdaf75dec090b626ddf08e86d788748bf99a0f35afef9e1ffcd8eee.jpg)  
Figure 12: (a) AB preference, and (b) XAB preference test results with 95% confidence intervals comparing the SI vs SD systems, and SI vs zero-effort systems; NP stands for no preference.

2) AB preference test: We carry out an AB preference test to assess the comparative singing quality among different speech-to-singing conversion systems. In Figure 12 (a), we present the preference scores with 95% confidence intervals. We observe that the SI model (89%) significantly outperforms zero-effort (7%), which demonstrates the effectiveness of the spectral mapping in terms of improving the converted singing quality. We also observe that the SI model (81%) performs significantly better than the SD model (6%). This suggests that the SI model benefits from the training on the multi-speaker NHSS database.

3) XAB preference test: We conduct an XAB preference test to assess the speaker similarity for each of the three speech-to-singing conversion systems. In Figure 12 (b), we show the preference scores with 95% confidence intervals. The performance of the three systems follows the same trend as that of the AB preference test. Again, we observe that the SI model significantly outperforms both the zero-effort and SD models in terms of speaker similarity. This suggests that the use of the i-vectors in the SI model are beneficial to retain the target speaker’s identity.

To summarize, both objective and subjective evaluation results confirm that the SI model trained with multispeaker data performs significantly better than the zeroeffort and SD models. This study demonstrates the prevalent significance of the presented speech and singing parallel database in the development of a speech-to-singing conversion system.

## 6. Conclusion

In this paper, we present the development of the NHSS database, which consists of 7 hours of speech and singing parallel recordings from multiple singers, along with utterance- and word-level annotations for the entire database. We discuss data collection, processing, and organization of the database in detail. We analyse some similar and distinctive prosodic characteristics of speech and singing with respect to the presented database.

We demonstrate that the NHSS database can be potentially used in the research of speech-to-singing alignment, spectral mapping, and conversion. We carry out two case studies, temporal alignment between speech and singing, and speech-to-singing voice conversion using spectral mapping. The presented systems can be used as the reference systems on the NHSS database.

The NHSS database can be used to further the comparative study between speech and singing, and benefit applications like lyrics recognition, singer recognition, singing voice conversion, and so on. This database is made publicly available through the website 1 for research purposes.

## 7. Acknowledgement

This research work is supported by Academic Research Council, Ministry of Education (ARC, MOE). Grant:

MOE2018-T2-2-127. Title: Learning Generative and Parameterized Interactive Sequence Models with RNNs.

## References

[1] J. S. Garofolo, L. F. Lamel, W. M. Fisher, J. G. Fiscus, D. S. Pallett, N. LDahlgren, V. Zue, TIMIT acoustic phonetic continuous speech corpus, Linguistic Data Consortium (1993).

[2] J. J. Godfrey, E. C. Holliman, J. McDaniel, SWITCHBOARD: Telephone speech corpus for research and development, in: International Conference on Acoustics, Speech, and Signal Processing (ICASSP), Vol. 1, 1992, pp. 517–520.

[3] V. Panayotov, G. Chen, D. Povey, S. Khudanpur, Librispeech: an ASR corpus based on public domain audio books, in: IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 2015, pp. 5206–5210.

[4] D. B. Paul, J. M. Baker, The design for the Wall Street Journalbased CSR corpus, in: Proceedings of the workshop on Speech and Natural Language, Association for Computational Linguistics, 1992, pp. 357–362.

[5] J. Carletta, S. Ashby, S. Bourban, M. Flynn, M. Guillemot, T. Hain, J. Kadlec, V. Karaiskos, W. Kraaij, M. Kronenthal, et al., The AMI meeting corpus: A pre-announcement, in: International workshop on machine learning for multimodal interaction, Springer, 2005, pp. 28–39.

[6] H.-G. Hirsch, D. Pearce, The Aurora experimental framework for the performance evaluation of speech recognition systems under noisy conditions, in: ASR2000-Automatic Speech Recognition: Challenges for the new Millenium ISCA Tutorial and Research Workshop (ITRW), 2000.

[7] R. Leonard, A database for speaker-independent digit recognition, in: International Conference on Acoustics, Speech, and Signal Processing (ICASSP), Vol. 9, IEEE, 1984, pp. 328–331.

[8] A. F. Martin, C. S. Greenberg, NIST 2008 speaker recognition evaluation: Performance across telephone and room microphone channels, in: INTERSPEECH, 2009, pp. 2579–2582.

[9] A. Nagrani, J. S. Chung, W. Xie, A. Zisserman, Voxceleb: Large-scale speaker verification in the wild, Computer Speech & Language 60 (2020) 101027.

[10] K. A. Lee, A. Larcher, G. Wang, P. Kenny, N. Br¨ummer, D. v. Leeuwen, H. Aronowitz, M. Kockmann, C. Vaquero, B. Ma, et al., The reddots data collection for speaker recognition, in: INTERSPEECH, 2015, pp. 2996–3000.

[11] A. Larcher, K. A. Lee, B. Ma, H. Li, Text-dependent speaker verification: Classifiers, databases and RSR2015, Speech Communication 60 (2014) 56–77.

[12] J. Kominek, A. W. Black, The CMU Arctic speech databases, in: Fifth ISCA workshop on speech synthesis (SSW5), 2004, pp. 223–224.

[13] B. Sharma, S. M. Prasanna, Speech synthesis in noisy environment by enhancing strength of excitation and formant prominence., in: INTERSPEECH, 2016, pp. 131–135.

[14] C. Veaux, J. Yamagishi, K. MacDonald, CSTR VCTK corpus: English multi-speaker corpus for CSTR voice cloning toolkit, University of Edinburgh. The Centre for Speech Technology Research (CSTR)doi:http://dx.doi.org/10.7488/ds/1994.

[15] K. Ito, The LJ speech dataset, Available at, https://keithito. com/LJ-Speech-Dataset/ (2017).

[16] S. J. King, V. Karaiskos, The blizzard challenge 2011, 2011.

[17] S. J. King, V. Karaiskos, The blizzard challenge 2013, 2013.

[18] G. Meseguer-Brocal, A. Cohen-Hadria, G. Peeters, DALI: A large Dataset of synchronized Audio, LyrIcs and notes, automatically created using teacher-student machine learning paradigm, in: International Society for Music Information Retrieval Conference (ISMIR), 2018, pp. 431–437.

[19] S. Sing!, Smule digital archive mobile performances(damp), https://ccrma.stanford.edu/damp/, [Online; accessed 08- January-2020] (2010).

[20] C. Gupta, R. Tong, H. Li, Y. Wang, Semi-supervised lyrics and solo-singing alignment, in: International Society for Music Information Retrieval Conference (ISMIR), 2018, pp. 600–607.

[21] T.-S. Chan, T.-C. Yeh, Z.-C. Fan, H.-W. Chen, L. Su, Y.-H. Yang, R. Jang, Vocal activity informed singing voice separation with the iKala dataset, in: IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 2015, pp. 718–722.

[22] Z. Rafii, A. Liutkus, F.-R. St¨oter, S. I. Mimilakis, R. Bittner, The MUSDB18 corpus for music separation (Dec. 2017). URL https://doi.org/10.5281/zenodo.1117372

[23] T. Bertin-Mahieux, D. P. Ellis, B. Whitman, P. Lamere, The million song dataset, in: International Society for Music Information Retrieval Conference (ISMIR), 2011, pp. 591–596.

[24] D. Bogdanov, A. Porter, H. Schreiber, J. Urbano, S. Oramas, The AcousticBrainz genre dataset: Multi-source, multi-level, multi-label, and large-scale, in: International Society for Music Information Retrieval Conference (ISMIR), 2019, pp. 360–367.

[25] M. Schedl, P. Knees, G. Widmer, Investigating web-based approaches to revealing prototypical music artists in genre taxonomies, in: 1st International Conference on Digital Information Management, 2006, pp. 519–524.

[26] C. McKay, D. McEnnis, I. Fujinaga, A large publicly accessible prototype audio database for music research, in: International Society for Music Information Retrieval Conference (ISMIR), 2006, pp. 160–163.

[27] D. P. Ellis, Classifying music audio with timbral and chroma features, in: International Society for Music Information Retrieval Conference (ISMIR), 2007, pp. 339–340.

[28] P. Knees, E. Pampalk, G. Widmer, Artist classification with web-based data, in: International Society for Music Information Retrieval Conference (ISMIR), 2004, pp. 517–524.

[29] B. Sharma, R. K. Das, H. Li, On the Importance of Audio-Source Separation for Singer Identification in Polyphonic Music, in: INTERSPEECH, 2019, pp. 2020–2024. doi:10.21437/ Interspeech.2019-1925.

[30] A. Aljanaki, F. Wiering, R. C. Veltkamp, Studying emotion induced by music through a crowdsourcing game, Information Processing & Management 52 (1) (2016) 115–128.

[31] M. Soleymani, M. N. Caro, E. M. Schmidt, C.-Y. Sha, Y.-H. Yang, 1000 songs for emotional analysis of music, in: Proceedings of the 2nd ACM international workshop on Crowdsourcing for multimedia, 2013, pp. 1–6.

[32] A. Aljanaki, Y.-H. Yang, M. Soleymani, Developing a benchmark for emotional analysis of music, PloS one 12 (3) (2017) 1–22.

[33] Z. Duan, H. Fang, B. Li, K. C. Sim, Y. Wang, The NUS sung and spoken lyrics corpus: A quantitative comparison of singing and speech, in: Asia-Pacific Signal and Information Processing Association Annual Summit and Conference, IEEE, 2013, pp. 1–9.

[34] C. L. Hsu, J. S. R. Jang, On the improvement of singing voice separation for monaural recordings using the MIR-1K dataset, IEEE Transactions on Audio, Speech, and Language Processing 18 (2) (2009) 310–319.

[35] Y. Shi, J. Zhou, Y. Long, Y. Li, H. Mao, Addressing textdependent speaker verification using singing speech, Applied Sciences 9 (13) (2019) 2636.

[36] Y. Shi, J. Zhou, Y. Long, Y. Li, H. Mao, Rss database (Jun. 2019). doi:10.5281/zenodo.3241566. URL https://doi.org/10.5281/zenodo.3241566

[37] X. Gao, B. Sisman, R. K. Das, K. Vijayan, NUS-HLT spoken lyrics and singing (SLS) corpus, in: International Conference on Orange Technologies (ICOT), 2018, pp. 1–6.

[38] B. Lindblom, J. Sundberg, The human voice in speech and singing, in: Springer Handbook of Acoustics, Springer, New York, 2014, pp. 703–746.

[39] H. Fujisaki, Dynamic characteristics of voice fundamental frequency in speech and singing, in: The production of speech, Springer, 1983, pp. 39–55.

[40] J. Sundberg, The level of the ‘singing formant’ and the source spectra of professional bass singers, Quarterly Progress and Status Report: STL-QPSR 11 (4) (1970) 21–39.

[41] K. Vijayan, H. Li, T. Toda, Speech-to-singing voice conversion:

The challenges and strategies for improving vocal conversion processes, IEEE Signal Processing Magazine 36 (1) (2018) 95– 102.

[42] M. Dong, S. W. Lee, H. Li, P. Chan, X. Peng, J. W. Ehnes, D. Huang, I2R speech2singing perfects everyone’s singing, in: INTERSPEECH, 2014, pp. 2148–2149.

[43] L. Cen, M. Dong, P. Chan, Template-based personalized singing voice synthesis, in: International Conference on Acoustics, Speech and Signal Processing (ICASSP), IEEE, 2012, pp. 4509– 4512.

[44] C. Gupta, K. Vijayan, B. Sharma, X. Gao, H. Li, NUS speak-tosing : A web platform for personalized speech-to-singing conversion, in: Show & Tell, INTERSPEECH, 2019, pp. 2376–2377.

[45] X. Gao, X. Tian, R. K. Das, Y. Zhou, H. Li, Speakerindependent spectral mapping for speech-to-singing conversion, in: IEEE Asia-Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC), 2019, pp. 159–164.

[46] J. Sundberg, T. D. Rossing, The science of singing voice, Vol. 87, ASA, 1990.

[47] M. A. Dayme, Dynamics of the singing voice, Springer Science & Business Media, 2009.

[48] T. Saitou, N. Tsuji, M. Unoki, M. Akagi, Analysis of acoustic features affecting “singing-ness” and its application to singingvoice synthesis from speaking-voice, in: INTERSPEECH, 2004, pp. 1925–1928.

[49] Y. Ohishi, M. Goto, K. Itou, K. Takeda, On the human capability and acoustic cues for discriminating the singing and the speaking voices, 2006, pp. 1831–1837.

[50] M. McAuliffe, M. Socolof, S. Mihuc, M. Wagner, M. Sonderegger, Montreal forced aligner: Trainable text-speech alignment using kaldi., in: INTERSPEECH, 2017, pp. 498–502.

[51] Montreal-forced-aligner, https://github.com/ MontrealCorpusTools/Montreal-Forced-Aligner, [Online; accessed 26-Nobvember-2018].

[52] D. Povey, A. Ghoshal, G. Boulianne, L. Burget, O. Glembek, N. Goel, M. Hannemann, P. Motlicek, Y. Qian, P. Schwarz, et al., The Kaldi speech recognition toolkit, in: IEEE workshop on automatic speech recognition and understanding, no. EPFL-CONF-192584, IEEE Signal Processing Society, 2011.

[53] A. Mesaros, T. Virtanen, Automatic recognition of lyrics in singing, EURASIP Journal on Audio, Speech, and Music Processing (2010) ArticleID : 546047.

[54] B. Sharma, C. Gupta, H. Li, Y. Wang, Automatic lyrics-toaudio alignment on polyphonic music using singing-adapted acoustic models, in: International Conference on Acoustics, Speech and Signal Processing (ICASSP), IEEE, 2019, pp. 396– 400.

[55] P. Boersma, D. Weenink, Praat: doing phonetics by computer, http://www.fon.hum.uva.nl/praat/, [Online; accessed 08-April-2020].

[56] J. Sundberg, I. R. Titze, R. Scherer, Phonatory control in male singing: A study of the effects of subglottal pressure, fundamental frequency, and mode of phonation on the voice source, Journal of Voice 7 (1) (1993) 15 – 29.

[57] C. T. Herbst, M. Hess, F. M¨uller, J. G. Svec, J. Sundberg, ˇ Glottal adduction and subglottal pressure in singing, Journal of Voice 29 (4) (2015) 391 – 402.

[58] G. Seshadri, B. Yegnanarayana, Perceived loudness of speech based on the characteristics of glottal excitation source, The Journal of the Acoustical Society of America 126 (4) (2009) 2061–2071.

[59] S. Werner, E. Keller, Fundamentals of speech synthesis and speech recognition: Basic concepts, state of the art, and future challenges, chapter prosodic aspects of speech, E. Keller (1994) 23–40.

[60] B. Sharma, Y. Wang, Automatic evaluation of song intelligibility using singing adapted stoi and vocal-specific features, IEEE/ACM Transactions on Audio, Speech, and Language Processing 28 (2019) 319–331.

[61] B. B. Monson, E. J. Hunter, A. J. Lotto, B. H. Story, The

perceptual significance of high-frequency energy in the human voice, Frontiers in psychology 5 (2014) 587.

[62] B. B. Monson, A. J. Lotto, B. H. Story, Detection of highfrequency energy level changes in speech and singing, The Journal of the Acoustical Society of America 135 (1) (2014) 400–406.

[63] C. Gupta, E. Yılmaz, H. Li, Automatic lyrics alignment and transcription in polyphonic music: Does background music help?, in: ICASSP 2020-2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), IEEE, 2020, pp. 496–500.

[64] B. Sharma, S. M. Prasanna, Sonority measurement using system, source, and suprasegmental information, IEEE/ACM Transactions on Audio, Speech, and Language Processing 25 (3) (2016) 505–518.

[65] B. Sharma, S. M. Prasanna, Vowel onset point detection using sonority information., in: INTERSPEECH, 2017, pp. 444–448.

[66] B. Sharma, Improving quality of statistical parametric speech synthesis using sonority information, Ph.D. thesis (2018).

[67] B. Sharma, S. Prasanna, Faster prosody modification using time scaling of epochs, in: 2014 Annual IEEE India Conference (IN-DICON), IEEE, 2014, pp. 1–5.

[68] L. Rabiner, On the use of autocorrelation analysis for pitch detection, IEEE transactions on acoustics, speech, and signal processing 25 (1) (1977) 24–33.

[69] G. Tzanetakis, A. Ermolinskyi, P. Cook, Pitch histograms in audio and symbolic music information retrieval, Journal of New Music Research 32 (2) (2003) 143–152.

[70] C. Gupta, H. Li, Y. Wang, Automatic leaderboard: Evaluation of singing quality without a standard reference, IEEE/ACM Transactions on Audio, Speech, and Language Processing 28 (2020) 13–26.

[71] J. M. Grey, J. W. Gordon, Perceptual effects of spectral modifications on musical timbres, The Journal of the Acoustical Society of America 63 (5) (1978) 1493–1500.

[72] B. Sharma, S. M. Prasanna, Enhancement of spectral tilt in synthesized speech, IEEE Signal Processing Letters 24 (4) (2017) 382–386.

[73] K. Vijayan, X. Gao, H. Li, Analysis of speech and singing signals for temporal alignment, in: IEEE Asia-Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC), 2018, pp. 1893–1898.

[74] H. Sakoe, S. Chiba, A. Waibel, K. Lee, Dynamic programming algorithm optimization for spoken word recognition, Readings in speech recognition 159 (1990) 224.

[75] L. Cen, M. Dong, P. Chan, Segmentation of speech signals in template-based speech to singing conversion, in: Asia-Pacific Signal and Information Processing Association Annual Summit and Conference, 2011, pp. 1–4.

[76] B. Sharma, H. Li, A combination of model-based and featurebased strategy for speech-to-singing alignment, in: INTER-SPEECH, 2019, pp. 624–628.

[77] L. Sun, S. Kang, K. Li, H. Meng, Voice conversion using deep bidirectional long short-term memory based recurrent neural networks, in: 2015 IEEE international conference on acoustics, speech and signal processing (ICASSP), IEEE, 2015, pp. 4869– 4873.

[78] T. L. New, M. Dong, P. Chan, X. Wang, B. Ma, H. Li, Voice conversion: From spoken vowels to singing vowels, in: IEEE International Conference on Multimedia and Expo (ICME), 2010, pp. 1421–1426.

[79] N. Henrich, J. Smith, J. Wolfe, Vocal tract resonances in singing: Strategies used by sopranos, altos, tenors, and baritones, The Journal of the Acoustical Society of America 129 (2) (2011) 1024–1035.

[80] P. Oncley, Frequency, amplitude, and waveform modulation in the vocal vibrato, The Journal of the Acoustical Society of America 49 (1A) (1971) 136–136.

[81] M. Morise, F. Yokomori, K. Ozawa, WORLD: a vocoder-based high-quality speech synthesis system for real-time applications, IEICE TRANSACTIONS on Information and Systems 99 (7) (2016) 1877–1884.

[82] N. Dehak, P. J. Kenny, R. Dehak, P. Dumouchel, P. Ouellet, Front-end factor analysis for speaker verification, IEEE Transactions on Audio, Speech, and Language Processing 19 (4) (2010) 788–798.

[83] Z. Wu, O. Watts, S. King, Merlin: An open source neural network speech synthesis system., in: The 9th ISCA Speech Synthesis Workshop (SSW), 2016, pp. 202–207.

[84] K. Tokuda, T. Yoshimura, T. Masuko, T. Kobayashi, T. Kitamura, Speech parameter generation algorithms for HMM-based speech synthesis, in: International Conference on Acoustics, Speech, and Signal Processing (ICASSP), Vol. 3, 2000, pp. 1315–1318.