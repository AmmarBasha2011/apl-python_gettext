"""مولّد تلقائياً — مكتبة python_gettext لـ APL.

مكتبة pythongettext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pythongettext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_GETTEXT_FUNCS = {
    "بيثونجيتيكست_مسجفمت_بو_سينتاكس_خطأ": "pythongettext.msgfmt.PoSyntaxError",
    "بيثونجيتيكست_مسجفمت_مسجفمت": "pythongettext.msgfmt.Msgfmt",
    "بيثونجيتيكست_مسجفمت_مسجفمت_أضف": "pythongettext.msgfmt.Msgfmt.add",
    "بيثونجيتيكست_مسجفمت_مسجفمت_اقرأ": "pythongettext.msgfmt.Msgfmt.read",
    "بيثونجيتيكست_مسجفمت_مسجفمت_اقرأ_بو_بيانات": "pythongettext.msgfmt.Msgfmt.readPoData",
    "بيثونجيتيكست_مسجفمت_مسجفمت_جلب": "pythongettext.msgfmt.Msgfmt.get",
    "بيثونجيتيكست_مسجفمت_مسجفمت_جلب_اس_ملف": "pythongettext.msgfmt.Msgfmt.getAsFile",
    "بيثونجيتيكست_مسجفمت_مسجفمت_جينيرات": "pythongettext.msgfmt.Msgfmt.generate",
    "بيثونجيتيكست_مسجفمت_هيدير_تشارسيت": "pythongettext.msgfmt.header_charset",
}

PYTHON_GETTEXT_CONSTS = {
}

IMPORT_MODULES = ['pythongettext', 'pythongettext.msgfmt']
IMPORT_CHECK = r"(?<![\w.])(?:pythongettext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_GETTEXT_HELP = [
    "# python_gettext - مكتبة pythongettext للغة APL",
]

_PYTHON_GETTEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_gettext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_GETTEXT_CONSTS:
        return PYTHON_GETTEXT_CONSTS[word]
    if word in PYTHON_GETTEXT_FUNCS:
        return PYTHON_GETTEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_GETTEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_GETTEXT_TOKEN.sub(_python_gettext_replace, text)
