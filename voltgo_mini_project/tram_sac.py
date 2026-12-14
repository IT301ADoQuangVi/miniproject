from dataclasses import dataclass
from ctdl import LinkedQueue


@dataclass
class Xe:
    bien_so: str
    pin: int


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = []
        self._so_uu_tien_lien_tiep = 0

    @staticmethod
    def _chuan_hoa_bien_so(bien_so):
        if not isinstance(bien_so, str) or not bien_so.strip():
            raise ValueError("Biển số không hợp lệ")
        return bien_so.strip().upper()

    def xe_den(self, bien_so, pin):
        bien_so = self._chuan_hoa_bien_so(bien_so)
        if isinstance(pin, bool) or not isinstance(pin, int) or not 0 <= pin <= 100:
            raise ValueError("Mức pin phải là số nguyên từ 0 đến 100")
        xe = Xe(bien_so, pin)
        if any(x.bien_so == bien_so for x in self.hang_uu_tien) or any(
            x.bien_so == bien_so for x in self.hang_thuong
        ):
            raise ValueError("Xe đã có trong hàng đợi")
        if pin < 20:
            self.hang_uu_tien.enqueue(xe)
        else:
            self.hang_thuong.enqueue(xe)
        return xe

    def goi_xe(self):
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None
        if (
            self._so_uu_tien_lien_tiep >= 3
            and not self.hang_thuong.is_empty()
        ):
            xe = self.hang_thuong.dequeue()
            self._so_uu_tien_lien_tiep = 0
        elif not self.hang_uu_tien.is_empty():
            xe = self.hang_uu_tien.dequeue()
            self._so_uu_tien_lien_tiep += 1
        else:
            xe = self.hang_thuong.dequeue()
            self._so_uu_tien_lien_tiep = 0
        self.gan_day.append(xe)
        if len(self.gan_day) > 5:
            self.gan_day.pop(0)
        return xe

    def roi_hang(self, bien_so):
        bien_so = self._chuan_hoa_bien_so(bien_so)
        return self.hang_uu_tien.roi_hang(
            next((x for x in self.hang_uu_tien if x.bien_so == bien_so), None)
        ) if any(x.bien_so == bien_so for x in self.hang_uu_tien) else (
            self.hang_thuong.roi_hang(
                next((x for x in self.hang_thuong if x.bien_so == bien_so), None)
            ) if any(x.bien_so == bien_so for x in self.hang_thuong) else False
        )

    def so_xe_cho(self):
        return self.hang_uu_tien.size() + self.hang_thuong.size()
