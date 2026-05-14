from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class ComparisonSummary(BaseModel):
    vendor_skus: int = 0
    website_skus: int = 0
    matched_skus: int = 0
    missing_skus: int = 0
    vendor_duplicate_skus: int = 0
    website_duplicate_skus: int = 0
    missing_found_in_library: int = 0
    missing_not_found_in_library: int = 0
    ready_rows: int = 0
    needs_review_rows: int = 0


class ColumnMapping(BaseModel):
    vendor_sku: str
    website_sku: str = "sku"
    price: Optional[str] = None
    brand: Optional[str] = None
    model: Optional[str] = None
    size: Optional[str] = None
    bolt_pattern: Optional[str] = None
    offset: Optional[str] = None
    bore: Optional[str] = None
    finish: Optional[str] = None
    image: Optional[str] = None


class WorkflowResult(BaseModel):
    summary: ComparisonSummary
    csv_files: Dict[str, str] = Field(default_factory=dict)
    warnings: List[str] = Field(default_factory=list)
