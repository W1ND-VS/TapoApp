from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import CHAR, CheckConstraint, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .doi import Doi
    from .set_dau import SetDau
    from .tran_dau import TranDau


class ChiTietTranDau(Base):
    """Đội tham gia trận. Mỗi trận tối đa 2 dòng: vị trí A và B."""

    __tablename__ = "chi_tiet_tran_dau"
    __table_args__ = (
        CheckConstraint("cttd_position IN ('A', 'B')", name="cttd_position"),
        # Mỗi vị trí chỉ có một đội => mỗi trận tối đa 2 đội.
        # Index của ràng buộc này cũng phục vụ truy vấn theo ma_tran.
        UniqueConstraint("ma_tran", "cttd_position"),
    )

    ma_doi: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("doi.ma_doi", ondelete="RESTRICT", onupdate="RESTRICT"),
        primary_key=True,
    )
    ma_tran: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("tran_dau.ma_tran", ondelete="RESTRICT", onupdate="RESTRICT"),
        primary_key=True,
    )
    cttd_position: Mapped[str] = mapped_column(CHAR(1))

    doi: Mapped[Doi] = relationship(back_populates="chi_tiet_tran_dau_list")
    tran_dau: Mapped[TranDau] = relationship(back_populates="chi_tiet_list")
    set_list: Mapped[list[SetDau]] = relationship(
        back_populates="chi_tiet", order_by="SetDau.so_set"
    )

    def __repr__(self) -> str:
        return f"<ChiTietTranDau {self.ma_tran} {self.cttd_position}={self.ma_doi}>"
