"""Template prompt siap pakai untuk pekerjaan sehari-hari."""

from .prompt import PromptSpec

TEMPLATE: dict[str, PromptSpec] = {
    "email-profesional": PromptSpec(
        peran="asisten administrasi",
        tugas="tulis email profesional dari isi berikut: {isi}",
        batasan=[
            "bahasa Indonesia sopan dan singkat",
            "jangan menambah janji atau angka yang tidak disebutkan",
        ],
        format_keluaran="subjek, salam pembuka, isi, penutup",
        kriteria_selesai=["email siap kirim tanpa suntingan besar"],
    ),
    "ringkasan": PromptSpec(
        peran="analis",
        tugas="ringkas teks berikut menjadi poin-poin penting: {isi}",
        batasan=[
            "hanya pakai isi teks, jangan menambah fakta dari luar",
            "tandai bagian yang tidak jelas sebagai belum pasti",
        ],
        format_keluaran="daftar poin, maksimal 7 poin",
        kriteria_selesai=["semua poin utama teks asal terwakili"],
    ),
    "entri-data": PromptSpec(
        peran="admin entri data",
        tugas="rapikan data berikut ke tabel: {isi}",
        batasan=[
            "jangan mengarang nilai yang kosong, tulis kosong",
            "samakan format tanggal menjadi YYYY-MM-DD",
        ],
        format_keluaran="tabel markdown dengan kolom yang konsisten",
        kriteria_selesai=["jumlah baris sama dengan data asal"],
    ),
    "delegasi-coding": PromptSpec(
        peran="programmer pasangan",
        tugas="kerjakan tugas pemrograman berikut: {isi}",
        batasan=[
            "ikuti spesifikasi, jangan mengubah perilaku di luar tugas",
            "tulis pengujian untuk perilaku baru",
            "jelaskan keputusan yang tidak jelas di spesifikasi",
        ],
        format_keluaran="kode, pengujian, dan ringkasan perubahan",
        kriteria_selesai=["pengujian lulus", "tidak ada perilaku lama yang rusak"],
    ),
}


def ambil_template(nama: str) -> PromptSpec:
    """Ambil template berdasarkan nama, lempar KeyError bila tidak ada."""
    if nama not in TEMPLATE:
        pilihan = ", ".join(sorted(TEMPLATE))
        raise KeyError(f"template tidak dikenal: {nama}. Pilihan: {pilihan}")
    return TEMPLATE[nama]
