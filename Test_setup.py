# test_setup.py
import sys

print("=" * 30)
print("🚀 جاري تشغيل اختبار النظام...")
print("=" * 30)

# 1. اختبار المكتبات الأساسية
try:
    import pandas
    import yfinance as yf
    import requests
    print("✅ تم تحميل مكتبات البيانات (Pandas, yfinance) بنجاح.")
except ImportError as e:
    print(f" خطأ في مكتبات البيانات: {e}")
    print("💡 نصيحة: تأكدي من تثبيت المكتبات باستخدام: pip install -r requirements.txt")
    sys.exit(1)

# 2. اختبار مكتبة الذكاء الاصطناعي
try:
    from langchain_community.llms import Ollama
    print("✅ تم استيراد مكتبة LangChain/Ollama.")
except ImportError as e:
    print(f" خطأ في استيراد LangChain: {e}")
    sys.exit(1)

# 3. اختبار الاتصال بالنموذج المحلي (Ollama)
try:
    # محاولة الاتصال بالنموذج llama3.2
    # ملاحظة: هذا الأمر سيعمل فقط إذا كان Ollama مثبتًا وشغالًا على جهازك
    llm = Ollama(model="llama3.2")
    response = llm.invoke("قل: النظام يعمل")
    
    if "النظام يعمل" in response or "system works" in response.lower():
        print("✅ الاتصال بذكاء اصطناعي محلي (Ollama) ناجح!")
    else:
        print("⚠️ تم الاتصال بـ Ollama لكن الاستجابة غير متوقعة.")
except Exception as e:
    print(f"⚠️ لم نتمكن من الاتصال بـ Ollama محليًا: {e}")
    print("💡 نصيحة: تأكدي من تثبيت وتشغيل برنامج Ollama على جهازك.")

print("=" * 30)
print("🎉 انتهى الاختبار! النظام يبدو جاهزًا.")
print("=" * 30)
