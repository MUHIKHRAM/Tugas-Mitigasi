# todo_app.py
# Proyek Aplikasi To-Do List Sederhana di Terminal

def tampilkan_menu():
    """Menampilkan menu utama aplikasi."""
    print("\n--- APLIKASI TO-DO LIST ---")
    print("1. Tampilkan Semua Tugas")
    print("2. Tambah Tugas Baru")
    print("3. Hapus Tugas (berdasarkan nomor)")
    print("4. Keluar")
    print("---------------------------")

def tampilkan_tugas(daftar_tugas):
    """Menampilkan semua tugas yang ada dalam daftar."""
    print("\n--- Daftar Tugas Anda ---")
    if not daftar_tugas:
        print("Anda belum memiliki tugas.")
    else:
        # Menampilkan tugas beserta nomornya (dimulai dari 1)
        for i, tugas in enumerate(daftar_tugas, start=1):
            print(f"{i}. {tugas}")
    print("-------------------------")

def tambah_tugas(daftar_tugas):
    """Menambahkan tugas baru ke dalam daftar."""
    tugas_baru = input("Masukkan tugas baru: ")
    if tugas_baru:
        daftar_tugas.append(tugas_baru)
        print(f"Tugas '{tugas_baru}' berhasil ditambahkan.")
    else:
        print("Nama tugas tidak boleh kosong.")

def hapus_tugas(daftar_tugas):
    """Menghapus tugas dari daftar berdasarkan nomor."""
    tampilkan_tugas(daftar_tugas)
    if not daftar_tugas:
        return  # Kembali jika tidak ada tugas untuk dihapus

    try:
        nomor_tugas = int(input("Masukkan nomor tugas yang ingin dihapus: "))
        
        # Mengonversi nomor (mulai dari 1) ke indeks list (mulai dari 0)
        indeks = nomor_tugas - 1
        
        # Memeriksa apakah nomor valid
        if 0 <= indeks < len(daftar_tugas):
            tugas_yang_dihapus = daftar_tugas.pop(indeks)
            print(f"Tugas '{tugas_yang_dihapus}' (nomor {nomor_tugas}) telah dihapus.")
        else:
            print("Nomor tugas tidak valid.")
    except ValueError:
        print("Input tidak valid. Harap masukkan angka.")

def main():
    """Fungsi utama untuk menjalankan aplikasi."""
    daftar_tugas = []  # List untuk menyimpan semua tugas

    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan Anda (1-4): ")

        if pilihan == '1':
            tampilkan_tugas(daftar_tugas)
        elif pilihan == '2':
            tambah_tugas(daftar_tugas)
        elif pilihan == '3':
            hapus_tugas(daftar_tugas)
        elif pilihan == '4':
            print("Terima kasih telah menggunakan aplikasi. Sampai jumpa!")
            break  # Keluar dari loop while
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()