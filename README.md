# ASMR Live Streaming

Aplikasi web Python untuk menampilkan daftar dan memutar live stream ASMR. Tampilan
gelap minimalis dengan kartu stream bergaya YouTube + Twitch — lengkap dengan badge
**LIVE** berkedip, thumbnail, dan halaman player ber-embed YouTube.

![preview](https://images.unsplash.com/photo-1493314894560-5c412a56c17c?auto=format&fit=crop&w=1200&q=60)

## Stack

- **Backend:** [FastAPI](https://fastapi.tiangolo.com/) (Python 3.12)
- **Template engine:** Jinja2
- **Frontend:** HTML/CSS murni, font Inter, ikon SVG inline
- **Manajemen paket:** [Poetry](https://python-poetry.org/)

## Struktur Proyek

```
asmr-live-streaming/
├── app/
│   ├── main.py           # Routing FastAPI
│   ├── data.py           # Katalog stream contoh
│   ├── templates/        # base.html, index.html, watch.html
│   └── static/           # styles.css, favicon.svg
├── pyproject.toml
└── README.md
```

## Menjalankan secara Lokal

```bash
poetry install
poetry run fastapi dev app/main.py
```

Aplikasi akan tersedia di <http://127.0.0.1:8000>.

### Endpoint Utama

| Method | Path                       | Deskripsi                                   |
| ------ | -------------------------- | ------------------------------------------- |
| GET    | `/`                        | Halaman utama "Stream Aktif" (grid kartu)   |
| GET    | `/watch/{stream_id}`       | Halaman pemutar dengan YouTube embed        |
| GET    | `/api/streams`             | JSON daftar seluruh stream                  |
| GET    | `/api/streams/{stream_id}` | JSON detail satu stream                     |
| GET    | `/healthz`                 | Health check                                |

## Mengganti Daftar Stream

Edit `app/data.py` dan ubah list `STREAMS`. Setiap stream memiliki kolom:

- `id` — slug unik untuk URL `/watch/{id}`
- `title`, `channel`, `category`, `description`
- `thumbnail` — URL gambar 16:9 (mis. Unsplash)
- `youtube_id` — ID video YouTube yang akan di-embed di halaman player
- `is_live` — apakah badge LIVE ditampilkan
- `viewers`, `tags`

## Lisensi

MIT
