import random
from faker import Faker

fake = Faker('id_ID')  # Lokal Indonesia
num_records = 500000
file_name = 'barang_data_500k.sql'

# Kategori barang
categories = [
    'Elektronik', 'ATK', 'Perabotan', 'Pakaian', 'Makanan',
    'Minuman', 'Kesehatan', 'Olahraga', 'Otomotif',
    'Peralatan Rumah', 'Aksesoris', 'Komputer',
    'Handphone', 'Furniture', 'Industri'
]

with open(file_name, 'w', encoding='utf-8') as f:
    # ================= DDL =================
    f.write("CREATE DATABASE IF NOT EXISTS gudang_db;\n")
    f.write("USE gudang_db;\n")
    f.write("""
CREATE TABLE IF NOT EXISTS barang (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kode_barang VARCHAR(30) UNIQUE NOT NULL,
    nama_barang VARCHAR(150) NOT NULL,
    kategori VARCHAR(50),
    stok INT DEFAULT 0,
    harga DECIMAL(12,2) DEFAULT 0.00
);
\n""")

    # ================= DML =================
    f.write("INSERT INTO barang (kode_barang, nama_barang, kategori, stok, harga) VALUES\n")

    for i in range(1, num_records + 1):
        kode_barang = f"BRG-{i:07d}"

        nama_barang = fake.word().capitalize() + " " + fake.word().capitalize()
        nama_barang = nama_barang.replace("'", "''")

        kategori = random.choice(categories)
        stok = random.randint(0, 1000)
        harga = round(random.uniform(1000, 5000000), 2)

        line = f"('{kode_barang}', '{nama_barang}', '{kategori}', {stok}, {harga})"

        if i < num_records:
            line += ",\n"
        else:
            line += ";\n"

        f.write(line)

print(f"File '{file_name}' dengan {num_records} data barang berhasil dibuat.")
