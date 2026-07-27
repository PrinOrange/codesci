from __future__ import annotations

from typing import Optional

from codesci.core.cpg import CodePropertyGraph, Edge, EdgeType, Node


class GraphBuilder:
    """Helper for building a Code Property Graph step by step."""

    def __init__(self, cpg: Optional[CodePropertyGraph] = None):
        self.cpg = cpg or CodePropertyGraph()
        self._next_id = 0

    def new_id(self) -> int:
        """Allocate and return a fresh node id."""
        node_id = self._next_id
        self._next_id += 1
        return node_id

    def create_node(
        self,
        type: str,
        code: str = "",
        line: Optional[int] = None,
        column: Optional[int] = None,
        **properties,
    ) -> int:
        """Create a node and return its id."""
        node = Node(
            id=self.new_id(),
            type=type,
            code=code,
            line=line,
            column=column,
            properties=properties,
        )
        self.cpg.add_node(node)
        return node.id

    def create_edge(self, source: int, target: int, edge_type: EdgeType, label: str = "") -> None:
        """Create an edge between two nodes."""
        self.cpg.add_edge(Edge(source=source, target=target, type=edge_type, label=label))

    def build(self) -> CodePropertyGraph:
        """Return the constructed Code Property Graph."""
        return self.cpg
