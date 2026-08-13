import os
import telebot

# BotFather bergan eng oxirgi toza token
TOKEN = "8973711269:AAFFNR65EpjGWWrE-ggMB6u1KhYNWdkUvI"
bot = telebot.TeleBot(TOKEN)

# Kinolar ro'yxati (Barcha kinolar, shu jumladan hind kinolari)
kinolar_royxati = [
    {"nomi": "avatar", "janr": "fantastika", "yil": "2009", "reyting": "8.9", "tavsif": "Pandora sayyorasidagi hayot va janglar."},
    {"nomi": "sherlock", "janr": "detektiv", "yil": "2010", "reyting": "9.1", "tavsif": "Sherlok Xolmsning zamonaviy qidiruvlari."},
    {"nomi": "interstellar", "janr": "fantastika", "yil": "2014", "reyting": "8.7", "tavsif": "Kosmik sayohat va qora tuynuk siri."},
    {"nomi": "titanik", "janr": "drama", "yil": "1997", "reyting": "7.9", "tavsif": "Ulkan kema halokati va muhabbat qissasi."},
    {"nomi": "rembo", "janr": "jangari", "yil": "1982", "reyting": "7.7", "tavsif": "Jon Remboning omon qolish uchun jangi."},
    {"nomi": "sholay", "janr": "hindcha", "yil": "1975", "reyting": "8.2", "tavsif": "Afsonaviy Vir va Jayning qishloqni qaroqchilardan qutqarishdagi qasos qissasi."},
    {"nomi": "dhoom", "janr": "hindcha", "yil": "2004", "reyting": "7.1", "tavsif": "Tezyurar mototsikllarda o'g'rilik qiladigan jamoa va ularni quvayotgan politsiya jangi."},
    {"nomi": "baahubali", "janr": "hindcha", "yil": "2015", "reyting": "8.0", "tavsif": "Qirollik taxti, aka-uka o'rtasidagi adovat va buyuk jangchi Bahubali sarguzashtlari."}
]

@bot.message_handler(commands=['start'])
def send_welcome(message):
    salom_matni = (
        f"Salom, {message.from_user.full_name}! 👋\n"
        f"Barakat Smart Kino Botiga xush kelibsiz! 🎉\n\n"
        f"🍿 Bizda bor kinolar ro'yxati:\n"
        f"👉 [ avatar, sherlock, interstellar, titanik, rembo, sholay, dhoom, baahubali ]\n\n"
        f"🔍 Siz kinoni NOMI yoki JANRI (hindcha, fantastika...) bo'yicha qidirishingiz mumkin!"
    )
    bot.reply_to(message, salom_matni)

@bot.message_handler(func=lambda message: True)
def qidiruv_handler(message):
    sorov = message.text.strip().lower()
    topildi = False
    
    # 1. Nomi bo'yicha qidirish
    for kino in kinolar_royxati:
        if kino["nomi"] == sorov:
            matn = f"🎬 KINO: {kino['nomi'].upper()}\n🎭 Janri: {kino['janr'].upper()}\n📅 Yili: {kino['yil']}\n⭐ Reytingi: {kino['reyting']}\n📝 Tavsif: {kino['tavsif']}"
            bot.reply_to(message, matn)
            topildi = True
            break
            
    # 2. Janri bo'yicha qidirish
    if not topildi:
        janr_kinolari = [k["nomi"].upper() for k in kinolar_royxati if k["janr"] == sorov]
        if janr_kinolari:
            royxat_matni = f"🎭 {sorov.upper()} janridagi kinolar:\n" + "\n".join([f"👉 {k}" for k in janr_kinolari])
            bot.reply_to(message, royxat_matni)
            topildi = True

    # 3. Topilmasa
    if not topildi:
        bot.reply_to(message, f"❌ Kechirasiz, '{message.text}' nomli kino yoki janr bazada yo'q.\n👉 avatar, hindcha, fantastika deb yozib ko'ring!")

print("Bot muvaffaqiyatli kutmoqda...")
bot.polling(none_stop=True)

