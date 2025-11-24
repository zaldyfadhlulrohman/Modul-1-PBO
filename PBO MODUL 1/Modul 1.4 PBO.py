class ManajerInventori:
    def __init__(self):
        self.inventori = {}

    def tambah_barang(self, nama_barang, jumlah):
        if jumlah > 0:
            if nama_barang in self.inventori:
                self.inventori[nama_barang] += jumlah
            else:
                self.inventori[nama_barang] = jumlah
            print(f"Berhasil menambah {jumlah} {nama_barang}.")
        else:
            print("Jumlah harus lebih dari 0.")

    def hapus_barang(self, nama_barang, jumlah):
        if nama_barang in self.inventori:
            if 0 < jumlah <= self.inventori[nama_barang]:
                self.inventori[nama_barang] -= jumlah
                print(f"Berhasil mengurangi {jumlah} {nama_barang}.")
                if self.inventori[nama_barang] == 0:
                    del self.inventori[nama_barang]
            else:
                print("Jumlah pengurangan tidak valid.")
        else:
            print("Barang tidak ditemukan dalam inventori.")

    def lihat_inventori(self):
        if not self.inventori:
            print("Inventori kosong.")
        else:
            print("=== Daftar Inventori ===")
            for barang, stok in self.inventori.items():
                print(f"{barang}: {stok}")


# Demonstrasi (Testing)
manager = ManajerInventori()

manager.tambah_barang("Kertas A4", 50)
manager.tambah_barang("Pulpen", 20)
manager.tambah_barang("Kertas A4", 25)

manager.hapus_barang("Pulpen", 5)
manager.hapus_barang("Kertas A4", 30)

manager.lihat_inventori()
