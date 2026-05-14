from __future__ import annotations

import re
from typing import Any

import pandas as pd

_HIDDEN_CHARS_RE = re.compile(r"[\u200B-\u200D\uFEFF]")


def clean_sku(value: Any) -> str:
    """Normalize SKU for comparison while preserving original SKU elsewhere.

    Rules implemented from the MVP plan:
    - trim spaces
    - uppercase
    - remove hidden/non-printable characters
    - return empty string for null/blank values
    """
    if pd.isna(value):
        return ""

    text = str(value).strip()
    text = _HIDDEN_CHARS_RE.sub("", text)
    text = "".join(ch for ch in text if ch.isprintable())
    return text.upper().strip()


def add_clean_sku_column(
    df: pd.DataFrame,
    source_column: str,
    output_column: str = "clean_sku",
) -> pd.DataFrame:
    if source_column not in df.columns:
        raise KeyError(f"SKU column not found: {source_column}")

    result = df.copy()
    result[output_column] = result[source_column].apply(clean_sku)
    return result


def remove_blank_skus(df: pd.DataFrame, sku_column: str = "clean_sku") -> pd.DataFrame:
    if sku_column not in df.columns:
        raise KeyError(f"Clean SKU column not found: {sku_column}")
    return df[df[sku_column] != ""].copy()
