import csv
import random
import string

# Konfigurasi Jumlah Baris
JUMLAH_BARIS = 10000

# Data Sample Indonesia
nama_depan = ["Budi", "Siti", "Agus", "Dewi", "Eko", "Rina", "Joko", "Putri", "Andi", "Ratna", "Hendra", "Sri", "Dedi", "Nita", "Bambang", "Lia", "Rudi", "Yuli", "Fajar", "Indah", "Rizky", "Nur", "Ahmad", "Dian"]
nama_belakang = ["Santoso", "Aminah", "Pratama", "Lestari", "Kurniawan", "Wati", "Widodo", "Indah", "Saputra", "Sari", "Gunawan", "Wahyuni", "Mulyadi", "Kusuma", "Pamungkas", "Amalia", "Hartono", "Astuti", "Nugroho", "Permata", "Fauzi", "Hidayat", "Setiawan", "Utami"]
departemen = ["Penjualan", "IT", "HRD", "Pemasaran", "Keuangan", "Operasional", "Logistik", "Gudang", "Teknik", "Admin"]
kota = ["Jakarta", "Surabaya", "Bandung", "Medan", "Semarang", "Yogyakarta", "Makassar", "Palembang", "Denpasar", "Balikpapan", "Malang", "Solo", "Bogor", "Bekasi"]

def generate_code(length=6):
    """Membuat kode acak alfanumerik"""
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

print(f"Sedang membuat {JUMLAH_BARIS} data karyawan Indonesia...")

with open('data_indonesia_10000.csv', 'w', newline='') as file:
    writer = csv.writer(file, delimiter=';') 
    
    # Header (opsional, jika tidak butuh header bisa dihapus baris ini)
    # writer.writerow(["Email", "ID", "Code", "Username", "FirstName", "LastName", "Dept", "City"])

    for i in range(JUMLAH_BARIS):
        fname = random.choice(nama_depan)
        lname = random.choice(nama_belakang)
        dept = random.choice(departemen)
        city = random.choice(kota)
        
        emp_id = 9012 + i
        # Email menggunakan nama depan + angka index agar unik
        email = f"{fname.lower()}{i}@contoh.com"
        auth_code = generate_code()
        
        # Username: Huruf depan nama + Huruf depan marga + ID
        username = f"{fname[0].lower()}{lname[0].lower()}{emp_id}"
        
        # Menulis baris: Email;ID;Code;Username;FirstName;LastName;Dept;City
        writer.writerow([email, emp_id, auth_code, username, fname, lname, dept, city])

print("Selesai! File 'data_indonesia_10000.csv' siap digunakan.")
