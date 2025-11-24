class Kendaraan:
    # Class attribute
    bahan_bakar = "Bensin"

    # Constructor
    def __init__(self, merk, warna, tahun):
        # Instance attributes
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info(self):
        return f"{self.merk} berwarna {self.warna} keluaran tahun {self.tahun}"


# Membuat dua object kendaraan
mobil1 = Kendaraan("Toyota Avanza", "Hitam", 2020)
motor1 = Kendaraan("Honda Beat", "Merah", 2023)

# Mengakses instance attribute
print(mobil1.info())
print(motor1.info())

# Mengakses class attribute
print("Bahan Bakar (via class):", Kendaraan.bahan_bakar)
print("Bahan Bakar (via objek):", mobil1.bahan_bakar)
