# HCI 2027 AWS integration plan

## Approach
- Use existing government and research station networks first.
- Keep a future path open for a WickyGenius-owned prototype station.
- No hardware purchase is required for the current phase.

## Data-source policy
1. **Verified station observation:** station ID, operator, coordinates, sensor/parameter details, timestamp and source are known.
2. **Historical station archive:** observation provenance is known, but data may be delayed or incomplete.
3. **Model/forecast estimate:** keep explicitly labelled as model or forecast data. Never relabel it as an AWS observation.
4. **Candidate location:** research target only; not evidence that an AWS exists there.

## Initial source investigation
- Pakistan Meteorological Department Climate Data Processing Centre: https://weather.gov.pk/cdpc
- PMD data guidelines: https://weather.gov.pk/cdpc/page/2/guidelines
- India Meteorological Department data supply portal: https://dsp.imdpune.gov.in/
- Meteostat station metadata and inventory: https://meteostat.net/docs/data/weather-stations
- Meteostat open time-series data: https://meteostat.net/docs/data/timeseries
- WMO OSCAR/Surface: https://oscar.wmo.int/

PMD's published data guidelines describe charges and restrictions for some station datasets, including additional negotiation where data is to be redistributed or incorporated into a saleable value-added service. Confirm current terms directly with PMD before using its data in a public or commercial service.

## CSV observation format
The dashboard provides a downloadable CSV template. Required fields:
- station_id, station_name, timestamp_utc
- temperature_c, humidity_pct, wind_speed_kmh, rainfall_mm
- source_type

Optional metadata:
- latitude, longitude, elevation_m, operator

Allowed source_type values: measured_station, aws, manual_station.
Only upload data that you are authorized to use and whose source is known.

## Future owned-station path (not purchased now)
When funding becomes available, prototype a single site using a calibrated temperature/humidity sensor, radiation shield, barometric sensor and tipping-bucket rain gauge, with a data logger, power supply and secure communications. Validate siting, calibration, uptime and data quality before expanding. Wind measurements require suitable exposure and mast height; a low-cost prototype must not be presented as a certified meteorological station.

## Current limitations
- Candidate locations in the app are not verified AWS sites.
- Existing Open-Meteo readings are model-based forecast/API data, not confirmed station telemetry.
- No live PMD/IMD AWS feed has yet been authenticated or integrated.
- Uploaded CSVs are user-supplied and require provenance checks.
