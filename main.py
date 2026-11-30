
i̇thalat tkinter olarak tk
dan tkinter i̇thalat filedialog, mesaj kutusu
i̇thalat kapa
i̇thalat os
i̇thalat alt süreç

sınıf NixOSBackupApp:
    def __init__(benlik, kök):
        öz.kök = kök
        öz.kök.başlık("NixOS Çevrimdaşı Uygulama Yedekleme ve Geri Yükselme")
        öz.kök.geometri("450x250")

        # Başlık Etiketi
        öz.etiket = tk.Etiket(kök, metin="NixOS Yapılandırma ve Paket Yedekleyici", yazı tipi=("Arial", 12, "bold"))
        öz.etiket.paketlemek(pady=15)

        # Yedekleme Butonu
        öz.btn_backup = tk.Düğme(kök, metin="Sistemi Yedekle (Yedekleme)", genişlik=30, yükseklik=2, komut=kendi.backup_nixos)
        öz.btn_backup.paketlemek(pady=10)

        # Geri Yükselme Butonu
        öz.btn_restore = tk.Düğme(kök, metin="Yedekten Geri Yükle (Restore)", genişlik=30, yükseklik=2, komut=kendi.restore_nixos)
        öz.btn_restore.paketlemek(pady=10)

    def backup_nixos(benlik):
        # Kullanıcıdan yedek klasörü seçmesini iste
        target_dir = filedialog.dizin sor(başlık="Yedekler Kaydedileci Klasörü Seçin")
        eğer değil hesef_dir:
            dönüş

        Dene:
            # configuration.nix dosyasını yedekle
            yapıdırma_yolu = "/etc/nixos/configuration.nix"
            eğer os.yol.var(yapıdırma_yolu):
                shutil.kopyalamak(config_path, os.yol.katılın(target_dir, "yapılandırma.nix.bak"))
            
            # Yükseklü kullanıcı paketlerinin listesini dışa aktar
            sonuç = altişlem.koşmak(["nix-env", "-q"], capture_output=Doğru, metin=True)
            ile açik(os.yol.katılın(target_dir, "installed_packages.txt"), "w") as f:
                f.yazmak(sonuç.stdout)

            mesaj kutusu.bilgi göster("Başarlı", "NixOS yapılandırması ve paket listesi yedeklendi!")
        hariç İstisna olarak e:
            mesaj kutusu.duş hatası("Hata", f"Yedekleme sırasında hata oluştu:\n{e}")

    def geri yüksek_nixos(benlik):
        mesaj kutusu.bilgi göster("Bilgi", "Geri yükselme modülü yakında eklenecek.")

eğer __name__ == "__main__":
    kök = tk.Tk()
    uygulama = NixOSBackupApp(kök)
    kök.ana döngü()
