# Cara Push File ke Repository GitHub Anda

Repository Anda: https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM

**Status**: Repository masih kosong, perlu push file ke sana.

---

## 🚀 Langkah-Langkah Push File

### Langkah 1: Install Git (Jika Belum Ada)

1. **Download Git**
   - Buka: https://git-scm.com/download/win
   - Download installer untuk Windows
   - Install Git (default settings sudah cukup)
   - Restart PowerShell/Command Prompt

2. **Verifikasi Install**
   - Buka PowerShell
   - Ketik: `git --version`
   - Jika muncul versi Git, berarti sudah terinstall

---

### Langkah 2: Buka PowerShell di Folder codingan

Buka PowerShell dan masuk ke folder `codingan`:

```bash
cd "C:\Users\nblin\Desktop\sistem untuk Skripsi\codingan"
```

---

### Langkah 3: Setup Git (Hanya Sekali)

Jalankan perintah berikut (ganti email dengan email GitHub Anda):

```bash
git config --global user.name "samuel060404-boop"
git config --global user.email "email@example.com"
```

**Ganti**: `email@example.com` dengan email GitHub Anda

---

### Langkah 4: Inisialisasi dan Push File

Jalankan perintah berikut satu per satu:

```bash
# Inisialisasi git repository
git init

# Tambahkan semua file
git add .

# Commit file
git commit -m "Initial commit - Sistem Prediksi Retensi Pelanggan"

# Set branch ke main
git branch -M main

# Tambahkan remote repository
git remote add origin https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM.git

# Push ke GitHub
git push -u origin main
```

---

### Langkah 5: Authentication

Jika diminta username/password:

- **Username**: `samuel060404-boop`
- **Password**: Gunakan **Personal Access Token** (bukan password GitHub)

#### Cara Buat Personal Access Token:

1. **Buka GitHub**
   - Login ke https://github.com
   - Klik profil Anda (pojok kanan atas) → **Settings**

2. **Buka Developer Settings**
   - Scroll ke bawah, klik **Developer settings**
   - Klik **Personal access tokens** → **Tokens (classic)**

3. **Generate Token**
   - Klik **Generate new token** → **Generate new token (classic)**
   - Isi:
     - **Note**: `Sistem Prediksi Retensi`
     - **Expiration**: Sesuai kebutuhan (90 days atau No expiration)
     - **Scopes**: Centang `repo` (semua)
   - Klik **Generate token**

4. **Copy Token**
   - **PENTING**: Token hanya muncul sekali!
   - Copy token yang muncul
   - Simpan token di tempat aman

5. **Gunakan Token**
   - Saat `git push` diminta password
   - Username: `samuel060404-boop`
   - Password: **Paste token** (bukan password GitHub)

---

## ✅ Verifikasi

Setelah push berhasil:

1. **Buka Repository**
   - Buka: https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM
   - File Anda seharusnya sudah muncul

2. **Check File**
   - Pastikan folder `models/` ada
   - Pastikan file `app.py` ada
   - Pastikan file `requirements.txt` ada
   - Pastikan file `Procfile` ada

---

## 🐛 Troubleshooting

### Error: "git is not recognized"
**Solusi**: Install Git terlebih dahulu (Langkah 1)

### Error: "fatal: remote origin already exists"
**Solusi**: 
```bash
git remote remove origin
git remote add origin https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM.git
```

### Error: "Authentication failed"
**Solusi**: 
- Gunakan Personal Access Token (bukan password GitHub)
- Pastikan token memiliki permission `repo`

### Error: "Permission denied"
**Solusi**: 
- Pastikan URL repository benar
- Pastikan Anda punya akses ke repository
- Check username: `samuel060404-boop`

### Error: "failed to push some refs"
**Solusi**: 
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

---

## 🎉 Selesai!

Setelah push berhasil, file Anda akan muncul di GitHub!

**URL Repository**: https://github.com/samuel060404-boop/sistem-prediksi-retensi-SAM

Setelah file ada di GitHub, Anda bisa deploy ke Render.com atau Railway.app agar website bisa diakses!

---

## 📝 Checklist

- [ ] Git sudah terinstall
- [ ] Setup Git (user.name dan user.email)
- [ ] File model sudah ditraining
- [ ] Folder `models/` berisi file model
- [ ] Push file ke GitHub
- [ ] Verifikasi file muncul di GitHub

---

**Selamat push! 🚀**

