import pandas as pd

def add_qc_flags(df):
    out = df.copy()
    mt = out["Match_Type"].fillna("").astype(str).str.upper()
    status = out["Taxonomic_Status"].fillna("").astype(str).str.upper()
    out["Is_Higher_Rank"] = mt.eq("HIGHERRANK")
    out["Is_Fuzzy"] = mt.eq("FUZZY")
    out["Is_Doubtful"] = status.eq("DOUBTFUL")
    out["Needs_Synonym_Resolution"] = status.isin(["SYNONYM", "HETEROTYPIC_SYNONYM"])
    out["Primary_QC_Category"] = "PROVISIONAL_EXACT_ACCEPTED"
    for mask, label in [
        (out["Is_Higher_Rank"], "REJECT_SPECIES_LEVEL_MATCH"),
        (out["Is_Doubtful"], "REVIEW_DOUBTFUL"),
        (out["Is_Fuzzy"], "REVIEW_FUZZY"),
        (out["Needs_Synonym_Resolution"], "RESOLVE_SYNONYM"),
    ]:
        out.loc[mask, "Primary_QC_Category"] = label
    return out

def conservative_species_key_mask(df):
    return (
        df["Match_Type"].astype(str).str.upper().eq("EXACT")
        & df["Taxonomic_Status"].astype(str).str.upper().eq("ACCEPTED")
    )
