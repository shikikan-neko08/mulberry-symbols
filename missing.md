# Kosakata AAC yang Belum Memiliki Simbol di Mulberry Symbols

Dokumen ini mendata seluruh kata kunci yang telah diverifikasi **tidak tersedia di paket Mulberry Symbols** beserta penanganannya sebagai entri placeholder pada `symbols.json`.

---

## 1. Daftar 10 Kata Placeholder & Klasifikasi Penanganannya

| Kosakata (ID) | Kategori | Jenis Catatan (`placeholderNote`) | Alasan Ketiadaan di Mulberry | Rekomendasi Penanganan AAC |
|---|---|---|---|---|
| **saya** | Orang & Hubungan | `disarankan foto pribadi` | Mulberry hanya memiliki huruf alfabet `I` dan alat komunikasi. Tidak ada pronomina orang pertama. | Gunakan foto asli wajah anak pengguna AAC sendiri agar komunikasi lebih intim dan personal. |
| **kamu** | Orang & Hubungan | `disarankan foto pribadi` | 0 kecocokan pronomina di Mulberry (hanya ada kata `young`). | Gunakan foto lawan bicara (orang tua / guru / terapis anak). |
| **teman** | Orang & Hubungan | `disarankan foto pribadi` | Mulberry hanya memiliki `partner` (pasangan dewasa), bukan teman sebaya anak. | Gunakan foto sahabat atau teman sekelas anak di sekolah. |
| **dapur** | Tempat | `disarankan foto pribadi` | Mulberry hanya memiliki peralatan masak (`bowl`, `baking_tray`), tidak ada simbol ruangan dapur utuh. | Gunakan foto ruang dapur rumah asli pengguna agar anak langsung mengenali lingkungannya. |
| **kamar mandi** | Tempat | `disarankan foto pribadi` | Mulberry hanya memiliki perlengkapan terpisah (`toilet`, `bath`, `shower`), tanpa ruangan kamar mandi. | Gunakan foto kamar mandi rumah asli anak (menyesuaikan adanya bak mandi/gayung/shower). |
| **kamar tidur** | Tempat | `disarankan foto pribadi` | Mulberry hanya memiliki perabot ranjang (`single_bed`, `double_bed`). | Gunakan foto tempat tidur dan selimut kamar anak sendiri. |
| **capek** | Kebutuhan Dasar | `butuh simbol` | Mulberry tidak memiliki simbol kondisi lelah fisik (hanya ada `retired` / pensiunan). | Butuh simbol visual wajah mengantuk / menghela napas, atau diarahkan ke tombol "istirahat". |
| **bosan** | Perasaan & Emosi | `butuh simbol` | 0 kecocokan di seluruh kategori perasaan (*People Feelings*). | Butuh ilustrasi wajah menopang dagu dengan tatapan lesu. |
| **terima kasih** | Sosial & Komunikasi | `butuh simbol` | 0 kecocokan ekspresi kesantunan di seluruh dataset Mulberry. | Butuh simbol gestur dua tangan mengatup di dada (*namaste*) atau isyarat sentuh dagu. |
| **maaf** | Sosial & Komunikasi | `butuh simbol` | 0 kecocokan permintaan maaf di seluruh dataset Mulberry. | Butuh simbol gestur tangan melingkar di dada (bahasa isyarat untuk *sorry*). |

---

## 2. Kata yang Berhasil Diatasi dengan Simbol Custom (Folder `custom/`)

Kata-kata berikut sebelumnya kosong di Mulberry, namun kini telah **dibuatkan simbol buatan sendiri (custom)** bergaya garis tebal dan datar, `viewBox="0 0 100 100"`, **tanpa elemen `<text>`**, dan bebas script:

1. **berhenti** (`custom/berhenti.svg`): Rambu oktagon merah dengan tangan putih terbuka di tengah (universal stop sign tanpa teks).
2. **dadah** (`custom/dadah.svg`): Tangan melambai ramah dengan busur gerakan udara biru.
3. **sakit** (`custom/sakit.svg`): Siluet tubuh manusia dengan bintang nyeri merah dan kilatan rasa sakit umum.
4. **ini** (`custom/ini.svg`): Panah biru tebal menunjuk langsung ke kartu target dekat berfokus titik tengah (tanpa teks).
5. **itu** (`custom/itu.svg`): Panah oranye tebal menunjuk melintasi garis putus-putus ke kartu target kejauhan (tanpa teks).
