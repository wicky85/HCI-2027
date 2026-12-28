"""CSV ingestion helpers for future verified station observations.

No synthetic readings are generated here. Uploaded data is shown as station
observations only when the submitter labels the source and provides station IDs.
"""
import pandas as pd

REQUIRED_COLUMNS = [
    "station_id", "station_name", "timestamp_utc", "temperature_c",
    "humidity_pct", "wind_speed_kmh", "rainfall_mm", "source_type",
]

TEMPLATE_COLUMNS = REQUIRED_COLUMNS + ["latitude", "longitude", "elevation_m", "operator"]

def empty_station_template():
    return pd.DataFrame(columns=TEMPLATE_COLUMNS)

def validate_station_csv(uploaded_file):
    df = pd.read_csv(uploaded_file)
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        return None, [f"Missing required columns: {', '.join(missing)}"]

    errors = []
    df["timestamp_utc"] = pd.to_datetime(df["timestamp_utc"], utc=True, errors="coerce")
    if df["timestamp_utc"].isna().any():
        errors.append("Some timestamp_utc values could not be parsed.")
    for column in ["temperature_c", "humidity_pct", "wind_speed_kmh", "rainfall_mm"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")
    if df["temperature_c"].isna().any():
        errors.append("Some temperature_c values are missing or non-numeric.")
    if df["humidity_pct"].dropna().between(0, 100).all() is False:
        errors.append("humidity_pct must be between 0 and 100.")
    if (df["rainfall_mm"].dropna() < 0).any():
        errors.append("rainfall_mm cannot be negative.")
    if df["station_id"].isna().any() or df["station_id"].astype(str).str.strip().eq("").any():
        errors.append("Every record must include a station_id.")
    if not df["source_type"].astype(str).str.lower().isin(["measured_station", "aws", "manual_station"]).all():
        errors.append("source_type must identify measured station data (measured_station, aws, or manual_station). Do not upload forecasts as station observations.")
    return df, errors
