import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

# إعداد اللوج
logging.basicConfig(format="%(asctime)s - %(levelname)s - %(message)s",
                    level=logging.INFO)

# اقرأ التوكن من Environment (Railway variables)
TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("❌ BOT_TOKEN مش موجود في Environment variables")

# الردود الجاهزة (انسخي هذا كما هو)
RESPONSES = {
    "فورم الحجز والدفع الخاص بسنه تالته":
    """السلام عليكم ورحمه الله وبركاته
🎓✨ ازيكم يا سنة تالتة ✨🎓

📌 فورم الحجز (سنة تالتة):
https://docs.google.com/forms/d/e/1FAIpQLSdsGSb2zuisH85edIVgW--q_ECQC9cZI99fdJ4Pukusl499ew/viewform

 الاشتراك الشهري:
الشهر الواحد: 400 ج
شهرين مع بعض: 650 ج بدل 800 ج
3 شهور مع بعض: 1000 ج بدل 1200 ج

📌 فورم دفع كل شهر:
الشهر الأول
https://forms.gle/cpQc6icjD96ccL1i6 
الشهر التاني
https://forms.gle/BMiwSWSDGgdTMiCj6
الشهر التالت
https://docs.google.com/forms/d/e/1FAIpQLScoQxDFccLKiueQkRtprKDK0zy98lmq3gum3TwHkf-e3OS4Xw/viewform?usp=dialog

⚠️ ملاحظات مهمة:
لو هتستفيد من عرض الخصم (شهرين أو 3 شهور):
👉 حوّل المبلغ كامل مرة واحدة.
👉 بنفس سكرين الدفع املى الفورمين (لو شهرين) أو التلاتة (لو 3 شهور).

بالتوفيق للجميع""",

    "فورم الحجز والدفع الخاص بسنه تانيه":
    """السلام عليكم ورحمه الله وبركاته 
ازيكم يا سنه تانيه 

📌 فورم الحجز (سنة تانيه):
https://forms.gle/s98zgR4wMrXMo5AU7

 الاشتراك الشهري:
الشهر الواحد: 250 ج
شهرين مع بعض: 400 ج بدل 500 ج

📌 فورم دفع كل شهر:
الشهر الأول
https://forms.gle/MXA3pWgTzjUdi228A
الشهر التاني
https://docs.google.com/forms/d/e/1FAIpQLSfp5HA06EaywI7LzdACR5HGbNNl-pqp3s256KTsOVMYB0w5A/viewform?usp=dialog

⚠️ ملاحظات مهمة:
لو هتستفيد من عرض خصم الشهرين:
👉 حوّل المبلغ كامل مرة واحدة.
👉 بنفس سكرين الدفع املى الفورمين .

بالتوفيق للجميع""",

    "تفاصيل الكتاب وفورم الحجز":
    """تخيّل يكون معاك كتاب واحد بس… لكن فيه كل حاجة نفسك تلاقيها طول السنة:
* ملخص شامل جامع أهم النقاط
* Mind Map للفهم
* Conceptual info
* ورقة القوانين
* الأسئلة النادرة
* التريكات الصعبة

📌 فورم حجز الكتاب:
https://docs.google.com/forms/d/e/1FAIpQLScOhiD2FSpNAM3Sti2B7GcwvtF6ECVKgLhuXj6BtxcqwS_UA/viewform?usp=header

💰 التكلفة:
للمشتركين: 315 ج
لغير المشتركين: 350 ج (لا يشمل مصاريف الشحن)

🚚 التوصيل: 10-14 يوم""",

    "طريقة التحميل والتسجيل على المنصة":
    """السلام عليكم ورحمة الله وبركاته 
الحمد لله تم الانتهاء من تحديث المنصة. 
أي حد حمل قبل 2/9/2025 يحمل النسخة الجديدة:
https://chemconnect-academy-nashaat.beta-lms.com/

1️⃣ إلغاء النسخة القديمة
2️⃣ تحميل النسخة الجديدة
3️⃣ Register جديد

💡 مميزات جديدة:
- اختيار جودة السيشن زي اليوتيوب
- صفحة Troubleshooting لحل المشاكل

أي مشكلة في الأكواد → تواصل مع الأسستنت: 01034380045""",

    "جروبات تالته":
    """السلام عليكم ورحمة الله وبركاته،
📢 جروب التليجرام مخصّص فقط لطلبة سنة تالته المسجلين:

👩‍🎓 جروب الطلبة:
https://t.me/+noacHvMHIg41MzZk

👨‍👩‍👦 جروب أولياء الأمور:
https://chat.whatsapp.com/CoDDBypcOoQKRSqU7ntsN4""",

    "جروبات تانيه":
    """السلام عليكم ورحمة الله وبركاته،
📢 جروبات الواتساب لطلبة سنة تانية:

👩‍🎓 جروبات الطلبة:
https://chat.whatsapp.com/CpXCUHB4TAeK9tVx
https://chat.whatsapp.com/JSLXwWBQIWSIxeBPZDseSD

👨‍👩‍👦 جروب أولياء الأمور:
https://chat.whatsapp.com/Go11D5R16fCCisV0WM5ECW""",

    "طريقة التواصل مع دكتور نشأت":
    """السلام عليكم ورحمة الله وبركاته 
للتواصل بخصوص أي استفسار:

👨‍⚕️ مع دكتور محمد (واتساب): 01555499069
👩‍💻 مع الأسستنت (واتساب): 01034380045"""
}

# دالة /start
def start(update: Update, context: CallbackContext):
    keyboard = [[
        "فورم الحجز والدفع الخاص بسنه تالته",
        "فورم الحجز والدفع الخاص بسنه تانيه"
    ], ["تفاصيل الكتاب وفورم الحجز", "طريقة التحميل والتسجيل على المنصة"],
       ["جروبات تالته", "جروبات تانيه"],
       ["طريقة التواصل مع دكتور نشأت"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    update.message.reply_text("أهلاً 👋، من فضلك اختار من القائمة:",
                              reply_markup=reply_markup)

# دالة معالجة الرسائل
def handle_message(update: Update, context: CallbackContext):
    text = update.message.text.strip()
    if text in RESPONSES:
        update.message.reply_text(RESPONSES[text])
    else:
        update.message.reply_text("من فضلك اختار سؤال من القائمة 📝")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

    logging.info("🤖 Bot started and waiting for messages...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
