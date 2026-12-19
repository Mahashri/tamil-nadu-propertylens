# Tamil Nadu PropertyLens

A full-stack real-estate analytics and experimental property asking-price estimation application focused on selected localities in Chennai, Tiruchirappalli (Trichy) and Thuraiyur, Tamil Nadu.

> **Research/demo project:** Listing asking prices are not verified transaction prices. Some Thuraiyur entries are illustrative synthetic records. The small, mixed-quality dataset is not suitable for formal valuation, lending, investment or purchase decisions.

## Features
- Overview dashboard for the property dataset
- Property listing management with search and filters
- CSV import, export and backup workflow
- Data-quality checks for incomplete or questionable records
- Market analytics and locality/property-type visualizations
- Experimental price estimator using a Scikit-learn Random Forest pipeline
- FastAPI REST backend with Swagger documentation
- React + Vite frontend

## Technology stack

| Layer | Technologies |
|---|---|
| Frontend | React, Vite, Recharts |
| Backend | Python, FastAPI, Pydantic |
| Data processing | Pandas, NumPy |
| Machine learning | Scikit-learn, RandomForestRegressor |
| Preprocessing | SimpleImputer, OneHotEncoder, ColumnTransformer, Pipeline |
| Model persistence | Joblib |
| Storage | CSV files |

## Project structure

```text
backend/
  app/routers/       # Property, analytics, quality, import/export, prediction APIs
  app/services/      # CSV data access and backup logic
  ml/train.py        # Model training pipeline
  requirements.txt
frontend/src/         # React application, API client and styles
data/raw/             # Property dataset
data/DATA_DICTIONARY.md
models/tamilnadu/     # Trained model and metadata
START_WINDOWS.bat
```

## Run locally on Windows

### Prerequisites
- Python 3.10+
- Node.js 20+ (npm included)

### Start
1. Clone or download this repository.
2. Open the project folder.
3. Double-click `START_WINDOWS.bat`.
4. Wait for the backend and frontend terminals to start.
5. Open [http://localhost:5173](http://localhost:5173).

API documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

The startup script installs pinned backend dependencies and prepares the local model. Do not copy a virtual environment from another machine.

### Manual setup

Backend (from `backend`):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m ml.train
uvicorn app.main:app --reload
```

Frontend (from `frontend`):

```powershell
npm install
npm run dev
```

## Machine-learning approach

The estimator is a supervised regression pipeline using `RandomForestRegressor`. Available features include city, locality, property type, built-up area, land area, bedrooms, bathrooms, property age, floor details and parking spaces.

Preprocessing includes median imputation for numerical values, most-frequent imputation for categorical values, one-hot encoding and a Random Forest regressor. The fitted pipeline is persisted using Joblib and loaded by the FastAPI prediction endpoint.

### Model limitations
- The dataset is small and includes unverified listing candidates.
- Asking prices are not completed transaction prices.
- Some demonstration records are synthetic and must not be presented as real market evidence.
- A statistically reliable holdout/cross-validation evaluation has not yet been established.
- Predictions are experimental estimates, not appraisals or financial advice.

Collect and verify a substantially larger, representative dataset before using this model for real-world decisions.

## Data provenance and responsible use

Retain source, capture date, price basis and verification status for each record. Respect source-site terms and access restrictions. Do not infer missing values as facts or present synthetic rows as actual listings.

See [data/DATA_DICTIONARY.md](data/DATA_DICTIONARY.md) for field definitions.

## API overview

The backend provides health checks, property CRUD, market analytics, data-quality reporting, CSV import/export, model status and prediction endpoints. Use Swagger UI at `/docs` to inspect exact routes and request schemas.

## Development notes

CSV storage keeps this prototype simple and portable, but is not designed for high-concurrency production workloads. A production deployment should consider a relational database, authentication/authorization, audit logging, data provenance controls, monitoring and automated model evaluation.

## License

No license has been added. All rights remain with their respective authors until a license is explicitly selected.
