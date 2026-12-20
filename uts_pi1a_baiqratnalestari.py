# Ujian Tengah Semester Pendidikan Informatika 1A (Toko lestari store-)
print("========== Selamat Datang di ==========")
print("          ~`Lestari store`~           ")
print("    Kasir: ratna (260305005)      ")

pembeli = input("Nama Pembeli : ")
harga_tas, jumlah_tas = 12000, int(input("Jumlah tas: "))
harga_jilbab, jumlah_jilbab = 9000, int(input("Jumlah jilbab: "))
status_member = input("Member (ya/tidak) : ").strip().lower() == "ya"
bayar = int(input("Uang Tunai (Rp) : "))

tas = harga_tas * jumlah_tas
jilbab = harga_jilbab * jumlah_jilbab
subtotal = tas + jilbab
pajak_ppn = subtotal * 0.11
total = round(subtotal + pajak_ppn)

dapat_voucher = (total >= 100000) and status_member
kembalian = bayar - total

print("\n========== STRUK PEMBELIAN ==========")
print(f"Kasir    : ratna (260305005)")
print(f"Pembeli  : {pembeli}")
print(f"tas   : {jumlah_tas} x Rp{harga_tas:,.0f} = Rp{tas:,.0f}")
print(f"jilbab     : {jumlah_jilbab} x Rp{harga_jilbab:,.0f} = Rp{jilbab:,.0f}")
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
