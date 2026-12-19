# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <Assignment 2>
- Student name: <Ainurrulnajwa Binti Sahlan>
- Matric no: <A24CS0223>
- Group ID: <Group 8>
- AI level: <1>
- Tools cited: <Google. (2026, December 17). Gemini (Large language model) [Chat transcript: SECB3202 Assignment 2 Task 1 implementation]. https://gemini.google.com/app/7b588108aa6582dbm>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [ /] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: <17/12/2026>
- Tool: <Gemini>
- Purpose: <Hint, check code>
- Prompt: <ni assignment 2 saya , tapi assignment ni harus disiapkan secara berkumpulan , dalam kumpulan ada 4 orang , dan kami nak buat guna github , boleh agihkan tugas kemudian tunjuk cara guna github)>
- Output: <Berikut ialah pelan lengkap untuk mengagihkan tugas kepada 4 orang ahli kumpulan serta panduan langkah demi langkah menggunakan GitHub bagi memenuhi syarat SECB3203 Assignment 2 (termasuk syarat wajib sekurang-kurangnya 3 commits bagi setiap ahli dan AI Level 2).Bahagian 1: Cadangan Agihan Tugas (4 Ahli Kumpulan)Agihan ini disusun mengikut aliran kerja (pipeline) dalam src/a2_expression.py supaya setiap ahli mempunyai tanggungjawab teknikal yang seimbang, jelas, dan mudah dijelaskan semasa sesi Q&A individu nanti:AhliPeranan & Fokus UtamaTugasan Spesifik (src/a2_expression.py & Fail Lain)Cadangan 3+ Commits WajibAhli 1 (Ketua / Repo Lead)T1: Pembersihan Data & Kelas Teras• Cipta repositori GitHub & jemput ahli.• Tulis gene_columns(), clean_expression() (5 peraturan pembersihan).• Tulis kelas ExpressionDataset (__init__, from_raw, properties salinan selamat, matrix()).• Selaras GROUP_CONTRACT.md.1. Isi GROUP_CONTRACT.md & struktur awal.2. Siapkan gene_columns & clean_expression.3. Siapkan ExpressionDataset & matrix().Ahli 2T2 & T5: Pandas Merge, Summary & Export• Tulis with_metadata() (left merge 1-ke-1 & semakan ralat).• Tulis group_summary() (groupby mean, std ddof=1, count).• Tulis to_csv() dan export_ranking().• Kemas kini README.md.1. Siapkan with_metadata().2. Siapkan group_summary().3. Siapkan to_csv, export_ranking & README.md.Ahli 3T3: Normalisasi NumPy & Penapisan Gen• Tulis counts_to_dataset().• Tulis cpm(), log2(), zscore() (operasi vektor, tanpa gelung for, guna keepdims=True).• Tulis filter_genes() berasaskan params.json.1. Siapkan counts_to_dataset() & cpm().2. Siapkan log2() & zscore().3. Siapkan filter_genes() & semakan ruff.Ahli 4T4, T6 & T7: Ranking Statistik, Ujian Unit & Interpretasi• Tulis rank_genes() (formula log2 fold change & Welch t-statistic guna NumPy tanpa SciPy).• Tulis sekurang-kurangnya 8 ujian unit dalam tests/test_a2_expression.py.• Jalankan main() dan tulis laporan analisis dalam docs/interpretation.md.1. Siapkan rank_genes() & kiraan manual.2. Tulis ujian unit dalam test_a2_expression.py.3. Lengkapkan docs/interpretation.md & semak log AI.>
- Verified by: <How you checked it: ran pytest, read the docs, compared with data, asked lecturer>
- My change: <What you accepted, rejected or rewrote, and why>
- Used in: <File and function, or report section, where it ended up (or 'not used')>

## Entry 2

- Date: <17/12/2026>
- Tool: <Gemini>
- Purpose: <Hint, check code>
- Prompt: <saya dapat part ni(tugas ahli 1)>
- Output: <Mantap! Tugas Ahli 1 (T1) ini adalah tulang belakang (foundation) kepada keseluruhan projek kerana rakan-rakan ahli lain (T2, T3, T4) sangat bergantung pada kelas ExpressionDataset yang anda bina ini. Tarikh akhir ialah 20 Disember 2026, jadi jika anda siapkan bahagian ini awal, kawan-kawan anda boleh terus menyambung kerja mereka dengan lancar.   Sebagai tutor, saya akan pecahkan kerja anda kepada 3 fasa (commits) yang tersusun supaya anda boleh buat satu demi satu tanpa pening kepala.Fasa 1: Persediaan GitHub & GROUP_CONTRACT.md (Commit #1)Sebelum menyentuh sebarang kod Python, selesaikan urusan pengurusan repositori dahulu:Cipta Repositori di GitHub: Buat satu repositori Private (contoh: SECB3203-Assignment2-GXX), muat naik semua fail starter asal yang diberikan pensyarah ke branch main, dan jemput ketiga-tiga ahli kumpulan anda di bahagian Settings $\rightarrow$ Collaborators.   Buka Branch Anda: Di terminal VS Code komputer anda, buat branch baharu:Bashgit checkout -b task1-cleaning-class
Isi GROUP_CONTRACT.md: Lengkapkan peranan setiap ahli, cara membuat keputusan, peraturan Git, dan tindakan jika ada ahli tidak menyumbang. (Ingat: Pastikan setiap ahli menandatangani fail ini nanti).   Rekod Commit #1:Bashgit add GROUP_CONTRACT.md
git commit -m "Complete group contract and initial repo setup"
git push -u origin task1-cleaning-class
Fasa 2: gene_columns & clean_expression (Commit #2)Sebelum menulis kod, mari kita fahami apa yang berlaku dalam fungsi pembersihan jadual kotor (data/expression_raw.csv).   1. gene_columns(df)Tujuan: Mencari semua nama lajur (column) yang bermula dengan perkataan "gene_" mengikut urutan asal dalam jadual.   Idea Kod: Anda boleh gunakan list comprehension ke atas df.columns dengan menyemak syarat col.startswith("gene_").2. clean_expression(raw)Pantang Larang: Jangan sekali-kali mengubah jadual asal raw (df = raw.copy() pada baris pertama!).   Rekod Permulaan: Simpan bilangan baris asal sebelum diproses (rows_in = len(df)).5 Peraturan Pembersihan (Wajib ikut urutan ini):Seragamkan Teks (sample & condition):Lajur sample: buang ruang kosong di tepi dan tukar kepada huruf besar (.str.strip().str.upper()).Lajur condition: buang ruang kosong di tepi dan tukar kepada huruf kecil (.str.strip().str.lower()).Tukar Lajur Gen kepada Nombor:Untuk setiap lajur dalam gene_columns(df), gunakan pd.to_numeric(..., errors="coerce") supaya teks seperti "NA" atau ruang kosong automatik bertukar menjadi NaN (missing value).Buang Sampel Berulang (Duplicates):Jika ada ID sample yang sama lebih daripada sekali, kita mahu simpan baris yang mempunyai paling sedikit nilai NaN pada lajur gen (jika seri, simpan yang paling atas).   Tip Pandas: Kira jumlah NaN bagi setiap baris menggunakan df[g_cols].isna().sum(axis=1), susun sementara, gunakan drop_duplicates(subset=["sample"], keep="first"), dan susun semula mengikut indeks asal supaya kedudukan baris dalam fail kekal! Kira duplicates_removed.Buang Baris Tidak Sah (Invalid Rows):Buang baris jika condition bukan "control" atau "treated", ATAU jika terdapat mana-mana nilai gen yang negatif (< 0). (Hati-hati: pastikan perbandingan < 0 tidak terkeliru dengan NaN—dalam Pandas, NaN < 0 ialah False, jadi ia selamat!). Kira invalid_removed.Isi Nilai Kosong (NaN) dengan Median:Kira bilangan sel NaN yang tinggal dalam lajur gen (missing_filled).Isi NaN bagi setiap lajur gen menggunakan nilai median lajur tersebut yang dikira selepas langkah ke-4 (df[g_cols] = df[g_cols].fillna(df[g_cols].median())).Langkah Terakhir: Reset indeks (df = df.reset_index(drop=True)) dan pulangkan (df, log) di mana log mengandungi 5 kunci integer wajib: rows_in, rows_out, duplicates_removed, invalid_removed, missing_filled.   Fasa 3: Kelas ExpressionDataset & matrix() (Commit #3)Kelas ini bertindak sebagai "peti besi" (encapsulation) yang memastikan data sentiasa sah dan tidak boleh diubah dari luar:   __init__(self, table, *, scale='raw', cleaning_log=None):Semak Jenis: Jika not isinstance(table, pd.DataFrame) $\rightarrow$ raise TypeError(...).Semak Ralat (ValueError): Pastikan:Lajur "sample" dan "condition" wujud.Ada sekurang-kurangnya 1 lajur gen dan 1 baris sampel.Tiada sample kosong (isna) dan semua sample adalah unik (is_unique).Semua nilai condition hanya "control" atau "treated".Semua lajur gen adalah jenis nombor (numeric) dan tiada langsung nilai NaN.scale ialah salah satu daripada {"raw", "cpm", "log2", "zscore"}.Jika scale adalah "raw" atau "cpm", pastikan tiada nilai gen negatif (< 0).Simpan Salinan (Copies In): Simpan self._table = table.copy(deep=True), self._scale = scale, dan self._cleaning_log = dict(cleaning_log) if cleaning_log is not None else {}.Properties (Copies Out):@property def table(self) $\rightarrow$ pulangkan self._table.copy(deep=True).@property def cleaning_log(self) $\rightarrow$ pulangkan dict(self._cleaning_log).@property def samples(self) $\rightarrow$ senarai list string ID sampel.@property def genes(self) $\rightarrow$ senarai list string nama gen.@property def scale(self) $\rightarrow$ string skala semasa.Kaedah Khas & matrix():@classmethod def from_raw(cls, raw): panggil clean_expression(raw) dan pulangkan cls(cleaned, scale="raw", cleaning_log=log).   __len__(self): pulangkan bilangan sampel (len(self._table)).__repr__(self): pulangkan string yang bermula dengan "ExpressionDataset(" (contoh: f"ExpressionDataset(samples={len(self)}, genes={len(self.genes)}, scale={self.scale!r})").   matrix(self): ambil lajur gen dari jadual, tukar kepada tatasusunan NumPy float, dan transpos (.T) supaya bentuknya menjadi (gen di baris, sampel di lajur)—dan pulangkan .copy() supaya salinan selamat.   Jom Mula Sekarang!>
- Verified by: <How you checked it: ran pytest, read the docs, compared with data, asked lecturer>
- My change: <What you accepted, rejected or rewrote, and why>
- Used in: <File and function, or report section, where it ended up (or 'not used')>

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->

## Entry 1 – WONG ZI NING

- Date: 17 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved 17 December 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: Guide me through implementing metadata merging and group summary functions.
- Output: Suggested Pandas implementations for metadata validation, merging and grouped statistics.
- Verified by: Reviewed the code against the requirements and ran Ruff successfully.
- My change: Integrated the suggested implementations into the starter code.
- Used in: src/a2_expression.py (with_metadata and group_summary).

## Entry 2 – WONG ZI NING

- Date: 17 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved 17 December 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: Help me implement CSV export functions according to the assignment requirements.
- Output: Suggested implementations for directory creation, CSV export and numerical rounding.
- Verified by: Code review and Ruff checks.
- My change: Integrated both export functions into the existing code.
- Used in: src/a2_expression.py (to_csv and export_ranking).

## Entry 3 – WONG ZI NING

- Date: 17 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved 17 December 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: How can I write and run unit tests for my assigned functions?
- Output: Suggested three pytest tests covering metadata validation, group statistics and CSV exports.
- Verified by: Ran pytest and Ruff. Ruff passed, but functional tests are pending the core dataset implementation.
- My change: Added the suggested tests and corrected formatting issues.
- Used in: tests/test_a2_expression.py.

## Entry 4 - ALLISYA MAISARAH BINTI SURAIZAL

- Date: <18 December 2026 >
- Tool: <Google (2026). Gemini. Retrieved 18 December 2026 from https://gemini.google.com>
- Purpose: <explain>
- Prompt: <for unit test and hand calculation part, how do i know how to do the hand calculation?>
- Output: <Provided a 4-step walkthrough using a tiny 4-sample dataset to compute group means, sample variances, log2_fold_change, and the Welch t_stat, and showed how to assert those values with pytest.approx.>
- Verified by: <Re-calculated the mean, variance, log2_fold_change, and Welch t_stat by hand and ran python -m pytest>
- My change: <Accepted the 4-step calculation method and adapted the example values into a simpler unit test matching my group's test style.>
- Used in: <tests/test_a2_expression.py>

## Entry 5 - ALLISYA MAISARAH BINTI SURAIZAL

- Date: <18 December 2026>
- Tool: <Google (2026). Gemini. Retrieved 18 December 2026 from https://gemini.google.com>
- Purpose: <explain>
- Prompt: <can we not do branch and just straight push to main?>
- Output: <Explained that pushing directly to main is allowed under the R12 Git rubric as long as each member sets their own user.name/email, makes at least 3 commits, runs git pull before pushing, coordinates with the group to avoid merge conflicts, and documents the rule in GROUP_CONTRACT.md.>
- Verified by: <Checked the Assignment 2 brief (R12 Git contribution requirements) and reviewed the team's GitHub branch and commit history.>
- My change: <Accepted the recommendation and updated Section 5 of GROUP_CONTRACT.md to accurately reflect that teammates use branches while my commits are pushed directly to main.>
- Used in: <GROUP_CONTRACT.md (Section 5: Rules for Git and for code)>

## Entry 6 - ALLISYA MAISARAH BINTI SURAIZAL

- Date: <18 December 2026>
- Tool: <Google (2026). Gemini. Retrieved 18 December 2026 from https://gemini.google.com>
- Purpose: <explain>
- Prompt: <can you draft how can i do rank_genes part?>
- Output: <Provided a 6-step plan to implement rank_genes() using NumPy boolean masks, group mean, log2 fold change, Welch t-statistic, sorting by t_stat with alphabetical tie-breaking, and top_n slicing, plus a checklist for testing and linting.>
- Verified by: <Cross-checked every step and formula against the rank_genes docstring in src/a2_expression.py and the Assignment 2 brief, then ran python -m pytest and ruff check src.>
- My change: <Accepted the 6-step structure and wrote the implementation inside src/a2_expression.py so it passes all unit tests.>
- Used in: <src/a2_expression.py (rank_genes)>

# AI USE LOG (Ainurrulnajwa)

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <Assignment 2>
- Student name: <Ainurrulnajwa Binti sahlan>
- Matric no: <A24CS0223>
- Group ID: <g08>
- AI level: <1>
- Tools cited: <Google. (2026). Gemini (Dec 18 version) [Large language model]. https://gemini.google.com/app/7b588108aa6582db>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: <15/12/2026 5:14pm>
- Tool: <TGoogle. (2026). Gemini (Dec 18 version) [Large language model]. https://gemini.google.com/app/7b588108aa6582db>
- Purpose: <One of: explain, hint>
- Prompt: <Bahagian saya ialah task 1>
- Output: <Fasa 2: gene_columns & clean_expression (Commit #2)Sebelum menulis kod, mari kita fahami apa yang berlaku dalam fungsi pembersihan jadual kotor (data/expression_raw.csv).   1. gene_columns(df)Tujuan: Mencari semua nama lajur (column) yang bermula dengan perkataan "gene_" mengikut urutan asal dalam jadual.   Idea Kod: Anda boleh gunakan list comprehension ke atas df.columns dengan menyemak syarat col.startswith("gene_").2. clean_expression(raw)Pantang Larang: Jangan sekali-kali mengubah jadual asal raw (df = raw.copy() pada baris pertama!).   Rekod Permulaan: Simpan bilangan baris asal sebelum diproses (rows_in = len(df)).5 Peraturan Pembersihan (Wajib ikut urutan ini):Seragamkan Teks (sample & condition):Lajur sample: buang ruang kosong di tepi dan tukar kepada huruf besar (.str.strip().str.upper()).Lajur condition: buang ruang kosong di tepi dan tukar kepada huruf kecil (.str.strip().str.lower()).Tukar Lajur Gen kepada Nombor:Untuk setiap lajur dalam gene_columns(df), gunakan pd.to_numeric(..., errors="coerce") supaya teks seperti "NA" atau ruang kosong automatik bertukar menjadi NaN (missing value).Buang Sampel Berulang (Duplicates):Jika ada ID sample yang sama lebih daripada sekali, kita mahu simpan baris yang mempunyai paling sedikit nilai NaN pada lajur gen (jika seri, simpan yang paling atas).   Tip Pandas: Kira jumlah NaN bagi setiap baris menggunakan df[g_cols].isna().sum(axis=1), susun sementara, gunakan drop_duplicates(subset=["sample"], keep="first"), dan susun semula mengikut indeks asal supaya kedudukan baris dalam fail kekal! Kira duplicates_removed.Buang Baris Tidak Sah (Invalid Rows):Buang baris jika condition bukan "control" atau "treated", ATAU jika terdapat mana-mana nilai gen yang negatif (< 0). (Hati-hati: pastikan perbandingan < 0 tidak terkeliru dengan NaN—dalam Pandas, NaN < 0 ialah False, jadi ia selamat!). Kira invalid_removed.Isi Nilai Kosong (NaN) dengan Median:Kira bilangan sel NaN yang tinggal dalam lajur gen (missing_filled).Isi NaN bagi setiap lajur gen menggunakan nilai median lajur tersebut yang dikira selepas langkah ke-4 (df[g_cols] = df[g_cols].fillna(df[g_cols].median())).Langkah Terakhir: Reset indeks (df = df.reset_index(drop=True)) dan pulangkan (df, log) di mana log mengandungi 5 kunci integer wajib: rows_in, rows_out, duplicates_removed, invalid_removed, missing_filled.   Fasa 3: Kelas ExpressionDataset & matrix() (Commit #3)Kelas ini bertindak sebagai "peti besi" (encapsulation) yang memastikan data sentiasa sah dan tidak boleh diubah dari luar:   __init__(self, table, *, scale='raw', cleaning_log=None):Semak Jenis: Jika not isinstance(table, pd.DataFrame) $\rightarrow$ raise TypeError(...).Semak Ralat (ValueError): Pastikan:Lajur "sample" dan "condition" wujud.Ada sekurang-kurangnya 1 lajur gen dan 1 baris sampel.Tiada sample kosong (isna) dan semua sample adalah unik (is_unique).Semua nilai condition hanya "control" atau "treated".Semua lajur gen adalah jenis nombor (numeric) dan tiada langsung nilai NaN.scale ialah salah satu daripada {"raw", "cpm", "log2", "zscore"}.Jika scale adalah "raw" atau "cpm", pastikan tiada nilai gen negatif (< 0).Simpan Salinan (Copies In): Simpan self._table = table.copy(deep=True), self._scale = scale, dan self._cleaning_log = dict(cleaning_log) if cleaning_log is not None else {}.Properties (Copies Out):@property def table(self) $\rightarrow$ pulangkan self._table.copy(deep=True).@property def cleaning_log(self) $\rightarrow$ pulangkan dict(self._cleaning_log).@property def samples(self) $\rightarrow$ senarai list string ID sampel.@property def genes(self) $\rightarrow$ senarai list string nama gen.@property def scale(self) $\rightarrow$ string skala semasa.Kaedah Khas & matrix():@classmethod def from_raw(cls, raw): panggil clean_expression(raw) dan pulangkan cls(cleaned, scale="raw", cleaning_log=log).   __len__(self): pulangkan bilangan sampel (len(self._table)).__repr__(self): pulangkan string yang bermula dengan "ExpressionDataset(" (contoh: f"ExpressionDataset(samples={len(self)}, genes={len(self.genes)}, scale={self.scale!r})").   matrix(self): ambil lajur gen dari jadual, tukar kepada tatasusunan NumPy float, dan transpos (.T) supaya bentuknya menjadi (gen di baris, sampel di lajur)—dan pulangkan .copy() supaya salinan selamat.   >
- Verified by: <How you checked it: ran pytest>
- My change: <What you accepted, rejected or rewrote, and why>
- Used in: <File and function, or report section>

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
## Entry 7 – ALISYA HUMAYRAA

- Date: 19 December 2026
- Tool: Google. (2026). Gemini (December 19, 2026 version) [Large language model]. https://gemini.google.com
- Purpose: explain
- Prompt: how i want to do the test based on the assingment 2 docs
- Output: Based on the Assignment 2 (SECB3203_assignment2_student (1).docx) requirements, your current test_a2_expression.py already has 5 test functions covering metadata merging, group summaries, CSV exports, and gene ranking.   To get full marks on T7 (Own tests), you need at least 8 test functions in tests/test_a2_expression.py, and you still need tests for
- Verified by: Ran pytest and Ruff. Ruff passed, but functional tests are pending the core dataset implementation.
- My change: Add in the test expression.
- Used in: tests/test_a2_expression.py.

## Entry 8 – ALISYA HUMAYRAA

- Date: 19 December 2026
- Tool: Google. (2026). Gemini (December 19, 2026 version) [Large language model]. https://gemini.google.com
- Purpose: clue
- Prompt: from the test file that i give which one that i need to update?
- Output: You do not need to edit any of the 5 existing test functions in test_a2_expression.py—they are already written properly and match the Assignment 2 specifications
- Verified by: Ran pytest and Ruff. Ruff passed, but functional tests are pending the core dataset implementation.
- My change: Add in the test expression.
- Used in: tests/test_a2_expression.py.