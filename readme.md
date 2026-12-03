# Synthetic Data Quality and Sampling Analysis

An experimental framework for investigating how sampling strategies influence the statistical fidelity and population representativeness of synthetic data generated using Gaussian Copula models.

## Academic Context

DA213 undergraduate course project, Indian Institute of Technology Guwahati.

**Contributors:** Rup Narayan Jha, Anuj Kumar and Jaypal Malviya.

## Dataset

The experiments use the BRFSS 2015 diabetes health indicators dataset, containing demographic, lifestyle and health-related variables.

| Parameter | Value |
|---|---:|
| Original observations | 253,680 |
| Dataset columns | 22 |
| Training sample size | 2,536 |
| Synthetic observations per experiment | 25,368 |
| Sampling strategies | 7 |
| Repetitions per strategy | 10 |
| Total experiments | 70 |

## Objectives

- Investigate the effect of different sampling strategies on synthetic data generation.
- Compare statistical distributions and relationships between real and synthetic datasets.
- Evaluate synthetic data using statistical and classifier-based metrics.
- Analyze the distinction between training sample fidelity and broader population representativeness.

## Sampling Strategies

| Method | Description |
|---|---|
| Random | Uniform random sampling without replacement |
| Sequential | Index-based sampling using linear or quadratic sequences |
| Cluster-based | Sampling from selected education categories |
| Stratified | Proportional allocation across age categories |
| Boundary | Sampling observations from the extremes of BMI |
| Conditional | Selecting individuals with high blood pressure and high cholesterol |
| Weighted | Inverse-frequency weighting based on heart disease status |

Proportional stratified sampling uses the largest remainder method to obtain the required sample size without replacement.

## Synthetic Data Generation

Each selected training sample is used to fit a Gaussian Copula Synthesizer provided by the Synthetic Data Vault (SDV) library.

The synthesizer learns marginal distributions and statistical dependencies between variables to generate synthetic observations.

## Evaluation Metrics

Synthetic data quality is assessed using:

- SDV overall quality score
- Column shape similarity
- Column pair trends
- Wasserstein distance for BMI distributions
- Mean and variance comparisons
- Correlation matrix residuals
- Logistic regression discriminator ROC-AUC

The discriminator uses standardized features, a stratified train-test split and a logistic regression pipeline.

A higher SDV quality score indicates greater statistical similarity according to the SDV evaluation framework. Lower Wasserstein distance indicates closer BMI distributions. A discriminator AUC near 0.5 indicates difficulty distinguishing real from synthetic observations using the selected classifier.

## Experimental Workflow

1. Load the original dataset.
2. Select a training sample using one of seven sampling strategies.
3. Fit the Gaussian Copula synthesizer.
4. Generate 25,368 synthetic observations.
5. Evaluate statistical similarity and classifier-based discrimination.
6. Repeat across ten sampling seeds.
7. Aggregate experimental results.
8. Compare final-iteration synthetic datasets against the corresponding remaining real population.

## Experimental Results

### Average Results Across Ten Iterations

| Sampling Method | SDV Quality (%) | BMI Wasserstein | Discriminator AUC |
|---|---:|---:|---:|
| Stratified | 91.73 | 1.2646 | 0.7649 |
| Random | 91.03 | 1.4685 | 0.8054 |
| Conditional | 90.86 | 0.6649 | 0.5325 |
| Weighted | 90.70 | 0.9933 | 0.5912 |
| Sequential | 90.09 | 1.2726 | 0.7982 |
| Cluster | 88.35 | 1.0888 | 0.6888 |
| Boundary | 88.19 | 10.3392 | 0.5843 |

Stratified sampling achieved the highest mean SDV quality score, while conditional sampling achieved the lowest mean BMI Wasserstein distance and discriminator AUC closest to 0.5.

However, no sampling strategy consistently dominated all evaluation metrics.

### Population Representativeness Analysis

An additional experiment evaluates the synthetic datasets from the final iteration against real observations remaining after excluding their corresponding training samples.

| Method | Sample AUC | Population AUC | Sample Wasserstein | Population Wasserstein |
|---|---:|---:|---:|---:|
| Random | 0.8851 | 0.8873 | 2.8845 | 2.7828 |
| Sequential | 0.8679 | 0.8595 | 0.7709 | 0.7620 |
| Cluster | 0.9474 | 0.9520 | 0.4235 | 0.9498 |
| Stratified | 0.8129 | 0.7868 | 3.7614 | 3.5610 |
| Boundary | 0.5869 | 0.8068 | 10.8379 | 28.6148 |
| Conditional | 0.5752 | 0.9013 | 0.5887 | 1.8430 |
| Weighted | 0.5697 | 0.7915 | 0.6538 | 0.9282 |

![Sample Fidelity vs Population Representativeness](outputs/presentation_figures/population_comparison.png)

Conditional sampling exhibited the largest increase in discriminator AUC, from 0.5752 against its training sample to 0.9013 against the remaining real population.

Boundary and weighted sampling also exhibited substantial increases in discriminator AUC.

These observations illustrate that synthetic data resembling a biased training sample does not necessarily represent the broader population.

### Example Evaluation Dashboard

![Random Sampling Evaluation](outputs/presentation_figures/dash_random.png)

## Repository Structure

```text
.
├── data/
│   └── raw/
├── notebooks/
│   └── 01_sampling_evaluation.ipynb
├── src/
│   ├── sampling_methods.py
│   ├── synthetic_gen.py
│   └── quality_metrics.py
├── outputs/
│   ├── evaluation_reports/
│   ├── presentation_figures/
│   └── synthetic_datasets/
├── requirements.txt
├── .gitignore
└── readme.md
```

## Installation and Usage

The project was tested using Python 3.12.

Clone the repository:

```bash
git clone https://github.com/Kinderjoy25eaten/pythonproject.git
cd pythonproject
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
python -m notebook
```

Open `notebooks/01_sampling_evaluation.ipynb` and execute all cells.

The experiment runs ten iterations by default. For a quick execution test, set `loops = 1`.

Experimental results, generated datasets and visualizations are saved in the `outputs/` directory.

## Limitations

- Gaussian Copula models may not capture every complex nonlinear dependency.
- A discriminator AUC near 0.5 does not establish complete synthetic data quality.
- Wasserstein distance is calculated for BMI rather than every dataset feature.
- Some sampling strategies deliberately introduce population bias.
- Population representativeness is evaluated for the final iteration using method-specific reference populations, rather than a common independent holdout dataset across all experiments.
- Differences between mean quality scores have not been assessed using statistical significance tests.
- Results may vary with sampling seeds, synthesis randomness and library versions.
- The framework evaluates statistical fidelity rather than clinical utility or privacy guarantees.

## Conclusion

The experiments demonstrate that sampling strategy influences synthetic data quality and that different evaluation metrics capture different aspects of statistical similarity.

In particular, evaluating synthetic data exclusively against its training sample can overlook population-level sampling bias. Population representativeness should therefore be considered alongside conventional synthetic data quality metrics.

## Technologies

Python, NumPy, Pandas, SciPy, Scikit-learn, SDV, Matplotlib, Seaborn and Jupyter Notebook.