import streamlit as st
import pandas as pd
import plotly.express as px
from hci.config import REGIONS
from hci.stations import STATION_TARGETS, DATA_SOURCES
from hci.station_ingest import empty_station_template, validate_station_csv
from hci.weather import fetch_region_weather
from hci.agents.coordinator import build_daily_brief

st.set_page_config(page_title="HCI 2027 | WickyGenius", page_icon="🏔️", layout="wide")
st.markdown("""
<style>
.stApp {background: #071426; color: #eef5ff;}
[data-testid="stMetric"] {background:#10243d; border:1px solid #25486b; padding:14px; border-radius:12px;}
div[data-testid="stDataFrame"] {border:1px solid #25486b; border-radius:10px;}
</style>
""", unsafe_allow_html=True)

st.title("🏔️ Himalayan Climate Intelligence 2027")
st.caption("WickyGenius AI Technologies | Regional climate monitoring and research")
st.info("Data policy: live weather is retrieved from Open-Meteo when available. This dashboard is a research aid, not an official warning service.")

with st.sidebar:
    st.header("Monitoring controls")
    selected = st.multiselect("Regions", list(REGIONS.keys()), default=list(REGIONS.keys()))
    refresh = st.button("Refresh live weather", type="primary")
    st.caption("Weather provider: Open-Meteo. Satellite, river and incident feeds are planned modules, not yet live.")

with st.expander("AWS & weather-station discovery | Phase 1", expanded=True):
    st.markdown(
        "We are building an inventory of existing stations before connecting observations. "
        "**Candidate locations are not confirmed AWS installations.**"
    )
    target_df = pd.DataFrame(STATION_TARGETS)
    st.dataframe(target_df, use_container_width=True, hide_index=True)
    st.download_button(
        "Download station discovery register (CSV)",
        target_df.to_csv(index=False).encode("utf-8"),
        file_name="hci_station_discovery_register.csv",
        mime="text/csv",
    )
    st.markdown("**Data portals to investigate**")
    for source in DATA_SOURCES:
        st.markdown(f"- [{source['name']}]({source['url']}) · {source['coverage']} · {source['access']}")
    st.caption(
        "Verification required before a record is labelled an AWS: station ID, operator, "
        "coordinates/elevation, sensor inventory, latest observation timestamp, data source, "
        "and update frequency. Forecast/model values remain labelled separately."
    )

with st.expander("Existing station data + future WickyGenius AWS | Phase 2", expanded=True):
    st.markdown(
        "We will connect existing station networks first. The future owned-station pathway is documented, "
        "but no equipment is being purchased now."
    )
    template = empty_station_template()
    st.download_button(
        "Download station observation CSV template",
        template.to_csv(index=False).encode("utf-8"),
        file_name="hci_aws_observation_template.csv",
        mime="text/csv",
    )
    uploaded_station_csv = st.file_uploader(
        "Upload an authorized station-observation CSV",
        type=["csv"],
        help="Use only data with a known station ID, source and timestamp. Forecast/model data must not be uploaded as station observations.",
    )
    if uploaded_station_csv is not None:
        try:
            station_df, validation_errors = validate_station_csv(uploaded_station_csv)
            if validation_errors:
                for validation_error in validation_errors:
                    st.error(validation_error)
            elif station_df is not None:
                st.success(f"Validated {len(station_df)} station records. Source provenance still needs human verification.")
                st.dataframe(station_df, use_container_width=True, hide_index=True)
                st.download_button(
                    "Download validated station data",
                    station_df.to_csv(index=False).encode("utf-8"),
                    file_name="hci_validated_station_observations.csv",
                    mime="text/csv",
                )
        except Exception as exc:
            st.error(f"Could not read this CSV: {exc}")
    st.caption("Future owned AWS: prototype design only. No station has been installed or connected.")

@st.cache_data(ttl=900, show_spinner=False)
def load_weather(names):
    return fetch_region_weather(names)

if not selected:
    st.warning("Select at least one region.")
    st.stop()

with st.spinner("Retrieving regional weather observations..."):
    weather_df, errors = load_weather(tuple(selected))

if refresh:
    load_weather.clear()
    st.rerun()

if not weather_df.empty:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Locations reporting", len(weather_df))
    c2.metric("Mean temperature", f"{weather_df['temperature_c'].mean():.1f} °C")
    c3.metric("Mean relative humidity", f"{weather_df['humidity_pct'].mean():.0f}%")
    c4.metric("Locations with snowfall", int((weather_df["snowfall_mm"] > 0).sum()))

    left, right = st.columns([1.25, 1])
    with left:
        st.subheader("Regional monitoring map")
        map_function = getattr(px, "scatter_map", None) or getattr(px, "scatter_mapbox", None)
        if map_function is None:
            st.error("Your Plotly installation is too old for the map component. Run: pip install --upgrade plotly")
            st.stop()
        fig = map_function(
            weather_df, lat="latitude", lon="longitude", hover_name="location",
            hover_data={"temperature_c":":.1f", "precipitation_mm":":.1f",
                        "snowfall_mm":":.1f", "wind_kmh":":.1f",
                        "latitude":False, "longitude":False},
            color="temperature_c", size="precipitation_mm",
            color_continuous_scale="RdYlBu_r", zoom=4, height=480,
            map_style="open-street-map"
        )
        fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0}, paper_bgcolor="#071426",
                          font_color="#eef5ff")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.subheader("Current conditions by location")
        show = weather_df[["location","temperature_c","precipitation_mm","snowfall_mm","wind_kmh"]].copy()
        show.columns = ["Location","Temp °C","Precip. mm","Snowfall mm","Wind km/h"]
        st.dataframe(show, use_container_width=True, hide_index=True, height=450)

    st.subheader("Weather indicators")
    chart = weather_df.melt(id_vars="location", value_vars=["precipitation_mm","snowfall_mm"],
                            var_name="indicator", value_name="millimetres")
    fig2 = px.bar(chart, x="location", y="millimetres", color="indicator",
                  barmode="group", title="Current reported precipitation indicators")
    fig2.update_layout(paper_bgcolor="#071426", plot_bgcolor="#071426", font_color="#eef5ff")
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.warning("No live weather records were returned. Check your internet connection and try again.")

if errors:
    with st.expander(f"Provider messages ({len(errors)})"):
        for message in errors:
            st.write("• " + message)

st.divider()
st.header("Daily AI research briefing")
if st.button("Generate regional briefing"):
    brief = build_daily_brief(weather_df, errors)
    st.markdown(brief)
    st.download_button("Download briefing (.md)", brief, file_name="hci_daily_brief.md")

st.caption("HCI 2027 MVP v0.1.1 | Weather observations are provider data, not official hazard warnings. Validate critical decisions with PMD, IMD and local authorities.")
