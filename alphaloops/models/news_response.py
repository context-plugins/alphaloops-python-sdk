from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .news_article import NewsArticle, NewsArticleDict


class NewsResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_results: Optional[int] = UNSET
    articles: Optional[list[NewsArticle]] = UNSET


class NewsResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_results: NotRequired[int]
    articles: NotRequired[list[NewsArticleDict]]
