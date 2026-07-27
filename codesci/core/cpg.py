from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class GraphType(Enum):
    """Types of graphs in a Code Property Graph."""

    AST = "ast"
    CFG = "cfg"
    DFG = "dfg"


class EdgeType(Enum):
    """Edge types in a Code Property Graph."""

    AST_CHILD = "ast_child"
    AST_PARENT = "ast_parent"
    CFG_FLOW = "cfg_flow"
    DFG_DATA = "dfg_data"


@dataclass
class Node:
    """A node in a Code Property Graph."""

    id: int
    type: str
    code: str = ""
    line: Optional[int] = None
    column: Optional[int] = None
    properties: dict = field(default_factory=dict)


@dataclass
class Edge:
    """An edge in a Code Property Graph."""

    source: int
    target: int
    type: EdgeType
    label: str = ""


@dataclass
class CodePropertyGraph:
    """A Code Property Graph combining AST, CFG, and DFG."""

    nodes: list[Node] = field(default_factory=list)
    edges: list[Edge] = field(default_factory=list)
    language: Optional[str] = None
    file_path: Optional[str] = None

    def add_node(self, node: Node) -> int:
        """Add a node and return its id."""
        self.nodes.append(node)
        return node.id

    def add_edge(self, edge: Edge) -> None:
        """Add an edge to the graph."""
        self.edges.append(edge)

    @property
    def node_count(self) -> int:
        return len(self.nodes)

    @property
    def edge_count(self) -> int:
        return len(self.edges)

    def get_node(self, node_id: int) -> Optional[Node]:
        """Retrieve a node by its id."""
        for node in self.nodes:
            if node.id == node_id:
                return node
        return None

    def get_successors(self, node_id: int, edge_type: Optional[EdgeType] = None) -> list[int]:
        """Get all successor node ids, optionally filtered by edge type."""
        successors = []
        for edge in self.edges:
            if edge.source == node_id:
                if edge_type is None or edge.type == edge_type:
                    successors.append(edge.target)
        return successors

    def get_predecessors(self, node_id: int, edge_type: Optional[EdgeType] = None) -> list[int]:
        """Get all predecessor node ids, optionally filtered by edge type."""
        predecessors = []
        for edge in self.edges:
            if edge.target == node_id:
                if edge_type is None or edge.type == edge_type:
                    predecessors.append(edge.source)
        return predecessors
