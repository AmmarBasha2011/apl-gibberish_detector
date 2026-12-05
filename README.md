# مكتبة gibberish_detector للغة APL

مكتبة gibberish_detector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gibberish_detector`.

## التثبيت

```
عمار مكتبة تحميل gibberish_detector
```

أو من داخل مشروعك:

```apl
استورد gibberish_detector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gibberish_detector`، فلازم تكون متسطبة:

```
pip install gibberish-detector
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيبيريش_ديتيكتور_ترينير_ترين` | `gibberish_detector.trainer.train` | دالة |
| `جيبيريش_ديتيكتور_ترينير_ترين_عند_كونتينت` | `gibberish_detector.trainer.train_on_content` | دالة |
| `جيبيريش_ديتيكتور_ديتيكتور_إنشاء_فروم_موديل` | `gibberish_detector.detector.create_from_model` | دالة |
| `جيبيريش_ديتيكتور_ديتيكتور_ديتيكتور` | `gibberish_detector.detector.Detector` | دالة |
| `جيبيريش_ديتيكتور_ديتيكتور_ديتيكتور_كالكولات_بروبابيليتي_من_بينج_جيبيريش` | `gibberish_detector.detector.Detector.calculate_probability_of_being_gibberish` | دالة |
| `جيبيريش_ديتيكتور_ديتيكتور_ديتيكتور_هل_جيبيريش` | `gibberish_detector.detector.Detector.is_gibberish` | دالة |
| `جيبيريش_ديتيكتور_سيرياليزير_ديسيرياليز` | `gibberish_detector.serializer.deserialize` | دالة |
| `جيبيريش_ديتيكتور_سيرياليزير_سيرياليز` | `gibberish_detector.serializer.serialize` | دالة |
| `جيبيريش_ديتيكتور_موديل_موديل` | `gibberish_detector.model.Model` | دالة |
| `جيبيريش_ديتيكتور_موديل_موديل_ترين` | `gibberish_detector.model.Model.train` | دالة |
| `جيبيريش_ديتيكتور_موديل_موديل_جسون` | `gibberish_detector.model.Model.json` | دالة |
| `جيبيريش_ديتيكتور_موديل_موديل_حدّث` | `gibberish_detector.model.Model.update` | دالة |
| `جيبيريش_ديتيكتور_موديل_موديل_فروم_قاموس` | `gibberish_detector.model.Model.from_dict` | دالة |
| `جيبيريش_ديتيكتور_موديل_موديل_نورماليز` | `gibberish_detector.model.Model.normalize` | دالة |
| `جيبيريش_ديتيكتور_مين_مين` | `gibberish_detector.main.main` | دالة |
| `جيبيريش_ديتيكتور_وتيل_N_جرام_مكرر` | `gibberish_detector.util.NGramIterator` | دالة |
| `جيبيريش_ديتيكتور_وتيل_N_جرام_مكرر_جلب` | `gibberish_detector.util.NGramIterator.get` | دالة |
| `جيبيريش_ديتيكتور_وتيل_جلب_مسار_إلى` | `gibberish_detector.util.get_path_to` | دالة |
| `جيبيريش_ديتيكتور_وساج_بارس_ارجس` | `gibberish_detector.usage.parse_args` | دالة |
| `جيبيريش_ديتيكتور_وساج_ترين_أضف_ارجومينتس` | `gibberish_detector.usage.train.add_arguments` | دالة |
| `جيبيريش_ديتيكتور_وساج_ديتيكت_أضف_ارجومينتس` | `gibberish_detector.usage.detect.add_arguments` | دالة |
| `جيبيريش_ديتيكتور_وساج_كومون_فاليد_ملف` | `gibberish_detector.usage.common.valid_file` | دالة |
| `جيبيريش_ديتيكتور_يكسيبتيونس_بارسينج_خطأ` | `gibberish_detector.exceptions.ParsingError` | دالة |
| `جيبيريش_ديتيكتور_موديل_سموثينج_عامل` | `gibberish_detector.model.SMOOTHING_FACTOR` | ثابت |
| `جيبيريش_ديتيكتور_وساج_فيرسيون` | `gibberish_detector.usage.VERSION` | ثابت |
