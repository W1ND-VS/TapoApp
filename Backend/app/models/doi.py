from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, Optional

from sqlalchemy import Date, ForeignKey, ForeignKeyConstraint, Index, String
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .bang_dau import BangDau
    from .chi_tiet_tran_dau import ChiTietTranDau
    from .giai_dau import GiaiDau
    from .noi_dung import NoiDung
    from .thanh_vien_doi import ThanhVienDoi
    from .tuyen_thu import TuyenThu


def _tao_thanh_vien(tuyen_thu: TuyenThu) -> ThanhVienDoi:
    from .thanh_vien_doi import ThanhVienDoi

    return ThanhVienDoi(tuyen_thu=tuyen_thu)


class Doi(Base):
    __tablename__ = "doi"
    __table_args__ = (
        # Khóa ngoại kép: đội chỉ vào được bảng của đúng giải và đúng nội dung.
        # Khi ma_bang là NULL (chưa bốc thăm), PostgreSQL bỏ qua khóa này.
        ForeignKeyConstraint(
            ["ma_noi_dung", "ma_giai", "ma_bang"],
            ["bang_dau.ma_noi_dung", "bang_dau.ma_giai", "bang_dau.ma_bang"],
            ondelete="RESTRICT",
            onupdate="RESTRICT",
        ),
        Index("ix_doi_bang_dau", "ma_noi_dung", "ma_giai", "ma_bang"),
    )

    ma_doi: Mapped[str] = mapped_column(String(10), primary_key=True)
    # Khóa ngoại riêng: luôn được kiểm tra, kể cả khi đội chưa có bảng
    ma_noi_dung: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("noi_dung.ma_noi_dung", ondelete="RESTRICT", onupdate="RESTRICT"),
    )
    ma_giai: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("giai_dau.ma_giai", ondelete="RESTRICT", onupdate="RESTRICT"),
        index=True,
    )
    ma_bang: Mapped[Optional[str]] = mapped_column(String(10))
    ten_doi: Mapped[str] = mapped_column(String(100))
    ngay_dang_ky: Mapped[date] = mapped_column(Date)
    trang_thai_duyet: Mapped[str] = mapped_column(String(20))
    trang_thai_le_phi: Mapped[str] = mapped_column(String(20))

    noi_dung: Mapped[NoiDung] = relationship(back_populates="doi_list")
    giai_dau: Mapped[GiaiDau] = relationship(back_populates="doi_list")
    bang_dau: Mapped[Optional[BangDau]] = relationship(
        back_populates="doi_list",
        primaryjoin="and_(BangDau.ma_noi_dung == Doi.ma_noi_dung, "
        "BangDau.ma_giai == Doi.ma_giai, "
        "BangDau.ma_bang == foreign(Doi.ma_bang))",
    )
    thanh_vien_list: Mapped[list[ThanhVienDoi]] = relationship(
        back_populates="doi", cascade="all, delete-orphan"
    )
    chi_tiet_tran_dau_list: Mapped[list[ChiTietTranDau]] = relationship(
        back_populates="doi"
    )

    # Lối tắt: danh sách tuyển thủ của đội (qua THANH_VIEN_DOI).
    # doi.tuyen_thu_list.append(tt) sẽ tự tạo dòng ThanhVienDoi.
    tuyen_thu_list: AssociationProxy[list[TuyenThu]] = association_proxy(
        "thanh_vien_list", "tuyen_thu", creator=_tao_thanh_vien
    )

    def __repr__(self) -> str:
        return f"<Doi {self.ma_doi} {self.ten_doi}>"
