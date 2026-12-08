"""مولّد تلقائياً — مكتبة unicache لـ APL.

مكتبة unicache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unicache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNICACHE_FUNCS = {
    "ونيكاتش_ابي_أضف_ملف": "unicache.api.add_file",
    "ونيكاتش_ابي_جلب_ملف": "unicache.api.get_file",
    "ونيكاتش_ابي_دونلود": "unicache.api.download",
    "ونيكاتش_ابي_دونلود_فيليد_خطأ": "unicache.api.DownloadFailedError",
    "ونيكاتش_ابي_ذاكرة_مؤقتة_إحصاءات": "unicache.api.cache_stats",
    "ونيكاتش_ابي_ملف_نوت_فاوند_خطأ": "unicache.api.FileNotFoundError",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة": "unicache.api.UniCache",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_أضف": "unicache.api.UniCache.add",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_إحصاءات": "unicache.api.UniCache.stats",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_احذف": "unicache.api.UniCache.remove",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_انسخ_إلى": "unicache.api.UniCache.copy_to",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_جلب": "unicache.api.UniCache.get",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_خطأ": "unicache.api.UniCacheError",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_دونلود": "unicache.api.UniCache.download",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_دونلود_معلومات": "unicache.api.UniCache.download_info",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_قائمة_فيليس": "unicache.api.UniCache.list_files",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_كلينوب": "unicache.api.UniCache.cleanup",
    "ونيكاتش_ابي_وني_ذاكرة_مؤقتة_يكسيستس": "unicache.api.UniCache.exists",
    "ونيكاتش_دونلودير_جلب_دونلود_معلومات": "unicache.downloader.get_download_info",
    "ونيكاتش_دونلودير_دونلود": "unicache.downloader.download",
    "ونيكاتش_دونلودير_دونلود_خطأ": "unicache.downloader.DownloadError",
    "ونيكاتش_دونلودير_دونلود_ملف_فاست": "unicache.downloader.download_file_fast",
    "ونيكاتش_ذاكرة_مؤقتة_وتيلس_دونلود_إلى_ذاكرة_مؤقتة_كلي": "unicache.cache_utils.download_to_cache_cli",
    "ونيكاتش_ذاكرة_مؤقتة_وتيلس_دونلود_اند_ستور": "unicache.cache_utils.download_and_store",
    "ونيكاتش_كلي_جلب_ذاكرة_مؤقتة": "unicache.cli.get_cache",
    "ونيكاتش_كلي_سيتوب_سيجنال_هاندليرس": "unicache.cli.setup_signal_handlers",
    "ونيكاتش_كلي_فورمات_حجم": "unicache.cli.format_size",
    "ونيكاتش_كلي_مين": "unicache.cli.main",
}

UNICACHE_CONSTS = {
    "ونيكاتش_دونلودير_HF_ترانسفير_افيلابل": "unicache.downloader.HF_TRANSFER_AVAILABLE",
    "ونيكاتش_كلي_افتراضي_BLOCK_SIZE": "unicache.cli.DEFAULT_BLOCK_SIZE",
}

IMPORT_MODULES = ['unicache', 'unicache.api', 'unicache.cache_utils', 'unicache.cli', 'unicache.downloader']
IMPORT_CHECK = r"(?<![\w.])(?:unicache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNICACHE_HELP = [
    "# unicache - مكتبة unicache للغة APL",
]

_UNICACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unicache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNICACHE_CONSTS:
        return UNICACHE_CONSTS[word]
    if word in UNICACHE_FUNCS:
        return UNICACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNICACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNICACHE_TOKEN.sub(_unicache_replace, text)
