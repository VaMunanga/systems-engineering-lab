from sqlmodel import Field,SQLModel

class Voucher(SQLModel,table=True):
    id: int | None =Field(default=None,primary_key=True)
    code: str = Field(unique=True)
    status: str = Field(default="unused")

class VoucherCreate(SQLModel):
    code: str = Field(min_length=1)
    