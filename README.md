# GenAI Prompt Playbook

Proyek Python kecil yang menggabungkan materi dari sertifikat yang saya selesaikan:

- The GenAI Prompt Playbook: Ready-Made Prompts to Boost Productivity (LinkedIn Learning)
- Generative AI: From Prompts to Partnership (LinkedIn Learning)
- Your Top AI Questions Answered: AI Literacy for Everyone (LinkedIn Learning)
- Delegating Tasks to GitHub Copilot: Building Faster, Smarter Engineering Practices (LinkedIn Learning)
- Belajar Dasar Cloud dan Gen AI di AWS (Dicoding)
- Spec-Driven Development dengan Kiro (Dicoding)

Isinya alat baris perintah untuk menyusun prompt yang terstruktur: peran, konteks, tugas, batasan, format keluaran, dan kriteria selesai. Pendekatan ini mengikuti gagasan spec-driven development, yaitu memberi instruksi dan batasan yang jelas sebelum mendelegasikan tugas ke AI, supaya hasilnya bisa dipercaya dan diperiksa.

## Cara pakai

```bash
python -m genai_prompt_playbook buat \
  --peran "admin gudang" \
  --konteks "stok opname mingguan di Excel" \
  --tugas "buat ringkasan selisih stok" \
  --batasan "jangan mengarang angka, tandai data kosong" \
  --format "tabel markdown" \
  --selesai "semua selisih tercatat dengan penyebabnya"
```

Template siap pakai juga tersedia:

```bash
python -m genai_prompt_playbook template
python -m genai_prompt_playbook pakai email-profesional --isi "minta perpanjangan tenggat laporan"
```

## Struktur

- `src/genai_prompt_playbook/` kode utama
- `specs/` spesifikasi proyek dengan gaya spec-driven
- `docs/` catatan belajar dari tiap sertifikat
- `tests/` pengujian

## Pengujian

```bash
python -m pytest
```
