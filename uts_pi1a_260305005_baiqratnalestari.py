# uts_pi1a_260305005_baiqratnalestari.py
# Kasir Toko Lestari Store

# DEKLARASI
harga_tas = 12000
harga_jilbab = 9000

# INPUT
nama_pembeli = input("Nama Pembeli: ")
jumlah_tas = int(input("Jumlah Tas: "))
jumlah_jilbab = int(input("Jumlah Jilbab: "))
status_member = input("Status Member (ya/tidak): ")
bayar = float(input("Uang Bayar: "))

# PROSES
Tas = harga_tas * jumlah_tas
Jilbab = harga_jilbab * jumlah_jilbab
subtotal = Tas + Jilbab
pajak_ppn = subtotal * 0.11
total = subtotal + pajak_ppn
dapat_voucher = (total >= 100000) and (status_member == "ya")
kembalian = int(bayar - total)

# PECAHAN UANG KEMBALIAN pakai // dan %
pecahan_50000 = kembalian // 50000
sisa = kembalian % 50000
pecahan_20000 = sisa // 20000
sisa = sisa % 20000
pecahan_10000 = sisa // 10000
sisa = sisa % 10000
pecahan_5000 = sisa // 5000
sisa = sisa % 5000
pecahan_2000 = sisa // 2000
sisa = sisa % 2000
pecahan_1000 = sisa // 1000

# OUTPUT
print("=" * 35)
print("     TOKO LESTARI STORE")
print("Kasir: Baiq Ratna Lestari (260305005)")
print("=" * 35)
print(f"Nama Pembeli        : {nama_pembeli}")
print(f"Tas ({jumlah_tas} x {harga_tas:,.0f})   : Rp{Tas:,.0f}")
print(f"Jilbab ({jumlah_jilbab} x {harga_jilbab:,.0f}): Rp{Jilbab:,.0f}")
print(f"Subtotal            : Rp{subtotal:,.0f}")
print(f"PPN 11%             : Rp{pajak_ppn:,.0f}")
print(f"Total Bayar         : Rp{total:,.0f}")
print(f"Voucher             : {'Ya' if dapat_voucher else 'Tidak'}")
print(f"Bayar               : Rp{bayar:,.0f}")
print(f"Kembalian           : Rp{kembalian:,.0f}")
print("-" * 35)
print("Rincian Kembalian:")
print(f"Rp50.000 x {pecahan_50000}")
print(f"Rp20.000 x {pecahan_20000}")
print(f"Rp10.000 x {pecahan_10000}")
print(f"Rp5.000  x {pecahan_5000}")
print(f"Rp2.000  x {pecahan_2000}")
print(f"Rp1.000  x {pecahan_1000}")
print("=" * 35)
print("     Terima Kasih!")