def test_in_tiep():
    app.hang_doi.clear()
    app.giay_con = 30

    # Hàng đợi trống -> trả về -1
    assert app.in_tiep() == -1

    # Gửi 2 lệnh: 15 trang và 20 trang
    app.gui_lenh_in("SV01", 15)
    app.gui_lenh_in("SV02", 20)

    # In lệnh đầu (15 trang) -> tiền = 15 * 1600 = 24000, giấy còn 15
    assert app.in_tiep() == 15 * 1600
    assert app.giay_con == 15
    assert len(app.hang_doi) == 1

    # Lệnh tiếp theo cần 20 trang nhưng chỉ còn 15 tờ -> trả về -1, giữ nguyên hàng đợi và giấy
    assert app.in_tiep() == -1
    assert app.giay_con == 15
    assert len(app.hang_doi) == 1
    print("test_in_tiep: PASS")


test_in_tiep()