import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main.py import add_item, total, mark_bought, remove_item

def test_add_item():
    """Тест добавления товара и цены."""
    items = []
    prices = {}
    add_item(items, prices, "хлеб", "45")
    assert "хлеб" in items
    assert prices["хлеб"] == 45.0

def test_total():
    """Тест подсчета суммы с введенными ценами."""
    items = ["молоко", "хлеб"]
    prices = {"молоко": 80.5, "хлеб": 45.0}
    assert total(items, prices) == 125.5

def test_mark_bought():
    """Тест отметки о покупке."""
    bought = set()
    mark_bought(bought, "молоко")
    assert "молоко" in bought
    assert "хлеб" not in bought

def test_remove_item():
    """Тест удаления товара и его цены."""
    items = ["молоко", "хлеб"]
    prices = {"молоко": 80, "хлеб": 45}
    remove_item(items, prices, "молоко")
    assert "молоко" not in items
    assert "молоко" not in prices