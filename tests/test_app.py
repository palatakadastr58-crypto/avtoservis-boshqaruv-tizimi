import pytest

from app import (
    calculate_order_total,
    can_allocate_part,
    get_payment_status,
    is_valid_non_negative,
)


def test_calculate_order_total_valid():
    assert calculate_order_total(150000, 250000) == 400000.0
    assert calculate_order_total(0, 0) == 0.0


def test_calculate_order_total_rejects_negative_and_string():
    with pytest.raises(ValueError):
        calculate_order_total(-1000, 50000)
    with pytest.raises(ValueError):
        calculate_order_total("150000", 50000)


def test_bool_and_none_values_rejected():
    assert is_valid_non_negative(True) is False
    assert is_valid_non_negative(False) is False
    assert is_valid_non_negative(None) is False
    with pytest.raises(ValueError):
        calculate_order_total(True, 10000)
    with pytest.raises(ValueError):
        calculate_order_total(None, 10000)


def test_can_allocate_part_normal_and_exact_stock():
    assert can_allocate_part(10, 4) is True
    assert can_allocate_part(5, 5) is True


def test_can_allocate_part_invalid_or_exceeding():
    assert can_allocate_part(3, 5) is False
    assert can_allocate_part(5, 0) is False
    assert can_allocate_part(5, -1) is False


def test_payment_status_transitions():
    assert get_payment_status(300000, 0) == "To'lanmagan"
    assert get_payment_status(300000, 150000) == "Qisman to'langan"
    assert get_payment_status(300000, 300000) == "To'langan"
