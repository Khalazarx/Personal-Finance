from abc import ABC, abstractmethod
from datetime import datetime

class Transaksi(ABC):
    def __init__(self, jumlah, deskripsi):
        self.timestamp = datetime.now()
        self.jumlah = jumlah
        self.deskripsi = deskripsi
    
    @abstractmethod
    def efek_saldo(self):
        """Abstract method untuk efek pada saldo (polymorphism)."""
        pass
    
    @abstractmethod
    def deskripsi_detail(self):
        """Abstract method untuk deskripsi rinci (overriding di subclass)."""
        pass

class Pemasukan(Transaksi):
    def efek_saldo(self):
        return self.jumlah  # Override: tambah saldo
    
    def deskripsi_detail(self):
        return f"Pemasukan: {self.deskripsi} sebesar Rp {self.jumlah:,.2f} pada {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"

class Pengeluaran(Transaksi):
    def efek_saldo(self):
        return -self.jumlah  # Override: kurangi saldo
    
    def deskripsi_detail(self):
        return f"Pengeluaran: {self.deskripsi} sebesar Rp {self.jumlah:,.2f} pada {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"

class SaldoTidakCukupError(Exception):
    """Custom exception untuk saldo tidak cukup."""
    pass
