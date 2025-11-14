class Pembayaran:
    def proses(self):
        return "Memproses pembayaran..."

class TransferBank(Pembayaran):
    def proses(self):
        return "Pembayaran melalui Transfer Bank diproses."

class OVO(Pembayaran):
    def proses(self):
        return "Pembayaran melalui OVO diproses."

class COD(Pembayaran):
    def proses(self):
        return "Pembayaran Cash On Delivery diproses."

# Fungsi umum
def proses_pembayaran(metode):
    print(metode.proses())

proses_pembayaran(TransferBank())
proses_pembayaran(OVO())
proses_pembayaran(COD())
