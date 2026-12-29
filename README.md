Last updated: 2026-12-06

# مكتبة civis للغة APL

مكتبة civis للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `civis`.

## التثبيت

```
عمار مكتبة تحميل civis
```

أو من داخل مشروعك:

```apl
استورد civis
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `civis`، فلازم تكون متسطبة:

```
pip install civis
```

## الكلمات اللي بتضيفها

**59 عنصراً عربياً** (الدوال: 53، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيفيس_أساس_افتح_سيسيون` | `civis.base.open_session` | دالة |
| `سيفيس_أساس_توستر_ورلجوين` | `civis.base.tostr_urljoin` | دالة |
| `سيفيس_أساس_جلب_أساس_ورل` | `civis.base.get_base_url` | دالة |
| `سيفيس_أساس_جلب_هيديرس` | `civis.base.get_headers` | دالة |
| `سيفيس_أساس_سيفيس_API_خطأ` | `civis.base.CivisAPIError` | دالة |
| `سيفيس_أساس_سيفيس_API_مفتاح_خطأ` | `civis.base.CivisAPIKeyError` | دالة |
| `سيفيس_أساس_سيفيس_اسينك_نتيجة_أساس` | `civis.base.CivisAsyncResultBase` | دالة |
| `سيفيس_أساس_سيفيس_جوب_فيلور` | `civis.base.CivisJobFailure` | دالة |
| `سيفيس_أساس_سيفيس_يمبورت_خطأ` | `civis.base.CivisImportError` | دالة |
| `سيفيس_أساس_يمبتي_نتيجة_خطأ` | `civis.base.EmptyResultError` | دالة |
| `سيفيس_أساس_يندبوينت` | `civis.base.Endpoint` | دالة |
| `سيفيس_باراليل_جوب_سوبميسيون_خطأ` | `civis.parallel.JobSubmissionError` | دالة |
| `سيفيس_باراليل_ماك_باكيند_تيمبلات_فاكتوري` | `civis.parallel.make_backend_template_factory` | دالة |
| `سيفيس_باراليل_ماك_باكيند_فاكتوري` | `civis.parallel.make_backend_factory` | دالة |
| `سيفيس_باراليل_ينفير_باكيند_فاكتوري` | `civis.parallel.infer_backend_factory` | دالة |
| `سيفيس_بولينج_بولابل_نتيجة` | `civis.polling.PollableResult` | دالة |
| `سيفيس_ريسبونس_باجيناتيد_ريسبونس` | `civis.response.PaginatedResponse` | دالة |
| `سيفيس_ريسبونس_باجيناتيد_ريسبونس_جسون` | `civis.response.PaginatedResponse.json` | دالة |
| `سيفيس_ريسبونس_جد` | `civis.response.find` | دالة |
| `سيفيس_ريسبونس_جد_واحد` | `civis.response.find_one` | دالة |
| `سيفيس_ريسبونس_ريسبونس` | `civis.response.Response` | دالة |
| `سيفيس_ريسبونس_ريسبونس_جسون` | `civis.response.Response.json` | دالة |
| `سيفيس_ريسبونس_ريسبونس_جلب` | `civis.response.Response.get` | دالة |
| `سيفيس_ريسبونس_ريسبونس_عناصر` | `civis.response.Response.items` | دالة |
| `سيفيس_ريسبونس_سيفيس_كلينت_خطأ` | `civis.response.CivisClientError` | دالة |
| `سيفيس_ريسبونس_سيفيس_يموتابل_ريسبونس_خطأ` | `civis.response.CivisImmutableResponseError` | دالة |
| `سيفيس_ريسبونس_قائمة_ريسبونس` | `civis.response.ListResponse` | دالة |
| `سيفيس_ريسبونس_قائمة_ريسبونس_جسون` | `civis.response.ListResponse.json` | دالة |
| `سيفيس_ريسبونس_كونفيرت_ريسبونس_بيانات_نوع` | `civis.response.convert_response_data_type` | دالة |
| `سيفيس_سيرفيك_كلينت_إلى_كاميلكاس` | `civis.service_client.to_camelcase` | دالة |
| `سيفيس_سيرفيك_كلينت_اوث_سيرفيك_سيسيون` | `civis.service_client.auth_service_session` | دالة |
| `سيفيس_سيرفيك_كلينت_بارس_سيرفيك_ابي_سبيك` | `civis.service_client.parse_service_api_spec` | دالة |
| `سيفيس_سيرفيك_كلينت_سيرفيك_كلينت` | `civis.service_client.ServiceClient` | دالة |
| `سيفيس_سيرفيك_كلينت_سيرفيك_كلينت_جلب_أساس_ورل` | `civis.service_client.ServiceClient.get_base_url` | دالة |
| `سيفيس_سيرفيك_كلينت_سيرفيك_كلينت_جلب_ابي_سبيك` | `civis.service_client.ServiceClient.get_api_spec` | دالة |
| `سيفيس_سيرفيك_كلينت_سيرفيك_كلينت_جينيرات_كلاسيس` | `civis.service_client.ServiceClient.generate_classes` | دالة |
| `سيفيس_سيرفيك_كلينت_سيرفيك_كلينت_جينيرات_كلاسيس_ميب_مخزّن` | `civis.service_client.ServiceClient.generate_classes_maybe_cached` | دالة |
| `سيفيس_سيرفيك_كلينت_سيرفيك_يندبوينت` | `civis.service_client.ServiceEndpoint` | دالة |
| `سيفيس_شغّل_جوبليب_فونك_مين` | `civis.run_joblib_func.main` | دالة |
| `سيفيس_شغّل_جوبليب_فونك_وركير_فونك` | `civis.run_joblib_func.worker_func` | دالة |
| `سيفيس_فوتوريس_سيفيس_فوتور` | `civis.futures.CivisFuture` | دالة |
| `سيفيس_فوتوريس_سيفيس_فوتور_اوتبوتس` | `civis.futures.CivisFuture.outputs` | دالة |
| `سيفيس_فوتوريس_سيفيس_فوتور_كانسيل` | `civis.futures.CivisFuture.cancel` | دالة |
| `سيفيس_فوتوريس_كوستوم_سكريبت_يكسيكوتور` | `civis.futures.CustomScriptExecutor` | دالة |
| `سيفيس_فوتوريس_كوستوم_سكريبت_يكسيكوتور_سوبميت` | `civis.futures.CustomScriptExecutor.submit` | دالة |
| `سيفيس_فوتوريس_كونتينير_فوتور` | `civis.futures.ContainerFuture` | دالة |
| `سيفيس_كلينت_API_كلينت` | `civis.client.APIClient` | دالة |
| `سيفيس_كلينت_API_كلينت_جلب_اوس_كريدينتيال_يد` | `civis.client.APIClient.get_aws_credential_id` | دالة |
| `سيفيس_كلينت_API_كلينت_جلب_تابل_يد` | `civis.client.APIClient.get_table_id` | دالة |
| `سيفيس_كلينت_API_كلينت_جلب_داتاباس_كريدينتيال_يد` | `civis.client.APIClient.get_database_credential_id` | دالة |
| `سيفيس_كلينت_API_كلينت_جلب_داتاباس_يد` | `civis.client.APIClient.get_database_id` | دالة |
| `سيفيس_كلينت_API_كلينت_جلب_ستوراج_هوست_يد` | `civis.client.APIClient.get_storage_host_id` | دالة |
| `سيفيس_لوجيرس_سيفيس_لوجير` | `civis.loggers.civis_logger` | دالة |
| `سيفيس_TYPE_تشيكينج` | `civis.TYPE_CHECKING` | ثابت |
| `سيفيس_أساس_افتراضي_API_يندبوينت` | `civis.base.DEFAULT_API_ENDPOINT` | ثابت |
| `سيفيس_أساس_افتراضي_USER_AGENT` | `civis.base.DEFAULT_USER_AGENT` | ثابت |
| `سيفيس_ريساورسيس_API_SPEC_PATH` | `civis.resources.API_SPEC_PATH` | ثابت |
| `سيفيس_ريساورسيس_مخزّن_SPEC_PATH` | `civis.resources.CACHED_SPEC_PATH` | ثابت |
| `سيفيس_كلينت_افتراضي_ريترينج_STR` | `civis.client.DEFAULT_RETRYING_STR` | ثابت |
