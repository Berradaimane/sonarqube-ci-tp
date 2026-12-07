
from src.duplicated_code import (
    summarize_sales,
    summarize_purchases,
)


def test_summarize_sales():
    result = summarize_sales([10, -5, 0, 20])

    assert result["count"] == 4
    assert result["total"] == 25
    assert result["average"] == 6.25
    assert result["minimum"] == -5
    assert result["maximum"] == 20
    assert result["positive"] == [10, 20]
    assert result["negative"] == [-5]
    assert result["zero"] == [0]
    assert result["sorted"] == [-5, 0, 10, 20]
    assert result["first"] == 10
    assert result["last"] == 20


def test_summarize_purchases():
    result = summarize_purchases([5, 15, 30])

    assert result["count"] == 3
    assert result["total"] == 50
    assert result["average"] == 50 / 3
    assert result["minimum"] == 5
    assert result["maximum"] == 30
    assert result["positive"] == [5, 15, 30]
    assert result["negative"] == []
    assert result["zero"] == []
    assert result["sorted"] == [5, 15, 30]
    assert result["first"] == 5
    assert result["last"] == 30


def test_summarize_sales_empty():
    result = summarize_sales([])

    assert result["count"] == 0
    assert result["total"] == 0
    assert result["average"] == 0
    assert result["minimum"] == 0
    assert result["maximum"] == 0
    assert result["first"] is None
    assert result["last"] is None


def test_summarize_purchases_empty():
    result = summarize_purchases([])

    assert result["count"] == 0
    assert result["total"] == 0
    assert result["average"] == 0
    assert result["minimum"] == 0
    assert result["maximum"] == 0
    assert result["first"] is None
    assert result["last"] is None
