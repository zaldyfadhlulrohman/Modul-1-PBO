class Mahasiswa:
    universitas = "STITIEK Bontang"
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    def perkenalan_diri(self):
        print(f"Hello, nama saya {self.nama} dari jurusan {self.jurusan}.")
        print(f"Saya kuliah di {self.universitas} dengan IPK saat ini {self.ipk}.\n")

    def update_ipk(self, ipk_baru):
        print(f"IPK {self.nama} diupdate dari {self.ipk} ke {ipk_baru}\n")
        self.ipk = ipk_baru
        
    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0: 
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        elif self.ipk >= 1.0:
            return "Tidak Lulus"

# --- DEMONSTRASI ---
m1 = Mahasiswa("Zaldy", "202412040", "Informatika", 3.2)
m2 = Mahasiswa("Wasa", "202412001", "Sistem Informasi", 3.7)
m3 = Mahasiswa("Windah", "20240009", "Teknik Elektro", 1.4)

m1.perkenalan_diri()
m2.perkenalan_diri()
m3.perkenalan_diri()

m1.update_ipk(2.6)
m2.update_ipk(3.8)
m3.update_ipk(1.8)

print("Predikat Kelulusan:")
print(m1.nama, "=", m1.predikat_kelulusan())
print(m2.nama, "=", m2.predikat_kelulusan())
print(m3.nama, "=", m3.predikat_kelulusan())
