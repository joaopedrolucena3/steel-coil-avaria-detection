# Can one loading photo flag a steel coil with documented damage?

Machine Learning elective · Project 3

During loading, workers take a routine overview of each steel coil (*bobina*). They may take additional close-ups when they document a problem (*avaria*). This project uses one routine overview to predict whether a coil has at least one documented issue.

## Project materials

- [Read the final report (PDF)](output/pdf/steel_coil_avaria_report.pdf) for the context, objective, methods, results and conclusion.
- [Open the executed Jupyter notebook](src/ml_project_3/p3.ipynb) for the complete workflow, validation comparison, final confusion matrix and precision–recall curve. GitHub can display the saved results without the photo archive.
- [Read the presentation narration](presentation/video-script.md) for the spoken walkthrough.
- [Inspect the labeling helper](src/ml_project_3/damaged_coil_ids.py) for the filename matching and binary target definition.

## Experiment and results

The December 2, 2026 snapshot contains 3,491 routine overviews of 3,486 distinct coils. A coil is positive when its ID appears in the damaged-coil folder or has an evidence photo in the general folder. A negative label means no issue was documented in these records. Grouping by coil ID keeps repeated photos together.

| Split before model selection | Distinct coils | Documented positives |
| --- | ---: | ---: |
| Candidate training | 2,869 | 308 |
| MV BBC Naples, validation | 337 | 70 |
| MV BBC Raise, final test | 280 | 19 |

Four MobileNetV2 models tested the effect of training with close-ups, changing brightness and increasing input resolution. On Naples, the 740-pixel overview model (D) detected 10 of 70 documented cases with 26 false alarms. The 192-pixel overview baseline detected six, the close-up model five and the brightness model six at the same false-alarm count.

The selected recipe was refit from ImageNet weights on the original training data and Naples, totaling 3,211 overviews of 3,206 coils. At the cutoff fixed on Naples, the final model raised zero alerts on Raise. It missed all 19 documented cases. Its 93.2% accuracy matched passing every coil. Average precision was 0.071 and ROC AUC was 0.502. The held-out result does not support using this classifier to clear cargo for loading.

## Run the notebook locally

Use Python 3.13 and a Jupyter interface such as VS Code with the Jupyter extension. From the repository root, create the project environment with [uv](https://docs.astral.sh/uv/).

```sh
uv sync --locked
```

To reproduce training, place the authorized private photo archive in these directories, preserving the original filenames.

```text
data/
  BOBINAS/
  BOBINAS-AVARIADAS/
```

Open `src/ml_project_3/p3.ipynb`, select the project's `.venv` as the kernel and run the cells in order. Keras obtains the pretrained ImageNet weights on the first training run. The notebook writes checkpoints and per-coil scores under the local `artifacts/` directory. Later runs verify and reuse the archived final predictions. The published notebook includes the aggregate outputs and figure so the analysis can also be reviewed directly on GitHub.
