from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .doi import Doi
    from .giai_dau import GiaiDau
    from .noi_dung import NoiDung


class BangDau(Base):
    """Bảng đấu thuộc về một giải và một nội dung.

    MA_BANG chỉ cần duy nhất trong phạm vi (MA_NOI_DUNG, MA_GIAI).
    """

    __tablename__ = "bang_dau"

    ma_noi_dung: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("noi_dung.ma_noi_dung", ondelete="RESTRICT", onupdate="RESTRICT"),
        primary_key=True,
    )
    ma_giai: Mapped[str] = mapped_column(
        String(10),
        ForeignKey("giai_dau.ma_giai", ondelete="RESTRICT", onupdate="RESTRICT"),
        primary_key=True,
        index=True,
    )
    ma_bang: Mapped[str] = mapped_column(String(10), primary_key=True)
    ten_bang: Mapped[str] = mapped_column(String(20))

    noi_dung: Mapped[NoiDung] = relationship(back_populates="bang_dau_list")
    giai_dau: Mapped[GiaiDau] = relationship(back_populates="bang_dau_list")
    # Khóa ngoại kép (ma_noi_dung, ma_giai, ma_bang) từ DOI.
    # Chỉ ma_bang được đánh dấu foreign(): gán/bỏ bảng chỉ đổi ma_bang của đội,
    # không đụng tới ma_giai, ma_noi_dung (hai cột này có khóa ngoại riêng).
    doi_list: Mapped[list[Doi]] = relationship(
        back_populates="bang_dau",
        primaryjoin="and_(BangDau.ma_noi_dung == Doi.ma_noi_dung, "
        "BangDau.ma_giai == Doi.ma_giai, "
        "BangDau.ma_bang == foreign(Doi.ma_bang))",
    )

    def __repr__(self) -> str:
        return f"<BangDau {self.ma_giai}/{self.ma_noi_dung}/{self.ma_bang}>"
