import app


def test_xem_hang_doi():
    app.hang_doi.clear()
    assert app.xem_hang_doi() == 0

    app.gui_lenh_in("SV01", 5)
    app.gui_lenh_in("SV02", 10)
    assert app.xem_hang_doi() == 15
    print("test_xem_hang_doi: PASS")


test_xem_hang_doi()
