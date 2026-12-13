CREATE DATABASE IF NOT EXISTS portal_berita_db;
USE portal_berita_db;

CREATE TABLE IF NOT EXISTS berita (
    id INT AUTO_INCREMENT PRIMARY KEY,
    judul VARCHAR(200) NOT NULL,
    kategori VARCHAR(50) NOT NULL,
    penulis VARCHAR(100) NOT NULL,
    gambar_url TEXT,
    isi TEXT NOT NULL,
    views INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO berita (judul, kategori, penulis, gambar_url, isi, views) VALUES
(
    'Arsitektur High Availability Menggunakan Azure Load Balancer dan Multi-VM',
    'Cloud Computing',
    'Tim Cloud Computing',
    'https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=1000&q=80',
    'Penerapan Load Balancer pada infrastruktur cloud memungkinkan distribusi lalu lintas jaringan secara merata ke beberapa Virtual Machine di dalam Backend Pool. Dengan adanya Health Probe yang memantau kondisi port HTTP 80 secara berkala, aplikasi tetap dapat melayani pengguna meskipun salah satu server mengalami gangguan.',
    42
),
(
    'Pemisahan Web Server dan Database Server untuk Keamanan Infrastruktur',
    'Teknologi',
    'Admin Infrastruktur',
    'https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=1000&q=80',
    'Dalam praktik komputasi awan modern, server aplikasi web dipisahkan dari server basis data. Database Server ditempatkan di dalam Virtual Network privat tanpa mengekspos port 3306 ke internet publik, sehingga hanya bisa diakses oleh Web Server yang berada dalam satu subnet internal.',
    28
),
(
    'Mahasiswa Sistem Informasi Sukses Uji Coba Deployment Multi-Tier di Azure',
    'Kampus',
    'Redaksi Kampus',
    'https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?auto=format&fit=crop&w=1000&q=80',
    'Praktikum mata kuliah Cloud Computing melatih mahasiswa merancang arsitektur jaringan virtual, mengatur Network Security Group, hingga melakukan pengujian failover secara langsung menggunakan layanan cloud publik.',
    19
),
(
    'Tren Adopsi Cloud Hybrid dan Efisiensi Biaya Operasional Server 2026',
    'Bisnis',
    'Analis Teknologi',
    'https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1000&q=80',
    'Perusahaan digital kini semakin mengandalkan skema auto-scaling dan load balancing untuk menjaga performa aplikasi saat terjadi lonjakan trafik pengguna tanpa harus membayar kapasitas server yang menganggur.',
    15
);

CREATE USER IF NOT EXISTS 'clouduser'@'%' IDENTIFIED BY 'PasswordKuat123!';
GRANT ALL PRIVILEGES ON portal_berita_db.* TO 'clouduser'@'%';
FLUSH PRIVILEGES;
