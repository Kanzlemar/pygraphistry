import pandas as pd
import pytest
import graphistry

def test_optional_match_where_filter_removes_failing_paths():
    nodes = pd.DataFrame({"id": [1, 2, 3]})
    edges = pd.DataFrame({"src": [1, 2, 3], "dst": [2, 3, 1]})
    query = "MATCH (a) OPTIONAL MATCH (a)-[r]->(b)-[s]->(c) WHERE a.id < b.id RETURN a.id AS a, b.id AS b, c.id AS c"
    g = graphistry.nodes(nodes, "id").edges(edges, "src", "dst")
    t = g.gfql(query, engine="pandas")._nodes
    
    # Expected: (1, 2, 3), (2, 3, 1), (3, null, null)
    results = t.to_dict("records")
    assert len(results) == 3
    assert any(r['a'] == 1 and r['b'] == 2 and r['c'] == 3 for r in results)
    assert any(r['a'] == 2 and r['b'] == 3 and r['c'] == 1 for r in results)
    assert any(r['a'] == 3 and (r['b'] is None or pd.isna(r['b'])) for r in results)