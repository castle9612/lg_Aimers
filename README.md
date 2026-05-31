# LG Aimers Sales Conversion

LG Aimers 영업 기회 전환 예측 데이터를 대상으로 전처리, EDA, 머신러닝 분류 모델 실험을 수행한 프로젝트입니다.

## Tech Stack

- Python
- pandas / NumPy
- scikit-learn
- XGBoost / LightGBM
- matplotlib
- Tkinter
- Jupyter Notebook

## Features

- 고객/제품/문의 관련 범주형 변수 인코딩
- XGBoost 기반 전환 여부 분류
- Gradient Boosting 기반 GridSearch 실험
- Tkinter 기반 간단한 컬럼 분포 탐색 도구

## Results / Highlights

- 영업 전환 여부(`is_converted`) 예측을 위해 XGBoost와 Gradient Boosting 모델을 실험했습니다.
- validation split 기반 Accuracy, F1-score, AUROC 출력 흐름을 스크립트에 구성했습니다.
- feature importance 분석 결과를 이미지로 저장해 전환 예측에 영향을 준 변수를 확인할 수 있게 했습니다.
- Tkinter GUI로 주요 컬럼의 값 분포를 빠르게 확인하는 EDA 도구를 제작했습니다.

| Feature importance | EDA GUI |
| --- | --- |
| ![Feature importance](assets/download_result.png) | ![Data explorer GUI](assets/gui_screenshot.png) |

## Project Structure

```text
.
├── assets/
│   ├── download_result.png
│   └── gui_screenshot.png
├── notebooks/
│   ├── data_exploration.ipynb
│   └── submission_experiment.ipynb
├── src/
│   ├── data_explorer_gui.py
│   ├── train_gradient_boosting.py
│   └── train_xgboost.py
├── requirements.txt
└── README.md
```

## Private Data

대회 데이터와 제출 파일은 포함하지 않습니다. 로컬 실행 시 아래 위치에 배치합니다.

```text
data/
├── train.csv
└── submission.csv
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

Run the XGBoost experiment:

```bash
python src/train_xgboost.py
```

Run the Gradient Boosting grid search:

```bash
python src/train_gradient_boosting.py
```

Open the local data explorer:

```bash
python src/data_explorer_gui.py
```

Generated submission files are written to `outputs/`.

## Notes

- `data/`, `outputs/`, generated submissions, and model artifacts are ignored by Git.
- The notebooks are retained as experiment logs and may require the same private CSV files.

## Lessons / Improvements

- 범주형 변수가 많은 영업 데이터에서는 인코딩 방식과 validation metric 관리가 모델 성능에 큰 영향을 줍니다.
- GUI를 만들어 컬럼 분포를 빠르게 확인하면서 EDA 반복 시간을 줄였습니다.
- 개선점으로는 pipeline 기반 전처리, cross-validation 결과 저장, feature importance 자동 이미지 저장을 추가할 수 있습니다.
