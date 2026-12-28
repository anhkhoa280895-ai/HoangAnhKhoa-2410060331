"""Quản lý sách trong thư viện: thêm, tìm, mượn và trả."""


class ThuVien:
    def __init__(self):
        self._sach = {}

    def them_sach(self, ma, ten, so_luong=1):
        if ma in self._sach:
            raise ValueError("Mã sách đã tồn tại")
        if so_luong < 1:
            raise ValueError("Số lượng phải lớn hơn 0")
        self._sach[ma] = {"ten": ten, "tong": so_luong, "con": so_luong}

    def tim_sach(self, tu_khoa):
        tu_khoa = tu_khoa.lower()
        return [ma for ma, s in self._sach.items() if tu_khoa in s["ten"].lower()]

    def so_luong_con(self, ma):
        return self._lay(ma)["con"]

    def muon_sach(self, ma):
        sach = self._lay(ma)
        if sach["con"] == 0:
            raise ValueError("Sách đã được mượn hết")
        sach["con"] -= 1

    def tra_sach(self, ma):
        sach = self._lay(ma)
        if sach["con"] == sach["tong"]:
            raise ValueError("Sách này chưa có ai mượn")
        sach["con"] += 1

    def _lay(self, ma):
        if ma not in self._sach:
            raise KeyError(ma)
        return self._sach[ma]
