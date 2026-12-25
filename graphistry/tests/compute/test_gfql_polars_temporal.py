import graphistry, polars as pl, pytest

def test_seeded_hop_temporal_constructor_text():
    nodes = pl.DataFrame({"id": [0, 1], "s": ["x", "date({year: 2020, month: 1, day: 2})"]}).lazy()
    edges = pl.DataFrame({"src": [0], "dst": [1], "rel": ["F"]}).lazy()
    g = graphistry.nodes(nodes, "id").edges(edges, "src", "dst")
    out = g.gfql("MATCH (a {id: 0})-[r {rel: 'F'}]->(b) RETURN b.s AS s", engine="polars")._nodes
    res = out.collect() if hasattr(out, "collect") else out
    assert res[0, 0] == "date({year: 2020, month: 1, day: 2})"