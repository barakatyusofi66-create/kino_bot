import time

# Kinolar ro'yxati (Hind kinolari qo'shilgan yangi baza)
kinolar_royxati = [
    {"nomi": "avatar", "janr": "fantastika", "yil": "2009", "reyting": "8.9",
     "tavsif": "Pandora sayyorasidagi hayot va janglar."},
    {"nomi": "sherlock", "janr": "detektiv", "yil": "2010", "reyting": "9.1",
     "tavsif": "Sherlok Xolmsning zamonaviy qidiruvlari."},
    {"nomi": "interstellar", "janr": "fantastika", "yil": "2014", "reyting": "8.7",
     "tavsif": "Kosmik sayohat va qora tuynuk siri."},
    {"nomi": "titanik", "janr": "drama", "yil": "1997", "reyting": "7.9",
     "tavsif": "Ulkan kema halokati va muhabbat qissasi."},
    {"nomi": "rembo", "janr": "jangari", "yil": "1982", "reyting": "7.7",
     "tavsif": "Jon Remboning omon qolish uchun jangi."},

    # YANGI HIND KINOLARI 👇
    {"nomi": "sholay", "janr": "hindcha", "yil": "1975", "reyting": "8.2",
     "tavsif": "Afsonaviy Vir va Jayning qishloqni qaroqchilardan qutqarishdagi qasos qissasi."},
    {"nomi": "dhoom", "janr": "hindcha", "yil": "2004", "reyting": "7.1",
     "tavsif": "Tezyurar mototsikllarda o'g'rilik qiladigan jamoa va ularni quvayotgan politsiya jangi."},
    {"nomi": "baahubali", "janr": "hindcha", "yil": "2015", "reyting": "8.0",
     "tavsif": "Qirollik taxti, aka-uka o'rtasidagi adovat va buyuk jangchi Bahubali sarguzashtlari."}
]

print("==================================================")
print("🎬   BARAKAT SMART KINO TIZIMIGA XUSH KELIBSIZ!   🎬")
print("==================================================")
time.sleep(1)

while True:
    print("\n💡 Siz kinoni NOMI (sholay, dhoom...) yoki JANRI (hindcha, fantastika...) bo'yicha qidirishingiz mumkin.")
    sorov = input("🔍 Qidiruv so'zini kiriting (chiqish uchun 'stop' deb yozing): ").strip().lower()

    if sorov == "stop":
        print("\n👋 Dastur to'xtatildi. Rahmat!")
        break

    topildi = False

    # 1. Avval nomi bo'yicha qidirib ko'ramiz
    for kino in kinolar_royxati:
        if kino["nomi"] == sorov:
            print("\n🔍 Kino nomi bo'yicha topildi!")
            time.sleep(0.5)
            print(
                f"🎬 KINO: {kino['nomi'].upper()}\n🎭 Janri: {kino['janr'].upper()}\n📅 Yili: {kino['yil']}\n⭐ Reytingi: {kino['reyting']}\n📝 Tavsif: {kino['tavsif']}\n" + "=" * 40)
            topildi = True
            break

    # 2. Agar nomi topilmasa, janri bo'yicha qidiramiz
    if not topildi:
        janr_kinolari = [k["nomi"].upper() for k in kinolar_royxati if k["janr"] == sorov]
        if janr_kinolari:
            print(f"\n🎭 {sorov.upper()} janridagi barcha kinolar topildi:")
            time.sleep(0.5)
            for k_nomi in janr_kinolari:
                print(f"👉 {k_nomi}")
            print("=" * 40)
            topildi = True

    # 3. Agar umuman hech narsa topilmasa
    if not topildi:
        print("\n❌ Kechirasiz, bunday kino yoki janr bazamizda yo'q. Qaytadan urinib ko'ring.")
        time.sleep(0.5)
