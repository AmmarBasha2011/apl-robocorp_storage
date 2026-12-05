"""مولّد تلقائياً — مكتبة robocorp_storage لـ APL.

مكتبة robocorp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robocorp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOCORP_STORAGE_FUNCS = {
    "روبوكورب_ستوراج_احذف_اسيت": "robocorp.storage.delete_asset",
    "روبوكورب_ستوراج_جلب_بايتات": "robocorp.storage.get_bytes",
    "روبوكورب_ستوراج_جلب_جسون": "robocorp.storage.get_json",
    "روبوكورب_ستوراج_جلب_ملف": "robocorp.storage.get_file",
    "روبوكورب_ستوراج_جلب_نص": "robocorp.storage.get_text",
    "روبوكورب_ستوراج_ضبط_بايتات": "robocorp.storage.set_bytes",
    "روبوكورب_ستوراج_ضبط_جسون": "robocorp.storage.set_json",
    "روبوكورب_ستوراج_ضبط_ملف": "robocorp.storage.set_file",
    "روبوكورب_ستوراج_ضبط_نص": "robocorp.storage.set_text",
    "روبوكورب_ستوراج_قائمة_اسيتس": "robocorp.storage.list_assets",
}

ROBOCORP_STORAGE_CONSTS = {
    "روبوكورب_ستوراج_TYPE_تشيكينج": "robocorp.storage.TYPE_CHECKING",
}

IMPORT_MODULES = ['robocorp', 'robocorp.storage']
IMPORT_CHECK = r"(?<![\w.])(?:robocorp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOCORP_STORAGE_HELP = [
    "# robocorp_storage - مكتبة robocorp للغة APL",
]

_ROBOCORP_STORAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robocorp_storage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOCORP_STORAGE_CONSTS:
        return ROBOCORP_STORAGE_CONSTS[word]
    if word in ROBOCORP_STORAGE_FUNCS:
        return ROBOCORP_STORAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOCORP_STORAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOCORP_STORAGE_TOKEN.sub(_robocorp_storage_replace, text)
