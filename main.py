import telebot
from telebot import types
import re

# التوكن الخاص ببوتك
BOT_TOKEN = '8966010003:AAGTWI3f2GfXQ12imv3WPiqfTkXaSnNBTwc'  
bot = telebot.TeleBot(BOT_TOKEN)

# معرف الأفلييت الافتراضي (تستطيع تغييره لاحقاً)
MY_AFFILIATE_ID = "tag=blackbox20-26"

# قائمة التحكم المريحة للمستخدم
def blackbox_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton('👁️ فك تشفير صفقات اليوم')
    item2 = types.KeyboardButton('🗝️ كيف يعمل الصندوق الأسود؟')
    markup.add(item1, item2)
    return markup

# رسالة ترحيب ذكية تذكر اسم المستخدم الحقيقي
@bot.message_handler(commands=['start'])
def welcome(message):
    try:
        user_name = message.from_user.first_name
        welcome_text = (
            f"مرحباً بك يا {user_name} في Black Box Offers... ⬛\n\n"
            "داخل هذا الصندوق، نجمع لك صفقات خفية وكوبونات سرية لا يراها الجميع.\n"
            "أرسل لي رابط أي منتج من (Amazon/AliExpress/Noon)، وسأعيد تشفيره لأمنحك رابط الخصم الخاص به فوراً."
        )
        bot.send_message(message.chat.id, welcome_text, reply_markup=blackbox_menu())
    except Exception as e:
        print(f"Error in start command: {e}")

# معالجة كافة الرسائل والروابط بأعلى حماية
@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    try:
        text = message.text if message.text else ""
        
        if text == '👁️ فك تشفير صفقات اليوم':
            offer_text = (
                "⏳ جاري سحب الصفقة السرية الحالية...\n\n"
                "📦 المنتج: سماعات لاسلكية احترافية عازلة للصوت.\n"
                "📉 الخصم: تم اقتطاع 40% من السعر الأصلي!\n"
                f"🔗 الرابط المشفر: https://amazon.com?{MY_AFFILIATE_ID}"
            )
            bot.send_message(message.chat.id, offer_text)
            return

        if text == '🗝️ كيف يعمل الصندوق الأسود؟':
            info_text = (
                "الأمر بسيط ومخفي...\n\n"
                "عندما تضغط على روابطنا أو ترسل رابط منتج وتريد منا تعديله، "
                "يتم تفعيل كود الخصم التلقائي لك في خلفية الموقع عند إتمام الشراء."
            )
            bot.send_message(message.chat.id, info_text)
            return

        # استخراج أي رابط يبدأ بـ http أو https من نص الرسالة لتفادي نصوص المشاركة الطويلة
        urls = re.findall(r'(https?://\S+)', text)
        
        if urls:
            original_url = urls[0].strip()
            # فحص نوع الموقع (يدعم أمازون، علي إكسبريس، ونون)
            if any(domain in original_url.lower() for domain in ["amazon", "aliexpress", "noon"]):
                
                # منع تخريب الرابط إذا كان يحتوي مسبقاً على علامة استفهام ?
                if "?" in original_url:
                    affiliate_url = f"{original_url}&{MY_AFFILIATE_ID}"
                else:
                    affiliate_url = f"{original_url}?{MY_AFFILIATE_ID}"
                
                reply_text = (
                    "✅ تم فك التشفير ودمج الخصم بنجاح:\n\n"
                    f"🔗 الرابط الآمن والمدعوم للطلب:\n{affiliate_url}"
                )
                bot.send_message(message.chat.id, reply_text)
            else:
                bot.send_message(message.chat.id, "❌ نعتذر منك، هذا المتجر غير مدعوم في فك التشفير حالياً. نحن ندعم (Amazon, AliExpress, Noon) فقط.")
        else:
            bot.send_message(message.chat.id, "❌ عذراً، لم أتمكن من العثور على رابط صالح في رسالتك. الرجاء إرسال الرابط مباشرة أو استخدام الأزرار بالأسفل.", reply_markup=blackbox_menu())

    except Exception as e:
        # طباعة الخطأ في الكونسول الداخلي لهاتفك دون إيقاف البوت عن العمل للمستخدمين
        print(f"حدث خطأ عابر وتم تجاوزه بحماية: {e}")
        bot.send_message(message.chat.id, "⚠️ حدث ضغط مؤقت في الخادم، يرجى إعادة إرسال الرابط.")

# تشغيل البوت اللانهائي مع خاصية التجاوز التلقائي لأخطاء الاتصال بالإنترنت
bot.infinity_polling(timeout=10, long_polling_timeout=5)
