KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")
database_barang = []
set_id_terdaftar = set()

def tambah_barang():
    id_barang = input("ID Barang: ").strip()
    if id_barang in set_id_terdaftar:
        print("Error: ID Barang sudah terdaftar!")
        return

    nama = input("Nama Barang: ")
    print("Kategori:", KATEGORI_BARANG)
    kategori = input("Pilih Kategori: ")

    while True:
        try:
            harga = int(input("Harga: "))
            break
        except ValueError:
            print("Error: Harga harus berupa angka!")

    while True:
        try:
            stok = int(input("Stok: "))
            break
        except ValueError:
            print("Error: Stok harus berupa angka!")

    barang = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori
    }
    database_barang.append(barang)
    set_id_terdaftar.add(id_barang)
    print("Barang berhasil ditambahkan!")

def lihat_barang():
    print("\n--- DAFTAR BARANG ---")
    print(f"{'ID':<10} {'Nama':<15} {'Kategori':<12} {'Harga':<12} {'Stok':<6} {'Keterangan'}")
    for b in database_barang:
        ket = "Stok Menipis" if b["stok"] < 3 else "-"
        print(f"{b['id_barang']:<10} {b['nama']:<15} {b['kategori']:<12} {b['harga']:<12} {b['stok']:<6} {ket}")

def hapus_barang():
    id_hapus = input("Masukkan ID Barang yang akan dihapus: ").strip()
    for b in database_barang:
        if b.get("id_barang") == id_hapus:
            database_barang.remove(b)
            set_id_terdaftar.discard(id_hapus)
            print("Barang berhasil dihapus!")
            return
    print("Barang tidak ditemukan")

while True:
    print("\n=== MENU INVENTARIS MAJU JAYA ===")
    print("1. Tambah Barang")
    print("2. Lihat Semua Barang")
    print("3. Hapus Barang")
    print("4. Keluar")
    pilih = input("Pilih menu (1-4): ")

    if pilih == "1":
        tambah_barang()
    elif pilih == "2":
        lihat_barang()
    elif pilih == "3":
        hapus_barang()
    elif pilih == "4":
        print("Terima kasih, program selesai.")
        break
    else:
        print("Pilihan tidak valid!")
