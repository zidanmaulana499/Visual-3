# crud_penjualan.py
# Modul CRUD untuk tabel supplier, produk, pelanggan, transaksi di database 'penjualan'
import mysql.connector
from mysql.connector import Error

class CRUDPenjualan:
    def __init__(self,
                 host='localhost',
                 user='root',
                 password='',
                 database='penjualan'):
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
            )
        except Error as e:
            raise RuntimeError(f"Gagal koneksi ke DB: {e}")

    # ---------- SUPPLIER (sudah ada) ----------
    def simpanSupplier(self, id_supplier, nama_supplier, alamat_supplier, no_telp, nama_barang_supply, kode_produk):
        cur = self.conn.cursor()
        sql = ("INSERT INTO supplier "
               "(id_supplier, nama_supplier, alamat_supplier, no_telp, nama_barang_supply, kode_produk) "
               "VALUES (%s, %s, %s, %s, %s, %s)")
        cur.execute(sql, (id_supplier, nama_supplier, alamat_supplier, no_telp, nama_barang_supply, kode_produk))
        self.conn.commit()
        cur.close()

    def ubahSupplier(self, id_supplier, nama_supplier, alamat_supplier, no_telp, nama_barang_supply, kode_produk):
        cur = self.conn.cursor()
        sql = ("UPDATE supplier SET nama_supplier=%s, alamat_supplier=%s, no_telp=%s, "
               "nama_barang_supply=%s, kode_produk=%s WHERE id_supplier=%s")
        cur.execute(sql, (nama_supplier, alamat_supplier, no_telp, nama_barang_supply, kode_produk, id_supplier))
        self.conn.commit()
        cur.close()

    def hapusSupplier(self, id_supplier):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM supplier WHERE id_supplier=%s", (id_supplier,))
        self.conn.commit()
        cur.close()

    def dataSupplier(self):
        cur = self.conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM supplier ORDER BY id_supplier ASC")
        rows = cur.fetchall()
        cur.close()
        return rows

    def cariSupplier(self, param):
        sql = ("SELECT * FROM supplier WHERE id_supplier LIKE %s OR nama_supplier LIKE %s "
               "OR alamat_supplier LIKE %s OR no_telp LIKE %s OR nama_barang_supply LIKE %s OR kode_produk LIKE %s")
        like = f"%{param}%"
        cur = self.conn.cursor(dictionary=True)
        cur.execute(sql, (like, like, like, like, like, like))
        rows = cur.fetchall()
        cur.close()
        return rows

    # ---------- PRODUK ----------
    def simpanProduk(self, kode_produk, nama_produk, varian, harga, stok, kode_supplier):
        cur = self.conn.cursor()
        sql = ("INSERT INTO produk (kode_produk, nama_produk, varian, harga, stok, kode_supplier) "
               "VALUES (%s, %s, %s, %s, %s, %s)")
        cur.execute(sql, (kode_produk, nama_produk, varian, harga, stok, kode_supplier))
        self.conn.commit()
        cur.close()

    def ubahProduk(self, kode_produk, nama_produk, varian, harga, stok, kode_supplier):
        cur = self.conn.cursor()
        sql = ("UPDATE produk SET nama_produk=%s, varian=%s, harga=%s, stok=%s, kode_supplier=%s "
               "WHERE kode_produk=%s")
        cur.execute(sql, (nama_produk, varian, harga, stok, kode_supplier, kode_produk))
        self.conn.commit()
        cur.close()

    def hapusProduk(self, kode_produk):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM produk WHERE kode_produk=%s", (kode_produk,))
        self.conn.commit()
        cur.close()

    def dataProduk(self):
        cur = self.conn.cursor(dictionary=True)
        cur.execute("SELECT p.*, s.nama_supplier FROM produk p LEFT JOIN supplier s ON p.kode_supplier = s.id_supplier ORDER BY p.kode_produk ASC")
        rows = cur.fetchall()
        cur.close()
        return rows

    def cariProduk(self, param):
        like = f"%{param}%"
        sql = ("SELECT * FROM produk WHERE kode_produk LIKE %s OR nama_produk LIKE %s OR varian LIKE %s OR kode_supplier LIKE %s")
        cur = self.conn.cursor(dictionary=True)
        cur.execute(sql, (like, like, like, like))
        rows = cur.fetchall()
        cur.close()
        return rows

    # ---------- PELANGGAN ----------
    def simpanPelanggan(self, kode_pelanggan, nama_pelanggan, alamat_pelanggan):
        cur = self.conn.cursor()
        sql = ("INSERT INTO pelanggan (kode_pelanggan, nama_pelanggan, alamat_pelanggan) "
               "VALUES (%s, %s, %s)")
        cur.execute(sql, (kode_pelanggan, nama_pelanggan, alamat_pelanggan))
        self.conn.commit()
        cur.close()

    def ubahPelanggan(self, kode_pelanggan, nama_pelanggan, alamat_pelanggan):
        cur = self.conn.cursor()
        sql = ("UPDATE pelanggan SET nama_pelanggan=%s, alamat_pelanggan=%s WHERE kode_pelanggan=%s")
        cur.execute(sql, (nama_pelanggan, alamat_pelanggan, kode_pelanggan))
        self.conn.commit()
        cur.close()

    def hapusPelanggan(self, kode_pelanggan):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM pelanggan WHERE kode_pelanggan=%s", (kode_pelanggan,))
        self.conn.commit()
        cur.close()

    def dataPelanggan(self):
        cur = self.conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM pelanggan ORDER BY kode_pelanggan ASC")
        rows = cur.fetchall()
        cur.close()
        return rows

    def cariPelanggan(self, param):
        like = f"%{param}%"
        sql = ("SELECT * FROM pelanggan WHERE kode_pelanggan LIKE %s OR nama_pelanggan LIKE %s OR alamat_pelanggan LIKE %s")
        cur = self.conn.cursor(dictionary=True)
        cur.execute(sql, (like, like, like))
        rows = cur.fetchall()
        cur.close()
        return rows

    # ---------- TRANSAKSI (opsional, dasar) ----------
    def simpanTransaksi(self, kode_transaksi, tanggal_transaksi, kode_pelanggan, total_belanja, diskon, total_bayar):
        cur = self.conn.cursor()
        sql = ("INSERT INTO transaksi (kode_transaksi, tanggal_transaksi, kode_pelanggan, total_belanja, diskon, total_bayar) "
               "VALUES (%s, %s, %s, %s, %s, %s)")
        cur.execute(sql, (kode_transaksi, tanggal_transaksi, kode_pelanggan, total_belanja, diskon, total_bayar))
        self.conn.commit()
        cur.close()

    def dataTransaksi(self):
        cur = self.conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM transaksi ORDER BY kode_transaksi ASC")
        rows = cur.fetchall()
        cur.close()
        return rows

    # ---------- UTIL ----------
    def close(self):
        try:
            self.conn.close()
        except:
            pass
