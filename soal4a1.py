from pathlib import Path

contents = input ("masukkan nama anda: ")

path = Path('guest.txt')

path.write_text(contents)

print("Nama berhasil disimpan ke dalam file guest.txt")







# meminta pengguna memasukkan nama
#nama = input("Masukkan nama Anda: ")

# menulis nama ke dalam file guest.txt
#with open("guest.txt", "w") as file:
#    file.write(nama)

#print("Nama berhasil disimpan ke dalam file guest.txt")