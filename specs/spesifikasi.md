# Spesifikasi: GenAI Prompt Playbook

## Kebutuhan

Pengguna ingin menyusun prompt AI yang konsisten untuk pekerjaan admin,
entri data, dan pemrograman, tanpa menulis ulang struktur yang sama.

## Perilaku

1. Perintah `buat` menerima tugas, peran, konteks, batasan, format keluaran,
   dan kriteria selesai, lalu mencetak prompt terstruktur.
2. Bagian yang kosong tidak dicetak.
3. Spesifikasi tanpa batasan atau kriteria selesai diberi peringatan,
   karena hasil AI tanpa batas sulit diperiksa.
4. Perintah `template` mendaftar template siap pakai.
5. Perintah `pakai` mengisi template dengan isi pengguna.

## Di luar cakupan

- Memanggil API model AI apa pun.
- Menyimpan riwayat prompt.
- Antarmuka grafis.
