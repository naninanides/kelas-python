import os
import shutil
import time
from datetime import datetime

def create_folder(directory):
    """Membuat folder jika belum ada"""
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Folder baru dibuat: {directory}")

def get_extension(filename):
    """Mendapatkan ekstensi file"""
    return os.path.splitext(filename)[1].lower()

def categorize_file(file_path):
    """Menentukan kategori file berdasarkan ekstensi"""
    extension = get_extension(file_path)
    
    # Kategori umum
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.svg', '.webp']
    document_extensions = ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx']
    video_extensions = ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm']
    audio_extensions = ['.mp3', '.wav', '.ogg', '.flac', '.aac', '.wma']
    archive_extensions = ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2']
    code_extensions = ['.py', '.java', '.js', '.html', '.css', '.php', '.c', '.cpp', '.h', '.cs', '.rb', '.go', '.ts']
    
    if extension in image_extensions:
        return "Images"
    elif extension in document_extensions:
        return "Documents"
    elif extension in video_extensions:
        return "Videos"
    elif extension in audio_extensions:
        return "Audio"
    elif extension in archive_extensions:
        return "Archives"
    elif extension in code_extensions:
        return "Code"
    else:
        return "Others"

def organize_files(source_dir, destination_dir=None, by_date=False):
    """Mengorganisir file dari direktori sumber ke direktori tujuan"""
    if destination_dir is None:
        destination_dir = source_dir
    
    # Membuat direktori kategori
    categories = ["Images", "Documents", "Videos", "Audio", "Archives", "Code", "Others"]
    for category in categories:
        create_folder(os.path.join(destination_dir, category))
    
    # Jika by_date True, buat folder berdasarkan tanggal
    if by_date:
        today = datetime.now().strftime("%Y-%m-%d")
        for category in categories:
            create_folder(os.path.join(destination_dir, category, today))
    
    # Mendapatkan semua file di direktori sumber
    files = [f for f in os.listdir(source_dir) if os.path.isfile(os.path.join(source_dir, f))]
    
    # Hitung total file
    total_files = len(files)
    print(f"Total file yang ditemukan: {total_files}")
    
    # Mengorganisir file
    moved_files = 0
    for file in files:
        source_path = os.path.join(source_dir, file)
        
        # Pastikan ini adalah file, bukan folder
        if os.path.isfile(source_path):
            # Tentukan kategori
            category = categorize_file(source_path)
            
            # Tentukan jalur tujuan
            if by_date:
                dest_folder = os.path.join(destination_dir, category, today)
            else:
                dest_folder = os.path.join(destination_dir, category)
            
            dest_path = os.path.join(dest_folder, file)
            
            # Cek apakah file sudah ada di tujuan
            if os.path.exists(dest_path):
                # Tambahkan timestamp ke nama file untuk menghindari duplikat
                name, ext = os.path.splitext(file)
                timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
                new_name = f"{name}_{timestamp}{ext}"
                dest_path = os.path.join(dest_folder, new_name)
            
            try:
                # Pindahkan file
                shutil.move(source_path, dest_path)
                moved_files += 1
                print(f"Memindahkan: {file} -> {dest_path}")
            except Exception as e:
                print(f"Error memindahkan {file}: {str(e)}")
    
    print(f"\nSelesai! {moved_files} dari {total_files} file berhasil dipindahkan.")

def main():
    print("=" * 50)
    print("  PROGRAM PENGORGANISIR FILE DAN FOLDER WINDOWS")
    print("=" * 50)
    
    while True:
        print("\nSilakan pilih opsi:")
        print("1. Organisir file dari direktori tertentu ke direktori tersebut")
        print("2. Organisir file dari direktori tertentu ke direktori lain")
        print("3. Organisir file dan kelompokkan berdasarkan tanggal")
        print("4. Keluar")
        
        choice = input("\nPilihan Anda (1-4): ")
        
        if choice == "1":
            source_dir = input("\nMasukkan jalur direktori yang ingin diorganisir: ")
            if os.path.exists(source_dir):
                organize_files(source_dir)
            else:
                print("Direktori tidak ditemukan!")
        
        elif choice == "2":
            source_dir = input("\nMasukkan jalur direktori sumber: ")
            destination_dir = input("Masukkan jalur direktori tujuan: ")
            
            if os.path.exists(source_dir):
                if not os.path.exists(destination_dir):
                    create_folder(destination_dir)
                organize_files(source_dir, destination_dir)
            else:
                print("Direktori sumber tidak ditemukan!")
        
        elif choice == "3":
            source_dir = input("\nMasukkan jalur direktori sumber: ")
            destination_dir = input("Masukkan jalur direktori tujuan (kosongkan untuk menggunakan direktori sumber): ")
            
            if os.path.exists(source_dir):
                if destination_dir and not os.path.exists(destination_dir):
                    create_folder(destination_dir)
                if not destination_dir:
                    destination_dir = source_dir
                organize_files(source_dir, destination_dir, by_date=True)
            else:
                print("Direktori sumber tidak ditemukan!")
        
        elif choice == "4":
            print("\nTerima kasih telah menggunakan program pengorganisir file!")
            break
        
        else:
            print("\nPilihan tidak valid! Silakan pilih 1-4.")

if __name__ == "__main__":
    main()