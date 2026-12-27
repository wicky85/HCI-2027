# WickyGenius Himalayan Climate Intelligence 2027

Regional climate monitoring and research dashboard for Pakistan, Pakistan-administered Kashmir, Indian-administered Kashmir, Ladakh and the western Himalayas.

## MVP v0.1.1

- Streamlit dashboard with a regional monitoring map.
- Current weather retrieval from the Open-Meteo forecast API for configured representative points.
- Basic weather summary and daily Markdown briefing.
- Modular satellite, water and risk agent scaffolds with explicit status disclosures.

## Not yet connected

Satellite snow-cover, glacier change, snow-water equivalent, river discharge, and verified incident feeds are not yet integrated. This application does not issue official avalanche, flood, landslide or evacuation warnings.

## Run locally

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Generate a report:

```powershell
python run_report.py
```

## Data quality

- Weather provider: Open-Meteo Forecast API.
- Coordinates are representative points, not area-wide observations.
- Provider current-condition fields are not equivalent to official weather-station observations.
- Missing values must not be interpreted as zero.
- Confirm operational decisions using official PMD, IMD and disaster-management advisories.

## Project structure

```
app.py
run_report.py
requirements.txt
hci/
  config.py
  weather.py
  agents/
    coordinator.py
    weather_agent.py
    satellite_agent.py
    water_agent.py
    risk_agent.py
data/
reports/
```
