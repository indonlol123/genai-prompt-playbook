import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from genai_prompt_playbook import PromptSpec, ambil_template, susun_prompt


def test_susun_prompt_lengkap():
    spec = PromptSpec(
        peran="admin gudang",
        konteks="stok opname mingguan",
        tugas="buat ringkasan selisih stok",
        batasan=["jangan mengarang angka"],
        format_keluaran="tabel markdown",
        kriteria_selesai=["semua selisih tercatat"],
    )
    hasil = susun_prompt(spec)
    assert "Kamu adalah admin gudang." in hasil
    assert "Tugas: buat ringkasan selisih stok" in hasil
    assert "- jangan mengarang angka" in hasil
    assert spec.validasi() == []


def test_validasi_menangkap_kekurangan():
    spec = PromptSpec(tugas="")
    masalah = spec.validasi()
    assert len(masalah) == 3


def test_template_ada_dan_bisa_dipakai():
    spec = ambil_template("email-profesional")
    assert "{isi}" in spec.tugas


def test_template_tidak_dikenal():
    try:
        ambil_template("tidak-ada")
    except KeyError:
        return
    raise AssertionError("harusnya KeyError")
