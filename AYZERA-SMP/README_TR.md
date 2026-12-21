# AYZERA SMP — Paper 1.21.11

Bu klasör, AYZERA çok modlu Minecraft sunucusu için ayrı ve geri alınabilir sunucu paketi çalışmasıdır. Keko uygulamasının mevcut dosyaları değiştirilmez.

## İçerik
- Paper 1.21.11 sunucu başlatma betiği (Java 21, 4 GB makine için 3 GB heap)
- Modrinth API üzerinden lisans ve sürüm kontrolü yapan eklenti kurucusu
- SMP, SkyBlock, BoxPvP, Towny ve Practice için ayrı dünya/lobi kurulum yönergesi
- Yedekleme ve kurulum notları

## Kurulum
1. Bu klasörü sunucu makinesine indirin.
2. Java 21 kurulu olduğundan emin olun.
3. Linux/Termux üzerinde `bash setup.sh` çalıştırın.
4. `eula.txt` içindeki EULA'yı okuyup kabul ediyorsanız `eula=true` yapın.
5. `bash start.sh` ile başlatın.

## Önemli kapasite notu
151 eklentiyi aynı anda çalıştırmak 4 GB RAM'li tek Paper sunucusu için güvenli bir varsayılan değildir. Bu paket, doğrulanmış ve lisansı açıkça bildirilen uyumlu eklentileri kurar; katalogdaki adayların tamamını zorla yüklemez. Modrinth'te 1.21.11 + Paper sürümü ve lisans bilgisi bulunmayan eklentiler atlanır. Bu, sahte/uyumsuz JAR kurulumunu önler.

## Ayrı lobi yaklaşımı
Her oyun modu için ayrı dünya adı ve ayrı spawn noktası oluşturulur. Bunlar tek Paper sunucusu içindeki ayrı lobi dünyalarıdır; gerçek anlamda bağımsız sunucular/ayrı proxy backend'leri değildir. Ayrı sunucu ağı istenirse Velocity ve ayrı backend makineleri gerekir.

Detay: `MODES_TR.md`.
