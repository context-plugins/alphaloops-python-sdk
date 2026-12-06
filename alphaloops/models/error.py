from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Error(SdkBaseModel):
    error: str
    """Short error type"""

    message: str
    """Human-readable description"""


class ErrorDict(TypedDict):
    error: str
    message: str
