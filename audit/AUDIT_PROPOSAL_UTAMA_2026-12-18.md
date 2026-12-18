# Audit Proposal Capstone Utama — 18 Desember 2026

## Cakupan dan hasil format

Audit dilakukan pada sumber LaTeX utama, Bab I–IV, Lampiran A, dan PDF hasil kompilasi. Lembar identitas kini disisipkan sebagai **halaman utuh** dari proposal lama yang telah ditandatangani Pembimbing II dan III. Berkas `assets/signed_identity_page.pdf` berisi halaman ketiga sumber lama yang dibersihkan pada tingkat struktur PDF; hasil render dan teksnya tetap sama. Halaman persetujuan dan lembar identitas tetap menampilkan ruang tanda tangan Pembimbing I yang kosong sesuai sumber.

Jarak atas judul daftar isi, daftar gambar, daftar tabel, dan daftar simbol telah disamakan dengan daftar lampiran, daftar singkatan, dan daftar istilah. Pengukuran posisi tepi atas judul pada PDF (satuan pt dari atas halaman):

| Halaman awal | Sebelum | Sesudah |
| --- | ---: | ---: |
| Daftar isi | 134,8 | 71,1 |
| Daftar lampiran | 70,6 | 70,6 |
| Daftar gambar | 138,3 | 70,6 |
| Daftar tabel | 138,3 | 70,6 |
| Daftar singkatan | 70,6 | 70,6 |
| Daftar istilah | 70,6 | 70,6 |
| Daftar simbol | 86,8 | 70,6 |

Baris pertama daftar isi kini dimulai pada 131,0 pt, sejajar dengan daftar gambar/tabel (130,7 pt), singkatan/istilah (131,3 pt), dan simbol (129,9 pt). Daftar lampiran dimulai pada 126,7 pt karena memakai daftar manual yang lebih ringkas.

Halaman sampul, persetujuan, dan identitas mempunyai tata letak tersendiri dan tidak dipaksa mengikuti judul daftar. Jumlah halaman tetap 31. Tautan entri lembar identitas pada daftar isi menuju halaman 3. Audit log akhir: **0 sitasi tak terdefinisi, 0 rujukan tak terdefinisi, 0 overfull hbox**. Terdapat 19 `Underfull \hbox` pada paragraf/tabel sempit; pemeriksaan visual halaman awal tidak menunjukkan teks terpotong.

## Audit prosa

Statistik hanya menghitung kalimat prosa yang dikenali skrip; tabel, caption, dan rumus tidak digunakan untuk menyimpulkan mutu gaya. Bab IV terlalu sedikit prosa untuk dinilai secara statistik.

| Bab | Kalimat | Kata | Rata-rata | Median | P90 | Kalimat ≥35 kata | Kalimat ≥50 kata |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| I | 52 | 1.135 | 21,8 | 19 | 38,8 | 11,5% | 7,7% |
| II | 51 | 663 | 13,0 | 13 | 19,0 | 0% | 0% |
| III | 27 | 413 | 15,3 | 15 | 21,8 | 0% | 0% |
| IV | 2 | 24 | — | — | — | — | — |

Bab I sudah memiliki ritme umum yang baik, tetapi kalimat ukuran keberhasilan pada baris 41, 43, dan 45 memuat beberapa kriteria dalam satu napas. Pemecahan berdasarkan E1–E2, E3–E6, dan seleksi hibrida akan memudahkan pembaca tanpa mengubah ambang numerik. Bab II ringkas; kepadatan istilah pada Bab III berasal dari paragraf alternatif yang memang berfungsi merangkum desain eksperimen.

## Temuan yang memerlukan keputusan redaksional

Kode: **T** = kalke/istilah, **I** = konsistensi, **K** = prosa/EYD, **F** = ketepatan klaim atau definisi operasional. Temuan berikut merupakan usulan audit; prosa teknis belum diubah.

| Kode | Lokasi | Temuan | Usulan |
| --- | --- | --- | --- |
| T1 | Berkas utama, daftar istilah, baris 244 | “pembacaan balik keluaran” terasa sebagai terjemahan harfiah *readout*. | “pemetaan keluaran SNN ke vektor laten kontinu”. |
| T2 | Berkas utama, daftar istilah, baris 249 | “gangguan terdeteksi persisten oleh gerbang ambang” janggal secara kolokasi. | “gangguan bertahan melampaui ambang yang ditetapkan”. |
| I1 | Daftar singkatan dan istilah | AMR, AV, MAC, TOPS, TTFS, dan VLA tidak dipakai sebagai singkatan mandiri pada badan naskah. Tujuh entri istilah juga tidak muncul secara harfiah: *Continuous latent readout*, *Cost-geometry bottleneck*, *Perceptual aliasing*, *Receding-horizon planning*, *Slow-feature collapse*, *Spike-aware execution*, dan *Zero-shot visual planning*. | Hapus entri yang tidak diperlukan atau perkenalkan istilahnya pada bagian terkait. Jangan menambah jargon ke Bab I hanya untuk mempertahankan daftar. |
| I2 | `chapters/bab1.tex:45` | `SDSA/Q-K` menggunakan satu tanda hubung, sedangkan Bab II, Bab IV, dan batasan Bab I memakai `Q--K`. | Seragamkan menjadi `SDSA/Q--K` di sumber LaTeX. |
| I3 | `chapters/lampiran.tex:119` | Matriks IT-2 menyebut “5 pembanding”, sedangkan tujuan Bab I menyebut tiga pembanding tanpa peta secara eksplisit. Jumlah lima belum dapat diaudit dari matriks itu sendiri. | Cantumkan lima pembanding pada protokol uji atau rujuk tabel/daftar yang menamainya; jelaskan mana pembanding berpeta. |
| K1 | `chapters/bab1.tex:41,43,45` | Tiga kalimat ukuran keberhasilan memiliki sekitar 82, 66, dan 59 kata menurut ekstraktor prosa. Kriteria E1–E6, navigasi, dan perangkat keras sulit dipindai. | Pecah masing-masing menjadi dua atau tiga kalimat menurut kelompok metrik, dengan angka dan notasi tetap. |
| K2 | `chapters/bab3.tex:7` | “Subsistem A belum memiliki bukti” memberi kesan subsistem sebagai pemilik bukti. | “Bukti yang tersedia belum menunjukkan bahwa hasil H-JEPA ... berlaku ...”. |
| F1 | Berkas utama, daftar istilah, baris 246 | Definisi *digital twin* menyatakan “berakurasi tinggi”, sedangkan tingkat kecocokan simulasi terhadap robot belum ditunjukkan pada proposal. | Gunakan “model simulasi fisika yang merepresentasikan ...” sampai kalibrasi/validasi tersedia. |
| F2 | `chapters/bab1.tex:57` | RPLiDAR disebut “perekam pose acuan SLAM”; sensor mengukur jarak, sedangkan pose diestimasi melalui pemrosesan SLAM. | “sumber data untuk estimasi pose acuan melalui SLAM *offline*”. |
| F3 | `chapters/bab1.tex:41`; `chapters/lampiran.tex:119` | “keunggulan konsisten” pada koridor fisik belum memiliki definisi keputusan yang jelas, berbeda dari ambang 15 poin pada simulasi. | Nyatakan ukuran efek atau aturan pelaporan pada 10–15 episode fisik, atau tulis eksplisit bahwa hasil fisik dilaporkan deskriptif. |

Sapuan leksikon otomatis menghasilkan **0 kecocokan aturan dan 0 peringatan istilah terbelah**. Temuan T1–F3 berasal dari pemeriksaan semantik dan konsistensi lintas bagian, sehingga tidak tertangkap leksikon statis. EYD angka desimal, spasi satuan, dan huruf miring istilah asing tidak menunjukkan pelanggaran sistematis pada sampel yang diperiksa. Tanda hubung `ANN-SNN`/`PS-PL` di lembar identitas yang disisipkan adalah bagian dari halaman lama bertanda tangan; sumber halaman tersebut sengaja tidak disunting.
