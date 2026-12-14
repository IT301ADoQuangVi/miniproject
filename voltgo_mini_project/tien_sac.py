def _tinh_tien_de_quy(kwh, bang_gia, index=0):
    if kwh <= 0:
        return 0
    if index >= len(bang_gia):
        return 0
    muc, don_gia = bang_gia[index]
    if muc is None:
        return kwh * don_gia
    dung_luong = muc
    phan_trong_muc = min(kwh, dung_luong)
    return phan_trong_muc * don_gia + _tinh_tien_de_quy(
        kwh - phan_trong_muc, bang_gia, index + 1
    )


def tien_sac(kwh, bang_gia=None):
    if isinstance(kwh, bool) or not isinstance(kwh, (int, float)) or kwh < 0:
        raise ValueError("Điện năng phải là số không âm")
    if bang_gia is None:
        bang_gia = [(10, 3500), (20, 4000), (None, 4500)]
    if not bang_gia or bang_gia[-1][0] is not None:
        raise ValueError("Bảng giá phải kết thúc bằng mức None")
    return _tinh_tien_de_quy(kwh, bang_gia)
