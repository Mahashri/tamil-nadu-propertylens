from fastapi import APIRouter
import pandas as pd
from app.services.csv_service import read_df
router = APIRouter(prefix="/api/quality", tags=["Data quality"])

@router.get("/report")
def report():
    df = read_df()
    issues = []
    for _, row in df.iterrows():
        rid = str(row.get("record_id", ""))
        missing = [c for c in ["city","locality","property_type","builtup_area_sqft","price_inr","source_reference"] if pd.isna(row.get(c)) or str(row.get(c)).strip() == ""]
        if missing: issues.append({"record_id":rid,"severity":"warning","issue":"Missing fields: "+", ".join(missing)})
        area = pd.to_numeric(pd.Series([row.get("builtup_area_sqft")]),errors="coerce").iloc[0]
        price = pd.to_numeric(pd.Series([row.get("price_inr")]),errors="coerce").iloc[0]
        if pd.notna(area) and area <= 0: issues.append({"record_id":rid,"severity":"error","issue":"Built-up area must be positive"})
        if pd.notna(price) and price <= 0: issues.append({"record_id":rid,"severity":"error","issue":"Price must be positive"})
    return {"total_records":int(len(df)),"issue_count":len(issues),"issues":issues}
