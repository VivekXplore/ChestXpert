# ChestXpert Studio: v1 roadmap and design

Planned work, 27 December 2026. Nothing here is built yet.

## Goal of version 1

A recruiter can open the repository, run the app, upload a chest X-ray, see five probabilities with Grad-CAM, and read honest evaluation results. You can explain every ML decision in an interview.

| In v1 | Dropped or later |
| --- | --- |
| NIH data with patient-level splits | CheXpert and its uncertain-label study |
| Custom CNN baseline, DenseNet121 | ResNet50 (only if week 2 ends early) |
| Metrics, calibration, thresholds, Grad-CAM | Large hyperparameter sweeps |
| Viewer, predictions, history, model page | Research dashboard, batch and ZIP import |
| Docker Compose, SQLite, tests, CI, demo video | PostgreSQL, DVC, hosted public demo |

These cuts change the original specification. The whole project must cost nothing and finish by 31 January 2027.

## Roadmap

Five weeks from 28 December to 31 January, assuming about 25 hours a week. If you have fewer, cut the baseline tuning and interface polish first, never the evaluation.

*Diagram: Five weeks to a release by 31 January (roadmap · 5 weeks)*

28 Dec–3 Jan · Setup and data · Gate: patient-level splits tested\
4–10 Jan · Training · Baseline and DenseNet121 logged\
11–17 Jan · Evaluation · Gate: model frozen\
18–24 Jan · API and interface · Upload to heatmap works\
25–31 Jan · Release · Docker, README, video, v1.0.0

| Week | Main tasks | Done when |
| --- | --- | --- |
| 28 Dec–3 Jan | Repo, CI, board, data check, exploration, patient splits, data loader | Leakage test passes and one batch overfits |
| 4–10 Jan | Custom CNN, DenseNet121 fine-tuning, class imbalance, Kaggle runs | Both runs have config and validation metrics |
| 11–17 Jan | ROC-AUC, PR-AUC, calibration, thresholds, error analysis, Grad-CAM, final test | Model bundle and model card exist |
| 18–24 Jan | FastAPI, SQLite history, React viewer and results (AI-assisted) | Upload to heatmap works |
| 25–31 Jan | Tests, Docker Compose, README, demo video | Tag v1.0.0 |

## Working like a real team

- **Board:** GitHub Issues and Projects, with columns Backlog, Sprint, In progress, Review, Done. Each issue has acceptance criteria.
- **Roles:** you are the engineer. Claude can act as tech lead when you paste in a plan, diff or error.
- **Flow:** one issue, one short branch, one pull request with tests. CI must pass before merge.
- **Decisions:** write a short decision record in `docs/adr/` for choices such as label policy.
- **Rhythm:** plan on the first day of a sprint; write a five-line review on the last.
- **Definition of done:** reviewed, tested, documented, and you can explain it.

### Sprint 1 backlog

| ID | Task | Acceptance criteria |
| --- | --- | --- |
| CXS-1 | Create repository and package | `uv sync` and `pytest` work |
| CXS-2 | Add linting and CI | A pull request runs Ruff and tests |
| CXS-3 | Write README skeleton | Planned and done features are marked |
| CXS-4 | Open NIH data in Kaggle | Image count matches the CSV; patient IDs present |
| CXS-5 | Make splits | No patient in two splits; official test list kept apart |
| CXS-6 | Build data loader | One batch loads and displays correctly |

## System design

Training and serving share one Python package for preprocessing, models and Grad-CAM. The backend never imports training code.

*Diagram: Train in the cloud, serve a versioned model locally (system design · training and serving)*

Data on Mac · NIH 224 px, about 2.5 GB\
Training on cloud GPU · Kaggle free tier\
Model bundle · Weights, thresholds, metrics\
Shared Python package · Preprocess, model, Grad-CAM\
React frontend · Viewer and results\
FastAPI backend · CPU inference\
SQLite · Predictions and history

| Part | Choice |
| --- | --- |
| Shared ML package | `src/chestxpert`, PyTorch |
| Research | `research/` scripts, YAML configs, MLflow |
| Backend | FastAPI, SQLAlchemy, Alembic, SQLite |
| Frontend | React, TypeScript, Vite, Tailwind, shadcn/ui |
| Delivery | Docker Compose, GitHub Actions; CPU inference |

### API

| Endpoint | Purpose |
| --- | --- |
| `GET /health` | Service check |
| `GET /api/v1/models/active` | Active model and its metrics |
| `POST /api/v1/predictions` | Upload one image and predict |
| `GET /api/v1/predictions` | History |
| `GET /api/v1/predictions/{id}/gradcam?label=` | Heatmap for one finding |
| `GET /api/v1/research/metrics` | Exported evaluation results |

### Database

| Table | Main fields |
| --- | --- |
| `model_versions` | id, name, version, architecture, thresholds, metrics, is\_active |
| `predictions` | id, model\_version\_id, image\_path, created\_at, duration\_ms, review\_status |
| `prediction_scores` | prediction\_id, label, probability, is\_positive |

### Screens

A dark layout: history on the left, image viewer in the centre, probabilities and model details on the right. A visible line says it is not for diagnosis.

*Diagram: Analysis workspace (wireframe, sample bars) (screen layout · analysis workspace)*

ChestXpert Studio\
Analyze History Research Model\
\+ Upload X-ray\
Recent\
X-ray image and heatmap overlay · Zoom, pan, rotate, compare · Brightness · Contrast · Opacity · Reset\
Findings · Atelectasis · Cardiomegaly · Pleural effusion · Edema · Consolidation · Model version · Inference time\
Research prototype. Not for diagnosis.

## Repository structure

One GitHub repository holds all the code. A folder is created only when it gets real files.

```text
chestxpert-studio/
├── .github/
│   ├── workflows/ci.yml      # lint and tests on each pull request
│   └── pull_request_template.md
├── src/chestxpert/           # shared ML code
│   ├── data/                 # preprocessing, dataset, splits
│   ├── models/               # baseline CNN, DenseNet121
│   ├── evaluation/           # metrics, calibration, thresholds
│   ├── explain/              # Grad-CAM
│   └── inference/            # load model bundle, predict
├── research/
│   ├── configs/              # one YAML file per experiment
│   ├── scripts/              # make_splits.py, train.py, evaluate.py
│   └── notebooks/            # exploration and the Kaggle runner
├── backend/
│   ├── app/                  # routes, schemas, services, database
│   └── tests/
├── frontend/                 # React app and its tests
├── tests/                    # tests for src/ and research/
├── infra/                    # Dockerfiles, compose.yaml
├── docs/                     # architecture, dataset, API, decisions
├── data/                     # ignored by Git
├── artifacts/                # model files, ignored by Git
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Tools and where work happens

Code is written on the Mac and saved in GitHub. Kaggle only runs that code on a free GPU.

| Work | Tool | Where |
| --- | --- | --- |
| Writing code | VS Code | Mac |
| Version control, tasks, review, CI | Git, GitHub Issues, Projects, Actions | GitHub |
| Python environment | uv | Mac and CI |
| Code quality and tests | Ruff, pytest | Mac and CI |
| Exploration and training | Kaggle notebook running repository code | Kaggle |
| Experiment records | Config and metrics files, imported into MLflow | Kaggle, then Mac |
| Backend | FastAPI, SQLite | Mac |
| Frontend | Node, pnpm, React, Vite | Mac |
| Packaging | Docker Compose | Mac |

## Storage and memory budget

Use NIH ChestX-ray14 resized to 224×224: about **2.5 GB** for all 112,120 images ([resized copy on Kaggle](https://www.kaggle.com/datasets/khanfashee/nih-chest-x-ray-14-224x224-resized)). It has all five findings ("Effusion" is pleural effusion) and patient IDs.

- **Terms:** NIH states that [use is unrestricted](https://huggingface.co/datasets/timm/nih-chest-xray-14), with a link to its [download site](https://nihcc.app.box.com/v/ChestXray-NIHCC), an acknowledgement and a citation.
- **Test set:** use NIH's official train/validation and test lists, then split validation by patient.
- **Limits:** labels were mined from reports by software, so they are noisy. Some findings are rare.
- **On the Mac:** keep total project files under about 10 GB.

## Cloud GPU plan

Train on [Kaggle Notebooks](https://startupcredits.fyi/blog/free-gpu-credits/), which are free: about 30 GPU-hours a week in sessions of up to 12 hours. Attach the dataset there, so training needs no download to your Mac. Use the Mac for code and tiny runs.

Workflow:

1. Make the code run on 500 images on the Mac.
2. Push to GitHub.
3. In a Kaggle notebook, turn on the GPU and clone a tagged commit.
4. Time one epoch before planning longer runs.
5. Save a checkpoint every epoch and keep the notebook output.
6. Download the best checkpoint, metrics and config.

**Demo without hosting costs:** free accounts can no longer [create Docker Spaces on Hugging Face](https://github.com/Sambit1110/HireLabs-Platform/pull/37). For v1, run the app with Docker Compose and publish a two-minute video with screenshots.

## Risks

| Risk | Response |
| --- | --- |
| Five weeks is tight | Freeze the model on 17 January, even if scores are modest |
| Kaggle quota or session ends | Checkpoint every epoch and resume |
| Noisy, rare labels | Report per finding, with PR-AUC beside ROC-AUC |
| Interface takes too long | Ship viewer, predictions and heatmap before history |

## Resume line, to fill in after release

Built a chest X-ray multi-label classification platform (PyTorch, FastAPI, React, Docker) with patient-level evaluation, calibration and Grad-CAM; test ROC-AUC \[measured value\].
