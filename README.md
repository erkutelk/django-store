# E-Ticaret Web Sitesi

**Dil:** [Türkçe](README.md) | [English](README.en.md)

Django ile geliştirilmiş; kullanıcı kaydı, giriş işlemleri, profil yönetimi,
ürün listeleme, sepet, adres, hakkımızda ve iletişim içeriklerini yöneten
bir e-ticaret web uygulaması.

## Özellikler

- Kullanıcı kaydı ve giriş/çıkış işlemleri
- Kullanıcı profil ve adres yönetimi
- Şifre değiştirme ve sıfırlama
- Ürün kategorileri ve ürün detay sayfaları
- Çoklu ürün görseli desteği
- Sepet işlemleri
- Yönetici paneli
- Ortam değişkenleri ile gizli ayar yönetimi

## Teknolojiler

- Python 3
- Django 4.2
- SQLite
- HTML, CSS ve JavaScript
- Bootstrap

## Gereksinimler

- Python 3.10 veya üzeri
- pip
- Sanal ortam kullanılması önerilir

## Kurulum

1. Projeyi klonlayın:

```powershell
git clone https://github.com/erkutelk/django-store.git
cd django-store
```

2. Sanal ortam oluşturun ve etkinleştirin:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

PowerShell yürütme politikası komutun engellemesine neden olursa:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

3. Gerekli paketleri yükleyin:

```powershell
py -m pip install django pillow
```

4. `.env.example` dosyasını `.env` olarak kopyalayın:

```powershell
Copy-Item .env.example .env
```

5. `.env` dosyasını açıp güvenli değerlerinizi girin.

6. Veritabanı tablolarını oluşturun:

```powershell
py manage.py migrate
```

7. İsteğe bağlı olarak yönetici kullanıcısı oluşturun:

```powershell
py manage.py createsuperuser
```

8. Geliştirme sunucusunu başlatın:

```powershell
py manage.py runserver
```

Uygulama varsayılan olarak şu adreste çalışır:

```text
http://127.0.0.1:8000/
```

## Ortam Değişkenleri

Gizli değerler `.env` dosyasında tutulmalıdır. `.env` dosyası Git'e
eklenmemelidir.

| Değişken | Açıklama |
|---|---|
| `DJANGO_SECRET_KEY` | Django güvenlik anahtarı |
| `DEBUG` | Geliştirme sırasında `True`, canlı ortamda `False` |
| `ALLOWED_HOSTS` | Virgülle ayrılmış izin verilen domain/IP adresleri |
| `EMAIL_BACKEND` | Django e-posta arka ucu |
| `EMAIL_HOST` | SMTP sunucusu |
| `EMAIL_PORT` | SMTP portu |
| `EMAIL_USE_TLS` | TLS kullanımı |
| `EMAIL_HOST_USER` | Gönderici e-posta adresi |
| `EMAIL_HOST_PASSWORD` | Gmail uygulama şifresi |

Yeni Django secret key oluşturmak için:

```powershell
py -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Canlı ortamda `DEBUG=False` kullanın ve gerçek domain adresini
`ALLOWED_HOSTS` içine ekleyin.

## Gmail SMTP Ayarı

Google hesabında:

1. İki adımlı doğrulamayı açın.
2. Uygulama şifresi oluşturun.
3. Oluşturulan şifreyi `.env` içindeki `EMAIL_HOST_PASSWORD` alanına yazın.

Normal hesap parolanızı veya eski, iptal edilmiş uygulama şifrelerinizi
`EMAIL_HOST_PASSWORD` alanına yazmayın.

## Güvenlik

- `.env` dosyasını GitHub'a yüklemeyin.
- `.env.example` dosyasında gerçek anahtar veya şifre kullanmayın.
- Secret key veya uygulama şifresi açıkta kalırsa hemen yenileyin.
- Daha önce Git'e yüklenmiş secret değerlerinin bulunduğu commit geçmişini
  temizleyin veya repoyu yeni bir geçmişle yeniden oluşturun.
- `db.sqlite3` dosyasını üretim verileriyle birlikte paylaşmayın.

## Kontroller

```powershell
py manage.py check
py manage.py test
```
