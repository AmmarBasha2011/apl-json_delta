"""مولّد تلقائياً — مكتبة json_delta لـ APL.

مكتبة json_delta للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_delta، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_DELTA_FUNCS = {
    "جسون_فرق_حمّل_اند_باتش": "json_delta.load_and_patch",
    "جسون_فرق_حمّل_اند_ديف": "json_delta.load_and_diff",
    "جسون_فرق_حمّل_اند_وباتش": "json_delta.load_and_upatch",
    "جسون_فرق_حمّل_اند_وديف": "json_delta.load_and_udiff",
    "جسون_فرق_ديف": "json_delta.diff",
}

JSON_DELTA_CONSTS = {
}

IMPORT_MODULES = ['json_delta']
IMPORT_CHECK = r"(?<![\w.])(?:json_delta)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_DELTA_HELP = [
    "# json_delta - مكتبة json_delta للغة APL",
]

_JSON_DELTA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_delta_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_DELTA_CONSTS:
        return JSON_DELTA_CONSTS[word]
    if word in JSON_DELTA_FUNCS:
        return JSON_DELTA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_DELTA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_DELTA_TOKEN.sub(_json_delta_replace, text)
