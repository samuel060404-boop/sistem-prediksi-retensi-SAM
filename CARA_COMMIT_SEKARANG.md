# Cara Commit ke Repository GitHub Anda

Repository Anda: `https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM.git`

## 🚀 Opsi 1: Menggunakan GitHub Desktop (Paling Mudah)

### Langkah 1: Install GitHub Desktop
1. Download: https://desktop.github.com/
2. Install GitHub Desktop
3. Login dengan akun GitHub Anda (samuel060404-boop)

### Langkah 2: Clone Repository
1. Buka GitHub Desktop
2. File → Clone repository
3. Pilih tab "URL"
4. URL: `https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM.git`
5. Local path: `C:\Users\nblin\Desktop\sistem untuk Skripsi\codingan`
6. Klik "Clone"

### Langkah 3: Copy File ke Repository
1. Copy semua file dari folder `codingan` ke folder repository yang sudah di-clone
2. Atau jika sudah di folder yang sama, skip langkah ini

### Langkah 4: Commit dan Push
1. Buka GitHub Desktop
2. Lihat file yang berubah di tab "Changes"
3. Tulis commit message: "Initial commit - Sistem Prediksi Retensi Pelanggan"
4. Klik "Commit to main"
5. Klik "Push origin" untuk upload ke GitHub

**Selesai!** File Anda sudah ada di GitHub!

---

## 💻 Opsi 2: Menggunakan Command Line (Git)

### Langkah 1: Install Git
1. Download: https://git-scm.com/download/win
2. Install Git (default settings sudah cukup)
3. Restart PowerShell/Command Prompt

### Langkah 2: Setup Git (Hanya Sekali)
Buka PowerShell di folder `codingan`:

```bash
cd "C:\Users\nblin\Desktop\sistem untuk Skripsi\codingan"

# Setup Git (hanya sekali)
git config --global user.name "samuel060404-boop"
git config --global user.email "email@example.com"
```

Ganti `email@example.com` dengan email GitHub Anda.

### Langkah 3: Inisialisasi dan Commit
```bash
# Masuk ke folder codingan
cd "C:\Users\nblin\Desktop\sistem untuk Skripsi\codingan"

# Inisialisasi git repository
git init

# Tambahkan semua file
git add .

# Commit file
git commit -m "Initial commit - Sistem Prediksi Retensi Pelanggan"

# Tambahkan remote repository
git remote add origin https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM.git

# Push ke GitHub
git branch -M main
git push -u origin main
```

### Langkah 4: Authentication
Jika diminta username/password:
- **Username**: `samuel060404-boop`
- **Password**: Gunakan **Personal Access Token** (bukan password GitHub)

**Cara buat token:**
1. Buka GitHub → Settings → Developer settings
2. Personal access tokens → Tokens (classic)
3. Generate new token (classic)
4. Note: "Sistem Prediksi Retensi"
5. Expiration: Sesuai kebutuhan (90 days atau No expiration)
6. Scopes: Centang `repo` (semua)
7. Generate token
8. **Copy token** (hanya muncul sekali!)
9. Gunakan token sebagai password saat push

---

## ✅ Checklist Sebelum Commit

- [ ] Git sudah terinstall (atau GitHub Desktop)
- [ ] File model sudah ditraining (`python train_model.py`)
- [ ] Folder `models/` berisi file model (.pkl)
- [ ] Semua file siap untuk di-commit

---

## 🐛 Troubleshooting

### Error: "git is not recognized"
**Solusi**: Install Git terlebih dahulu (Langkah 1 Opsi 2)

### Error: "fatal: remote origin already exists"
**Solusi**: 
```bash
git remote remove origin
git remote add origin https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM.git
```

### Error: "Authentication failed"
**Solusi**: 
- Gunakan Personal Access Token (bukan password GitHub)
- Atau gunakan GitHub Desktop

### Error: "Permission denied"
**Solusi**: 
- Pastikan URL repository benar
- Pastikan Anda punya akses ke repository

---

## 🎉 Selesai!

Setelah commit berhasil, file Anda akan ada di GitHub!

**URL Repository**: https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM

---

**Selamat commit! 🚀**

