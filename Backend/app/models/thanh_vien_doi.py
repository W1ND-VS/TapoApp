from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .doi import Doi
    from .tuyen_thu import TuyenThu


class ThanhVienDoi(Base):
    """Bảng trung gian TUYEN_THU – DOI (nhiều–nhiều)."""

    __tablename__ = "thanh_vien_doi"

    ma_doi: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("doi.ma_doi", ondelete="RESTRICT", onupdate="RESTRICT"),
        primary_key=True,
    )
    ma_nguoi_dung: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("tuyen_thu.ma_nguoi_dung", ondelete="RESTRICT", onupdate="RESTRICT"),
        primary_key=True,
        index=True,
    )

    doi: Mapped[Doi] = relationship(back_populates="thanh_vien_list")
    tuyen_thu: Mapped[TuyenThu] = relationship(back_populates="thanh_vien_list")

    def __repr__(self) -> str:
        return f"<ThanhVienDoi {self.ma_doi} - {self.ma_nguoi_dung}>"
