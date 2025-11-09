# Cara Commit ke GitHub

Panduan lengkap untuk commit file ke GitHub.

## 📋 Langkah 1: Install Git (Jika Belum Ada)

### Opsi A: Install Git untuk Windows

1. **Download Git**
   - Buka: https://git-scm.com/download/win
   - Download installer untuk Windows
   - Jalankan installer
   - Ikuti wizard (default settings sudah cukup)

2. **Verifikasi Install**
   - Buka Command Prompt atau PowerShell
   - Ketik: `git --version`
   - Jika muncul versi Git, berarti sudah terinstall

### Opsi B: Gunakan GitHub Desktop (Lebih Mudah)

1. **Download GitHub Desktop**
   - Buka: https://desktop.github.com/
   - Download dan install GitHub Desktop
   - Login dengan akun GitHub

2. **Keuntungan GitHub Desktop**
   - Interface lebih mudah
   - Tidak perlu command line
   - Visual untuk melihat perubahan

---

## 🚀 Langkah 2: Buat Repository di GitHub

1. **Buka [github.com](https://github.com)**
   - Login ke akun GitHub Anda
   - Jika belum punya akun, Sign up dulu (gratis)

2. **Buat Repository Baru**
   - Klik tombol "+" di pojok kanan atas
   - Pilih "New repository"
   - Isi:
     - **Repository name**: `customer-retention-prediction` (atau nama lain)
     - **Description**: "Sistem Prediksi Retensi Pelanggan E-Commerce"
     - **Visibility**: 
       - ✅ **Public** (untuk free tier, bisa diakses semua orang)
       - ❌ **Private** (hanya Anda yang bisa akses)
     - **Jangan** centang "Initialize with README"
     - **Jangan** centang "Add .gitignore"
     - **Jangan** centang "Choose a license"
   - Klik "Create repository"

3. **Copy URL Repository**
   - Setelah repository dibuat, Anda akan dapat URL seperti:
   - `https://github.com/USERNAME/customer-retention-prediction.git`
   - Copy URL ini (akan digunakan nanti)

---

## 💻 Langkah 3: Commit Menggunakan Command Line (Git)

### A. Setup Git (Pertama Kali)

Buka PowerShell atau Command Prompt di folder `codingan`:

```bash
cd "C:\Users\nblin\Desktop\sistem untuk Skripsi\codingan"
```

**Setup Git (hanya sekali):**
```bash
git config --global user.name "Nama Anda"
git config --global user.email "email@example.com"
```

Ganti:
- `Nama Anda` dengan nama Anda
- `email@example.com` dengan email GitHub Anda

### B. Inisialisasi Repository

```bash
# Masuk ke folder codingan
cd "C:\Users\nblin\Desktop\sistem untuk Skripsi\codingan"

# Inisialisasi git repository
git init

# Tambahkan semua file
git add .

# Commit file
git commit -m "Initial commit - Customer Retention Prediction System"

# Tambahkan remote repository (GANTI dengan URL repository Anda)
git remote add origin https://github.com/USERNAME/REPO-NAME.git

# Push ke GitHub
git branch -M main
git push -u origin main
```

**Ganti:**
- `USERNAME` dengan username GitHub Anda
- `REPO-NAME` dengan nama repository yang dibuat

**Contoh:**
```bash
git remote add origin https://github.com/john/customer-retention-prediction.git
```

### C. Jika Ada Error Authentication

Jika muncul error authentication, gunakan Personal Access Token:

1. **Buat Personal Access Token**
   - Buka GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
   - Klik "Generate new token (classic)"
   - Isi:
     - **Note**: "Customer Retention Prediction"
     - **Expiration**: Sesuai kebutuhan (90 days atau No expiration)
     - **Scopes**: Centang `repo` (semua)
   - Klik "Generate token"
   - **Copy token** (hanya muncul sekali!)

2. **Gunakan Token untuk Push**
   ```bash
   git push -u origin main
   ```
   - Username: username GitHub Anda
   - Password: **Paste token** (bukan password GitHub)

---

## 🖥️ Langkah 4: Commit Menggunakan GitHub Desktop (Lebih Mudah)

### A. Setup Repository

1. **Buka GitHub Desktop**
   - File → Add Local Repository
   - Klik "Choose..." dan pilih folder `codingan`
   - Klik "Add repository"

2. **Publish Repository**
   - Klik "Publish repository" di GitHub Desktop
   - Isi:
     - **Name**: `customer-retention-prediction`
     - **Description**: "Sistem Prediksi Retensi Pelanggan E-Commerce"
     - **Visibility**: Public atau Private
   - Klik "Publish repository"

### B. Commit Perubahan

1. **Lihat Perubahan**
   - GitHub Desktop akan menampilkan semua file yang berubah
   - Centang file yang ingin di-commit

2. **Commit**
   - Tulis commit message di bawah (contoh: "Initial commit")
   - Klik "Commit to main"

3. **Push ke GitHub**
   - Klik "Push origin" untuk upload ke GitHub

---

## 📝 Langkah 5: Update File (Commit Perubahan Baru)

Setelah commit pertama, jika ada perubahan file:

### Menggunakan Command Line:

```bash
cd "C:\Users\nblin\Desktop\sistem untuk Skripsi\codingan"

# Lihat file yang berubah
git status

# Tambahkan file yang berubah
git add .

# Commit perubahan
git commit -m "Update: deskripsi perubahan"

# Push ke GitHub
git push
```

### Menggunakan GitHub Desktop:

1. Buka GitHub Desktop
2. Lihat perubahan di tab "Changes"
3. Tulis commit message
4. Klik "Commit to main"
5. Klik "Push origin"

---

## ✅ Checklist Sebelum Commit

- [ ] Git sudah terinstall
- [ ] Akun GitHub sudah dibuat
- [ ] Repository sudah dibuat di GitHub
- [ ] File model sudah ditraining (`python train_model.py`)
- [ ] Folder `models/` berisi file model (.pkl)
- [ ] Semua file siap untuk di-commit

---

## 🐛 Troubleshooting

### Error: "git is not recognized"
**Solusi**: Install Git terlebih dahulu (Langkah 1)

### Error: "fatal: not a git repository"
**Solusi**: Jalankan `git init` di folder `codingan`

### Error: "fatal: remote origin already exists"
**Solusi**: 
```bash
git remote remove origin
git remote add origin https://github.com/USERNAME/REPO-NAME.git
```

### Error: "Authentication failed"
**Solusi**: 
- Gunakan Personal Access Token (bukan password)
- Atau gunakan GitHub Desktop

### Error: "Permission denied"
**Solusi**: 
- Pastikan URL repository benar
- Pastikan Anda punya akses ke repository
- Cek username dan repository name

---

## 💡 Tips

1. **Commit Message yang Baik**:
   - Gunakan deskripsi yang jelas
   - Contoh: "Initial commit", "Update model", "Fix bug prediction"

2. **Commit Sering**:
   - Commit setiap kali ada perubahan penting
   - Lebih baik commit kecil-kecil daripada satu commit besar

3. **Jangan Commit File Besar**:
   - GitHub free tier limit: 100MB per file
   - File model biasanya kecil, jadi aman

4. **Gunakan .gitignore**:
   - File `.gitignore` sudah ada
   - File yang di-ignore tidak akan di-commit

---

## 🎉 Selesai!

Setelah commit berhasil, file Anda akan ada di GitHub dan bisa diakses oleh semua orang (jika Public)!

**URL Repository**: `https://github.com/USERNAME/REPO-NAME`

---

## 📞 Butuh Bantuan?

1. **Git Documentation**: https://git-scm.com/doc
2. **GitHub Help**: https://docs.github.com
3. **GitHub Desktop Guide**: https://docs.github.com/en/desktop

---

**Selamat commit! 🚀**

