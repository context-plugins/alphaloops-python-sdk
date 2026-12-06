from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.sentiment import SentimentOrStr


class NewsArticle(SdkBaseModel):
    id: Optional[str] = UNSET
    title: Optional[str] = UNSET
    description: Optional[str] = UNSET
    url: Optional[str] = UNSET
    source: Optional[str] = UNSET
    date: Optional[RFC3339DateTime] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    sentiment: Optional[SentimentOrStr] = UNSET
    image_url: OptionalNullable[str] = UNSET
    categories: Optional[list[str]] = UNSET
    topics: Optional[list[str]] = UNSET
    people: Optional[list[str]] = UNSET
    companies: Optional[list[str]] = UNSET


class NewsArticleDict(TypedDict):
    id: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
    url: NotRequired[str]
    source: NotRequired[str]
    date: NotRequired[RFC3339DateTime]
    type_: NotRequired[str]
    sentiment: NotRequired[SentimentOrStr]
    image_url: NotRequired[str | None]
    categories: NotRequired[list[str]]
    topics: NotRequired[list[str]]
    people: NotRequired[list[str]]
    companies: NotRequired[list[str]]
