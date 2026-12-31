from __future__ import annotations

from datetime import time
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import Numeric, String, Text, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .bang_dau import BangDau
    from .doi import Doi


class NoiDung(Base):
    __tablename__ = "noi_dung"

    ma_noi_dung: Mapped[str] = mapped_column(String(10), primary_key=True)
    ten_noi_dung: Mapped[str] = mapped_column(String(100))
    le_phi: Mapped[Optional[Decimal]] = mapped_column(Numeric(12, 2))
    thoi_luong_tran_du_kien: Mapped[Optional[time]] = mapped_column(Time)
    ndtd_description: Mapped[Optional[str]] = mapped_column(Text)

    bang_dau_list: Mapped[list[BangDau]] = relationship(back_populates="noi_dung")
    doi_list: Mapped[list[Doi]] = relationship(back_populates="noi_dung")

    def __repr__(self) -> str:
        return f"<NoiDung {self.ma_noi_dung} {self.ten_noi_dung}>"
