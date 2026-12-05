"""مولّد تلقائياً — مكتبة scrapbook لـ APL.

مكتبة scrapbook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scrapbook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCRAPBOOK_FUNCS = {
    "سكرابوك_ابي_اقرأ_نوتيبوك": "scrapbook.api.read_notebook",
    "سكرابوك_ابي_اقرأ_نوتيبوكس": "scrapbook.api.read_notebooks",
    "سكرابوك_ابي_جلوي": "scrapbook.api.glue",
    "سكرابوك_ستشيماس_سكراب_ستشيما": "scrapbook.schemas.scrap_schema",
    "سكرابوك_سكرابس_بيلود_إلى_سكراب": "scrapbook.scraps.payload_to_scrap",
    "سكرابوك_سكرابس_سكراب": "scrapbook.scraps.Scrap",
    "سكرابوك_سكرابس_سكراب_إلى_بيلود": "scrapbook.scraps.scrap_to_payload",
    "سكرابوك_سكرابس_سكرابس": "scrapbook.scraps.Scraps",
    "سكرابوك_موديلس_سكرابوك": "scrapbook.models.Scrapbook",
    "سكرابوك_موديلس_سكرابوك_سكرابس_ريبورت": "scrapbook.models.Scrapbook.scraps_report",
    "سكرابوك_موديلس_ميرج_ديكتس": "scrapbook.models.merge_dicts",
    "سكرابوك_موديلس_نوتيبوك": "scrapbook.models.Notebook",
    "سكرابوك_موديلس_نوتيبوك_انسخ": "scrapbook.models.Notebook.copy",
    "سكرابوك_موديلس_نوتيبوك_ريجلوي": "scrapbook.models.Notebook.reglue",
    "سكرابوك_وتيلس_ديبريكاتيد": "scrapbook.utils.deprecated",
    "سكرابوك_وتيلس_كيرنيل_ريكويريد": "scrapbook.utils.kernel_required",
    "سكرابوك_وتيلس_هل_كيرنيل": "scrapbook.utils.is_kernel",
    "سكرابوك_يكسيبتيونس_سكرابوك_استثناء": "scrapbook.exceptions.ScrapbookException",
    "سكرابوك_يكسيبتيونس_سكرابوك_بيانات_استثناء": "scrapbook.exceptions.ScrapbookDataException",
    "سكرابوك_يكسيبتيونس_سكرابوك_ميسينج_ينكودير": "scrapbook.exceptions.ScrapbookMissingEncoder",
    "سكرابوك_يكسيبتيونس_سكرابوك_ينفاليد_ينكودير": "scrapbook.exceptions.ScrapbookInvalidEncoder",
    "سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير": "scrapbook.encoders.PandasArrowDataframeEncoder",
    "سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_اسم": "scrapbook.encoders.PandasArrowDataframeEncoder.name",
    "سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_ديكود": "scrapbook.encoders.PandasArrowDataframeEncoder.decode",
    "سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_ينكود": "scrapbook.encoders.PandasArrowDataframeEncoder.encode",
    "سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_ينكودابل": "scrapbook.encoders.PandasArrowDataframeEncoder.encodable",
    "سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري": "scrapbook.encoders.DataEncoderRegistry",
    "سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ديتيرمين_ينكودير_اسم": "scrapbook.encoders.DataEncoderRegistry.determine_encoder_name",
    "سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ديريجيستير": "scrapbook.encoders.DataEncoderRegistry.deregister",
    "سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ديكود": "scrapbook.encoders.DataEncoderRegistry.decode",
    "سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ريجيستير": "scrapbook.encoders.DataEncoderRegistry.register",
    "سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ريسيت": "scrapbook.encoders.DataEncoderRegistry.reset",
    "سكرابوك_ينكوديرس_بيانات_ينكودير_ريجيستري_ينكود": "scrapbook.encoders.DataEncoderRegistry.encode",
    "سكرابوك_ينكوديرس_جسون_ينكودير": "scrapbook.encoders.JsonEncoder",
    "سكرابوك_ينكوديرس_جسون_ينكودير_اسم": "scrapbook.encoders.JsonEncoder.name",
    "سكرابوك_ينكوديرس_جسون_ينكودير_ديكود": "scrapbook.encoders.JsonEncoder.decode",
    "سكرابوك_ينكوديرس_جسون_ينكودير_ينكود": "scrapbook.encoders.JsonEncoder.encode",
    "سكرابوك_ينكوديرس_جسون_ينكودير_ينكودابل": "scrapbook.encoders.JsonEncoder.encodable",
    "سكرابوك_ينكوديرس_ديسبلي_ينكودير": "scrapbook.encoders.DisplayEncoder",
    "سكرابوك_ينكوديرس_ديسبلي_ينكودير_اسم": "scrapbook.encoders.DisplayEncoder.name",
    "سكرابوك_ينكوديرس_ديسبلي_ينكودير_ديكود": "scrapbook.encoders.DisplayEncoder.decode",
    "سكرابوك_ينكوديرس_ديسبلي_ينكودير_ينكود": "scrapbook.encoders.DisplayEncoder.encode",
    "سكرابوك_ينكوديرس_ديسبلي_ينكودير_ينكودابل": "scrapbook.encoders.DisplayEncoder.encodable",
    "سكرابوك_ينكوديرس_نص_ينكودير": "scrapbook.encoders.TextEncoder",
    "سكرابوك_ينكوديرس_نص_ينكودير_اسم": "scrapbook.encoders.TextEncoder.name",
    "سكرابوك_ينكوديرس_نص_ينكودير_ديكود": "scrapbook.encoders.TextEncoder.decode",
    "سكرابوك_ينكوديرس_نص_ينكودير_ينكود": "scrapbook.encoders.TextEncoder.encode",
    "سكرابوك_ينكوديرس_نص_ينكودير_ينكودابل": "scrapbook.encoders.TextEncoder.encodable",
}

SCRAPBOOK_CONSTS = {
    "سكرابوك_ابي_GLUE_بيلود_FMT": "scrapbook.api.GLUE_PAYLOAD_FMT",
    "سكرابوك_ستشيماس_GLUE_بيلود_FMT": "scrapbook.schemas.GLUE_PAYLOAD_FMT",
    "سكرابوك_ستشيماس_GLUE_بيلود_بريفيكس": "scrapbook.schemas.GLUE_PAYLOAD_PREFIX",
    "سكرابوك_ستشيماس_JSON_FILE_فيرسيون_REGEX": "scrapbook.schemas.JSON_FILE_VERSION_REGEX",
    "سكرابوك_ستشيماس_ريكورد_بيلود_بريفيكس": "scrapbook.schemas.RECORD_PAYLOAD_PREFIX",
    "سكرابوك_ستشيماس_لاتيست_SCRAP_فيرسيون": "scrapbook.schemas.LATEST_SCRAP_VERSION",
    "سكرابوك_سكرابس_لاتيست_SCRAP_فيرسيون": "scrapbook.scraps.LATEST_SCRAP_VERSION",
    "سكرابوك_موديلس_GLUE_بيلود_بريفيكس": "scrapbook.models.GLUE_PAYLOAD_PREFIX",
    "سكرابوك_موديلس_ريكورد_بيلود_بريفيكس": "scrapbook.models.RECORD_PAYLOAD_PREFIX",
    "سكرابوك_ينكوديرس_بانداس_ارو_داتافرام_ينكودير_ينكودير_NAME": "scrapbook.encoders.PandasArrowDataframeEncoder.ENCODER_NAME",
    "سكرابوك_ينكوديرس_جسون_ينكودير_ينكودير_NAME": "scrapbook.encoders.JsonEncoder.ENCODER_NAME",
    "سكرابوك_ينكوديرس_ديسبلي_ينكودير_ينكودير_NAME": "scrapbook.encoders.DisplayEncoder.ENCODER_NAME",
    "سكرابوك_ينكوديرس_نص_ينكودير_ينكودير_NAME": "scrapbook.encoders.TextEncoder.ENCODER_NAME",
}

IMPORT_MODULES = ['scrapbook', 'scrapbook.api', 'scrapbook.encoders', 'scrapbook.exceptions', 'scrapbook.models', 'scrapbook.schemas', 'scrapbook.scraps', 'scrapbook.utils']
IMPORT_CHECK = r"(?<![\w.])(?:scrapbook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCRAPBOOK_HELP = [
    "# scrapbook - مكتبة scrapbook للغة APL",
]

_SCRAPBOOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scrapbook_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCRAPBOOK_CONSTS:
        return SCRAPBOOK_CONSTS[word]
    if word in SCRAPBOOK_FUNCS:
        return SCRAPBOOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCRAPBOOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCRAPBOOK_TOKEN.sub(_scrapbook_replace, text)
