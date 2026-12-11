from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW = DATA / "raw"
INTERIM = DATA / "interim"
PROCESSED = DATA / "processed"
OUTPUTS = ROOT / "outputs"

IUCN_MASTER = RAW / "iucn" / "wildlife_species_master.csv"
GBIF_MATCHES = RAW / "gbif" / "gbif_species_matches_complete.csv"
GBIF_QC_AUDIT = RAW / "gbif" / "gbif_taxonomic_quality_audit.csv"

for folder in (INTERIM, PROCESSED, OUTPUTS):
    folder.mkdir(parents=True, exist_ok=True)
