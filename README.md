[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/khaliefk/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/khaliefk/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# The World Today: Sunday 6 December 2026

Satu gambar 1024x1024 yang merangkum berita dunia Minggu 6 Desember 2026, dibuat seperti halaman depan koran. Program di repo ini menyalin gambar itu ke direktori output grader. Gambarnya sendiri digambar dengan script vektor sederhana, jadi teksnya tajam dan tetap terbaca waktu gambar diperkecil ke sekitar 300 piksel.

## Isi gambar

Lead story di bagian atas adalah Selat Hormuz. Empat panel di bawahnya mengambil satu cerita dari Asia, Amerika, Eropa, dan Afrika.

1. IRAN SAYS FIVE TANKERS BURN AT HORMUZ (Middle East, energi). IRGC Navy Iran menyatakan lima tanker minyak meledak dan terbakar di Selat Hormuz saat transfer antar kapal di rute yang disebut Iran tidak sah. UKMTO melaporkan empat insiden kapal di lepas Uni Emirat Arab pada Jumat dan Sabtu, termasuk tanker yang kena proyektil tak dikenal di timur Fujairah lalu terbakar. AP menyatakan klaim Iran belum terverifikasi independen, jadi headline gambar memakai kicker atribusi "IRAN SAYS" di atas judul, ditambah deck "Iran says" dan "UK monitors reported". Ilustrasi peta menunjukkan lima siluet tanker di selat, tiga di antaranya terbakar, sesuai angka pada klaim Iran. Di Doha Forum, Sekjen PBB Antonio Guterres mengatakan kesepakatan bisa tercapai bila Iran membuka kembali Hormuz dan AS menerima pengayaan uranium sipil Iran di bawah inspeksi; baris UN chief di gambar memuat kedua syarat itu. Sumber: CDS News (Al Jazeera), terbit 6 Dec 2026 00:34 CET, https://cdsnews.com/article/irgc-navy-says-five-oil-tankers-caught-fire-in-strait-of-hormuz-538978/ . Pernyataan Guterres: The Guardian via Bytes Europe, https://www.byteseu.com/2570396/

2. TUNNEL FIRE TOLL HITS 26 (Asia, China, panel bertanda OVERNIGHT). Truk semi-trailer terbakar di Terowongan Jikeng pada jalan tol Shenyang-Haikou di Fujian sekitar pukul 23.50 Jumat waktu setempat. Kendaraan di belakang truk terjebak asap tebal. CCTV dan media negara melaporkan pada Sabtu total korban tewas 26 orang; headline menekankan total korban yang dilaporkan itu, dan tanda OVERNIGHT menunjukkan peristiwanya terjadi semalam sebelum edisi Minggu. Sumber: AFP via Sowetan, 5 Dec 2026, https://www.sowetan.co.za/news/world/2026-12-05-truck-fire-in-china-kills-26-in-fujian-highway-tunnel-cctv-reports/

3. FIRST EXECUTION SINCE 1961 (Americas, USA). Nidal Hasan, mantan mayor Angkatan Darat AS yang membunuh 13 orang di Fort Hood pada 2009, dieksekusi regu tembak militer di Fort Hood, Texas. Ia dinyatakan meninggal pukul 13.17 CST Sabtu 5 Dec, yang jatuh pada 02.17 WIB 6 Dec. Ini eksekusi militer AS pertama sejak 1961 dan eksekusi regu tembak pertama sejak 1945. Sumber: U.S. Army, https://www.army.mil/article/297291/army_carries_out_lawful_sentence_of_condemned_prisoner_nidal_hasan dan AP via WVLT, https://www.wvlt.tv/2026/12/05/army-firing-squad-set-execute-nidal-hasan-fatally-shooting-13-fort-hood/

4. TRUCE AT NUCLEAR PLANT (Europe, Ukraine, panel bertanda OVERNIGHT). Gencatan senjata lokal kesembilan yang dimediasi IAEA berlaku pada Sabtu di sekitar PLTN Zaporizhzhia agar kru memperbaiki jalur listrik eksternal Ferrosplavna-1; tanda OVERNIGHT menunjukkan gencatan itu mulai berlaku semalam sebelum edisi Minggu. Perbaikan itu memulihkan pasokan listrik ke PLTN dari grid Ukraina setelah plant kehilangan daya eksternal sejak 25 November. Sumber: IAEA via ISW Russian Offensive Campaign Assessment, 5 Dec 2026, https://understandingwar.org/research/russia-ukraine/russian-offensive-campaign-assessment-december-5-2026/

5. GAMBIA COUNTS VOTES (Africa, Gambia). Gambia memilih presiden pada Sabtu 5 Dec. Presiden petahana Adama Barrow mengejar masa jabatan ketiga melawan enam penantang. Pemilih di Gambia memasukkan kelereng ke drum baja milik kandidat pilihannya. Hasil final diperkirakan diumumkan Minggu malam 6 Dec, jadi gambar hanya menyatakan penghitungan berjalan dan tidak mengklaim pemenang. Sumber: Reuters, Banjul 5 Dec 2026, https://krro.com/2026/12/04/incumbent-barrow-seeks-third-term-as-gambia-votes-for-president/

Catatan soal tanggal: entry ini dibangun pada 6 Dec pagi waktu Asia, tidak lama setelah bounty dibuka pukul 00.00 UTC. Cerita dipilih dari laporan yang terbit atau pertama dilaporkan pada 6 Dec 2026 di zona waktu Asia-Pasifik pagi itu. Peristiwa Sabtu waktu AS yang instannya jatuh pada 6 Dec di Asia dicatat apa adanya di daftar sumber.

## Cara menjalankan

Program grader adalah main.py, Python 3.13, standard library saja:

    MAKEFUN_OUTPUT_DIR=out python3 main.py

Tanpa variabel itu, output ditulis ke /output/entry.png. Program menyalin entry.png dari repo, lalu memeriksa ukuran file, magic bytes PNG/JPEG, dimensi dari header PNG IHDR atau segmen SOF JPEG (maksimal 1024x1024), batas 1 MiB, dan kesamaan sha256 antara sumber dan output. Kalau satu pemeriksaan gagal, output dihapus, pesan kesalahan ditulis ke stderr, dan program keluar dengan kode nonzero. Jalur sukses mencetak satu baris ringkas.

Gambar dibuat ulang dengan make_image.py (butuh Pillow dan font DejaVu):

    python3 make_image.py

## Verifikasi

entry.png hasil build sesi ini: 372728 byte, 1024x1024, sha256 65eaa7700e7c41125030dbdaf91983c515447529e3a8aaae8b6176974716fbee.

Simulasi grader dijalankan dua kali ke dua direktori output berbeda. Kedua output byte-identik dengan entry.png di repo, sha256 sama persis. Program tidak memakai network, randomness, atau jam dinding, jadi dua run selalu menulis byte yang sama.

Lisensi MIT, lihat file LICENSE.
