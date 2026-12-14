def thong_ke_phien(ds_phien):
    if not ds_phien:
        return {"tong": 0, "hoan_tat": 0, "dang_sac": 0, "doanh_thu": 0}
    return {
        "tong": len(ds_phien),
        "hoan_tat": sum(1 for phien in ds_phien if phien.get("trang_thai") == "xong"),
        "dang_sac": sum(1 for phien in ds_phien if phien.get("trang_thai") != "xong"),
        "doanh_thu": sum(phien.get("thanh_tien", 0) for phien in ds_phien),
    }


def bo_phien_xong(ds_phien):
    return [phien for phien in ds_phien if phien.get("trang_thai") != "xong"]


def goi_y_tram(ds_tram):
    if not ds_tram:
        return None
    return max(ds_tram, key=lambda tram: tram.get("so_xe_cho", 0))
