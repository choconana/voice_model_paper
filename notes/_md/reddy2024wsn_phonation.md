This is an electronic reprint of the original article.

This reprint may differ from the original in pagination and typographic detail.

Mittapalle, Kiran; Alku, Paavo

Classification of Phonation Types in Singing Voice Using Wavelet Scattering Network-based Features

Published in:

JASA Express Letters

DOI:

10.1121/10.0026241

Published: 01/06/2024

Document Version Publisher's PDF, also known as Version of record

Published under the following license: CC BY

Please cite the original version: Mittapalle, K., & Alku, P. (2024). Classification of Phonation Types in Singing Voice Using Wavelet Scattering Network-based Features. JASA Express Letters, 4(6), Article 065201. https://doi.org/10.1121/10.0026241

JUNE 07 2024

# Classification of phonation types in singing voice using wavelet scattering network-based features

Kiran Reddy Mittapalle; Paavo Alku

![](images/3d61e23a3436de5a836bf2bd020c343e8a04e8e99eb041aa5b5eb9ea04b02293.jpg)

Check for updates

JASA Express Lett. 4, 065201 (2024)

https://doi.org/10.1121/10.0026241

![](images/06d1ffc66d43c47de9027c79cd4d0f96959207d59db2d2aeb5ad7ee08482e5e8.jpg)

Advance your science and career as a member of the Acoustical Society of America

# Classification of phonation types in singing voice using wavelet scattering network-based features

Kiran Reddy Mittapallea) and Paavo Alku Department of Information and Communications Engineering, Aalto University, FI-00076 Espoo, Finland kiran.r.mittapalle@aalto.fi, paavo.alku@aalto.fi

Abstract: The automatic classification of phonation types in singing voice is essential for tasks such as identification of singing style. In this study, it is proposed to use wavelet scattering network (WSN)-based features for classification of phonation types in singing voice. WSN, which has a close similarity with auditory physiological models, generates acoustic features that greatly characterize the information related to pitch, formants, and timbre. Hence, the WSN-based features can effectively capture the discriminative information across phonation types in singing voice. The experimental results show that the proposed WSN-based features improved phonation classification accuracy by at least 9% compared to state-of-the-art features. VC 2024 Author(s). All article content, except where otherwise noted, is licensed under a Creative Commons Attribution (CC BY) license (https://creativecommons.org/licenses/by/4.0/).

[Editor: Matias Zanartu]

https://doi.org/10.1121/10.0026241

Received: 7 March 2024 Accepted: 20 May 2024 Published Online: 7 June 2024

## 1. Introduction

Phonation is brought about by air flowing from the lungs, which results in periodic vibration of the vocal folds (Birkholz et al., 2015; Childers and Lee, 1991; Kreiman et al., 2012; Proutskova et al., 2013; Reddy and Alku, 2021; Sundberg, 1987). Phonation type refers to the vibration mode of the vocal folds and its perceptual counterpart is voice quality (VQ), also referred to as timbre or coloring of the voice (Childers and Lee, 1991; Gobl and Chasaide, 2003; Kreiman et al., 2012). Phonation type is closely related to glottal resistance, which is defined as the quotient between sub-glottal pressure and glottal airflow. John Sundberg introduced four phonation types for singing voice: modal/neutral, breathy, pressed/tense, and flow (Klatt and Klatt, 1990; Sundberg, 1987, 1999).

Modal voice is produced using phonation, where the vocal folds fluctuate in a mode with rapid closures and long glottal closed phase duration. Modal phonation requires the least amount of physical effort, corresponding to low airflow and low sub-glottal pressure. In addition, longitudinal tension of the vocal folds is moderate, and the vocal folds are typically fully adducted (Sundberg, 1995). Breathy phonation is associated with low sub-glottal pressure combined with high glottal flow, and the vocal folds do not close completely during the glottal flow cycle (Klatt and Klatt, 1990; Kreiman et al., 2012; Proutskova et al., 2013; Sundberg, 1995). This phonation type shows reduced vocal fold adduction and minimal vocal fold contact area, which result in laxed singing voice with a high level of turbulent noise (Klatt and Klatt, 1990; Kreiman et al., 2012; Proutskova et al., 2013; Sundberg, 1995, 1999). Popular music singers use breathy phonation skillfully for expressing qualities like sweetness and intimacy in singing (Gobl and Chasaide, 2003). Pressed phonation arises when a low-amplitude glottal flow is accompanied by high sub-glottal pressure such that just a small amount of air manages to pass through the vocal folds (Klatt and Klatt, 1990; Kreiman et al., 2012; Sundberg, 1995). It restricts the resonating quality of the vocal tract, leading to less efficient voice production. The spectrum of a pressed singing voice typically shows a weaker fundamental and more dominating higher harmonics (Kreiman et al., 2012; Sundberg, 1995, 1999). Flow phonation, also called resonant phonation, combines high sub-glottal pressure and high airflow (Sundberg, 1995) and is the encouraged type of phonation for singing effectively. This phonation type enables greater loudness to be achieved by increasing the flow amplitude rather than by decreasing the closing phase duration as in pressed phonation (Sundberg, 1995). Unlike other phonation types, the production of flow phonation is used as a vocal exercise, for example, in voice therapy (Gobl and Chasaide, 2003).

Automatic classification of phonation types in singing voice is essential for various singing-related tasks. For example, subtle changes in phonation type are used routinely by singing teachers to assess the progress of the student (Gobl and Chasaide, 2003; Proutskova et al., 2013). Furthermore, the detection of phonation types was found to be very useful in classification of eight singing styles in a study by Rouas and Ioannidis (2016). In Proutskova et al. (2013), the authors developed the first method of automatic classification of phonation types in singing using six voice source features (also referred to as VQ features) computed from glottal flow signals estimated using a glottal inverse filtering (GIF) algorithm (Alku, 2011). The VQ feature set (FS) consisted of four time-domain features (AQ, NAQ, CIQ, and OQ1) and two frequency-domain features (H1-H2 and HRF). For more details about these features, the reader is referred to Alku et al. (2002) and Airas and Alku (2007). The study by Proutskova et al. (2013) also introduced the only publicly available singing voice database for classification of phonation types (referred to as the Soprano database). The results reported in Proutskova et al. (2013) suggested that the VQ features alone are not sufficient for classification and this is mainly due to significant source-filter coupling in singing voices, which deteriorates the GIF-based separation of the source and tract. In Rouas and Ioannidis (2016), features extracted directly from the acoustic microphone signals, such as harmonic amplitudes, formant frequencies, cepstral peak prominence (CPP), and harmonic-to-noise (HNR) were investigated along with the VQ features for the classification task. It was observed that the features derived from acoustic signals provided much better accuracies compared to the VQ features. Furthermore, Rouas and Ioannidis (2016) observed an improvement in performance when the VQ features were combined with the acoustic features derived directly from the acoustic voice signals. A large number of spectral statistics, such as spectral centroid, spectral flux, spectral energies in different bands along with various voice source features, and mel-frequency cepstral coefficients (MFCCs), were investigated by Stoller et al. (2016). Kadiri and Yegnanarayana (2018) proposed using cepstral features derived from the single frequency filtering (SFF) method, which provides higher spectro-temporal resolution for the classification task. Recently, in Kadiri et al. (2020), features derived via the zero-frequency filtering (ZFF) and zero-time windowing (ZTW) methods were investigated along with the VQ and MFCC features. Their study gave an accuracy of 85% for the classification of three phonation types (neutral, breathy, and pressed) in singing voice by combining conventional features (VQ and MFCC) with the SFF-, ZFF-, and ZTW-based features. In Wang et al. (2023), an approach based on disentangled adversarial domain adaptation network was proposed for the detection of phonation types in singing and speech.

In previous studies on the classification of phonation types in singing voice, it has been observed that most confusions occur between breathy and modal voices and between flow and pressed voices (Kadiri and Yegnanarayana, 2018; Proutskova et al., 2013; Rouas and Ioannidis, 2016; Stoller et al., 2016). Therefore, there is a need for features which better reflect differences in voice production characteristics between these classes. The current study proposes to use wavelet scattering network (WSN)-based features for automatic classification of phonation types in singing voice. The WSN is a knowledge-based feature extractor which involves cascaded decomposition and convolution of a signal with wavelets, followed by complex modulus, and local averaging (And-en and Mallat, 2014; Mallat, 2012; Reddy et al., 2022). This transform has a close similarity with several neurophysiological models of auditory processing based on cascades of constant-Q filterbanks and rectifiers (Chi et al., 2005; Dau et al., 1997). Timbre is mainly determined by the harmonic content of a sound, the dynamic characteristics of the sound, such as vibrato/tremolo, and the attack-decay envelope of the sound (Backus and Coltman, 1970; Rossing and Stumpf, 1982). The scattering transform coefficients provide accurate representations of harmonic and nonharmonic spectral structures for voiced and unvoiced sounds, respectively. Furthermore, they can characterize transient phenomena (such as attacks), amplitude modulations, and timbre in audio signals with greater precision (And-en and Mallat, 2011). Therefore, we hypothesize that the WSN-based features can better represent different phonation types in singing voice and aid in improving the classification performance. To the best of our knowledge, this is the first study investigating the WSN-based features in automatic classification of phonation types. Recently, the scattering features have shown good performance in a few audio-related tasks such as music genre classification and pathological speech classification (And-en and Mallat, 2011; Keerthana et al., 2024; Reddy et al., 2022).

The rest of the paper is structured as follows: Section 2 provides details about feature extraction based on the WSN. The database, baseline features, and classifier are described in Sec. 3. The results of the classification experiments are reported in Sec. 4, and the conclusions of this study are provided in Sec. 5.

## 2. WSN

The WSN (And-en and Mallat, 2014; Mallat, 2012) is a time-frequency analysis method for extracting features at multiple layers for classification (see Fig. 1). Although scattering coefficients can be computed for any order, a two-layer WSN is considered sufficient to gather all the latent information that contributes toward classification as the values of scattering coefficients beyond the second layer carry less important information (And-en and Mallat, 2011, 2014; Keerthana et al., 2024; Mallat, 2012; Reddy et al., 2022). For this reason, we use a two-layer WSN in the current study. Each layer of a WSN consists of three successive operations, namely, the wavelet transform (convolutions), modulus, and averaging (with a low-pass filter, /). In the first layer, the wavelet transform of input voice signal, xðtÞ, is computed by convolving it with wavelets, $\psi _ { \lambda _ { 1 } }$ , for $\lambda _ { 1 } \in \Lambda _ { 1 }$ , where K denotes the grid of all wavelet center frequencies, k1 (And-en and Mallat, 2014; Mallat, 2012). This can be represented as

$$
W _ { 1 } \boldsymbol { x } = \left( \boldsymbol { x } \star \boldsymbol { \psi } _ { \lambda _ { 1 } } ( t ) \right) _ { t \in \mathbb { R } , \lambda _ { 1 } \in \Lambda _ { 1 } } .\tag{1}
$$

Here, t is time index and wavelets, $\psi _ { \lambda _ { 1 } }$ , have an octave frequency resolution (or number of filters per octave), Q1. Next, the modulus of wavelet coefficients is computed and, finally, the previous calculation result is convolved with a low-pass

![](images/95df126b9aeb1ca18249c591d7b2b1ad6dc715616acc7ed9f5da3bf27c04d0a8.jpg)  
Fig. 1. An illustration of a typical WSN. A WSN iterates on wavelet modulus operators to generate scattering coefficient (feature) vectors for the input voice signal, x.

filter, $\phi$ [of length equal to in-variance scale (or window duration), T, and frequency bandwidth of $\textstyle { \frac { 2 \pi } { T } } ]$ , to produce the first-order scattering coefficients,

$$
\begin{array} { r } { S _ { 1 } x ( t , \lambda _ { 1 } ) = | x \star \psi _ { \lambda _ { 1 } } | \star \phi ( t ) . } \end{array}\tag{2}
$$

The time averaging process [displayed in Eq. (2)] imposes time-shift invariance and stability against time-warping deformations (And-en and Mallat, 2014). Convolving $\vert x \star \psi _ { \lambda _ { 1 } } ( t ) \vert$ with $\phi$ removes high-frequency components to localize the bins covering the lower spectrum (Mallat, 2016). The lost high-frequency information in the first layer is recovered in the second layer by repeating the same operations as in the first layer but with $\vert x \star \psi _ { \lambda _ { 1 } } ( t ) \vert$ as input instead of xðtÞ. This generates second-order scattering coefficients as

$$
\begin{array} { r } { S _ { 2 } x ( t , \lambda _ { 1 } , \lambda _ { 2 } ) = | | x \star \psi _ { \lambda _ { 1 } } ( t ) | \star \psi _ { \lambda _ { 2 } } | \star \phi ( t ) . } \end{array}\tag{3}
$$

The wavelets, $\psi _ { \lambda _ { 2 } } .$ , have an octave frequency resolution, $Q _ { 2 }$ , which may be different from $Q _ { 1 }$ . The second-order coefficients capture complementary high-frequency information. For the two-layer WSN, we set $Q _ { 1 } = 8$ and $Q _ { 2 } = 1$ for the wavelet filterbanks in the first $( \psi _ { \lambda _ { 1 } } )$ and second layers $( \psi _ { \lambda _ { 2 } } )$ , respectively. The wavelets used in this paper are the Gabor (analytic Morlet) wavelets. The first filterbank with $Q _ { 1 } = 8$ models the cochlear filtering and nearly corresponds to a mel-scale frequency subdivision (Chi et al., 2005; Dau et al., 1997). The second filterbank with $Q _ { 1 } = 1$ corresponds to later processing in the neurophysiological models, which helps in characterizing the non-stationary spectral information such as transients or time-varying structures. (Chi et al., 2005; Dau et al., 1997). The scattering cascade is similar to several neurophysiological models of auditory processing, which incorporate cascades of constant- $- \dot { \mathrm { Q } }$ filterbanks followed by nonlinearities (And-en and Mallat, 2014; Dau et al., 1997).

## 2.1 WSN features

The two-layer WSN generates zeroth-, first-, and second-order scattering coefficients for input voice signal, x. In this paper, the scattering coefficients are extracted using a window duration, T, of 150 ms with a 50% overlap. The number of coefficients generated by the wavelet transform will be larger than the size of the input signal, x, because the time variable, t, is not critically sampled (And-en and Mallat, 2014). Furthermore, these coefficients are highly redundant when filters have a significant frequency overlap. In practice, scattering coefficients are normalized and subsampled to reduce redundancy and facilitate fast implementation without losing potentially important information (And-en and Mallat, 2014; Mallat, 2016). The zeroth-order coefficients are generated by a WSN through averaging of x with filter, $\phi .$ For audio signals, which contain little energy at low frequencies (<50 Hz), the zeroth-order coefficients will be approximately zero (And-en and Mallat, 2011, 2014; Reddy et $a l . ,$ 2022) and, hence, are generally discarded. The first- and second-order scattering coefficients, which are low-variance features derived from the input signal, are arranged in the form of an $N \times P$ matrix, where P is the number of time windows (or frames) and N denotes the fixed number of scattering coefficients in each time window. Figure 2 shows the plots of the first- and second-order scattering coefficients obtained from voice signals (sampled at 8 kHz) of the vowel $/ \mathrm { a } I$ uttered in different phonation types. From Fig. 2, it can be observed that the scattering coefficients clearly highlight the differences in the harmonic structures and transient phenomena between the different phonation types.

The number of coefficients generated by a WSN at the first layer depends on $Q _ { 1 }$ and T. Similarly, the number of coefficients generated at the second layer depends on Q1; Q2, and T (And-en and Mallat, 2014). The final feature vector, $\mathrm { N } ,$ is the concatenation of scattering coefficients generated as the output of each layer. With $Q _ { 1 } = 8 , \ Q _ { 2 } = 1$ , and T ¼ 150 ms, the WSN produced 148 (50 first-order and 98 second-order) scattering coefficients for each time window of an input voice signal (sampled at 8 kHz). The coefficients are normalized and log-transformed to improve the classification performance (And-en and Mallat, 2011, 2014). Finally, the scattering coefficients extracted from all the time windows of an utterance are averaged to obtain a 148-dimensional utterance-level feature vector. We conducted experiments using two versions of the scattering features: (i) WSN, which includes scattering coefficients from both the WSN layers, and (ii) WSN_2, which includes scattering coefficients from only the second layer of WSN.

![](images/4f3496dc3934a10b8c8d3a630a6ac1b22c2ba67695033df334cccde6a0fa6e7c.jpg)

![](images/a210cf8b47935f2fba1b44db2424b4ff71da844e53c1d9b1063116fa982c6295.jpg)

![](images/85f34022c2afe04afc9f16ca063df58dc059d53c02f07518a8823a8c498070a8.jpg)

![](images/ba49c0494f56232bd54f47617f25199ae9afb8a29abce1f61e419d296d7528af.jpg)

![](images/d1105a00e52e78179a1cf02e3e355a089139ba541bf03b358b9ac939dded5011.jpg)

![](images/ff2ef66b8bef7d3905ab69646f75e454896cbe61bd0a671413dc1e39cb2c0e57.jpg)

![](images/50a1e587e3221d72f93c5c04cc515a9c0db655d6295ba54215af44ad756f2bb0.jpg)  
Fig. 2. Illustration of the first- and second-order scattering coefficients corresponding to sustained phonation of the vowel /a/ uttered in different phonation types. The left and right panels show the plots for the first-order coefficients and second-order coefficients, respectively. The scattering coefficients were computed using $Q _ { 1 } = 8 , \ Q _ { 2 } = 1$ , and T ¼ 150 ms. The frequencies on the y axis are plotted on a log2 scale.

## 3. Experimental setup

## 3.1 Database

Experiments were conducted using an openly available singing voice database (Kadiri et al., 2020; Proutskova et al., 2013; Rouas and Ioannidis, 2016). The database consists of nine different vowels sung by a professional Russian soprano female singer in four phonation types (modal/neutral, breathy, flow, and pressed/tense) and on all pitches between A3 and G5. All recordings were produced by one female singer under controlled conditions. There are a total of 763 voice signals available for experiments. More details of the database can be found in Proutskova et al. (2013). For feature extraction, the data were down-sampled to 8 kHz from their original sampling frequency of 96 kHz. Note that despite the fact that a change of the sampling frequency may cause variation in the absolute values of some of the features, it does not affect the trend between phonation types (Kadiri et al., 2020). As per our knowledge, the database developed by Proutskova et al. (2013) is the only repository including singing voices of different phonation types which is publicly available for research purposes and has been considered for evaluation in most of the recent studies (Kadiri et al., 2020; Proutskova et al., 2013; Rouas and Ioannidis, 2016).

## 3.2 Baseline features

For comparison, we considered five state-of-the-art (SOTA) FSs, namely, the VQ features (Kadiri et al., 2020; Proutskova et al., 2013), MFCCs, excitation source features derived using the modified ZFF approach (ZFF-excitation; Kadiri et al., 2020; Kadiri and Yegnanarayana, 2018), single frequency filtering cepstral coefficients (SFFCCs; Kadiri and Yegnanarayana, 2018), and zero-time windowing cepstral coefficients (ZTWCCs; Kadiri et al., 2020).

The VQ FS consists of five features (NAQ, QOQ, H1-H2, PSP, and MDQ), which have been reported to be suitable for discrimination of phonation types in many studies (Airas and Alku, 2007; Kreiman et al., 2012; Mehta et al., 2019; Proutskova et al., 2013). Conventional 13-dimensional MFCCs were computed using 25-ms Hamming-windowed frames with a 5-ms frame shift. In addition to the static coefficients, delta and double-delta coefficients were also computed, resulting in a 39-dimensional feature vector. The ZFF-excitation FS consists of four features, namely, the strength of excitation (SoE), energy of excitation (EoE), loudness, and ZFF energy, computed around the glottal closure instants (GCIs) estimated using the modified ZFF approach. For complete details about the extraction of the ZFF-based excitation source features, the reader is referred Kadiri et al. (2020). SFFCCs, proposed in Kadiri and Yegnanarayana (2018), are cepstral coefficients derived using the SFF-based time-frequency representation. First, the SFF magnitude spectrum at each time instant is obtained using a pole radius of 0.995 at intervals of 10 Hz. Next, 13-dimensional static SFFCCs are calculated by computing inverse Fourier transform (IFFT) of the logarithm of the SFF spectrum only at the GCIs, which are estimated using the modified ZFF approach. In addition to the static coefficients, delta and double-delta coefficients are also included, which makes the SFFCC set 39-dimensional. For details on extraction of SFF spectrum and SFFCCs, the reader is referred to Kadiri and Yegnanarayana (2018) and Kadiri et al. (2020). The 39-dimensional ZTWCC set is computed in a similar way as that for SFFCC except that the ZTW spectrum is used in place of the SFF spectrum (Kadiri et al., 2020).

Table 1. Mean and standard deviation (in %) of accuracy in classification of phonation types for various FSs. Boldface indicates the best average classification accuracy.
<table><tr><td>FS</td><td>FS-1</td><td>FS-2</td><td>FS-3</td><td>FS-4</td><td>FS-5</td><td>FS-6</td><td>FS-7</td><td>WSN_2</td><td>WSN</td></tr><tr><td>Mean</td><td>53.55</td><td>63.78</td><td>55.69</td><td>70.12</td><td>71.22</td><td>74.46</td><td>77.47</td><td>83.52</td><td>86.64</td></tr><tr><td>Standard deviation</td><td>6.9</td><td>5.7</td><td>5.3</td><td>4.3</td><td>4.5</td><td>5.1</td><td>4.7</td><td>5.2</td><td>4.8</td></tr></table>

In addition to the five individual baseline features, we also considered two combinations of the baseline FSs: MFCC þ ZFF-excitation þ SFFCC and VQ þ MFCC þ ZFF-excitation þ SFCC þ ZTWCC, which were shown to provide better classification performance than the individual baseline features alone in Kadiri and Yegnanarayana (2018) and Kadiri et al. (2020), respectively. In total, seven baseline FSs were created: (i) VQ (FS-1), (ii) MFCC (FS-2), (iii) ZFF-excitation (FS-3), (iv) SFFCC (FS-4), (v) ZTWCC (FS-5), (vi) MFCC þ ZFF-excitation þ SFFCC (FS-6), and (viii) $\mathrm { V Q } ~ + ~ \mathrm { M F C C } ~ + ~ \mathrm { Z F F } .$ excitation þ SFCC þ ZTWCC (FS-7).

## 3.3 Classifier

A single hidden-layer feed forward neural network (SLFN) was used in the classification experiments. A SLFN is a supervised learning algorithm that learns a nonlinear function, $f ( \cdot ) : R ^ { m } \to R ^ { n }$ , from training data, where the input and output dimensions are represented by m and n, respectively. A SLFN, consisting of an appropriate number of hidden units, provides best performance under data-constrained scenarios (Keerthana et al., 2024; Reddy et al., 2021; Reddy et al., 2022). For the SLFN used in the current study, the rectified linear unit (ReLU) activation function is used for the hidden layer, and a softmax function is used for the output layer. As in previous studies (Kadiri et al., 2020; Kadiri and Yegnanarayana, 2018; Proutskova et al., 2013), experiments were performed by considering tenfold cross-validation (CV) strategy, where the data were partitioned randomly into ten equal portions. In each fold, 90% of the data was used for training, and the remaining data were used for testing. There was no overlap of samples between training and testing in any fold. Using the same experimental setup as in previous studies enables us to compare classification results between the current and previous studies. The mini-batch size and initial learning rate parameters of SLFN were set to 32 and 0.001, respectively. The optimal number of neurons in the hidden layer for the SLFN classifier was derived using a fivefold grid search CV strategy by varying the number of neurons from 32 to 1024 in powers of 2. The optimization was performed using the training data from the first fold, and the number of neurons that maximized CV accuracy was selected. Note that the tuning was performed separately for each baseline FS and the proposed WST FSs. Classification accuracies were saved for each fold and, finally, the mean and standard deviation of the accuracies were computed.

## 4. Results

Table 1 shows the classification accuracies obtained with the baseline and proposed FSs. In the case of the individual baseline FSs, ZTWCC and SFFCC achieved comparable accuracies, which are better than the VQ, MFCC, and ZFF-excitation features. The combined FSs (FS-6 and FS-7) provided better accuracies compared to the individual baseline FSs alone. This highlights the complementary information among the baseline features. The trends in the results observed for the baseline features in this study are in line with the results reported in Kadiri and Yegnanarayana (2018) and Kadiri et al. (2020). Among the combined baseline FSs, the accuracy of 77.47% obtained with FS-7 was better than the accuracy of 74.46% achieved with FS-6. Altogether, the FS-7 FS performed best among the baseline features. Compared to the baseline FSs, the WSN-based features improved the classification accuracy by more than 9%. Even in the case when the scattering features from the second layer, WSN_2, alone were used, the accuracies were at least 6% greater than the accuracies obtained with the baseline FSs. As mentioned previously, the features extracted from the second layer of WSN are very good at representing the transient phenomenon, such as attacks and timbre, which are important in distinguishing various phonation types.

Table 2. Confusion matrix (in %) obtained with the FS-7 FS. Actual label is shown in rows and predicted label is shown in columns.
<table><tr><td></td><td>Breathy</td><td>Flow</td><td>Modal</td><td>Pressed</td></tr><tr><td>Breathy</td><td>84.0</td><td>0</td><td>16</td><td>0</td></tr><tr><td>Flow</td><td>0</td><td>64.1</td><td>2.1</td><td>33.8</td></tr><tr><td>Modal</td><td>14.1</td><td>1.9</td><td>80.1</td><td>3.8</td></tr><tr><td>Pressed</td><td>0.3</td><td>16.4</td><td>4.5</td><td>78.7</td></tr></table>

Table 3. Confusion matrix (in %) obtained with the proposed WSN FS. Actual label is shown in rows and predicted label is shown in columns.
<table><tr><td></td><td>Breathy</td><td>Flow</td><td>Modal</td></tr><tr><td>Breathy</td><td>96.0</td><td>0.6</td><td></td></tr><tr><td>Flow</td><td>0</td><td>73.8</td><td></td></tr><tr><td>Modal</td><td>6.4</td><td>0</td><td></td></tr><tr><td>Pressed</td><td>0</td><td>13.6</td><td></td></tr></table>

An improved classification accuracy with the WSN features indicates that there exists complementary phonation-specific information between the features extracted from the first and second layers of WSN. Note that the VQ features suffer from the usage of GIF to estimate the voice source for singing voice (Kadiri and Yegnanarayana, 2018; Proutskova et al., 2013; Rouas and Ioannidis, 2016). Compared to the VQ features, the ZTWCC and SFFCC features provide better performance as they do not call for source-filter separation. However, these features require accurate estimation of GCIs from singing voice, which is not straightforward (Kadiri and Yegnanarayana, 2018). The key advantage of the WSN features is that they do not depend on accuracy of GIF or GCI estimation to model phonation types in singing voices.

Tables 2 and 3 show confusion matrices obtained with the FS-7 and WSN FSs. In the previous studies (Kadiri and Yegnanarayana, 2018; Rouas and Ioannidis, 2016), it was observed that there are confusions between breathy and modal voices, and flow voices are typically misclassified as pressed voices. As observed from Table 2, FS-7 provides similar classifications for breathy and modal voices. However, FS-7 has a poor classification rate for flow voices and poor performance in discrimination of flow and pressed voices compared to WSN. The proposed WSN features reduce misclassifications to a large extent, and this happens for all classes. Furthermore, there is a remarkable reduction in the number of confusions between breathy and modal voices and between flow and pressed voices. This demonstrates that the WSN features better reflect differences in voice production characteristics between the four phonation types in singing compared to the SOTA features.

## 5. Conclusions

In this paper, we studied features derived using a two-layer WSN for the classification of phonation types in singing voice. A WSN, which has a close similarity with physiological models of the cochlea and auditory pathway, yields acoustic features that characterize the information related to pitch, formant, and timbre. Whereas the features from the first layer represent the harmonic and nonharmonic spectral structures in an approximated mel-frequency scale, the second-order coefficients recover the transients or time-varying structures. This makes WSN a very suitable feature extractor for nonlinear and nonstationary signals. Classification experiments using SLFN showed that the proposed WSN features provide much better discrimination of phonation types in singing voice compared to the SOTA features. The database used in this study contains samples from only one subject. In the future, the performance of the proposed WST features needs to be assessed using a larger corpus with audio samples from multiple subjects to further validate the efficacy and generalizability of the WST features.

## Acknowledgments

This research was supported by the Academy of Finland (Project No. 330139) and Aalto University (the MEC program for India).

## Author Declarations

Conflict of Interest

The authors have no conflicts of interest to disclose.

## Data Availability

The data that support the findings of this study are available from the corresponding author upon reasonable request.

## References

Airas, M., and Alku, P. (2007). “Comparison of multiple voice source parameters in different phonation types,” in Eighth Annual Conference of the International Speech Communication Association, Antwerp, Belgium (August 27–31) (International Speech Communication Association).

Alku, P. (2011). “Glottal inverse filtering analysis of human voice production—A review of estimation and parameterization methods of the glottal excitation and their applications,” Sadhana 36, 623–650.

Alku, P., B€ackstr€om, T., and Vilkman, E. (2002). “Normalized amplitude quotient for parametrization of the glottal flow,” J. Acoust. Soc. Am. 112(2), 701–710.

And-en, J., and Mallat, S. (2011). “Multiscale scattering for audio classification,” in International Society for Music Information Retrieval (ISMIR), Miami, FL (October 24–28, 2011), pp. 657–662.

And-en, J., and Mallat, S. (2014). “Deep scattering spectrum,” IEEE Trans. Signal Process. 62(16), 4114–4128.

Backus, J., and Coltman, J. W. (1970). “The acoustical foundations of music,” Phys. Today 23(5), 69–70.

Birkholz, P., Martin, L., Willmes, K., Kr€oger, B. J., and Neuschaefer-Rube, C. (2015). “The contribution of phonation type to the perception of vocal emotions in German: An articulatory synthesis study,” J. Acoust. Soc. Am. 137(3), 1503–1512.

Chi, T., Ru, P., and Shamma, S. A. (2005). “Multiresolution spectrotemporal analysis of complex sounds,” J. Acoust. Soc. Am. 118(2), 887–906.

Childers, D. G., and Lee, C. K. (1991). “Vocal quality factors: Analysis, synthesis, and perception,” J. Acoust. Soc. Am. 90(5), 2394–2410.

Dau, T., Kollmeier, B., and Kohlrausch, A. (1997). “Modeling auditory processing of amplitude modulation. I. detection and masking with narrow-band carriers,” J. Acoust. Soc. Am. 102(5), 2892–2905.

Gobl, C., and Chasaide, A. N. (2003). “The role of voice quality in communicating emotion, mood and attitude,” Speech Commun. 40(1-2), 189–212.

Kadiri, S. R., Alku, P., and Yegnanarayana, B. (2020). “Analysis and classification of phonation types in speech and singing voice,” Speech Commun. 118, 33–47.

Kadiri, S. R., and Yegnanarayana, B. (2018). “Analysis and detection of phonation modes in singing voice using excitation source features and single frequency filtering cepstral coefficients (SFFCC),” in Interspeech, Hyderabad, India (September 2–6, 2018) (International Speech Communication Association), pp. 441–445.

Keerthana, Y. M., Reddy, M. K., Alku, P., Rao, K. S., and Mitra, P. (2024). “Automatic classification of neurological voice disorders using wavelet scattering features,” Speech Commun. 157, 103040.

Klatt, D. H., and Klatt, L. C. (1990). “Analysis, synthesis, and perception of voice quality variations among female and male talkers,” J. Acoust. Soc. Am. 87(2), 820–857.

Kreiman, J., Shue, Y.-L., Chen, G., Iseli, M., Gerratt, B. R., Neubauer, J., and Alwan, A. (2012). “Variability in the relationships among voice quality, harmonic amplitudes, open quotient, and glottal area waveform shape in sustained phonation,” J. Acoust. Soc. Am. 132(4), 2625–2632.

Mallat, S. (2012). “Group invariant scattering,” Commun. Pure Appl. Math. 65(10), 1331–1398.

Mallat, S. (2016). “Understanding deep convolutional networks,” Philos. Trans. R. Soc. A 374(2065), 20150203.

Mehta, D. D., Espinoza, V. M., Van Stan, J. H., Zanartu, M., and Hillman, R. E. ( \~ 2019). “The difference between first and second harmonic amplitudes correlates between glottal airflow and neck-surface accelerometer signals during phonation,” J. Acoust. Soc. Am. 145(5), EL386–EL392.

Proutskova, P., Rhodes, C., Crawford, T., and Wiggins, G. (2013). “Breathy, resonant, pressed—Automatic detection of phonation mode from audio recordings of singing,” J. New Music Res. 42(2), 171–186.

Reddy, M. K., and Alku, P. (2021). “A comparison of cepstral features in the detection of pathological voices by varying the input and filterbank of the cepstrum computation,” IEEE Access 9, 135953–135963.

Reddy, M. K., Helkkula, P., Keerthana, Y. M., Kaitue, K., Minkkinen, M., Tolppanen, H., Nieminen, T., and Alku, P. (2021). “The automatic detection of heart failure using speech signals,” Comput. Speech Lang. 69, 101205.

Reddy, M. K., Keerthana, Y. M., and Alku, P. (2022). “End-to-end pathological speech detection using wavelet scattering network,” IEEE Signal Process. Lett. 29, 1863–1867.

Rossing, T. D., and Stumpf, F. B. (1982). “The science of sound,” Am. J. Phys. 50(10), 955.

Rouas, J.-L., and Ioannidis, L. (2016). “Automatic classification of phonation modes in singing voice: Towards singing style characterisation and application to ethnomusicological recordings,” in Interspeech, San Francisco, CA (September 8–12, 2016) (International Speech Communication Association), Vol. 2016, pp. 150–154.

Stoller, D., and Dixon, S. (2016). “Analysis and classification of phonation modes in singing,” in The 17th International Society for Music Information Retrieval Conference (ISMIR), New York City, NY (August 7–11, 2016).

Sundberg, J. (1987). The Science of Singing Voice (Illinois University Press, Champaign, IL).

Sundberg, J. (1995). “Vocal fold vibration patterns and modes of phonation,” Folia Phoniatr. Logop. 47(4), 218–228.

Sundberg, J. (1999). “The perception of singing,” in The Psychology of Music, edited by D. Deutsch (Elsevier, Amsterdam, the Netherlands), pp. 171–214.

Wang, Y., Wei, W., Gu, X., Guan, X., and Wang, Y. (2023). “Disentangled adversarial domain adaptation for phonation mode detection in singing and speech,” IEEE/ACM Trans. Audio. Speech. Lang. Process. 31, 3746–3759.