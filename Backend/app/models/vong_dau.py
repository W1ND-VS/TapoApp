from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .tran_dau import TranDau


class VongDau(Base):
    __tablename__ = "vong_dau"

    ma_vong: Mapped[str] = mapped_column(String(10), primary_key=True)
    ten_vong: Mapped[str] = mapped_column(String(50))
    loai_vong: Mapped[str] = mapped_column(String(20))
    thu_tu_vong: Mapped[int]

    tran_dau_list: Mapped[list[TranDau]] = relationship(back_populates="vong_dau")

    def __repr__(self) -> str:
        return f"<VongDau {self.ma_vong} {self.ten_vong}>"
