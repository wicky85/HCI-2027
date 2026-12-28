"""Candidate locations and source directory for HCI 2027 station discovery.

These are geographic research targets, NOT confirmed AWS installations.
A location becomes a verified station only after its station ID, operator,
coordinates, sensor inventory, and observation feed are checked.
"""

STATION_TARGETS = [
    {"location": "Skardu", "country": "Pakistan", "latitude": 35.2971, "longitude": 75.6333, "priority": "High", "verification_status": "Candidate location only"},
    {"location": "Gilgit", "country": "Pakistan", "latitude": 35.9208, "longitude": 74.3144, "priority": "High", "verification_status": "Candidate location only"},
    {"location": "Hunza", "country": "Pakistan", "latitude": 36.3167, "longitude": 74.6500, "priority": "High", "verification_status": "Candidate location only"},
    {"location": "Muzaffarabad", "country": "Pakistan-administered Kashmir", "latitude": 34.3700, "longitude": 73.4710, "priority": "High", "verification_status": "Candidate location only"},
    {"location": "Srinagar", "country": "Indian-administered Kashmir", "latitude": 34.0837, "longitude": 74.7973, "priority": "High", "verification_status": "Candidate location only"},
    {"location": "Leh", "country": "Ladakh, India", "latitude": 34.1526, "longitude": 77.5771, "priority": "High", "verification_status": "Candidate location only"},
]

DATA_SOURCES = [
    {"name": "Pakistan Meteorological Department", "url": "https://www.pmd.gov.pk/", "coverage": "Pakistan", "access": "Public information; station-level feeds may require a data request"},
    {"name": "PMD Climate Data Processing Centre", "url": "https://weather.gov.pk/cdpc", "coverage": "Pakistan", "access": "Climate data services; some datasets are chargeable"},
    {"name": "India Meteorological Department AWS/ARG data service", "url": "https://dsp.imdpune.gov.in/", "coverage": "India and relevant regional stations", "access": "Registration/data request may be required"},
    {"name": "Meteostat station directory", "url": "https://meteostat.net/docs/data/weather-stations", "coverage": "Global", "access": "Open station metadata; observation availability varies"},
    {"name": "WMO OSCAR/Surface", "url": "https://oscar.wmo.int/", "coverage": "Global", "access": "Station metadata and observing-network information"},
]
