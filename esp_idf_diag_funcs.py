"""مولّد تلقائياً — مكتبة esp_idf_diag لـ APL.

مكتبة esp_idf_diag للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية esp_idf_diag، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESP_IDF_DIAG_FUNCS = {
    "يسب_يدف_دياج_دياج_استثناء_تب": "esp_idf_diag.diag.exception_tb",
    "يسب_يدف_دياج_دياج_استثناء_مسج": "esp_idf_diag.diag.exception_msg",
    "يسب_يدف_دياج_دياج_بروسيس_ريسيب": "esp_idf_diag.diag.process_recipe",
    "يسب_يدف_دياج_دياج_جلب_اوتبوت_مسار": "esp_idf_diag.diag.get_output_path",
    "يسب_يدف_دياج_دياج_جلب_بورج": "esp_idf_diag.diag.get_purge",
    "يسب_يدف_دياج_دياج_جلب_ريسيبيس": "esp_idf_diag.diag.get_recipes",
    "يسب_يدف_دياج_دياج_جلب_لاتيست_موديفيد_ملف": "esp_idf_diag.diag.get_latest_modified_file",
    "يسب_يدف_دياج_دياج_دبج": "esp_idf_diag.diag.dbg",
    "يسب_يدف_دياج_دياج_دي": "esp_idf_diag.diag.die",
    "يسب_يدف_دياج_دياج_ديف_ديرس": "esp_idf_diag.diag.diff_dirs",
    "يسب_يدف_دياج_دياج_ريداكت_فيليس": "esp_idf_diag.diag.redact_files",
    "يسب_يدف_دياج_دياج_سجل": "esp_idf_diag.diag.log",
    "يسب_يدف_دياج_دياج_سجل_ويث_استثناء": "esp_idf_diag.diag.log_with_exception",
    "يسب_يدف_دياج_دياج_ضبط_لوجير": "esp_idf_diag.diag.set_logger",
    "يسب_يدف_دياج_دياج_فاتال": "esp_idf_diag.diag.fatal",
    "يسب_يدف_دياج_دياج_فاليدات_بورج": "esp_idf_diag.diag.validate_purge",
    "يسب_يدف_دياج_دياج_فاليدات_ريسيب": "esp_idf_diag.diag.validate_recipe",
    "يسب_يدف_دياج_دياج_كلينوب": "esp_idf_diag.diag.cleanup",
    "يسب_يدف_دياج_دياج_كمد_إنشاء": "esp_idf_diag.diag.cmd_create",
    "يسب_يدف_دياج_دياج_كمد_اضمم": "esp_idf_diag.diag.cmd_zip",
    "يسب_يدف_دياج_دياج_كمد_تشيك": "esp_idf_diag.diag.cmd_check",
    "يسب_يدف_دياج_دياج_كمد_جلوب": "esp_idf_diag.diag.cmd_glob",
    "يسب_يدف_دياج_دياج_كمد_قائمة": "esp_idf_diag.diag.cmd_list",
    "يسب_يدف_دياج_دياج_كمد_ملف": "esp_idf_diag.diag.cmd_file",
    "يسب_يدف_دياج_دياج_كمد_يكسيك": "esp_idf_diag.diag.cmd_exec",
    "يسب_يدف_دياج_دياج_كمد_ينف": "esp_idf_diag.diag.cmd_env",
    "يسب_يدف_دياج_دياج_معلومات": "esp_idf_diag.diag.info",
    "يسب_يدف_دياج_دياج_مين": "esp_idf_diag.diag.main",
    "يسب_يدف_دياج_دياج_هينت": "esp_idf_diag.diag.hint",
    "يسب_يدف_دياج_دياج_وارن": "esp_idf_diag.diag.warn",
    "يسب_يدف_دياج_دياج_وبرينت": "esp_idf_diag.diag.oprint",
    "يسب_يدف_دياج_دياج_ير": "esp_idf_diag.diag.err",
}

ESP_IDF_DIAG_CONSTS = {
    "يسب_يدف_دياج_دياج_LOG_DEBUG": "esp_idf_diag.diag.LOG_DEBUG",
    "يسب_يدف_دياج_دياج_LOG_ERROR": "esp_idf_diag.diag.LOG_ERROR",
    "يسب_يدف_دياج_دياج_LOG_FATAL": "esp_idf_diag.diag.LOG_FATAL",
    "يسب_يدف_دياج_دياج_LOG_HINT": "esp_idf_diag.diag.LOG_HINT",
    "يسب_يدف_دياج_دياج_LOG_HINTS": "esp_idf_diag.diag.LOG_HINTS",
    "يسب_يدف_دياج_دياج_LOG_INFO": "esp_idf_diag.diag.LOG_INFO",
    "يسب_يدف_دياج_دياج_LOG_LEVEL": "esp_idf_diag.diag.LOG_LEVEL",
    "يسب_يدف_دياج_دياج_LOG_بريفيكس": "esp_idf_diag.diag.LOG_PREFIX",
    "يسب_يدف_دياج_دياج_LOG_ستداوت": "esp_idf_diag.diag.LOG_STDOUT",
    "يسب_يدف_دياج_دياج_LOG_وارنينج": "esp_idf_diag.diag.LOG_WARNING",
}

IMPORT_MODULES = ['esp_idf_diag', 'esp_idf_diag.diag']
IMPORT_CHECK = r"(?<![\w.])(?:esp_idf_diag)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESP_IDF_DIAG_HELP = [
    "# esp_idf_diag - مكتبة esp_idf_diag للغة APL",
]

_ESP_IDF_DIAG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _esp_idf_diag_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESP_IDF_DIAG_CONSTS:
        return ESP_IDF_DIAG_CONSTS[word]
    if word in ESP_IDF_DIAG_FUNCS:
        return ESP_IDF_DIAG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESP_IDF_DIAG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESP_IDF_DIAG_TOKEN.sub(_esp_idf_diag_replace, text)
