from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import Date, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .giai_dau import GiaiDau
    from .tuyen_thu import TuyenThu


class ThanhToan(Base):
    __tablename__ = "thanh_toan"

    ma_giai: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("giai_dau.ma_giai", ondelete="RESTRICT", onupdate="RESTRICT"),
        primary_key=True,
    )
    ma_nguoi_dung: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("tuyen_thu.ma_nguoi_dung", ondelete="RESTRICT", onupdate="RESTRICT"),
        primary_key=True,
        index=True,
    )
    ma_thanh_toan: Mapped[str] = mapped_column(String(10), primary_key=True)
    so_tien: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    ngay_nop: Mapped[date] = mapped_column(Date)
    phuong_thuc: Mapped[Optional[str]] = mapped_column(String(30))
    trang_thai_thanh_toan: Mapped[str] = mapped_column(String(20))
    ghi_chu_thanh_toan: Mapped[Optional[str]] = mapped_column(String(255))

    giai_dau: Mapped[GiaiDau] = relationship(back_populates="thanh_toan_list")
    tuyen_thu: Mapped[TuyenThu] = relationship(back_populates="thanh_toan_list")

    def __repr__(self) -> str:
        return f"<ThanhToan {self.ma_thanh_toan} {self.so_tien}>"
