
import unittest
import app


class TestGuiLenhIn(unittest.TestCase):

    def setUp(self):
        app.hang_doi.clear()

    def test_gui_lenh_hop_le(self):
        self.assertTrue(app.gui_lenh_in("SV01", 5))
        self.assertEqual(len(app.hang_doi), 1)

    def test_khong_cho_phep_trung_ma_sv(self):
        app.gui_lenh_in("SV01", 5)
        self.assertFalse(app.gui_lenh_in("SV01", 3))

    def test_so_trang_khong_hop_le(self):
        self.assertFalse(app.gui_lenh_in("SV02", 0))
        self.assertFalse(app.gui_lenh_in("SV03", 21))


if __name__ == "__main__":
    unittest.main()
