import pytest

from services.order_service import calculate_subtotal


def test_subtotal_benar():
    assert calculate_subtotal(200000, 3) == 600000


def test_quantity_nol_ditolak():
    with pytest.raises(ValueError):
        calculate_subtotal(200000, 0)