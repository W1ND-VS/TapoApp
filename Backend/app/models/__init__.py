"""Model SQLAlchemy cho CSDL quản lý giải cầu lông (13 bảng, mỗi bảng một file).

Import package này (from app.models import ...) để mọi model được đăng ký
với Base.metadata trước khi dùng.
"""

from .base import Base
from .bang_dau import BangDau
from .chi_tiet_tran_dau import ChiTietTranDau
from .doi import Doi
from .giai_dau import GiaiDau
from .host import Host
from .noi_dung import NoiDung
from .san_dau import SanDau
from .set_dau import SetDau
from .thanh_toan import ThanhToan
from .thanh_vien_doi import ThanhVienDoi
from .tran_dau import TranDau
from .tuyen_thu import TuyenThu
from .vong_dau import VongDau

__all__ = [
    "Base",
    "BangDau",
    "ChiTietTranDau",
    "Doi",
    "GiaiDau",
    "Host",
    "NoiDung",
    "SanDau",
    "SetDau",
    "ThanhToan",
    "ThanhVienDoi",
    "TranDau",
    "TuyenThu",
    "VongDau",
]
