# Gonzalo Díaz Amor
### Data Scientist & AI Engineer

Hi! I'm Gonzalo, a Data Scientist and AI Engineer with a background in statistics. I focus on evaluating LLMs rigorously: LLM-as-a-Judge, statistical validation and post-training studies that report what actually held up. I also build end-to-end machine learning systems, from RAG and agentic pipelines to classical ML and explainable AI. Below is a selection of my personal and academic projects.

📄 [CV](https://github.com/gondiam/cv/raw/main/output/CV_Gonzalo_DiazAmor_EN.pdf) · 💼 [LinkedIn](https://www.linkedin.com/in/gdiazamor/) · 🐙 [GitHub](https://github.com/gondiam) · ✉️ [Email](mailto:gdiazamor.ds@gmail.com)

## Featured Projects

# [llm-judge-stats: Can This LLM Judge Be Trusted?](https://github.com/gondiam/llm-judge-stats)
Open-source Python package with the statistics to check whether an LLM judge can be trusted.

**On MT-Bench, GPT-4 agrees with people about as well as people agree with each other. Lay the same labels out differently and the score drops by a quarter.**

![Kappa with 95% CIs: human vs human 0.50, GPT-4 vs humans 0.51, same data in another label order 0.38](/images/judge_kappa.png)

* Cohen's/Fleiss' kappa, ICC, F1/MCC with bootstrap CIs, sample-size planning and position-bias shuffling, with tests validated against published values
* Applied to the public MT-Bench human judgments (1,814 items): GPT-4 vs. human-majority kappa = 0.51 (95% CI 0.47-0.54), on par with the human-human kappa of 0.50
* The same data gives kappa = 0.38 under a different label order, so two kappas are comparable only with the same layout
* 15.8% of verdicts were position-inconsistent

# [sft-dpo-eval: Did Each Training Stage Beat the Noise?](https://github.com/gondiam/sft-dpo-eval)
A preregistered post-training study: the analysis was committed before any training run.

**SFT was worth it (+33 points). DPO was not (−1 point), and the general-knowledge score (MMLU) fell 7 points along the way.**

![Accuracy by stage: PubMedQA 38.6%, 71.7%, 70.7%; MMLU 64.2%, 57.2%, 56.6%](/images/sft_dpo_accuracy.png)

* Fine-tuned Qwen3-1.7B with SFT and then DPO (LoRA, TRL) on PubMedQA across 3 seeds, on a free Kaggle T4
* Paired comparisons with 95% CIs and Holm correction, using llm-judge-stats
* Result: SFT raised accuracy from 38.6% to 71.7% (+33.1 points, 95% CI 27.4-38.9). DPO added no improvement (-1.0 point) and is reported as a null result
* What got worse: about 7 points of MMLU, mostly from repetition loops rather than lost knowledge (exploratory reading)

# [right-sizing-noninferiority: Can You Switch to the Cheaper Model?](https://github.com/gondiam/right-sizing-noninferiority)
A preregistered non-inferiority study, run like a clinical trial (ICH E9/E10): the margins were committed before the test run, and the cheaper model had to prove it loses less than that.

**No. The 4B model lost 9 points to the 8B, and neither 4-bit quantization nor a confidence cascade could be shown to lose less than 2 points.**

![Forest plot of accuracy differences with 95% CIs against their non-inferiority margins](/images/right_sizing_forest.png)

* Qwen3 1.7B, 4B and 8B on 1,273 MedQA items, scored once on a free Kaggle T4, with a Holm-adjusted paired analysis using llm-judge-stats
* Result: no cheaper option was shown non-inferior. The 4B lost 9.2 points to the 8B (95% CI -12.0 to -6.4), beyond the 4-point margin
* 4-bit quantization (-3.3 points) and a confidence cascade (-2.4 points) were both measurably worse; whether they lose more than 2 points is left open
* A 1.7B sensitivity control came out 23.4 points lower, so the setup can tell models apart
* Exploratory: on this GPU, the 4B in 4-bit took twice as long as in fp16; it only saved memory

# [bayesian-judge-calibration: How Far Do 20 Human Labels Go?](https://github.com/gondiam/bayesian-judge-calibration)
A proof of concept, not a preregistered study, on the public MT-Bench human judgments. No LLM calls: it runs on a laptop CPU in about two minutes.

**Further than on their own. Combined with the judge's labels, 20 human labels gave about 40% less error.**

![RMSE with 20 human labels: humans only 0.110, Rogan-Gladen 0.120, Bayes 0.067](/images/bayes_rmse.png)

* With 20 human labels, a Bayesian model of judge and human labels estimated a rate with RMSE 0.067, against 0.110 using the human labels alone and 0.120 for the Rogan-Gladen correction with a bootstrap (1,000 random calibration samples)
* With a weak judge, the Rogan-Gladen correction gave no answer in 25.6% of 20-label samples. Most of the Bayesian gain comes from also using the human labels directly, not from the prior
* A hierarchical Dawid-Skene model (PyMC) over 65 human raters and GPT-4 pools information across raters, with a simulated-recovery check

## Earlier Projects

# [RAG vs. Open Knowledge Format (OKF) vs. Both Combined](https://github.com/gondiam/rag-vs-okf)
Inspired by [a benchmark video by Joaquín Ruiz](https://github.com/JoaquinRuiz/rag-vs-okf) — this is my own build, not a reproduction: original synthetic company corpus, original eval questions, original code.

* Built three pipelines over the same 14-document synthetic knowledge base: classic RAG (chunking + `nomic-embed-text` embeddings + ChromaDB), an OKF agent that navigates a bundle of curated Markdown concepts instead of retrieving chunks, and a hybrid of both
* Everything runs locally via Ollama (`ornith:9b` generation), no external API calls
* Designed the corpus with deliberate traps: two unit-conversion gotchas (EUR/month/seat → annualized USD; TB → pooled GB) and one metric that doesn't exist anywhere in the corpus, to test for hallucination
* Result on 6 eval questions: **RAG 5/6, OKF 4/6, RAG+OKF 6/6** — including a case where OKF hallucinated a number reasoning beyond its curated content, and a case where only the hybrid setup caught a contradiction between two source documents. Full breakdown, including *where and why* each approach failed, in [`results/RESULTS.md`](https://github.com/gondiam/rag-vs-okf/blob/main/results/RESULTS.md)

## Older and Academic Projects

* [Churn Customers Prediction](https://github.com/gondiam/Churn_prediction), XGBoost on an imbalanced dataset with resampling, feature engineering and grid search
* [Breast Cancer Detection using Random Forest](https://github.com/gondiam/gondiam/blob/main/GDA_Explainable_AI_Graded_Hands_on_Exercise.ipynb), a random forest explained with SHAP
* [Personal Key Indicators of Heart Disease](https://github.com/gondiam/gondiam/blob/main/Heart_Disease.ipynb), an exploratory analysis of risk factors on a public Kaggle dataset
* [ICU Transfers 2019-2021](https://github.com/gondiam/visualization_timeseries), an interactive time-series dashboard (highcharter) comparing more than 20 hospital bases in a region of Spain
* [DPhi Bootcamp — Gender Determination by Morphometry of Eyes](https://github.com/gondiam/gondiam/blob/main/bootcampdphi_def_GDA.py), a TensorFlow/Keras image classifier with 92.45% accuracy, 37th of 91 in the competition
* [Ethereum Price Forecasting with an LSTM Neural Network](https://github.com/gondiam/gondiam/blob/main/LSTM_loockback_1.ipynb), a sequence-modeling exercise with RMSE 0.1 on the held-out period

**Thank you for the visit :)**
