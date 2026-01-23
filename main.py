import os
from keuangan_pkg.models import Pemasukan, Pengeluaran, SaldoTidakCukupError
from keuangan_pkg.layanan import load_transaksi, save_transaksi, hitung_saldo, tampilkan_riwayat

# Path ke file database
DATA_DIR = 'data'
TRANS_FILE = os.path.join(DATA_DIR, 'transaksi.txt')

# Buat direktori data jika belum ada
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Load transaksi saat program mulai
transaksi_list = load_transaksi(TRANS_FILE)

def menu_utama():
    while True:
        print("\n=== Sistem Manajemen Keuangan Pribadi ===".center(50))
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Riwayat Transaksi")
        print("4. Lihat Saldo Saat Ini")
        print("5. Keluar")
        
        print("Powered by FachrulArf @2026".center(50))
        try:
            pilihan = int(input("Pilih menu (1-5): "))
            if pilihan == 1:
                tambah_pemasukan()
            elif pilihan == 2:
                tambah_pengeluaran()
            elif pilihan == 3:
                tampilkan_riwayat(transaksi_list)
            elif pilihan == 4:
                saldo = hitung_saldo(transaksi_list)
                print(f"Saldo saat ini: Rp {saldo:,.2f}")
            elif pilihan == 5:
                save_transaksi(transaksi_list, TRANS_FILE)
                print("Data disimpan. Program keluar.")
                break
            else:
                raise ValueError("Pilihan tidak valid.")
        except ValueError as ve:
            print(f"Input salah: {ve}. Silakan coba lagi.")
        except SaldoTidakCukupError as se:
            print(f"Kesalahan: {se}")
        except Exception as e:
            print(f"Terjadi kesalahan tak terduga: {e}")
        finally:
            print("Kembali ke menu utama.")

def tambah_pemasukan():
    try:
        jumlah = float(input("Masukkan jumlah pemasukan (Rp): "))
        deskripsi = input("Masukkan deskripsi: ").title()  # Manipulasi string: title case
        if jumlah <= 0:
            raise ValueError("Jumlah harus positif.")
        transaksi = Pemasukan(jumlah, deskripsi)
        transaksi_list.append(transaksi)
        print("Pemasukan berhasil ditambahkan.")
    except ValueError as ve:
        print(f"Input salah: {ve}")
    finally:
        save_transaksi(transaksi_list, TRANS_FILE)  # Simpan setelah tambah

def tambah_pengeluaran():
    saldo_sekarang = hitung_saldo(transaksi_list)
    try:
        jumlah = float(input("Masukkan jumlah pengeluaran (Rp): "))
        deskripsi = input("Masukkan deskripsi: ").title()  # Manipulasi string: title case
        if jumlah <= 0:
            raise ValueError("Jumlah harus positif.")
        if jumlah > saldo_sekarang:
            raise SaldoTidakCukupError(f"Saldo tidak cukup. Saldo saat ini: Rp {saldo_sekarang:,.2f}")
        transaksi = Pengeluaran(jumlah, deskripsi)
        transaksi_list.append(transaksi)
        print("Pengeluaran berhasil ditambahkan.")
    except ValueError as ve:
        print(f"Input salah: {ve}")
    finally:
        save_transaksi(transaksi_list, TRANS_FILE)  # Simpan setelah tambah

if __name__ == "__main__":
    menu_utama()