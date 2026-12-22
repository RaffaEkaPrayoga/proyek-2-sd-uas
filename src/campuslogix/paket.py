STATUS = ("Menunggu", "Dalam Antrean", "Dalam Pengiriman", "Terkirim", "Dibatalkan")


class Paket:
    __slots__ = ("pengirim", "penerima", "gedung_tujuan", "berat_kg", "status")

    def __init__(self, pengirim, penerima, gedung_tujuan, berat_kg, status="Menunggu"):
        self.pengirim = pengirim
        self.penerima = penerima
        self.gedung_tujuan = gedung_tujuan
        self.berat_kg = float(berat_kg)
        self.status = status

    def selesai(self):
        return self.status in ("Terkirim", "Dibatalkan")
