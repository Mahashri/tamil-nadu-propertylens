from fastapi import APIRouter, HTTPException, Query
from app.schemas import PropertyIn
from app.services.csv_service import read_df, write_df
router = APIRouter(prefix="/api/properties", tags=["Properties"])

@router.get("")
def list_properties(search: str = "", city: str = "", locality: str = "", page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=200)):
    df = read_df()
    for col, val in [("city", city), ("locality", locality)]:
        if val: df = df[df[col].astype(str).str.casefold() == val.casefold()]
    if search:
        mask = df.astype(str).apply(lambda c: c.str.contains(search, case=False, na=False)).any(axis=1)
        df = df[mask]
    total = len(df)
    start = (page - 1) * page_size
    return {"items": df.iloc[start:start+page_size].where(df.notna(), None).to_dict(orient="records"), "total": total, "page": page, "page_size": page_size}

@router.get("/{record_id}")
def get_property(record_id: str):
    df = read_df()
    row = df[df.record_id.astype(str) == record_id]
    if row.empty: raise HTTPException(404, "Property not found")
    return row.iloc[0].where(row.iloc[0].notna(), None).to_dict()

@router.post("", status_code=201)
def create_property(item: PropertyIn):
    df = read_df()
    data = item.model_dump()
    if data["record_id"] in df.record_id.astype(str).values: raise HTTPException(409, "record_id already exists")
    write_df(__import__("pandas").concat([df, __import__("pandas").DataFrame([data])], ignore_index=True))
    return data

@router.put("/{record_id}")
def update_property(record_id: str, item: PropertyIn):
    df = read_df()
    idx = df.index[df.record_id.astype(str) == record_id]
    if len(idx) == 0: raise HTTPException(404, "Property not found")
    data = item.model_dump()
    data["record_id"] = record_id
    for key, value in data.items(): df.loc[idx[0], key] = value
    write_df(df)
    return data

@router.delete("/{record_id}")
def delete_property(record_id: str):
    df = read_df()
    updated = df[df.record_id.astype(str) != record_id]
    if len(updated) == len(df): raise HTTPException(404, "Property not found")
    write_df(updated)
    return {"deleted": record_id}
