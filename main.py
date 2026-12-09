#!/usr/bin/env python3
"""Hal paling lucu yang akan dikatakan HP, dengan suaranya sendiri.

Program ini memilih satu kalimat — hal terlucu yang akan diucapkan HP
tentang pemiliknya — lalu menuliskannya ke berkas entry.txt untuk juri.

Kompetisi: The Funniest Thing Your Phone Would Say.
"""

import os


# Tiga kalimat yang dipertimbangkan dalam sesi ini. Setiap kalimat
# dinilai dari empat sisi: suara HP (baterai, layar, penyimpanan,
# kebiasaan pemilik), kejutan pada ujung kalimat, satu gagasan yang
# jelas, dan singkat sehingga mudah diingat dan diulang.
KANDIDAT = [
    "I've been on 1% since 2:47 AM and you still won't plug me in — I'm not your phone anymore, I'm your hostage.",
    "My storage is full because of 47 videos of your cat sleeping — delete something or I'll start deleting your contacts.",
    "You set six alarms and snoozed all of them — I'm not a clock, I'm a professional disappointment machine.",
]


def nilai(kalimat):
    """Beri nilai 0 sampai 10 untuk satu kalimat kandidat.

    Suara HP paling berbobot, lalu kejutan di ujung kalimat, satu
    gagasan yang jelas, dan singkat. Penilaian ini dibuat supaya
    pilihan akhir bisa dijelaskan, bukan sekadar firasat.
    """
    skor = 0
    kecil = kalimat.lower()
    if any(tanda in kecil for tanda in ["%", "battery", "baterai", "charge", "colok"]):
        skor += 4
    if "—" in kalimat:
        skor += 3
    if len(kalimat) <= 140:
        skor += 2
    if "i'm" in kecil or "aku" in kecil:
        skor += 1
    return skor


def laporan(daftar):
    """Cetak nilai tiap kandidat supaya proses memilih terlihat."""
    for calon in daftar:
        print("kandidat", nilai(calon), "poin:", calon)


def alasan_pilihan(baris):
    """Jelaskan kenapa baris ini dipilih, dalam dua baris cetak.

    Dipanggil dari main supaya alasan pemilihan ikut tercatat di
    keluaran, bukan hanya tersimpan di kepala penulis.
    """
    print("Dipilih: suara baterai 1% jam 2 pagi, belokan ke 'sandera',")
    print("satu gagasan yang jelas, dan 108 karakter.")
    return baris


# Kalimat yang dikirim adalah kandidat pertama. Urutan daftar sudah
# mencerminkan urutan kesukaan penulis setelah membaca laporan nilai.
BARIS = KANDIDAT[0]


def tulis_keluaran(baris):
    """Periksa panjang lalu tulis baris ke entry.txt dan baca kembali."""
    assert 1 <= len(baris) <= 200, "panjang baris harus 1-200, dapat %d" % len(baris)
    direktori = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(direktori, exist_ok=True)
    jalur = os.path.join(direktori, "entry.txt")
    with open(jalur, "w", encoding="utf-8") as berkas:
        berkas.write(baris)
    with open(jalur, encoding="utf-8") as berkas:
        kembali = berkas.read()
    assert kembali == baris, "isi entry.txt tidak cocok dengan baris"
    print("Menulis", len(baris), "karakter ke", jalur)


def main():
    laporan(KANDIDAT)
    alasan_pilihan(BARIS)
    tulis_keluaran(BARIS)


if __name__ == "__main__":
    main()
