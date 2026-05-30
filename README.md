# AWS EC2 Automated Inventory Auditor

An automated Python script leveraging Boto3 to audit, fetch metadata, and map all Amazon EC2 instances within a specific region (`ap-southeast-1`) efficiently.

---

## 🎯 Tujuan Proyek (Project Purpose)

* **Otomatisasi Audit:** Menghilangkan proses pengecekan manual satu per satu di AWS Management Console.
* **Visibilitas Infrastruktur:** Menyediakan informasi instan mengenai status operasional (*running/stopped*), spesifikasi (*instance type*), jaringan (*private IP*), hingga detail OS (*AMI Name*) dari seluruh server.
* **Manajemen Data yang Bersih:** Menghasilkan *output* terstruktur (menggunakan format tabulasi) yang siap diekspor ke spreadsheet untuk kebutuhan pelaporan aset, keuangan, atau keamanan.

---

## 💻 Cara Menggunakan (How to Use)

### 1. Prasyarat (Prerequisites)
Pastikan Anda sudah mengonfigurasi AWS CLI di komputer Anda:
```bash
aws configure