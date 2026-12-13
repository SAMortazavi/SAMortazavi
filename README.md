<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (max-width: 560px)" srcset="./assets/profile/intro-small-still.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/intro-still.svg">
    <source media="(max-width: 560px)" srcset="./assets/profile/intro-small.svg">
    <img width="100%" src="./assets/profile/intro.svg" alt="Hi, I’m Abolfazl! I work on AI, EEG and speech processing.">
  </picture>
</p>

<p align="center">
  <a href="https://samortazavi.github.io/">Website</a> ·
  <a href="https://www.linkedin.com/in/SAMortazavi">LinkedIn</a> ·
  <a href="mailto:Seyyed79Abolfazl@gmail.com">Email</a> ·
  <a href="https://samortazavi.github.io/Resumes/Seyed_Abolfazl_Mortazavi_Academic_CV.pdf">Academic CV</a> ·
  <a href="https://samortazavi.github.io/Resumes/Seyed_Abolfazl_Mortazavi_Resume.pdf">Résumé</a>
</p>

I’m **Seyed Abolfazl Mortazavi**, an AI researcher and ML engineer in Tehran. My main interests are **neural decoding, EEG–fMRI and speech recognition**.

🧠 At **Sharif**, I trained models to tell where someone was looking from EEG signals. I also study human memory using fMRI in the Ghazizadeh Lab.

🎙️ On **Shatel’s speech team**, I build Persian and English speech systems. My call analysis pipeline processes **1,000+ calls a day**.

🏆 I took **first place** in the **iAAA 2026 Speaker Identification Challenge** among more than 200 teams.

## Tools I use

<p>
  <picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/tools-1-still.svg"><img src="./assets/profile/tools-1.svg" width="300" alt="Python, PyTorch, MATLAB, TensorFlow, scikit-learn"></picture>
  <picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/tools-2-still.svg"><img src="./assets/profile/tools-2.svg" width="300" alt="OpenCV, FastAPI, Docker, Git, Linux"></picture>
</p>

For brain recordings I use **MNE-Python** and **AFNI**. For model training and deployment I also work with **PyTorch Lightning**, **Hugging Face Transformers** and **MLflow**.

## Repositories

<p><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/eeg-still.svg"><img src="./assets/profile/eeg.svg" width="23" height="23" alt=""></picture> &nbsp;<b><a href="https://github.com/SAMortazavi/EEG-Signal-Processing">EEG signal processing</a></b> · Artifact removal, spatial filtering and brain source localization in MATLAB.</p>

<p><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/speech-still.svg"><img src="./assets/profile/speech.svg" width="23" height="23" alt=""></picture> &nbsp;<b><a href="https://github.com/SAMortazavi/Speech-Enhancement-Algorithm">Speech enhancement</a></b> · Spectral subtraction and wavelet denoising in MATLAB.</p>

<p><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/vit-still.svg"><img src="./assets/profile/vit.svg" width="23" height="23" alt=""></picture> &nbsp;<b><a href="https://github.com/SAMortazavi/Simple-VIT">Vision Transformer</a></b> · Patch embeddings and self-attention in PyTorch, tested on CIFAR-10.</p>

<p><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/vision-still.svg"><img src="./assets/profile/vision.svg" width="23" height="23" alt=""></picture> &nbsp;<b><a href="https://github.com/SAMortazavi/Computational-Intelligence">Image classification</a></b> · Transfer learning and pruning. My classifier achieved <b>98.37% accuracy</b> on the project dataset.</p>

<details>
<summary><b>More projects in signal processing, vision and NLP</b></summary>

- [Modulation recognition](https://github.com/SAMortazavi/Modulation-Recognition) — multiscale and shallow CNNs for radio signals.
- [Medical image analysis](https://github.com/SAMortazavi/Medical-Image-Analysis-and-Processing) — image denoising and quality assessment.
- [Neuromatch NLP](https://github.com/SAMortazavi/Neuromatch-NLP) — classifying news articles to detect misinformation.
- [EMG classification](https://github.com/SAMortazavi/EMG_Classification_Project) — learning from muscle activity.
- [Recurrent models for NASA B0005](https://github.com/SAMortazavi/RNN-for-NASA-B0005) — battery time series.
- [Digital image processing](https://github.com/SAMortazavi/Digital-Image-Processing) and [DSP projects](https://github.com/SAMortazavi/DSP-Final-Projects).

[Browse all public repositories →](https://github.com/SAMortazavi?tab=repositories)

</details>

## Research and engineering

<details>
<summary><b>EEG, brain–computer interfaces and simultaneous EEG–fMRI</b></summary>

For my master’s thesis, *Eye Tracking Using EEG Signals During Simultaneous Functional Magnetic Resonance Imaging*, I programmed visual tasks and worked with an EyeLink 1000 Plus. In the scanner, I reduced gradient and cardiac artifacts while preserving signals related to eye movements.

I trained a classifier for each of **20 participants** recorded outside the scanner. I compared temporal and spectral features using SVMs, nearest neighbors, random forests and XGBoost.

| Viewing task | Best mean accuracy |
| --- | ---: |
| Passive viewing | 99% |
| Three gaze directions | 94% |
| Five gaze directions | ≈86% |

Each test used held-out trials from the same participant. Generalization to new people or sessions remains an open question.

The preliminary in-scanner analysis involved **one participant** and reached 85% for three directions and 100% for passive viewing. After my defense, I expanded the in-scanner cohort to **five participants**.

My undergraduate research examined whether steady-state visual evoked potentials (SSVEPs) varied with age and stimulation frequency. Most differences between age groups were statistically insignificant.

</details>

<details>
<summary><b>Speech recognition at Shatel and model evaluation</b></summary>

I processed hundreds of thousands of hours of speech and millions of transcripts. About **50,000 hours** of audio went into model training. I built the APIs behind a workflow that transcribes and summarizes calls, detects speech overlap and silence, and flags keywords for quality review.

| Speech recognition evaluation | Word error rate |
| --- | ---: |
| Persian speech | 2.97% |
| Noisy call-center audio | 8.02% |
| Persian in bilingual evaluation | 4.02% |
| English on LibriSpeech test-clean | 1.96% |

- **Emotion recognition** reached 87% macro-F1 across six classes. Speakers could appear in both training and evaluation.
- **Speech watermarking** used a 16-bit payload. The bit error rate was zero on clean audio and averaged below 1% across the tested perturbations.
- **End-of-turn detection** combined the transcript with voice activity to identify when a caller had finished speaking.
- **Multilingual OCR** reached over 97% F1 for locating text regions in Persian, Arabic and English documents.

Some of my work involves private recordings and proprietary systems. I can share approved technical notes or demos where confidentiality agreements permit.

</details>

<details>
<summary><b>Education, teaching and mentoring</b></summary>

- **M.Sc. in Electrical Engineering, Bioelectric** · Sharif University of Technology · GPA **19.02/20** · Rank **1/17** · Thesis **20/20**
- **B.Sc. in Biomedical Engineering, Bioelectric** · Amirkabir University of Technology · GPA **19.07/20** · Rank **1/121** · Thesis **20/20**
- **Additional Electrical Engineering coursework, Telecommunications** · Amirkabir University of Technology · GPA **19.38/20** · Rank **1/132**. I earned 130 of 140 credits toward a concurrent second major and did not complete that degree.

I’ve mentored **11 students** in machine learning, neural signal processing and research methods. Eight projects are ongoing with one B.Sc., six M.Sc. and one Ph.D. student. Three completed undergraduate theses earned 20/20, 19/20 and 20/20.

I’ve assisted with Machine Learning and Neural Modeling at Sharif, and Blind Source Separation and Engineering Mathematics at Amirkabir.

</details>

<details>
<summary><b>Publications and manuscripts</b></summary>

- **ZiCall: A Cascaded Persian Spoken Dialogue System for Intelligent Contact Centers**  
  Published at the 17th International Conference on Information and Knowledge Technology (IKT 2026) · IEEE eCF Paper ID 1085.
- **Beyond Silence: Persian End-of-Turn Detection Using Textual and Voice Activity Cues**  
  Under review at ABMIR, Yazd University.

</details>

## GitHub activity

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (max-width: 560px)" srcset="./assets/profile/activity-small-still.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/activity-still.svg">
    <source media="(max-width: 560px)" srcset="./assets/profile/activity-small.svg">
    <img width="100%" src="./assets/profile/activity.svg" alt="GitHub contributions since 2022, active days, public repositories, stars and primary languages. Each row shows weekly activity and its yearly total.">
  </picture>
</p>

<sub>Each row shows weekly contributions and the year’s total. Repository and star counts exclude forks. The language chart counts repositories with a primary language.</sub>

<picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/trace-still.svg"><img src="./assets/profile/trace.svg" width="100%" alt=""></picture>

I’m open to **PhD opportunities**, research collaborations and applied ML roles. I’m based in Iran and open to remote work, contracts and relocation to Europe. [Get in touch](mailto:Seyyed79Abolfazl@gmail.com).
