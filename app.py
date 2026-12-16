def xem_hang_doi():
    tong_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        print(f"{stt}. {lenh['ma_sv']} - {lenh['so_trang']} trang")
        tong_trang += lenh["so_trang"]
    return tong_trang