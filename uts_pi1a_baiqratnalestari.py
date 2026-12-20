# Ujian Tengah Semester Pendidikan Informatika 1A (Toko lestari store)
print("========== Selamat Datang di ==========")
print("          ~`Toko Serba Ada`~           ")
print("    Kasir: Baiq Ratna Lestari(260305005)      ")

pembeli = input("Nama Pembeli : ")
hargatas, jumlahtas = 130000, int(input("JumlahTas: "))
harga_sepatu, jumlahsepatu = 120000, int(input("Jumlahsepatu: "))
statusmember = input("Member (ya/tidak) : ").strip().lower() == "ya"
bayar = int(input("Uang Tunai (Rp) : "))

Tas = hargatas * jumlahtas
Sepatu = hargasepatu * jumlahsepatu
subtotal = Tas + sepatu
pajak_ppn = subtotal * 0.11
total = round(subtotal + pajak_ppn)
dapat_voucher = (total >= 100000) and status_member
kembalian = bayar - total

print("\n========== STRUK PEMBELIAN ==========")
print(f"Kasir    : Baiq Ratna Lestari (260305005)")
print(f"Pembeli  : {pembeli}")
print(f"Tas      : {jumlahtas} x Rp{hargatas:,.0f} = Rp{Tas:,.0f}")
print(f"Sepatu   : {jumlahsepatu} x Rp{hargasepatu:,.0f} = Rp{sepatu:,.0f}")
print(f"Subtotal : Rp{subtotal:,.0f}")
print(f"PPN 11%  : Rp{pajak_ppn:,.0f}")
print(f"Total    : Rp{total:,.0f}")
print("Dapat Voucher:", "Ya" if dapat_voucher else "Tidak")

if kembalian >= 0:
    print(f"Kembalian: Rp{kembalian:,.0f}")
    for nilai in [50000, 20000, 10000, 5000, 2000, 1000]:
        jumlah_lembar = kembalian // nilai
        kembalian = kembalian % nilai
        if jumlah_lembar > 0:
            print(f"Uang Rp{nilai}: {jumlah_lembar} lembar")
else:
    print(f"Uang kurang: Rp{abs(kembalian):,.0f}")
print("      Terima Kasih Telah Berbelanja      ")
 