import pytest

from services.order_service import calculate_subtotal, calculate_order_total


def test_subtotal_benar():
    assert calculate_subtotal(200000, 3) == 600000


def test_quantity_nol_ditolak():
    with pytest.raises(ValueError):
        calculate_subtotal(200000, 0)



def test_total_dua_barang():
    items = [
        {"price": 200000, "quantity": 3},
        {"price": 600000, "quantity": 1},
    ]
    assert calculate_order_total(items) == 1200000

def test_price_nol_ditolak():
    with pytest.raises(ValueError):
        calculate_subtotal(0, 3)