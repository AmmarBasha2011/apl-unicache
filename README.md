# مكتبة unicache للغة APL

مكتبة unicache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `unicache`.

## التثبيت

```
عمار مكتبة تحميل unicache
```

أو من داخل مشروعك:

```apl
استورد unicache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `unicache`، فلازم تكون متسطبة:

```
pip install unicache
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 28، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيكاتش_ابي_أضف_ملف` | `unicache.api.add_file` | دالة |
| `ونيكاتش_ابي_جلب_ملف` | `unicache.api.get_file` | دالة |
| `ونيكاتش_ابي_دونلود` | `unicache.api.download` | دالة |
| `ونيكاتش_ابي_دونلود_فيليد_خطأ` | `unicache.api.DownloadFailedError` | دالة |
| `ونيكاتش_ابي_ذاكرة_مؤقتة_إحصاءات` | `unicache.api.cache_stats` | دالة |
| `ونيكاتش_ابي_ملف_نوت_فاوند_خطأ` | `unicache.api.FileNotFoundError` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة` | `unicache.api.UniCache` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_أضف` | `unicache.api.UniCache.add` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_إحصاءات` | `unicache.api.UniCache.stats` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_احذف` | `unicache.api.UniCache.remove` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_انسخ_إلى` | `unicache.api.UniCache.copy_to` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_جلب` | `unicache.api.UniCache.get` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_خطأ` | `unicache.api.UniCacheError` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_دونلود` | `unicache.api.UniCache.download` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_دونلود_معلومات` | `unicache.api.UniCache.download_info` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_قائمة_فيليس` | `unicache.api.UniCache.list_files` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_كلينوب` | `unicache.api.UniCache.cleanup` | دالة |
| `ونيكاتش_ابي_وني_ذاكرة_مؤقتة_يكسيستس` | `unicache.api.UniCache.exists` | دالة |
| `ونيكاتش_دونلودير_جلب_دونلود_معلومات` | `unicache.downloader.get_download_info` | دالة |
| `ونيكاتش_دونلودير_دونلود` | `unicache.downloader.download` | دالة |
| `ونيكاتش_دونلودير_دونلود_خطأ` | `unicache.downloader.DownloadError` | دالة |
| `ونيكاتش_دونلودير_دونلود_ملف_فاست` | `unicache.downloader.download_file_fast` | دالة |
| `ونيكاتش_ذاكرة_مؤقتة_وتيلس_دونلود_إلى_ذاكرة_مؤقتة_كلي` | `unicache.cache_utils.download_to_cache_cli` | دالة |
| `ونيكاتش_ذاكرة_مؤقتة_وتيلس_دونلود_اند_ستور` | `unicache.cache_utils.download_and_store` | دالة |
| `ونيكاتش_كلي_جلب_ذاكرة_مؤقتة` | `unicache.cli.get_cache` | دالة |
| `ونيكاتش_كلي_سيتوب_سيجنال_هاندليرس` | `unicache.cli.setup_signal_handlers` | دالة |
| `ونيكاتش_كلي_فورمات_حجم` | `unicache.cli.format_size` | دالة |
| `ونيكاتش_كلي_مين` | `unicache.cli.main` | دالة |
| `ونيكاتش_دونلودير_HF_ترانسفير_افيلابل` | `unicache.downloader.HF_TRANSFER_AVAILABLE` | ثابت |
| `ونيكاتش_كلي_افتراضي_BLOCK_SIZE` | `unicache.cli.DEFAULT_BLOCK_SIZE` | ثابت |
