# fileOrganizer

Rapikan file dalam sebuah folder berdasarkan ekstensi secara otomatis.

## Fitur

- Klasifikasi file ke folder kategori (images, videos, audio, docs, archives, code, others).
- Aman untuk nama file yang bentrok (akan ditambah suffix seperti "file (1).ext").
- Mode simulasi (dry-run) untuk melihat perubahan tanpa memindahkan file.

## Requirements

- Python 3.9+ (direkomendasikan 3.10+)

## Cara Pakai

Jalankan pada folder target:

```bash
python organizer.py ~/Downloads
```

Mode simulasi (tidak memindahkan file):

```bash
python organizer.py ~/Downloads --dry-run
```

Jika tidak memberikan argumen, default akan menggunakan folder saat ini:

```bash
python organizer.py
```

## Kategori Ekstensi (default)

- images: .jpg, .jpeg, .png, .gif, .webp, .svg
- videos: .mp4, .mkv, .mov, .avi, .webm
- audio: .mp3, .wav, .flac, .ogg, .m4a
- docs: .pdf, .doc, .docx, .ppt, .pptx, .xls, .xlsx, .txt, .md
- archives: .zip, .rar, .7z, .tar, .gz, .xz
- code: .py, .js, .ts, .html, .css, .json, .yaml, .yml, .sh
- others: selain yang di atas

Kamu bisa menyesuaikan daftar ekstensi di `CATEGORIES` pada `organizer.py`.

## Catatan

- Folder yang sudah ada tidak akan diutak-atik selain menjadi target kategori.
- File hidden (nama diawali ".") akan di-skip.

## Lisensi

MIT License. Lihat file `LICENSE`.
