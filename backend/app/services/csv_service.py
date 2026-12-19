import pandas as pd
from app.config import DATA_FILE, BACKUP_DIR

COLUMNS = ["record_id","city","locality","property_type","builtup_area_sqft","land_area_sqft","bedrooms","bathrooms","property_age_years","floor_number","total_floors","parking_spaces","price_inr","price_basis","listing_date","capture_date","source","source_reference","verification_status","notes"]

def ensure_file():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        pd.DataFrame(columns=COLUMNS).to_csv(DATA_FILE, index=False)

def read_df():
    ensure_file()
    df = pd.read_csv(DATA_FILE)
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = pd.NA
    return df[COLUMNS]

def write_df(df):
    ensure_file()
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    if DATA_FILE.exists():
        from datetime import datetime
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        read_df().to_csv(BACKUP_DIR / f"properties_{stamp}.csv", index=False)
    df.reindex(columns=COLUMNS).to_csv(DATA_FILE, index=False)
