import os
import subprocess
import glob
from pathlib import Path

def find_mp3_files(directory):
    """
    Belirtilen klasördeki tüm MP3 dosyalarını bulur
    """
    mp3_files = []
    
    if not os.path.exists(directory):
        print(f"Hata: '{directory}' klasörü bulunamadı!")
        return mp3_files
    
    pattern = os.path.join(directory, "**", "*.mp3")
    mp3_files = glob.glob(pattern, recursive=True)
    
    print(f"{len(mp3_files)} adet MP3 dosyası bulundu.")
    return mp3_files

def convert_mp3(input_file, output_directory=None):
    """
    MP3 dosyasını 192 kbps ve 44100 Hz'e dönüştürür
    """
    return convert_mp3_with_settings(input_file, '192k', '44100', output_directory)

def convert_mp3_with_settings(input_file, bitrate='192k', sample_rate='44100', output_directory=None):
    """
    MP3 dosyasını belirtilen ayarlarla dönüştürür
    """
    if output_directory is None:
        output_file = input_file
        temp_file = input_file + ".temp.mp3"
        use_temp = True
    else:
        filename = os.path.basename(input_file)
        output_file = os.path.join(output_directory, filename)
        temp_file = output_file
        use_temp = False
    
    try:
        cmd = [
            'ffmpeg',
            '-i', input_file,
            '-b:a', bitrate,     # Bitrate
            '-ar', sample_rate,  # Sample rate
            '-y',                # Dosya varsa üzerine yaz
            temp_file
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            if use_temp:
                os.replace(temp_file, input_file)
                print(f"✓ Dönüştürüldü: {os.path.basename(input_file)} ({bitrate}bps, {sample_rate}Hz) - Aynı klasör")
            else:
                print(f"✓ Dönüştürüldü: {os.path.basename(input_file)} ({bitrate}bps, {sample_rate}Hz) - {output_directory}")
            return True
        else:
            print(f"✗ Hata: {os.path.basename(input_file)} - {result.stderr}")
            if os.path.exists(temp_file) and use_temp:
                os.remove(temp_file)
            return False
            
    except FileNotFoundError:
        print("Hata: FFmpeg bulunamadı! FFmpeg'in yüklü ve PATH'te olduğundan emin olun.")
        return False
    except Exception as e:
        print(f"Beklenmeyen hata: {str(e)}")
        return False

def get_audio_info(file_path):
    """
    MP3 dosyasının mevcut ses bilgilerini alır
    """
    try:
        cmd = [
            'ffprobe',
            '-v', 'quiet',
            '-print_format', 'json',
            '-show_streams',
            file_path
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            import json
            data = json.loads(result.stdout)
            
            for stream in data.get('streams', []):
                if stream.get('codec_type') == 'audio':
                    bitrate = stream.get('bit_rate', 'Bilinmiyor')
                    sample_rate = stream.get('sample_rate', 'Bilinmiyor')
                    return bitrate, sample_rate
        
        return 'Bilinmiyor', 'Bilinmiyor'
        
    except Exception:
        return 'Bilinmiyor', 'Bilinmiyor'

def show_menu():
    """
    Ana menüyü gösterir
    """
    print("\n" + "=" * 50)
    print("           MP3 Dönüştürücü")
    print("=" * 50)
    print("1. Hızlı Dönüştürme (192 kbps, 44100 Hz)")
    print("2. Özel Ayarlarla Dönüştürme")
    print("3. Dosya Bilgilerini Görüntüle")
    print("4. Çıkış")
    print("=" * 50)

def get_bitrate_choice():
    """
    Kullanıcıdan bitrate seçimi alır
    """
    bitrates = {
        '1': '64k',
        '2': '96k', 
        '3': '128k',
        '4': '160k',
        '5': '192k',
        '6': '256k',
        '7': '320k'
    }
    
    print("\nBitrate (kbps) Seçin:")
    print("-" * 25)
    print("1. 64 kbps")
    print("2. 96 kbps")
    print("3. 128 kbps")
    print("4. 160 kbps")
    print("5. 192 kbps (Önerilen)")
    print("6. 256 kbps")
    print("7. 320 kbps")
    
    while True:
        choice = input("Seçiminiz (1-7): ").strip()
        if choice in bitrates:
            return bitrates[choice]
        print("Geçersiz seçim! Lütfen 1-7 arası bir sayı girin.")

def get_samplerate_choice():
    """
    Kullanıcıdan sample rate seçimi alır
    """
    samplerates = {
        '1': '22050',
        '2': '44100',
        '3': '48000'
    }
    
    print("\nSample Rate (Hz) Seçin:")
    print("-" * 25)
    print("1. 22050 Hz")
    print("2. 44100 Hz (Önerilen)")
    print("3. 48000 Hz")
    
    while True:
        choice = input("Seçiminiz (1-3): ").strip()
        if choice in samplerates:
            return samplerates[choice]
        print("Geçersiz seçim! Lütfen 1-3 arası bir sayı girin.")

def get_directory():
    """
    Kullanıcıdan klasör yolu alır
    """
    while True:
        directory = input("\nMP3 dosyalarının bulunduğu klasör yolunu girin: ").strip()
        
        if directory == "":
            print("Lütfen geçerli bir klasör yolu girin!")
            continue
            
        directory = directory.strip('"\'')
        
        if os.path.exists(directory):
            return directory
        else:
            print(f"Hata: '{directory}' klasörü bulunamadı!")

def get_output_directory():
    """
    Kullanıcıdan çıktı klasörü yolu alır
    """
    while True:
        print("\nDönüştürülen dosyalar nereye kaydedilsin?")
        print("1. Aynı klasöre (orijinal dosyaların üzerine yaz)")
        print("2. Farklı bir klasöre")
        
        choice = input("Seçiminiz (1-2): ").strip()
        
        if choice == '1':
            return None  # Aynı klasör
        elif choice == '2':
            while True:
                output_dir = input("Çıktı klasörü yolunu girin: ").strip()
                
                if output_dir == "":
                    print("Lütfen geçerli bir klasör yolu girin!")
                    continue
                    
                output_dir = output_dir.strip('"\'')
                
                try:
                    os.makedirs(output_dir, exist_ok=True)
                    return output_dir
                except Exception as e:
                    print(f"Hata: Klasör oluşturulamadı - {str(e)}")
        else:
            print("Geçersiz seçim! Lütfen 1 veya 2 girin.")

def show_file_info(directory):
    """
    Klasördeki MP3 dosyalarının bilgilerini gösterir
    """
    mp3_files = find_mp3_files(directory)
    
    if not mp3_files:
        print("Bu klasörde MP3 dosyası bulunamadı!")
        return
    
    print(f"\n{len(mp3_files)} adet MP3 dosyası bulundu:")
    print("-" * 80)
    print(f"{'Dosya Adı':<40} {'Bitrate':<15} {'Sample Rate':<15}")
    print("-" * 80)
    
    for mp3_file in mp3_files:
        bitrate, sample_rate = get_audio_info(mp3_file)
        filename = os.path.basename(mp3_file)
        if len(filename) > 37:
            filename = filename[:34] + "..."
        print(f"{filename:<40} {bitrate:<15} {sample_rate:<15}")
    
    print("-" * 80)

def process_files(directory, bitrate='192k', sample_rate='44100', output_directory=None):
    """
    Dosyaları belirtilen ayarlarla dönüştürür
    """
    mp3_files = find_mp3_files(directory)
    
    if not mp3_files:
        print("Bu klasörde MP3 dosyası bulunamadı!")
        return
    
    print(f"\n{len(mp3_files)} adet MP3 dosyası bulundu.")
    print(f"Bu dosyalar {bitrate}bps ve {sample_rate} Hz'e dönüştürülecek.")
    
    if output_directory:
        print(f"Çıktı klasörü: {output_directory}")
    else:
        print("Orijinal dosyaların üzerine yazılacak.")
    
    choice = input("Devam etmek istiyor musunuz? (e/h): ").lower().strip()
    
    if choice not in ['e', 'evet', 'y', 'yes']:
        print("İşlem iptal edildi.")
        return
    
    print("\nDönüştürme başlıyor...")
    print("-" * 40)
    
    success_count = 0
    total_count = len(mp3_files)
    
    for i, mp3_file in enumerate(mp3_files, 1):
        print(f"[{i}/{total_count}] İşleniyor: {os.path.basename(mp3_file)}")
        
        current_bitrate, current_sample_rate = get_audio_info(mp3_file)
        print(f"  Mevcut: {current_bitrate} bps, {current_sample_rate} Hz")
        
        if convert_mp3_with_settings(mp3_file, bitrate, sample_rate, output_directory):
            success_count += 1
        
        print()
    
    print("=" * 40)
    print(f"İşlem tamamlandı!")
    print(f"Başarılı: {success_count}/{total_count}")
    
    if success_count < total_count:
        print(f"Başarısız: {total_count - success_count}")

def main():
    """
    Ana program
    """
    while True:
        show_menu()
        choice = input("Seçiminizi yapın (1-4): ").strip()
        
        if choice == '1':
            directory = get_directory()
            output_directory = get_output_directory()
            process_files(directory, '192k', '44100', output_directory)
            
        elif choice == '2':
            directory = get_directory()
            output_directory = get_output_directory()
            bitrate = get_bitrate_choice()
            sample_rate = get_samplerate_choice()
            process_files(directory, bitrate, sample_rate, output_directory)
            
        elif choice == '3':
            directory = get_directory()
            show_file_info(directory)
            
        elif choice == '4':
            print("\nProgram sonlandırılıyor...")
            break
            
        else:
            print("\nGeçersiz seçim! Lütfen 1-4 arası bir sayı girin.")
        
        if choice in ['1', '2', '3']:
            input("\nDevam etmek için Enter tuşuna basın...")

if __name__ == "__main__":
    main()