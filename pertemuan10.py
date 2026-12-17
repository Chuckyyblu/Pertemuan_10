#Program 10.1 Tuples dan sets
#List
#menggunakan kurung siku
data_list = [10, 2, 4, 3, 2]        # sifatnya berurutan, namun dapat dirubah
print("Data List:", data_list) 

#Tuples
data_tuples = (7, 8, 10, 11)
print("Data Tuples:", data_tuples)
print("Elemen indeks ke-1 pada Tuples:", data_tuples[1])

#Sets
data_sets = {10, 4, 3, 2, 7, 6, 5}
print("Data Sets:", data_sets)

# Program 10.2: Dictionary 
# 1. List
data_list = ['ucup', 'rendi', 'salsa']
print("Akses List indeks ke-0:", data_list[0])
# 2. Dictionary
data_dict = {
    'key': 'value',
    'cp': 'ucup',
    'rd': 'rendi',
    'sl': 'salsa',
    'nmbr': 100,
    'list': data_list
}
print("Akses dictionary :", data_dict['cp']) 
print("Akses dictionary :", data_dict['nmbr'])
print("Akses dictionary :", data_dict['list'])

#Pada List, kita menggunakan elemen menggunakan indeks angka, contohnya: ( 0, 1, 2).
#Sedangkan pada Dictionary, kita menggunakan elemen menggunakan key atau kata kunci
#yang berupa teks atau string contohnya: ('cp', 'nmbr').


#Program 10.3 Operasi Dictionary 
#OPERASI DICTIONARY
data_dict = {
    "cup":"ucup surucup",
    "pet":"opet saripet",
    "ndo":"nando surando"
}

#Panjang Dictionary
data_dict = {
    "cup":"ucup surucup",
    "pet":"opet saripet",
    "ndo":"nando surando",
    "cdt": "Codottorrto"
}

#Panjang Dictionary
LENDICT = len(data_dict)
print(f"PANJANG DICTIONARY: {LENDICT}")

#Mengecek key exist atau tidak
KEY = "pet"
CHECKKEY = KEY in data_dict
print(f"apakah {KEY} ada di data_dict: {CHECKKEY}")

#Mengakses value (read) dengan get
print(data_dict["cup"])
print(data_dict.get("cup"))
print(data_dict.get("kis","key tidak ditemukan")) #check key dengan massage

#Mengupdate data
data_dict["cup"] = "ucup si ganteng"
print(data_dict)
data_dict["de"] = "ade si adik"
print(data_dict)

data_dict.update({"cup":"ucup surucup"})
print(data_dict)
data_dict.update({"iwn":"iwan mang keren"}) #akan di tambah jika belum ada key
print(data_dict)

#Menghapus data
del data_dict["iwn"]
print(data_dict)


#Program 10.4 Looping Dictionary 
# Program Looping Dictionary

kawan_kawan = {
    "wowo": "Prabowo Presiden Kita",
    "Prabowo": "Codottoreto",  # Menambahkan koma yang kurang
    "Codottoreto": "Geyhan",
    "Geyhan": "bung towel"
}

# 1. Looping pertama 
# for inisialisasi in dict
#   print (inisialisasi)
print("--- 1. Looping Key secara Langsung ---")
for Circle in kawan_kawan:
    print(Circle)

for key, value in kawan_kawan.items():
    print(f"Teman  {key} → adalah : {value}")
    


# Membuat dictionary dengan data Hell
data_666 = {
    "nama": "Satan",
    "prodi": "Sihir Api Hitam",
    "fakultas": "Neraka Tingkat Tinggi",
    "semester": 42,
    "biaya_Darah": 10000000 
}

# 1. Looping biasa (hanya mengambil key)
print("=== 1. Looping Key ===")
for key in data_666:
    print(key)

print("\n=== 2. Looping Keys menggunakan .keys() ===")
keys = data_666.keys()
print(keys)
for key in data_666.keys():
    print(data_666.get(key))

print("\n=== 3. Looping Values menggunakan .values() ===")
values = data_666.values()
print(values)
for value in data_666.values():
    print(value)

print("\n=== 4. Looping Items (Key dan Value) menggunakan .items() ===")
items = data_666.items()
print(items)

# Menampilkan tuple (key, value)
for item in data_666.items():
    print(item)

# Menampilkan key dan value dengan format f-string yang rapi
print("\n--- Format Output Data Universitas Hell Feast ---")
for key, value in data_666.items():
    print(f"{key:<12} | ialah: {value}")