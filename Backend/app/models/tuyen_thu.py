from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, Optional

from sqlalchemy import Date, String
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .doi import Doi
    from .thanh_toan import ThanhToan
    from .thanh_vien_doi import ThanhVienDoi


def _tao_thanh_vien(doi: Doi) -> ThanhVienDoi:
    from .thanh_vien_doi import ThanhVienDoi

    return ThanhVienDoi(doi=doi)


class TuyenThu(Base):
    __tablename__ = "tuyen_thu"

    ma_nguoi_dung: Mapped[str] = mapped_column(String(10), primary_key=True)
    ngay_sinh: Mapped[Optional[date]] = mapped_column(Date)
    gioi_tinh: Mapped[str] = mapped_column(String(10))
    trinh_do: Mapped[Optional[str]] = mapped_column(String(30))
    mat_khau: Mapped[str] = mapped_column(String(255))
    ho_ten: Mapped[str] = mapped_column(String(100))
    nd_email: Mapped[Optional[str]] = mapped_column(String(100))
    so_dien_thoai: Mapped[Optional[str]] = mapped_column(String(15))
    vai_tro: Mapped[str] = mapped_column(String(20))
    ngay_tao_tai_khoan: Mapped[Optional[date]] = mapped_column(Date)

    thanh_vien_list: Mapped[list[ThanhVienDoi]] = relationship(
        back_populates="tuyen_thu", cascade="all, delete-orphan"
    )
    thanh_toan_list: Mapped[list[ThanhToan]] = relationship(back_populates="tuyen_thu")

    # Lối tắt: danh sách đội của tuyển thủ (qua THANH_VIEN_DOI).
    # tuyen_thu.doi_list.append(doi) sẽ tự tạo dòng ThanhVienDoi.
    doi_list: AssociationProxy[list[Doi]] = association_proxy(
        "thanh_vien_list", "doi", creator=_tao_thanh_vien
    )

    def __repr__(self) -> str:
        return f"<TuyenThu {self.ma_nguoi_dung} {self.ho_ten}>"
