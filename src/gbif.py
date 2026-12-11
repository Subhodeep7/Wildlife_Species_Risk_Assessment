import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE = "https://api.gbif.org/v1"

def make_session():
    s = requests.Session()
    retry = Retry(total=4, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
    s.mount("https://", HTTPAdapter(max_retries=retry))
    s.headers.update({"User-Agent": "WildlifeSpeciesRiskAssessment/1.0"})
    return s

def coordinate_occurrence_count(taxon_key, session=None):
    s = session or make_session()
    r = s.get(f"{BASE}/occurrence/search",
              params={"taxonKey": int(taxon_key), "hasCoordinate": "true", "limit": 0},
              timeout=40)
    r.raise_for_status()
    return int(r.json().get("count", 0))
