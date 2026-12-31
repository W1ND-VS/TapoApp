from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .giai_dau import GiaiDau


class SanDau(Base):
    __tablename__ = "san_dau"

    ma_san: Mapped[str] = mapped_column(String(10), primary_key=True)
    ten_san: Mapped[str] = mapped_column(String(50))
    trang_thai_san: Mapped[Optional[str]] = mapped_column(String(20))

    giai_dau_list: Mapped[list[GiaiDau]] = relationship(back_populates="san_dau")

    def __repr__(self) -> str:
        return f"<SanDau {self.ma_san} {self.ten_san}>"
