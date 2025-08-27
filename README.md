# Netdiscover Terminal Tool

Bu Python dasturi `netdiscover` buyrug'ini ishlatishni osonlashtiradi. Dastur IP manzil so'raydi va avtomatik ravishda `sudo netdiscover -r IP` buyrug'ini bajaradi.

## Xususiyatlari

- 🔍 **Oson foydalanish**: Faqat IP manzil kiriting
- ✅ **IP validatsiya**: Noto'g'ri formatlarni avtomatik aniqlaydi
- 🛡️ **Xavfsizlik**: Sudo ruxsatini so'raydi
- 🌐 **Turli formatlar**: Yagona IP yoki CIDR formatini qo'llab-quvvatlaydi
- 🇺🇿 **O'zbek tili**: To'liq o'zbek tilida interfeys

## O'rnatish

1. Python 3.x o'rnatilgan bo'lishi kerak
2. Netdiscover o'rnatilgan bo'lishi kerak:
   ```bash
   # Ubuntu/Debian
   sudo apt-get install netdiscover
   
   # CentOS/RHEL
   sudo yum install netdiscover
   ```

## Foydalanish

```bash
python3 netdiscover_tool.py
```

### Misol IP formatlar:
- `192.168.1.0/24` - To'liq subnet
- `10.0.0.1` - Yagona IP (avtomatik /24 qo'shiladi)
- `172.16.0.0/16` - Katta tarmoq

### Dastur interfeysi:
```
🌐 NETDISCOVER TERMINAL TOOL
============================================================
Bu dastur netdiscover ishlatishni osonlashtiradi
Masalan: 192.168.1.0/24, 10.0.0.0/16, 172.16.1.1
------------------------------------------------------------

📍 IP manzil yoki tarmoq kiriting (chiqish uchun 'q'): 192.168.1.0/24
❓ '192.168.1.0/24' uchun netdiscover ishga tushirilsinmi? (y/n): y

🔍 Netdiscover ishga tushirilmoqda: 192.168.1.0/24
==================================================
```

## Chiqish

Dasturdan chiqish uchun:
- `q` yoki `quit` yoki `exit` yoki `chiqish` yozing
- `Ctrl+C` tugmalarini bosing

## Xatoliklar

Dastur quyidagi xatoliklarni boshqaradi:
- Noto'g'ri IP format
- Netdiscover o'rnatilmagan
- Sudo ruxsati yo'q
- Tarmoq ulanish muammolari
