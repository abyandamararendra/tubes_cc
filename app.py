import os
import socket
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Konfigurasi koneksi ke VM Database Server (Ganti DB_HOST dengan Private IP VM DB)
DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "10.0.0.4"),
    "user": os.environ.get("DB_USER", "clouduser"),
    "password": os.environ.get("DB_PASS", "PasswordKuat123!"),
    "database": os.environ.get("DB_NAME", "portal_berita_db"),
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

def get_server_info():
    hostname = socket.gethostname()
    try:
        local_ip = socket.gethostbyname(hostname)
    except Exception:
        local_ip = "127.0.0.1"
    badge_class = "vm1" if "1" in hostname else ("vm2" if "2" in hostname else "other")
    return {"hostname": hostname, "local_ip": local_ip, "badge_class": badge_class}

@app.route("/")
def index():
    server = get_server_info()
    kategori_filter = request.args.get("kategori", "")
    keyword = request.args.get("q", "").strip()
    articles = []
    db_status = "Terhubung"

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM berita WHERE 1=1"
        params = []

        if kategori_filter:
            query += " AND kategori = %s"
            params.append(kategori_filter)
        if keyword:
            query += " AND (judul LIKE %s OR isi LIKE %s)"
            params.extend([f"%{keyword}%", f"%{keyword}%"])

        query += " ORDER BY created_at DESC"
        cursor.execute(query, params)
        articles = cursor.fetchall()
        cursor.close()
        conn.close()
    except Exception as e:
        db_status = f"Gagal Koneksi ({e})"

    headline = articles[0] if articles else None
    other_articles = articles[1:] if len(articles) > 1 else []

    return render_template(
        "index.html",
        server=server,
        db_host=DB_CONFIG["host"],
        db_status=db_status,
        headline=headline,
        articles=other_articles,
        all_count=len(articles),
        kategori_filter=kategori_filter,
        keyword=keyword,
    )

@app.route("/artikel/<int:article_id>")
def detail(article_id):
    server = get_server_info()
    article = None
    db_status = "Terhubung"
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("UPDATE berita SET views = views + 1 WHERE id = %s", (article_id,))
        conn.commit()
        cursor.execute("SELECT * FROM berita WHERE id = %s", (article_id,))
        article = cursor.fetchone()
        cursor.close()
        conn.close()
    except Exception as e:
        db_status = f"Gagal Koneksi ({e})"

    return render_template(
        "detail.html",
        server=server,
        db_host=DB_CONFIG["host"],
        db_status=db_status,
        article=article,
    )

@app.route("/tambah", methods=["GET", "POST"])
def tambah():
    server = get_server_info()
    if request.method == "POST":
        judul = request.form.get("judul")
        kategori = request.form.get("kategori")
        penulis = request.form.get("penulis")
        gambar_url = request.form.get("gambar_url") or "https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=900&q=80"
        isi = request.form.get("isi")

        if judul and isi:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO berita (judul, kategori, penulis, gambar_url, isi) VALUES (%s, %s, %s, %s, %s)",
                (judul, kategori, penulis, gambar_url, isi),
            )
            conn.commit()
            cursor.close()
            conn.close()
        return redirect(url_for("index"))

    return render_template(
        "tambah.html",
        server=server,
        db_host=DB_CONFIG["host"],
    )

@app.route("/hapus/<int:article_id>")
def hapus(article_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM berita WHERE id = %s", (article_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
