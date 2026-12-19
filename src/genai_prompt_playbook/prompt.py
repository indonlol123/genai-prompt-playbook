"""Penyusunan prompt terstruktur dari spesifikasi tugas.

Gagasan dasarnya dari spec-driven development: tugas yang didelegasikan ke AI
ditulis sebagai spesifikasi yang jelas, bukan perintah asal. Setiap bagian
punya peran sendiri supaya hasil AI bisa diperiksa terhadap kriteria selesai.
"""

from dataclasses import dataclass, field


@dataclass
class PromptSpec:
    """Spesifikasi satu tugas yang akan didelegasikan ke AI."""

    tugas: str
    peran: str = ""
    konteks: str = ""
    batasan: list[str] = field(default_factory=list)
    format_keluaran: str = ""
    kriteria_selesai: list[str] = field(default_factory=list)

    def validasi(self) -> list[str]:
        """Kembalikan daftar masalah pada spesifikasi, kosong bila siap."""
        masalah = []
        if not self.tugas.strip():
            masalah.append("tugas wajib diisi")
        if not self.batasan:
            masalah.append("batasan kosong, AI bisa melebar ke mana-mana")
        if not self.kriteria_selesai:
            masalah.append("kriteria selesai kosong, hasil sulit diperiksa")
        return masalah


def susun_prompt(spec: PromptSpec) -> str:
    """Susun prompt teks dari spesifikasi, bagian kosong dilewati."""
    baris = []
    if spec.peran.strip():
        baris.append(f"Kamu adalah {spec.peran.strip()}.")
    if spec.konteks.strip():
        baris.append(f"Konteks: {spec.konteks.strip()}")
    baris.append(f"Tugas: {spec.tugas.strip()}")
    if spec.batasan:
        baris.append("Batasan:")
        baris.extend(f"- {b}" for b in spec.batasan)
    if spec.format_keluaran.strip():
        baris.append(f"Format keluaran: {spec.format_keluaran.strip()}")
    if spec.kriteria_selesai:
        baris.append("Kriteria selesai:")
        baris.extend(f"- {k}" for k in spec.kriteria_selesai)
    return "\n".join(baris)
