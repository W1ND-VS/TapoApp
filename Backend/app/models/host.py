from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, Optional

from sqlalchemy import Date, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .giai_dau import GiaiDau


class Host(Base):
    __tablename__ = "host"

    ma_nguoi_dung: Mapped[str] = mapped_column(String(10), primary_key=True)
    ten_to_chuc: Mapped[str] = mapped_column(String(150))
    mat_khau: Mapped[str] = mapped_column(String(255))
    ho_ten: Mapped[str] = mapped_column(String(100))
    nd_email: Mapped[Optional[str]] = mapped_column(String(100))
    so_dien_thoai: Mapped[Optional[str]] = mapped_column(String(15))
    vai_tro: Mapped[str] = mapped_column(String(20))
    ngay_tao_tai_khoan: Mapped[Optional[date]] = mapped_column(Date)

    giai_dau_list: Mapped[list[GiaiDau]] = relationship(back_populates="host")

    def __repr__(self) -> str:
        return f"<Host {self.ma_nguoi_dung} {self.ho_ten}>"
