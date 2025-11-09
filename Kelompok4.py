# todo_app_oop.py
# Proyek Aplikasi To-Do List Sederhana di Terminal
# Versi yang lebih terstruktur menggunakan Class (OOP)

import os

def bersihkan_layar():
    """Membersihkan layar terminal."""
    # 'nt' adalah untuk Windows, 'posix' (lainnya) untuk macOS/Linux
    os.system('cls' if os.name == 'nt' else 'clear')

class TodoApp:
    """
    Class untuk merepresentasikan aplikasi To-Do List.
    Ini membungkus semua logika dan data (daftar_tugas) di satu tempat.
    """
    
    def __init__(self):
        """Constructor untuk inisialisasi aplikasi."""
        self.daftar_tugas = []  # Data (state) sekarang menjadi milik instance class

    def tampilkan_menu(self):
        """Menampilkan menu utama aplikasi."""
        print("\n--- APLIKASI TO-DO LIST (OOP) ---")
        print("1. Tampilkan Semua Tugas")
        print("2. Tambah Tugas Baru")
        print("3. Hapus Tugas (berdasarkan nomor)")
        print("4. Keluar")
        print("---------------------------------")

    def tampilkan_tugas(self):
        """Menampilkan semua tugas yang ada dalam daftar."""
        print("\n--- Daftar Tugas Anda ---")
        if not self.daftar_tugas:
            print("Anda belum memiliki tugas.")
        else:
            # Menampilkan tugas beserta nomornya (dimulai dari 1)
            for i, tugas in enumerate(self.daftar_tugas, start=1):
                print(f"{i}. {tugas}")
        print("-------------------------")

    def tambah_tugas(self):
        """Menambahkan tugas baru ke dalam daftar."""
        tugas_baru = input("Masukkan tugas baru: ")
        if tugas_baru:
            self.daftar_tugas.append(tugas_baru)
            print(f"Tugas '{tugas_baru}' berhasil ditambahkan.")
        else:
            print("Nama tugas tidak boleh kosong.")

    def hapus_tugas(self):
        """Menghapus tugas dari daftar berdasarkan nomor."""
        self.tampilkan_tugas()  # Tampilkan tugas dulu agar user tahu nomornya
        
        if not self.daftar_tugas:
            return  # Kembali jika tidak ada tugas untuk dihapus

        try:
            nomor_tugas = int(input("Masukkan nomor tugas yang ingin dihapus: "))
            
            # Mengonversi nomor (mulai dari 1) ke indeks list (mulai dari 0)
            indeks = nomor_tugas - 1
            
            # Memeriksa apakah nomor valid
            if 0 <= indeks < len(self.daftar_tugas):
                tugas_yang_dihapus = self.daftar_tugas.pop(indeks)
                print(f"Tugas '{tugas_yang_dihapus}' (nomor {nomor_tugas}) telah dihapus.")
            else:
                print("Nomor tugas tidak valid.")
        except ValueError:
            print("Input tidak valid. Harap masukkan angka.")

    def jeda_layar(self):
        """Memberi jeda agar pengguna bisa membaca output sebelum layar dibersihkan."""
        input("\nTekan Enter untuk kembali ke menu...")

    def run(self):
        """Fungsi utama untuk menjalankan loop aplikasi."""
        while True:
            bersihkan_layar()
            self.tampilkan_menu()
            pilihan = input("Masukkan pilihan Anda (1-4): ")

            if pilihan == '1':
                bersihkan_layar()
                self.tampilkan_tugas()
                self.jeda_layar()
            elif pilihan == '2':
                bersihkan_layar()
                self.tambah_tugas()
                self.jeda_layar()
            elif pilihan == '3':
                bersihkan_layar()
                self.hapus_tugas()
                self.jeda_layar()
            elif pilihan == '4':
                print("Terima kasih telah menggunakan aplikasi. Sampai jumpa!")
                break  # Keluar dari loop while
            else:
                print("Pilihan tidak valid. Silakan coba lagi.")
                self.jeda_layar()

def main():
    """Fungsi utama untuk menginisialisasi dan menjalankan aplikasi."""
    app = TodoApp()  # 1. Buat instance dari aplikasi
    app.run()        # 2. Jalankan aplikasi

if __name__ == "__main__":
    main()