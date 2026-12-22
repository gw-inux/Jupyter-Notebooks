"""CSV input for one constant-rate pumping test at one measurement location."""
from io import BytesIO

import numpy as np
import pandas as pd


# Keep the minima consistent with the editable fields in Applied Data.
MIN_RATE = 1e-10
MIN_DISTANCE = 1e-6
TEST_FIELDS = ("test_id", "Q_m3s", "r_m", "site_notes")


def read_test_csv(contents: bytes) -> tuple[pd.DataFrame, dict]:
    """Separate optional test-level fields from the user-mapped data columns.

    Test information may appear once or be repeated consistently. Read IDs as
    text so, for example, well 001 and well 1 cannot be silently combined.
    """
    frame = pd.read_csv(
        BytesIO(contents),
        keep_default_na=False,
        dtype=dict.fromkeys(TEST_FIELDS, "string"),
    )
    if not isinstance(frame.index, pd.RangeIndex):
        raise ValueError("Check the number of CSV fields in the header and data rows.")

    info = {}
    minima = {"Q_m3s": MIN_RATE, "r_m": MIN_DISTANCE}
    for field in TEST_FIELDS:
        if field not in frame:
            continue
        values = frame.pop(field).str.strip()
        values = values[values != ""]
        if values.empty:
            continue
        if field in minima:
            values = pd.to_numeric(values, errors="coerce").to_numpy(dtype=float, na_value=np.nan)
            if not np.all(np.isfinite(values) & (values >= minima[field])):
                raise ValueError(f"{field} must be a finite number ≥ {minima[field]:g}.")
        distinct = pd.unique(values)
        if len(distinct) > 1:
            raise ValueError(
                f"Multiple values found for {field}. Upload one constant-rate test "
                "and one measurement location per file, with consistent test information."
            )
        info[field] = float(distinct[0]) if field in minima else str(distinct[0])
    if frame.shape[1] < 2:
        raise ValueError("Include separate time and measured-value columns, separated by commas.")
    return frame, info


def upload_template(measurements: pd.DataFrame, example: pd.Series) -> pd.DataFrame:
    """Use the same synthetic fractured-aquifer data as the worked example."""
    template = measurements[["time_s", "drawdown_m"]].reset_index(drop=True)
    test_info = pd.DataFrame([{
        "test_id": "Synthetic-01",
        "Q_m3s": float(example["Q_m3s"]),
        "r_m": float(example["r_m"]),
        "site_notes": "Synthetic fractured aquifer, observation well, no outer boundary",
    }])
    return pd.concat([template, test_info], axis=1)
