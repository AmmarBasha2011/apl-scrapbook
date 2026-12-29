Last updated: 2026-12-05

# مكتبة scrapbook للغة APL

مكتبة scrapbook للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scrapbook`.

## التثبيت

```
عمار مكتبة تحميل scrapbook
```

أو من داخل مشروعك:

```apl
استورد scrapbook
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scrapbook`، فلازم تكون متسطبة:

```
pip install scrapbook
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 48، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكرابوك_ابي_اقرأ_نوتيبوك` | `scrapbook.api.read_notebook` | دالة |
| `سكرابوك_ابي_اقرأ_نوتيبوكس` | `scrapbook.api.read_notebooks` | دالة |
| `سكرابوك_ابي_جلوي` | `scrapbook.api.glue` | دالة |
| `سكرابوك_ستشيماس_سكراب_ستشيما` | `scrapbook.schemas.scrap_schema` | دالة |
| `سكرابوك_سكرابس_بيلود_إلى_سكراب` | `scrapbook.scraps.payload_to_scrap` | دالة |
| `سكرابوك_سكرابس_سكراب` | `scrapbook.scraps.Scrap` | دالة |
| `سكرابوك_سكرابس_سكراب_إلى_بيلود` | `scrapbook.scraps.scrap_to_payload` | دالة |
| `سكرابوك_سكرابس_سكرابس` | `scrapbook.scraps.Scraps` | دالة |
| `سكرابوك_موديلس_سكرابوك` | `scrapbook.models.Scrapbook` | دالة |
| `سكرابوك_موديلس_سكرابوك_سكرابس_ريبورت` | `scrapbook.models.Scrapbook.scraps_report` | دالة |
| `سكرابوك_موديلس_ميرج_ديكتس` | `scrapbook.models.merge_dicts` | دالة |
| `سكرابوك_موديلس_نوتيبوك` | `scrapbook.models.Notebook` | دالة |
| `سكرابوك_موديلس_نوتيبوك_انسخ` | `scrapbook.models.Notebook.copy` | دالة |
| `سكرابوك_موديلس_نوتيبوك_ريجلوي` | `scrapbook.models.Notebook.reglue` | دالة |
| `سكرابوك_وتيلس_ديبريكاتيد` | `scrapbook.utils.deprecated` | دالة |
| `سكرابوك_وتيلس_كيرنيل_ريكويريد` | `scrapbook.utils.kernel_required` | دالة |
| `سكرابوك_وتيلس_هل_كيرنيل` | `scrapbook.utils.is_kernel` | دالة |
| `سكرابوك_يكسيبتيونس_سكرابوك_استثناء` | `scrapbook.exceptions.ScrapbookException` | دالة |
| `سكرابوك_يكسيبتيونس_سكرابوك_بيانات_استثناء` | `scrapbook.exceptions.ScrapbookDataException` | دالة |
| `سكرابوك_يكسيبتيونس_سكرابوك_ميسينج_ينكودير` | `scrapbook.exceptions.ScrapbookMissingEncoder` | دالة |
| `سكرابوك_يكسيبتيونس_سكرابوك_ينفاليد_ينكودير` | `scrapbook.exceptions.ScrapbookInvalidEncoder` | دالة |
| `سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير` | `scrapbook.encoders.PandasArrowDataframeEncoder` | دالة |
| `سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_اسم` | `scrapbook.encoders.PandasArrowDataframeEncoder.name` | دالة |
| `سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_ديكود` | `scrapbook.encoders.PandasArrowDataframeEncoder.decode` | دالة |
| `سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_ينكود` | `scrapbook.encoders.PandasArrowDataframeEncoder.encode` | دالة |
| `سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_ينكودابل` | `scrapbook.encoders.PandasArrowDataframeEncoder.encodable` | دالة |
| `سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري` | `scrapbook.encoders.DataEncoderRegistry` | دالة |
| `سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ديتيرمين_ينكودير_اسم` | `scrapbook.encoders.DataEncoderRegistry.determine_encoder_name` | دالة |
| `سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ديريجيستير` | `scrapbook.encoders.DataEncoderRegistry.deregister` | دالة |
| `سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ديكود` | `scrapbook.encoders.DataEncoderRegistry.decode` | دالة |
| `سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ريجيستير` | `scrapbook.encoders.DataEncoderRegistry.register` | دالة |
| `سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ريسيت` | `scrapbook.encoders.DataEncoderRegistry.reset` | دالة |
| `سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ينكود` | `scrapbook.encoders.DataEncoderRegistry.encode` | دالة |
| `سكرابوك_ينكوديرس_جسون_ينكودير` | `scrapbook.encoders.JsonEncoder` | دالة |
| `سكرابوك_ينكوديرس_جسون_ينكودير_اسم` | `scrapbook.encoders.JsonEncoder.name` | دالة |
| `سكرابوك_ينكوديرس_جسون_ينكودير_ديكود` | `scrapbook.encoders.JsonEncoder.decode` | دالة |
| `سكرابوك_ينكوديرس_جسون_ينكودير_ينكود` | `scrapbook.encoders.JsonEncoder.encode` | دالة |
| `سكرابوك_ينكوديرس_جسون_ينكودير_ينكودابل` | `scrapbook.encoders.JsonEncoder.encodable` | دالة |
| `سكرابوك_ينكوديرس_ديسبلي_ينكودير` | `scrapbook.encoders.DisplayEncoder` | دالة |
| `سكرابوك_ينكوديرس_ديسبلي_ينكودير_اسم` | `scrapbook.encoders.DisplayEncoder.name` | دالة |
| `سكرابوك_ينكوديرس_ديسبلي_ينكودير_ديكود` | `scrapbook.encoders.DisplayEncoder.decode` | دالة |
| `سكرابوك_ينكوديرس_ديسبلي_ينكودير_ينكود` | `scrapbook.encoders.DisplayEncoder.encode` | دالة |
| `سكرابوك_ينكوديرس_ديسبلي_ينكودير_ينكودابل` | `scrapbook.encoders.DisplayEncoder.encodable` | دالة |
| `سكرابوك_ينكوديرس_نص_ينكودير` | `scrapbook.encoders.TextEncoder` | دالة |
| `سكرابوك_ينكوديرس_نص_ينكودير_اسم` | `scrapbook.encoders.TextEncoder.name` | دالة |
| `سكرابوك_ينكوديرس_نص_ينكودير_ديكود` | `scrapbook.encoders.TextEncoder.decode` | دالة |
| `سكرابوك_ينكوديرس_نص_ينكودير_ينكود` | `scrapbook.encoders.TextEncoder.encode` | دالة |
| `سكرابوك_ينكوديرس_نص_ينكودير_ينكودابل` | `scrapbook.encoders.TextEncoder.encodable` | دالة |
| `سكرابوك_ابي_GLUE_بيلود_FMT` | `scrapbook.api.GLUE_PAYLOAD_FMT` | ثابت |
| `سكرابوك_ستشيماس_GLUE_بيلود_FMT` | `scrapbook.schemas.GLUE_PAYLOAD_FMT` | ثابت |
| `سكرابوك_ستشيماس_GLUE_بيلود_بريفيكس` | `scrapbook.schemas.GLUE_PAYLOAD_PREFIX` | ثابت |
| `سكرابوك_ستشيماس_JSON_FILE_فيرسيون_REGEX` | `scrapbook.schemas.JSON_FILE_VERSION_REGEX` | ثابت |
| `سكرابوك_ستشيماس_ريكورد_بيلود_بريفيكس` | `scrapbook.schemas.RECORD_PAYLOAD_PREFIX` | ثابت |
| `سكرابوك_ستشيماس_لاتيست_SCRAP_فيرسيون` | `scrapbook.schemas.LATEST_SCRAP_VERSION` | ثابت |
| `سكرابوك_سكرابس_لاتيست_SCRAP_فيرسيون` | `scrapbook.scraps.LATEST_SCRAP_VERSION` | ثابت |
| `سكرابوك_موديلس_GLUE_بيلود_بريفيكس` | `scrapbook.models.GLUE_PAYLOAD_PREFIX` | ثابت |
| `سكرابوك_موديلس_ريكورد_بيلود_بريفيكس` | `scrapbook.models.RECORD_PAYLOAD_PREFIX` | ثابت |
| `سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_ينكودير_NAME` | `scrapbook.encoders.PandasArrowDataframeEncoder.ENCODER_NAME` | ثابت |
| `سكرابوك_ينكوديرس_جسون_ينكودير_ينكودير_NAME` | `scrapbook.encoders.JsonEncoder.ENCODER_NAME` | ثابت |
| `سكرابوك_ينكوديرس_ديسبلي_ينكودير_ينكودير_NAME` | `scrapbook.encoders.DisplayEncoder.ENCODER_NAME` | ثابت |
| `سكرابوك_ينكوديرس_نص_ينكودير_ينكودير_NAME` | `scrapbook.encoders.TextEncoder.ENCODER_NAME` | ثابت |
