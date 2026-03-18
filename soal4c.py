import unittest

# ====== FUNGSI KALKULATOR ======
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol")
    return a / b

def modulus(a, b):
    if b == 0:
        raise ValueError("Tidak bisa modulus dengan nol")
    return a % b

def pangkat(a, b):
    return a ** b

def bagi_bulat(a, b):
    if b == 0:
        raise ValueError("Tidak bisa pembagian bulat dengan nol")
    return a // b


# ====== KALKULATOR ======
def jalankan_kalkulator():
    while True:
        print("\n=== Kalkulator ===")
        print("1. Tambah (+)")
        print("2. Kurang (-)")
        print("3. Kali (*)")
        print("4. Bagi (/)")
        print("5. Modulus (%)")
        print("6. Pangkat (**)")
        print("7. Bagi Bulat (//)")
        print("Ketik 'kembali' untuk ke menu utama")

        pilihan = input("Pilih operasi: ")

        if pilihan.lower() == "kembali":
            break

        try:
            a = float(input("Masukkan angka pertama: "))
            b = float(input("Masukkan angka kedua: "))

            if pilihan == "1":
                print("Hasil:", tambah(a, b))
            elif pilihan == "2":
                print("Hasil:", kurang(a, b))
            elif pilihan == "3":
                print("Hasil:", kali(a, b))
            elif pilihan == "4":
                print("Hasil:", bagi(a, b))
            elif pilihan == "5":
                print("Hasil:", modulus(a, b))
            elif pilihan == "6":
                print("Hasil:", pangkat(a, b))
            elif pilihan == "7":
                print("Hasil:", bagi_bulat(a, b))
            else:
                print("Pilihan tidak valid!")

        except ValueError as e:
            print("Terjadi kesalahan:", e)


# ====== UNIT TEST ======
class TestCalculator(unittest.TestCase):

    def test_tambah_positif(self):
        self.assertEqual(tambah(3, 7), 10)

    def test_tambah_negatif(self):
        self.assertEqual(tambah(-3, -1), -4)

    def test_tambah_campuran(self):
        self.assertEqual(tambah(-1, 3), 2)

    def test_kurang_positif(self):
        self.assertEqual(kurang(5, 3), 2)

    def test_kurang_negatif(self):
        self.assertEqual(kurang(-3, -7), 4)

    def test_kurang_campuran(self):
        self.assertEqual(kurang(-3, 7), -10)

    def test_kali_positif(self):
        self.assertEqual(kali(4, 3), 12)

    def test_kali_negatif(self):
        self.assertEqual(kali(-2, -3), 6)

    def test_kali_campuran(self):
        self.assertEqual(kali(-3, 3), -9)

    def test_bagi_positif(self):
        self.assertEqual(bagi(10, 2), 5)

    def test_bagi_negatif(self):
        self.assertEqual(bagi(-10, -2), 5)

    def test_bagi_campuran(self):
        self.assertEqual(bagi(-20, 5), -4)

    def test_modulus(self):
        self.assertEqual(modulus(10, 3), 1)

    def test_pangkat(self):
        self.assertEqual(pangkat(2, 3), 8)

    def test_bagi_bulat(self):
        self.assertEqual(bagi_bulat(10, 3), 3)

    def test_bagi_nol(self):
        with self.assertRaises(ValueError):
            bagi(5, 0)


# ====== MENU UTAMA LOOP ======
def menu_utama():
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Kalkulator")
        print("2. Unit Test")
        print("Ketik 'selesai' untuk keluar")

        pilihan = input("Pilih menu: ")

        if pilihan.lower() == "selesai":
            print("Program selesai. Terima kasih!")
            break

        elif pilihan == "1":
            jalankan_kalkulator()

        elif pilihan == "2":
            print("Menjalankan unit test...\n")
            unittest.main(exit=False)

        else:
            print("Pilihan tidak valid!")


# ====== MAIN ======
if __name__ == "__main__":
    menu_utama()