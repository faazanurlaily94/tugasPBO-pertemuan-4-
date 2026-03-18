from pathlib import Path

print("--- Buku Tamu Digital ---")
print("Masukkan nama tamu (ketik 'keluar' untuk berhenti)")

while True:
    nama = input("Masukkan nama anda: ")
    if nama.lower() == "keluar":
        break
    with open("guest.book.txt", "a") as file:
        file.write(nama + "\n")

print("Semua nama telah disimpan ke guest_book.txt")






# print("--- Buku Tamu Digital ---")
# print("(Ketik 'keluar' untuk berhenti)")

# while True:
#     name = input("\nMasukkan nama Anda: ")
    
#     if name.lower() == 'keluar':
#         break
    
#     with open('guest_book.txt', 'a') as file_object:
#         file_object.write(f"{name}\n")
    
#     print(f"Halo {name}, nama Anda telah dicatat.")