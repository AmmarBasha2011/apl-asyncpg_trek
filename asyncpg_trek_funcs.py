"""مولّد تلقائياً — مكتبة asyncpg_trek لـ APL.

مكتبة asyncpg_trek للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asyncpg_trek، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNCPG_TREK_FUNCS = {
    "اسينكبج_تريك_اسينكبج_اسينكبج_باكيند": "asyncpg_trek.asyncpg.AsyncpgBackend",
    "اسينكبج_تريك_اسينكبج_اسينكبج_باكيند_بريبار_وبيراتيون_فروم_سقل_ملف": "asyncpg_trek.asyncpg.AsyncpgBackend.prepare_operation_from_sql_file",
    "اسينكبج_تريك_اسينكبج_اسينكبج_باكيند_كونيكت": "asyncpg_trek.asyncpg.AsyncpgBackend.connect",
    "اسينكبج_تريك_اسينكبج_اسينكبج_يكسيكوتور": "asyncpg_trek.asyncpg.AsyncpgExecutor",
    "اسينكبج_تريك_اسينكبج_اسينكبج_يكسيكوتور_إنشاء_تابل_يديمبوتينت": "asyncpg_trek.asyncpg.AsyncpgExecutor.create_table_idempotent",
    "اسينكبج_تريك_اسينكبج_اسينكبج_يكسيكوتور_جلب_كورينت_ريفيسيون": "asyncpg_trek.asyncpg.AsyncpgExecutor.get_current_revision",
    "اسينكبج_تريك_اسينكبج_اسينكبج_يكسيكوتور_ريكورد_ميجراتيون": "asyncpg_trek.asyncpg.AsyncpgExecutor.record_migration",
    "اسينكبج_تريك_اسينكبج_اسينكبج_يكسيكوتور_يكسيكوت_وبيراتيون": "asyncpg_trek.asyncpg.AsyncpgExecutor.execute_operation",
    "اسينكبج_تريك_يوسقليت_يوسقليت_باكيند": "asyncpg_trek.aiosqlite.AiosqliteBackend",
    "اسينكبج_تريك_يوسقليت_يوسقليت_باكيند_بريبار_وبيراتيون_فروم_سقل_ملف": "asyncpg_trek.aiosqlite.AiosqliteBackend.prepare_operation_from_sql_file",
    "اسينكبج_تريك_يوسقليت_يوسقليت_باكيند_كونيكت": "asyncpg_trek.aiosqlite.AiosqliteBackend.connect",
    "اسينكبج_تريك_يوسقليت_يوسقليت_يكسيكوتور": "asyncpg_trek.aiosqlite.AiosqliteExecutor",
    "اسينكبج_تريك_يوسقليت_يوسقليت_يكسيكوتور_إنشاء_تابل_يديمبوتينت": "asyncpg_trek.aiosqlite.AiosqliteExecutor.create_table_idempotent",
    "اسينكبج_تريك_يوسقليت_يوسقليت_يكسيكوتور_جلب_كورينت_ريفيسيون": "asyncpg_trek.aiosqlite.AiosqliteExecutor.get_current_revision",
    "اسينكبج_تريك_يوسقليت_يوسقليت_يكسيكوتور_ريكورد_ميجراتيون": "asyncpg_trek.aiosqlite.AiosqliteExecutor.record_migration",
    "اسينكبج_تريك_يوسقليت_يوسقليت_يكسيكوتور_يكسيكوت_وبيراتيون": "asyncpg_trek.aiosqlite.AiosqliteExecutor.execute_operation",
}

ASYNCPG_TREK_CONSTS = {
    "اسينكبج_تريك_اسينكبج_GET_كورينت_ريفيسيون": "asyncpg_trek.asyncpg.GET_CURRENT_REVISION",
    "اسينكبج_تريك_اسينكبج_إنشاء_TABLE": "asyncpg_trek.asyncpg.CREATE_TABLE",
    "اسينكبج_تريك_اسينكبج_ريكورد_ريفيسيون": "asyncpg_trek.asyncpg.RECORD_REVISION",
    "اسينكبج_تريك_يوسقليت_GET_كورينت_ريفيسيون": "asyncpg_trek.aiosqlite.GET_CURRENT_REVISION",
    "اسينكبج_تريك_يوسقليت_إنشاء_INDEX": "asyncpg_trek.aiosqlite.CREATE_INDEX",
    "اسينكبج_تريك_يوسقليت_إنشاء_TABLE": "asyncpg_trek.aiosqlite.CREATE_TABLE",
    "اسينكبج_تريك_يوسقليت_ريكورد_ريفيسيون": "asyncpg_trek.aiosqlite.RECORD_REVISION",
}

IMPORT_MODULES = ['asyncpg_trek', 'asyncpg_trek.aiosqlite', 'asyncpg_trek.asyncpg']
IMPORT_CHECK = r"(?<![\w.])(?:asyncpg_trek)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNCPG_TREK_HELP = [
    "# asyncpg_trek - مكتبة asyncpg_trek للغة APL",
]

_ASYNCPG_TREK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asyncpg_trek_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNCPG_TREK_CONSTS:
        return ASYNCPG_TREK_CONSTS[word]
    if word in ASYNCPG_TREK_FUNCS:
        return ASYNCPG_TREK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNCPG_TREK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNCPG_TREK_TOKEN.sub(_asyncpg_trek_replace, text)
