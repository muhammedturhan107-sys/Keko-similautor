# AYZERA oyun modları ve ayrı lobiler

Bu plan tek Paper backend üzerinde Multiverse-Core ile ayrı dünyalar oluşturur. Her modun kendi lobi dünyası ve kendi oyun dünyası vardır. Bu, ayrı sunucu prosesleri kadar izolasyon sağlamaz.

## Dünya adları
| Mod | Lobi dünyası | Oyun dünyası |
|---|---|---|
| SMP | lobby_smp | world_smp |
| SkyBlock | lobby_skyblock | world_skyblock |
| BoxPvP | lobby_boxpvp | world_boxpvp |
| Towny | lobby_towny | world_towny |
| Practice | lobby_practice | world_practice |

## İlk kurulum
1. Kurulum betiğini çalıştırıp sunucuyu bir kez başlatın.
2. Modrinth doğrulamalı eklentilerden Multiverse-Core kurulmuşsa konsolda aşağıdaki komutları sırayla girin:

```
mv create lobby_smp normal
mv create lobby_skyblock normal
mv create lobby_boxpvp normal
mv create lobby_towny normal
mv create lobby_practice normal
mv create world_smp normal
mv create world_skyblock normal
mv create world_boxpvp normal
mv create world_towny normal
mv create world_practice normal
```

3. Her lobi dünyasına girip istediğiniz yapıyı kurun. Sonra o dünyada `/setworldspawn` kullanın.
4. Mod seçici NPC/menü bağlantılarını DeluxeMenus/Citizens gibi eklentiler kurulduktan ve yapılandırıldıktan sonra ekleyin.

## Önemli
- SkyBlock için ayrıca ada eklentisi ve ayrı yapılandırma gerekir; sadece dünya oluşturmak SkyBlock oyun modunu kurmaz.
- BoxPvP, Towny ve Practice de kendi eklenti/arena/claim/ekonomi ayarları olmadan tamamlanmış mod sayılmaz.
- Her oyun modunun gerçekten bağımsız çalışması gerekiyorsa Velocity proxy + her mod için ayrı Paper backend gerekir. 4 GB toplam RAM'e beş backend sığacağı varsayılmamalıdır.
