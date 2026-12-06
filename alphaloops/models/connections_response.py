from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_edge import ConnectionEdge, ConnectionEdgeDict
from .connection_node import ConnectionNode, ConnectionNodeDict


class ConnectionsResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_nodes: Optional[int] = UNSET
    total_edges: Optional[int] = UNSET
    nodes: Optional[list[ConnectionNode]] = UNSET
    edges: Optional[list[ConnectionEdge]] = UNSET


class ConnectionsResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_nodes: NotRequired[int]
    total_edges: NotRequired[int]
    nodes: NotRequired[list[ConnectionNodeDict]]
    edges: NotRequired[list[ConnectionEdgeDict]]
