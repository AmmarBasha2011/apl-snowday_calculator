"""مولّد تلقائياً — مكتبة snowday_calculator لـ APL.

مكتبة snowday_calculator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snowday_calculator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNOWDAY_CALCULATOR_FUNCS = {
    "سنودي_كالكولاتور_بريديكت": "snowday_calculator.predict",
    "سنودي_كالكولاتور_بريديكتيون": "snowday_calculator.Prediction",
    "سنودي_كالكولاتور_بريديكتيون_تشانك": "snowday_calculator.Prediction.chance",
    "سنودي_كالكولاتور_بريديكتيون_تشانك_تمرو": "snowday_calculator.Prediction.chance_tmrw",
    "سنودي_كالكولاتور_بريديكتيون_تشانك_تودي": "snowday_calculator.Prediction.chance_today",
    "سنودي_كالكولاتور_تاريخ_ووقت_إلى_ديكود": "snowday_calculator.datetime_to_daycode",
    "سنودي_كالكولاتور_ستشول_نوع": "snowday_calculator.SchoolType",
}

SNOWDAY_CALCULATOR_CONSTS = {
    "سنودي_كالكولاتور_ستشول_نوع_RURAL_بوبليك": "snowday_calculator.SchoolType.RURAL_PUBLIC",
    "سنودي_كالكولاتور_ستشول_نوع_URBAN_بوبليك": "snowday_calculator.SchoolType.URBAN_PUBLIC",
    "سنودي_كالكولاتور_ستشول_نوع_بريفات": "snowday_calculator.SchoolType.PRIVATE",
    "سنودي_كالكولاتور_ستشول_نوع_بوبليك": "snowday_calculator.SchoolType.PUBLIC",
    "سنودي_كالكولاتور_ستشول_نوع_بوردينج": "snowday_calculator.SchoolType.BOARDING",
}

IMPORT_MODULES = ['snowday_calculator']
IMPORT_CHECK = r"(?<![\w.])(?:snowday_calculator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNOWDAY_CALCULATOR_HELP = [
    "# snowday_calculator - مكتبة snowday_calculator للغة APL",
]

_SNOWDAY_CALCULATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snowday_calculator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNOWDAY_CALCULATOR_CONSTS:
        return SNOWDAY_CALCULATOR_CONSTS[word]
    if word in SNOWDAY_CALCULATOR_FUNCS:
        return SNOWDAY_CALCULATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNOWDAY_CALCULATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNOWDAY_CALCULATOR_TOKEN.sub(_snowday_calculator_replace, text)
