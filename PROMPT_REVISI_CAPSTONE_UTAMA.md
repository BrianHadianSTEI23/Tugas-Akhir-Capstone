# Paket Audit & Prompt Eksekutif Revisi Proposal Capstone Utama

Dokumen ini berisi:
1. **Ringkasan Hasil Audit Komprehensif** (selisih antara Proposal Capstone Utama vs Proposal Final Karol `13523093` & Proposal Rev7 Brian `13523048`).
2. **Prompt Eksekutif Siap Pakai** (dioptimalkan untuk model kecil/hemat kuota agar eksekusi presisi tanpa halusinasi dan tanpa membaca ulang seluruh PDF panjang).

---

## BAGIAN 1: LAPORAN AUDIT KOMPREHENSIF

### 1.1 Status Pengaturan Kompilasi
- Berkas utama telah diubah namanya dari `main.tex` menjadi `13523048_13523093_Proposal_Capstone_Utama.tex` (mengikuti pola `13523093_Proposal_Capstone_Individu.tex`).
- Skrip kompilasi cepat telah ditambahkan di `scripts/build_pdf.ps1` (`pdflatex` → `biber` → `pdflatex` ×2 + audit log otomatis untuk *undefined citations/refs* dan *overfull hbox*).
- `scripts/build_docx.py` dan `.gitignore` telah disesuaikan.

### 1.2 Audit Penyelarasan terhadap Proposal Final Karol (`13523093`)
Sumber rujukan: `tugas_akhir/TAVault/10-NewDraft/Final/chapters/bab1.tex`, `bab3.tex`, `bab4.tex`, serta `audit/REVISION_REPORT.md` & `audit/REKOMENDASI_REVISI_PEMBIMBING.md`.

1. **Latar Belakang (Bab I.1) terlalu padat metode & terlalu spesifik di awal**
   - *Kondisi saat ini (`chapters/bab1.tex`)*: Paragraf 1–2 menyebut banyak metode/istilah spesifik (Nav2, DWA, IBVS, ACT, $\pi_0$, OpenVLA, GC-ACT) dan membatasi contoh awal pada "gudang berpetak rapi".
   - *Target Final Karol*: Padatkan & generalisasi narasi Latar Belakang menjadi alur 4–5 paragraf yang tajam: (a) kebutuhan navigasi tanpa peta mutakhir (jalur berubah, penutupan jalur pintas, tikungan buta, objek bergerak, perubahan muatan/gesekan); (b) batas pendekatan eksisting (kendali lokal reaktif, kebijakan aksi langsung, *flat world model*, dan *hierarchical world model* pada horizon panjang); (c) celah bukti H-JEPA (baru terbukti di simulasi *top-down* Visual AntMaze & data manipulasi *offline*, belum diuji kalang tertutup pada kamera RGB FPV bergerak, perubahan tampilan/dinamika, dan batas komputasi *edge*); (d) jembatan ke tantangan komputasi & efisiensi perangkat keras *neuromorphic-inspired* (SNN + FPGA KR260) dan arah proyek Capstone terpadu.
   - *Penting*: Bedakan tegas antara **keterbatasan bukti literatur** dan **hipotesis yang diuji** (jangan mengklaim H-JEPA atau SNN pasti berhasil sebelum diuji).

2. **Rumusan Masalah (Bab I.2) masih terlalu teknis (*over-specified*)**
   - *Kondisi saat ini*: Keempat pertanyaan penelitian langsung menumpuk istilah teknis yang belum/tidak perlu disiapkan di Latar Belakang (`slow-feature collapse`, `confounding`, `zero-shot multi-rate NMPC`, `<= 180 ms pada 5 Hz`, `E^(1..3)/A^(1..3)/P^(1..3)`, `LIF/LNM`, `SDSA/Q-K`, `membrane shortcut/Multi-LRA`, `fixed-point`, `PE`, `BRAM/URAM/DDR4`, `XCK26`, `PS-PL+DMA`).
   - *Target Final Karol*: Generalisasi pertanyaan penelitian ke tingkat konseptual yang selaras 1-ke-1 dengan Latar Belakang:
     1. Representasi visual hierarkis pada kamera depan (FPV) terhadap perubahan tampilan, perpindahan simulasi ke fisik, dan pelestarian informasi gerak/tujuan.
     2. Efektivitas perencanaan umpan balik menuju tujuan baru pada koridor dinamis (tikungan buta, penutupan jalur, rintangan bergerak) dalam batas waktu/memori perangkat *edge* dan ketahanan terhadap perubahan dinamika tanpa merugikan kondisi normal.
     3. Transformasi model dunia hierarkis menjadi arsitektur hibrida ANN–SNN beserta pilihan mekanisme internalnya yang tetap mempertahankan kualitas prediksi laten dan keberhasilan navigasi.
     4. Pemetaan model hibrida terpilih ke akselerator digital FPGA serta evaluasi terpadu kompromi kualitas navigasi dengan efisiensi sumber daya, latensi, daya, energi, dan *overhead* sistem.
   - *Guardrail*: Seluruh rincian teknis, nama komponen, dan ambang numerik **TIDAK BOLEH DIHAPUS**—tetap pertahankan lengkap di **I.3 Tujuan & Ukuran Keberhasilan**, **I.4 Batasan Masalah**, **Bab III**, dan **Lampiran A**.

3. **Struktur Bab III (Analisis Masalah & Gambaran Umum Solusi)**
   - *Kondisi saat ini (`chapters/bab3.tex`)*: III.1–III.3 langsung masuk ke spesifikasi sistem tanpa memetakan secara tegas alur **kondisi eksisting & bukti → kondisi sasaran → pekerjaan yang diperlukan** dan tanpa menampilkan **alternatif solusi + kriteria uji** sebelum menetapkan rancangan utama.
   - *Target Final Karol*:
     - **III.1 Analisis Masalah**: Susun ringkas menjadi (1) kondisi eksisting dan keterbatasan bukti (Subsistem A & B), (2) kondisi sasaran sistem terpadu, dan (3) pekerjaan yang diperlukan.
     - **III.3 Gambaran Umum Solusi**: Tambahkan 1 paragraf jembatan yang memaparkan alternatif yang dibandingkan (Subsistem A: kebijakan aksi langsung vs *flat world model* vs H-JEPA; ViT-Tiny/16 *pretrained* vs *from-scratch*; *solver* AdamW/CEM/MPPI; tanpa koreksi vs *residual reuse* dengan/tanpa *persistence gate*; Subsistem B: seleksi alokasi hibrida $2^9=512$, variasi internal SNN, dan 64 konfigurasi FPGA H1–H6), lalu nyatakan rancangan utama sebagai **rancangan yang dievaluasi** (bukan klaim keunggulan sebelum uji).

4. **Gaya Prosa Ilmiah (`scientific-id-style`)**
   - Gunakan kalimat aktif-objektif atau pasif ilmiah (hindari "penulis me-...", "kami me-...").
   - Gunakan "di satu sisi / di sisi lain" (bukan "di satu pihak / di pihak lain").
   - Jaga kalimat tetap ringkas dan langsung (target rata-rata ~18–25 kata/kalimat; pecah kalimat >35 kata jika tidak memutus hubungan nilai dan sitasi).
   - Hindari klaim kepastian sebelum eksperimen ("meniadakan *phase lag*" → "mengurangi keterlambatan eksekusi"; "bebas degradasi" → "membatasi degradasi").

### 1.3 Audit Penyelarasan terhadap Proposal Rev7 Brian (`13523048`)
Sumber rujukan: `Tugas-Akhir/docs/IF4091_ProposalTugasAkhir_13523048 1-1 (1)_Rev7.pdf` (dibandingkan terhadap Rev1–Rev6).

1. **Intisari Revisi Substansi Brian (Rev1 → Rev7)**
   - Mayoritas revisi Brian dari Rev1 ke Rev7 adalah penyelarasan Lembar Identitas (kini 100% identik dengan Proposal Utama), perbaikan gaya pasif ilmiah, penerjemahan seluruh Daftar Istilah ke Bahasa Indonesia, pengelompokan Backlog B01–B20 ke dalam Milestone 1–4, dan penajaman redaksi Tahap I & II.
   - **Poin substansi Rev7 Brian yang harus dipastikan konsisten di Proposal Utama**:
     - **Tahap I (Seleksi Hibrida ANN–SNN)**: $N_{\mathrm{arsitektur}} = 2^9 = 512$ alokasi biner ($b_m \in \{0,1\}$); jika $E^{(1)}$ SNN (256 alokasi), 3 pengodean visual (*direct*, *rate*, TTFS) diuji → $256(3)+256(1) = 1.024$ kombinasi; eksplorasi internal SNN dilakukan pada *shortlist* (bukan uji silang penuh 512) untuk $2\times 2\times 2 = 8$ kombinasi (LIF/LNM, SDSA/Q–K, *membrane shortcut*/Multi-LRA, *spike-driven MLP* Yao tetap) + perbandingan tanpa-KD vs KD ($\mathcal{L}_{\mathrm{KD}} = \lambda_f \mathcal{L}_{\mathrm{feat}} + \lambda_p \mathcal{L}_{\mathrm{pred}} + \lambda_a \mathcal{L}_{\mathrm{attn}}$).
     - **Tahap II (Eksplorasi FPGA KR260)**: Bobot & arsitektur Tahap I dibekukan; eksplorasi $N_{\mathrm{hardware}} = 2^6 = 64$ konfigurasi (H1: *uniform* vs *mixed fixed-point*; H2: PE *time-multiplexed* vs replikasi parsial $P_{\mathrm{PE}}$; H3: *weight-stationary* vs *partial-sum/output-stationary*; H4: sekuensial pakai ulang vs *split-engine streaming* via FIFO; H5: *buffering* bersama vs BRAM/URAM *banked* + *double buffering*; H6: *clock-driven* padat vs *spike-aware skipping*, *clock-enable*, isolasi operan).
     - **Kriteria Kelayakan Tahap II**: Verifikasi fungsional & ekuivalensi numerik *fixed-point*, rancangan **datapath dan FSM** terverifikasi, kapasitas PL ($R_{\mathrm{PL}} \le R_{\mathrm{KR260}}$), *timing closure* ($\mathrm{WNS} \ge 0$) pasca-*place-and-route*, seleksi **Pareto front** atas $(L_{99}, E_{\mathrm{inf}}, R_{\mathrm{PL}})$, serta pemisahan pengukuran inti PL vs sistem PS–PL+DMA.
     - **Jadwal Tonggak Brian**: `14 Jan` (Baseline ANN reprodusibel), `11 Feb` (SNN fungsional), `18 Mar` (Eksperimen Tahap I selesai), `25 Mar` (Pembekuan Tahap I), `15 Apr` (Pembekuan rancangan Tahap II), `29 Apr` (Integrasi FPGA), `6 Mei` (Pengukuran KR260), `13 Mei` (Evaluasi sistem selesai), `28 Mei` (Paket tesis selesai).

2. **KONFLIK KRUSIAL YANG WAJIB DIHINDARI (*Guardrail*)**
   - **Lampiran A.2 pada PDF Brian Rev7 masih memuat spesifikasi JetAuto versi lama** (`160×120 @ 5–15 Hz`, `Encoders + IMU /odom @ 50Hz`, `RPLiDAR 20Hz`, `PID 100Hz /cmd_vel_safe (vx, vy, wz)`, `ξ=3 (0,6s)`, `SmolVLA`).
   - **Yang BENAR dan HARUS DIPERTAHANKAN** di Proposal Utama (`chapters/bab1.tex`, `chapters/lampiran.tex`) adalah spesifikasi Final Karol:
     - Kamera RGB depan monokular $128 \times 128$ piksel @ 5 Hz (tanpa *depth*, tanpa *wheel odometry*).
     - IMU 6-sumbu khusus diagnostik laju *yaw* uji gangguan beban 1 kg (E6).
     - RPLiDAR A1 10 Hz terisolasi penuh sebagai penghenti darurat deterministik ($d_{\min} < 0{,}25\text{ m}$) dan SLAM *offline*.
     - Abstraksi kendali 2-DOF *unicycle* $a_t = (v_x, \omega_z)$, $v_y \equiv 0$, $|\omega_z| \le 0{,}6\text{--}0{,}8\text{ rad/s}$, perintah serial `4×float32` RPS ke STM32, tegangan baterai $> 11{,}4\text{ V}$.
     - *Commit width* $\xi = 2$ (0,4 detik), latensi $\le 180\text{ ms}$ (5 Hz), RAM $\le 4{,}5\text{ GB}$.
     - Kriteria berhasil episode: radius $\le 0{,}35\text{ m}$, selisih *yaw* $\le 30^\circ$, batas waktu 60 detik, tanpa pemicuan penghenti darurat LiDAR.

### 1.4 Temuan Perapian Teknis LaTeX di Proposal Utama
1. **Daftar Singkatan (`13523048_13523093_Proposal_Capstone_Utama.tex`)**: Baris `DDR4`, `II`, `RTL`, `TOPS`, `WNS` saat ini berada di bagian bawah setelah `VLA` (tidak urut alfabetis). Urutkan alfabetis A–Z dan tambahkan `FSM` (*Finite-State Machine*) bila dirujuk.
2. **Daftar Istilah (`13523048_13523093_Proposal_Capstone_Utama.tex`)**: Baris `Spearman rank correlation` dan `Disturbance observer` berada di bawah `Zero-shot visual planning` (tidak urut alfabetis). Urutkan alfabetis A–Z.
3. **Daftar Simbol (`13523048_13523093_Proposal_Capstone_Utama.tex`)**: Pastikan simbol `P_{\mathrm{PE}}` atau `T` (jika dipakai di naskah) tercantum rapi dan tidak ada duplikat.
4. **Konsistensi Tanda Hubung**: Seragamkan `ANN--SNN` dan `PS--PL` (en-dash LaTeX `--`) pada teks prosa agar tipografi konsisten.

---

## BAGIAN 2: PROMPT EKSEKUTIF UNTUK AGENT / MODEL KECIL

Salin blok prompt di bawah ini secara utuh ke Antigravity atau ChatGPT (model kecil):

```markdown
Anda adalah editor teknis LaTeX untuk Proposal Tugas Akhir Capstone Utama STEI ITB (`13523048_13523093_Proposal_Capstone_Utama.tex`). Lakukan revisi terarah dan presisi pada berkas sumber LaTeX di root repositori agar 100% selaras dengan versi final Proposal Individu Karol (13523093) dan Proposal Rev7 Brian (13523048).

### ATURAN KETAT (WAJIB DIPATUHI)
1. **Jangan membaca ulang PDF besar** (`*.pdf`) untuk menghemat konteks. Gunakan HANYA laporan audit di `PROMPT_REVISI_CAPSTONE_UTAMA.md` serta berkas `.tex` target di root dan `chapters/`. Jika butuh verifikasi redaksi Karol, cukup baca `tugas_akhir/TAVault/10-NewDraft/Final/chapters/bab1.tex` dan `bab3.tex`.
2. **Jangan mengubah**:
   - Halaman Sampul, Lembar Persetujuan, dan Lembar Identitas (nama, NIM, NIP, judul, dan pembagian peran sudah final).
   - Berkas gambar/PDF di `figures/rendered/`.
   - Kunci sitasi `\parencite{...}` yang sudah ada di `references.bib` (jangan mengarang kunci sitasi baru yang tidak ada di `references.bib`).
3. **Guardrail Spesifikasi JetAuto (KRUSIAL)**:
   - Pertahankan spesifikasi Final Karol: kamera RGB monokular $128 \times 128$ @ 5 Hz (tanpa *depth*/odometri), IMU 6-sumbu khusus diagnostik *yaw* E6, RPLiDAR A1 10 Hz ($d_{\min} < 0{,}25\text{ m}$), 2-DOF *unicycle* $a_t=(v_x,\omega_z)$ ($v_y \equiv 0$, $|\omega_z| \le 0{,}6\text{--}0{,}8\text{ rad/s}$), serial `4$\times$float32` RPS ke STM32, baterai $> 11{,}4\text{ V}$, $\xi = 2$ (0,4 s), latensi $\le 180\text{ ms}$, RAM $\le 4{,}5\text{ GB}$.
   - JANGAN menyalin spesifikasi lama (`160x120`, LiDAR 20 Hz, `vy`, `ξ=3`, SmolVLA).
4. **Gaya Bahasa Ilmiah Indonesia**:
   - Gunakan kalimat pasif atau subjek sistem/penelitian (hindari "penulis me-...", "kami me-...").
   - Gunakan "di satu sisi / di sisi lain" (bukan "di satu pihak / di pihak lain").
   - Pecah kalimat yang terlalu panjang (>35 kata) agar rata-rata kalimat ~18–25 kata tanpa menghilangkan data atau sitasi.
   - Jangan membuat klaim hasil sebelum diuji (gunakan "dirancang untuk menguji", "untuk mengurangi", "untuk membatasi", bukan "meniadakan" atau "menjamin bebas").
   - Seragamkan penulisan `ANN--SNN` dan `PS--PL` memakai en-dash `--`.

### TUGAS REVISI PER BERKAS (EKSEKUSI BERURUTAN)

#### 1. `13523048_13523093_Proposal_Capstone_Utama.tex`
- Urutkan **Daftar Singkatan** secara alfabetis penuh (pindahkan `DDR4`, `II`, `RTL`, `TOPS`, `WNS` ke posisi alfabetis yang benar; tambahkan `FSM` = `\textit{Finite-State Machine}`).
- Urutkan **Daftar Istilah** secara alfabetis penuh (pindahkan `Disturbance observer` dan `Spearman rank correlation` ke posisi alfabetis yang benar).
- Jangan ubah halaman sampul, lembar persetujuan, lembar identitas, atau struktur `\include{...}`.

#### 2. `chapters/bab1.tex`
- **I.1 Latar Belakang**:
  - Sederhanakan dan generalisasi narasi menjadi 4–5 paragraf padat dengan alur:
    1. Kebutuhan navigasi otonom tanpa peta mutakhir pada lingkungan dinamis (penutupan jalur pintas, tikungan buta, objek bergerak, perubahan muatan/gesekan roda) dan keterbatasan perencana berbasis peta statis seperti ROS 2 Nav2.
    2. Batas pendekatan eksisting (kendali lokal reaktif, kebijakan aksi langsung berbasis demonstrasi, *flat world model*, dan *hierarchical world model*) pada perencanaan horizon panjang dan tikungan buta. Hindari menumpuk terlalu banyak nama model/angka benchmark di awal latar belakang (biarkan rincian pembanding di Bab II).
    3. Celah bukti H-JEPA: keberhasilan pada simulasi *top-down* Visual AntMaze ($73{,}3\%$ vs $18{,}0\%$ LeWorldModel) dan data manipulasi *offline* belum membuktikan kinerja kalang tertutup pada kamera RGB FPV bergerak, perubahan tampilan/dinamika fisik, dan batas komputasi perangkat *edge*.
    4. Celah komputasi perangkat keras: inferensi ANN H-JEPA padat MAC, sementara SNN membuka peluang efisiensi berbasis *spike*, namun konversi penuh berisiko menurunkan ketepatan prediksi laten kontinu multi-langkah dan efisiensi FPGA bergantung pada rancangan *datapath*, memori *on-chip*, dan manajemen aktivitas *switching*.
    5. Arah proyek Capstone terpadu: mengintegrasikan pengembangan sistem perencanaan visual H-JEPA ($L=3$) pada Hiwonder JetAuto (Jetson Orin Nano 8 GB) dengan transformasi arsitektur hibrida ANN--SNN dan akselerator FPGA AMD Kria KR260.
- **I.2 Rumusan Masalah**:
  - Generalisasi dan sederhanakan ke-4 pertanyaan penelitian agar selaras langsung dengan istilah yang sudah disiapkan di Latar Belakang (hilangkan penumpukan jargon teknis seperti `slow-feature collapse`, `confounding`, `<= 180 ms`, `E^(1..3)/A^(1..3)/P^(1..3)`, `LIF/LNM`, `SDSA/Q-K`, `BRAM/URAM/DDR4`, `XCK26` dari butir pertanyaan):
    1. Sejauh mana representasi visual hierarkis dari kamera depan (FPV) dapat mempertahankan informasi gerak dan tujuan ketika tampilan koridor berubah serta pengujian berpindah dari simulasi ke robot fisik?
    2. Seberapa efektif perencanaan dengan umpan balik berbasis representasi tersebut pada koridor baru dinamis dibandingkan pendekatan pembanding setara masukan, serta dapatkah dijalankan dalam batas waktu dan memori perangkat *edge* sambil bertahan terhadap perubahan dinamika gerak tanpa merugikan kondisi normal?
    3. Bagaimana merancang konfigurasi arsitektur hibrida ANN--SNN beserta mekanisme internal SNN pada model dunia hierarkis yang tetap mempertahankan kualitas prediksi laten dan keberhasilan navigasi?
    4. Bagaimana memetakan model hibrida terpilih ke akselerator digital FPGA serta mengevaluasi secara terpadu kompromi antara kualitas navigasi visual dan efisiensi perangkat keras pada tingkat inti akselerator maupun sistem terintegrasi?
  - Pertahankan paragraf jembatan solusi dua jalur di akhir I.2 (sesuaikan agar ringkas dan bebas klaim berlebihan).
- **I.3 Tujuan dan Ukuran Keberhasilan Pencapaian**:
  - Pertahankan seluruh 4 tujuan dan seluruh ambang numerik E1--E6, $N_{\mathrm{arsitektur}}=2^9=512$, $\epsilon_{\mathrm{pred}} \le \epsilon_{\max}$, $S_{\mathrm{nav}} \ge S_{\min}$, $R_{\mathrm{PL}} \le R_{\mathrm{KR260}}$, $\mathrm{WNS} \ge 0$.
  - Pastikan butir 4 secara eksplisit menyebut verifikasi rancangan **datapath dan FSM**, seleksi **Pareto front** atas $(L_{99}, E_{\mathrm{inf}}, R_{\mathrm{PL}})$, dan pemisahan profil inti PL vs sistem PS--PL+DMA.
- **I.4 Batasan Masalah**:
  - Pertahankan 5 butir batasan; tambahkan kriteria keberhasilan episode dari Final Karol pada butir 3 (radius $\le 0{,}35\text{ m}$, selisih *yaw* $\le 30^\circ$, batas waktu 60 detik, tanpa pemicuan penghenti darurat LiDAR; koridor P jalur pintas $5{,}6\text{ m}$ vs memutar $9{,}3\text{ m}$ dengan dua tikungan buta $90^\circ$).
  - Pastikan butir 4 menyebut secara jelas $256(3)+256(1)=1.024$ kombinasi pengodean-alokasi dan $2\times 2\times 2 = 8$ kombinasi internal SNN pada *shortlist* kandidat, serta butir 5 menyebut $N_{\mathrm{hardware}}=2^6=64$ konfigurasi (H1--H6).

#### 3. `chapters/bab2.tex`
- Audit singkat prosa agar bebas kalimat terlalu panjang dan bebas klaim hasil yang belum diuji.
- Pastikan seluruh sitasi tetap valid terhadap `references.bib`. Jangan menghapus Tabel~\ref{tab:perbandingan-pustaka}.

#### 4. `chapters/bab3.tex`
- **III.1 Analisis Domain / Analisis Masalah**:
  - Susun ringkas dan tegas mengikuti alur: (1) kondisi eksisting dan batas bukti literatur (Subsistem A: FPV bergerak, koridor baru, perubahan tampilan/dinamika, batas *edge*; Subsistem B: konversi SNN pada klasifikasi belum membuktikan pelestarian prediksi laten kontinu multi-langkah, serta batas memori *on-chip* dan transfer DDR4 KR260), (2) kondisi sasaran sistem terpadu, dan (3) pekerjaan yang diperlukan.
- **III.3 Gambaran Umum Solusi**:
  - Tambahkan 1 paragraf ringkas yang memaparkan alternatif solusi yang dibandingkan dan kriteria ujinya sebelum merinci rancangan utama yang dievaluasi:
    - Jalur A: kebijakan aksi langsung vs *flat world model* vs H-JEPA ($L=3$ vs $L=2$); ViT-Tiny/16 *pretrained* vs *from-scratch* serta ablasi IDM; *solver* AdamW, CEM, MPPI; koreksi dinamika tanpa koreksi vs *residual reuse* dengan/tanpa *persistence gate*.
    - Jalur B: penyaringan $2^9=512$ alokasi ANN--SNN, 8 kombinasi internal SNN + KD, serta seleksi Pareto dari $2^6=64$ konfigurasi FPGA (H1--H6) dengan verifikasi *datapath*/FSM dan *timing closure* $\mathrm{WNS}\ge 0$.
  - Pertahankan seluruh gambar (`fig_capstone_architecture.pdf`, `fig_role_integration.pdf`), tabel (`tab:analisis-kebutuhan`, `tab:perangkat-sistem`, `tab:pembagian-peran`), dan `\clearpage` agar tata letak halaman tidak pecah.

#### 5. `chapters/bab4.tex` dan `chapters/lampiran.tex`
- Periksa keselarasan deskripsi C5--C9 (Bab IV) dan Tabel A.1 (Lampiran A.1) dengan tonggak Brian Rev7 (`14 Jan` baseline ANN, `11 Feb` SNN fungsional, `18 Mar` eksperimen Tahap I, `25 Mar` pembekuan Tahap I, `15 Apr` pembekuan rancangan Tahap II, `29 Apr` integrasi FPGA, `6 Mei` pengukuran KR260, `13 Mei` evaluasi sistem selesai, `28 Mei` paket tesis selesai) serta Karol Final (`31 Jan` model FPV lolos E1--E2, `28 Feb` validasi fisik JetAuto selesai).
- Pastikan di Lampiran A.3 / A.4 tercantum kriteria keberhasilan episode ($\le 0{,}35\text{ m}$, $\le 30^\circ$, 60 detik) dan seleksi Pareto 64 konfigurasi FPGA (H1--H6) beserta verifikasi *datapath*/FSM.

### VERIFIKASI AKHIR (WAJIB DIJALANKAN)
1. Jalankan skrip build:
   ```powershell
   .\scripts\build_pdf.ps1
   ```
2. Pastikan keluaran menyatakan:
   - `BUILD SUKSES: 13523048_13523093_Proposal_Capstone_Utama.pdf`
   - `Undefined citations: 0 | Undefined refs: 0 | Overfull hbox: 0` (jika ada *overfull hbox*, rapikan baris/tabel yang meluap lalu kompilasi ulang).
3. Laporkan ringkasan perubahan per berkas secara singkat dalam 1 tabel.
```
