Towards Automated Vocal Mode Classification in Healthy Singing Voice. An XGBoost

Decision Tree-Based Machine Learning Classifier

Sol, J.; Aaen, M.; Sadolin, C.; Bosch, L.F.M. ten

2026, Article / Letter to editor (Journal of Voice, 40, 1, (2026), pp. 251.e1-251.e16)

Doi link to publisher: https://doi.org/10.1016/j.jvoice.2023.09.006

Version of the following full text: Publisher’s version

Published under the terms of article 25fa of the Dutch copyright act. Please follow this link for the

Terms of Use: https://repository.ubn.ru.nl/page/termsofuse

Downloaded from: https://hdl.handle.net/2066/305863

Download date: 2026-07-07

## Note:

To cite this publication please use the final published version (if applicable).

# Towards Automated Vocal Mode Classification in Healthy Singing Voice—An XGBoost Decision Tree-Based Machine Learning Classifier

⁎ Jeroen Sol, †,‡ Mathias Aaen, † Cathrine Sadolin, and § Louis ten Bosch, ⁎ §Nijmegen, the Netherlands, †Copenhagen K, Denmark, and ‡Nottingham, United Kingdom

Summary: Auditory-perceptual assessment is widely used in clinical and pedagogical practice for speech and singing voice, yet several studies have shown poor intra- and inter-rater reliability in both clinical and singing voice contexts. Recent advances in artificial intelligence and machine learning offer models for automated classification and have demonstrated discriminatory power in both pathological and healthy voice. This study develops and tests an XGBoost decision tree based machine learning classifier to develop automated vocal mode classification in healthy singing voice. Classification models trained on mel-frequency cepstrum coefficients, MFCC-Zero-Time Windowing, glottal features, voice quality features, and α-ratios demonstrated 92% average F1-score in distinguishing metallic and non-metallic singing for male singers and 87% average F1-score for female singers. The model distinguished vocal modes with 70% and 69% average F1-score for male and female samples, respectively. Model performance was compared to human auditory-perceptual assessments of 64 corresponding samples performed by 41 professional singers. The model performed with approximating or subpar performance to human assessors on task-matched problems. The XGBoost gains observed across tested features reveal that the most important attributes for the tested classification problems were MFCCs and α- ratios between high and low frequency energy, with models trained on only these features achieving performance not statistically significantly different from the best tested models. The best automated models in this study do not yet match human auditory-perceptual discrimination but improve on previously reported F1- average accuracies in automated classification in singing voice.

Key Words: Artificial intelligence–Machine learning–Vocal modes–Singing voice–Complete vocal technique.

## INTRODUCTION

Auditory-perceptual voice evaluation, that is, the procedure where a listener judges perceptual voice quality of a voice sample based on their subjective judgement, is one of the most readily-available, cost-effective, easy to perform, non-invasive, and therefore often-used approaches employed by voice scientists, clinicians, singing teachers, and singers in varying forms.1,2 In clinical contexts, auditoryperceptual evaluations form part of diagnostics, treatment planning and efficacy testing, and outcome measures,1,3–7 whereas in the singing studio it forms the basis for assessing a singer’s current voice use which informs the teacher’s choices related to vocal instruction and suggested improvement. Problematically, due to the subjective nature of human auditory-perceptual evaluation, intra-rater, and inter-rater reliability in perceptual evaluation is often questioned in both clinical and singing contexts.2,6,8–23

Not surprisingly, clinical research has looked to artificial intelligence (AI) and machine learning (ML) approaches, such as natural language processing, to develop automated detection of various voice disorders24–29 for reliable, valid, and fast assessment. Accordingly, recent advances demonstrate AI’s ability to automatically detect unhealthy versus healthy speaking voice using one and two-dimensional convolutional neural networks (1D- and 2D-CNNs)24,26,30 and deep neural networks25 using mel-frequency cepstral coefficients (MFCCs)31 and cepstral peak prominence (CPP)32 along with combined metrics such as the acoustic voice quality index.29,33 Many of these studies rely on CPP measures which have been previously shown to correlate with dysphonia,34–36 while log mel-spectrogram features and MFCCs are, in combination with deep learning, widely used in modern approaches of audio decoding and automated speech recognition (ASR).37–39 Recent ASR systems are substantially based on AI-based ML techniques leading to considerable improvement of performance compared to the modular classical approaches. This success is based on the combination of a non-linear feature extraction network (often a CNN), followed by an attention-based transformer network.40

Similarly, AI and ML techniques have been attempted to use in singing voice recognition for detecting singing samples in audio segments,41 classifying phonation mode and detecting singing voice especially in western operatic voice31,32,42–44 in what can be considered technology-assisted singing teaching, where technological feedback techniques aid singers in achieving vocal targets with improved accuracy and speed.45–47

Previous studies focusing on using ML for classifying phonation types in classical singing voice samples have shown somewhat moderate accuracy, with one initial study reporting an overall accuracy of 64% (range 50–70%) using support vector machine algorithms (SVMs)48 when distinguishing Breathy, Neutral, Flow, and Pressed phonation classes as defined in.49 Following, Stoller, and Dixon demonstrated an average F-measure of 78% using feed-forward neural networks and a decision tree based only on CPP, temporal flatness, and average energy on a similar zsation of phonation type noting the superiority of the decision tree model.50 Comparatively, a more recent study demonstrated 80% accuracy in female soprano voices and 85% accuracy in male baritone voices using Zero-Time-windowed MFCCs (MFCC-ZTWs) in an SVM also focused on the four phonation types. However, the phonation types Breathy, Neutral, Flow, and Pressed phonation are seldomly the categorisations used by singers and singing teachers to discriminate vocal technique, who instead often use other terminologies related to auditory-perceptual descriptions, vocal tract physiology, acoustics, and/or imagery to guide vocal instruction,15,17,19–21,51–60 see for example, discussions around registers55,61–64 (head/chest voice, mechanism M0-M3, etc.), vocal modes58,65–70 timbre,15,19,56,71,72 resonance,73 formant tuning,78–82 and more.

Correspondingly, this study develops and tests an automated recognition model for singing categorisation based on a singing voice pedagogical framework for the discrete categories of phonation. The model is based on a decisiontree machine learning classifier as an alternative algorithm to SVMs25 taking its point of departure in the pedagogical framework complete vocal technique (CVT), which characterises phonation across genres and styles into four overall perceptual categories called vocal modes determined by the parameters called density and metal.58,65,67,68,83–87 The four vocal modes are called Neutral (N),58,88 Curbing (C),65,88 Overdrive (O),68–70,88,89 and Edge (E).68,88 In several studies these modes have been investigated using a wide array of techniques, including endoscopic assessment, magnetic resonance imaging, electroglottography (EGG), long-term average spectrum (LTAS), computerised tomography (CT), aeroflow, and acoustic measures.56,58,65,66,68,69,83,84,88,90–93 The CVT framework separates vocal modes based on the parameters of ‘metal’ and ‘density’ both ranging from 0% to 100% as an alternative to register separations of vocal function.87,94 Previous studies of the vocal modes have related the ‘Metal’ parameter to increased contact quotient (Qx), increased maximum flow declination rate, left-skewing of the electroglottographic waveform, increased subglottal pressure, and pharyngeal narrowing58,65,68–70,88–90 (eg, anteriorposterior (AP) narrowing, increased twang, and elevated larynx) leading to audio-perceptual brilliance,95,96 brassiness,97 or ring,98 and higher SPL, Harmonics-to-noise-ratio (HNR), and normalised noise energy (NNE) measures. The ‘Density’ parameter, a term borrowing from physics to connote an auditory-perceptual description of the compactness or weight of a note, is related physiologically to the degree of thyroid forward tilt resulting in vocal fold elongation independent of f066,70,87,99,100 with decreases in density resulting in decreased Qx, decreased Shimmer and Jitter, and a decrease in audio-perceptual weightiness or filling in of the note.87,90,101 Previous auditory-perceptual panel assessments using human listeners have demonstrated that the vocal modes can be discriminated with 91–95% accuracy with only 1 day of training102 with several repeated panel studies demonstrating high inter-rater and intra-rater reliability for the CVT categories.56,83,93,102

In the CVT framework, the combination of varying amounts of metal and degrees of density determine the distinct vocal qualities with statistically discrete acoustic spectra and vocal fold vibratory patterns, organised into perceptual categories called ‘fuller density’, ‘reduced density’, ‘fuller metallic’, ‘reduced metallic’, and ‘non-metallic’.87,100 T he resulting vocal mode categories differ in audio-perceptual character, loudness, usable pitches, and measures of sound pressure level (SPL), Qx, CPP, Jitter, Shimmer, HNR, and NNE. A summary of previously reported values for the vocal modes can be found in Table 1.

TABLE 1.  
Intervals of Several Identifying Features for the CVT Modes.
<table><tr><td>Mode</td><td>Gender</td><td> SPL</td><td>Qx</td><td>CPP</td><td> Jitter First</td><td> Shimmer dB</td><td> NNE</td><td> HNR</td></tr><tr><td>NA</td><td>M</td><td>67.73-98.44</td><td>17.13-36.34</td><td>0.95-2.84</td><td>0.3-65.98</td><td>0.28-3.1</td><td>-30.01 to -0.98</td><td>6.98-25.34</td></tr><tr><td></td><td>f</td><td>79.47-96.69</td><td>13.66-43.37</td><td>1.03-4.61</td><td>1.32-76.15</td><td>0.2-2.52</td><td>-22.7 to 1.45</td><td>10.28-28.12</td></tr><tr><td>N</td><td>M</td><td>72.5-98.23</td><td>25.65-45.73</td><td>1.49-6.25</td><td>0.12-14.75</td><td>0.13-1.94</td><td>-41.09 to -2.91</td><td>17.95-33.17</td></tr><tr><td></td><td>f</td><td>86.16-105.04</td><td>28.39-45.28</td><td>2.84-7.49</td><td>0.26-61.76</td><td>0.07-0.54</td><td>-42.94 to 0.08</td><td>14.23-32.38</td></tr><tr><td>E</td><td>M</td><td>90.93-101.79</td><td>23.53-66.56</td><td>3.54-7.77</td><td>0.13-68.09</td><td>0.43-1.4</td><td>-24.3 to -3.62</td><td>5.14-19.55</td></tr><tr><td></td><td>f</td><td>98.46-104.37</td><td>34.01-64.24</td><td>7.06-10.35</td><td>0.45-3.64</td><td>0.5-1.19</td><td>-35.11 to -11.37</td><td>17.12-24.57</td></tr><tr><td>0</td><td>M</td><td>93.25-109.83</td><td>40.21-64.27</td><td>5.49-8.92</td><td>0.09-3.76</td><td>0.04-0.75</td><td>-35.37 to -10.43</td><td>18.11-30.14</td></tr><tr><td></td><td>f</td><td>98.84-111.23</td><td>34.74-62.02</td><td>6.52-10.66</td><td>0.15-2.79</td><td>0.01-0.76</td><td>-41.54 to -21.15</td><td>20.53-28.14</td></tr><tr><td>C</td><td>M</td><td>74.2-96.9</td><td>41.83-64.81</td><td>3.96-7.9</td><td>0.14-9.21</td><td>0.27-1.22</td><td>-29.96 to -8.13</td><td>13.68-24.55</td></tr><tr><td></td><td>f</td><td>89.25-99.07</td><td>36.11-54.76</td><td>5.66-8.5</td><td>0.3-4.51</td><td>0.3-0.88</td><td>-30.9 to -15.63</td><td>14.27-23.89</td></tr></table>

Notes: Noted are the minimum and maximum values in the datasets used in previous research.58,65 Abbreviations: NA, Neutral vocal mode with audibly added air; N, Neutral vocal mode; E, Edge vocal mode; O, Overdrive vocal mode; C, Curbing vocal mode.

This paper aims to develop and test a machine learning based model of healthy phonation according to the CVT classification. Accordingly, the study is centred around the following research questions, in increasing complexity:

1. Can a machine learning algorithm distinguish metallic and non-metallic singing as well as human auditory perception can, and if so, what are the distinguishing features?

2. Can a machine learning algorithm distinguish vocal modes as well as human auditory perception can, and if so, what are the distinguishing features?

3. Can a machine learning algorithm distinguish vocal mode subcategorisation based on density as well as human auditory perception can, and if so, what are the distinguishing features?

## METHODS

## Model selection

While earlier work on phonation type detection by Proutskova et al48 and Kadiri and Alku49 makes use of support vector machines, a recent study suggests the use of decision trees due to superior performance in the context of singing voice classification.50 Accordingly, this studies employs an XGBoost algorithm.103 XGBoost is a decision tree based gradient boosting algorithm that scales better with high-dimensional data than non-linear support vector machines and is able to capture feature interaction better than linear support vector machines, while offering insight into feature importance in the form of Gain, a measure of how much a feature contributes to the improvement of model accuracy.

## Feature selection

Previous research into the CVT vocal mode categorisation has used a variety of measures to show statistically significant differences,58,65,68,69 including measures reported in multi-dimensional voice profiles104 covering a combination of acoustic and electroglottographic measures. Moreover, MFCCs have shown discriminatory power in previous AI modelling for singing voice.48,49 Accordingly, the features selected for the model included:

Voice Quality features, consisting of sound intensity level (SIL), cepstral peak prominence (CPP),105 normalised noise energy (NNE),106 harmonics-to-noise ratio (HNR),107 and shimmer108

– α-ratios109

– LTAS-MFCCs110 and MFCC-ZTWs49

Glottal features, 111 consisting of the variance in time between glottal closure instants (Var GCI), average quasi-open quotient (avg QOQ), standard deviation of the quasi-open quotient (std QOQ), average normalised amplitude quotient (avg NAQ), standard deviation of the normalised amplitude quotient (std NAQ), average H1-H2 difference (avg H1H2), standard deviation of the H1-H2 difference (std H1H2), average harmonic richness factor (avg HRF), and standard deviation of the harmonic richness factor (std HRF).

Each set of features will be discussed in the following paragraphs in more detail.

## Voice quality features

Extant research into the CVT vocal modes58,65,68,69 has found statistically significant differences in the following specific voice quality features:

Average sound pressure level (SPL): The Neutral mode with audible air added has a lower average SPL than the Neutral mode without audible air added. Furthermore, the Overdrive mode has a higher average SPL than the Edge mode, while both the Overdrive and Edge modes have a higher average SPL than the Curbing mode. As vocal modes are also determined partially by loudness,87 average sound intensity level (SIL) was used in this research instead of SPL.

Contact Quotient (Qx): The Neutral mode with audible air added has a lower average Qx than the Neutral mode without audible air added. Furthermore, the Curbing mode and "Falsetto" as defined in69 have lower average Qx than the Overdrive mode. This research has focused on acoustical vocal mode detection, while Qx is calculated using an EGG. As such, it was not included as a feature.

Cepstral peak prominence (CPP):112–114 The Neutral mode with audible air added has a lower average CPP than the Neutral mode without audible air added. Furthermore, the Curbing mode has a lower average CPP than the Overdrive and Edge modes.

– Jitter: The Neutral mode with audible air added has a higher average Jitter than the Neutral mode without audible air added. However, no significant differences were found in the average Jitter of the Curbing, Overdrive, and Edge modes. As this research focuses only on the vocal modes without audible air added, Jitter was not included as a feature.

– Shimmer: The Neutral mode with audible air added has a higher average Shimmer than the Neutral mode without audible air added. Furthermore, the Curbing and Edge modes have higher Shimmer than the Overdrive mode.

– Normalised noise energy (NNE): The Neutral mode with audible air added has a higher average NNE than the Neutral mode without audible air added. Furthermore, the Curbing and Edge modes have higher average NNE than the Overdrive mode.

Harmonics-to-noise ratio (HNR): The Neutral mode with audible air added has a lower average HNR than the Neutral mode without audible air added. Furthermore, the Curbing and Edge modes have lower average HNR than the Overdrive mode.

Relative Average Perturbation (RAP): The Neutral mode with audible air added has a higher average RAP than the Neutral mode without audible air added. However, no significant differences were found in the average RAP of the Curbing, Overdrive, and Edge modes. As this research focuses only on the vocal modes without audible air added, RAP was not included as a feature.

Differences in these features have also been observed between full-density and reduced-density versions of the metallic modes,90 with the reduced-density Overdrive and Edge modes appearing to have lower SPL, lower Qx, lower CPP, higher NNE, and lower HNR than their full-density counterparts. Furthermore, the reduced-density Overdrive mode appeared to have a higher Shimmer than the fulldensity Overdrive mode, while the reduced-density Edge mode appeared to have lower Shimmer than the full-density Edge mode.

Shimmer can be defined in 5 ways:

ShimmerdB, Shimmerrelative, Shimmerapq3, Shimmerapq5, Shimmerapq11. 108 In this research, the feature set {ShimmerdB, Shimmerrelative, Shimmerapq3, Shimmerapq5, Shimmerapq11} is jointly called  Shimmer. The feature set  {I, CPP, NNE, HNR} Shimmer is jointly called $V Q .$ . The mathematical computations for the included voice quality features are available as Supplementary Materials.

## α-ratios

A second feature set used is based on the α-ratio as defined by Sundberg and Nordenberg in 2006.109 The α-ratio is a measure of the relative energy of the low and high frequencies of a sound sample. The alpha ratio was chosen because the frequency distribution of energy contains modal information. The metallic modes contain increased energy in the higher partials compared to the Neutral mode, with the Edge mode also containing increased energy in the area between 2400 and 5700 Hz.56

The alpha-ratio is traditionally defined as

$$
I _ { l } = \int _ { f \le 1 0 0 0 H z } | f f t ( s ) | ^ { 2 } ( f ) d f
$$

$$
I _ { h } = \int _ { f _ { \operatorname* { m a x } } } > f > 1 0 0 0 H z \  \vert f f t ( s ) \vert ^ { 2 } ( f ) d f
$$

$$
\alpha = 2 0 \times \log _ { 1 0 } \left( \frac { I _ { h } } { I _ { l } } \right)
$$

where $| \mathrm { f f t } ( s ) | ^ { 2 } ( f )$ is the magnitude of frequency f in the discrete Fourier transform fft(s) of s. The alpha-ratio is a measure of the relative energy in the high frequencies above 1000 Hz and below $f _ { \mathrm { m a x } } ,$ here 20,000 Hz) and low (below 1000 Hz) frequencies of a signal.

For the sake of this study, different $\alpha _ { f _ { c } }$ were computed for cutoff values  f c = 100 Hz, 200 Hz,., 3000 Hz:

$$
I _ { l f _ { c } } = \int _ { f \le f _ { c } } | f f t ( s ) | ^ { 2 } ( f ) d f
$$

$$
I _ { h f _ { c } } = \int _ { f _ { \mathrm { m a x } } } \ltimes f > f _ { c } \ l f f ( s ) { \ r A ^ { \prime } ( f ) } { d f }
$$

$$
\alpha _ { f _ { c } } = 2 0 \times \log _ { 1 0 } \Biggl ( \frac { I _ { h f _ { c } } } { I _ { l f _ { c } } } \Biggr )
$$

The combination of α-ratios for different cutoff values can be used to determine the location of spectral energy, with greater differences between subsequent α-ratios $\alpha _ { f _ { i } }$ and $\alpha _ { f _ { i + 1 } }$ corresponding to greater energy between frequencies $f _ { i }$ and $f _ { i + 1 }$ . The feature set $\{ \alpha _ { f _ { c } } \colon f _ { c } \in [ 1 0 0 H z , 2 0 0 H z , . . . , 3 0 0 \dot { 0 } H z ] \}$ is jointly called α.

## LTAS-MFCCs and MFCC-ZTWs

Mel frequency cepstrum coefficients (MFCCs) are features commonly used in speech decoding and automatic speech recognition.110 MFCCs have been shown to correctly classify vowels sung in the Breathy, Neutral/modal, Flow, and Pressed/tense phonation types with 67% accuracy for soprano voices and 76% for baritone voices.49 Traditionally, MFCCs 1–12 (without MFCC component 0, the ‘energy’ component) are used for speech recognition tasks, as higher-order MFCCs correspond to increasingly highorder spectral behaviour. However, higher-order MFCCs have also been researched and shown to contain relevant information for other research tasks, such as Bengali speech classification.115 In this study, the MFCCs were assumed to be static over $s ,$ and the first 26 MFCCs (including the 0th MFCC, corresponding to sample loudness) were computed over the LTAS of longer sound samples of length 0.1s and jointly called LTAS-MFFCs.

MFCC-ZTWs are MFCCs computed with the Zerotime-windowing method by Yegnanarayana and Gowda. 15 They have been shown to correctly classify sustained vowels sung in Breathy, Neutral/modal, Flow, and Pressed/ tense phonation types with a classical sound ideal with 80% accuracy for soprano voices and 85% accuracy for baritone voices.49 MFCC-ZTWs have a high temporal resolution. Because of this high temporal resolution, the MFCCs are not assumed to be static, and delta and double delta coefficients are also computed. The MFCC-ZTWs, ΔMFCC-ZTWs, and ΔΔMFCC-ZTWs are then jointly fed into the model as features. They are jointly called MFCC-ZTWs. The mathematical computation of the MFCCs and MFCC-ZTWs is provided in the online Supplementary Materials accompanying the article.

## Glottal features

Finally, several glottal features were computed to infer from the acoustics more information about the glottic behaviour. Glottal features computed from speech samples have been shown to correctly classify breathy, modal, and pressed speech with approximately 71% accuracy on average116 and previous research into CVT vocal modes shows differences between contact quotient (Qx), NAQ, H1-H2 difference, HRF, and vocal tract geometry.68–70,92 The included glottal features, computed using the DisVoice

Python package available freely in the GitHub Repository https://github.com/jcvasquezc/DisVoice, 1 were:

The variance in time between glottal closure instants (Var GCI) as a measure of pitch stability The mean Quasi-open quotient (avg QOQ) as the fraction of time the glottal folds are open. – The standard deviation of the QOQ (std QOQ).

– The mean Normalised amplitude quotient (avg NAQ) as  max (s)/min $\left( { \frac { d s } { d t } } \right)$ , normalised with respect to the glottal period.

The standard deviation of the NAQ (std NAQ).

– The mean H1-H2 difference (avg H1H2) as the difference between the first two harmonics of the signal, $I ( f _ { 0 } ) - I ( f _ { 1 } )$

– The standard deviation of the H1-H2 difference (std H1H2).

– The mean Harmonic richness factor (avg HRF) as the ratio of the sum of the harmonics amplitudes $\textstyle \sum _ { k \geq 1 } I ( f _ { k } )$ and the amplitude of the fundamental frequency, $I ( f _ { 0 } )$

– The standard deviation of the Harmonic richness factor (std HRF).

Means, variances, and standard deviations were computed over 25 ms frames with 5 ms time-shift. The feature set Var GCI, avg QOQ, std QOQ, avg NAQ, std NAQ, avg H1H2, std H1H2, avg HRF, std HRF is jointly called Glottal.

## Dataset and test protocol Participants

Samples for the constructed dataset were collected from recordings provided by 41 professional singers (13 male, 28 female). All participating singers had CVT experience with at least 2 years of official training in the CVT Singer/ Singing Teacher course.118 Sampling was purposive and amongst volunteering Authorised CVT Teachers or currently enroled singing teachers in training to become Authorised CVT Teachers in the 3-year CVT Singer/Singing Teacher course to ensure proficiency in sample conditions. Invitations to participate were sent by email. All singers and singing teachers volunteering to participate provided written informed consent to take part in the study.

## Data

Singers were instructed to supply recordings of sustained vowels in three pitches (C3: 130.8 Hz, F4: 174.6 Hz, and C4: 261.6 Hz for the male singers, B3: 246.9 Hz, E4: 329.6 Hz, B4: 493.9 Hz for the female singers) for each of the four vocal modes in both fuller and reduced density conditions resulting in a total of eight sub-categorisations as listed in Table 2. Modes, densities, and vowels were selfreported by the participating singers. The CVT framework of teaching posits that all vowels are possible in the Neutral vocal mode, whereas the metallic modes feature a restricted vowel space,87 most likely due to the needed formant tuning strategies to obtain the characteristics of this way of using the voice .83,84 Therefore, a subset of [a:] as in father, [u:] as in you, and [ɛ:] as in bet (AH, OO, and EH, respectively) were chosen for the Neutral vocal mode. AH was chosen for wider vowel variety, while OO and EH were chosen in order to create vowel overlap with the Edge, Overdrive, and Curbing modes, to discourage the model from learning to recognise the vowels rather than the modes. Singers provided audio recordings for each condition with sustained samples for the studied vowels.

## Sampling and data augmentation

The samples were split into contiguous sub-samples of length 0.1 second for the models trained on average spectrum and LTAS-MFCCs and 0.02 second starting at glottal closure instants for the models trained on the MFCC-ZTWs including delta and delta-delta coefficients. Data augmentation was performed by taking a 25% overlap in the sub-samples of length 0.1 second. As the 0.02 seconds samples were taken at each glottal closure instant, they have greater overlap, but the effects of correlation are reduced to the use of zero-time windowing. Data augmentation in the form of pitch-shifting and reducing/boosting loudness were considered but ultimately disregarded due to the vocal modes being both pitch- and loudness-dependent.87 Tables with the number of sub-samples of length 0.1 second and 0.02 second per singer, sub-categorisation, and vowel are available as Supplementary Materials.

SIL, α-ratios, CPP, and Shimmer features were computed for all sub-samples, but glottal features, NNE, and HNR were only computed for the 0.1 seconds sub-samples, due to requiring longer audio samples for correct estimation. For the glottal features, variance and standard deviation were computed over 0.1 seconds with 0.025 seconds frames. For the NNE and HNR, a sample length of at least $\begin{array} { r } { t = \frac { 4 N } { ( N f _ { 0 } - 1 0 ( k + 1 ) ) } = \frac { 4 \times 1 0 2 4 } { ( 1 0 2 4 \times 1 3 0 - 1 0 ( 2 + 1 ) ) } } \end{array}$ = 0.03 second is required for FFT-length $N = 1 0 2 4 .$ , fundamental frequency $f _ { 0 } = \mathrm { C } _ { 3 } = 1 3 0 H z$ , and spectral interpeak distance $k = 2 [ 2 1 ] ,$ longer than the 0.02 second used to calculate the MFCC-ZTWs. Thus, feature set VQ refers solely to loudness, CPP, and Shimmer when combined with the MFCC-ZTWs. The models were then trained on the sub-samples.

## Test protocol

For the test set, full samples s were predicted by first predicting the class probabilities  P (k: s [n]), k K of their  Ns sub-samples  s [n], n = 1,2, …, Ns, and afterward aggregating and choosing the maximum likelihood class $\begin{array} { r } { \bar { k _ { s } } = \underset { \iota \subset \cal K } { \operatorname* { m a x } } \left( \sum _ { n = 1 } ^ { N _ { s } } \log ( P ( k ; s [ n ] ) ) \right) } \end{array}$ . Here K is one of three sets, {Non-metallic, Metallic}, {Neutral, Edge, Overdrive, Curbing}, or {Full-density, Reduced-density, Falsetto}. For the classification of non-metallic and metallic singing,

Summary of Data Recording Conditions, Their Abbreviations, and Sample Vowels
<table><tr><td>Metallic characterisation</td><td>Vocal mode (Abbreviation)</td><td>Density sub-categorisation (Abbreviation)</td><td>Vowel choice</td></tr><tr><td>Related to RQ1</td><td>Related to RQ2</td><td colspan="2">Related to RQ3</td></tr><tr><td> Non-metallic</td><td>Neutral (N)</td><td>Fuller-density Neutral (FDN)</td><td>All vowels possible, in this study [a:] as in father,[u:] as in you, and [e:] as in stay</td></tr><tr><td rowspan="5"></td><td rowspan="5"></td><td>Reduced-density</td><td>All vowels possible, in this study [a:] as</td></tr><tr><td></td><td></td></tr><tr><td>Neutral (RDN)</td><td> in father, [u:] as in you,and [e:] as in stay</td></tr><tr><td>Falsetto (Fals)</td><td>All vowels possible, in this study [a:] as</td></tr><tr><td></td><td> in father,[u:] as in you, and [e:] as in stay</td></tr><tr><td>Reduced-metallic Reduced-to-fuller</td><td>Curbing (C)</td><td>Curbing</td><td>Restricted vowel space to [u:] as in you, [o:] as in the beginning of woman, and [a:] as in hungry</td></tr><tr><td rowspan="6"> metallic</td><td rowspan="3">Overdrive (O)</td><td>Fuller-density</td><td> Restricted vowel space to [e:] as in stay</td></tr><tr><td>Overdrive (FDO)</td><td>and [u:] as in the beginning of so</td></tr><tr><td>Reduced-density</td><td> Restricted vowel space to [e:] as in stay</td></tr><tr><td>Edge (E)</td><td>Overdrive (RDO) Fuller-density Edge (FDE)</td><td>and [u:] as in the beginning of so Restricted vowel space to [1:] as in sit, [e:]</td></tr><tr><td rowspan="3"></td><td></td><td>as in stay, [e:] as in and, and [u:] as in herb</td></tr><tr><td>Reduced-density Edge (RDE)</td><td>Restricted vowel space to [u:] as in sit, [e:] as in stay, [ae:] as in and, and [u:] as</td></tr><tr><td></td><td> in herb</td></tr></table>

Curbing samples were disregarded due to being reducedmetallic.65,90 For the support vector machine models, no class probabilities were predicted, and the majority class predicted by the model on s[n] is used as $\bar { k _ { s } }$ instead.

Testing was performed with leave-one-out cross-validation (LOO-CV), holding out one singer as a test set while training on the others. Average accuracy on the test sets, as well as average F1-score and balanced accuracy across test sets were also computed. Singers M5, M6, M7, M13, F3, F4, F5, F21, and F28 were not included in the test sets, as they each contained fewer than 10 recordings in total. As such, mean performance was affected too strongly by their individual samples. Samples from these singers were instead held out as a validation set and jointly used in XGBoost for early stopping when performance plateaued.

## Benchmark panel assessment

Auditory-perceptual panel tests were performed to obtain human benchmarks allowing comparisons with mode accuracies reported earlier in 102 to the developed models’ predictions. 33 singing teachers with at least 3 years of CVT experience were asked to assess 64 auditory-perceptual stimuli representing the eight conditions listed in Table 2. Stimuli consisted of audio samples of recordings of singers performing phrases predominantly in one condition, averaging 14 seconds in length. Participants assessed whether a given sample represented a non-metallic, metallic, or falsetto condition, if a sample represented a fuller density or reduced density condition, and which vocal mode the sample best represented between Neutral, Curbing,

Overdrive, and Edge. Recall and F1-scores are reported in a confusion matrix representing categorial breakdown.

## RESULTS

Overall, the decision-tree classification model performed with varying degrees of accuracy for the different tested problems and tested features. The model with the highest total accuracy for the metal problem was trained on the MFCC, Glottal, VQ, and α features for the male singers, and was trained on the Glottal and α features for the female singers and total dataset. The model achieved 92.1%, 87.3%, and 88.7% macro-average F1-scores for the male singers, female singers, and total dataset, respectively. Comparatively, a model trained on MFCC-ZTWs and α features for the male singers demonstrated a macro-average F1-score of 76,7% whereas the female best-performing model was trained on MFCC-ZTWs, VQ, and α features to reach a macro-average F1-score of 69%. For both the male and the female data sets, the use of MFCC-ZTWs combined with other features was subpar to using MFCCs in combination with other features. Average accuracies on the mode problem of the model trained on all combinations of feature sets based on LOO-CV can be seen in Table 3.

The model with the highest total accuracy for the mode problem was trained on the MFCC, Glottal, VQ, and α features for both the male and female singers. This model achieved 70.1%, 68.7%, and 69.2% macro-average F1-score for the male singers, female singers, and total dataset, respectively. It classified the two largest classes, Neutral and Edge, with greater than 80% F1-score for both the male and female singers. However, it classified the smaller Overdrive and Curbing classes with only 55–58% F1-score, leading to an average F1-score of around 70%. Particularly, the model frequently misclassified Overdrive samples as Edge samples and Curbing samples as Neutral samples. A confusion matrix of the test results of the models with the highest total accuracy, including precision, recall, and F1- score, can be seen in Table 4.

Test Accuracies of the XGBoost Model on the Mode Problem, Trained on Various Combinations of Features
<table><tr><td> Features</td><td></td><td></td><td></td><td>M</td><td>F</td><td>Total</td></tr><tr><td>LTAS-MFCCs-13</td><td></td><td></td><td></td><td> $7 1 . 9 \pm 7 . 6$ </td><td> $6 4 . 4 \pm 4 . 3 ^ { * }$ </td><td> $6 6 . 5 \pm 3 . 9 ^ { * }$ </td></tr><tr><td>LTAS-MFCCs-26</td><td> Glottal</td><td>vQ</td><td>α</td><td>M</td><td></td><td>Total</td></tr><tr><td></td><td></td><td></td><td>×</td><td> $7 3 . 1 \pm 6 . 9$ </td><td> $6 6 . 8 \pm 4 . 2 ^ { * }$ </td><td> $6 8 . 6 \pm 3 . 7 ^ { * }$ </td></tr><tr><td></td><td></td><td>×</td><td></td><td> $4 9 . 4 \pm 7 . 2 ^ { * }$ </td><td> $4 7 . 2 \pm 4 . 1 ^ { \ast }$ </td><td> $4 7 . 8 \pm 3 . 5 ^ { * }$ </td></tr><tr><td></td><td>×</td><td></td><td></td><td> $6 1 . 9 \pm 6 . 5 ^ { * }$ </td><td> $5 0 . 1 \pm 3 . 4 ^ { * }$ </td><td> $5 3 . 4 \pm 3 . 6 ^ { * }$ </td></tr><tr><td>×</td><td></td><td></td><td></td><td> $7 1 . 2 \pm 5 . 6$ </td><td> $6 9 . 8 \pm 4 . 4 ^ { * }$ </td><td> $7 0 . 2 \pm 3 . 5 ^ { * }$ </td></tr><tr><td></td><td></td><td>×</td><td>×</td><td> $7 4 . 0 \pm 5 . 4$ </td><td> $7 0 . 9 \pm 3 . 1 ^ { \ast }$ </td><td> $7 1 . 8 \pm 2 . 7 ^ { * }$ </td></tr><tr><td></td><td>×</td><td></td><td>×</td><td> $7 5 . 7 \pm 4 . 5$ </td><td> $7 2 . 8 \pm 3 . 5$ </td><td> $7 3 . 6 \pm 2 . 8$ </td></tr><tr><td>×</td><td></td><td></td><td>×</td><td> $7 7 . 1 \pm 5 . 3$ </td><td> $7 3 . 5 \pm 4 . 1$ </td><td> $7 4 . 5 \pm 3 . 3$ </td></tr><tr><td></td><td>×</td><td>×</td><td></td><td> $5 8 . 5 \pm 2 . 7 ^ { * }$ </td><td> $5 8 . 4 \pm 4 . 2 ^ { * }$ </td><td> $5 8 . 4 \pm 3 . 1 ^ { \ast }$ </td></tr><tr><td>×</td><td></td><td>×</td><td></td><td> $7 3 . 5 \pm 6 . 0$ </td><td> $6 9 . 4 \pm 3 . 7 ^ { * }$ </td><td> $7 0 . 5 \pm 3 . 2 ^ { * }$ </td></tr><tr><td></td><td>×</td><td></td><td></td><td> $7 3 . 9 \pm 6 . 5$ </td><td> $7 1 . 4 \pm 4 . 2$ </td><td> $7 2 . 1 \pm 3 . 5 ^ { * }$ </td></tr><tr><td></td><td>×</td><td>×</td><td>×</td><td> $7 5 . 7 \pm 6 . 8$ </td><td> $7 1 . 3 \pm 2 . 9 ^ { * }$ </td><td> $7 2 . 6 \pm 2 . 8 ^ { * }$ </td></tr><tr><td>X</td><td></td><td>×</td><td>×</td><td> $7 7 . 0 \pm 6 . 9$ </td><td> $7 4 . 6 \pm 3 . 3$ </td><td> $7 5 . 3 \pm 3 . 0$ </td></tr><tr><td>X</td><td>×</td><td></td><td>×</td><td> $7 9 . 3 \pm 5 . 7$ </td><td> $7 4 . 7 \pm 3 . 8$ </td><td> $7 6 . 0 \pm 3 . 2$ </td></tr><tr><td>×</td><td>×</td><td>×</td><td></td><td> $7 4 . 4 \pm 4 . 6$ </td><td> $7 2 . 1 \pm 3 . 1$ </td><td> $7 2 . 7 \pm 2 . 6 ^ { * }$ </td></tr><tr><td>×</td><td>×</td><td>×</td><td>×</td><td> $7 8 . 7 \pm 5 . 1 $ </td><td> $7 5 . 8 \pm 3 . 1$ </td><td> $7 6 . 6 \pm 2 . 6$ </td></tr><tr><td>MFCC-ZTWs</td><td></td><td>vQ</td><td>α</td><td>M</td><td></td><td>Total</td></tr><tr><td>×</td><td></td><td></td><td></td><td> $7 0 . 5 \pm 5 . 1 ^ { \ast }$ </td><td> $5 9 . 0 \pm 4 . 1 ^ { \ast }$ </td><td> $6 2 . 2 \pm 3 . 7 ^ { * }$ </td></tr><tr><td>×</td><td></td><td></td><td>×</td><td> $7 6 . 7 \pm 6 . 4$ </td><td> $6 6 . 8 \pm 4 . 2 ^ { * }$ </td><td> $6 8 . 6 \pm 3 . 7 ^ { * }$ </td></tr><tr><td>×</td><td></td><td>×</td><td></td><td> $6 5 . 7 \pm 6 . 8 ^ { * }$ </td><td> $6 3 . 6 \pm 3 . 2 ^ { * }$ </td><td> $6 4 . 2 \pm 2 . 9 ^ { * }$ </td></tr><tr><td>×</td><td></td><td>×</td><td>×</td><td> $7 2 . 2 \pm 4 . 1$ </td><td> $6 9 . 0 \pm 3 . 6 ^ { * }$ </td><td> $6 9 . 9 \pm 2 . 9 ^ { * }$ </td></tr></table>

Notes: Highest performances are noted in bold. Mean accuracies across test subjects are noted, as well as twice the standard error of the mean (µ ± 2 µ%). Models that are significantly outperformed by the best model, based on a two-sample t-test (p < 0.05) are noted with \*. While the model trained on the MFCC, Glottal, and α feature sets achieved the highest average male accuracy, the model trained on the MFCC, Glottal, VQ, and α feature sets achieved the highest total male accuracy. Here, LTAS-MFCCs-13 refers to coëfficients 0−12 of the LTAS-MFCCs, while LTAS-MFCCs-26 refers to coëfficients 0−25 of the LTAS-MFCCs.

The model with the highest total accuracy for the problem related to density sub-categorisation of vocal modes was trained on the MFCC, Glottal, and α features for both the male and female singers. When trained and tested on the Neutral mode samples, it achieved 51.1%, 47.5%, and 48.8% macro-average F1-score for the male singers, female singers, and total dataset, respectively. When trained and tested on the Edge samples, the macro-average F1 scores were 79.4%, 68.1%, and 71.9%, respectively. Finally, when trained and tested on the Overdrive samples, the macro-average F1 scores were 63.7%, 62.8%, and 63.4%, respectively. In the Neutral mode, the model correctly predicted full-density and falsetto samples over 50% of the time. However, it failed to distinguish reduced-density samples from the other two sub-categorisations. Interestingly, the human listeners demonstrated a reverse trend, with the highest performance observed on the Neutral samples and comparatively larger confusion in metallic samples. Overall, the human listeners performed with higher accuracy than the trained model for the mode and subcategorisation problems. A confusion matrix of the human auditory-perceptual panel test results can be seen in Table 6.

Not all features aid the model equally, with a clear gain dominance of the α features, closely followed by MFCCs. Summaries of the 10 most important features of the model trained on all feature sets, ordered by Gain, can be seen in Table 5. Similar tables for the metal and sub-categorisation problems are available as supplementary materials.

## DISCUSSIONS

While the use of AI models for automatically detecting and categorising singing voice samples is feasible and shows promise, auditory-perceptual voice evaluation performed by human listeners remains a staple in both clinical and pedagogical voice work. The promise of AI in developing robust discriminatory models is to ease the workload of human manual assessment of voice while increasing reliability and objectivity in the perceptual evaluation. In this study, while the tested models and their performances demonstrated between good to very good discriminatory power, this level of performance was only the case for some of the tested categorisations and the models were still limited compared to the performance reported by the human auditory-perceptual assessments. Nevertheless, the general gap between AI models and human auditory-perceptual performance is increasingly closing, if taking a historical perspective from the initial study by Proutskova and colleagues48 showing overall 64% accuracy in phonation type categorisation to more recent work by Kadiri and colleagues44,49,119 showing upward of 85% accuracy. Comparatively, this study’s best-performing model on the simplest problem related to RQ1 showed an accuracy of 88.7% accuracy while the human listeners achieved balanced 96.1% accuracy on the comparable auditory-perceptual assessment.

Confusion Matrices of the Model With Highest Total Accuracy on the Mode Problem
<table><tr><td colspan="7">M</td></tr><tr><td>Mode</td><td>N</td><td>E</td><td>0</td><td>C</td><td>#S</td><td>Recall</td></tr><tr><td>N</td><td>83.6%</td><td>5.6%</td><td>5.9%</td><td>4.9%</td><td>286</td><td>83.6%</td></tr><tr><td>E</td><td>2.8%</td><td>82.1%</td><td>15.1%</td><td>0%</td><td>218</td><td>82.1%</td></tr><tr><td>0</td><td>4.5%</td><td>23.2%</td><td>59.8%</td><td>12.5%</td><td>112</td><td>59.8%</td></tr><tr><td>C</td><td>30.9%</td><td>0%</td><td>14.3%</td><td>54.8%</td><td>84</td><td>54.8%</td></tr><tr><td>#S</td><td>276</td><td>221</td><td>129</td><td>74</td><td>700</td><td></td></tr><tr><td>Prec.</td><td>86.6%</td><td>81.0%</td><td>51.9%</td><td>62.2%</td><td>BA</td><td>70.1%</td></tr><tr><td>F1</td><td>85.1%</td><td>81.5%</td><td>55.6%</td><td>58.2%</td><td>AF1</td><td>70.1%</td></tr><tr><td>f</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Mode</td><td>N</td><td>E</td><td>0</td><td>C</td><td>#S</td><td>Recall</td></tr><tr><td>N</td><td>82.9%</td><td>5.3%</td><td>5.9%</td><td>5.9%</td><td>560</td><td>82.9%</td></tr><tr><td>E</td><td>7.9%</td><td>81.3%</td><td>9.7%</td><td>1.2%</td><td>432</td><td>81.3%</td></tr><tr><td>0</td><td>15.7%</td><td>25.5%</td><td>54.6%</td><td>4.2%</td><td>216</td><td>54.6%</td></tr><tr><td>C</td><td>33.3%</td><td>5.7%</td><td>8.2%</td><td>52.8%</td><td>159</td><td>52.8%</td></tr><tr><td>#S</td><td>585</td><td>445</td><td>206</td><td>131</td><td>1367</td><td></td></tr><tr><td>Prec.</td><td>79.3%</td><td>78.9%</td><td>57.3%</td><td>64.1%</td><td>BA</td><td>67.9%</td></tr><tr><td>F1</td><td>81.0%</td><td>80.0%</td><td>55.9%</td><td>57.9%</td><td>AF1</td><td>68.7%</td></tr><tr><td>Total</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Mode</td><td>N</td><td>E</td><td>0</td><td>C</td><td>#S</td><td>Recall</td></tr><tr><td>N</td><td>83.1%</td><td> 5.4%</td><td>5.9%</td><td>5.6%</td><td>846</td><td>83.1%</td></tr><tr><td>E</td><td>6.2%</td><td>81.5%</td><td>11.5%</td><td>0.8%</td><td>650</td><td>81.5%</td></tr><tr><td>0</td><td>11.9%</td><td>24.7%</td><td>56.4%</td><td>7.0%</td><td>328</td><td>56.4%</td></tr><tr><td>C</td><td>32.5%</td><td>3.7%</td><td>10.3%</td><td>53.5%</td><td>243</td><td>53.5%</td></tr><tr><td>#S</td><td>861</td><td>666</td><td>335</td><td>205</td><td>2067</td><td></td></tr><tr><td>Prec.</td><td>81.6%</td><td>79.6%</td><td>55.2%</td><td>63.4%</td><td>BA</td><td>68.6%</td></tr><tr><td>F1</td><td>82.4%</td><td>80.5%</td><td>55.8%</td><td>58.0%</td><td>AF1</td><td>69.2%</td></tr></table>

Notes: It is trained on the LTAS-MFCCs, Glottal, VQ and α feature sets. Results are aggregated over all test sets. The rows correspond to the actual modes, while the columns correspond to the predicted modes. Here #S is the number of samples, Prec. is the precision, F1 is the F1- score, that is, the harmonic mean of the precision and recall, BA is the balanced accuracy, that is, the average recall, and AF1 is the macroaverage F1-score.

The limitations of AI models in achieving comparable performance may have several root causes. According to general classification theory, classification errors may stem from, at least, three sources.120 The first source relates to the amount of physical overlap of classes in the feature space. If classes overlap, the ability of the classifier to detangle the classes decreases. The severity of this problem depends on the type of classifier and the exact aim of the classification. In this study, as an example, the boundary between fuller density and reduced density sub-categorisations is not an exact boundary but rather a continuous parameter from 0% to

TABLE 5.  
Top 10 Features for the Mode Problem, Ordered by Gain, When Trained on the Male Samples, Female Samples, and Full Dataset
<table><tr><td colspan="2">M</td><td colspan="2">F</td><td colspan="2">Total</td></tr><tr><td> Feature</td><td>Gain</td><td> Feature</td><td>Gain</td><td>Feature</td><td>Gain</td></tr><tr><td>α1600</td><td>150.0</td><td>α1600</td><td>40.7</td><td>α1600</td><td>113.9</td></tr><tr><td>α1300</td><td>15.5</td><td>α1900</td><td>15.7</td><td>α300</td><td>11.8</td></tr><tr><td>α1400</td><td>14.9</td><td>CPP</td><td>9.0</td><td>α1500</td><td>11.0</td></tr><tr><td>α300</td><td>10.2</td><td>α1100</td><td>6.4</td><td>LTAS- MFCC-2</td><td>10.8</td></tr><tr><td>α700 LTAS-</td><td>9.0</td><td>α400</td><td>5.7</td><td>α1100</td><td>10.0</td></tr><tr><td>MFCC-2</td><td>5.4</td><td>LTAS- MFCC-2</td><td>5.2</td><td>α1400</td><td>8.9</td></tr><tr><td>α800</td><td>4.7</td><td> std NAQ</td><td>4.2</td><td>α1700</td><td>8.5</td></tr><tr><td>α200</td><td>3.2</td><td>α1200</td><td>4.1</td><td>CPP</td><td>8.2</td></tr><tr><td>LTAS-</td><td>3.1</td><td>α1800</td><td>3.4</td><td>α200</td><td>5.7</td></tr><tr><td>MFCC-9 LTAS- MFCC-5</td><td>2.9</td><td>α3000</td><td>3.0</td><td>α2200</td><td>5.5</td></tr></table>

Confusion Matrix of the Panel Test on the Mode Problem.
<table><tr><td>Mode</td><td>N</td><td>E</td><td>0</td><td>C</td><td>n</td><td>Recall</td></tr><tr><td>N</td><td>97.6%</td><td>0.6%</td><td>0.3%</td><td>1.5%</td><td>792</td><td>97.6%</td></tr><tr><td>E</td><td>4.9%</td><td>76.0%</td><td>10.0%</td><td>9.1%</td><td>528</td><td>76.0%</td></tr><tr><td>0</td><td>4.7%</td><td>11.0%</td><td>76.0%</td><td>8.3%</td><td>528</td><td>76.0%</td></tr><tr><td>C</td><td>4.5%</td><td>14.4%</td><td>7.6%</td><td>73.5%</td><td>264</td><td>73.5%</td></tr><tr><td>n</td><td>836</td><td>502</td><td>476</td><td>298</td><td>2112</td><td></td></tr><tr><td>Prec.</td><td>92.5%</td><td>79.9%</td><td>84.2%</td><td>65.1%</td><td>BA</td><td>80.7%</td></tr><tr><td>F1</td><td>95.0%</td><td>77.9%</td><td>79.9%</td><td>69.0%</td><td>AF1</td><td>80.4%</td></tr></table>

Notes: Noted are the classifications from 33 test subjects of 64 sound samples. The rows correspond to the actual mode, while the columns correspond to the predicted mode. Here n is the number of responses, Prec. is the precision, F1 is the F1-score, that is, the harmonic mean of the precision and recall, BA is the balanced accuracy, that is, the average recall, and AF1 is the macro-average F1-score. Total values are highlighted in bold.

100%. This continuity could have created overlap in the samples divided into the two classes leading to impoverished results in sub-categorisation classification for both the automated models and for the human auditory-perceptual assessments. The second source of errors relate to impoverished feature definition. If essential dimensions are not included in the feature representation, the classifier will in general not be able to recover and distinguish classes. Finally, misclassifications may be due to the classifier itself (ie, topology, dimensions, inadequate settings of meta-parameters, etc.).

## Feature-specific discussions: metal detection and α- ratios

The XGboost model was able to discriminate between metallic and non-metallic phonation with 88.6% balanced accuracy. This is lower than the 96.1% balanced accuracy found in the human auditory-perceptual panel assessment. As such, the current tested features fail to model some of the nuances of metallic and non-metallic singing.

The most important tested features for metal classification were the α-ratios, with a model trained only on the α- ratios achieving performance not significantly different from the best model, at $9 1 . 9 \pm 4 . 4 \%$ average accuracy for male singers and $8 7 . 7 \pm 2 . 5 \%$ accuracy for female singers. The α-ratios explain most of the variance in metal detection and, as such, it appears the most relevant information to metal classification is where in the spectrum the energy is located. This is in line with earlier findings on vocal mode detection, which found higher energy above 2000 Hz for the metallic modes than for the Neutral mode.83,84 Furthermore, $\alpha \mathrm { f _ { c } }$ for $\mathrm { f } _ { 0 } < \mathrm { f } _ { \mathrm { c } } < \mathrm { f } _ { 1 }$ contain similar information to the H1–H2 difference, as they measure the ratio of the energy around the fundamental frequency to that around the higher harmonics. As the male samples in the dataset are sung at 130.8 Hz, 174.6 Hz, and 261.6 Hz, this explains the importance of ${ \bf \alpha } _ { { \bf \alpha } } \alpha _ { 3 0 0 }$ for metal detection, as 300 Hz falls between $\mathrm { f } _ { 0 }$ and $\mathrm { f } _ { 1 }$ for two of the three sung pitches. The same applies to the female samples, being sung at $2 4 6 . 9 \mathrm { H z } ,$ 329.6 Hz, and 493.9 Hz. 500 Hz falls between $\mathrm { f } _ { 0 }$ and $\mathrm { f } _ { 1 }$ for two of the three sung pitches, explaining the high importance of $\mathbf { \alpha } \mathbf { \delta } \mathbf { \alpha } \mathbf { \delta } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha } \mathbf { \alpha \alpha } \mathbf { \alpha \alpha } \mathbf { \beta \alpha } \mathbf { \alpha \alpha } \mathbf { \beta \alpha } \mathbf { \alpha \beta } \mathbf { \alpha \alpha } \mathbf { \beta \alpha } \mathbf { \alpha \beta } \mathbf { \alpha \beta } \mathbf { \alpha \beta } \mathbf { \alpha \beta } \mathbf { \alpha \beta } \mathbf { \alpha \beta } \mathbf { \alpha \beta \alpha } \mathbf { \beta \alpha } \mathbf  \beta \alpha \beta \beta \alpha \beta \alpha \beta \beta \alpha \mathbf \beta \alpha \beta \beta \beta \mathbf \alpha \beta \alpha \beta \delta \mathbf \alpha \beta \delta \delta \mathbf \alpha \delta \delta \delta \delta \mathbf \delta \delta \delta \delta \delta \mathbf \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta \delta$ . This, along with the high misclassification of Curbing samples as Neutral samples, supports earlier findings that the Neutral and Curbing modes have higher average H1–H2 than the Overdrive and Edge modes as well.58 However, the lower importance of the actual H1-H2 difference signifies that the relative difference between the fundamental frequency and all its harmonics could be a better discriminator of non-metallic and metallic singing than the relative difference between the fundamental and only its first harmonic.

## Feature-specific discussions: mode detection and LTAS-MFCCs and MFCC-ZTWs

The XGBoost model was able to discriminate between the Neutral, Edge, Overdrive, and Curbing modes with 68.6% accuracy, performing best for the Neutral and Edge modes at 83.1% and 81.5% recall respectively, and worst for the Overdrive and Curbing modes at 56.4% and 53.5% recall respectively. This was below the 80.7% balanced accuracy based on human auditory perception found in the panel tests. The best models still frequently misclassified Overdrive samples as Edge samples and Curbing samples as Neutral samples much more than the panel tests. This is likely due to the Neutral and Curbing modes having high H1–H2 difference, whereas the Overdrive and Edge modes have low H1–H2 difference.58 As the XGBoost model was trained to optimise total accuracy, it prioritises the larger Neutral and Edge classes over the smaller Curbing and Overdrive classes, leading to higher recall on the majority classes and lower recall on the minority classes. However, at 76.0%, the recall of Edge samples in the panel tests is lower than that of the model. While this is partly explained by the high prevalence of Edge samples in the dataset, the model has lower overall confusion between Curbing and Edge samples than the panel tests; this suggests that the model is picking up on nuances between these classes that are more difficult to hear by human auditory perception, such as the H1–H2 difference. However, the large confusion between Edge and Overdrive samples and between Neutral and Curbing samples compared to the panel tests suggests the tested features fail to model some of the nuances between these vocal modes, which can be distinguished by human listeners.

The Edge and Overdrive modes were most commonly confused on the EH vowel, which they share, as well as the A and OE vowels, which are physiologically more similar to the EH vowel than the I and OH vowels, which are less commonly confused. Furthermore, the Neutral and Curbing modes were most commonly confused on the OO vowel, which they share, and the UH and AH vowels, which are physiologically similar. As such, the vowel shapes seem to negatively affect the tested features’ ability to distinguish different vocal modes. For mode classification, the most important tested features were the α-ratios and LTAS-MFCCs, with a model trained on both achieving an average accuracy of 74.5 ± 3.3%, which is not significantly lower than the best model. As such, the most relevant information is not only where in the spectrum the energy is located, but also the shape of the spectral envelope. The importance of MFCCs for phonation type detection is in line with earlier research,49,50 which found higher accuracy for MFCC-based feature sets than for Glottal waveform-based feature sets. Higher order LTAS-MFCCs than 13 appear to increase model performance for male and female singers on the metal and sub-categorisation problems, and female singers on the mode problem. Furthermore, LTAS-MFCCs 15, 16, 19, and 21 appeared in the top-10 most important features for sub-categorisation classification. This suggests that higher-order spectral behaviour than the first 13 coëfficients traditionally studied in speech recognition and phonation type classification49,110,121 could be relevant for CVT vocal mode and sub-categorisation detection, as they are for Bengali speech classification.122

Models trained on the MFCC-ZTWs, including delta and delta-delta coëfficients, all achieved a lower total and average accuracy than the equivalent models trained on the LTAS-MFCCs, without delta and delta-delta coëfficients, for both the metal and the mode problem, as well as on the sub-categorisation problem for the female samples. These differences are statistically significant for the mode problem and are statistically significant for the sub-categorisation problem when combined with the VQ and α feature sets. As such, the high temporal resolution of the MFCC-ZTWs appeared to be less relevant to mode detection than the higher spectral resolution offered by the LTAS of longer sound samples. These results differ from the findings of Kadiri and Alku, who found that MFCC-ZTWs outperformed regular MFCCs in phonation type detection, even when delta and delta-delta coëfficients were computed for each.49 This is likely due to the MFCCs used by Kadiri and Alku being computed from shorter sound samples in order to add delta and delta-delta coëfficients. Another reason could be the lack of breathy and pressed/tense phonation type data in the dataset used in this paper; the model by Kadiri and Alku achieves the highest performance on the breathy and pressed/tense phonation types for sopranos, with lower performance on the Neutral/ modal and flow phonation types. As adding audible air to the voice and phonating with uncontrolled unhealthy constrictions both lead to a less stable sound, the higher temporal resolution of MFCC-ZTWs could be informative for distinguishing between these unstable phonation types, while being less informative for distinguishing the more stable Neutral/modal and flow phonation types. MFCC-ZTWs are also far more computationally expensive than LTAS-MFCCs are due to the complexity of the inverse filtering method. As such, LTAS-MFCCs appear more suited to the task of phonation classification of sustained vowels in healthy singing than MFCC-ZTWs, due to their high spectral resolution and low computational complexity.

## Feature-specific discussions: sub-categorisation of vocal modes

The XGBoost model was able to discriminate the Fulldensity, Reduced-density and Falsetto conditions with 60.9 ± 3.3% average accuracy. When conditioned on mode, it discriminated them with 49.0%, 72.0%, and 63.4% balanced accuracy for the Neutral, Edge and Overdrive vocal modes, respectively. This is below human performance as found by the panel tests, at 74.7%, 86.4%, and 70.6% for the Neutral, Edge and Overdrive modes, respectively. Particularly, the model F1-score is much lower for the Falsetto Neutral samples at 56.2% than for the panel tests at 90.4%. This suggests that while the Falsetto Neutral sub-categorisation can be very easily distinguished by human listeners due to clear auditory-perceptual differences, this is not modelled by any of the features tested in this research. Performance on the Edge mode was highest for both the XGBoost model and the human test panel. This suggests there is a greater audible difference between the full-density and reduced-density Edge sub-categorisations than between the full-density and reduceddensity Neutral and Overdrive sub-categorisations. As the panel recall of each of the other sub-categorisations was above random guessing at 50%, an objective basis for the distinction between the full-density and reduced-density characters appears to exist. Despite having only two classes, the panel confusion between full-density and reduced-density sub-categorisations (78.5% accuracy) is greater than the confusion between the modes, with four classes (83.8% accuracy). This can be explained by physiological overlap between the full-density and reduceddensity classes due to the continuous nature of the density parameter and raises questions about the validity of estimating density by classification, rather than regression.

Feature-specific discussions: voice quality features The voice quality features, including loudness, CPP, HNR, NNE, and Shimmer, affected model performance the least for vocal mode classification. This suggests the traditional features explored in earlier papers on the modes are not reliable for automatic mode detection, even though statistical differences between average CPP, HNR, NNE, and Shimmer between the modes have been shown to exist.65,68,90 A possible explanation for this could be that the voice quality features behave differently for male and female singers. This conclusion is further supported by the sub-categorisation problem, where the voice quality features negatively affect model performance, particularly for the male singers. Nevertheless, CPP and Shimmer demonstrate high importance for Neutral and Edge sub-categorisation prediction for both male and female singers, when trained on the male and female samples separately. As the majority of the dataset consisted of recordings of female singers, training on the voice quality features negatively affects model performance on the male minority class. This is further supported by the data used in refs.58,65,90 which shows that male singers have higher average ShimmerdB than female singers for the Neutral, Edge and Curbing modes, but lower average ShimmerdB than female singers for the Overdrive mode. Additionally, for male singers, average CPP is higher in the Overdrive mode than in the Edge mode, while for female singers, the average CPP is higher in the Edge mode than in the Overdrive mode.

On computational complexity: The models trained on the Glottal feature set consistently demonstrated lower average accuracy than the models trained on the α and LTAS-MFCCs feature sets for all three of the investigated problems. This is in line with earlier research49,50 which found higher accuracy for MFCC-based feature sets than for Glottal waveform-based feature sets. Furthermore, while std HRF, avg QOQ, std NAQ, avg HRF and std QOQ did appear in the top-10 features with the highest gain for some of the classification problems, the difference in average accuracy between the best models and the best models that are not trained on the glottal features were not statistically significant for any of the problems. As the inverse filtering method has large computational complexity, disincluding them as features could speed up the phonation classification of sustained vowels.

From a theoretical point of view, the automatic classification of phonation could profit from the recent advances in audio decoding based on end-to-end using deep learning. 123 AI-based end-to-end methods using CNNs and transformers, such as Wav2vec2 and Whisper,38,39 show a high performance compared to classical (modular) approaches thanks to the increased power of transformerbased networks that take context into account in a powerful way. However, the gain in ASR performance as shown by these novel architectures does not directly imply that such techniques improve the performance in the classification of phonation since in the latter case classification is primarily based on the physical characteristics of the vocal folds that is not directly measurable from the speech signal without invoking additional techniques (such as source filter separation). Since CNN-based AI networks taking log mel spectra as input are able to mimic MFCCbased approaches, this suggests that alternative approaches in the front-end of AI networks might also be able to simulate a form of source filter separation. This modelling step, however, is likely to require a substantial amount of data, and it is to be seen to what extent finetuning procedures can help here.

Overall, the potential future value of accurate discriminatory models for categorisation of voice cannot be overstated. For professional voice users, such tools would be invaluable in habilitation reinforcement of exercises from singing studios, furthering the line of technology-assisted singing teaching discussed in previous studies,45–47 while also empowering singers to be in control of their voice and practice. Whereas many singers practice in isolated rooms with limited access to feedback from their teachers or peers between sessions, an AI tool could provide information about what is being practiced and allow singers to make technical and artistic choices accordingly. Such use would require much-refined categorisation that generalise from sustained vowels to continuous lyrics, something that has not, as of yet, been realised. In clinical contexts, strides are already being made in the automatic detection of dysphonic quality and in voice disorder classification.24–26,29–33 Combining screening tools, such as automatic Acoustic Voice Quality Index29,124 and other acoustical disorder screening algorithms,24,25,27,125 with singing voice categorisation would allow professional voice users early detection of unhealthy or technically misaligned habits that with repeated use could lead to vocal pathology. Such a preventative measure is especially important for professional voice users who rely on their instrument to deliver performances and who are considered more susceptible and vulnerable to vocal injury due to placing higher demands on their voices with higher vocal loading than the average person.126–128 Offering ready-on-demand preventative screening, nuanced detection, and habilitation technologies that integrate with daily practice for these populations may aid in reducing the high prevalence of voice injury reported in previous studies and surveys.129–135

Automatic voice categorisation beyond screening and practice support may also be useful in clinical rehabilitation contexts in work with patients undergoing speech and language therapy to improve adherence and compliance, factors which have previously been reported as problematically low and thereby hindering rehabilitation efforts.136–138 Moreover, AI-assisted speech therapy tools may also benefit SLTs/SLPs using telehealth delivery methods139–141 in obtaining in-the-room acoustic assessment of patients’ voices, which may alleviate some of the challenges in performing auditory-perceptual assessments via audio degraded by telehealth delivery methods compressing audio signals. With patient consent, the tools could also be used in cross-sectional and longitudinal research studies gathering tracking data related to patients’ practice between or during therapy sessions, in effect documenting real-time changes in voice habits and the longitudinal effect of interventions. This granularity in data would otherwise be very difficult to observe and would be time-consuming for both the patient and researcher. The possibilities using AI enhancement in habilitation and rehabilitation are many, yet further refinements of AI tools are needed to realise these benefits, and beyond the technical advances, ethical frameworks and guidelines need to be put in place for what data can and should be collected and how such data may be used for clinical, pedagogical, and research purposes.

## CONCLUSIONS

This study employed an XGboost decision tree model with various tested feature sets to classify vocal modes in phonation. With the exception of the distinction between the Edge and Curbing vocal modes, the tested models’ performances do not yet match the performance of human auditory-perceptual assessment on the classification of metal, vocal mode, or density sub-categorisations. While the XGBoost model shows a promising avenue for enabling precise phonation classification in the context of singing voice for metal and vocal mode categories, further work is needed to optimise models to be able to recognise nuances perceived by human listeners on sub-categorisations.

RQ1 High performance of both the model and human test panel on the metal problem lends credence to the usefulness of the CVT metal parameter in phonation classification of sustained vowels in the context of the singing voice. The most important features for metal classification were the α-ratios, with an XGBoost model trained only on the α-ratios achieving performance not statistically significantly different from the best models.

RQ2 High balanced accuracy of the human test panel combined with low model confusion among the Edge and Curbing vocal modes lends credence to the usefulness of CVT Vocal modes in phonation classification of sustained vowels in the context of singing voice. The most important features for this classification were the α-ratios and LTAS-MFCCs, with an XGBoost model trained on only these two feature sets achieving performance not statistically significantly different from the best models. Glottal features, MFCC-ZTWs, and voice quality features showed less promise for this form of phonation detection.

RQ3 Human panel testing shows a clear audible distinction between the density sub-categorisation of the vocal modes, specifically, Falsetto, Reduced-Density and Fuller-Density Neutral sub-categorisations were distinguished with high balanced accuracy. The most important features for the model for sub-categorisation according to density were α-ratio and LTAS-MFCCs, with an XGBoost model trained only on these two feature sets achieving performance not statistically significantly different from the best models. This lends credence to the usefulness of density classifications in the phonation classification of sustained vowels in the context of singing voice. However, due to the continuous nature of the density parameter, combined with relatively low human panel accuracy on the fuller-density and reduced-density classes combined with metallic mode characterisation, there could be theoretical limitations to the categorisation of sustained vowels into density subcategories for all considered vocal mode conditions. Thus, density estimation by regression could be preferable to density estimation by classification. Future studies are needed to investigate both human and AI-assisted model categorisation of the more nuanced density parameter.

## LIMITATIONS AND FUTURE RESEARCH

The current study, while demonstrating useful directions and advances for automatic classification in singing voice contexts, is limited in a number of ways. First, the data collection was not controlled in relation to background noise level, type of microphone, or distance to the microphone. This was to allow recordings to be comparable to the data used in the panel test and to allow for more diversity in the data mimicking real-life usage of a classifier to aid model generalisation. As such, SIL and MFCF-0 in the data was determined in part by the singer’s distance to the used microphone, rather than the volume of the actual sound production. Future studies should consider to either disinclude SIL and MFCC-0 as features, or control microphone distance and background noise levels during data collection, though this may negatively impact the model’s ability to generalise. Additionally, data was self-reported and only outliers and anomalies in the data set were manually curated and pruned after collection. As such, small inaccuracies in the designated vocal modes and vocal mode sub-categorisation could exist, potentially impeding model performance. Further studies into an automated classification of CVT vocal modes and sub-categorisations should include auditory-perceptual assessment of all recordings by trained CVT professionals for data pruning.

A specific limitation relates to the features used. α-ratios at fixed cutoff values, n × 100 Hz, n ∈ 1, 2, …, contain different information depending on the $\mathrm { f _ { 0 } }$ of a sound sample. In future research, spectral energy information can be made pitch-independent by using cutoff values n × f0, n ∈ 1, 2,. instead. Furthermore, the difference in performance between models trained on the first 26 LTAS-MFCCs and those trained on the first 13 LTAS-MFCCs cannot be proven to be statistically significant by this study. In future studies, the added benefit of higher-order MFCCs should be considered. Moreover, some features, such as Jitter and RAP were not included in this feature selection due to the non-significant findings for those measures between CVT vocal modes in previous studies. Future studies should consider including these features for the density estimation, as these may increase discriminatory power for the subcategorisation problem.

In relation to gender differences, the voice quality features were found to not or negatively affect model performance for vocal mode and sub-categorisation. This could in part be due to different behaviour in these features for male and female singers. In future studies, separate models for female and male voices should be assessed in a dataset of gender balance.

In relation to real-time phonation classification, one of the drawbacks of using glottal features and MFCC-ZTWs is the computationally expensive nature of inverse filtering. Because of this, these features are not feasible for real-time automated classification, and as such would limit the reallife use cases as discussed previously. Furthermore, these features did not contribute statistically significantly to model performance in this study. Future studies into realtime phonation classification based on audio samples should either aim to speed up the computation of inverse filtering or disinclude glottal features and MFCC-ZTWs.

Finally, in relation to data augmentation, this research did not include any such beyond the 25% overlap in subsamples. Augmentation by amplification or pitch-shifting were both considered, but discarded since CVT vocal mode separation is not pitch and volume independent. In future studies, using α-ratios made pitch-independent would allow for revisiting data augmentation to enhance the data with small changes in sample pitch and loudness.

Further studies are needed that include both pathological and healthy phonation samples to build models useful in both clinical and pedagogical contexts to further promote cross-fertilisation allowing for preventative screening as well as providing feedback for habilitation and rehabilitation. Moreover, studies investigating the effect and usefulness of phonation classifiers in relation to adherence and compliance are needed to further understand the clinical and pedagogical relevance of technologically enhanced feedback.

## CRediT statement of author contributions

Jeroen Sol: Conceptualisation, Methodology, Software, Formal analysis, Investigation, Writing – original draft and editing. Mathias Aaen: Conceptualisation, Methodology, Validation, Investigation, Resources, Data Curation, Writing – original draft and editing, Visualisation, Supervision, Funding acquisition. Louis ten Bosch: Conceptualisation, Methodology, Supervision, Writing – review and editing. Cathrine Sadolin: Resources, Data Curation.

## Data availability

Data samples, analysis, and computations analysed for this study are not publicly available to protect the privacy of the professional singers who participated. Analytical extractions from the source data can be made available upon reasonable request to the corresponding author.

## Declaration of Competing Interest

This research was conducted as part of one co-author’s (JS) master’s thesis project at Radboud University in Computing Science: Data Science with co-author LB as supervisor, beyond which co-authors JS and LB have no conflict of interests to declare. During the study, co-author MA was employed in a PostDoc grant from the Danish Innovation Foundation (ref. no. 8054-00039B), which was in part given to Nottingham University Hospitals NHS, with which MA holds an honorary research contract, and in part to Complete Vocal Institute, with which co-author CS is employed.

## Acknowledgments

The authors would like to thank the participating singers for volunteering their time and voices to construct the data set analysed in the study. The authors furthermore thank McGlashan et al. and Aaen et al58,65,68 for sharing data ranges from previous projects as comparative benchmark data.

## Appendix A. Supporting information

Supplementary data associated with this article can be found in the online version at doi:10.1016/j.jvoice.2023. 09.006.

## References

1. Chan K. CHAPTER 23: Auditory-Perceptual Voice Evaluation A Practical Approach. In: Ma EP, Edwin MY, eds. Handbook of Voice Assessments. Plural Publishing Inc; 2011.

2. Kreiman J, Gerratt BR. Sources of listener disagreement in voice quality assessment. J Acoust Soc Am. 2000;108:1867–1876. https:// doi.org/10.1121/1.1289362.

3. Castro ME, Sund LT, Hoffman MR, et al. The voice problem impact scales (VPIS). J Voice. 2021. https://doi.org/10.1016/j.jvoice. 2021.11.011.

4. Karnell MP, Melton SD, Childes JM, et al. Reliability of clinicianbased (GRBAS and CAPE-V) and patient-based (V-RQOL and IPVI) documentation of voice disorders. J Voice. 2007;21:576–590. https://doi.org/10.1016/j.jvoice.2006.05.001.

5. Nemr K, Simoes-Zenari M, Cordeiro GF, et al. GRBAS and Cape-V scales: high reliability and consensus when applied at different times. J Voice. 2012;26:812.e17–812.e22. https://doi.org/10.1016/j.jvoice.2012.03.005.

6. Kreiman J, Gerratt BR, Kempster GB, Erman A, Berke GS. Perceptual evaluation of voice quality: review, tutorial, and a framework for future research. J Speech Hear Res. 1993;36:21–40. https://doi.org/10.1044/jshr.3601.21.

7. Fujiki RB, Thibeault SL. Examining relationships between GRBAS ratings and acoustic, aerodynamic and patient-reported voice measures in adults with voice disorders. J Voice. 2021;37:P390–P397. https://doi.org/10.1016/j.jvoice.2021.02.007.

8. Bele IV. Reliability in perceptual analysis of voice quality. J Voice. 2005;19:555–573. https://doi.org/10.1016/j.jvoice.2004.08.008.

9. Kelchner LN, Brehm SB, Weinrich B, et al. Perceptual evaluation of severe pediatric voice disorders: rater reliability using the consensus auditory perceptual evaluation of voice. J Voice. 2010;24:441–449. https://doi.org/10.1016/j.jvoice.2008.09.004.

10. Barsties VLB, Maryn Y, Gerrits E, et al. The acoustic breathiness index (ABI): a multivariate acoustic model for breathiness. J Voice. 2017;31:511 e11–511 e27. https://doi.org/10.1016/j.jvoice.2016.11. 017.

11. Batthyany C, Latoszek BBV, Maryn Y. Meta-analysis on the validity of the acoustic voice quality index. J Voice. 2022. https://doi. org/10.1016/j.jvoice.2022.04.022.

12. Eadie TL, Kapsner M, Rosenzweig J, et al. The role of experience on judgments of dysphonia. J Voice. 2010;24:564–573. https://doi.org/ 10.1016/j.jvoice.2008.12.005.

13. Englert M, Latoszek BBV, Behlau M. Exploring the validity of acoustic measurements and other voice assessments. J Voice. 2022. https://doi.org/10.1016/j.jvoice.2021.12.014.

14. Kempster G, Gerratt BR, Abbott KV, et al. Consensus auditoryperceptual evaluation of voice: development of a standardizd clinical protocol. Am J Speech-Lang Pathol. 2009;18:124–132.

15. Erickson ML. Inexperienced listeners’ perception of timbre dissimilarity within and between voice categories. J Voice. 2020;34:302 e1–302 e13. https://doi.org/10.1016/j.jvoice.2018.09.012.

16. Erickson ML. Dissimilarity and the classification of male singing voices. J Voice. 2008;22:290–299. https://doi.org/10.1016/j.jvoice. 2006.10.002.

17. Erickson ML. Can inexperienced listeners hear who is flat? The role of timbre and vibrato. J Voice. 2016;30:638 e9–638 e20. https://doi. org/10.1016/j.jvoice.2015.07.014.

18. Erickson ML. Dissimilarity and the classification of female singing voices: a preliminary study. J Voice. 2003;17:195–206. https://doi. org/10.1016/s0892-1997(03)00022-5.

19. Erickson ML. Acoustic properties of the voice source and the vocal tract: are they perceptually independent? J Voice. 2016;30:772 e9–772 e22. https://doi.org/10.1016/j.jvoice.2015.11.010.

20. Erickson ML. Can inexperienced listeners hear who is singing? The role of onset cues. J Voice. 2018;32:466–473. https://doi.org/10.1016/ j.jvoice.2017.06.017.

21. Erickson ML, Burchard J, Phillips P. Can listeners hear who is singing? The development of voice category perception. J Voice. 2018;32:459–465. https://doi.org/10.1016/j.jvoice.2017.06.016.

22. Kreiman J, Gerratt BR, Garellek M, et al. Toward a unified theory of voice production and perception. Loquens. 2014;1:e009. https:// doi.org/10.3989/loquens.2014.009.

23. Kreiman J, Gerratt BR, Ito M. When and why listeners disagree in voice quality assessment tasks. J Acoust Soc Am. 2007;122:2354 –2364. https://doi.org/10.1121/1.2770547.

24. Fujimura S, Kojima T, Okanoue Y, et al. Classification of voice disorders using a one-dimensional convolutional neural network. J Voice. 2022;36:15–20. https://doi.org/10.1016/j.jvoice.2020.02.009.

25. Hegde S, Shetty S, Rai S, et al. A survey on machine learning approaches for automatic detection of voice disorders. J Voice. 2019;33:947 e11–947 e33. https://doi.org/10.1016/j.jvoice.2018.07.014.

26. Kojima T, Fujimura S, Hasebe K, et al. Objective assessment of pathological voice using artificial intelligence based on the GRBAS scale. J Voice. 2021. https://doi.org/10.1016/j.jvoice.2021.11.021.

27. Zhang Z. Estimation of vocal fold physiology from voice acoustics using machine learning. J Acoust Soc Am. 2020;147:EL264. https:// doi.org/10.1121/10.0000927.

28. Melley LE, Sataloff RT. Beyond the buzzwords: artificial intelligence in laryngology. J Voice. 2022;36:2–3. https://doi.org/10.1016/j.jvoice. 2021.03.001.

29. Uloza V, Ulozaite-Staniene N, Petrauskas T. An iOS-based VoiceScreen application: feasibility for use in clinical settings-a pilot study. Eur Arch Otorhinolaryngol. 2023;280(1):277–284. https://doi. org/10.1007/s00405-022-07546-w.

30. Cho WK, Choi SH. Comparison of convolutional neural network models for determination of vocal fold normality in laryngoscopic images. J Voice. 2020;36:p590–p598. https://doi.org/10.1016/j.jvoice. 2020.08.003.

31. Abinaya S, Aruna S, Dharmasamvarthini R, et al. Singer voice recognition using mfccgmm and neural network. Int J Eng Res Technol. 2017;5.

32. Zhang H., Jiang Y., Jang T., et al. Learn by Referenceing: Towards Deep Metric Learning for Singing Assessment; 2021.

33. Jayakumar T, Benoy JJ. Acoustic voice quality index (AVQI) in the measurement of voice quality: a systematic review and meta-analysis. J Voice. 2022. https://doi.org/10.1016/j.jvoice.2022.03.018.

34. Hasanvand A, Salehi A, Ebrahimipour M. A cepstral analysis of normal and pathologic voice qualities in iranian adults: a comparative study. J Voice. 2017;31:508 e17–508 e23. https://doi.org/10. 1016/j.jvoice.2016.10.017.

35. Heman-Ackah YD, Heuer RJ, Michael DD, et al. Cepstral peak prominence: a more reliable measure of dysphonia. Ann Otol Rhinol Laryngol. 2003;112:324–333. https://doi.org/10.1177/000348940311200406.

36. Peterson EA, Roy N, Awan SN, et al. Toward validation of the cepstral spectral index of dysphonia (CSID) as an objective treatment outcomes measure. J Voice. 2013;27:401–410. https://doi.org/ 10.1016/j.jvoice.2013.04.002.

37. Ali Z, Alsulaiman M, Muhammad G, et al. Intra- and inter-database study for Arabic, English, and German databases: do conventional speech features detect voice pathology? J Voice. 2017;31(3):386 e1–386 e8. https://doi.org/10.1016/j.jvoice.2016.09.009.

38. Whisper-Timestamped. Version LintoAI2023WhisperTimeStamped. GitHub; 2023.

39. Radford A, Kim JW, Xu T, et al. Robust speech recognition via large-scale weak supervision. PrePrint. 2022.arXiv 221204356.

40. Vaswani A., Shazeer N., Parmar N., et al. Attention is all you need. presented at: 31st Conference on Neural Information Processing Systems NIPS; 2017; Long Beach, CA, USa.

41. Monir R, Kostrzewa D, Mrozek D. Singing voice detection: a survey. Entropy. 2022;24:1–17. https://doi.org/10.3390/e24010114.

42. J.-L. Rouas, L. Ioannidis. Automatic classification of phonation modes in singing voice: towards singing style characterisation and application to ethnomusicological recordings. inter- speech, Sep 2016, San francisco, United States. pp.150 - 154, 10.21437/ Interspeech.2016-1135 . hal- 01392305.

43. Leglaive S., Hennequin R., Badeu R. Singing voice detection with deep recurrent neural networks. 2015:121125.

44. Brandner M, Bereuter PA, Kadiri SR, et al. Classification of phonation modes in classical singing using modulation power spectral features. IEEE Access. 2023;11:29149–29161. https://doi.org/10. 1109/access.2023.3260187.

45. Howard DM, Brereton J, Welch GF, et al. Are real-time displays of benefit in the singing studio? An exploratory study. J Voice. 2007;21:20–34. https://doi.org/10.1016/j.jvoice.2005.10.003.

46. La FMB, Wistbacka G, Andrade PA, et al. Real-time visual feedback of airflow in voice training: aerodynamic properties of two flow ball devices. J Voice. 2017;31:390 e1–390 e8. https://doi.org/10.1016/ j.jvoice.2016.09.024.

47. Barnes-Burroughs K, Lan WY, Edwards E, et al. Current attitudes toward voice studio teaching technology: a bicoastal survey of classical singing pedagogues. J Voice. 2008;22:590–602. https://doi. org/10.1016/j.jvoice.2006.12.004.

48. Proutskova P, Rhodes C, Crawford T, et al. Breathy, resonant, pressed—automatic detection of phonation mode from audio recordings of singing. J New Music Res. 2013;42:171–186. https://doi. org/10.1080/09298215.2013.821496.

49. Kadiri SR, Alku P. Mel-frequency cepstral coefficients derived using the zero-time windowing spectrum for classification of phonation types in singing. J Acoust Soc Am. 2019;146(5):EL418. https://doi. org/10.1121/1.5131043.

50. Stoller D., Dixon S. Analysis and classification of phonation modes in singing. 2016.

51. DeLeo LeBorgne W, Lee L, Stemple JC, Bush H. Perceptual findings on the broadway belt voice. J Voice. 2010;24:678–689. https://doi. org/10.1016/j.jvoice.2009.02.004.

52. Beeman SA. Perceptions of voice teachers regarding students’ vocal behaviors during singing and speaking. J Voice. 2017;31:111.e19–111.e28. https://doi.org/10.1016/j.jvoice.2016.02.007.

53. Pinto CM. Listeners’ perception of vocal effects during singing. J Voice. 2023. https://doi.org/10.1016/j.jvoice.2023.03.021.

54. Erickson ML, Perry S, Handel S. Discrimination functions: can they be used to classify singing voices? J Voice. 2001;15:492–502. https:// doi.org/10.1016/s0892-1997(01)00049-2.

55. Bourne T, Kenny D. Vocal qualities in music theater voice: perceptions of expert pedagogues. J Voice. 2016;30:128.e1–128.e12. https://doi.org/10.1016/j.jvoice.2015.03.008.

56. Aaen M, McGlashan J, Christop N, et al. Deconstructing timbre into 5 physiological parameters: vocal mode, amount of metal, degree of density, size of larynx, and sound coloring. J Voice. 2021. https://doi.org/10.1016/j.jvoice.2021.11.013.

57. Aaen M, McGlashan J, Christoph N, et al. Extreme vocal effects distortion, growl, grunt, rattle, and creaking as measured by electroglottography and acoustics in 32 healthy professional singers. J Voice. 2021. https://doi.org/10.1016/j.jvoice.2021.11.010.

58. Aaen M, McGlashan J, Thu KT, et al. Assessing and quantifying air added to the voice by means of laryngostroboscopic imaging, EGG, and acoustics in vocally trained subjects. J Voice. 2021;35:326 e1–326 e11. https://doi.org/10.1016/j.jvoice.2019.09.001.

59. Aaen MH, McGlashan J, Sadolin C. Laryngostroboscopic exploration of rough vocal effects in singing and their statistical recognisability—an anatomical and physiological descriptions and visual recognisability study of Distortion, Growl, Rattle, and Grunt using laryngostroboscopic imaging and panel assessment. J Voice. 2017;34:162.e5–162.e14. https://doi.org/10.1016/j.jvoice.2017.12.020.

60. Sonninen AP, Hurme. On the terminology of voice research. J Voice. 1992;6:188–193.

61. Henrich Bernardoni N, Smith J, Wolfe J. Vocal tract resonances in singing: variation with laryngeal mechanism for male operatic singers in chest and falsetto registers. J Acoust Soc Am. 2014;135:491–501. https://doi.org/10.1121/1.4836255.

62. Henrich N. Mirroring the voice from Garcia to the present day: some insights into singing voice registers. Logoped Phoniatr Vocol. 2006;31:3–14. https://doi.org/10.1080/14015430500344844.

63. Herbst CT. Register—the snake pit of voice pedagogy. Part 1: proprioception, perception, and laryngeal mechanisms. J Sing. 2020;77:175–190.

64. Herbst CT. Registers—the snake pit of voice pedagogy. Part 2: mixed voice, vocal tract infoeunces influences, individual teaching systems. J. Sing. 2021;77:345.

65. Aaen M, McGlashan J, Sadolin C. Curbing-the metallic mode inbetween: an empirical study qualifying and categorizing restrained sounds known as Curbing based on audio perception, laryngostroboscopic imaging, acoustics, LTAS, and EGG. J Voice. 2017;31:644 e1–644 e10. https://doi.org/10.1016/j.jvoice.2017.01.010.

66. Aaen MH, McGlashan J, Sadolin C. Investigating laryngeal "Tilt" on same-pitch phonation-preliminary findings of vocal mode metal and density parameters as alternatives to cricothyroid-thyroarytenoid "Mix". J Voice. 2018;33:p806.e9–p806.e21. https://doi.org/10.1016/j. jvoice.2018.02.023.

67. Leppavuori M., Ikävalko T., Aaen M., et al. Aerodynamic and Electroglottographic Measurements of CVT Vocal Modes determined by Degrees of Metal and Density: A Preliminary Double-Case Study. presented at: 14th Pan-European Voice Conference, PEVoC 2022; 2022; Tallinn, Estonia.

68. McGlashan J, Thuesen MA, Sadolin C. Overdrive and edge as refiners of "Belting"?: An empirical study qualifying and categorizing "Belting" based on audio perception, laryngostroboscopic imaging, acoustics, LTAS, and EGG. J Voice. 2017;31:385.e11–385.e22. https://doi.org/10.1016/j.jvoice.2016.09.006.

69. Sundberg J, Bitelli M, Holmberg A, et al. The “Overdrive” mode in the complete vocal technique”: a preliminary study. J Voice. 2017;31:528–535.

70. Saldias M, Laukkanen AM, Guzman M, et al. The vocal tract in loud twang-like singing while producing high and low pitches. J Voice. 2021;35. https://doi.org/10.1016/j.jvoice.2020.02.005.

71. Austin S. Read the footnotes! Garcia on the timbres. J Sing. 2016;72:363–370.

72. Cleveland T. Acoustic properties of voice timbre types and their influence on voice classification. J Acoust Soc Am. 1977;61:1622–1629.

73. Bestebreurtje ME, Schutte HK. Resonance strategies for the belting style: results of a single female subject study. J Voice. 2000;14:194–204. https://doi.org/10.1016/s0892-1997(00)80027-2.

74. De Bodt MS, Clement G, Wuyts FL, et al. The impact of phonation mode and vocal technique on vocal fold closure in young females with normal voice quality. J Voice. 2012;26:818.e1–818.e4. https:// doi.org/10.1016/j.jvoice.2012.05.003.

75. Detweiler R. An investigation of the laryngeal system as the resonance source of the singer’s formant. J Voice. 1994;8:303–313.

76. Echternach M, Popeil L, Traser L, et al. Vocal tract shapes in different singing functions used in musical theater singing-a pilot study. J Voice. 2014;28:653.e1–653.e7. https://doi.org/10.1016/j.jvoice.2014. 01.011.

77. Echternach M, Sundberg J, Arndt S, et al. Vocal tract in female registers—a dynamic real-time MRI study. J Voice. 2010;24:133–139. https://doi.org/10.1016/j.jvoice.2008.06.004.

78. Carlsson G, Sundberg J. Formant frequency tuning in singing. J Voice. 1992;6:256–260.

79. Herbst CT, Story BH, Meyer D. Acoustical theory of vowel modification strategies in belting. J Voice. 2023. https://doi.org/10.1016/j. jvoice.2023.01.004.

80. Ritzerfeld WGJ, Miller DG. Formant tuning and feedback in the male passaggio. J Voice. 2017;31:506.e7–506.e17. https://doi.org/10.1016/j. jvoice.2016.10.006.

81. Sundberg J. Perceptual aspects of singing. J Voice. 1994;8:106–122. https://doi.org/10.1016/s0892-1997(05)80303-0.

82. Titze IR, Mapes S, Story B. Acoustics of the tenor high voice. J Acoust Soc Am. 1994;95:1133–1142. https://doi.org/10.1121/1.408461.

83. Brixen E.B., Sadolin C., Kjelin H. On Acoustic Detection of Vocal Modes. presented at: 132nd Convention of the Audio Engineering Society; 2012; Budapest, Hungary.

84. Brixen E.B., Sadolin C., Kjelin H. Acoustical characteristics of vocal modes in singing. presented at: The 134th Convention of the Audio Engineering Society; 2013; Rome, Italy.

85. McGlashan J, Sayles M, Sadolin C, et al. Vocal effects in singing: a study of intentional distortion using laryngostroboscopy and electrolaryngography. AES. 2013.

86. Sadolin C. Complete Vocal Technique. Shout Publishing; 2017.

87. Sadolin C. Complete Vocal Technique. Shout Publishing; 2021.

88. Leppavuori M, Lammentausta E, Peuna A, et al. Characterizing vocal tract dimensions in the vocal modes using magnetic resonance imaging. J Voice. 2021;35. https://doi.org/10.1016/j.jvoice.2020.01.015.

89. Saldias M, Guzman M, Miranda G, et al. A computerized tomography study of vocal tract setting in hyperfunctional dysphonia and in belting. J Voice. 2019;33:412–419. https://doi.org/10.1016/j.jvoice.2018.02.001.

90. Aaen M, McGlashan J, Sadolin C. Investigating laryngeal "Tilt" on same-pitch phonation-preliminary findings of vocal mode metal and density parameters as alternatives to cricothyroid-thyroarytenoid "Mix". J Voice. 2019;33. https://doi.org/10.1016/j.jvoice.2018.02.023.

91. McGlashan J, Aaen M, White A, Sadolin C. Complete Vocal Technique Voice Therapy for Muscle Tension Dysphonia (CVT4MTD) (CVT4MTD). ClinicalTrialsgov; 2022.

92. Ikävalko T, Laukkanen A-M, McAllister A, et al. Three professional singers’ vocal tract dimensions in operatic singing, kulning, and edge—a multiple case study examining loud singing. J Voice. 2022. https://doi.org/10.1016/j.jvoice.2022.01.024.

93. Brixen E.B., Sadolin C., Kjelin H. The importance of onset features in listeners’ perception of vocal modes in singing; 2014.

94. Rough Sadolin C. Ready, and Able. International Music Publications IMP. Warner/Chappell; 1991.

95. Sundberg J, Thalen M. Respiratory and acoustical differences between belt and neutral style of singing. J Voice. 2015;29:418–425. https://doi.org/10.1016/j.jvoice.2014.09.018.

96. Sundberg J, Thalen M. What is "Twang"? J Voice. 2010;24:654–660. https://doi.org/10.1016/j.jvoice.2009.03.003.

97. Sundberg J, Thalen M, Popeil L. Substyles of belting: phonatory and resonatory characteristics. J Voice. 2012;26:44–50. https://doi.org/10. 1016/j.jvoice.2010.10.007.

98. Yanagisawa E, Estill J, Kmucha S, et al. The contribution of aryepiglottic constriction to ’ringing’ voice quality—a videolaryngoscopic study with acoustic analysis. J Voice. 1989;3:342–350.

99. Leppävouri M. Characterization of Vocal Modes using Magnetic Resonance Imaging and Acoustic Analysis. presented at: 7th World Voice Consortium Conference: New Challenges in Voice Science and Care; 2017; Copenhagen, DK.

100. Aaen M., Christoph N., McGlashan J., Sadolin C. Correlating Degree of Thyroid Tilt Independent of fo Control as a Mechanism for Phonatory Density with EGG and Acoustic Measures across Loudness Conditions. Folia Phoniatrica et Logopaedica. In Review;

101. Aaen M., Christoph N., McGlashan J., Sadolin C. Deconstructing Timbre into 5 Physiological Parameters: Vocal Mode, Amount of Metal, Degree of Density, Size of Larynx, and Sound Coloring. Journal of Voice. In Press, Corrected Proof;

102. Munir N., Sadolin C., Kjelin H., Silcocks P., McGlashan J. Assessing the validity of a method for classification of the singing voice into four vocal modes as taught by ’complete vocal tech- nique’. 2007:

103. Chen T, Guestrin C. Xgboost: A Scalable Tree Boosting System. New York, NY: Association for Computing Machinery; 2016:785–794.

104. Laryngograph. Speech Studio Users Guide. Laryngograph; 2011.

105. Hillenbrand J, Cleveland RA, Erickson RL. Acoustic correlates of breathy vocal quality. J Speech Hear Res. 1994;37:769–778. https:// doi.org/10.1044/jshr.3704.769.

106. Kasuya H, Ogawa S, Mashima K. Normalised noise energy as an acoustic measure to evaluate pathologic voice. J Acoust Soc Am. 1986;80:1329–1334.

107. Yumoto E, Gould WJ, Baer T. Harmonics-to-noise ratio as an index of the degree of hoarseness. J Acoust Soc Am. 1982;71:1544–1549.

108. Farrús M, Hernando J, Ejarque P. Jitter and shimmer measurements for speaker recognition. IEEE Trans Audio Speech Lang Process. 2008;16:1602–1612.

109. Sundberg J, Nordenberg M. Effects of vocal loudness vari- ation on spectrum balance as reflected by the alpha measure of long-termaverage spectra of speech. J Acoust Soc Am. 2006;120:453–457.

110. Dave N. Feature extraction methods lpc, plp and mfcc in speech recognition. Int J Adv Res Eng Technol. 2013;1:1–4.

111. Belalcázar-Bolaños E.A., Orozco-Arroyave J.F., Vargas-Bonilla T., et al. Glottal flow pattern analyses for parkinson’s disease detection. presented at: International Conference on Text, Speech, and Dialogue; 2016; Brno, Czech Republic.

112. Baker CP, Sundberg J, Purdy SC, et al. CPPS and voice-source parameters: objective analysis of the singing voice. J Voice. 2022. https://doi.org/10.1016/j.jvoice.2021.12.010.

113. Fraile R, Godino-Llorente JI. Cepstral peak prominence: a comprehensive analysis. Biomed Signal Process Control. 2014;14:42–54. https://doi.org/10.1016/j.bspc.2014.07.001.

114. Heman-Ackah YD, Sataloff RT, Laureyns G, et al. Quantifying the cepstral peak prominence, a measure of dysphonia. J Voice. 2014;28:783–788. https://doi.org/10.1016/j.jvoice.2014.05.005.

115. Yegnanarayana B, Gowda DN. Spectro-temporal analysis of speech signals using zero-time windowing and group delay function. Speech Comun. 2013;55:782–795.

116. Kadiri SR, Alku P. Glottal features for classification of phonation type from speech and neck surface accelerometer signals. Comput Speech. 2021;70:1–13. https://doi.org/10.1016/j.csl.2021.101232.

117. Vasquez J.C. DisVoice. July 2023.

118. Complete Vocal Institute. CVT In Numbers.

119. Kadiri SR, Alku P, Yegnanarayana B. Analysis and classification of phonation types in speech and singing voice. Speech Commun. 2020;118:33–47. https://doi.org/10.1016/j.specom.2020.02.004.

120. Kuhn M, Johnson K. Applied Predictive Modeling. Springer; 2018.

121. Lyons J. Mel Frequency Cepstral Coefficient (MFCC) tutorial. Accessed July 20, 2023.

122. Hasan MR, Hasan M, Hossain MZ. How many mel-frequency cepstral coefficients to be utilised in speech recognition? A study with the Bengali language. J Eng. 2021:817–827.

123. Automatic Speech Recognition. Hugging Face; 2023.

124. Vaezipour A, Campbell J, Theodoros D, et al. Mobile apps for speechlanguage therapy in adults with communication disorders: review of content and quality. JMIR Mhealth Uhealth. 2020;8:e18858. https://doi. org/10.2196/18858.

125. Constantini AC, Ribeiro VV, Behlau M. Voice disorder classifications: a scoping review—part A. J Voice. 2022. https://doi.org/10. 1016/j.jvoice.2022.11.016.

126. Aaen M, Sadolin C, White A, et al. Extreme vocals-a retrospective longitudinal study of vocal health in 20 professional singers performing and teaching rough vocal effects. J Voice. 2022. https://doi. org/10.1016/j.jvoice.2022.05.002.

127. Phyland DJ, Oates J, Greenwood KM. Self-reported voice problems among three groups of professional singers. J Voice. 1999;13:602–611.

128. Phyland DJ, Thibeault SL, Benninger MS, et al. Perspectives on the impact on vocal function of heavy vocal load among working professional music theater performers. J Voice. 2013;27:390.e31–390.e39. https://doi.org/10.1016/j.jvoice.2012.12. 003.

129. da Rocha LM, Behlau M, Souza LDM. Risk factors for recurrent perceived voice disorders in elementary school teachers-a longitudinal study. J Voice. 2021;35:325.e23–325.e27. https://doi.org/10. 1016/j.jvoice.2019.08.030.

130. Hagelberg AM, Simberg S. Prevalence of voice problems in priests and some risk factors contributing to them. J Voice. 2015;29:276–281. https://doi.org/10.1016/j.jvoice.2014.08.015.

131. Lloyd AT, Gerhard J, Baker P, et al. Prevalence of vocal fold pathologies among first-year singing students across genres. Laryngoscope. 2020;130:1996–2002. https://doi.org/10.1002/lary. 28354.

132. Martins RH, Pereira ER, Hidalgo CB, et al. Voice disorders in teachers. A review. J Voice. 2014;28:716–724. https://doi.org/10. 1016/j.jvoice.2014.02.008.

133. Pestana PM, Vaz-Freitas S, Manso MC. Prevalence of voice disorders in singers: systematic review and meta-analysis. J Voice. 2017;31:722–727. https://doi.org/10.1016/j.jvoice.2017.02.010.

134. Sataloff RT, Hawkshaw MJ, Johnson JL, et al. Prevalence of abnormal laryngeal findings in healthy singing teachers. J Voice. 2012;26:577–583. https://doi.org/10.1016/j.jvoice.2012.01.002.

135. Unterhofer C, Marscheider J, Auer S, et al. Prevalence of dysphonia in metal singers and the impact of vocal education: a subjective analysis. J Voice. 2023. https://doi.org/10.1016/j.jvoice.2022.12.004.

136. Alegria R, Vaz Freitas S, Manso MC. Effectiveness of voice therapy in patients with vocal fold nodules: a systematic search and narrative review. Eur Arch Otorhinolaryngol. 2020;277:2951–2966. https://doi. org/10.1007/s00405-020-06059-8.

137. Rubino M, Abbott KV. Scoping review of voice therapy adherence. J Voice. 2021. https://doi.org/10.1016/j.jvoice.2021.09.020.

138. Ziegler A, Dastolfo C, Hersan R, et al. Perceptions of voice therapy from patients diagnosed with primary muscle tension dysphonia and benign mid-membranous vocal fold lesions. J Voice. 2014;28:742–752. https://doi.org/10.1016/j.jvoice.2014.02.007.

139. Molini-Avejonas DR, Rondon-Melo S, Amato CA, et al. A systematic review of the use of telehealth in speech, language and hearing sciences. J Telemed Telecare. 2015;21:367–376. https://doi. org/10.1177/1357633×15583215.

140. Shipchandler TZ, Nesemeier BR, Parker NP, et al. Telehealth opportunities for the otolaryngologist: a silver lining during the COVID-19 pandemic. Otolaryngol Head Neck Surg. 2020;163:112–113. https://doi.org/10.1177/0194599820929641.

141. Strohl MP, Dwyer CD, Ma Y, et al. Implementation of telemedicine in a laryngology practice during the COVID-19 pandemic: lessons learned, experiences shared. J Voice. 2020. https://doi.org/10.1016/j. jvoice.2020.06.017.