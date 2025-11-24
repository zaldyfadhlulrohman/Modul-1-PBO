class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    def perkenalan(self):
        return f"Halo, saya {self.nama} dengan NIM {self.nim}"

# Pembuatan object
mhs1 = Mahasiswa("Zaldy Fadhlulrohman", "202412040")
mhs2 = Mahasiswa("Ahmad Taroki", "202412023")

print(mhs1.perkenalan())
print(mhs2.perkenalan())
