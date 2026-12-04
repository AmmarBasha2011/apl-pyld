"""مولّد تلقائياً — مكتبة pyld لـ APL.

مكتبة c14n للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية c14n، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLD_FUNCS = {
    "ك_14_ن_رقم_إلى_جسون_كونفيرت_2_يس_6_فورمات": "c14n.NumberToJson.convert2Es6Format",
    "ك_14_ن_كانونيكاليز_JSON_ينكودير": "c14n.Canonicalize.JSONEncoder",
    "ك_14_ن_كانونيكاليز_JSON_ينكودير_افتراضي": "c14n.Canonicalize.JSONEncoder.default",
    "ك_14_ن_كانونيكاليز_JSON_ينكودير_يتيرينكود": "c14n.Canonicalize.JSONEncoder.iterencode",
    "ك_14_ن_كانونيكاليز_JSON_ينكودير_ينكود": "c14n.Canonicalize.JSONEncoder.encode",
    "ك_14_ن_كانونيكاليز_بي_ينكود_باسيسترينج": "c14n.Canonicalize.py_encode_basestring",
    "ك_14_ن_كانونيكاليز_بي_ينكود_باسيسترينج_اسي": "c14n.Canonicalize.py_encode_basestring_ascii",
    "ك_14_ن_كانونيكاليز_سيرياليز": "c14n.Canonicalize.serialize",
    "ك_14_ن_كانونيكاليز_كانونيكاليز": "c14n.Canonicalize.canonicalize",
}

PYLD_CONSTS = {
    "ك_14_ن_كانونيكاليز_ينفينيتي": "c14n.Canonicalize.INFINITY",
}

IMPORT_MODULES = ['c14n', 'c14n.Canonicalize', 'c14n.NumberToJson']
IMPORT_CHECK = r"(?<![\w.])(?:c14n)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLD_HELP = [
    "# pyld - مكتبة c14n للغة APL",
]

_PYLD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyld_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLD_CONSTS:
        return PYLD_CONSTS[word]
    if word in PYLD_FUNCS:
        return PYLD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLD_TOKEN.sub(_pyld_replace, text)
