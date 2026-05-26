# ==============================
# PROJECT KKA
# Aplikasi Data Nilai Siswa
# ==============================

data_siswa = []


# FUNCTION TAMBAH SISWA
def tambah_siswa():
    print("\n=== INPUT DATA SISWA ===")

    nama = input("Masukkan nama siswa : ")

    try:
        nilai = float(input("Masukkan nilai siswa : "))

        # MENENTUKAN GRADE
        if nilai >= 90:
            grade = "A"
        elif nilai >= 80:
            grade = "B"
        elif nilai >= 70:
            grade = "C"
        elif nilai >= 60:
            grade = "D"
        else:
            grade = "E"

        siswa = {
            "nama": nama,
            "nilai": nilai,
            "grade": grade
        }

        data_siswa.append(siswa)

        print("Data berhasil ditambahkan!")

    except:
        print("Input nilai harus angka!")


# FUNCTION TAMPILKAN DATA
def tampilkan_data():
    print("\n=== DATA NILAI SISWA ===")

    if len(data_siswa) == 0:
        print("Belum ada data siswa.")
    else:
        nomor = 1

        for siswa in data_siswa:
            print(f"""
Data Ke-{nomor}
Nama  : {siswa['nama']}
Nilai : {siswa['nilai']}
Grade : {siswa['grade']}
-------------------------
""")
            nomor += 1


# FUNCTION HITUNG RATA-RATA
def hitung_rata_rata():
    print("\n=== RATA-RATA NILAI ===")

    if len(data_siswa) == 0:
        print("Belum ada data siswa.")
    else:
        total = 0

        for siswa in data_siswa:
            total += siswa["nilai"]

        rata_rata = total / len(data_siswa)

        print(f"Total siswa : {len(data_siswa)}")
        print(f"Rata-rata   : {rata_rata}")


# FUNCTION HAPUS DATA
def hapus_data():
    tampilkan_data()

    if len(data_siswa) > 0:
        try:
            index = int(input("Masukkan nomor data yang ingin dihapus : "))

            if index <= len(data_siswa):
                data_siswa.pop(index - 1)
                print("Data berhasil dihapus!")
            else:
                print("Nomor tidak tersedia!")

        except:
            print("Input harus angka!")


# MENU UTAMA
while True:
    print("""
==============================
APLIKASI DATA NILAI SISWA
==============================

1. Tambah Data Siswa
2. Tampilkan Data
3. Hitung Rata-Rata
4. Hapus Data
5. Keluar

==============================
""")

    pilihan = input("Pilih menu : ")

    # IF ELSE
    if pilihan == "1":
        tambah_siswa()

    elif pilihan == "2":
        tampilkan_data()

    elif pilihan == "3":
        hitung_rata_rata()

    elif pilihan == "4":
        hapus_data()

    elif pilihan == "5":
        print("Program selesai.")
        break

    else:
        print("Menu tidak tersedia!")