# QalaRent MVP

**Smart Housing. Accessible City.**

QalaRent is an early educational prototype for exploring rental housing estimates,
housing affordability, and apartment comparisons in Astana.

## Important data notice

The included apartment records are fictional demonstration data. The rental estimator
uses a transparent, manually specified illustrative formula. It is not trained on
verified market data and must not be used for real rental or financial decisions.

## Requirements

- Python 3.10 or newer
- Visual Studio Code (recommended)

## Setup

### 1. Open the project folder

Open the `QalaRent` folder in Visual Studio Code.

### 2. Create a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

If PowerShell blocks activation, you can use Command Prompt:

```bat
.venv\\Scripts\\activate.bat
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install packages

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

Streamlit will show a local URL in the terminal, usually:

`http://localhost:8501`

Open that address in your browser.

## Project structure

```text
QalaRent/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── sample_apartments.csv
├── pages/
│   ├── 1_Rental_Estimator.py
│   ├── 2_Housing_Affordability.py
│   ├── 3_Apartment_Comparison.py
│   └── 4_Data_Notes.py
└── utils/
    ├── __init__.py
    └── estimator.py
```

## Suggested next development steps

1. Replace fictional data only with data whose use is permitted.
2. Add data validation and duplicate detection.
3. Build a real infrastructure dataset with reliable coordinates.
4. Conduct exploratory data analysis.
5. Train and validate a machine-learning model.
6. Add an interactive map and explainable recommendations.
7. Add privacy, security, and accessibility reviews before public launch.
