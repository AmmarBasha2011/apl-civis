"""مولّد تلقائياً — مكتبة civis لـ APL.

مكتبة civis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية civis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CIVIS_FUNCS = {
    "سيفيس_أساس_افتح_سيسيون": "civis.base.open_session",
    "سيفيس_أساس_توستر_ورلجوين": "civis.base.tostr_urljoin",
    "سيفيس_أساس_جلب_أساس_ورل": "civis.base.get_base_url",
    "سيفيس_أساس_جلب_هيديرس": "civis.base.get_headers",
    "سيفيس_أساس_سيفيس_API_خطأ": "civis.base.CivisAPIError",
    "سيفيس_أساس_سيفيس_API_مفتاح_خطأ": "civis.base.CivisAPIKeyError",
    "سيفيس_أساس_سيفيس_اسينك_نتيجة_أساس": "civis.base.CivisAsyncResultBase",
    "سيفيس_أساس_سيفيس_جوب_فيلور": "civis.base.CivisJobFailure",
    "سيفيس_أساس_سيفيس_يمبورت_خطأ": "civis.base.CivisImportError",
    "سيفيس_أساس_يمبتي_نتيجة_خطأ": "civis.base.EmptyResultError",
    "سيفيس_أساس_يندبوينت": "civis.base.Endpoint",
    "سيفيس_باراليل_جوب_سوبميسيون_خطأ": "civis.parallel.JobSubmissionError",
    "سيفيس_باراليل_ماك_باكيند_تيمبلات_فاكتوري": "civis.parallel.make_backend_template_factory",
    "سيفيس_باراليل_ماك_باكيند_فاكتوري": "civis.parallel.make_backend_factory",
    "سيفيس_باراليل_ينفير_باكيند_فاكتوري": "civis.parallel.infer_backend_factory",
    "سيفيس_بولينج_بولابل_نتيجة": "civis.polling.PollableResult",
    "سيفيس_ريسبونس_باجيناتيد_ريسبونس": "civis.response.PaginatedResponse",
    "سيفيس_ريسبونس_باجيناتيد_ريسبونس_جسون": "civis.response.PaginatedResponse.json",
    "سيفيس_ريسبونس_جد": "civis.response.find",
    "سيفيس_ريسبونس_جد_واحد": "civis.response.find_one",
    "سيفيس_ريسبونس_ريسبونس": "civis.response.Response",
    "سيفيس_ريسبونس_ريسبونس_جسون": "civis.response.Response.json",
    "سيفيس_ريسبونس_ريسبونس_جلب": "civis.response.Response.get",
    "سيفيس_ريسبونس_ريسبونس_عناصر": "civis.response.Response.items",
    "سيفيس_ريسبونس_سيفيس_كلينت_خطأ": "civis.response.CivisClientError",
    "سيفيس_ريسبونس_سيفيس_يموتابل_ريسبونس_خطأ": "civis.response.CivisImmutableResponseError",
    "سيفيس_ريسبونس_قائمة_ريسبونس": "civis.response.ListResponse",
    "سيفيس_ريسبونس_قائمة_ريسبونس_جسون": "civis.response.ListResponse.json",
    "سيفيس_ريسبونس_كونفيرت_ريسبونس_بيانات_نوع": "civis.response.convert_response_data_type",
    "سيفيس_سيرفيك_كلينت_إلى_كاميلكاس": "civis.service_client.to_camelcase",
    "سيفيس_سيرفيك_كلينت_اوث_سيرفيك_سيسيون": "civis.service_client.auth_service_session",
    "سيفيس_سيرفيك_كلينت_بارس_سيرفيك_ابي_سبيك": "civis.service_client.parse_service_api_spec",
    "سيفيس_سيرفيك_كلينت_سيرفيك_كلينت": "civis.service_client.ServiceClient",
    "سيفيس_سيرفيك_كلينت_سيرفيك_كلينت_جلب_أساس_ورل": "civis.service_client.ServiceClient.get_base_url",
    "سيفيس_سيرفيك_كلينت_سيرفيك_كلينت_جلب_ابي_سبيك": "civis.service_client.ServiceClient.get_api_spec",
    "سيفيس_سيرفيك_كلينت_سيرفيك_كلينت_جينيرات_كلاسيس": "civis.service_client.ServiceClient.generate_classes",
    "سيفيس_سيرفيك_كلينت_سيرفيك_كلينت_جينيرات_كلاسيس_ميب_مخزّن": "civis.service_client.ServiceClient.generate_classes_maybe_cached",
    "سيفيس_سيرفيك_كلينت_سيرفيك_يندبوينت": "civis.service_client.ServiceEndpoint",
    "سيفيس_شغّل_جوبليب_فونك_مين": "civis.run_joblib_func.main",
    "سيفيس_شغّل_جوبليب_فونك_وركير_فونك": "civis.run_joblib_func.worker_func",
    "سيفيس_فوتوريس_سيفيس_فوتور": "civis.futures.CivisFuture",
    "سيفيس_فوتوريس_سيفيس_فوتور_اوتبوتس": "civis.futures.CivisFuture.outputs",
    "سيفيس_فوتوريس_سيفيس_فوتور_كانسيل": "civis.futures.CivisFuture.cancel",
    "سيفيس_فوتوريس_كوستوم_سكريبت_يكسيكوتور": "civis.futures.CustomScriptExecutor",
    "سيفيس_فوتوريس_كوستوم_سكريبت_يكسيكوتور_سوبميت": "civis.futures.CustomScriptExecutor.submit",
    "سيفيس_فوتوريس_كونتينير_فوتور": "civis.futures.ContainerFuture",
    "سيفيس_كلينت_API_كلينت": "civis.client.APIClient",
    "سيفيس_كلينت_API_كلينت_جلب_اوس_كريدينتيال_يد": "civis.client.APIClient.get_aws_credential_id",
    "سيفيس_كلينت_API_كلينت_جلب_تابل_يد": "civis.client.APIClient.get_table_id",
    "سيفيس_كلينت_API_كلينت_جلب_داتاباس_كريدينتيال_يد": "civis.client.APIClient.get_database_credential_id",
    "سيفيس_كلينت_API_كلينت_جلب_داتاباس_يد": "civis.client.APIClient.get_database_id",
    "سيفيس_كلينت_API_كلينت_جلب_ستوراج_هوست_يد": "civis.client.APIClient.get_storage_host_id",
    "سيفيس_لوجيرس_سيفيس_لوجير": "civis.loggers.civis_logger",
}

CIVIS_CONSTS = {
    "سيفيس_TYPE_تشيكينج": "civis.TYPE_CHECKING",
    "سيفيس_أساس_افتراضي_API_يندبوينت": "civis.base.DEFAULT_API_ENDPOINT",
    "سيفيس_أساس_افتراضي_USER_AGENT": "civis.base.DEFAULT_USER_AGENT",
    "سيفيس_ريساورسيس_API_SPEC_PATH": "civis.resources.API_SPEC_PATH",
    "سيفيس_ريساورسيس_مخزّن_SPEC_PATH": "civis.resources.CACHED_SPEC_PATH",
    "سيفيس_كلينت_افتراضي_ريترينج_STR": "civis.client.DEFAULT_RETRYING_STR",
}

IMPORT_MODULES = ['civis', 'civis.base', 'civis.client', 'civis.futures', 'civis.loggers', 'civis.parallel', 'civis.polling', 'civis.resources', 'civis.response', 'civis.run_joblib_func', 'civis.service_client']
IMPORT_CHECK = r"(?<![\w.])(?:civis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CIVIS_HELP = [
    "# civis - مكتبة civis للغة APL",
]

_CIVIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _civis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CIVIS_CONSTS:
        return CIVIS_CONSTS[word]
    if word in CIVIS_FUNCS:
        return CIVIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CIVIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CIVIS_TOKEN.sub(_civis_replace, text)
