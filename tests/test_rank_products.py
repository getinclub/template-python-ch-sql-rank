import sqlite3
from src.rank_products import top_ranked_by_category

def test_rank(retail_db):
    conn = sqlite3.connect(retail_db)
    rows = top_ranked_by_category(conn)
    assert isinstance(rows, list)
