# OwnTheDiff

**Kodu yapay zekâ yazar. Diff'in sahibi sensin.**

[English](README.md)

Bir yazılım ekibinde ilk günün. Geliştirici sensin. Kodlama asistanın istediğin kodu yazıyor ve konuşmanın konusuna göre dört farklı ekip arkadaşını canlandırıyor. Ürün tarafıyla neyi teslim edeceğini konuşuyor, kodun nasıl davranacağına sen karar veriyor ve öyle davrandığını gösteriyorsun.

Yapay zekâ, açıklayamadığın kodu teslim etmeyi kolaylaştırıyor. OwnTheDiff yapay zekâyı elinden almıyor, seni kodun sahibi yapıyor. Bir iş kabul edilmeden önce diff'i ekibe kendi cümlelerinle anlatıyor, zor girdide ne olacağını tahmin ediyor ve bunu gerçek bir test çalıştırmasıyla gösteriyorsun.

## Başla

```bash
git clone https://github.com/mahmutsyilmz/ownthediff.git
cd ownthediff
```

Bu klasörde kullandığın CLI'ı aç ve **sohbete** tek komut yaz.

| Araç | Başla | Kaldığın yere dön |
| --- | --- | --- |
| Claude Code | `/otd` | `/otd devam` |
| Codex | `$otd` | `$otd devam` |
| OpenCode | `/otd` | `/otd devam` |

> **Product Manager** · Yeni bir proje mi geliştirelim, var olan bir projeye mi devam edelim? Bir fikir, klasör yolu veya “bu klasör” demen yeterli.

Sonrasında normal konuş. Rol seçmene, kart numarası bilmeye veya her mesajda komut yazmaya gerek yok. Ekip senin dilinde cevap verir. Beceri dosyaları İngilizcedir ama sohbet Türkçe devam eder.

### 1. Yeni bir proje geliştireceğim

“Üniversitenin yemekhanesinde her gün yemek artıyor. Bununla ilgili bir proje yapmak istiyorum.”

Product Manager ilk kullanıcıyı, çözmek istediğiniz sorunu ve başarının nasıl anlaşılacağını netleştirir. İlk sürüm için küçük bir plan çıkarırsınız. Ardından Product Owner sana ilk işi ve kabul örneklerini verir. Teknolojiyi ve uygulama yolunu sen seçersin, kodu asistanın yazar.

Henüz fikrin yoksa “Backend öğreniyorum, bana iki proje öner” diyebilirsin. İlk iş için boş bir klasör yeterli.

### 2. Mevcut projeme devam edeceğim

“`C:\Projects\bilet` klasöründe rezervasyon kontrolünü yarım bıraktım. Oradan devam edelim.”

Ajan erişebildiği kodu, testleri ve yerel değişiklikleri inceler. Mevcut davranışı hangi dosyadan çıkardığını belirtir. Yarım işten başlar, korunması gereken bir davranışı da karta ekler. Sadece projeyi açmak ürün kodunu değiştirmez.

## Aynı işte konu değişince

> **Sen** · Yarın demom var. Bekleme listesi mi yapayım, e-posta bildirimi mi?
>
> **Product Manager** · Boşa çıkan bileti başka birine verebildiğimizi gösterelim. Önce bekleme listesi. E-posta olmadan da hakkın kime geçtiğini gösterebiliriz.
>
> **Sen** · İki kişi aynı anda sıraya girerse?
>
> **Business Analyst** · Bu örnekte kayıt sırasını esas alalım. Saat aynı görünse de önce kaydedilen kişi bileti alır. Diğeri sırasını korur.
>
> **Sen** · Tamam, bugün benden ne bekliyorsun?
>
> **Product Owner** · **Reassign a cancelled ticket**. İki kişi beklerken bir iptalde yalnız ilk kişi bilet alsın. Kimse beklemiyorsa koltuk tekrar satışa açılsın. Bildirim kapsam dışında.
>
> **Sen** · İlk kişiyi listeden çıkar, sonra bileti ona ver. Yazabilirsin.
>
> **Coding assistant** · Tamam: `waitlist.py` içinde `reassign()`, iki kabul örneği için de test var. Henüz hiçbir şey çalışmadı. Her testin ne göstermesini bekliyorsun?
>
> **Senior Developer** · Çalıştırmadan önce: kişi listeden çıktıktan hemen sonra bilet kaydı başarısız olursa, o kişinin elinde ne kalır? Satırı göster.

“Yaz”, “Bu satır ne yapıyor?”, “İpucu ver”, “Günlük toplantı provası yapalım”, “Diff'imi incele” veya “Demo yapalım” diyebilirsin. Bir inceleme bulgusuna testle itiraz edebilirsin. Açıklama istemek teslimi engellemez. Açıklamayı kendi cümlelerinle anlatırsın, sonra aynı beceriyi bağımsız uygulayıp uygulayamadığını başka bir örnekte denersin.

## Oturum değiştirince

Her proje klasörünün OwnTheDiff içinde ayrı bir `.otd/<kimlik>/` dizini var. `project.md` hedefi, iş sırasını ve ekip kararlarını tutar. `001.md` gibi numaralı kartlar kararlarını, diff'i ve senin anlatımını, testleri, alınan yardımı ve sıradaki adımı saklar. Birden çok proje için farklı klasör yolları kullan. Önceki projeye dönmek için aynı yolu söyle.

Notlar yereldir ve Git tarafından yok sayılır. Aynı OwnTheDiff klasöründe başka bir araçla devam edebilirsin. Notlara sır veya kişisel veri yazma. Asistanın okuduğu içerik kendi sağlayıcısına gidebilir.

## Gereksinimler

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code), [Codex CLI](https://github.com/openai/codex) veya [OpenCode](https://opencode.ai)
- Python 3.9 veya üstü ve bu klasöre yazma izni. Sunucu, ek paket veya hesap gerekmez.

Hook'lar CLI'ın bu klasöre güvenmesine bağlıdır. Hook çalışmasa da `/otd devam` notları okur. Windows'ta `python3` bulunamıyorsa Python'u [python.org](https://www.python.org/downloads/) üzerinden kur veya *Ayarlar › Uygulamalar › Gelişmiş uygulama ayarları › Uygulama yürütme diğer adları* bölümünden `python3` kısayolunu kapat.

## Katkı

Fikirler, hata bildirimleri, ekibin kötü davrandığı konuşma örnekleri, yeni CLI bağdaştırıcıları ve çeviriler memnuniyetle karşılanır. [CONTRIBUTING.md](CONTRIBUTING.md) ile başla.

## Lisans

[MIT](LICENSE)
