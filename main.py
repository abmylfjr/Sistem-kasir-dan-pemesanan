# ==========================================
# SISTEM KASIR DAN PEMESANAN MAKANAN
# ==========================================

# BAGIAN 1: DATA MENU (List of Tuples)
menu = [
    ("Nasi Goreng", 15000),
    ("Mie Goreng", 12000),
    ("Ayam Geprek", 18000),
    ("Es Teh", 5000),
    ("Jus Jeruk", 8000),
    ("Es Kopi", 10000),
    ("Bakso", 20000),
    ("Martabak", 25000),
    ("Rendang", 30000),
    ("Sate Ayam", 22000)
]


# BAGIAN 2: FUNGSI MENAMPILKAN MENU
def tampilkan_menu(daftar):
    print("\n========== DAFTAR MENU ==========")
    for i in range(len(daftar)):
        print(i + 1, ".", daftar[i][0], "- Rp", daftar[i][1])
    print("---------------------------------")


# BAGIAN 3: FUNGSI SEARCHING (Linear Search)
def cari_menu(kata_kunci):
    print("\n--- HASIL PENCARIAN:", kata_kunci, "---")
    ditemukan = False

    for i in range(len(menu)):
        if kata_kunci.lower() in menu[i][0].lower():
            print(i + 1, ".", menu[i][0], "- Rp", menu[i][1])
            ditemukan = True

    if not ditemukan:
        print("Menu tidak ditemukan.")


# BAGIAN 4: FUNGSI SORTING (Bubble Sort Termurah)
def urutkan_harga_termurah():
    hasil = menu.copy()
    n = len(hasil)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if hasil[j][1] > hasil[j + 1][1]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]

    tampilkan_menu(hasil)


# BAGIAN 5: FUNGSI PERHITUNGAN (Total & Diskon)
def hitung_total(pesanan):
    total = 0
    for item in pesanan:
        subtotal = item[1] * item[2]
        total = total + subtotal
    return total


def hitung_diskon(total):
    if total >= 50000:
        diskon = total * 10 // 100
    else:
        diskon = 0
    return diskon


# BAGIAN 6: FUNGSI FILE I/O (Simpan Riwayat ke File .txt)
def simpan_riwayat(nama_pelanggan, total_bayar):
    with open("riwayat_kasir.txt", "a") as file:
        file.write("Pelanggan: " + nama_pelanggan + " | Total Bayar: Rp " + str(total_bayar) + "\n")


# BAGIAN 7: FUNGSI PEMBAYARAN & CETAK STRUK
def proses_bayar_dan_struk(nama_pelanggan, pesanan):
    total = hitung_total(pesanan)
    diskon = hitung_diskon(total)
    total_bayar = total - diskon

    print("\nTotal yang harus dibayar: Rp", total_bayar)

    # Validasi pembayaran dengan Exception Handling
    uang_tunai = 0
    pertama = True

    while uang_tunai < total_bayar:
        try:
            if pertama:
                tambahan = int(input("Masukkan uang tunai pelanggan: Rp "))
            else:
                tambahan = int(input("Masukkan tambahan uang: Rp "))
        except ValueError:
            print("Error: Nominal uang harus berupa angka!")
            continue

        if tambahan <= 0:
            print("Nominal harus lebih dari 0!")
            continue

        uang_tunai = uang_tunai + tambahan
        pertama = False

        if uang_tunai < total_bayar:
            print("\nUang kurang! Kekurangan Rp", total_bayar - uang_tunai)
            pilih = ""
            while pilih != "1" and pilih != "2":
                print("1. Tambah uang (bayar kekurangan)")
                print("2. Batalkan pesanan (kembali)")
                pilih = input("Pilih opsi: ")
                if pilih != "1" and pilih != "2":
                    print("Pilihan tidak valid! Masukkan 1 atau 2.")

            if pilih == "2":
                print("Pembayaran dibatalkan. Pesanan dihapus.")
                if uang_tunai > 0:
                    print("Kembalikan uang pelanggan: Rp", uang_tunai)
                return False

    kembalian = uang_tunai - total_bayar

    print("\n========== STRUK PEMBELIAN ==========")
    print("Nama pelanggan :", nama_pelanggan)
    print("-------------------------------------")
    for item in pesanan:
        subtotal = item[1] * item[2]
        print(item[0], "x", item[2], "= Rp", subtotal)
    print("-------------------------------------")
    print("Total belanja  : Rp", total)
    print("Diskon         : Rp", diskon)
    print("Total bayar    : Rp", total_bayar)
    print("Tunai          : Rp", uang_tunai)
    print("Kembalian      : Rp", kembalian)
    print("=====================================")

    # Simpan catatan transaksi ke file
    simpan_riwayat(nama_pelanggan, total_bayar)
    print("Transaksi berhasil disimpan ke riwayat_kasir.txt!")
    return True


# BAGIAN 8: PROGRAM UTAMA
def main():
    print("=====================================")
    print(" SISTEM KASIR DAN PEMESANAN MAKANAN ")
    print("=====================================")

    program_berjalan = True

    while program_berjalan:
        nama_pelanggan = input("\nMasukkan nama pelanggan: ")
        if nama_pelanggan.strip() == "":
            nama_pelanggan = "Pelanggan Umum"

        pesanan = []
        lanjut = True

        while lanjut:
            tampilkan_menu(menu)
            print(len(menu) + 1, ". Cari Menu (Searching)")
            print(len(menu) + 2, ". Urutkan Harga Termurah (Sorting)")
            print("0 . Selesai & Bayar")

            # Exception Handling agar program tidak crash jika input bukan angka
            try:
                pilihan = int(input("Pilih nomor menu: "))
            except ValueError:
                print("Error: Pilihan harus berupa angka!")
                continue

            if pilihan == 0:
                lanjut = False

            elif pilihan == len(menu) + 1:
                kata = input("Masukkan nama makanan yang dicari: ")
                cari_menu(kata)

            elif pilihan == len(menu) + 2:
                urutkan_harga_termurah()

            elif pilihan >= 1 and pilihan <= len(menu):
                try:
                    jumlah = int(input("Masukkan jumlah pesanan: "))
                    if jumlah > 0:
                        nama = menu[pilihan - 1][0]
                        harga = menu[pilihan - 1][1]
                        pesanan.append((nama, harga, jumlah))
                        print("Pesanan berhasil ditambahkan!")
                    else:
                        print("Jumlah harus lebih dari 0!")
                except ValueError:
                    print("Error: Jumlah porsi harus berupa angka!")

            else:
                print("Pilihan menu tidak tersedia!")

        if len(pesanan) > 0:
            proses_bayar_dan_struk(nama_pelanggan, pesanan)
        else:
            print("Tidak ada pesanan.")

        # Opsi setelah transaksi: pesan lagi atau selesai
        while True:
            print("\n1. Pesan lagi (pelanggan baru)")
            print("0. Selesai (keluar program)")
            opsi = input("Pilih opsi: ")
            if opsi == "1":
                break
            elif opsi == "0":
                program_berjalan = False
                break
            else:
                print("Pilihan tidak valid! Masukkan 1 atau 0.")

    print("\nTerima kasih! Program selesai.")


if __name__ == "__main__":
    main()
