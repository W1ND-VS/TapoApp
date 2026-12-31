from __future__ import annotations

from datetime import date, time
from typing import TYPE_CHECKING, Optional

from sqlalchemy import Date, ForeignKey, String, Text, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .bang_dau import BangDau
    from .doi import Doi
    from .host import Host
    from .san_dau import SanDau
    from .thanh_toan import ThanhToan


class GiaiDau(Base):
    __tablename__ = "giai_dau"

    ma_giai: Mapped[str] = mapped_column(String(10), primary_key=True)
    ma_san: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("san_dau.ma_san", ondelete="RESTRICT", onupdate="RESTRICT"),
        index=True,
    )
    ma_nguoi_dung: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("host.ma_nguoi_dung", ondelete="RESTRICT", onupdate="RESTRICT"),
        index=True,
    )
    ten_giai: Mapped[str] = mapped_column(String(200))
    dia_diem: Mapped[str] = mapped_column(String(255))
    ngay_bat_dau: Mapped[date] = mapped_column(Date)
    ngay_ket_thuc: Mapped[date] = mapped_column(Date)
    han_dang_ky: Mapped[date] = mapped_column(Date)
    gio_bat_dau_moi_ngay: Mapped[Optional[time]] = mapped_column(Time)
    mo_ta_giai: Mapped[Optional[str]] = mapped_column(Text)

    san_dau: Mapped[SanDau] = relationship(back_populates="giai_dau_list")
    host: Mapped[Host] = relationship(back_populates="giai_dau_list")
    bang_dau_list: Mapped[list[BangDau]] = relationship(back_populates="giai_dau")
    doi_list: Mapped[list[Doi]] = relationship(back_populates="giai_dau")
    thanh_toan_list: Mapped[list[ThanhToan]] = relationship(back_populates="giai_dau")

    def __repr__(self) -> str:
        return f"<GiaiDau {self.ma_giai} {self.ten_giai}>"
