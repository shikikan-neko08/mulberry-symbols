# Panduan Tinjauan Manual (Review) & Audit Semantik Visual Simbol AAC

Dokumen ini mendata seluruh simbol yang memerlukan **perhatian dan verifikasi visual manual** oleh pengguna. Di dalamnya tercakup simbol yang gambarnya berpotensi kurang pas dengan konteks lokal Indonesia, penyesuaian label spesifik, busana, gestur, maupun representasi kultural.

---

## 1. Pembaruan Label Spesifik Sesuai Visual Gambar

Label-label berikut telah diperbaiki dari bentuk umum menjadi bentuk spesifik agar sesuai persis dengan apa yang tergambar di berkas SVG:

| Berkas Simbol | Label Baru (Spesifik) | Label Lama (Terlalu Umum) | Alasan Perubahan Semantik Visual |
|---|---|---|---|
| `symbols/drink_cold.svg` | **minuman dingin** | dingin | Gambar secara spesifik menampilkan segelas minuman ber-es/soda, bukan sensasi suhu udara dingin umum. |
| `symbols/food_cold.svg` | **makanan dingin** | dingin | Gambar secara spesifik menampilkan sepiring hidangan dingin beku. |
| `symbols/clean_dishes.svg` | **piring bersih** | bersih | Gambar secara spesifik menampilkan piring makan mengkilap sehabis dicuci, bukan kebersihan ruangan atau tubuh. |
| `symbols/snow.svg` | **salju** | bersalju / sangat dingin | Gambar menampilkan butiran kepingan salju musim dingin khas negara empat musim. |
| `symbols/surgery_health_centre.svg` | **puskesmas / klinik** | rumah sakit / puskesmas | Gambar menampilkan gedung klinik dokter umum bata merah khas UK (*GP Surgery*), bukan gedung rumah sakit besar. |
| `symbols/back_garden.svg` | **halaman rumah / kebun** | taman / halaman | Gambar menampilkan halaman belakang rumah berpagar kayu ala Eropa, bukan taman bermain kota publik. |
| `symbols/skate_park.svg` | **taman bermain / skate park** | taman bermain | Gambar secara spesifik menampilkan rintangan luncur *skate ramp*. |
| `symbols/church.svg` | **gereja** | tempat ibadah | Gambar secara spesifik menampilkan rumah ibadah umat Kristiani berornamen salib dan menara lonceng. |
| `symbols/bathe_,_to.svg` | **mandi berendam** | mandi | Gambar menampilkan orang berendam di bak mandi porselen (*bathtub*), bukan mandi gayung khas Indonesia. |
| `symbols/rice_cake.svg` | **kue beras / rengginang** | lontong / kue beras | Gambar menampilkan camilan kerupuk beras renyah bundar (*puffed rice cake*), bukan lontong basah berdaun pisang. |
| `symbols/room.svg` | **ruangan / kamar** | kamar | Gambar menampilkan ruangan kosong berdinding netral tanpa perabot tempat tidur. |
| `symbols/spaghetti_bolognaise.svg` | **spageti** | mie / spageti | Gambar secara spesifik menampilkan pasta spageti bersaus tomat bolognaise. |
| `symbols/tea.svg` | **cangkir teh** | teh | Gambar menampilkan cangkir keramik beralas piring kecil (*afternoon tea* ala Inggris), bukan gelas teh manis es/hangat lokal. |

---

## 2. Audit Kultural & Konvensi Penggunaan di Indonesia

### `symbols/pants.svg` vs `symbols/trousers.svg`
- **Isu Kultural / Bahasa:** Paket Mulberry berbasis bahasa Inggris Britania (*British English*). Kata *pants* di UK bermakna **celana dalam (*briefs*)**, sedangkan celana panjang luar adalah *trousers*.
- **Status:** `pants.svg` berlabel **"celana dalam"**, dan `trousers.svg` berlabel **"celana panjang"**. Keduanya dipertahankan dengan label spesifik ini agar anak tidak keliru memilih simbol pakaian dalam saat ingin memakai celana ke sekolah.

### `symbols/point_,_to.svg` (Gestur Telunjuk)
- **Isu Kultural:** Menampilkan jari telunjuk mengarah ke depan. Dalam etika budaya Jawa, Sunda, dan Melayu, menunjuk orang/orang tua dengan telunjuk dianggap tidak sopan (*ora ilok*). Simbol ini aman digunakan untuk menunjuk objek/benda mati, bukan manusia.

### `symbols/mistake_no_wrong.svg` & `symbols/correct.svg` (Silang Merah & Centang Hijau)
- **Isu Kultural:** Simbol ini digunakan untuk penolakan 'tidak' dan persetujuan 'ya'. Di lingkungan sekolah dasar di Indonesia, tanda silang merah identik dengan koreksi ujian (*salah/kurang*) dan centang hijau dengan (*betul/skor*). Periksa pemahaman anak agar tidak merasa dimarahi saat mengekspresikan penolakan diri.

### `symbols/dress.svg` (Gaun Terusan)
- **Isu Kultural:** Menampilkan gaun mini tanpa lengan khas busana barat. Di lingkungan madrasah, pesantren, atau keluarga muslim di Indonesia, pakaian anak perempuan umumnya berlengan panjang atau berhijab.

### `symbols/meat.svg` (Daging)
- **Visual:** Potongan daging merah mentah (*raw beef steak*). Dilabeli netral **"daging"** tanpa klaim halal atau keagamaan tertentu.

---

## 3. Simbol Buatan Sendiri (Custom SVGs) Tanpa Elemen `<text>`

Seluruh 5 simbol buatan sendiri telah diperbarui:
1. `custom/berhenti.svg`: Rambu oktagon merah dengan telapak tangan putih terbuka di tengah (bebas teks).
2. `custom/dadah.svg`: Tangan melambai ramah dengan lengkung gerakan lambaian biru (bebas teks).
3. `custom/sakit.svg`: Siluet tubuh manusia dengan bintang nyeri merah dan kilatan rasa sakit umum (bebas teks).
4. `custom/ini.svg`: Panah biru tebal menunjuk ke kartu target berjarak dekat (bebas teks).
5. `custom/itu.svg`: Panah oranye tebal menunjuk ke kartu target di kejauhan (bebas teks).

Semua berkas di atas menggunakan `viewBox="0 0 100 100"`, 100% bebas dari elemen `<text>`, font eksternal, `<script>`, dan event handler.
