from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
PROJECT_DIR = BACKEND_DIR.parent
DATA_FILE = PROJECT_DIR / "data" / "raw" / "tamilnadu_properties.csv"
BACKUP_DIR = PROJECT_DIR / "data" / "backups"
MODEL_FILE = PROJECT_DIR / "models" / "tamilnadu" / "property_price_model.joblib"
