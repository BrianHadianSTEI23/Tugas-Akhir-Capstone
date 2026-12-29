# Locked Presentation Design System (`DESIGN.md` — v2.0 LOCKED)

> **Status:** **LOCKED** berdasarkan seluruh kalibrasi visual (`output/calibration_3sessions_12slides.pptx`) dan revisi pengguna (29 Desember 2026).
> **Scope:** *Single source of truth* untuk penyusunan presentasi final 16:9 (`13.333" × 7.500"`) **3 sesi dalam 1 berkas PPTX** (Capstone Utama, Proposal Brian, Proposal Karol). Semua skrip slide, SVG, dan grafik Matplotlib wajib mengikuti aturan di bawah ini tanpa penyimpangan.

---

## 1. Arsitektur 3 Sesi & Sistem Warna Terkunci

Presentasi final memuat 3 sesi berurutan dalam satu berkas PPTX. Setiap sesi memiliki alur lengkap (*judul → konten → penutup*) dan identitas palet yang jelas, namun berbagi gramatika komponen, tipografi, dan tata letak yang koheren.

### 1.1 Palet per Sesi (Alpha-Composited 11–12% Tint di Atas Kanvas Masing-Masing)

| Sesi | Kanvas / Kartu / Mat | *Primary Accent* (Dominan) | *Primary Deep* | *12% Tint Fill* | *Secondary Accent* (Sangat Hemat) | *Ink Primary / Secondary / Muted / Dim* | *Border / Strong* |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Sesi 1: Capstone Utama** | #FAF9F5 / #F5F4ED / #E8E6DC | **Warm Ochre** #B87028 | #8C531B | #F2E9DD | Pine #1E5244 (Karol) & Cobalt #1B4B80 (Brian) **hanya** untuk membedakan 2 subsistem | #141413 / #30302E / #5E5D59 / #87867F | #DEDCD1 / #C2C0B6 |
| **Sesi 2: Proposal Brian** | #F7F8FA / #F0F2F5 / #E3E6EC | **Deep Cobalt** #1B4B80 | #133760 | #DDE3EC | Warm Amber #C27D38 (tint #F1EAE5), Normal Cobalt #2563A6 sangat hemat | #15181E / #2E333D / #5A606B / #858B96 | #D6DAE2 / #B8BFC9 |
| **Sesi 3: Proposal Karol** | #FAF9F5 / #F5F4ED / #E8E6DC | **Deep Pine** #1E5244 | #143B31 | #E0E5E0 | Warm Ochre #C7823B (tint #F4ECE0), Normal Pine #2B6E5C sangat hemat | #141413 / #30302E / #5E5D59 / #87867F | #DEDCD1 / #C2C0B6 |

- **Aksen Negatif / Kontras (Lintas Semua Sesi):** **Deep Oxblood Crimson** #9E3B3B (deep #7D2A2A, tint 12% #EFE2DF / #E9DFDF di atas kanvas sejuk). Gunakan khusus untuk *bottleneck*, batas daya/anggaran, *gap* literatur, kegagalan *baseline*, dan tanda `✗`.
- **Aturan Dominansi:** *Secondary accent* hanya dipakai bila sebuah slide benar-benar harus membedakan beberapa kategori/objek/kelas. Sebagian besar komposisi harus didominasi oleh **kanvas netral + *muted ink* + *primary accent* sesi**.

### 1.2 Judul Resmi Verbatim (Wajib Sama Persis dengan Proposal)

1. **Sesi 1 (Capstone Utama):**
   `PENGEMBANGAN SISTEM NAVIGASI VISUAL OTONOM BERBASIS H-JEPA DENGAN AKSELERASI PERANGKAT KERAS ` *`NEUROMORPHIC-INSPIRED`* ` PADA KENDARAAN OTONOM BERSKALA KECIL`
2. **Sesi 2 (Brian - 13523048):**
   `PERANCANGAN DAN EVALUASI AKSELERATOR FPGA BERBASIS ARSITEKTUR HIBRIDA ANN–SNN UNTUK ` *`WORLD MODEL`* ` H-JEPA PADA NAVIGASI KENDARAAN OTONOM`
3. **Sesi 3 (Karol - 13523093):**
   *`LONG-HORIZON VISUAL NAVIGATION PLANNING`* ` TANPA PETA BERBASIS ` *`HIERARCHICAL JOINT-EMBEDDING PREDICTIVE ARCHITECTURE`* ` DI PERANGKAT ` *`EDGE`* ` PADA PLATFORM UJI KENDARAAN OTONOM BERSKALA KECIL`

---

## 2. Tipografi & Aturan Bahasa (LOCKED)

### 2.1 Pasangan Font Resmi (`Inter` + `Georgia`)

- **`Inter`** (terpasang di profil Windows: Regular, Medium, SemiBold, Bold, + seluruh Italic) menjadi font **utama** di seluruh UI, *heading* slide isi, teks paragraf, *subtitle* pada *cover*, *kicker*, tabel, diagram SVG, grafik Matplotlib, dan *progress bar*.
- **`Georgia`** digunakan khusus untuk:
  - **Judul utama pada *slide* judul / *cover*** (`Bold`, istilah Inggris *italic*).
  - **Kutipan *pull-statement* / persamaan matematis** (sebagai aksen editorial serif).
  - **Label *caption* gambar** (`Gambar 1`, `Gambar 2`, dst.).
- **`Consolas` TIDAK digunakan secara global** (hanya diizinkan bila menampilkan potongan kode mentah / CLI).

### 2.2 Skala Font 16:9 (`13.333" × 7.500"`)

| Elemen | Font | Gaya | Ukuran (pt) | Warna |
| :--- | :--- | :--- | :--- | :--- |
| **Judul *Cover* (Resmi)** | `Georgia` | Bold (istilah Inggris *italic*) | `17.5–20 pt` | `ink_primary` |
| ***Subtitle Cover*** | `Inter` | Regular (istilah Inggris *italic*) | `14.5–15 pt` | `ink_muted` |
| ***Kicker* (di atas *heading*)** | `Inter` | **Regular (TIDAK *italic*)** | `12.5 pt` | `primary_deep` |
| **Judul *Slide* Isi (H1)** | `Inter` | Bold | `24–26 pt` | `ink_primary` |
| ***Pull-Statement* Editorial** | `Georgia` | Regular (istilah Inggris *italic*) | `15.5–16.5 pt` | `ink_primary` |
| **Teks Isi / Sintesis** | `Inter` | Regular / Bold lead | `14–16 pt` (target ≤ 2 baris per poin) | `ink_secondary` |
| **Label Tabel & Diagram** | `Inter` | Regular / Bold | `13–15 pt` | `ink_primary` / `ink_secondary` |
| **Label *Progress Bar*** | `Inter` | Bold (aktif) / Regular (nonaktif) | `9.5–10 pt` (aktif) / `8.5 pt` (nonaktif) | `primary_deep` / `muted` / `dim` |
| **Nomor Halaman (`02 / 12`)** | `Inter` | Regular | `12 pt` | `ink_muted` |

### 2.3 Aturan Bahasa & Simbol (Anti-Calque & Zero Middle-Dot)

1. **Bahasa Indonesia baku (*anti-calque*)** — istilah teknis CS/AI/Robotika/FPGA tetap dalam bahasa Inggris dan **dicetak *italic*** (`world model`, `long-horizon`, `offline`, `real-time`, `datapath`, `spike-aware`, `domain randomization`, `residual reuse`, `edge`, `held-out`, `zero-shot`). Akronim kapital (`H-JEPA`, `ANN`, `SNN`, `FPGA`, `NMPC`, `SLAM`, `DDR4`, `BRAM`) dan nama sistem (`MuJoCo`, `PyTorch`, `Hiwonder JetAuto`, `Jetson Orin Nano`, `AMD Kria KR260`) ditulis **tegak**.
2. **DILARANG keras menggunakan simbol `·` (*middle dot*, `\u00B7`)** di mana pun dalam PPTX, SVG, maupun grafik. Gunakan **dash (`-`)** untuk *kicker* (mis. `Sesi 1 - Arsitektur terpadu capstone`).
3. **Format angka Indonesia:** koma desimal (`0,70`, `76,0%`, `1,00x`) dan spasi sebelum satuan SI (`10 Hz`, `8 GB`, `100 ms`), kecuali `%` dan `°`.

---

## 3. Tata Letak *Cover*, Grid & *Progress Bar*

### 3.1 *Grid* 12 Kolom (`13.333" × 7.500"`)

- **Margin kiri / kanan:** `0.667"` (`CONTENT_W = 12.000"`).
- **Header *slide* isi:** *kicker* di `y = 0.44"`, judul di `y = 0.74"`, garis *hairline* tipis di `y = 1.35"`.
- **Area konten utama:** `y = 1.56"` hingga `y = 6.44"`.
- **Whitespace minimal:** ≥ 30% permukaan kanvas tetap terbuka.

### 3.2 Standar *Slide* Judul / *Cover* (Wajib di Awal Tiap Sesi)

- **TANPA *progress bar*** dan tanpa nomor halaman mengganggu.
- **Panel motif geometris kanan** (`w = 3.20"`, `h = 3.91"`, `y = 0.78"`) harus **berbeda/unik untuk setiap sesi** dan berhenti bersih **di atas** garis horizontal *metadata* (`y = 4.92"`):
  - **Capstone:** grid drafting + 2 bidang berpotongan (Ochre dominan, outline tipis Pine & Cobalt).
  - **Brian:** kisi 4×4 *systolic/crossbar* FPGA (Deep Cobalt).
  - **Karol:** tangga 3 tingkat `L3 → L2 → L1` (Deep Pine).
- **Blok *metadata* bawah (`y = 5.14"`–`6.40"`):**
  - **Nama lengkap mahasiswa** ditulis **2 baris** secara simetris (`Brian Albar` / `Hadian` dan `Karol Yangqian` / `Poetracahya`) pada *cover* tim maupun individu, dengan ***placeholder* pas foto lingkaran** (`0.82"` diameter, `y = 5.46"`, *fill* `card`, *outline* `primary`, teks `"Foto"`).
  - **Jarak nama–NIM:** Sisakan celah vertikal yang tegas antara baris kedua nama (`y = 5.46"`) dan baris `NIM` (`y = 6.02"`).
  - **Nama lengkap pembimbing** beserta gelar resmi — **setiap nama wajib pada baris baru** (`\n`).
  - **Distribusi kolom merata:** Jarak visual horizontal antar kolom **Penyusun / Anggota Tim**, **Pembimbing**, dan **Institusi** wajib seimbang di dalam lebar `12.0"` (1 penyusun: `x = 0.667"`, `4.95"`, `10.42"`; 2 penyusun: `x = 0.667"`, `6.72"`, `10.92"`).
  - **Institusi & tanggal terkunci:** `Teknik Informatika`, `STEI ITB`, **`Januari 2027`**.

### 3.3 *Progress Bar* Bawah (Hanya *Slide* Isi)

- **TANPA teks *footnote*/sumber yang mepet di atas *progress bar*.**
- *Progress bar* menampilkan **5 segmen presentasi untuk masing-masing sesi** (bukan label Sesi 1/2/3):
  1. `01 Pendahuluan`
  2. `02 Kajian Pustaka`
  3. `03 Metodologi`
  4. `04 Eksperimen`
  5. `05 Penutup`
- Rel tipis `2.2 pt` (aktif, `primary`) / `1.3 pt` (selesai `border_strong` / belum `border`), label aktif bold `primary_deep`, nonaktif diredupkan.

---

## 4. Gramatika Diagram SVG, Grafik & Tabel (Anti-*Cookie-Cutter*)

1. **Anti-*cookie-cutter*:** Hindari bilah vertikal tebal di sisi kiri kotak, kartu *icon-grid* 3×2, atau pengulangan tata letak 01/02/03 di setiap slide.
2. **Blok subsistem bersih:** Gunakan `<rect>` persegi panjang bersih **tanpa** *side stripe*, dengan *fill* **11–12% *primary accent*** dan *outline* ***deep primary accent*** dari palet masing-masing subsistem. Bila berada di dalam payung Capstone, teks di dalam kotak tetap menggunakan palet primer Capstone.
3. **Panah eksplisit & tanpa *overlap*:**
   - Setiap ujung panah harus menempel **tepat pada tepi kotak tujuan** (tidak boleh mengambang di celah antar-kotak).
   - Garis *bus* konvergen harus diletakkan **di luar/di bawah *outline*** blok induk, bukan menimpa garis batas kotak.
4. **Grafik Matplotlib (`plot_style.py`):**
   - Font **`Inter`**, sumbu atas/kanan/kiri dihilangkan (*despined*), *gridline* horizontal tipis saja.
   - *Baseline* menggunakan arsir diagonal abu-abu (#D1CFC5 / #CFD4DC).
   - Label garis batas putus-putus (`Batas daya edge`, `Acuan statis`) **WAJIB diletakkan di margin kanan terbuka di luar batang** (dengan `xlim` diperlebar) — dilarang memotong batang atau angka.
   - Angka di atas batang yang dekat garis batas wajib diberi halo warna kanvas (`bbox`).
5. **Tabel Hairline:** Tanpa garis vertikal, tanpa *zebra striping*, *header* tipis berwarna `card` dengan batas atas/bawah `border_strong`, dan baris metode usulan diberi tint `11–12%` *primary accent* serta garis atas/bawah `primary`.
6. **Pola Alur Berpikir & Metodologi *Loop*:**
   - Gunakan strip editorial 3 kolom *hairline* di bagian atas (**Latar Belakang**, **Masalah Utama** dalam aksen *Crimson*, dan **Tujuan Riset**) tanpa membungkusnya dalam kartu penuh.
   - Diagram SVG kiri-ke-kanan bernomor `01`–`04` memakai *tint* 11–12% *primary* pada tahap target iterasi, *diamond* keputusan bertint *secondary accent*, dan **panah umpan balik putus-putus *Crimson*** yang dirutekan bersih **di bawah seluruh blok**.
   - Label teks yang memotong garis umpan balik wajib memakai kotak *mask* sewarna latar kartu dengan *padding* kiri-kanan memadai (≥ `20 px`) agar garis tidak menempel pada huruf.
7. **Konektor *Bottleneck* → Solusi:** Saat berpindah dari catatan negatif (*Crimson*) ke solusi (*primary*) pada kolom sintesis di samping grafik, gunakan **segitiga terbalik yang melebar dan pipih** (`w ≈ 72%` lebar kolom, `h ≈ 0.18"`), tanpa bayangan, *fill* *tint* 11% *primary*, *outline* `1.0 pt` *primary*, serta ruang napas vertikal ekstra di atas dan bawahnya.
8. **Slide Persamaan Matematika:**
   - Render via Matplotlib `mathtext` (*STIX*, 300 DPI) dengan *font* besar untuk proyektor (`20.5–23.5 pt`) dan warna latar menyatu persis dengan *fill* kartu (#F0F2F5 / #F5F4ED).
   - Persamaan berindeks panjang wajib dipecah ke beberapa baris terpisah (mis. `(A.1)` menjadi 2 baris di atas `(A.2)`) agar subskrip/superskrip tetap besar dan proporsional.
   - Penempatan PNG persamaan ke PPTX wajib memakai rasio aspek piksel asli (`PIL.Image.open`) agar tidak terdistorsi.
   - Tata letak vertikal: kartu persamaan di atas, lalu tabel simbol 2 kolom *hairline* (kiri) + kotak *insight* *tint* 11% (kanan), berakhir aman minimal `0.50"` di atas *progress bar*.

---

## 5. Checklist Audit Pra-Rilis (Wajib Sebelum Ekspor Final)

- [ ] Audit teks otomatis: **`0` karakter `·` (`\u00B7`)** di seluruh PPTX dan SVG.
- [ ] Audit font otomatis: hanya **`Inter`** dan **`Georgia`** (tidak ada `Arial` maupun `Consolas` global).
- [ ] Seluruh judul resmi sesi **verbatim** sesuai proposal, istilah Inggris *italic*.
- [ ] Tidak ada *progress bar* pada *slide* judul; tidak ada teks mepet di atas *progress bar* pada *slide* isi.
- [ ] Seluruh *kicker* memakai `Inter` **non-*italic*** dengan pemisah **dash (`-`)**.
- [ ] Nama mahasiswa 2 baris simetris, jarak nama–NIM tegas, distribusi kolom *metadata* merata, pas foto lingkaran, dan tanggal **`Januari 2027`** terpasang rapi di ketiga *cover*.
- [ ] Penomoran `Gambar 1`, `Gambar 2`, dst. berjalan kontinu lintas seluruh sesi dalam satu berkas PPTX.
- [ ] Kode warna hex di `DESIGN.md` ditulis tanpa *backtick* agar pratinjau warna *inline* VS Code tetap aktif.
- [ ] Ekspor PDF via PowerPoint COM → `pdftoppm` PNG → inspeksi visual *zero overlap*, *zero clipping*, dan panah eksplisit.
