"""Functions to load and clean the Carrard et al. (2022) medical student data."""
import pandas as pd

# Columns we keep (from the proposal). Everything else is dropped.
KEEP_COLUMNS = ["id", "age", "sex", "year", "stud_h", "mbi_ex"]

# Code -> label maps, copied from the codebook
SEX_LABELS = {1: "Man", 2: "Woman", 3: "Non-binary"}
YEAR_LABELS = {1: "Bmed1", 2: "Bmed2", 3: "Bmed3",
               4: "Mmed1", 5: "Mmed2", 6: "Mmed3"}


def load_raw(path):
    """Read the raw CSV and keep only the project columns.

    Blank cells and the code 999 are read as missing (NaN).
    The codebook lists no missing-value codes, so this is a safety net.
    """
    df = pd.read_csv(path, na_values=["", " ", 999])
    return df[KEEP_COLUMNS]


def drop_and_count(df, keep, reason, log):
    """Keep the rows where `keep` is True and write the count to `log`."""
    removed = int((~keep).sum())
    log.append({"step": reason, "rows_removed": removed,
                "rows_left": len(df) - removed})
    return df[keep]


def clean_data(df):
    """Run the cleaning steps from the proposal, in order.

    Returns the clean DataFrame and a table of rows removed at each step.
    """
    df = df.copy()      # work on a copy, so the raw data stay untouched
    log = [{"step": "raw data", "rows_removed": 0, "rows_left": len(df)}]

    # Step 1: make sure the main columns are numbers.
    # Any text that is not a number becomes NaN and is removed in step 2.
    for col in ["age", "stud_h", "mbi_ex"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Step 2: remove rows missing the exposure or the outcome
    keep = df["stud_h"].notna() & df["mbi_ex"].notna()
    df = drop_and_count(df, keep, "missing stud_h or mbi_ex", log)

    # Step 3: remove duplicate students (same id twice)
    keep = ~df["id"].duplicated()
    df = drop_and_count(df, keep, "duplicate id", log)

    # Step 4: remove impossible values
    keep = df["stud_h"].between(0, 168)          # a week has 168 hours
    df = drop_and_count(df, keep, "stud_h outside 0-168", log)

    keep = df["mbi_ex"].between(5, 30)           # possible range of the scale
    df = drop_and_count(df, keep, "mbi_ex outside 5-30", log)

    # Step 5: replace codes with text labels
    df = df.copy()      # after filtering, copy again before changing columns
    df["sex"] = df["sex"].map(SEX_LABELS)
    df["year"] = df["year"].map(YEAR_LABELS)

    return df, pd.DataFrame(log)
