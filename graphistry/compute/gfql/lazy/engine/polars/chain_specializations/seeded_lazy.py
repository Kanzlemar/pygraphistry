from typing import TYPE_CHECKING, List, Optional, Sequence

if TYPE_CHECKING:
    import polars as pl

from graphistry.compute.gfql.lazy.engine.polars.projection import _columns_have_temporal_constructor_text

def _check_temporal_constructor_text(df: 'pl.DataFrame', cols: List[str]) -> None:
    if _columns_have_temporal_constructor_text(df, cols):
        raise NotImplementedError("Temporal constructor text in Polars result projection")

# ... existing logic for seeded one-hop and two-hop routes ...
