# Langkah Kecil Animation Studio — versi server online

Versi ini menggunakan MCP Streamable HTTP, agar bisa dihubungkan sebagai konektor khusus Claude yang menerima URL server. Server ini **membuat naskah, character bible, storyboard, prompt gambar/video, dan naskah affiliate**. Server ini belum menghasilkan file gambar atau video secara langsung; untuk itu tetap diperlukan layanan pembuat media terpisah.

## Cara online-kan dari HP (perlu akun GitHub dan layanan hosting)

1. Ekstrak ZIP ini di HP.
2. Buka GitHub di Chrome dan masuk/daftar akun.
3. Buat repository baru bernama `langkah-kecil-animation-studio`.
4. Unggah **isi folder** `langkah_kecil_animation_studio` ke repository (file `server.py`, `requirements.txt`, dan `render.yaml` harus berada di bagian paling atas repository, bukan di dalam folder tambahan).
5. Buka Render dan pilih New > Blueprint, lalu hubungkan repository GitHub tadi.
6. Render membaca `render.yaml`. Mulai deployment dan tunggu sampai status Live.
7. Salin alamat HTTPS layanan Render dan tambahkan `/mcp` di belakangnya. Contoh bentuk alamat: `https://NAMA-LAYANAN.onrender.com/mcp` (ini hanya contoh, bukan alamat server Anda).
8. Di Claude, pilih Tambahkan konektor kustom, tempel URL tersebut, lalu lanjutkan dan ikuti proses izin.

## Catatan penting

- URL server baru ada setelah deployment berhasil. Jangan memakai URL contoh di atas.
- Paket gratis hosting dapat tidur saat tidak digunakan dan mungkin memiliki batas pemakaian.
- Jangan masukkan kata sandi atau API key ke chat atau repository publik.
- Jika Claude menolak koneksi, periksa log deployment dan pastikan URL berakhir dengan `/mcp`.

## Alat yang tersedia

- `create_animation_package` — paket cerita dan storyboard.
- `build_character_bible` — panduan karakter konsisten.
- `make_scene_prompts` — prompt gambar dan gerakan per adegan.
- `make_one_prompt_video` — satu prompt video utuh 5–15 detik.
- `affiliate_cartoon_script` — naskah affiliate kartun.
- `production_checklist` — daftar langkah produksi.
