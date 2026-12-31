from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, Optional

from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .chi_tiet_tran_dau import ChiTietTranDau
    from .doi import Doi
    from .vong_dau import VongDau


class TranDau(Base):
    __tablename__ = "tran_dau"

    ma_tran: Mapped[str] = mapped_column(String(10), primary_key=True)
    ma_vong: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("vong_dau.ma_vong", ondelete="RESTRICT", onupdate="RESTRICT"),
        index=True,
    )
    # Giữ kiểu DATE như thiết kế hiện tại. Nếu đổi CSDL sang TIMESTAMP thì đổi
    # Date -> DateTime và date -> datetime ở 3 cột dưới.
    gio_du_kien: Mapped[Optional[date]] = mapped_column(Date)
    gio_bat_dau_thuc_te: Mapped[Optional[date]] = mapped_column(Date)
    gio_ket_thuc_thuc_te: Mapped[Optional[date]] = mapped_column(Date)
    trang_thai_tran: Mapped[str] = mapped_column(String(20))

    vong_dau: Mapped[VongDau] = relationship(back_populates="tran_dau_list")
    chi_tiet_list: Mapped[list[ChiTietTranDau]] = relationship(
        back_populates="tran_dau", order_by="ChiTietTranDau.cttd_position"
    )

    def doi_theo_vi_tri(self, vi_tri: str) -> Optional[Doi]:
        """Trả về đội ở vị trí 'A' hoặc 'B' của trận (None nếu chưa xếp)."""
        for ct in self.chi_tiet_list:
            if ct.cttd_position == vi_tri:
                return ct.doi
        return None

    def __repr__(self) -> str:
        return f"<TranDau {self.ma_tran}>"
