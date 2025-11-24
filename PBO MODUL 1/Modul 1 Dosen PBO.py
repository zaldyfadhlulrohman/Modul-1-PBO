class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

# Membuat object dari class Dosen
dosen1 = Dosen("Ir. Abadi Nugroho, S.kom., M.kom.", "12345678")
dosen2 = Dosen("Lapu Tombilayuk, S.Kom., M.T.","87654321")


# Menampilkan output
print("Data Dosen:")
print("Nama :", dosen1.nama)
print("NIDN :", dosen1.nidn)
print("Nama :", dosen2.nama)
print("NIDN :", dosen2.nidn)
class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah):
        print(f"Dosen {self.nama} mengajar mata kuliah {mata_kuliah}.")
# Membuat dua object dosen
dosen1 = Dosen("Ir. Abadi Nugroho, S.kom., M.kom.", "12345678")
dosen2 = Dosen("Lapu Tombilayuk, S.Kom., M.T.","87654321")

# Pemanggilan method
dosen1.ajar_mata_kuliah("Pemrograman Python")
dosen2.ajar_mata_kuliah("Sistem Operasi")
