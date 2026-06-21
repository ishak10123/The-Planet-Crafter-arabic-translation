# The Planet Crafter - Arabic Translation Mod & Font Fix
# تعريب لعبة The Planet Crafter وحل مشكلة المربعات

[English] | [العربية]

---

## العربية (Arabic)

هذا المشروع يقدم تعريباً كاملاً للعبة **The Planet Crafter** مع حل مشكلة ظهور الأحرف العربية على شكل مربعات (Tofu squares) وحل مشكلة الكتابة المعكوسة والمتقطعة.

### المميزات:
1. **حل مشكلة المربعات (Font Patching):** يقوم نظام الحقن باستبدال خطوط اللعبة الافتراضية (مثل `LiberationSans` وخطوط `Roboto` و `NotoSans`) بخط **Arial** المدمج في نظام التشغيل والذي يدعم الحروف العربية بشكل كامل.
2. **شكل وتوجيه النصوص (RTL & Shaping):** يتم استخدام محرك تشكيل النصوص وتعديل اتجاهها لتظهر الكلمات متصلة وصحيحة من اليمين إلى اليسار.
3. **أداة أتمتة الترجمة:** تحتوي الملفات البرمجية على سكربت للترجمة التلقائية وسحب النصوص وحفظها في ذاكرة تخزينية (Cache) لتقليل استهلاك واجهة برمجة التطبيقات (API).

---

### للمستخدمين العاديين (تحميل التعريب الجاهز فقط):
إذا كنت تريد فقط تثبيت التعريب دون الدخول في تفاصيل البرمجة:
1. اذهب إلى صفحة **Releases** في هذا المستودع وحمل ملف `Planet_Crafter_Arabic_Translation_v1.0.zip`.
2. قم بفك الضغط عن الملف في أي مكان.
3. قم بتشغيل ملف `Click_To_Inject_Arabic.bat` كمسؤول (Administrator).
4. سيقوم البرنامج تلقائياً بإنشاء نسخة احتياطية من ملفات اللعبة الأصلية وحقن التعريب والخط العربي فيها.
5. افتح اللعبة واذهب إلى الإعدادات (Settings) واختر اللغة **التركية (Türkçe / العربية)**، وستظهر اللعبة كاملة باللغة العربية الصحيحة!

---

### للمطورين والمترجمين:
إذا كنت ترغب في تعديل الترجمة أو تطوير نظام الحقن:
- `repack_assets.py`: يقوم بحقن ملف الترجمة `Localization.csv` واستبدال خط `LiberationSans` في `resources.assets`.
- `translate_planet_crafter.py`: يقوم بترجمة الكلمات الجديدة تلقائياً باستخدام Google Translate وتشكيل الأحرف العربية باستخدام مكتبة `arabic-reshaper` و `python-bidi`.
- `Localization.csv`: ملف النصوص المترجمة.
- `planet_crafter_translation_cache.json`: الذاكرة المؤقتة للترجمة لتسريع العملية وعدم إعادة ترجمة الجمل المتطابقة.

#### متطلبات تشغيل السكربتات البرمجية:
```bash
pip install UnityPy arabic-reshaper python-bidi
```

---

## English

This project provides a complete Arabic translation mod for the game **The Planet Crafter**, addressing the common issue of Arabic characters rendering as empty squares (tofu) and reversing the Right-to-Left (RTL) text direction correctly.

### Features:
1. **Font Patch Fix:** Automatically replaces default game fonts (such as `LiberationSans`, `Roboto`, and CJK fonts) in the game assets with the Windows **Arial** font which fully supports Arabic glyphs.
2. **RTL & Character Shaping:** Reorders and shapes Arabic characters properly so they display connected and right-to-left.
3. **Translation Automation:** Includes translation automation scripts with local caching to minimize translation API requests.

---

### For Normal Users (Simple Installation):
If you just want to play the game in Arabic:
1. Go to the **Releases** page of this repository and download `Planet_Crafter_Arabic_Translation_v1.0.zip`.
2. Extract the ZIP archive anywhere on your PC.
3. Run `Click_To_Inject_Arabic.bat` as Administrator.
4. The tool will back up your original game files, then inject the Arabic localization and Arial font into your game automatically.
5. Launch the game, open Settings, and select **Turkish (Türkçe / العربية)** to enjoy the game in Arabic!

---

### For Developers & Translators:
If you want to edit translations or modify the injection tools:
- `repack_assets.py`: Handles injecting `Localization.csv` and patching `LiberationSans` in `resources.assets`.
- `translate_planet_crafter.py`: Automatically translates missing keys using Google Translate, and shapes the Arabic text.
- `Localization.csv`: Contains the translated game text database.
- `planet_crafter_translation_cache.json`: Local translation cache to avoid duplicate API calls.

#### Python Requirements:
```bash
pip install UnityPy arabic-reshaper python-bidi
```
