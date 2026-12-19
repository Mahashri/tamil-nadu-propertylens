from fastapi import APIRouter
import pandas as pd
from app.services.csv_service import read_df

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])

@router.get("/summary")
def summary():
    df = read_df()
    prices = pd.to_numeric(df.price_inr, errors="coerce")
    areas = pd.to_numeric(df.builtup_area_sqft, errors="coerce")
    verified = df.verification_status.astype(str).str.casefold().isin(["verified", "verified_listing"])
    return {"total": int(len(df)), "verified": int(verified.sum()), "pending": int((~verified).sum()),
            "cities": int(df.city.nunique()), "localities": int(df.locality.nunique()),
            "median_asking_price_inr": float(prices.median()) if prices.notna().any() else None,
            "median_price_per_sqft": float((prices / areas).replace([float("inf"), -float("inf")], pd.NA).median()) if (prices.notna() & areas.gt(0)).any() else None}

@router.get("/localities")
def localities():
    df = read_df()
    if df.empty: return []
    df["price_inr"] = pd.to_numeric(df.price_inr, errors="coerce")
    df["builtup_area_sqft"] = pd.to_numeric(df.builtup_area_sqft, errors="coerce")
    df["ppsf"] = df.price_inr / df.builtup_area_sqft
    grouped = df.groupby(["city", "locality"], dropna=False).agg(listings=("record_id","count"), median_asking_price_inr=("price_inr","median"), median_price_per_sqft=("ppsf","median")).reset_index()
    return grouped.where(pd.notna(grouped), None).to_dict(orient="records")

@router.get("/distribution")
def distribution():
    df = read_df()
    return {"by_city": df.groupby("city").size().reset_index(name="count").to_dict(orient="records"),
            "by_type": df.groupby("property_type").size().reset_index(name="count").to_dict(orient="records")}
