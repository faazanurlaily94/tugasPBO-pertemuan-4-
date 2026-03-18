try:
    # meminta pengguna memasukkan dua angka
    angka1 = input("Masukkan angka pertama: ")
    angka2 = input("Masukkan angka kedua: ")

    # mengubah input menjadi integer
    angka1 = int(angka1)
    angka2 = int(angka2)

    # menjumlahkan angka
    hasil = angka1 + angka2

    print("Hasil penjumlahan:", hasil)

    
except ValueError:
    print("Terjadi kesalahan! Silakan masukkan angka yang benar.")