# Cara Deploy Website Agar Bisa Diakses

Setelah commit ke GitHub, langkah selanjutnya adalah deploy ke platform hosting agar website bisa diakses dari perangkat manapun.

## 🚀 Opsi Tercepat: Render.com (Gratis)

### Langkah 1: Buka Render.com
1. Buka [render.com](https://render.com)
2. Sign up dengan GitHub (paling mudah)
3. Authorize GitHub jika diminta

### Langkah 2: Deploy Web Service
1. Klik tombol **"New +"** di pojok kanan atas
2. Pilih **"Web Service"**

### Langkah 3: Connect Repository
1. Pilih **"Connect account"** jika belum connect GitHub
2. Pilih repository: **`sistem-prediksi-retensi-SAM`**
3. Klik **"Connect"**

### Langkah 4: Konfigurasi Deployment
Isi konfigurasi berikut:

- **Name**: `sistem-prediksi-retensi` (atau nama lain)
- **Environment**: `Python 3`
- **Region**: `Singapore` (terdekat dengan Indonesia)
- **Branch**: `main`
- **Root Directory**: `codingan` (atau kosongkan jika semua file di root repository)
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:app`
- **Plan**: `Free` (untuk skripsi)

### Langkah 5: Create Web Service
1. Klik **"Create Web Service"**
2. Render akan otomatis build dan deploy
3. Tunggu sampai status **"Live"** (biasanya 5-10 menit)
4. Bisa lihat progress di dashboard

### Langkah 6: Akses Website!
Setelah deployment selesai, Anda akan dapat URL seperti:
```
https://sistem-prediksi-retensi.onrender.com
```

**Copy URL ini dan share ke semua orang!**

---

## ⚡ Alternatif: Railway.app (Lebih Cepat)

### Langkah 1: Buka Railway.app
1. Buka [railway.app](https://railway.app)
2. Sign up dengan GitHub

### Langkah 2: Deploy
1. Klik **"New Project"**
2. Pilih **"Deploy from GitHub repo"**
3. Pilih repository: **`sistem-prediksi-retensi-SAM`**
4. Railway akan auto-detect Python
5. Deploy otomatis

### Langkah 3: Konfigurasi (Jika Perlu)
Jika perlu konfigurasi manual:
- **Start Command**: `gunicorn app:app`

### Langkah 4: Akses Website
URL akan seperti:
```
https://sistem-prediksi-retensi.railway.app
```

---

## 📋 Checklist Sebelum Deploy

- [x] Repository sudah di-commit ke GitHub ✅
- [ ] File `Procfile` ada di repository
- [ ] File `requirements.txt` lengkap (sudah include gunicorn)
- [ ] File `app.py` sudah production-ready
- [ ] Folder `models/` berisi file model (.pkl)

**Catatan**: Pastikan semua file termasuk folder `models/` sudah di-commit ke GitHub!

---

## 🔍 Verifikasi Setelah Deploy

Setelah deploy selesai, test:

1. **Test Homepage**
   - Buka URL website
   - Pastikan halaman utama muncul

2. **Test Prediction**
   - Isi form dengan data sample
   - Klik "Prediksi Retensi Pelanggan"
   - Pastikan hasil prediksi muncul

3. **Test dari Smartphone**
   - Buka browser di smartphone
   - Ketik URL website
   - Test prediksi dari smartphone

---

## 🐛 Troubleshooting

### Error: "Model tidak ditemukan"
**Solusi**: 
- Pastikan folder `models/` di-commit ke GitHub
- Check di GitHub apakah folder `models/` ada
- Rebuild aplikasi di Render

### Error: "Module not found"
**Solusi**:
- Pastikan semua dependencies ada di `requirements.txt`
- Pastikan `gunicorn` ada di `requirements.txt`
- Rebuild aplikasi

### Error: "Application error"
**Solusi**:
- Check logs di Render dashboard
- Pastikan `Procfile` ada dan benar
- Pastikan `Start Command` benar: `gunicorn app:app`

### Aplikasi Sleep (Render Free Tier)
**Solusi**:
- Render free tier akan sleep setelah 15 menit tidak aktif
- Pertama kali akses akan butuh waktu untuk wake up (30-60 detik)
- Ini normal untuk free tier

### Deployment Gagal
**Solusi**:
- Check logs di Render dashboard
- Pastikan `Root Directory` benar (jika file di folder `codingan`)
- Pastikan `Build Command` dan `Start Command` benar

---

## 📱 Test dari Perangkat Lain

Setelah deploy, test dari:
- ✅ **Smartphone**: Buka browser, ketik URL
- ✅ **Laptop lain**: Buka browser, ketik URL
- ✅ **Tablet**: Buka browser, ketik URL
- ✅ **Perangkat apapun**: Asal ada browser dan internet!

---

## 💡 Tips

1. **Custom Domain** (Opsional):
   - Bisa setup custom domain di Render Settings
   - Point domain ke aplikasi
   - SSL otomatis

2. **Monitoring**:
   - Check logs di Render dashboard
   - Monitor error rates
   - Monitor response time

3. **Update Aplikasi**:
   - Edit file di GitHub
   - Commit perubahan
   - Render akan auto-deploy ulang

---

## 🎉 Selesai!

Setelah deploy berhasil, website Anda bisa diakses dari:
- ✅ Smartphone (Android/iOS)
- ✅ Laptop/PC
- ✅ Tablet
- ✅ Perangkat apapun dengan browser!

**URL Website**: `https://your-app.onrender.com`

**Share URL ini ke semua orang untuk mengakses sistem prediksi retensi pelanggan!**

---

## 📞 Butuh Bantuan?

1. Check logs di Render dashboard
2. Test aplikasi lokal dulu (`python app.py`)
3. Check dokumentasi Render: https://render.com/docs

---

**Selamat deploy! 🚀 Website Anda sudah bisa diakses dari perangkat manapun!**

