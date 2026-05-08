import hashlib

# Fungsi untuk membuat hash MD5 dari sebuah string
def buat_hash_md5(data):
    return hashlib.md5(data.encode()).hexdigest()

print("--- FASE 1: PENYIMPANAN DATA AWAL ---")
nama_awal = input("Masukkan Nama       : ")
email_awal = input("Masukkan Email      : ")
no_hp_awal = input("Masukkan Nomor HP   : ")

string_data_awal = nama_awal + email_awal + no_hp_awal
hash_awal = buat_hash_md5(string_data_awal)
print("[INFO] Data awal berhasil disimpan di sistem.\n")

print("--- FASE 2: PENGECEKAN DATA BARU ---")
nama_baru = input("Masukkan Nama       : ")
email_baru = input("Masukkan Email      : ")
no_hp_baru = input("Masukkan Nomor HP   : ")

string_data_baru = nama_baru + email_baru + no_hp_baru
hash_baru = buat_hash_md5(string_data_baru)

print("\n--- FASE 3: HASIL VERIFIKASI ---")
print(f"Hash Lama (Awal) : {hash_awal}")
print(f"Hash Baru (Kini) : {hash_baru}")

print("\n[STATUS PERUBAHAN DATA]")
if hash_awal == hash_baru:
    print("-> AMAN: Data profil TIDAK PERNAH berubah atau dimodifikasi.")
else:
    print("-> PERINGATAN: Data profil TELAH BERUBAH atau dimodifikasi!")
