# Laporan Audit Inkonsistensi & Kesalahan Format Proposal Brian (Rev8)

**Dokumen Diaudit:** `Tugas-Akhir/docs/IF4091_ProposalTugasAkhir_13523048 1-1 (1)_Rev8.pdf` (67 halaman)  
**Dokumen Acuan:**
- Proposal Final Karol (`13523093`): `tugas_akhir/TAVault/10-NewDraft/Final/13523093_Proposal_Capstone_Individu.tex` & `chapters/*.tex`
- Proposal Capstone Utama: `13523048_13523093_Proposal_Capstone_Utama.tex` & `chapters/*.tex`

**Tujuan Dokumen:** Menjadi konteks terverifikasi bagi agent ChatGPT/editor untuk melakukan revisi akhir substansi dan format Proposal Individu Brian (`13523048`) tanpa perlu membaca ulang seluruh berkas PDF.

---

## 1. Inkonsistensi Substansi terhadap Proposal Final Karol (`13523093`)

Sebagian besar inkonsistensi substansi berada pada **Lampiran A.2–A.3 (PDF hlm. 56–57)** karena masih menyalin spesifikasi draf lama Karol sebelum finalisasi. Tabel berikut adalah daftar wajib yang harus diselaraskan:

| No | Aspek | Tertulis di Brian Rev8 (SALAH / USANG) | Versi Final Karol & Capstone Utama (BENAR) | Lokasi di Rev8 |
| :-: | --- | --- | --- | --- |
| 1 | **Resolusi & Laju Kamera** | `RGB saja, 160×120 @ 5–15 Hz` | Kamera RGB monokular depan **`128×128` piksel @ `5 Hz`** | Hlm. 56 (Tabel A.2) |
| 2 | **Masukan Sensor & Propriosepsi** | `Encoders + IMU (/odom @ 50Hz)` mengumpankan observasi $o_t$ dan propriosepsi kecepatan $p_t$ ke *encoder* terlatih | Model berbasis pembelajaran **murni citra RGB monokular** (tanpa *depth stream* dan **tanpa *wheel odometry***). **IMU 6-sumbu** dipakai khusus diagnostik laju *yaw* pada uji gangguan beban 1 kg (E6), bukan masukan *encoder* | Hlm. 56 (Tabel A.2) |
| 3 | **Frekuensi RPLiDAR A1** | `2D RPLiDAR (/scan @ 20Hz)` dan `perisai keamanan LiDAR 20Hz` | **RPLiDAR A1 2D (`/scan @ 10 Hz`)** terisolasi penuh sebagai penghenti darurat deterministik ($d_{\min} < 0{,}25\text{ m}$) dan SLAM *offline* | Hlm. 56 (Tabel A.2), Hlm. 57 (A.3) |
| 4 | **Abstraksi Kendali & Aktuator STM32** | `Lingkar PID roda klasik 100Hz mengikuti /cmd_vel_safe (vx, vy, ωz)` (3-DOF holonomik) | Abstraksi kendali **planar 2-DOF *unicycle*** $a_t = (v_x, \omega_z)$ dengan **$v_y \equiv 0$** dan batas $|\omega_z| \le 0{,}6\text{--}0{,}8\text{ rad/s}$, mengirimkan perintah serial **`4×float32` RPS** ke pengendali motor internal STM32 (tanpa modifikasi *firmware* STM32) | Hlm. 56 (Tabel A.2), Hlm. 57 (A.3) |
| 5 | ***Commit Width* Asinkron** | `mengeksekusi prefiks ξ=3 (0,6s)` | **`ξ = 2` (`0,4 s`)** pada siklus perencanaan asinkron 5 Hz ($\le 180\text{ ms}$, RAM $\le 4{,}5\text{ GB}$) | Hlm. 56 (Tabel A.2) |
| 6 | **Tegangan Baterai LiPo** | `baterai LiPo dijaga 11,4 V` (tanda `>` hilang) | `baterai LiPo dijaga > 11,4 V` | Hlm. 56 (Tabel A.2) |
| 7 | **Model Pembanding (Colab A100)** | `melatih H-JEPA / LeWM / GC-ACT / SmolVLA` | Model yang dilatih: **`H-JEPA+IDM`, `GC-ACT`, `LeWM+IDM`, dan `HWM+IDM`** (plus `Nav2` berpeta sebagai pembanding statis/peta usang). **`SmolVLA` tidak dilatih** (hanya ditinjau di kajian pustaka Karol) | Hlm. 57 (Tabel A.2) |
| 8 | **Definisi *Domain Randomization*** | `(pencahayaan, tekstur, dan pitch kamera)` | Variasi acak parameter **visual dan fisika** (tekstur, pencahayaan, dan gesekan) | Hlm. 12 (Daftar Istilah) |
| 9 | **Konteks Platform & Gerak di Bab I** | Menyebut "AMR beroda Mecanum pada platform JetAuto" untuk "intralogistik maupun SAR" tanpa konteks abstraksi kendali | Jelaskan konsisten: Hiwonder JetAuto digunakan sebagai platform kendaraan otonom berskala kecil (sasis beroda Mecanum dengan abstraksi kendali 2-DOF *unicycle* $v_y \equiv 0$) untuk navigasi visual tanpa peta pada lingkungan dinamis (tikungan buta, penutupan jalur, rintangan bergerak) | Hlm. 17 (Bab I.1) |
| 10 | **Sinkronisasi Jadwal Serah Terima *Checkpoint*** | `14 Jan` (B02 & Tabel IV.1): "Reproduksi baseline ANN H-JEPA" berdasarkan *frozen parameter*, tanpa menyebut tanggal serah terima *checkpoint* FPV dari Karol (`31 Jan 2027`) | Perjelas: `14 Jan` adalah reproduksi *baseline* ANN awal berdasar antarmuka/spesifikasi yang dibekukan (*frozen spec*), sedangkan *checkpoint* H-JEPA FPV terlatih yang lolos uji E1--E2 diserahkan oleh Karol (13523093) pada **`31 Jan 2027`** sebelum penyaringan penuh B08 (`22–25 Feb`) | Hlm. 49 (Tabel IV.1), Hlm. 53 (Tabel A.1) |
| 11 | **Spesifikasi Model & Skenario Evaluasi** | Belum menyebut eksplisit dimensi laten $D=192$, *encoder* `ViT-Tiny/16`, horizon $H=(2,2,6)$, koridor P $6{,}0\times 4{,}0\text{ m}$, serta kriteria berhasil episode | Pastikan selaras saat merujuk model acuan dan evaluasi tugas: $L=3$, `ViT-Tiny/16`, $D=192$, $H=(2,2,6)$, *stride* $(1,2,2)$, aksi 2-DOF $(v_x,\omega_z)$, koridor P *held-out* $6{,}0\times 4{,}0\text{ m}$, dan kriteria episode ($\le 0{,}35\text{ m}$, selisih *yaw* $\le 30^\circ$, batas 60 dtk, tanpa pemicuan LiDAR) | Hlm. 20–21 (Bab I.4), Hlm. 56–58 (Lampiran A) |

---

## 2. Kesalahan Kritis Format, Struktur, & Referensi pada Brian Rev8

### 2.1 Daftar Pustaka Belum Lengkap — Hilang 19 Referensi yang Disitasi di Teks (KRITIS)
**Kebijakan Tim Capstone:** Setiap proposal (Capstone Utama maupun masing-masing Proposal Individu) **wajib memiliki Daftar Pustaka yang lengkap dan mandiri** sesuai seluruh rujukan yang digunakan dalam substansinya (**tidak menggunakan pemisahan/deduplikasi rujukan bersama** dan **tanpa catatan** *"Rujukan yang dipakai bersama..."*).

Halaman Daftar Pustaka Brian `Rev8.pdf` (hlm. 51–52) saat ini hanya memuat **13 entri** (`DeWolf 2023`, `Fragapane 2021`, `Hwang 2024`, `Jiang 2024`, `Maass 1997`, `Neftci 2019`, `Pallottino 2026`, `Rado 2025`, `Shi 2024`, `Vaswani 2017`, `Yao 2024`, `You 2024`, `Zhou 2023`). Seluruh **19 sitasi berikut muncul di dalam teks (Bab I–III & Lampiran)** dan **wajib ditambahkan lengkap** ke Daftar Pustaka dalam format APA urut A–Z:
1. `Zhang et al., 2026` *(H-JEPA — referensi inti seluruh TA)*
2. `Yao et al., 2023` *(Spike-driven Transformer / SDSA)*
3. `Zhou et al., 2024` *(QKFormer)*
4. `Gao et al., 2025` *(SpikeTA)*
5. `Jahns et al., 2025` *(Learnable Neuron Model / LNM)*
6. `Shen et al., 2024` *(Multi-LRA)*
7. `Paredes-Vallés et al., 2024` *(Neuromorphic drone Loihi)*
8. `Leone et al., 2025` *(ESTU)*
9. `Pachideh et al., 2026` *(YANA pada KR260)*
10. `AMD, 2024a` *(Kria KR260 / K26 SOM Datasheet)*
11. `AMD, 2024b` *(Vitis HLS User Guide UG1399)*
12. `Ha & Schmidhuber, 2018` *(World Models)*
13. `Assran et al., 2023` *(I-JEPA)*
14. `Ding et al., 2021` *(Optimal ANN-SNN Conversion / Rate Norm Layer)*
15. `Li et al., 2021` *(Free Lunch from ANN: Calibration)*
16. `Xu et al., 2023` *(Knowledge Distillation SNN)*
17. `Hong et al., 2025` *(LASNN / Knowledge Distillation)*
18. `Guo et al., 2021` *(Neural Coding in Spiking Neural Networks — tertulis `Wenzhe Guo et al, 2021` di hlm. 18)*
19. `Hinton et al., 2015` *(Distilling the Knowledge in a Neural Network — tertulis `G. Hinton, 2015` di hlm. 18)*

> **Catatan sumber bibliografi:** Metadata lengkap untuk 17 referensi pertama tersedia di `references.bib` pada root Capstone Utama; 2 referensi terakhir (`Guo et al., 2021` dan `Hinton et al., 2015`) perlu ditambahkan baru.

### 2.2 Penomoran Halaman & Daftar Isi Meleset Total (+16 Halaman) (KRITIS)
- **Halaman Sampul (PDF hlm. 1)** tercetak nomor halaman `1` di bagian bawah (seharusnya tanpa nomor halaman).
- **Halaman Awal (PDF hlm. 2–16: Lembar Persetujuan s.d. Daftar Simbol)** memakai angka Arab `2`–`16`, padahal seharusnya **angka Romawi kecil (`i`–`xv`)**.
- **BAB I (PDF hlm. 17)** tercetak nomor halaman **`17`** (seharusnya di-reset ke **`1`**).
- Akibatnya, **seluruh nomor halaman di Daftar Isi, Daftar Lampiran, Daftar Gambar, dan Daftar Tabel tidak cocok** dengan nomor halaman tercetak di footer PDF (meleset +16 halaman).
- **Tindakan wajib di Word/LibreOffice:** Gunakan *Section Break (Next Page)* setelah Halaman Sampul (tanpa nomor), set *Page Number Format* Romawi kecil (`i, ii, iii...`) mulai Lembar Persetujuan, lalu tambahkan *Section Break (Next Page)* sebelum BAB I dengan reset nomor halaman ke Arab mulai `1`, kemudian lakukan **Update Entire Table** pada Daftar Isi, Daftar Lampiran, Daftar Gambar, dan Daftar Tabel.

### 2.3 Penomoran Subbab II.12 / II.13 Rusak (KRITIS)
- Pada **PDF hlm. 38–42**, di bawah `II.12 Perancangan Sistem VLSI`, seluruh sub-subbab tercetak sebagai **`II.13.1` hingga `II.13.7`** (seharusnya **`II.12.1` hingga `II.12.7`**), padahal `II.13 Penelitian Terdahulu dan Posisi Penelitian` baru muncul setelahnya di hlm. 42.

### 2.4 Metadata Sampul & Lembar Identitas
- **Tanggal Sampul (PDF hlm. 1):** Tertulis **`Oktober 2026`**, sedangkan Lembar Persetujuan & Lembar Identitas (hlm. 2–3) tertulis **`Bandung, 18 Desember 2026`** (seragamkan sampul menjadi **`Desember 2026`**).
- **Nama Penulis:** Sampul & Lembar Persetujuan tertulis **`Brian A. Hadian`**, sedangkan Lembar Identitas tertulis **`Brian Albar Hadian`**. Seragamkan menjadi nama lengkap **`Brian Albar Hadian`**.

### 2.5 Kebocoran Sintaks LaTeX, Persamaan Rusak, & Simbol
| Lokasi (PDF) | Masalah Terdeteksi | Perbaikan |
| --- | --- | --- |
| Hlm. 12 (Daftar Istilah, *Action encoder*) | `A^(\ell)` — sintaks LaTeX mentah bocor | Format ulang sebagai persamaan $A^{(\ell)}$ |
| Hlm. 16 (Daftar Simbol) | `tingkat \ell` muncul 2 kali (baris $E^{(\ell)}, A^{(\ell)}, P^{(\ell)}$ dan $z_t^{(\ell)}$) | Ganti `\ell` menjadi simbol huruf miring $\ell$ |
| Hlm. 23 (Persamaan II.2) | `p (st+1∨st ,at )` — tanda garis tegak `\|` rusak menjadi `∨` | Perbaiki menjadi $p(s_{t+1} \mid s_t, a_t)$ |
| Hlm. 39 (Bab II.12.1) | `eq∨≤2 −( n+1 )` — tanda nilai mutlak `\|e_q\|` rusak | Perbaiki menjadi $\|e_q\| \le 2^{-(n+1)}$ |
| Hlm. 56 (Tabel A.2) | `baterai LiPo dijaga 11,4 V` — tanda `>` hilang | Perbaiki menjadi `> 11,4 V` |
| Hlm. 31 & 34 | Bullet memakai karakter *private-use* (`` / U+F0B7) | Ganti dengan *bullet list* standar Word (`•`) |

### 2.6 Duplikat & Urutan Tidak Alfabetis pada Daftar Singkatan & Daftar Istilah
- **Daftar Singkatan (hlm. 9–11):**
  - `SIGReg` tercatat **2 kali** di hlm. 11. Hapus duplikatnya.
  - Bagian akhir tabel (`TOPS`, `SIGReg`, `sEMG`, `RPS`, `PTQ`, `TTFS`, `URAM`, `ViT`, `VLA`, `VLSI`, `VRAM`, `WNS`, `WS`, `YANA`) **tidak urut alfabetis** (`PTQ`, `RPS`, `sEMG` berada setelah `TOPS`). Urutkan A–Z secara menyeluruh.
- **Daftar Istilah (hlm. 12–15):**
  - `Place-and-route` tercatat **2 kali** (hlm. 13 dan hlm. 14 dengan dua definisi berbeda). Gabungkan menjadi satu entri saja.
  - Blok istilah tambahan mulai dari `Bitstream` hingga `Writeback` (hlm. 13–15) ditempel di bawah `World model` sehingga **tidak urut alfabetis**. Urutkan seluruh Daftar Istilah A–Z secara menyeluruh.

### 2.7 Kesalahan Tata Letak, Halaman Kosong, Rujukan Silang, & Penempatan Kriteria
- **Halaman kosong / artefak (PDF hlm. 59):** Hanya berisi nomor halaman `59` tanpa teks sebelum Lampiran B (hlm. 60). Hapus *page break* / blok kosong penyebab halaman 59.
- **Rujukan silang salah (PDF hlm. 57, Lampiran A.3):** Tertulis `Gambar C.1 (Bab III)` — seharusnya **`Gambar C.1 (Lampiran C)`**.
- **Pemotongan kata bulan pada Tabel A.1 (PDF hlm. 53–55):** Kolom `Tanggal` terlalu sempit sehingga nama bulan terpotong paksa (`11–14 J/an`, `8–11 Fe/b`, `15–18 F/eb`, `8–11 M/ar`, `12–15 A/pr`). Lebarkan kolom `Tanggal` sedikit atau gunakan *non-breaking space* + font tabel konsisten agar tidak terpotong di tengah kata.
- **Penempatan kriteria keberhasilan Bab I.3 (PDF hlm. 20, butir 1):** Kriteria *timing closure* FPGA **`(WNS >= 0)`** tercampur di butir 1 (evaluasi arsitektur hibrida ANN–SNN Tahap I). Pindahkan `WNS >= 0` ke butir 2/3 (implementasi perangkat keras KR260 Tahap II).

### 2.8 Kesalahan Format Sitasi APA, Typo, & Kalimat Tidak Efektif
- **Format sitasi non-APA di Bab I.1 (PDF hlm. 18):**
  - `(Jahns, 2025)` → **`(Jahns et al., 2025)`**
  - `(Man Yao et al, 2023)` → **`(Yao et al., 2023)`**
  - `(Chenlin Zhou, 2024)` → **`(Zhou et al., 2024)`**
  - `(Wenzhe Guo et al, 2021)` → **`(Guo et al., 2021)`**
  - `(G. Hinton, 2015)` → **`(Hinton et al., 2015)`**
- **Typo & redaksi yang wajib diperbaiki:**
  - Hlm. 18: `Terkahir` → `Terakhir` (dan kurangi pengulangan kata "Terakhir" yang muncul 3× dalam satu paragraf!); `teknik pemodelan dari neuron itu sendiri` → perbaiki agar lugas.
  - Hlm. 20–21 (Bab I.4, 6 kemunculan): `tidak mencakupi` → **`tidak mencakup`**.
  - Hlm. 21 (Bab I.4, butir 8): Kalimat terakhir salah salin dari butir 6 (`tidak mencakupi kasus dan optimasi pada strategi pelatihan lain`, padahal butir 8 membahas cakupan evaluasi tugas). Ganti atau hapus kalimat salah tempel tersebut.
  - Hlm. 22 (Bab I.5): `sebagai berikut,` → `sebagai berikut:`; `Tahap ini diakhir dengan` → **`Tahap ini diakhiri dengan`**.
  - Hlm. 46 (Bab III.1): `sehingga menjadi kandidat untuk kesempatan untuk menerapkan keseluruhan sistem` → ringkas menjadi kalimat ilmiah yang efektif.
  - Hlm. 47 (Bab III.2.1): `arstitektur` → **`arsitektur`**.
  - Hlm. 48 (Bab III.2.2): `Pengujiaan` → **`Pengujian`**; `penggunan` → **`penggunaan`**; `untuk dengan menggunakan` → **`dengan menggunakan`**.

---

## 3. Instruksi Eksekutif untuk Agent ChatGPT (Revisi Proposal Brian)

Salin instruksi berikut saat melampirkan file ini bersama dokumen sumber Proposal Brian (`.docx` / `.tex`):

```markdown
Gunakan laporan audit di `AUDIT_REVISI_PROPOSAL_BRIAN_REV8.md` sebagai daftar periksa wajib untuk merevisi Proposal Tugas Akhir Brian Albar Hadian (13523048).

Prioritas eksekusi berurutan:
1. **Lengkapi Daftar Pustaka Secara Penuh (Mandiri, Tanpa Deduplikasi)**: Tambahkan seluruh 19 referensi yang disitasi dalam teks tetapi belum tercantum di Daftar Pustaka (`Zhang et al. 2026`, `Yao et al. 2023`, `Zhou et al. 2024`, `Gao et al. 2025`, `Jahns et al. 2025`, `Shen et al. 2024`, `Paredes-Vallés et al. 2024`, `Leone et al. 2025`, `Pachideh et al. 2026`, `AMD 2024a/b`, `Ha & Schmidhuber 2018`, `Assran et al. 2023`, `Ding et al. 2021`, `Li et al. 2021`, `Xu et al. 2023`, `Hong et al. 2025`, `Guo et al. 2021`, `Hinton et al. 2015`) dalam format APA urut A–Z tanpa catatan rujukan bersama, serta seragamkan seluruh format sitasi APA di Bab I.1 (hlm. 18).
2. **Selaraskan Spesifikasi JetAuto & Jadwal dengan Karol Final**: Perbarui Lampiran A.2–A.3 (kamera `128×128 @ 5 Hz` murni RGB tanpa depth/odometri, IMU 6-sumbu khusus diagnostik yaw E6, RPLiDAR A1 `10 Hz`, 2-DOF *unicycle* $v_y \equiv 0$ serial `4×float32` RPS ke STM32, baterai `> 11,4 V`, $\xi = 2$ / `0,4 s`, hapus `SmolVLA` dari daftar latih Colab A100 dan ganti dengan `H-JEPA+IDM, GC-ACT, LeWM+IDM, HWM+IDM`), definisi *domain randomization* (visual & fisika), serta sinkronisasi serah terima *checkpoint* (`14 Jan` baseline awal vs `31 Jan` *checkpoint* FPV lolos E1--E2).
3. **Perbaiki Struktur & Format Kritis**:
   - Atur ulang penomoran halaman (Sampul tanpa nomor, halaman awal Romawi kecil `i`–`xv`, BAB I mulai angka Arab `1`) lalu perbarui seluruh Daftar Isi, Daftar Lampiran, Daftar Gambar, dan Daftar Tabel.
   - Perbaiki nomor sub-subbab `II.13.1`–`II.13.7` menjadi `II.12.1`–`II.12.7`.
   - Ubah tanggal sampul `Oktober 2026` → `Desember 2026` dan seragamkan nama `Brian A. Hadian` → `Brian Albar Hadian`.
   - Hapus halaman kosong (hlm. 59), perbaiki rujukan `Gambar C.1 (Bab III)` → `Gambar C.1 (Lampiran C)`, pindahkan `WNS >= 0` dari kriteria butir 1 ke butir 2/3 Bab I.3, dan lebarkan kolom tanggal Tabel A.1 agar nama bulan tidak terpotong.
4. **Perbaiki Persamaan, Daftar, & Typo**:
   - Bersihkan kebocoran `\ell` (hlm. 12, 16), perbaiki persamaan rusak (`p(s_{t+1} | s_t, a_t)` di hlm. 23, `|e_q| <= 2^{-(n+1)}` di hlm. 39), ganti bullet `` (hlm. 31, 34).
   - Hapus duplikat `SIGReg` & `Place-and-route`, lalu urutkan alfabetis A–Z penuh pada Daftar Singkatan dan Daftar Istilah.
   - Perbaiki seluruh daftar typo pada Bagian 2.8 (termasuk butir 8 Bab I.4 yang salah tempel).

Jangan mengubah substansi inti metodologi Tahap I ($2^9=512$, LIF/LNM, SDSA/Q–K, Multi-LRA, KD) maupun Tahap II ($2^6=64$ faktor H1–H6 pada KR260) dan jangan mengubah isi Lembar Identitas.
```
