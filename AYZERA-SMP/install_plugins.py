#!/usr/bin/env python3
"""Install only explicitly licensed Modrinth Paper plugins compatible with MC 1.21.11."""
import json, os, sys, time, urllib.parse, urllib.request

ROOT=os.path.dirname(os.path.abspath(__file__))
PLUGIN_DIR=os.path.join(ROOT,"plugins")
os.makedirs(PLUGIN_DIR, exist_ok=True)
API="https://api.modrinth.com/v2"
SLUGS=[
 "luckperms","essentialsx","vault","placeholderapi","tab","worldedit","worldguard",
 "coreprotect","chunky","spark","viaversion","viabackwards","geyser","floodgate",
 "multiverse-core","multiverse-portals","citizens","decent-holograms","betterrtp",
 "discordsrv","plan","bluemap","squaremap","litebans","maintenance","skinsrestorer",
 "protocolib","packetevents","grimac","superbvote","jobs-reborn","mcmmo",
 "economyshopgui","auctionhouse","excellentcrates","excellentshop","interactivechat",
 "ajleaderboards","brewery","chestshop","crazyauctions","crazycrates","drivebackupv2",
 "farmcontrol","harbor","head-database","imageframe","inventoryrollbackplus",
 "libertybans","lwc-extended","marriage-master","minepacks","motd","mycommand",
 "nuvotifier","openinv","oreannouncer","playerwarps","protocollib","quickshop-hikari",
 "serverrestorer","shopkeepers","sleep-most","skript","staffplus","supervanish",
 "trade-system","ultimateclaims","vaultunlocked","viarewind","voicechat","worldguardextra",
 "axgraves","beautifiedchat","betterteams","bungeeguard","chatcontrol",
 "commandpanels","conditional-events","deathmessages","deluxemenus","duels",
 "fastasyncworldedit","floodgate","geyser","griefprevention","gsit","huskclaims",
 "huskhomes","husksync","husktowns","itemjoin","itemsadder","joincommands",
 "libreforge","luckperms","minimotd","multiverse-inventories","mythicmobs",
 "nightcore","oraxen","playerpoints","plugmanx","premiumvanish","protocolize",
 "quests","rankup","realisticseasons","reflections","revive","rtp",
 "serverselectorx","sethome","simplevoicechat","skript-reflect","slimefun",
 "tablist","towny","tradeplus","ultimateautorestart","ultracosmetics",
 "vanish","viarewind","votingplugin","wildchests","worldborder","xconomy",
 "zauctionhouse","zmenu","zpermissions"
]
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"AYZERA-SMP/1.0 (plugin compatibility installer)"})
    with urllib.request.urlopen(req,timeout=35) as r: return json.load(r)
def safe_name(s):
    return "".join(c for c in s if c.isalnum() or c in "._- ")[:100].strip().replace(" ","_")
installed=[]; skipped=[]
seen=set()
for slug in SLUGS:
    if slug in seen: continue
    seen.add(slug)
    try:
        project=get(f"{API}/project/{urllib.parse.quote(slug)}")
        categories=set(project.get("categories") or []) | set(project.get("additional_categories") or [])
        plugin_platforms={"paper","bukkit","spigot","purpur","folia"}
        if project.get("project_type")!="mod" or not (categories & plugin_platforms):
            skipped.append((slug,"Modrinth projesi Paper/Bukkit/Spigot plugin kategorisinde değil")); continue
        if project.get("server_side")=="unsupported":
            skipped.append((slug,"Sunucu tarafı desteklenmiyor")); continue
        license_id=(project.get("license") or {}).get("id")
        if not license_id:
            skipped.append((slug,"Açık lisans kimliği bulunamadı")); continue
        params=urllib.parse.urlencode({
            "game_versions": json.dumps(["1.21.11"]),
            "loaders": json.dumps(["paper"])
        })
        versions=get(f"{API}/project/{project['id']}/version?{params}")
        versions=[v for v in versions if v.get("version_type")=="release" and v.get("files")]
        if not versions:
            skipped.append((slug,"1.21.11 + Paper kararlı sürümü yok")); continue
        version=versions[0]
        file=next((f for f in version["files"] if f.get("primary")),version["files"][0])
        filename=safe_name(file["filename"])
        dest=os.path.join(PLUGIN_DIR,filename)
        if os.path.exists(dest):
            skipped.append((slug,"Dosya zaten var")); continue
        req=urllib.request.Request(file["url"],headers={"User-Agent":"AYZERA-SMP/1.0"})
        with urllib.request.urlopen(req,timeout=90) as response, open(dest,"wb") as out:
            while True:
                chunk=response.read(1024*1024)
                if not chunk: break
                out.write(chunk)
        installed.append({
            "project":project["title"],"slug":slug,"version":version["version_number"],
            "license":license_id,"file":filename,"project_url":f"https://modrinth.com/plugin/{slug}"
        })
        print("OK",project["title"],version["version_number"],license_id)
        time.sleep(0.15)
    except Exception as e:
        skipped.append((slug,f"API/indirme hatası: {e}"))
        print("ATLANDI",slug,e,file=sys.stderr)
with open(os.path.join(ROOT,"PLUGIN_INSTALL_REPORT.json"),"w",encoding="utf-8") as f:
    json.dump({"minecraft":"1.21.11","loader":"paper","installed":installed,"skipped":skipped},f,ensure_ascii=False,indent=2)
print(f"\nKurulan: {len(installed)} | Atlanan: {len(skipped)}")
print("Ayrıntılar: PLUGIN_INSTALL_REPORT.json")
