from pathlib import Path
from datetime import datetime, timezone
from hci.config import REGIONS
from hci.weather import fetch_region_weather
from hci.agents.coordinator import build_daily_brief

def main():
    df, errors = fetch_region_weather(list(REGIONS.keys()))
    report = build_daily_brief(df, errors)
    Path("reports").mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M")
    path = Path("reports") / f"hci_brief_{stamp}_UTC.md"
    path.write_text(report, encoding="utf-8")
    print(f"Saved: {path.resolve()}")

if __name__ == "__main__":
    main()
