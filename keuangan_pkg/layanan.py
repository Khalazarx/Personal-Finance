import os
from datetime import datetime
from .models import Pemasukan, Pengeluaran

def load_transaksi(file_path):
    """Load transaksi dari file menggunakan generator yield."""
    transaksi_list = []
    if os.path.exists(file_path):
        for line in baca_transaksi_dari_file(file_path):
            if line:
                timestamp_str, jenis, jumlah_str, deskripsi = line
                timestamp = datetime.fromisoformat(timestamp_str)
                jumlah = float(jumlah_str)
                if jenis == 'Pemasukan':
                    transaksi = Pemasukan(jumlah, deskripsi)
                elif jenis == 'Pengeluaran':
                    transaksi = Pengeluaran(jumlah, deskripsi)
                else:
                    continue
                transaksi.timestamp = timestamp  # Set timestamp dari file
                transaksi_list.append(transaksi)
    return transaksi_list

def baca_transaksi_dari_file(file_path):
    """Generator menggunakan yield untuk membaca file line by line."""
    with open(file_path, 'r') as f:
        for line in f:
            yield line.strip().split('|')

def save_transaksi(transaksi_list, file_path):
    """Simpan transaksi ke file."""
    with open(file_path, 'w') as f:
        for trans in transaksi_list:
            f.write(f"{trans.timestamp.isoformat()}|{trans.__class__.__name__}|{trans.jumlah}|{trans.deskripsi}\n")

def hitung_saldo(transaksi_list):
    """Hitung saldo dari list objects."""
    return sum(trans.efek_saldo() for trans in transaksi_list)

def tampilkan_riwayat(transaksi_list):
    """Tampilkan riwayat dengan format rapi (manipulasi string)."""
    if not transaksi_list:
        print("Tidak ada transaksi.")
        return
    print("\n=== Riwayat Transaksi ===".center(50))
    for trans in transaksi_list:
        print(trans.deskripsi_detail().center(50))  # Center untuk rapi
    saldo = hitung_saldo(transaksi_list)
    print(f"\nSaldo Akhir: Rp {saldo:,.2f}".center(50))