import pytest

from thu_vien import ThuVien


@pytest.fixture
def tv():
    thu_vien = ThuVien()
    thu_vien.them_sach("S01", "Công nghệ phần mềm", 1)
    thu_vien.them_sach("S02", "Cơ sở dữ liệu", 2)
    return thu_vien


def test_tim_sach_khong_phan_biet_hoa_thuong(tv):
    assert tv.tim_sach("PHẦN MỀM") == ["S01"]


def test_them_trung_ma_bi_tu_choi(tv):
    with pytest.raises(ValueError):
        tv.them_sach("S01", "Sách khác")


def test_muon_roi_tra(tv):
    tv.muon_sach("S02")
    assert tv.so_luong_con("S02") == 1
    tv.tra_sach("S02")
    assert tv.so_luong_con("S02") == 2


def test_het_sach_thi_khong_muon_duoc(tv):
    tv.muon_sach("S01")
    with pytest.raises(ValueError):
        tv.muon_sach("S01")


def test_khong_tra_sach_chua_muon(tv):
    with pytest.raises(ValueError):
        tv.tra_sach("S01")
