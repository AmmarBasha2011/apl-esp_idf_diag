# مكتبة esp_idf_diag للغة APL

مكتبة esp_idf_diag للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `esp_idf_diag`.

## التثبيت

```
عمار مكتبة تحميل esp_idf_diag
```

أو من داخل مشروعك:

```apl
استورد esp_idf_diag
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `esp_idf_diag`، فلازم تكون متسطبة:

```
pip install esp-idf-diag
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 32، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسب_يدف_دياج_دياج_استثناء_تب` | `esp_idf_diag.diag.exception_tb` | دالة |
| `يسب_يدف_دياج_دياج_استثناء_مسج` | `esp_idf_diag.diag.exception_msg` | دالة |
| `يسب_يدف_دياج_دياج_بروسيس_ريسيب` | `esp_idf_diag.diag.process_recipe` | دالة |
| `يسب_يدف_دياج_دياج_جلب_اوتبوت_مسار` | `esp_idf_diag.diag.get_output_path` | دالة |
| `يسب_يدف_دياج_دياج_جلب_بورج` | `esp_idf_diag.diag.get_purge` | دالة |
| `يسب_يدف_دياج_دياج_جلب_ريسيبيس` | `esp_idf_diag.diag.get_recipes` | دالة |
| `يسب_يدف_دياج_دياج_جلب_لاتيست_موديفيد_ملف` | `esp_idf_diag.diag.get_latest_modified_file` | دالة |
| `يسب_يدف_دياج_دياج_دبج` | `esp_idf_diag.diag.dbg` | دالة |
| `يسب_يدف_دياج_دياج_دي` | `esp_idf_diag.diag.die` | دالة |
| `يسب_يدف_دياج_دياج_ديف_ديرس` | `esp_idf_diag.diag.diff_dirs` | دالة |
| `يسب_يدف_دياج_دياج_ريداكت_فيليس` | `esp_idf_diag.diag.redact_files` | دالة |
| `يسب_يدف_دياج_دياج_سجل` | `esp_idf_diag.diag.log` | دالة |
| `يسب_يدف_دياج_دياج_سجل_ويث_استثناء` | `esp_idf_diag.diag.log_with_exception` | دالة |
| `يسب_يدف_دياج_دياج_ضبط_لوجير` | `esp_idf_diag.diag.set_logger` | دالة |
| `يسب_يدف_دياج_دياج_فاتال` | `esp_idf_diag.diag.fatal` | دالة |
| `يسب_يدف_دياج_دياج_فاليدات_بورج` | `esp_idf_diag.diag.validate_purge` | دالة |
| `يسب_يدف_دياج_دياج_فاليدات_ريسيب` | `esp_idf_diag.diag.validate_recipe` | دالة |
| `يسب_يدف_دياج_دياج_كلينوب` | `esp_idf_diag.diag.cleanup` | دالة |
| `يسب_يدف_دياج_دياج_كمد_إنشاء` | `esp_idf_diag.diag.cmd_create` | دالة |
| `يسب_يدف_دياج_دياج_كمد_اضمم` | `esp_idf_diag.diag.cmd_zip` | دالة |
| `يسب_يدف_دياج_دياج_كمد_تشيك` | `esp_idf_diag.diag.cmd_check` | دالة |
| `يسب_يدف_دياج_دياج_كمد_جلوب` | `esp_idf_diag.diag.cmd_glob` | دالة |
| `يسب_يدف_دياج_دياج_كمد_قائمة` | `esp_idf_diag.diag.cmd_list` | دالة |
| `يسب_يدف_دياج_دياج_كمد_ملف` | `esp_idf_diag.diag.cmd_file` | دالة |
| `يسب_يدف_دياج_دياج_كمد_يكسيك` | `esp_idf_diag.diag.cmd_exec` | دالة |
| `يسب_يدف_دياج_دياج_كمد_ينف` | `esp_idf_diag.diag.cmd_env` | دالة |
| `يسب_يدف_دياج_دياج_معلومات` | `esp_idf_diag.diag.info` | دالة |
| `يسب_يدف_دياج_دياج_مين` | `esp_idf_diag.diag.main` | دالة |
| `يسب_يدف_دياج_دياج_هينت` | `esp_idf_diag.diag.hint` | دالة |
| `يسب_يدف_دياج_دياج_وارن` | `esp_idf_diag.diag.warn` | دالة |
| `يسب_يدف_دياج_دياج_وبرينت` | `esp_idf_diag.diag.oprint` | دالة |
| `يسب_يدف_دياج_دياج_ير` | `esp_idf_diag.diag.err` | دالة |
| `يسب_يدف_دياج_دياج_LOG_DEBUG` | `esp_idf_diag.diag.LOG_DEBUG` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_ERROR` | `esp_idf_diag.diag.LOG_ERROR` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_FATAL` | `esp_idf_diag.diag.LOG_FATAL` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_HINT` | `esp_idf_diag.diag.LOG_HINT` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_HINTS` | `esp_idf_diag.diag.LOG_HINTS` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_INFO` | `esp_idf_diag.diag.LOG_INFO` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_LEVEL` | `esp_idf_diag.diag.LOG_LEVEL` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_بريفيكس` | `esp_idf_diag.diag.LOG_PREFIX` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_ستداوت` | `esp_idf_diag.diag.LOG_STDOUT` | ثابت |
| `يسب_يدف_دياج_دياج_LOG_وارنينج` | `esp_idf_diag.diag.LOG_WARNING` | ثابت |
