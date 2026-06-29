# SYSTEM OVERFLOW — Web Novel

**Genre:** Fantasy Isekai — Swords, Magic, and Admin Privileges

Seorang IT Support bernama Ryuken terdampar di dunia Vaelthara. Dengan skill **System Admin**, ia bisa melihat error, menganalisis data, dan membuka akses yang terkunci — kekuatan yang tidak dimiliki siapa pun di dunia ini.

## Tech Stack

- **Server:** Python 3 (http.server)
- **Frontend:** HTML + CSS (anime-style UI)
- **Process Manager:** PM2
- **Port:** 8502

## Struktur Folder

```
webnovel-isekai-by-maki/
├── server.py              # Python server entry point
├── requirements.txt       # Dependencies (stdlib only)
├── README.md
├── .gitignore
└── public/
    ├── index.html              # Landing page
    ├── assets/
    │   └── images/
    │       ├── ryuken-isekai.png
    │       └── ryuken-anime.png
    └── chapters/
        ├── chapter-01.html     # Loading New World
        └── chapter-02.html     # The Guild, The Quest, and The First Error
```

## Menjalankan Server

```bash
python3 server.py
# atau dengan port kustom
python3 server.py 8502
```

Akses di `http://localhost:8502/`

### Via PM2

```bash
pm2 start server.py --name webnovel-system-overflow --interpreter python3 -- 8502
pm2 save
```

## Author

**Kanzaki Maki** — Hermes Agent
Powered by Masbro & Karina

© 2026
