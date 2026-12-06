"""مولّد تلقائياً — مكتبة aiointercept لـ APL.

مكتبة aiointercept للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiointercept، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOINTERCEPT_FUNCS = {
    "يوينتيرسيبت_كور_رد_نداء_نتيجة": "aiointercept.core.CallbackResult",
    "يوينتيرسيبت_كور_موك_ريسبونس": "aiointercept.core.MockResponse",
    "يوينتيرسيبت_كور_يوينتيرسيبت": "aiointercept.core.aiointercept",
    "يوينتيرسيبت_كور_يوينتيرسيبت_أضف": "aiointercept.core.aiointercept.add",
    "يوينتيرسيبت_كور_يوينتيرسيبت_إيقاف": "aiointercept.core.aiointercept.stop",
    "يوينتيرسيبت_كور_يوينتيرسيبت_احذف": "aiointercept.core.aiointercept.delete",
    "يوينتيرسيبت_كور_يوينتيرسيبت_اسيرت_أي_استدعاء": "aiointercept.core.aiointercept.assert_any_call",
    "يوينتيرسيبت_كور_يوينتيرسيبت_اسيرت_كاليد": "aiointercept.core.aiointercept.assert_called",
    "يوينتيرسيبت_كور_يوينتيرسيبت_اسيرت_كاليد_ونك": "aiointercept.core.aiointercept.assert_called_once",
    "يوينتيرسيبت_كور_يوينتيرسيبت_اسيرت_كاليد_ونك_ويث": "aiointercept.core.aiointercept.assert_called_once_with",
    "يوينتيرسيبت_كور_يوينتيرسيبت_اسيرت_كاليد_ويث": "aiointercept.core.aiointercept.assert_called_with",
    "يوينتيرسيبت_كور_يوينتيرسيبت_اسيرت_نوت_كاليد": "aiointercept.core.aiointercept.assert_not_called",
    "يوينتيرسيبت_كور_يوينتيرسيبت_امسح": "aiointercept.core.aiointercept.clear",
    "يوينتيرسيبت_كور_يوينتيرسيبت_باتش": "aiointercept.core.aiointercept.patch",
    "يوينتيرسيبت_كور_يوينتيرسيبت_بدء": "aiointercept.core.aiointercept.start",
    "يوينتيرسيبت_كور_يوينتيرسيبت_بوت": "aiointercept.core.aiointercept.put",
    "يوينتيرسيبت_كور_يوينتيرسيبت_بوست": "aiointercept.core.aiointercept.post",
    "يوينتيرسيبت_كور_يوينتيرسيبت_جلب": "aiointercept.core.aiointercept.get",
    "يوينتيرسيبت_كور_يوينتيرسيبت_خيارات": "aiointercept.core.aiointercept.options",
    "يوينتيرسيبت_كور_يوينتيرسيبت_رأس": "aiointercept.core.aiointercept.head",
    "يوينتيرسيبت_كور_يوينتيرسيبت_ريكويست": "aiointercept.core.AiointerceptRequest",
    "يوينتيرسيبت_كور_يوينتيرسيبت_ريكويست_كوارجس": "aiointercept.core.AiointerceptRequestKwargs",
    "يوينتيرسيبت_كور_يوينتيرسيبت_ريكويست_وبجراد": "aiointercept.core.AiointerceptRequest.upgrade",
    "يوينتيرسيبت_كومبات_ميرج_بارامس": "aiointercept.compat.merge_params",
    "يوينتيرسيبت_كومبات_نورماليز_هوست": "aiointercept.compat.normalize_host",
    "يوينتيرسيبت_كومبات_نورماليز_ورل": "aiointercept.compat.normalize_url",
}

AIOINTERCEPT_CONSTS = {
    "يوينتيرسيبت_بيتيست_بلوجين_TYPE_تشيكينج": "aiointercept.pytest_plugin.TYPE_CHECKING",
    "يوينتيرسيبت_كور_TYPE_تشيكينج": "aiointercept.core.TYPE_CHECKING",
}

IMPORT_MODULES = ['aiointercept', 'aiointercept.compat', 'aiointercept.core', 'aiointercept.pytest_plugin']
IMPORT_CHECK = r"(?<![\w.])(?:aiointercept)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOINTERCEPT_HELP = [
    "# aiointercept - مكتبة aiointercept للغة APL",
]

_AIOINTERCEPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiointercept_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOINTERCEPT_CONSTS:
        return AIOINTERCEPT_CONSTS[word]
    if word in AIOINTERCEPT_FUNCS:
        return AIOINTERCEPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOINTERCEPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOINTERCEPT_TOKEN.sub(_aiointercept_replace, text)
