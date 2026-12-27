from datetime import datetime, timezone
from hci.agents.weather_agent import summarize_weather
from hci.agents.satellite_agent import status as satellite_status
from hci.agents.water_agent import status as water_status
from hci.agents.risk_agent import status as risk_status

def build_daily_brief(df, errors=None):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Himalayan Climate Intelligence 2027",
        f"## Daily regional briefing | Generated {now}",
        "",
        "> Research aid only. Not an official forecast, warning or emergency alert.",
        "",
        "## Weather observations",
        summarize_weather(df),
        "",
        "## Specialist agent status",
        satellite_status(),
        water_status(),
        risk_status(),
        "",
        "## Data quality and limitations",
        "- Weather values are returned by the Open-Meteo Forecast API for the configured coordinates.",
        "- Current precipitation and snowfall fields are provider-reported current conditions, not verified station observations.",
        "- A location coordinate represents a point, not an entire valley or district.",
        "- Missing values must not be interpreted as zero.",
        "- No causal climate-change attribution is made from a single weather event.",
        "",
        "## Provider errors",
    ]
    if errors:
        lines.extend([f"- {e}" for e in errors])
    else:
        lines.append("- No provider errors recorded in this run.")
    lines += ["", "## Recommended next checks",
              "- Compare observations with PMD and IMD station bulletins.",
              "- Retrieve satellite snow-cover and snow-water-equivalent products.",
              "- Add dated, source-linked incident records only after verification."]
    return "\n".join(lines)
