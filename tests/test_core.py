"""Tests for the core module."""

from codesci.core.cpg import CodePropertyGraph, EdgeType, Node, Edge
from codesci.core.language import Language


class TestLanguage:
    def test_from_extension_c(self):
        assert Language.from_extension(".c") == Language.C
        assert Language.from_extension(".h") == Language.C

    def test_from_extension_cpp(self):
        assert Language.from_extension(".cpp") == Language.CPP
        assert Language.from_extension(".cc") == Language.CPP
        assert Language.from_extension(".hpp") == Language.CPP

    def test_unsupported_extension(self):
        try:
            Language.from_extension(".py")
        except ValueError:
            assert True
        else:
            assert False, "Expected ValueError"


class TestCodePropertyGraph:
    def test_add_node(self):
        cpg = CodePropertyGraph()
        node = Node(id=0, type="function", code="main")
        cpg.add_node(node)
        assert cpg.node_count == 1

    def test_add_edge(self):
        cpg = CodePropertyGraph()
        n1 = Node(id=0, type="function")
        n2 = Node(id=1, type="statement")
        cpg.add_node(n1)
        cpg.add_node(n2)
        cpg.add_edge(Edge(source=0, target=1, type=EdgeType.AST_CHILD))
        assert cpg.edge_count == 1

    def test_get_successors(self):
        cpg = CodePropertyGraph()
        cpg.add_node(Node(id=0, type="root"))
        cpg.add_node(Node(id=1, type="child"))
        cpg.add_node(Node(id=2, type="child"))
        cpg.add_edge(Edge(source=0, target=1, type=EdgeType.AST_CHILD))
        cpg.add_edge(Edge(source=0, target=2, type=EdgeType.AST_CHILD))
        successors = cpg.get_successors(0)
        assert len(successors) == 2
        assert 1 in successors
        assert 2 in successors

    def test_get_predecessors(self):
        cpg = CodePropertyGraph()
        cpg.add_node(Node(id=0, type="root"))
        cpg.add_node(Node(id=1, type="child"))
        cpg.add_edge(Edge(source=0, target=1, type=EdgeType.AST_CHILD))
        predecessors = cpg.get_predecessors(1)
        assert predecessors == [0]

    def test_get_node(self):
        cpg = CodePropertyGraph()
        node = Node(id=42, type="expression", code="a + b")
        cpg.add_node(node)
        found = cpg.get_node(42)
        assert found is not None
        assert found.code == "a + b"

    def test_get_node_not_found(self):
        cpg = CodePropertyGraph()
        assert cpg.get_node(999) is None
