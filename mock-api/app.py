from fastapi import FastAPI
import json
from pathlib import Path

app = FastAPI(title="Legacy CBSA Mock API")

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

def load_json(filename):
    with open(DATA_DIR / filename, "r") as f:
        return json.load(f)

@app.get("/api/persons")
def get_persons(snapshot: str = "day1"):
    if snapshot == "day30":
        return load_json("persons_day30.json")
    return load_json("persons_day1.json")

@app.get("/api/officers")
def get_officers(snapshot: str = "day1"):
    if snapshot == "day30":
        return load_json("officers_day30.json")
    return load_json("officers_day1.json")

@app.get("/api/cases")
def get_cases():
    return load_json("cases.json")
