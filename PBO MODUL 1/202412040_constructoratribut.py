class Buku:
    # Class attribute
    perpustakaan = "Perpustakaan STITEK"

    # Constructor
    def __init__(self, judul, penulis, tahun):
        # Instance attributes
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info_buku(self):
        return f"Buku {self.judul} oleh {self.penulis} ({self.tahun})"

# Instansiasi object
buku1 = Buku("Cara cepat tidur", "Zaldy", 2025)
buku2 = Buku("entertaiment", "Agus", 1999)

print(buku1.info_buku())
print(buku2.info_buku())
print(f"Lokasi: {Buku.perpustakaan}")
