# 📊 Data Kepemilikan Saham Perusahaan Terbuka (di atas 1%)
# Stock Ownership Data — Indonesia Listed Companies (Above 1%)

---

## 🇮🇩 Bahasa Indonesia

Dataset pemegang saham utama (≥1% kepemilikan) pada seluruh perusahaan tercatat di **Bursa Efek Indonesia (BEI)**, disediakan oleh **PT Kustodian Sentral Efek Indonesia (KSEI)** untuk **PT Bursa Efek Indonesia (BEI)**.

### Informasi Data

| Detail | Keterangan |
|---|---|
| **Tanggal Data** | 27 Februari 2026 |
| **Jumlah Record** | 7.257 |
| **Emiten Unik** | 955 kode saham |
| **Investor Unik** | 5.226 |
| **Sumber** | KSEI melalui BEI |
| **Dasar Hukum** | Keputusan Dewan Komisioner (KDK) OJK No. 1/KDK.04/2026; Surat Penetapan OJK No. S-20/PM.1/2026 (26 Februari 2026) |

### Catatan Penting

Berdasarkan surat pengantar dari KSEI:

1. Sumber data saham *scripless* (tanpa warkat) berasal dari Sub Rekening Efek (SRE) pada C-BEST. Sumber data saham *scrip* (warkat) berasal dari rekening warkat pada sistem eBAE.
2. Kepemilikan dihitung pada data SRE baik yang telah terhubung Single Investor Identification (SID) maupun dari SRE Investor yang belum memiliki/terhubung SID.
3. Pada sistem eBAE, data berasal dari pelaporan oleh Biro Administrasi Efek (BAE) atau Penerbit Efek yang menyelenggarakan administrasi Efek sendiri (BAE in House).
4. Investor dengan klasifikasi Lokal/Asing yang belum teridentifikasi dicatat pada rekening warkat khusus.
5. Persentase atas Saham Hak Suara Multipel diperhitungkan dari jumlah kepemilikan saham bukan hak suara.

> **Disclaimer**: Seluruh Data dan Informasi dengan subject "Data Kepemilikan Saham Perusahaan Terbuka di atas 1%" hanya dapat digunakan oleh PT Bursa Efek Indonesia (BEI) sesuai dengan tujuan penggunaan sebagaimana tercantum dalam Keputusan OJK dan Penetapan OJK. Dataset ini dipublikasikan ulang untuk tujuan riset dan edukasi.

---

## 🇬🇧 English

Dataset of **major shareholders** (≥1% ownership) in all companies listed on the **Indonesia Stock Exchange (IDX/BEI)**, provided by **PT Kustodian Sentral Efek Indonesia (KSEI)** to **PT Bursa Efek Indonesia (BEI)**.

### Dataset Information

| Detail | Value |
|---|---|
| **Data Date** | 27 February 2026 |
| **Total Records** | 7,257 |
| **Unique Issuers** | 955 share codes |
| **Unique Investors** | 5,226 |
| **Source** | KSEI via BEI |
| **Legal Basis** | OJK Commissioner Board Decision No. 1/KDK.04/2026; OJK Directive No. S-20/PM.1/2026 (26 February 2026) |

### Key Notes

Based on the cover letter from KSEI:

1. Scripless (electronic) share data is sourced from Sub Securities Accounts (SRE) on C-BEST. Physical certificate (scrip) data comes from scrip accounts on the eBAE system.
2. Ownership is calculated from SRE data, both accounts linked to a Single Investor Identification (SID) and those not yet linked.
3. In the eBAE system, data comes from reporting by Securities Administration Bureaus (BAE) or Issuers that administer their own securities (BAE in House).
4. Investors whose Local/Foreign classification is not yet identified are recorded in special scrip accounts.
5. Percentages for Multiple Voting Rights Shares are calculated from non-voting share ownership.

> **Disclaimer**: All data with the subject "Stock Ownership Data for Listed Companies Above 1%" is intended for use by PT Bursa Efek Indonesia (BEI) in accordance with the OJK Decision and Directive. This dataset is republished for research and educational purposes.

---

## 📁 Struktur File / File Structure

```
├── data/
│   └── kepemilikan_saham_20260227.csv   # Dataset bersih / Cleaned dataset
├── scripts/
│   └── extract_pdf.py                   # Skrip ekstraksi (pdfplumber) / Extraction script
├── Data Kepemilikan Saham ... .pdf       # Dokumen sumber asli (73 halaman) / Original PDF (73 pages)
└── README.md
```

## 📋 Deskripsi Kolom / Column Descriptions

| Kolom / Column | Deskripsi / Description | Contoh / Example |
|---|---|---|
| `date` | Tanggal data / Record date | `27-Feb-2026` |
| `share_code` | Kode saham / Stock ticker | `AADI`, `BBCA` |
| `issuer_name` | Nama perusahaan / Company name | `ADARO ANDALAN INDONESIA TBK` |
| `investor_name` | Nama pemegang saham / Shareholder name | `ADARO STRATEGIC INVESTMENTS` |
| `investor_type` | Kode jenis investor / Investor type code | `CP`, `ID`, `IB` |
| `local_foreign` | Lokal (`L`) atau Asing (`A`) / Local or Foreign | `L` |
| `nationality` | Kebangsaan investor / Nationality | `INDONESIA` |
| `domicile` | Domisili investor / Domicile | `INDONESIA` |
| `holdings_scripless` | Saham tanpa warkat (elektronik) / Electronic shares | `3200142830` |
| `holdings_scrip` | Saham warkat (fisik) / Physical certificate shares | `0` |
| `total_holding_shares` | Total saham / Total shares owned | `3200142830` |
| `percentage` | Persentase kepemilikan / Ownership % | `41.10` |

### Kode Jenis Investor / Investor Type Codes

| Kode / Code | Deskripsi / Description |
|---|---|
| `CP` | Korporasi / Corporate |
| `ID` | Individu / Individual |
| `IB` | Bank Institusi / Institutional Bank |
| `MF` | Reksa Dana / Mutual Fund |
| `SC` | Perusahaan Sekuritas / Securities Company |
| `IS` | Asuransi / Insurance |
| `PF` | Dana Pensiun / Pension Fund |
| `FD` | Yayasan / Foundation |
| `OT` | Lainnya / Other |

## 🔧 Penggunaan / Usage

### Python

```python
import pandas as pd

df = pd.read_csv("data/kepemilikan_saham_20260227.csv")

# 10 kepemilikan terbesar / Top 10 largest shareholdings
print(df.nlargest(10, "percentage")[["share_code", "issuer_name", "investor_name", "percentage"]])

# Pemegang saham perusahaan tertentu / Shareholders of a specific company
bbca = df[df["share_code"] == "BBCA"]
print(bbca[["investor_name", "investor_type", "percentage"]])

# Distribusi lokal vs asing / Local vs Foreign distribution
print(df["local_foreign"].value_counts())
```

### Regenerasi CSV dari PDF / Regenerate CSV from PDF

```bash
pip install pdfplumber pandas
python scripts/extract_pdf.py
```

## 📜 Sumber Data & Atribusi / Data Source & Attribution

Data ini diungkapkan secara publik oleh **PT Kustodian Sentral Efek Indonesia (KSEI)** kepada **PT Bursa Efek Indonesia (BEI)** berdasarkan:

This data is publicly disclosed by **PT Kustodian Sentral Efek Indonesia (KSEI)** to **PT Bursa Efek Indonesia (BEI)** pursuant to:

- Keputusan Dewan Komisioner (KDK) OJK No. 1/KDK.04/2026 tentang Penetapan KSEI dan BEI sebagai Penyedia Data Kepemilikan Saham Perusahaan Terbuka kepada Publik
- Surat Penetapan OJK No. S-20/PM.1/2026 (26 Februari 2026)

📄 Dokumen asli / Original document: [PDF via IDX](https://www.idx.co.id/StaticData/NewsAndAnnouncement/ANNOUNCEMENTSTOCK/From_EREP/202603/74cc72f7e5_29d7ff8853.pdf)

## 📄 Lisensi / License

Repository ini dilisensikan di bawah [MIT License](LICENSE). Data yang mendasari merupakan informasi publik yang diungkapkan oleh KSEI/BEI berdasarkan regulasi pasar modal Indonesia.

This repository is licensed under the [MIT License](LICENSE). The underlying data is public information disclosed by KSEI/BEI under Indonesian capital market regulations.
