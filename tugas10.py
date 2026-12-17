#No1 Tuple

print("1.a Buatlah sebuah tuple bernama mahasiswa yang berisi 3 data diri Anda:(Nama, NIM, Prodi)!")
Mahasiswa = ("M. Efhandra Rizkyanwira", "2605060070", "Teknologi Informasi")
print(f"Nama: {Mahasiswa[0]}")
print(f"NIM: {Mahasiswa[1]}")
print(f"Prodi: {Mahasiswa[2]}")
print(" ")

print("1.b Tampilkan data NIM dan Prodi ke layar dengan cara mengakses indeksnya!")
print(f"Data Mahasiswa :\t {Mahasiswa}")
print(f"NIM: {Mahasiswa[1]}")
print(f"Prodi: {Mahasiswa[2]}")
print(" ")

print("1.c Coba jalankan kode mahasiswa[2] = Teknologi Informasi. Amati pesan error yang muncul, lalu jelaskan mengapa hal tersebut terjadi!")

# Mahasiswa[2] = "Teknologi Informasi"
# File "c:\Users\user\Desktop\mfjr_VSC_smstr.1\mfjr_tugas_10.py", line 16, in <module>
#     Mahasiswa[2] = "Teknologi Informasi"
#     ~~~^^^
# TypeError: 'tuple' object does not support item assignment

#Eror tersebut terjadi dikarenakan data Mahasiswa berjenis tuple yang bersifat(imuttable) atau tidak dapat diubah

print("1.d Buatlah sebuah Set bernama nilai_angka dari barisan angka berikut: 10, 4, 3, 2, 4, 10, 7, 5. Cetak nilai_angka ke layar dan jelaskan apa yang terjadi pada angka 10 dan 4 yang ditulis dua kali!")
data_sets = {10,4,3,2,4,10}
print(f"angka:\n {data_sets}")
# bisa dilihat pada output nya bahwa angka 4 dan 10 hanya muncul sekali karena pada data sets output yang ditampilkan akan diurutkan dan hanya ditampilkan satu kali per elemen
    

#No2 Manipulasi Dictionary

data_mahasiswa = {
    "NIM":"240101",
    "Nama":"Budi Santoso",
    "Prodi":"Teknologi Informasi"
}

print("2. Manipulasi Dictionary")
print("2.a Buatlah sebuah dictionary bernama data_mahasiswa dengan pasangan key-value berikut:")
print("    - nim: 240101 ")
print("    - nama: Budi Santoso")
print("    - prodi: Teknologi Informasi")

print(data_mahasiswa)
print(" ")

print("2.b Ubah nilai prodi menjadi Sastra Mesin sekaligus menambahkan key baru")
print("    angkatan dengan nilai 2026!")

print(f"data sebelum di ganti: {data_mahasiswa}")
data_mahasiswa.update({"Prodi":"Sastra Mesin"})
print(f"data setelah penggantian: {data_mahasiswa}")
print(" ")
print(f"data sebelum di tambah: {data_mahasiswa}")
data_mahasiswa.update({"Angkatan":2026})
print(f"data setelah di tambah: {data_mahasiswa}")
print(" ")

print("2.c Hapus data nim, lalu tampilkan hasil akhir dictionary ke layar!")
print(f"data sebelum dihapus: {data_mahasiswa}")
del data_mahasiswa["NIM"]
print(f"Hasil akhir dictionary: {data_mahasiswa}")


#No3 Perulangan pada Dictionary

# a. Membuat dictionary 'keranjang'
keranjang = {"apel": 5000, "pisang": 3000, "jeruk": 7000, "anggur": 15000}

total_belanja = 0 # Menyiapkan variabel untuk menghitung total belanja

# b. Perulangan untuk menampilkan setiap barang dan harganya
for buah, harga in keranjang.items():
    print(f"Harga {buah}: Rp {harga}")
    total_belanja += harga  # Menjumlahkan total belanja

# c. Menampilkan total belanja
print(f"Total belanja: Rp {total_belanja}")

