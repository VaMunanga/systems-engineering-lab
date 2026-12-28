import pytest
from pydantic import ValidationError
from voucher import Voucher,VoucherCreate

def test_new_voucher_starts_unused_without_id():
    voucher = Voucher.model_validate(VoucherCreate(code = "ABC123"))
    assert voucher.code == "ABC123"
    assert voucher.status == "unused"
    assert voucher.id is None

def test_missing_code_rejection():
    with pytest.raises(ValidationError):
        VoucherCreate()

def test_number_code_rejection():
    with pytest.raises(ValidationError):
        VoucherCreate(code=123)

def test_empty_code_rejection():
    with pytest.raises(ValidationError):
        VoucherCreate(code="")
