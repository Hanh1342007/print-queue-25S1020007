import app


def test_gui_lenh_in():
    app.hang_doi.clear()
    assert app.gui_lenh_in("SV01", 5) is True
    assert app.gui_lenh_in("SV01", 3) is False  # trùng mã SV
    assert app.gui_lenh_in("SV02", 0) is False  # số trang < 1
    assert app.gui_lenh_in("SV03", 25) is False  # vượt TRANG_TOI_DA
    print("test_gui_lenh_in: PASS")


def test_xem_hang_doi():
    app.hang_doi.clear()
    assert app.xem_hang_doi() == 0
    app.gui_lenh_in("SV01", 5)
    app.gui_lenh_in("SV02", 10)
    assert app.xem_hang_doi() == 15
    print("test_xem_hang_doi: PASS")


def test_in_tiep():
    app.hang_doi.clear()
    app.giay_con = 30

    assert app.in_tiep() == -1

    app.gui_lenh_in("SV01", 15)
    app.gui_lenh_in("SV02", 20)

    assert app.in_tiep() == 15 * 1600
    assert app.giay_con == 15
    assert len(app.hang_doi) == 1

    assert app.in_tiep() == -1
    assert app.giay_con == 15
    assert len(app.hang_doi) == 1
    print("test_in_tiep: PASS")


if __name__ == "__main__":
    test_gui_lenh_in()
    test_xem_hang_doi()
    test_in_tiep()