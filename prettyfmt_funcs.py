"""مولّد تلقائياً — مكتبة prettyfmt لـ APL.

مكتبة prettyfmt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prettyfmt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRETTYFMT_FUNCS = {
    "بريتيفمت_بريتيفمت_ابريف_عند_كلمات": "prettyfmt.prettyfmt.abbrev_on_words",
    "بريتيفمت_بريتيفمت_ابريف_فراس_ين_ميدل": "prettyfmt.prettyfmt.abbrev_phrase_in_middle",
    "بريتيفمت_بريتيفمت_ابريف_وبج": "prettyfmt.prettyfmt.abbrev_obj",
    "بريتيفمت_بريتيفمت_ابريف_وقت_ونيتس": "prettyfmt.prettyfmt.abbrev_time_units",
    "بريتيفمت_بريتيفمت_سانيتيز_تيتل": "prettyfmt.prettyfmt.sanitize_title",
    "بريتيفمت_بريتيفمت_سانيتيز_نص": "prettyfmt.prettyfmt.sanitize_str",
    "بريتيفمت_بريتيفمت_سلوجيفي_سناك": "prettyfmt.prettyfmt.slugify_snake",
    "بريتيفمت_بريتيفمت_سلوجيفي_كيباب": "prettyfmt.prettyfmt.slugify_kebab",
    "بريتيفمت_بريتيفمت_فمت_أسطر": "prettyfmt.prettyfmt.fmt_lines",
    "بريتيفمت_بريتيفمت_فمت_اج": "prettyfmt.prettyfmt.fmt_age",
    "بريتيفمت_بريتيفمت_فمت_باراس": "prettyfmt.prettyfmt.fmt_paras",
    "بريتيفمت_بريتيفمت_فمت_حجم_دوال": "prettyfmt.prettyfmt.fmt_size_dual",
    "بريتيفمت_بريتيفمت_فمت_حجم_هومان": "prettyfmt.prettyfmt.fmt_size_human",
    "بريتيفمت_بريتيفمت_فمت_فرق_زمني": "prettyfmt.prettyfmt.fmt_timedelta",
    "بريتيفمت_بريتيفمت_فمت_كلمات": "prettyfmt.prettyfmt.fmt_words",
    "بريتيفمت_بريتيفمت_فمت_مسار": "prettyfmt.prettyfmt.fmt_path",
    "بريتيفمت_بريتيفمت_فمت_وقت": "prettyfmt.prettyfmt.fmt_time",
    "بريتيفمت_بريتيفمت_كوستوم_مفتاح_رتّب": "prettyfmt.prettyfmt.custom_key_sort",
    "بريتيفمت_بريتيفمت_هل_نوت_لاشيء": "prettyfmt.prettyfmt.is_not_none",
    "بريتيفمت_بريتيفمت_ونيكود_إلى_اسي": "prettyfmt.prettyfmt.unicode_to_ascii",
    "بريتيفمت_بلورالس_بلورال": "prettyfmt.plurals.plural",
    "بريتيفمت_بلورالس_فمت_عدد_عناصر": "prettyfmt.plurals.fmt_count_items",
}

PRETTYFMT_CONSTS = {
    "بريتيفمت_افتراضي_بونكتواتيون": "prettyfmt.DEFAULT_PUNCTUATION",
    "بريتيفمت_بريتيفمت_افتراضي_بونكتواتيون": "prettyfmt.prettyfmt.DEFAULT_PUNCTUATION",
}

IMPORT_MODULES = ['prettyfmt', 'prettyfmt.plurals', 'prettyfmt.prettyfmt']
IMPORT_CHECK = r"(?<![\w.])(?:prettyfmt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRETTYFMT_HELP = [
    "# prettyfmt - مكتبة prettyfmt للغة APL",
]

_PRETTYFMT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prettyfmt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRETTYFMT_CONSTS:
        return PRETTYFMT_CONSTS[word]
    if word in PRETTYFMT_FUNCS:
        return PRETTYFMT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRETTYFMT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRETTYFMT_TOKEN.sub(_prettyfmt_replace, text)
