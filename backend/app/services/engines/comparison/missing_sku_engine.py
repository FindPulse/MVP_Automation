from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from backend.app.models.schemas import ComparisonSummary
from backend.app.services.engines.normalization.sku_normalizer import (
    add_clean_sku_column,
    remove_blank_skus,
)


@dataclass
class MissingSkuComparisonResult:
    vendor_clean: pd.DataFrame
    website_clean: pd.DataFrame
    missing: pd.DataFrame
    summary: ComparisonSummary


def compare_vendor_to_website(
    vendor_df: pd.DataFrame,
    website_df: pd.DataFrame,
    vendor_sku_column: str,
    website_sku_column: str,
) -> MissingSkuComparisonResult:
    """Find vendor SKUs missing from website SKUs."""
    vendor_normalized = add_clean_sku_column(vendor_df, vendor_sku_column)
    website_normalized = add_clean_sku_column(website_df, website_sku_column)

    vendor_clean = remove_blank_skus(vendor_normalized)
    website_clean = remove_blank_skus(website_normalized)

    website_skus = set(website_clean["clean_sku"])
    is_matched = vendor_clean["clean_sku"].isin(website_skus)
    missing = vendor_clean[~is_matched].copy()

    summary = ComparisonSummary(
        vendor_skus=int(len(vendor_clean)),
        website_skus=int(len(website_clean)),
        matched_skus=int(is_matched.sum()),
        missing_skus=int(len(missing)),
        vendor_duplicate_skus=int(vendor_clean["clean_sku"].duplicated().sum()),
        website_duplicate_skus=int(website_clean["clean_sku"].duplicated().sum()),
    )

    return MissingSkuComparisonResult(
        vendor_clean=vendor_clean,
        website_clean=website_clean,
        missing=missing,
        summary=summary,
    )
