"""مولّد تلقائياً — مكتبة gibberish_detector لـ APL.

مكتبة gibberish_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gibberish_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIBBERISH_DETECTOR_FUNCS = {
    "جيبيريش_ديتيكتور_ترينير_ترين": "gibberish_detector.trainer.train",
    "جيبيريش_ديتيكتور_ترينير_ترين_عند_كونتينت": "gibberish_detector.trainer.train_on_content",
    "جيبيريش_ديتيكتور_ديتيكتور_إنشاء_فروم_موديل": "gibberish_detector.detector.create_from_model",
    "جيبيريش_ديتيكتور_ديتيكتور_ديتيكتور": "gibberish_detector.detector.Detector",
    "جيبيريش_ديتيكتور_ديتيكتور_ديتيكتور_كالكولات_بروبابيليتي_من_بينج_جيبيريش": "gibberish_detector.detector.Detector.calculate_probability_of_being_gibberish",
    "جيبيريش_ديتيكتور_ديتيكتور_ديتيكتور_هل_جيبيريش": "gibberish_detector.detector.Detector.is_gibberish",
    "جيبيريش_ديتيكتور_سيرياليزير_ديسيرياليز": "gibberish_detector.serializer.deserialize",
    "جيبيريش_ديتيكتور_سيرياليزير_سيرياليز": "gibberish_detector.serializer.serialize",
    "جيبيريش_ديتيكتور_موديل_موديل": "gibberish_detector.model.Model",
    "جيبيريش_ديتيكتور_موديل_موديل_ترين": "gibberish_detector.model.Model.train",
    "جيبيريش_ديتيكتور_موديل_موديل_جسون": "gibberish_detector.model.Model.json",
    "جيبيريش_ديتيكتور_موديل_موديل_حدّث": "gibberish_detector.model.Model.update",
    "جيبيريش_ديتيكتور_موديل_موديل_فروم_قاموس": "gibberish_detector.model.Model.from_dict",
    "جيبيريش_ديتيكتور_موديل_موديل_نورماليز": "gibberish_detector.model.Model.normalize",
    "جيبيريش_ديتيكتور_مين_مين": "gibberish_detector.main.main",
    "جيبيريش_ديتيكتور_وتيل_N_جرام_مكرر": "gibberish_detector.util.NGramIterator",
    "جيبيريش_ديتيكتور_وتيل_N_جرام_مكرر_جلب": "gibberish_detector.util.NGramIterator.get",
    "جيبيريش_ديتيكتور_وتيل_جلب_مسار_إلى": "gibberish_detector.util.get_path_to",
    "جيبيريش_ديتيكتور_وساج_بارس_ارجس": "gibberish_detector.usage.parse_args",
    "جيبيريش_ديتيكتور_وساج_ترين_أضف_ارجومينتس": "gibberish_detector.usage.train.add_arguments",
    "جيبيريش_ديتيكتور_وساج_ديتيكت_أضف_ارجومينتس": "gibberish_detector.usage.detect.add_arguments",
    "جيبيريش_ديتيكتور_وساج_كومون_فاليد_ملف": "gibberish_detector.usage.common.valid_file",
    "جيبيريش_ديتيكتور_يكسيبتيونس_بارسينج_خطأ": "gibberish_detector.exceptions.ParsingError",
}

GIBBERISH_DETECTOR_CONSTS = {
    "جيبيريش_ديتيكتور_موديل_سموثينج_عامل": "gibberish_detector.model.SMOOTHING_FACTOR",
    "جيبيريش_ديتيكتور_وساج_فيرسيون": "gibberish_detector.usage.VERSION",
}

IMPORT_MODULES = ['gibberish_detector', 'gibberish_detector.detector', 'gibberish_detector.exceptions', 'gibberish_detector.main', 'gibberish_detector.model', 'gibberish_detector.serializer', 'gibberish_detector.trainer', 'gibberish_detector.usage', 'gibberish_detector.usage.common', 'gibberish_detector.usage.detect', 'gibberish_detector.usage.train', 'gibberish_detector.util']
IMPORT_CHECK = r"(?<![\w.])(?:gibberish_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIBBERISH_DETECTOR_HELP = [
    "# gibberish_detector - مكتبة gibberish_detector للغة APL",
]

_GIBBERISH_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gibberish_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIBBERISH_DETECTOR_CONSTS:
        return GIBBERISH_DETECTOR_CONSTS[word]
    if word in GIBBERISH_DETECTOR_FUNCS:
        return GIBBERISH_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIBBERISH_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIBBERISH_DETECTOR_TOKEN.sub(_gibberish_detector_replace, text)
