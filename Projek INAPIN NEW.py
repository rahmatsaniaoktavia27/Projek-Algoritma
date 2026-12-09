import os
import pandas as pd

file_akun_admin = "akun_admin.csv"
file_akun_pasien = "akun_pasien.csv"
file_kamar = "kamar_rs.csv"
file_rujukan = "surat_rujukan.csv"
file_riwayat_rawat = "riwayat_rawat_inap.csv"
file_riwayat_rujukan = "riwayat_rujukan.csv"


file_riwayat_kamar = file_riwayat_rawat
file_akun = file_akun_pasien


no_rek_rs = "262472733541"
nama_rumah_sakit = "Rumah Sehat"
pengaturan = {"tanggal_hari_ini": "2026-12-07"}
hari_per_bulan = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
validasi_pasien = {"pasien"}

status_rujukan = ["Aktif", "Terpakai", "Tidak Aktif"]
kolom_akun_admin = ["username", "password", "role", "nama lengkap"]
kolom_akun_pasien = ["username", "password", "role", "nama lengkap", "nik", "no rekening"]
kolom_kamar = ["nomor kamar", "tipe kamar", "tarif per hari", "fasilitas","status", "pasien",
               "tgl masuk", "tgl keluar", "no nota"]
kolom_surat_rujukan = ["No Rujukan", "Nama Pasien", "NIK", "Asal Rujukan", "Status Rujukan"]
kolom_riwayat_rujukan = ["No Rujukan", "Nama Pasien", "NIK", "Asal Rujukan", "Status Rujukan", "Tanggal"]
kolom_riwayat_rawat = ["tanggal", "no nota", "jenis transaksi","nomor kamar", "tipe kamar", "pasien",
                       "tgl masuk", "tgl keluar", "hari terpakai","total tagihan", "dana kembali", 
                       "no rekening pasien"]


def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def tanya_yakin(pesan):
    while True:
        jawab = input(f"\n    {pesan} (y/n): ").strip().lower()
        if jawab == "y":
            return True
        if jawab == "n":
            return False
        print("    [!] Masukkan 'y' untuk Ya atau 'n' untuk Tidak.")


def tampilkan_header():
    print("=" * 60)
    print("|" + " " * 58 + "|")
    print("|" + "[+] INI RUMAH SEHAT BUKAN RUMAH SAKIT [+]".center(58) + "|")
    print("|" + "Melayani dengan Seniat Mungkin".center(58) + "|")
    print("|" + " " * 58 + "|")
    print("-" * 60)
    print("|" + "Jl. Rawon Seto Jos Jis No. Horeg".center(58) + "|")
    print("|" + "IGD 24 Detik: (0) 123-4567".center(58) + "|")
    print("=" * 60)


def cek_file_tersedia(nama_file):
    if not os.path.exists(nama_file):
        print(f"\n    [!] File CSV '{nama_file}' belum ditemukan! Silakan ekspor/buat file CSV tersebut terlebih dahulu.")
        return False
    return True


def baca_csv(nama_file):
    if not os.path.exists(nama_file):
        print(f"\n    [!] File '{nama_file}' belum ada. Pastikan file CSV sudah diekspor/disiapkan.")
        return pd.DataFrame()
    df = pd.read_csv(nama_file, dtype=str)
    df = df.fillna("-")
    df = df.astype(str)
    return df


def ambil_nilai(df, idx, nama_kolom, default="-"):
    if nama_kolom in df.columns and 0 <= idx < len(df):
        val = str(df.at[idx, nama_kolom]).strip()
        if val == "" or val.lower() == "nan":
            return default
        return val
    return default


def potong_teks(teks, maks_lebar):
    teks = str(teks).replace("\n", " ").strip()
    if maks_lebar <= 3:
        return teks[:maks_lebar]
    if len(teks) > maks_lebar:
        return teks[:maks_lebar - 3] + "..."
    return teks


def tampilkan_tabel(headers, baris_data):
    try:
        lebar_terminal = os.get_terminal_size().columns
    except OSError:
        lebar_terminal = 120

    jumlah_kol = len(headers)
    lebar_isi = []
    for idx_kol, h in enumerate(headers):
        maks = len(str(h))
        for baris in baris_data:
            if idx_kol < len(baris):
                panjang_val = len(str(baris[idx_kol]))
                if panjang_val > maks:
                    maks = panjang_val
        lebar_isi.append(maks)

    # Batas total karakter baris: jumlah_kol + 1 tanda '|', plus 2 spasi padding per kolom
    batas_isi = lebar_terminal - (jumlah_kol + 1) - (jumlah_kol * 2)
    if batas_isi < jumlah_kol * 6:
        batas_isi = jumlah_kol * 6

    while sum(lebar_isi) > batas_isi:
        idx_terlebar = 0
        for i in range(1, jumlah_kol):
            if lebar_isi[i] > lebar_isi[idx_terlebar]:
                idx_terlebar = i
        if lebar_isi[idx_terlebar] <= 8:
            break
        lebar_isi[idx_terlebar] -= 1

    lebar = [w + 2 for w in lebar_isi]
    garis = "+" + "+".join("-" * w for w in lebar) + "+"
    header_str = "|" + "|".join(
        f" {potong_teks(headers[i], lebar_isi[i]):<{lebar_isi[i]}} " for i in range(jumlah_kol)
    ) + "|"
    print(garis)
    print(header_str)
    print(garis)
    for baris in baris_data:
        baris_str = "|" + "|".join(
            f" {potong_teks(baris[i] if i < len(baris) else '-', lebar_isi[i]):<{lebar_isi[i]}} "
            for i in range(jumlah_kol)
        ) + "|"
        print(baris_str)
    print(garis)


def tambah_baris(nama_file, data_item):
    if not cek_file_tersedia(nama_file):
        return False
    df = baca_csv(nama_file)
    if isinstance(data_item, dict):
        for col in df.columns:
            if col not in data_item:
                data_item[col] = "-"
        df_baru = pd.DataFrame([data_item])[df.columns]
    else:
        if len(data_item) < len(df.columns):
            data_item = list(data_item) + ["-"] * (len(df.columns) - len(data_item))
        elif len(data_item) > len(df.columns):
            data_item = list(data_item)[:len(df.columns)]
        df_baru = pd.DataFrame([data_item], columns=df.columns)
    df = pd.concat([df, df_baru], ignore_index=True)
    df.to_csv(nama_file, index=False)
    return True


def cari_baris(df, nama_kolom, nilai_cari):
    if nama_kolom not in df.columns:
        return -1
    for i in range(len(df)):
        if str(df.at[i, nama_kolom]).strip().lower() == str(nilai_cari).strip().lower():
            return i
    return -1


def cari_rekening_pasien(nama_pasien, nik_pasien="-"):
    if not os.path.exists(file_akun_pasien):
        return "-"
    df_akun = baca_csv(file_akun_pasien)
    for i in range(len(df_akun)):
        nama_csv = ambil_nilai(df_akun, i, "nama lengkap", "").lower()
        nik_csv = ambil_nilai(df_akun, i, "nik", "")
        rek_csv = ambil_nilai(df_akun, i, "no rekening", "-")
        if (nik_pasien != "-" and nik_csv == nik_pasien) or (nama_csv == nama_pasien.strip().lower()):
            if rek_csv != "-" and rek_csv != "":
                return rek_csv
    return "-"


def cek_kabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False


def tanggal_ke_hari(tgl):
    tahun = int(tgl[0:4])
    bulan = int(tgl[5:7])
    hari = int(tgl[8:10])
    total = 0
    for th in range(1, tahun):
        if cek_kabisat(th):
            total += 366
        else:
            total += 365
    for bl in range(1, bulan):
        if bl == 2 and cek_kabisat(tahun):
            total += 29
        else:
            total += hari_per_bulan[bl - 1]
    total += hari
    return total


def hari_ke_tanggal(total_hari):
    tahun = 1
    sisa = total_hari
    while True:
        hari_tahun = 366 if cek_kabisat(tahun) else 365
        if sisa > hari_tahun:
            sisa -= hari_tahun
            tahun += 1
        else:
            break

    bulan = 1
    while bulan <= 12:
        hari_bulan = 29 if (bulan == 2 and cek_kabisat(tahun)) else hari_per_bulan[bulan - 1]
        if sisa > hari_bulan:
            sisa -= hari_bulan
            bulan += 1
        else:
            break

    hari = sisa
    return f"{tahun:04d}-{bulan:02d}-{hari:02d}"


def selisih_hari(tgl_awal, tgl_akhir):
    return tanggal_ke_hari(tgl_akhir) - tanggal_ke_hari(tgl_awal)


def hari_ini():
    return pengaturan["tanggal_hari_ini"]


def ubah_ke_tanggal(tgl_str):
    teks = str(tgl_str).strip().replace("/", "-").replace(" ", "-")
    bagian = teks.split("-")
    if len(bagian) != 3:
        raise ValueError("Format tanggal harus YYYY-MM-DD")
    th = int(bagian[0])
    bl = int(bagian[1])
    hr = int(bagian[2])
    if bl < 1 or bl > 12 or hr < 1 or hr > 31:
        raise ValueError("Tanggal tidak valid")
    return f"{th:04d}-{bl:02d}-{hr:02d}"


def baca_tanggal(teks):
    try:
        return ubah_ke_tanggal(teks)
    except ValueError:
        print("    [!] Format tanggal salah. Gunakan YYYY-MM-DD (contoh: 2026-12-08).")
        return None


def nama_valid(teks):
    bersih = teks.replace(" ", "")
    return len(bersih) > 0 and bersih.isalpha()


def format_rupiah(nominal):
    angka = int(float(nominal))
    return f"Rp {angka}"


def ambil_tarif(df_kamar, baris):
    nilai = ambil_nilai(df_kamar, baris, "tarif per hari", "0")
    try:
        return int(float(nilai))
    except ValueError:
        return 0


def hitung_lama_inap(df_kamar, baris):
    tgl_m = ambil_nilai(df_kamar, baris, "tgl masuk", "-")
    tgl_k = ambil_nilai(df_kamar, baris, "tgl keluar", "-")
    if tgl_m == "-" or tgl_k == "-":
        return 1
    try:
        lama = selisih_hari(ubah_ke_tanggal(tgl_m), ubah_ke_tanggal(tgl_k))
        return lama if lama >= 1 else 1
    except Exception:
        return 1


def pilih_kamar(df_kamar, label_prompt, status_wajib=None, daftar_index_boleh=None):
    while True:
        no_input = input(f"    {label_prompt} (0 = batal): ").strip()
        if no_input == "0":
            return -1
        if no_input == "":
            print("    [!] Nomor kamar tidak boleh kosong.")
            continue
        idx = cari_baris(df_kamar, "nomor kamar", no_input)
        if idx == -1:
            print("    [!] Nomor kamar tidak ditemukan.")
            continue
        if daftar_index_boleh is not None and idx not in daftar_index_boleh:
            print("    [!] Kamar tidak termasuk daftar yang dapat dipilih.")
            continue
        if status_wajib is not None and ambil_nilai(df_kamar, idx, "status") != status_wajib:
            print(f"    [!] Status kamar harus '{status_wajib}'.")
            continue
        return idx


def kosongkan_kamar(df_kamar, baris):
    df_kamar.at[baris, "status"] = "Tersedia"
    df_kamar.at[baris, "pasien"] = "-"
    df_kamar.at[baris, "tgl masuk"] = "-"
    df_kamar.at[baris, "tgl keluar"] = "-"
    df_kamar.at[baris, "no nota"] = "-"
    df_kamar.to_csv(file_kamar, index=False)


def buat_nomor_nota(no_kamar, tipe_kamar, no_rujukan):
    kamar_bersih = str(no_kamar).strip().upper().replace(" ", "")
    tipe_bersih = str(tipe_kamar).strip().upper().replace(" ", "")
    rujukan_bersih = str(no_rujukan).strip().upper().replace(" ", "")
    return f"{kamar_bersih}.{tipe_bersih}.{rujukan_bersih}"


def cetak_nota_bukti_pesan(no_nota, nama_pasien, no_kamar, tgl_masuk, tgl_keluar, lama, total, status_bayar="Belum Lunas"):
    print("\n" + "=" * 54)
    print("          NOTA BUKTI PESAN KAMAR RAWAT INAP")
    print(f"                    {nama_rumah_sakit}")
    print("-" * 54)
    print(f"Tanggal Cetak     : {pengaturan['tanggal_hari_ini']}")
    print(f"No. Nota          : {no_nota}")
    print(f"Nama Pasien       : {nama_pasien}")
    print(f"Nomor Kamar       : {no_kamar}")
    print(f"Tanggal Rawat     : {tgl_masuk} s/d {tgl_keluar} ({lama} hari)")
    print(f"Total Tagihan     : Rp {total}")
    print(f"Status Pembayaran : {status_bayar}")
    print("-" * 54)
    print(f"Rekening RS       : {no_rek_rs} a.n. {nama_rumah_sakit}")
    print("=" * 54)


def simpan_riwayat_rawat(no_nota, jenis, no_kamar, tipe, pasien, tgl_masuk, tgl_keluar, hari, tagihan, refund, no_rek):
    tambah_baris(file_riwayat_rawat, {
        "tanggal": pengaturan["tanggal_hari_ini"],
        "no nota": no_nota,
        "jenis transaksi": jenis,
        "nomor kamar": no_kamar,
        "tipe kamar": tipe,
        "pasien": pasien,
        "tgl masuk": tgl_masuk,
        "tgl keluar": tgl_keluar,
        "hari terpakai": str(hari),
        "total tagihan": f"Rp {tagihan}",
        "dana kembali": f"Rp {refund}",
        "no rekening pasien": no_rek
    })


def simpan_riwayat_rujukan_log(no_rujukan, nama_pasien, nik, asal_rujukan, status_ruj):
    if os.path.exists(file_riwayat_rujukan):
        tambah_baris(file_riwayat_rujukan, {
            "No Rujukan": no_rujukan,
            "Nama Pasien": nama_pasien,
            "NIK": nik,
            "Asal Rujukan": asal_rujukan,
            "Status Rujukan": status_ruj,
            "Tanggal": pengaturan["tanggal_hari_ini"]
        })

def lihat_nota_pasien(nama_pasien):
    print("\n--- CEK NOTA BUKTI PESAN KAMAR ---")
    if not cek_file_tersedia(file_kamar):
        return
    df = baca_csv(file_kamar)

    nota_milik = []
    for i in range(len(df)):
        if (
            df.at[i, "pasien"].strip().lower() == nama_pasien.strip().lower()
            and df.at[i, "no nota"].strip() != "-"
        ):
            nota_milik.append(df.at[i, "no nota"].strip())

    if len(nota_milik) > 0:
        print("Nota terdaftar pada akun Anda:", ", ".join(nota_milik))

    while True:
        no_nota = input("Masukkan Nomor Nota dari Admin (0 = batal): ").strip().upper()
        if no_nota == "0":
            return
        idx = cari_baris(df, "no nota", no_nota)
        if idx != -1 and df.at[idx, "pasien"].lower() == nama_pasien.lower():
            break
        print("[!] Nomor nota tidak ditemukan atau bukan milik akun Anda. Coba lagi.")

    lama = selisih_hari(df.at[idx, "tgl masuk"], df.at[idx, "tgl keluar"])
    if lama < 1:
        lama = 1
    total = int(float(df.at[idx, "tarif per hari"])) * lama
    if df.at[idx, "status"] == "Dipesan":
        status_bayar = "Belum Lunas (Menunggu Pembayaran)"
    else:
        status_bayar = "Lunas (Terisi)"

    cetak_nota_bukti_pesan(
        no_nota, nama_pasien, df.at[idx, "nomor kamar"],
        df.at[idx, "tgl masuk"], df.at[idx, "tgl keluar"], lama, total, status_bayar
    )


def proses_pembayaran_pasien(nama_pasien):
    print("\n--- PEMBAYARAN ADMINISTRASI RAWAT INAP ---")
    if not cek_file_tersedia(file_kamar):
        return
    df = baca_csv(file_kamar)

    nota_belum_lunas = []
    for i in range(len(df)):
        if (
            df.at[i, "pasien"].strip().lower() == nama_pasien.strip().lower()
            and df.at[i, "status"].strip() == "Dipesan"
            and df.at[i, "no nota"].strip() != "-"
        ):
            nota_belum_lunas.append(df.at[i, "no nota"].strip())

    if len(nota_belum_lunas) > 0:
        print("Nomor Nota menunggu pembayaran:", ", ".join(nota_belum_lunas))

    while True:
        no_nota = input("Masukkan Nomor Nota dari Admin (0 = batal): ").strip().upper()
        if no_nota == "0":
            return
        idx = cari_baris(df, "no nota", no_nota)
        if idx == -1 or df.at[idx, "pasien"].lower() != nama_pasien.lower():
            print("[!] Nomor nota tidak ditemukan atau bukan milik akun Anda. Coba lagi.")
            continue
        if df.at[idx, "status"] != "Dipesan":
            print("[!] Tagihan pada nota ini sudah lunas atau tidak perlu dibayar. Masukkan nota lain.")
            continue
        break

    tgl_m = df.at[idx, "tgl masuk"]
    if tgl_m == "-" or tgl_m == "":
        tgl_m = pengaturan["tanggal_hari_ini"]

    tgl_k = df.at[idx, "tgl keluar"]
    if tgl_k == "-" or tgl_k == "":
        while True:
            lama_input = input("Berapa hari Anda ingin memesan kamar ini? (0 = batal): ").strip()
            if lama_input == "0":
                return
            if not lama_input.isdigit() or int(lama_input) < 1:
                print("[!] Lama hari harus angka minimal 1.")
                continue
            lama = int(lama_input)
            break
        tgl_k = hari_ke_tanggal(tanggal_ke_hari(tgl_m) + lama)
    else:
        lama = selisih_hari(tgl_m, tgl_k)
        if lama < 1:
            lama = 1

    total = int(float(df.at[idx, "tarif per hari"])) * lama

    cetak_nota_bukti_pesan(
        no_nota, nama_pasien, df.at[idx, "nomor kamar"],
        tgl_m, tgl_k, lama, total, "Belum Lunas (Dipesan)"
    )

    while True:
        bayar = input("Masukkan nominal transfer (angka saja, 0 = batal): ").strip()
        if bayar == "0":
            return
        if not bayar.isdigit():
            print("[!] Nominal harus berupa angka.")
            continue
        uang = int(bayar)
        if uang < total:
            print(f"[!] Nominal kurang Rp {total - uang}. Silakan masukkan nominal yang cukup.")
            continue
        break

    kembalian = uang - total
    no_rek_pengembalian = "-"

    if kembalian > 0:
        print(f"\n[!] Uang Anda lebih sebesar Rp {kembalian}.")
        rek_terdaftar = cari_rekening_pasien(nama_pasien)
        if rek_terdaftar != "-":
            print(f"Nomor rekening terdaftar pada akun Anda: {rek_terdaftar}")
            pakai_rek_lama = input("Gunakan nomor rekening tersebut untuk pengembalian? (y/n): ").strip().lower()
            if pakai_rek_lama == "y":
                no_rek_pengembalian = rek_terdaftar

        if no_rek_pengembalian == "-":
            while True:
                rek_input = input("Masukkan Nomor Rekening untuk pengembalian kembalian: ").strip()
                if rek_input.isdigit() or len(rek_input) < 5 or len(rek_input) > 10:
                    no_rek_pengembalian = rek_input
                    break
                print("[!] Nomor rekening harus 5 sampai 10 angka.")

    df.at[idx, "tgl masuk"] = tgl_m
    df.at[idx, "tgl keluar"] = tgl_k
    df.at[idx, "status"] = "Terisi"
    df.to_csv(file_kamar, index=False)

    simpan_riwayat_rawat(
        no_nota, "Pembayaran Reservasi", df.at[idx, "nomor kamar"], df.at[idx, "tipe kamar"],
        nama_pasien, tgl_m, tgl_k, lama, total, kembalian, no_rek_pengembalian
    )

    if kembalian > 0:
        print(f"[OK] Pembayaran nota {no_nota} LUNAS! Kamar {df.at[idx, 'nomor kamar']} kini aktif (Terisi).")
        print(f"[INFO] Uang kembalian Rp {kembalian} telah ditransfer ke rekening {no_rek_pengembalian}.")
    else:
        print(f"[OK] Pembayaran nota {no_nota} LUNAS! Kamar {df.at[idx, 'nomor kamar']} kini aktif (Terisi).")

    cetak_nota_bukti_pesan(
        no_nota, nama_pasien, df.at[idx, "nomor kamar"],
        tgl_m, tgl_k, lama, total, "LUNAS"
    )


def lihat_riwayat_pembayaran_pasien(nama_pasien):
    print("\n--- RIWAYAT PEMBAYARAN ADMINISTRASI SAYA ---")
    if not cek_file_tersedia(file_riwayat_rawat):
        return
    df = baca_csv(file_riwayat_rawat)
    daftar_index = []
    for i in range(len(df)):
        if df.at[i, "pasien"].lower() == nama_pasien.lower():
            daftar_index.append(i)

    if len(daftar_index) == 0:
        print("[!] Belum ada riwayat pembayaran.")
    else:
        baris_riw = []
        for i in daftar_index:
            baris_riw.append([
                ambil_nilai(df, i, "no nota"),
                ambil_nilai(df, i, "tanggal"),
                ambil_nilai(df, i, "jenis transaksi"),
                ambil_nilai(df, i, "nomor kamar"),
                ambil_nilai(df, i, "total tagihan"),
                ambil_nilai(df, i, "dana kembali")
            ])
        tampilkan_tabel(
            ["No Nota", "Tanggal", "Jenis Transaksi", "No Kamar", "Total Tagihan", "Dana Kembali"],
            baris_riw
        )


def batalkan_pesanan_pasien(nama_pasien):
    print("\n--- BATALKAN PESANAN KAMAR SAYA ---")
    if not cek_file_tersedia(file_kamar):
        return
    df_kamar = baca_csv(file_kamar)

    daftar_milik_pasien = []
    for i in range(len(df_kamar)):
        if (
            ambil_nilai(df_kamar, i, "status") == "Dipesan"
            and ambil_nilai(df_kamar, i, "pasien").lower() == nama_pasien.lower()
        ):
            daftar_milik_pasien.append(i)

    if len(daftar_milik_pasien) == 0:
        print("[!] Anda tidak memiliki pesanan kamar berstatus Dipesan yang belum dibayar.")
        return

    print("Pesanan kamar Anda yang masih berstatus Dipesan:")
    for idx_k in daftar_milik_pasien:
        print(
            f"  - Kamar {ambil_nilai(df_kamar, idx_k, 'nomor kamar')} | "
            f"Tipe: {ambil_nilai(df_kamar, idx_k, 'tipe kamar')} | "
            f"No Nota: {ambil_nilai(df_kamar, idx_k, 'no nota')} | "
            f"Tgl: {ambil_nilai(df_kamar, idx_k, 'tgl masuk')} s/d {ambil_nilai(df_kamar, idx_k, 'tgl keluar')}"
        )

    baris = pilih_kamar(df_kamar, "Nomor Kamar pesanan yang ingin dibatalkan", "Dipesan", daftar_milik_pasien)
    if baris < 0:
        return

    nomor = ambil_nilai(df_kamar, baris, "nomor kamar")
    if not tanya_yakin(f"Yakin membatalkan pesanan kamar {nomor}?"):
        print("[!] Pembatalan pesanan dibatalkan.")
        return

    simpan_riwayat_rawat(
        ambil_nilai(df_kamar, baris, "no nota", "-"),
        "Pembatalan Reservasi",
        nomor,
        ambil_nilai(df_kamar, baris, "tipe kamar"),
        nama_pasien,
        ambil_nilai(df_kamar, baris, "tgl masuk"),
        ambil_nilai(df_kamar, baris, "tgl keluar"),
        0, 0, 0, "-"
    )
    kosongkan_kamar(df_kamar, baris)
    print(f"[OK] Pesanan kamar {nomor} berhasil dibatalkan.")


def menu_pasien(nama_pasien):
    while True:
        tampilkan_header()
        print(f"=== ADMINISTRASI & PEMBAYARAN PASIEN ({nama_pasien}) ===")
        print("[1] Cek Nota Bukti Pesan Kamar")
        print("[2] Pembayaran Administrasi (dengan Nomor Nota)")
        print("[3] Riwayat Pembayaran Saya")
        print("[4] Batalkan Pesanan Kamar")
        print("[0] Logout")
        pilih = input("Pilih menu: ").strip()
        match pilih:
            case "1":
                lihat_nota_pasien(nama_pasien)
                input("\nTekan Enter untuk melanjutkan...")
            case "2":
                proses_pembayaran_pasien(nama_pasien)
                input("\nTekan Enter untuk melanjutkan...")
            case "3":
                lihat_riwayat_pembayaran_pasien(nama_pasien)
                input("\nTekan Enter untuk melanjutkan...")
            case "4":
                batalkan_pesanan_pasien(nama_pasien)
                input("\nTekan Enter untuk melanjutkan...")
            case "0":
                break
            case _:
                print("[!] Pilihan tidak tersedia.")
                input("\nTekan Enter untuk melanjutkan...")


def registrasi_pasien():
    tampilkan_header()
    print("--- REGISTRASI AKUN PASIEN (ketik 0 untuk batal) ---")
    if not cek_file_tersedia(file_akun_pasien):
        input("\nTekan Enter untuk melanjutkan...")
        return
    df_akun = baca_csv(file_akun_pasien)

    while True:
        username = input("Username     : ").strip().lower()
        if username == "0":
            return
        if username == "":
            print("[!] Username tidak boleh kosong. Silakan coba lagi.")
            continue
        if cari_baris(df_akun, "username", username) != -1:
            print("[!] Username sudah digunakan. Silakan pilih username lain.")
            continue
        if not username.isalpha():
            print("[!] Username  harus huruf")
            input("\nTekan Enter untuk melanjutkan...")
            continue
        break

    while True:
        password = input("Password     : ")
        if password == "0":
            return
        if password == "":
            print("[!] Password tidak boleh kosong. Silakan coba lagi.")
            continue
        if not password.isdigit():
            print("[!] Password harus angka")
            input("\nTekan Enter untuk melanjutkan...")
            continue
        break

    while True:
        nama_lengkap = input("Nama Lengkap : ").strip()
        if nama_lengkap == "0":
            return
        if nama_lengkap == "":
            print("[!] Nama lengkap tidak boleh kosong. Silakan coba lagi.")
            continue
        break

    while True:
        nik = input("NIK          : ").strip()
        if nik == "0":
            return
        if not nik.isdigit() or len(nik) != 16:
            print("[!] NIK harus 16 angka.")
            continue
        if cari_baris(df_akun, "nik", nik) != -1:
            print("[!] NIK sudah terdaftar. Silakan cek kembali.")
            continue
        break

    while True:
        no_rekening = input("No. Rekening : ").strip()
        if no_rekening == "0":
            return
        if not no_rekening.isdigit() or len(no_rekening) < 5 or len(no_rekening) > 10:
            print("[!] Nomor rekening harus 5 sampai 10 ANGKA.")
            continue
        break

    berhasil = tambah_baris(file_akun_pasien, {
        "username": username,
        "password": password,
        "role": "pasien",
        "nama lengkap": nama_lengkap,
        "nik": nik,
        "no rekening": no_rekening
    })
    if berhasil:
        print(f"[OK] Registrasi akun pasien '{nama_lengkap}' berhasil! Silakan login.")
    input("\nTekan Enter untuk melanjutkan...")


def input_teks(pesan):
    while True:
        hasil = input(pesan).strip()
        if hasil == "0":
            return None
        if hasil == "":
            print("Input tidak boleh kosong!")
        else:
            return hasil


def pilih_jenis_kamar():
    while True:
        print("\nPilihan Jenis Kamar:")
        print("1. VIP")
        print("2. Kelas 1")
        print("3. Kelas 2")
        print("4. Kelas 3")
        pilihan = input("Pilih jenis kamar (1-4): ").strip()
        if pilihan == "0":
            return None
        elif pilihan == "1":
            return "VIP"
        elif pilihan == "2":
            return "Kelas 1"
        elif pilihan == "3":
            return "Kelas 2"
        elif pilihan == "4":
            return "Kelas 3"
        else:
            print("Pilihan tidak tersedia! Masukkan angka 1-4.")


def input_tarif():
    while True:
        tarif = input("Tarif kamar per hari: ").strip()
        if tarif == "0":
            return None
        if not tarif.isdigit():
            print("Tarif harus berupa angka!")
        elif int(tarif) <= 0:
            print("Tarif harus lebih dari 0!")
        else:
            return tarif


def lihat_data_kamar():
    if not cek_file_tersedia(file_kamar):
        return
    data = baca_csv(file_kamar)

    print("\n========== DATA KAMAR ==========")
    if data.empty:
        print("Belum ada data kamar.")
    else:
        baris_tampil = []
        for i in range(len(data)):
            baris_tampil.append([
                ambil_nilai(data, i, "nomor kamar"),
                ambil_nilai(data, i, "tipe kamar"),
                ambil_nilai(data, i, "fasilitas"),
                ambil_nilai(data, i, "tarif per hari"),
                ambil_nilai(data, i, "status"),
                ambil_nilai(data, i, "pasien"),
                ambil_nilai(data, i, "tgl masuk"),
                ambil_nilai(data, i, "tgl keluar")
            ])
        tampilkan_tabel(
            ["Nomor Kamar", "Tipe Kamar", "Fasilitas Kamar", "Harga Kamar", "Status", "Nama Pasien", "Tanggal Masuk", "Tanggal Keluar"],
            baris_tampil
        )


def tambah_data_kamar():
    if not cek_file_tersedia(file_kamar):
        return
    data = baca_csv(file_kamar)

    print("\n========== TAMBAH DATA KAMAR ==========")
    print("Ketik 0 untuk membatalkan.")

    no_kamar = input_teks("Nomor kamar: ")
    if no_kamar is None:
        print("Penambahan dibatalkan.")
        return

    if no_kamar in data["nomor kamar"].values:
        print("Nomor kamar sudah terdaftar!")
        return

    jenis = pilih_jenis_kamar()
    if jenis is None:
        print("Penambahan dibatalkan.")
        return

    fasilitas = input_teks("Fasilitas kamar: ")
    if fasilitas is None:
        print("Penambahan dibatalkan.")
        return

    tarif = input_tarif()
    if tarif is None:
        print("Penambahan dibatalkan.")
        return

    kamar_baru = {
        "nomor kamar": no_kamar,
        "tipe kamar": jenis,
        "tarif per hari": tarif,
        "fasilitas": fasilitas,
        "status": "Tersedia",
        "pasien": "-",
        "tgl masuk": "-",
        "tgl keluar": "-",
        "no nota": "-"
    }

    data.loc[len(data)] = kamar_baru
    data.to_csv(file_kamar, index=False)
    print("Data kamar berhasil ditambahkan dan disimpan!")


def cari_data_kamar():
    if not cek_file_tersedia(file_kamar):
        return
    data = baca_csv(file_kamar)

    print("\n========== CARI DATA KAMAR ==========")
    print("Ketik 0 untuk membatalkan.")

    kata_kunci = input_teks("Masukkan nomor kamar atau fasilitas: ")
    if kata_kunci is None:
        print("Pencarian dibatalkan.")
        return

    hasil = data[
        data["nomor kamar"].str.contains(kata_kunci, case=False, na=False, regex=False)
        |
        data["fasilitas"].str.contains(kata_kunci, case=False, na=False, regex=False)
    ]

    if hasil.empty:
        print("Data kamar tidak ditemukan.")
    else:
        print("\nData kamar ditemukan:")
        baris_hasil = []
        for i in hasil.index:
            baris_hasil.append([
                ambil_nilai(hasil, i, "nomor kamar"),
                ambil_nilai(hasil, i, "tipe kamar"),
                ambil_nilai(hasil, i, "fasilitas"),
                ambil_nilai(hasil, i, "tarif per hari"),
                ambil_nilai(hasil, i, "status"),
                ambil_nilai(hasil, i, "pasien"),
                ambil_nilai(hasil, i, "tgl masuk"),
                ambil_nilai(hasil, i, "tgl keluar")
            ])
        tampilkan_tabel(
            ["Nomor Kamar", "Tipe Kamar", "Fasilitas Kamar", "Harga Kamar", "Status", "Nama Pasien", "Tanggal Masuk", "Tanggal Keluar"],
            baris_hasil
        )


def ubah_data_kamar():
    if not cek_file_tersedia(file_kamar):
        return
    data = baca_csv(file_kamar)

    print("\n========== UBAH DATA KAMAR ==========")
    if data.empty:
        print("Belum ada data kamar.")
        return

    baris_kamar = []
    for i in range(len(data)):
        baris_kamar.append([
            ambil_nilai(data, i, "nomor kamar"),
            ambil_nilai(data, i, "tipe kamar"),
            ambil_nilai(data, i, "fasilitas"),
            ambil_nilai(data, i, "tarif per hari"),
            ambil_nilai(data, i, "status"),
            ambil_nilai(data, i, "pasien"),
            ambil_nilai(data, i, "tgl masuk"),
            ambil_nilai(data, i, "tgl keluar")
        ])
    tampilkan_tabel(
        ["Nomor Kamar", "Tipe Kamar", "Fasilitas Kamar", "Harga Kamar", "Status", "Nama Pasien", "Tanggal Masuk", "Tanggal Keluar"],
        baris_kamar
    )
    print("\nKetik 0 untuk membatalkan.")

    no_kamar = input_teks("Nomor kamar yang ingin diubah: ")
    if no_kamar is None:
        print("Perubahan dibatalkan.")
        return

    posisi = data.index[data["nomor kamar"] == no_kamar].tolist()
    if len(posisi) == 0:
        print("Nomor kamar tidak ditemukan!")
        return

    indeks = posisi[0]

    nomor_baru = input_teks("Nomor kamar baru: ")
    if nomor_baru is None:
        print("Perubahan dibatalkan.")
        return

    if nomor_baru != no_kamar and nomor_baru in data["nomor kamar"].values:
        print("Nomor kamar baru sudah digunakan!")
        return

    jenis = pilih_jenis_kamar()
    if jenis is None:
        print("Perubahan dibatalkan.")
        return

    fasilitas = input_teks("Fasilitas baru: ")
    if fasilitas is None:
        print("Perubahan dibatalkan.")
        return

    tarif = input_tarif()
    if tarif is None:
        print("Perubahan dibatalkan.")
        return

    data.loc[indeks, "nomor kamar"] = nomor_baru
    data.loc[indeks, "tipe kamar"] = jenis
    data.loc[indeks, "fasilitas"] = fasilitas
    data.loc[indeks, "tarif per hari"] = tarif
    data.to_csv(file_kamar, index=False)
    print("Data kamar berhasil diubah dan disimpan!")


def hapus_data_kamar():
    if not cek_file_tersedia(file_kamar):
        return
    data = baca_csv(file_kamar)

    print("\n========== HAPUS DATA KAMAR ==========")
    if data.empty:
        print("Belum ada data kamar.")
        return

    baris_kamar = []
    for i in range(len(data)):
        baris_kamar.append([
            ambil_nilai(data, i, "nomor kamar"),
            ambil_nilai(data, i, "tipe kamar"),
            ambil_nilai(data, i, "fasilitas"),
            ambil_nilai(data, i, "tarif per hari"),
            ambil_nilai(data, i, "status"),
            ambil_nilai(data, i, "pasien"),
            ambil_nilai(data, i, "tgl masuk"),
            ambil_nilai(data, i, "tgl keluar")
        ])
    tampilkan_tabel(
        ["Nomor Kamar", "Tipe Kamar", "Fasilitas Kamar", "Harga Kamar", "Status", "Nama Pasien", "Tanggal Masuk", "Tanggal Keluar"],
        baris_kamar
    )
    print("\nKetik 0 untuk membatalkan.")

    no_kamar = input_teks("Nomor kamar yang ingin dihapus: ")
    if no_kamar is None:
        print("Penghapusan dibatalkan.")
        return

    posisi = data.index[data["nomor kamar"] == no_kamar].tolist()
    if len(posisi) == 0:
        print("Nomor kamar tidak ditemukan!")
        return

    indeks = posisi[0]
    if data.loc[indeks, "status"] == "Terisi":
        print("Kamar tidak bisa dihapus karena masih ditempati pasien!")
        return

    konfirmasi = input("Yakin ingin menghapus data? (y/n): ").strip().lower()
    if konfirmasi == "y":
        data = data.drop(indeks)
        data = data.reset_index(drop=True)
        data.to_csv(file_kamar, index=False)
        print("Data kamar berhasil dihapus dan disimpan!")
    elif konfirmasi == "n":
        print("Penghapusan dibatalkan.")
    else:
        print("Pilihan tidak valid! Penghapusan dibatalkan.")


def lihat_riwayat_kamar():
    if not cek_file_tersedia(file_riwayat_kamar):
        return
    data = baca_csv(file_riwayat_kamar)

    print("\n========== RIWAYAT KAMAR ==========")
    if data.empty:
        print("Belum ada riwayat kamar.")
    else:
        baris_riw = []
        for i in range(len(data)):
            baris_riw.append([
                ambil_nilai(data, i, "tanggal"),
                ambil_nilai(data, i, "no nota"),
                ambil_nilai(data, i, "jenis transaksi"),
                ambil_nilai(data, i, "nomor kamar"),
                ambil_nilai(data, i, "pasien"),
                ambil_nilai(data, i, "hari terpakai"),
                ambil_nilai(data, i, "total tagihan"),
                ambil_nilai(data, i, "dana kembali")
            ])
        tampilkan_tabel(
            ["Tanggal", "No Nota", "Jenis Transaksi", "No Kamar", "Pasien", "Hari", "Total Tagihan", "Dana Kembali"],
            baris_riw
        )


def menu_kelola_kamar():
    while True:
        bersihkan_layar()
        print("================================")
        print("       MENU KELOLA KAMAR")
        print("================================")
        print("1. Lihat Data Kamar")
        print("2. Tambah Data Kamar")
        print("3. Cari Data Kamar")
        print("4. Ubah Data Kamar")
        print("5. Hapus Data Kamar")
        print("6. Riwayat Kamar")
        print("7. Kembali ke Menu Admin")
        print("================================")

        pilihan = input("Pilih menu (1-7): ").strip()
        if pilihan == "1":
            lihat_data_kamar()
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == "2":
            tambah_data_kamar()
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == "3":
            cari_data_kamar()
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == "4":
            ubah_data_kamar()
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == "5":
            hapus_data_kamar()
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == "6":
            lihat_riwayat_kamar()
            input("\nTekan Enter untuk melanjutkan...")
        elif pilihan == "7":
            print("Kembali ke menu admin.")
            break
        else:
            print("Pilihan tidak valid! Masukkan angka 1-7.")
            input("\nTekan Enter untuk melanjutkan...")


def lihat_data_pasien():
    bersihkan_layar()
    tampilkan_header()
    print("\n    --- DAFTAR DATA PASIEN ---\n")
    df_akun = baca_csv(file_akun_pasien) if os.path.exists(file_akun_pasien) else pd.DataFrame()
    df_kamar = baca_csv(file_kamar) if os.path.exists(file_kamar) else pd.DataFrame()
    df_ruj = baca_csv(file_rujukan) if os.path.exists(file_rujukan) else pd.DataFrame()

    if df_akun.empty and df_kamar.empty:
        print("    [!] Belum ada data akun pasien maupun data kamar.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    daftar_baris = []
    nama_tercatat = set()

    for i in range(len(df_akun)):
        nama = ambil_nilai(df_akun, i, "nama lengkap", "-")
        nik = ambil_nilai(df_akun, i, "nik", "-")
        usn = ambil_nilai(df_akun, i, "username", "-")
        pw = ambil_nilai(df_akun, i, "password", "-")

        asal_ruj = "-"
        for r in range(len(df_ruj)):
            nama_r = ambil_nilai(df_ruj, r, "Nama Pasien", ambil_nilai(df_ruj, r, "nama pasien", "-"))
            nik_r = ambil_nilai(df_ruj, r, "NIK", ambil_nilai(df_ruj, r, "nik", "-"))
            if (nik != "-" and nik_r == nik) or (nama != "-" and nama_r.lower() == nama.lower()):
                asal_ruj = ambil_nilai(df_ruj, r, "Asal Rujukan", ambil_nilai(df_ruj, r, "asal rujukan", "-"))
                break

        posisi_kamar = "-"
        tgl_masuk = "-"
        tgl_keluar = "-"
        for k in range(len(df_kamar)):
            status_k = ambil_nilai(df_kamar, k, "status", "-")
            pasien_k = ambil_nilai(df_kamar, k, "pasien", "-")
            if status_k in ["Dipesan", "Terisi"] and pasien_k.lower() == nama.lower():
                posisi_kamar = f"Kamar {ambil_nilai(df_kamar, k, 'nomor kamar')} ({status_k})"
                tgl_masuk = ambil_nilai(df_kamar, k, "tgl masuk", "-")
                tgl_keluar = ambil_nilai(df_kamar, k, "tgl keluar", "-")
                break

        daftar_baris.append([nama, nik, usn, pw, asal_ruj, posisi_kamar, tgl_masuk, tgl_keluar])
        nama_tercatat.add(nama.lower())

    for k in range(len(df_kamar)):
        status_k = ambil_nilai(df_kamar, k, "status", "-")
        pasien_k = ambil_nilai(df_kamar, k, "pasien", "-")
        if status_k in ["Dipesan", "Terisi"] and pasien_k != "-" and pasien_k.lower() not in nama_tercatat:
            asal_ruj = "-"
            for r in range(len(df_ruj)):
                nama_r = ambil_nilai(df_ruj, r, "Nama Pasien", ambil_nilai(df_ruj, r, "nama pasien", "-"))
                if nama_r.lower() == pasien_k.lower():
                    asal_ruj = ambil_nilai(df_ruj, r, "Asal Rujukan", ambil_nilai(df_ruj, r, "asal rujukan", "-"))
                    break
            daftar_baris.append([
                pasien_k, "-", "-", "-", asal_ruj,
                f"Kamar {ambil_nilai(df_kamar, k, 'nomor kamar')} ({status_k})",
                ambil_nilai(df_kamar, k, "tgl masuk", "-"),
                ambil_nilai(df_kamar, k, "tgl keluar", "-")
            ])

    if len(daftar_baris) == 0:
        print("    [!] Belum ada data pasien.")
    else:
        tampilkan_tabel(
            ["Nama Pasien", "NIK", "Username", "Password", "Asal Rujukan", "Posisi Kamar", "Tgl Masuk", "Tgl Keluar"],
            daftar_baris
        )
    input("\nTekan Enter untuk melanjutkan...")


def ubah_data_pasien():
    bersihkan_layar()
    tampilkan_header()
    print("\n    --- UBAH DATA PASIEN RAWAT INAP ---\n")
    if not cek_file_tersedia(file_kamar):
        input("\nTekan Enter untuk melanjutkan...")
        return
    df_kamar = baca_csv(file_kamar)
    if df_kamar.empty:
        input("\nTekan Enter untuk melanjutkan...")
        return
    if len(df_kamar) == 0:
        print("\n    [!] Belum ada data kamar.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    baris = pilih_kamar(df_kamar, "Nomor Kamar yang ingin diubah")
    if baris < 0:
        return
    nomor = ambil_nilai(df_kamar, baris, "nomor kamar")

    status = ambil_nilai(df_kamar, baris, "status")
    if status in ["Tersedia", "Kosong"]:
        print(f"\n    [!] Kamar {nomor} masih kosong, belum ada data pasien.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    nama = ambil_nilai(df_kamar, baris, "pasien")
    tgl_masuk = ambil_nilai(df_kamar, baris, "tgl masuk")
    tgl_keluar = ambil_nilai(df_kamar, baris, "tgl keluar")

    print(f"\n    Data saat ini untuk Kamar {nomor}:")
    print(f"    - Pasien     : {nama}")
    print(f"    - Status     : {status}")
    print(f"    - Tgl Masuk  : {tgl_masuk}")
    print(f"    - Tgl Keluar : {tgl_keluar}")
    print("    (Kosongkan jika tidak ingin diubah)\n")

    while True:
        nama_baru = input("    Nama pasien baru                 : ").strip()
        if nama_baru == "":
            break
        if nama_valid(nama_baru):
            nama = nama_baru
            break
        print("    [!] Nama pasien hanya boleh berisi huruf dan spasi.")

    batas_awal = hari_ini()
    try:
        batas_awal = ubah_ke_tanggal(tgl_masuk)
        if batas_awal > hari_ini():
            batas_awal = hari_ini()
    except ValueError:
        pass

    while True:
        teks = input("    Tanggal masuk baru (YYYY-MM-DD)  : ").strip()
        if teks == "":
            break
        tanggal = baca_tanggal(teks)
        if tanggal is None:
            continue
        if tanggal < batas_awal:
            print("    [!] Peringatan: Tanggal masuk tidak masuk akal / terlalu lampau.")
            continue
        tgl_masuk = str(tanggal)
        break

    patokan_masuk = ubah_ke_tanggal(tgl_masuk)
    while True:
        teks = input("    Tanggal keluar baru (YYYY-MM-DD) : ").strip()
        if teks == "":
            if tgl_keluar == "-":
                break
            tanggal = ubah_ke_tanggal(tgl_keluar)
        else:
            tanggal = baca_tanggal(teks)
            if tanggal is None:
                continue

        selisih = selisih_hari(patokan_masuk, tanggal)
        if selisih < 1:
            print("    [!] Peringatan: Tanggal keluar harus setelah tanggal masuk (isi tanggal keluar baru).")
            continue
        if selisih > 30:
            print("    [!] Peringatan: Lama penyewaan kamar maksimal 30 hari (isi tanggal keluar baru).")
            continue
        tgl_keluar = str(tanggal)
        break

    if not tanya_yakin(f"Simpan perubahan data pasien kamar {nomor}?"):
        print("\n    [!] Perubahan dibatalkan.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    df_kamar.loc[baris, "pasien"] = nama
    df_kamar.loc[baris, "tgl masuk"] = tgl_masuk
    df_kamar.loc[baris, "tgl keluar"] = tgl_keluar
    df_kamar.to_csv(file_kamar, index=False)
    print(f"\n    [OK] Data pasien kamar {nomor} berhasil diperbarui!")
    input("\nTekan Enter untuk melanjutkan...")


def checkout_pasien():
    bersihkan_layar()
    tampilkan_header()
    print("\n    --- CHECKOUT PASIEN & PERHITUNGAN REFUND ---\n")
    if not cek_file_tersedia(file_kamar):
        input("\nTekan Enter untuk melanjutkan...")
        return
    df_kamar = baca_csv(file_kamar)
    if df_kamar.empty:
        input("\nTekan Enter untuk melanjutkan...")
        return

    daftar_terisi = []
    for i in range(len(df_kamar)):
        if ambil_nilai(df_kamar, i, "status") == "Terisi":
            daftar_terisi.append(i)
    if len(daftar_terisi) == 0:
        print("\n    [!] Belum ada pasien berstatus Terisi untuk di-checkout.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    baris = pilih_kamar(df_kamar, "Nomor Kamar pasien yang akan checkout", "Terisi", daftar_terisi)
    if baris < 0:
        return

    nomor = ambil_nilai(df_kamar, baris, "nomor kamar")
    tipe = ambil_nilai(df_kamar, baris, "tipe kamar")
    pasien = ambil_nilai(df_kamar, baris, "pasien")
    no_nota = ambil_nilai(df_kamar, baris, "no nota", "-")
    tarif = ambil_tarif(df_kamar, baris)
    tgl_masuk = df_kamar.loc[baris, "tgl masuk"]
    tgl_keluar = df_kamar.loc[baris, "tgl keluar"]

    masuk = ubah_ke_tanggal(tgl_masuk)
    hari_rencana = hitung_lama_inap(df_kamar, baris)
    hari_terpakai = selisih_hari(masuk, hari_ini())
    if hari_terpakai < 1:
        hari_terpakai = 1
    if hari_terpakai > hari_rencana:
        hari_terpakai = hari_rencana

    total_dibayar = tarif * hari_rencana
    biaya_terpakai = tarif * hari_terpakai
    dana_kembali = total_dibayar - biaya_terpakai

    print(f"\n    Rincian Checkout Kamar {nomor}:")
    print(f"    - Pasien         : {pasien}")
    print(f"    - Tarif / Hari   : {format_rupiah(tarif)}")
    print(f"    - Lama Rencana   : {hari_rencana} hari (Total Dibayar: {format_rupiah(total_dibayar)})")
    print(f"    - Hari Terpakai  : {hari_terpakai} hari")
    print(f"    - Biaya Terpakai : {format_rupiah(biaya_terpakai)}")
    print(f"    - Dana Kembali   : {format_rupiah(dana_kembali)}")

    no_rekening = "-"
    if dana_kembali > 0:
        no_rekening = cari_rekening_pasien(pasien)
        if no_rekening != "-":
            print(f"    - Rekening Refund: {no_rekening}")
        else:
            while True:
                no_rekening = input("    Nomor Rekening Pasien untuk Refund: ").strip()
                if no_rekening.isdigit() and 5 <= len(no_rekening) <= 10:
                    break
                print("    [!] Nomor rekening harus 5 sampai 10 ANGKA.")

    if not tanya_yakin(f"Konfirmasi checkout pasien dari kamar {nomor}?"):
        print("\n    [!] Checkout dibatalkan.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    simpan_riwayat_rawat(
        no_nota, "Checkout", nomor, tipe, pasien, tgl_masuk, tgl_keluar,
        hari_terpakai, biaya_terpakai, dana_kembali, no_rekening
    )
    kosongkan_kamar(df_kamar, baris)

    print(f"\n    [OK] Checkout kamar {nomor} selesai! Kamar kembali Tersedia.")
    if dana_kembali > 0:
        print(f"    [INFO REFUND] Dana sebesar {format_rupiah(dana_kembali)} sudah dikembalikan ke rekening {no_rekening}.")
    input("\nTekan Enter untuk melanjutkan...")


def batalkan_pemesanan_kamar():
    bersihkan_layar()
    tampilkan_header()
    print("\n    --- BATALKAN PEMESANAN KAMAR PASIEN ---\n")
    if not cek_file_tersedia(file_kamar):
        input("\nTekan Enter untuk melanjutkan...")
        return
    df_kamar = baca_csv(file_kamar)
    if df_kamar.empty:
        input("\nTekan Enter untuk melanjutkan...")
        return

    daftar_dipesan = []
    for i in range(len(df_kamar)):
        if ambil_nilai(df_kamar, i, "status") == "Dipesan":
            daftar_dipesan.append(i)
    if len(daftar_dipesan) == 0:
        print("\n    [!] Belum ada pemesanan kamar yang menunggu pembayaran.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    baris = pilih_kamar(df_kamar, "Nomor Kamar yang pemesanannya dibatalkan", "Dipesan", daftar_dipesan)
    if baris < 0:
        return

    nomor = ambil_nilai(df_kamar, baris, "nomor kamar")
    pasien = ambil_nilai(df_kamar, baris, "pasien")
    if not tanya_yakin(f"Yakin membatalkan pemesanan kamar {nomor} atas nama {pasien}?"):
        print("\n    [!] Pembatalan dibatalkan.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    nota_batal_adm = ambil_nilai(df_kamar, baris, "no nota", "-")
    simpan_riwayat_rawat(
        nota_batal_adm,
        "Pembatalan Reservasi",
        nomor,
        ambil_nilai(df_kamar, baris, "tipe kamar"),
        pasien,
        ambil_nilai(df_kamar, baris, "tgl masuk"),
        ambil_nilai(df_kamar, baris, "tgl keluar"),
        0, 0, 0, "-"
    )
    kosongkan_kamar(df_kamar, baris)
    print(f"\n    [OK] Pemesanan kamar {nomor} berhasil dibatalkan.")
    input("\nTekan Enter untuk melanjutkan...")


def menu_kelola_data_pasien():
    while True:
        bersihkan_layar()
        tampilkan_header()
        print("\n    === KELOLA DATA PASIEN ===\n")
        print("    1. Tampilkan Data Pasien")
        print("    2. Ubah Data Pasien")
        print("    3. Checkout Pasien")
        print("    4. Batalkan Pesanan Kamar")
        print("    0. Kembali ke Menu Admin")
        pilihan = input("\n    Pilih menu: ").strip()
        if pilihan == "1":
            lihat_data_pasien()
        elif pilihan == "2":
            ubah_data_pasien()
        elif pilihan == "3":
            checkout_pasien()
        elif pilihan == "4":
            batalkan_pemesanan_kamar()
        elif pilihan == "0":
            break
        else:
            print("\n    [!] Pilihan tidak valid!")
            input("\nTekan Enter untuk melanjutkan...")


def tampilkan_data_rujukan():
    bersihkan_layar()
    tampilkan_header()

    print("\n========== DATA SURAT RUJUKAN ==========\n")
    if not cek_file_tersedia(file_rujukan):
        input("\nTekan Enter untuk kembali...")
        return

    data_rujukan = pd.read_csv(file_rujukan, dtype=str).fillna("-")
    if len(data_rujukan) == 0:
        print("[!]Belum ada data surat rujukan!")
        input("\nTekan Enter untuk kembali...")
        return
    else:
        baris_ruj = []
        for i in range(len(data_rujukan)):
            baris_ruj.append([
                ambil_nilai(data_rujukan, i, "No Rujukan"),
                ambil_nilai(data_rujukan, i, "Nama Pasien"),
                ambil_nilai(data_rujukan, i, "NIK"),
                ambil_nilai(data_rujukan, i, "Asal Rujukan"),
                ambil_nilai(data_rujukan, i, "Status Rujukan")
            ])
        tampilkan_tabel(
            ["No Rujukan", "Nama Pasien", "NIK", "Asal Rujukan", "Status Rujukan"],
            baris_ruj
        )

        input("\n   Tekan Enter untuk kembali...")


def tambah_data_rujukan():
    bersihkan_layar()
    tampilkan_header()

    print("\n========== TAMBAH DATA SURAT RUJUKAN ==========")
    print("=========== [Tekan 0 untuk kembali] ===========")
    if not cek_file_tersedia(file_rujukan):
        input("\n   Tekan Enter untuk kembali...")
        return

    data_rujukan = pd.read_csv(file_rujukan, dtype=str).fillna("-")

    while True:
        no_rujukan = input("No Rujukan      : ").strip().upper()
        if no_rujukan == "0":
            print("\n   Input dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        if no_rujukan == "":
            print("\n[!] Nomor Rujukan Harus Diisi!")
        elif cari_baris(data_rujukan, "No Rujukan", no_rujukan) != -1:
            print("\n[!] Nomor Rujukan sudah terdaftar!")
        else:
            break

    while True:
        nama_pasien = input("Nama Pasien    : ").strip().title()
        if nama_pasien == "0":
            print("\n   Input dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        elif nama_pasien == "":
            print("\n[!] Nama Pasien harus diisi!")
        elif not nama_pasien.replace(" ", "").isalpha():
            print("\n[!] Nama Pasien harus berupa huruf!")
        else:
            break

    while True:
        nik = input("NIK    : ").strip()
        if nik == "0":
            print("\n   Input dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        elif nik == "":
            print("\n[!] NIK harus diisi!")
        elif not nik.isdigit() or len(nik) != 16:
            print("\n[!] NIK harus 16 ANGKA!")
        else:
            break

    while True:
        asal_rujukan = input("Asal Rujukan (Dokter/Puskesmas)    : ").strip().title()
        if asal_rujukan == "0":
            print("\n   Input dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        elif asal_rujukan == "":
            print("\n[!] Asal Rujukan harus diisi!")
        elif asal_rujukan not in ["Dokter", "Puskesmas"]:
            print("\n[!] Asal Rujukan belum terdaftar!")
        else:
            break

    while True:
        konfirmasi = input("\n  Yakin ingin menyimpan data ini? (Y/N)   : ").strip().upper()
        if konfirmasi == "Y":
            break
        elif konfirmasi == "N":
            print("\n Penyimpanan Data dibatalkan")
            input("\n   Tekan Enter untuk kembali...")
            return
        else:
            print("Mohon masukan jawaban yang benar (Y untuk Ya dan N untuk Tidak)  : ")

    data_baru = len(data_rujukan)
    data_rujukan.loc[data_baru] = [no_rujukan, nama_pasien, nik, asal_rujukan, "Aktif"]
    data_rujukan.to_csv(file_rujukan, index=False)
    simpan_riwayat_rujukan_log(no_rujukan, nama_pasien, nik, asal_rujukan, "Aktif")

    print(f"\nSurat Rujukan Nomor {no_rujukan} berhasil disimpan!")
    input("\n   Tekan Enter untuk kembali...")


def ubah_data_rujukan():
    bersihkan_layar()
    tampilkan_header()

    print("\n========== UBAH DATA SURAT RUJUKAN ==========")
    print("============ Tekan 0 untuk kembali ===========")
    if not cek_file_tersedia(file_rujukan):
        input("\n   Tekan Enter untuk kembali...")
        return

    data_rujukan = pd.read_csv(file_rujukan, dtype=str).fillna("-")

    if len(data_rujukan) == 0:
        print("     [!]Belum ada data surat rujukan!    ")
        input("\n   Tekan Enter untuk kembali...")
        return
    else:
        baris_ruj = []
        for i in range(len(data_rujukan)):
            baris_ruj.append([
                ambil_nilai(data_rujukan, i, "No Rujukan"),
                ambil_nilai(data_rujukan, i, "Nama Pasien"),
                ambil_nilai(data_rujukan, i, "NIK"),
                ambil_nilai(data_rujukan, i, "Asal Rujukan"),
                ambil_nilai(data_rujukan, i, "Status Rujukan")
            ])
        tampilkan_tabel(
            ["No Rujukan", "Nama Pasien", "NIK", "Asal Rujukan", "Status Rujukan"],
            baris_ruj
        )

    while True:
        no_ubah = input("Masukan Nomor Rujukan yang ingin diubah   : ").strip().upper()
        if no_ubah == "0":
            print("\n   Perubahan dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        elif no_ubah == "":
            print("\n[!] No Rujukan harus diisi!")
        else:
            index_target = -1
            for i in range(len(data_rujukan)):
                if data_rujukan["No Rujukan"].iloc[i].strip().upper() == no_ubah:
                    index_target = i
                    break
            if index_target != -1:
                break
            print("\n[!] No Rujukan tidak ditemukan!")

    while True:
        nama_baru = input("Nama Pasien    : ").strip().title()
        if nama_baru == "0":
            print("\n   Perubahan dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        elif not nama_baru.replace(" ", "").isalpha():
            print("\n[!] Nama Pasien harus berupa huruf!")
        else:
            break

    while True:
        nik_baru = input("NIK    : ").strip()
        if nik_baru == "0":
            print("\n   Perubahan dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        elif not nik_baru.isdigit() or len(nik_baru) != 16:
            print("\n[!] NIK harus 16 ANGKA!")
        else:
            break

    while True:
        asal_baru = input("Asal Rujukan (Dokter/Puskesmas)    : ").strip().title()
        if asal_baru == "0":
            print("\n   Perubahan dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        elif asal_baru not in ["Dokter", "Puskesmas"]:
            print("\n[!] Asal Rujukan belum terdaftar!")
        else:
            break

    while True:
        konfirmasi = input("\n  Yakin ingin menyimpan data ini? (Y/N)   : ").strip().upper()
        if konfirmasi == "Y":
            break
        elif konfirmasi == "N":
            print("\n Penyimpanan Data dibatalkan")
            input("\n   Tekan Enter untuk kembali...")
            return
        else:
            print("Mohon masukan jawaban yang benar (Y untuk Ya dan N untuk Tidak)  : ")

    status_saat_ini = data_rujukan.loc[index_target, "Status Rujukan"]
    data_rujukan.loc[index_target, "Nama Pasien"] = nama_baru
    data_rujukan.loc[index_target, "NIK"] = nik_baru
    data_rujukan.loc[index_target, "Asal Rujukan"] = asal_baru
    data_rujukan.to_csv(file_rujukan, index=False)
    simpan_riwayat_rujukan_log(no_ubah, nama_baru, nik_baru, asal_baru, status_saat_ini)

    print("\n   Data Surat Rujukan berhasil diubah")
    input("\n   Tekan Enter untuk kembali...")


def hapus_data_rujukan():
    bersihkan_layar()
    tampilkan_header()

    print("\n========== HAPUS DATA SURAT RUJUKAN ==========")
    print("=========== Tekan 0 untuk kembali ===========")
    if not cek_file_tersedia(file_rujukan):
        input("\n   Tekan Enter untuk kembali...")
        return

    data_rujukan = pd.read_csv(file_rujukan, dtype=str).fillna("-")

    if len(data_rujukan) == 0:
        print("     [!]Belum ada data surat rujukan!    ")
        input("\n   Tekan Enter untuk kembali...")
        return
    else:
        baris_ruj = []
        for i in range(len(data_rujukan)):
            baris_ruj.append([
                ambil_nilai(data_rujukan, i, "No Rujukan"),
                ambil_nilai(data_rujukan, i, "Nama Pasien"),
                ambil_nilai(data_rujukan, i, "NIK"),
                ambil_nilai(data_rujukan, i, "Asal Rujukan"),
                ambil_nilai(data_rujukan, i, "Status Rujukan")
            ])
        tampilkan_tabel(
            ["No Rujukan", "Nama Pasien", "NIK", "Asal Rujukan", "Status Rujukan"],
            baris_ruj
        )

    while True:
        no_ubah = input("Masukan Nomor Rujukan yang ingin dihapus   : ").strip().upper()
        if no_ubah == "0":
            print("\n   Penghapusan dibatalkan    ")
            input("\n   Tekan Enter untuk kembali...")
            return
        elif no_ubah == "":
            print("\n[!] No Rujukan harus diisi!")
        else:
            index_target = -1
            for i in range(len(data_rujukan)):
                if data_rujukan["No Rujukan"].iloc[i].strip().upper() == no_ubah:
                    index_target = i
                    break
            if index_target != -1:
                break
            print("[!] No Rujukan tidak ditemukan!")

    while True:
        konfirmasi = input(f"\nYakin ingin menghapus data rujukan nomor {no_ubah}? (Y/N) : ").strip().upper()
        if konfirmasi == "Y":
            break
        elif konfirmasi == "N":
            print("\n Penghapusan Data dibatalkan")
            input("\n   Tekan Enter untuk kembali...")
            return
        else:
            print("Mohon masukan jawaban yang benar (Y untuk Ya dan N untuk Tidak)  : ")

    nama_dihapus = data_rujukan.loc[index_target, "Nama Pasien"]
    nik_dihapus = data_rujukan.loc[index_target, "NIK"]
    asal_dihapus = data_rujukan.loc[index_target, "Asal Rujukan"]
    data_rujukan = data_rujukan.drop(index_target).reset_index(drop=True)
    data_rujukan.to_csv(file_rujukan, index=False)
    simpan_riwayat_rujukan_log(no_ubah, nama_dihapus, nik_dihapus, asal_dihapus, "Dihapus")

    print("\nData surat rujukan berhasil dihapus.")
    input("\nTekan Enter untuk kembali...")


def lihat_riwayat_rujukan():
    bersihkan_layar()
    tampilkan_header()
    print("\n    --- RIWAYAT DATA SURAT RUJUKAN ---\n")
    if not cek_file_tersedia(file_riwayat_rujukan):
        input("\n   Tekan Enter untuk kembali...")
        return

    data_riwayat = pd.read_csv(file_riwayat_rujukan, dtype=str).fillna("-")
    if len(data_riwayat) == 0:
        print("     [!]Belum ada data surat rujukan!    ")
        input("\n   Tekan Enter untuk kembali...")
        return
    else:
        baris_riw_ruj = []
        for i in range(len(data_riwayat)):
            baris_riw_ruj.append([
                ambil_nilai(data_riwayat, i, "No Rujukan"),
                ambil_nilai(data_riwayat, i, "Nama Pasien"),
                ambil_nilai(data_riwayat, i, "NIK"),
                ambil_nilai(data_riwayat, i, "Asal Rujukan"),
                ambil_nilai(data_riwayat, i, "Status Rujukan"),
                ambil_nilai(data_riwayat, i, "Tanggal")
            ])
        tampilkan_tabel(
            ["No Rujukan", "Nama Pasien", "NIK", "Asal Rujukan", "Status Rujukan", "Tanggal"],
            baris_riw_ruj
        )

    input("\n   Tekan Enter untuk kembali...")


def menu_kelola_surat_rujukan():
    while True:
        bersihkan_layar()
        tampilkan_header()
        print("========== KELOLA DATA SURAT RUJUKAN ==========")
        print("""
        1. Tampilkan Data Surat Rujukan
        2. Tambah Data Surat Rujukan
        3. Ubah Data Surat Rujukan
        4. Hapus Data Surat Rujukan
        5. Riwayat Surat Rujukan
        0. Kembali ke Menu Admin
        """)
        pilihan = input("\n  Pilih Menu  : ").strip()

        if pilihan == "1":
            tampilkan_data_rujukan()
        elif pilihan == "2":
            tambah_data_rujukan()
        elif pilihan == "3":
            ubah_data_rujukan()
        elif pilihan == "4":
            hapus_data_rujukan()
        elif pilihan == "5":
            lihat_riwayat_rujukan()
        elif pilihan == "0":
            print("\n   Keluar dari menu Kelola Data Surat Rujukan")
            break
        else:
            print("\n   [!] Pilihan tidak valid!")
            input("\n   Tekan Enter untuk coba lagi...")


def menu_pemesanan_kamar():
    bersihkan_layar()
    tampilkan_header()
    print("\n    === MENU PEMESANAN KAMAR RAWAT INAP ===\n")
    print("    (Ketik 0 untuk kembali ke Menu Admin)\n")

    if not cek_file_tersedia(file_rujukan) or not cek_file_tersedia(file_kamar):
        input("\nTekan Enter untuk melanjutkan...")
        return

    df_rujukan = baca_csv(file_rujukan)
    df_kamar = baca_csv(file_kamar)

    if len(df_rujukan) == 0:
        print("\n    [!] Belum ada data surat rujukan terdaftar. Tambahkan surat rujukan terlebih dahulu.")
        input("\nTekan Enter untuk melanjutkan...")
        return
    
    while True:
        no_rujukan = input("    Nomor Surat Rujukan            : ").strip().upper()
        if no_rujukan == "0":
            return
        if no_rujukan == "":
            print("    [!] Nomor surat rujukan tidak boleh kosong.")
            continue
        break

    while True:
        nama_pasien = input("    Nama Pasien                    : ").strip().title()
        if nama_pasien == "0":
            return
        if nama_pasien == "" or not nama_valid(nama_pasien):
            print("    [!] Nama pasien harus diisi dan hanya berupa huruf.")
            continue
        break

    while True:
        nik = input("    NIK                            : ").strip()
        if nik == "0":
            return
        if not nik.isdigit() or len(nik) != 16:
            print("    [!] NIK harus 16 digit angka.")
            continue
        break

    while True:
        asal_rujukan = input("    Asal Rujukan (Dokter/Puskesmas): ").strip().title()
        if asal_rujukan == "0":
            return
        if asal_rujukan not in ["Dokter", "Puskesmas"]:
            print("    [!] Asal rujukan harus 'Dokter' atau 'Puskesmas'.")
            continue
        break

    idx_ruj = -1
    for i in range(len(df_rujukan)):
        no_r_csv = ambil_nilai(df_rujukan, i, "No Rujukan", "").upper()
        nama_csv = ambil_nilai(df_rujukan, i, "Nama Pasien", "").lower()
        nik_csv = ambil_nilai(df_rujukan, i, "NIK", "")
        asal_csv = ambil_nilai(df_rujukan, i, "Asal Rujukan", "").title()
        if (
            no_r_csv == no_rujukan
            and nama_csv == nama_pasien.lower()
            and nik_csv == nik
            and asal_csv == asal_rujukan
        ):
            idx_ruj = i
            break

    if idx_ruj == -1:
        print("\n    [!] Surat rujukan tidak valid! Nomor Rujukan, Nama Pasien, NIK, dan Asal Rujukan harus sesuai data terdaftar.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    status_ruj = ambil_nilai(df_rujukan, idx_ruj, "Status Rujukan", "-")
    if status_ruj != "Aktif":
        print(f"\n    [!] Surat rujukan berstatus '{status_ruj}' (hanya surat rujukan 'Aktif' yang dapat digunakan).")
        input("\nTekan Enter untuk melanjutkan...")
        return

    if os.path.exists(file_akun_pasien):
        df_akun = baca_csv(file_akun_pasien)
        if len(df_akun) > 0:
            cocok_akun = False
            ada_nik_atau_nama = False
            for a in range(len(df_akun)):
                nama_a = ambil_nilai(df_akun, a, "nama lengkap", "").lower()
                nik_a = ambil_nilai(df_akun, a, "nik", "")
                if nik_a == nik or nama_a == nama_pasien.lower():
                    ada_nik_atau_nama = True
                    if nik_a == nik and nama_a == nama_pasien.lower():
                        cocok_akun = True
                        break
            if ada_nik_atau_nama and not cocok_akun:
                print("\n    [!] Data Nama Pasien dan NIK pada surat rujukan tidak cocok dengan data akun pasien terdaftar!")
                input("\nTekan Enter untuk melanjutkan...")
                return

    print("\n    [OK] Surat rujukan tervalidasi! Silakan pilih kamar di bawah ini.")

    daftar_tersedia = []
    baris_kamar_tampil = []
    for i in range(len(df_kamar)):
        st = ambil_nilai(df_kamar, i, "status", "-")
        if st in ["Tersedia", "Kosong"]:
            daftar_tersedia.append(i)
        baris_kamar_tampil.append([
            ambil_nilai(df_kamar, i, "nomor kamar"),
            ambil_nilai(df_kamar, i, "tipe kamar"),
            ambil_nilai(df_kamar, i, "fasilitas"),
            ambil_nilai(df_kamar, i, "tarif per hari"),
            st,
            ambil_nilai(df_kamar, i, "pasien"),
            ambil_nilai(df_kamar, i, "tgl masuk"),
            ambil_nilai(df_kamar, i, "tgl keluar")
        ])

    print("\n========== DAFTAR DATA KAMAR ==========")
    if len(baris_kamar_tampil) == 0:
        print("\n    [!] Belum ada data kamar di sistem.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    tampilkan_tabel(
        ["Nomor Kamar", "Tipe Kamar", "Fasilitas Kamar", "Harga Kamar", "Status", "Nama Pasien", "Tanggal Masuk", "Tanggal Keluar"],
        baris_kamar_tampil
    )

    sudah_punya_kamar = False
    for k_idx in range(len(df_kamar)):
        st_k = ambil_nilai(df_kamar, k_idx, "status", "-")
        psn_k = ambil_nilai(df_kamar, k_idx, "pasien", "-").strip().lower()
        if st_k in ["Dipesan", "Terisi"] and psn_k == nama_pasien.strip().lower():
            sudah_punya_kamar = True
            break

    if sudah_punya_kamar:
        print(f"\n    [!] Pasien '{nama_pasien}' sudah memiliki kamar aktif (Dipesan/Terisi). Maksimal 1 kamar per pasien.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    if len(daftar_tersedia) == 0:
        print("\n    [!] Semua kamar sedang terisi atau dipesan.")
        input("\nTekan Enter untuk melanjutkan...")
        return

    baris_pilih = pilih_kamar(df_kamar, "Masukkan Nomor Kamar yang ingin dipesan", None, daftar_tersedia)
    if baris_pilih < 0:
        return

    while True:
        tgl_masuk_in = input(f"    Tanggal Masuk (YYYY-MM-DD, kosong = {hari_ini()}): ").strip()
        if tgl_masuk_in == "0":
            return
        if tgl_masuk_in == "":
            tgl_masuk = hari_ini()
            break
        tgl_valid = baca_tanggal(tgl_masuk_in)
        if tgl_valid is not None:
            tgl_masuk = tgl_valid
            break

    while True:
        lama_in = input("    Lama menginap (berapa hari, 1-30)            : ").strip()
        if lama_in == "0":
            return
        if not lama_in.isdigit() or int(lama_in) < 1 or int(lama_in) > 30:
            print("    [!] Lama menginap harus angka antara 1 sampai 30 hari.")
            continue
        lama_hari = int(lama_in)
        break

    tgl_keluar = hari_ke_tanggal(tanggal_ke_hari(tgl_masuk) + lama_hari)
    no_kamar_pilih = ambil_nilai(df_kamar, baris_pilih, "nomor kamar")
    tipe_kamar_pilih = ambil_nilai(df_kamar, baris_pilih, "tipe kamar")
    tarif_pilih = ambil_tarif(df_kamar, baris_pilih)
    total_tagihan = tarif_pilih * lama_hari

    no_nota_baru = buat_nomor_nota(no_kamar_pilih, tipe_kamar_pilih, no_rujukan)

    df_kamar.at[baris_pilih, "status"] = "Dipesan"
    df_kamar.at[baris_pilih, "pasien"] = nama_pasien
    df_kamar.at[baris_pilih, "tgl masuk"] = tgl_masuk
    df_kamar.at[baris_pilih, "tgl keluar"] = tgl_keluar
    df_kamar.at[baris_pilih, "no nota"] = no_nota_baru
    try:
        df_kamar.to_csv(file_kamar, index=False)
    except PermissionError:
        print(f"\n    [!] Gagal menyimpan '{file_kamar}' karena file sedang terbuka.")
        input("\nTekan Enter untuk melanjutkan...")
        return
    except Exception as e:
        print(f"\n    [!] Gagal menyimpan '{file_kamar}': {e}")
        input("\nTekan Enter untuk melanjutkan...")
        return

    df_rujukan.at[idx_ruj, "Status Rujukan"] = "Terpakai"
    try:
        df_rujukan.to_csv(file_rujukan, index=False)
    except PermissionError:
        print(f"\n    [!] Gagal menyimpan '{file_rujukan}' karena file sedang terbuka.")
        input("\nTekan Enter untuk melanjutkan...")
        return
    except Exception as e:
        print(f"\n    [!] Gagal menyimpan '{file_rujukan}': {e}")
        input("\nTekan Enter untuk melanjutkan...")
        return
    simpan_riwayat_rujukan_log(no_rujukan, nama_pasien, nik, asal_rujukan, "Terpakai")

    cetak_nota_bukti_pesan(
        no_nota_baru, nama_pasien, no_kamar_pilih,
        tgl_masuk, tgl_keluar, lama_hari, total_tagihan, "Belum Lunas (Dipesan)"
    )
    print(f"\n    [OK] Pemesanan Kamar {no_kamar_pilih} berhasil! Nomor Nota: {no_nota_baru}")
    input("\n    Tekan Enter untuk kembali ke Menu Admin...")


def menu_admin(nama_admin="Administrator"):
    while True:
        bersihkan_layar()
        tampilkan_header()
        print(f"=== MENU ADMIN ({nama_admin}) ===")
        print("1. Kelola Data Kamar")
        print("2. Kelola Data Pasien")
        print("3. Kelola Surat Rujukan")
        print("4. Menu Pemesanan Kamar")
        print("0. Logout")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            menu_kelola_kamar()
        elif pilihan == "2":
            menu_kelola_data_pasien()
        elif pilihan == "3":
            menu_kelola_surat_rujukan()
        elif pilihan == "4":
            menu_pemesanan_kamar()
        elif pilihan == "0":
            break
        else:
            print("[!] Pilihan tidak valid!")
            input("\nTekan Enter untuk melanjutkan...")


def login_pengguna():
    while True:
        tampilkan_header()
        print("--- LOGIN PENGGUNA (ketik 0 pada Username untuk kembali) ---")

        username = input("Username : ").strip().lower()
        if username == "0":
            return
        if username == "":
            print("[!] Username tidak boleh kosong. Silakan coba lagi.")
            input("\nTekan Enter untuk melanjutkan...")
            continue
        if not username.isalpha():
            print("[!] Username  harus huruf")
            input("\nTekan Enter untuk melanjutkan...")
            continue
        password = input("Password : ")
        if password == "":
            print("[!] Password tidak boleh kosong. Silakan coba lagi.")
            input("\nTekan Enter untuk melanjutkan...")
            continue
        if not password.isdigit():
            print("[!] Password harus angka")
            input("\nTekan Enter untuk melanjutkan...")
            continue

        if os.path.exists(file_akun_admin):
            df_admin = baca_csv(file_akun_admin)
            idx_adm = cari_baris(df_admin, "username", username)
            if idx_adm != -1 and df_admin.at[idx_adm, "password"] == password:
                role_adm = ambil_nilai(df_admin, idx_adm, "role", "admin").lower()
                nama_adm = ambil_nilai(df_admin, idx_adm, "nama lengkap", "Administrator")
                if role_adm == "admin":
                    print(f"[OK] Login Admin berhasil! Selamat datang, {nama_adm}.")
                    input("\nTekan Enter untuk melanjutkan...")
                    menu_admin(nama_adm)
                    return

        if os.path.exists(file_akun_pasien):
            df_pasien = baca_csv(file_akun_pasien)
            idx_psn = cari_baris(df_pasien, "username", username)
            if idx_psn != -1 and df_pasien.at[idx_psn, "password"] == password:
                role_psn = ambil_nilai(df_pasien, idx_psn, "role", "pasien").lower()
                if role_psn in validasi_pasien:
                    nama_psn = ambil_nilai(df_pasien, idx_psn, "nama lengkap", username)
                    print(f"[OK] Login Pasien berhasil! Selamat datang, {nama_psn}.")
                    input("\nTekan Enter untuk melanjutkan...")
                    menu_pasien(nama_psn)
                    return

        print("[!] Username atau password salah! Silakan coba lagi.")
        input("\nTekan Enter untuk melanjutkan...")


def main():
    while True:
        tampilkan_header()
        print("=== PORTAL RUMAH SEHAT ===")
        print("[1] Login (Admin & Pasien)")
        print("[2] Registrasi Akun Pasien")
        print("[0] Keluar")
        pilih = input("Pilih menu: ").strip()
        match pilih:
            case "1":
                login_pengguna()
            case "2":
                registrasi_pasien()
            case "0":
                print("\nTerima kasih telah menggunakan sistem Rumah Sehat.")
                break
            case _:
                print("[!] Pilihan tidak tersedia.")
                input("\nTekan Enter untuk melanjutkan...")

main()
