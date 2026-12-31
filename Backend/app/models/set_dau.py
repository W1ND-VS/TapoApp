from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKeyConstraint, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .chi_tiet_tran_dau import ChiTietTranDau


class SetDau(Base):
    """Điểm của một đội trong một set."""

    __tablename__ = "set_dau"
    __table_args__ = (
        ForeignKeyConstraint(
            ["ma_doi", "ma_tran"],
            ["chi_tiet_tran_dau.ma_doi", "chi_tiet_tran_dau.ma_tran"],
            ondelete="RESTRICT",
            onupdate="RESTRICT",
        ),
        CheckConstraint("so_set BETWEEN 1 AND 3", name="so_set"),
        CheckConstraint("diem_set BETWEEN 0 AND 30", name="diem_set"),
    )

    ma_doi: Mapped[str] = mapped_column(String(10), primary_key=True)
    ma_tran: Mapped[str] = mapped_column(String(10), primary_key=True)
    so_set: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    diem_set: Mapped[int]

    chi_tiet: Mapped[ChiTietTranDau] = relationship(back_populates="set_list")

    def __repr__(self) -> str:
        return f"<SetDau {self.ma_tran} set {self.so_set} {self.ma_doi}: {self.diem_set}>"
