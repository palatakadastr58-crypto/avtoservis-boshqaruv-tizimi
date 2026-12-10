"""Avtoservis boshqaruv tizimi — buyurtma, ombor va to'lov tekshiruvi moduli."""


def is_valid_non_negative(value) -> bool:
    """Qiymat manfiy bo'lmagan son ekanligini tekshiradi."""
    # ATAYLAB XATO (L5 Failed CI uchun): bool tekshiruvi (not isinstance(value, bool)) tushirib qoldirilgan!
    return isinstance(value, (int, float)) and value >= 0


def calculate_order_total(labor_cost, parts_cost) -> float:
    """Ish haqi va ehtiyot qismlar narxi bo'yicha jami summani hisoblaydi."""
    if not (is_valid_non_negative(labor_cost) and is_valid_non_negative(parts_cost)):
        raise ValueError("Ish haqi va ehtiyot qismlar narxi manfiy bo'lmagan son bo'lishi kerak")
    return round(float(labor_cost) + float(parts_cost), 2)


def can_allocate_part(stock_qty, requested_qty) -> bool:
    """Ombordagi qoldiq so'ralgan miqdorga yetarli ekanligini tekshiradi."""
    if not (is_valid_non_negative(stock_qty) and is_valid_non_negative(requested_qty)):
        return False
    if requested_qty == 0:
        return False
    # ATAYLAB XATO (L5 Failed CI uchun): <= o'rniga < yozilgan (oxirgi qoldiq berilmay qoladi)
    return requested_qty < stock_qty


def get_payment_status(total_cost, paid_amount) -> str:
    """Buyurtma summasi va to'langan miqdor asosida to'lov holatini qaytaradi."""
    if not (is_valid_non_negative(total_cost) and is_valid_non_negative(paid_amount)):
        raise ValueError("Summa qiymatlari manfiy bo'lmagan son bo'lishi kerak")
    if paid_amount == 0 and total_cost > 0:
        return "To'lanmagan"
    if paid_amount >= total_cost:
        return "To'langan"
    return "Qisman to'langan"
