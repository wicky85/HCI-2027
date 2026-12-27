def summarize_weather(df):
    if df is None or df.empty:
        return "Weather agent: no current weather records available."
    coldest = df.loc[df["temperature_c"].idxmin()]
    wettest = df.loc[df["precipitation_mm"].idxmax()]
    snow_locations = df[df["snowfall_mm"] > 0]["location"].tolist()
    return (
        f"Weather agent: {len(df)} locations returned data. "
        f"Coldest reported location: {coldest['location']} ({coldest['temperature_c']} °C). "
        f"Highest current precipitation: {wettest['location']} ({wettest['precipitation_mm']} mm). "
        f"Locations with reported current snowfall: {', '.join(snow_locations) if snow_locations else 'none'}."
    )
