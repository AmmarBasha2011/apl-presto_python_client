Last updated: 2026-12-04

# مكتبة presto_python_client للغة APL

مكتبة prestodb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prestodb`.

## التثبيت

```
عمار مكتبة تحميل presto_python_client
```

أو من داخل مشروعك:

```apl
استورد prestodb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prestodb`، فلازم تكون متسطبة:

```
pip install presto-python-client
```

## الكلمات اللي بتضيفها

**125 عنصراً عربياً** (الدوال: 91، الثوابت: 34).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريستودب_اوث_اوثينتيكاتيون` | `prestodb.auth.Authentication` | دالة |
| `بريستودب_اوث_اوثينتيكاتيون_جلب_يكسيبتيونس` | `prestodb.auth.Authentication.get_exceptions` | دالة |
| `بريستودب_اوث_اوثينتيكاتيون_سيتوب` | `prestodb.auth.Authentication.setup` | دالة |
| `بريستودب_اوث_اوثينتيكاتيون_ضبط_كلينت_سيسيون` | `prestodb.auth.Authentication.set_client_session` | دالة |
| `بريستودب_اوث_اوثينتيكاتيون_ضبط_هتب_سيسيون` | `prestodb.auth.Authentication.set_http_session` | دالة |
| `بريستودب_اوث_اوثينتيكاتيون_هاندل_ير` | `prestodb.auth.Authentication.handle_err` | دالة |
| `بريستودب_اوث_باسيك_اوثينتيكاتيون` | `prestodb.auth.BasicAuthentication` | دالة |
| `بريستودب_اوث_باسيك_اوثينتيكاتيون_جلب_يكسيبتيونس` | `prestodb.auth.BasicAuthentication.get_exceptions` | دالة |
| `بريستودب_اوث_باسيك_اوثينتيكاتيون_سيتوب` | `prestodb.auth.BasicAuthentication.setup` | دالة |
| `بريستودب_اوث_باسيك_اوثينتيكاتيون_ضبط_كلينت_سيسيون` | `prestodb.auth.BasicAuthentication.set_client_session` | دالة |
| `بريستودب_اوث_باسيك_اوثينتيكاتيون_ضبط_هتب_سيسيون` | `prestodb.auth.BasicAuthentication.set_http_session` | دالة |
| `بريستودب_اوث_باسيك_اوثينتيكاتيون_هاندل_خطأ` | `prestodb.auth.BasicAuthentication.handle_error` | دالة |
| `بريستودب_اوث_كيربيروس_اوثينتيكاتيون` | `prestodb.auth.KerberosAuthentication` | دالة |
| `بريستودب_اوث_كيربيروس_اوثينتيكاتيون_جلب_يكسيبتيونس` | `prestodb.auth.KerberosAuthentication.get_exceptions` | دالة |
| `بريستودب_اوث_كيربيروس_اوثينتيكاتيون_سيتوب` | `prestodb.auth.KerberosAuthentication.setup` | دالة |
| `بريستودب_اوث_كيربيروس_اوثينتيكاتيون_ضبط_كلينت_سيسيون` | `prestodb.auth.KerberosAuthentication.set_client_session` | دالة |
| `بريستودب_اوث_كيربيروس_اوثينتيكاتيون_ضبط_هتب_سيسيون` | `prestodb.auth.KerberosAuthentication.set_http_session` | دالة |
| `بريستودب_اوث_كيربيروس_اوثينتيكاتيون_هاندل_خطأ` | `prestodb.auth.KerberosAuthentication.handle_error` | دالة |
| `بريستودب_ترانساكتيون_ترانساكتيون` | `prestodb.transaction.Transaction` | دالة |
| `بريستودب_ترانساكتيون_ترانساكتيون_بداية` | `prestodb.transaction.Transaction.begin` | دالة |
| `بريستودب_ترانساكتيون_ترانساكتيون_رولباك` | `prestodb.transaction.Transaction.rollback` | دالة |
| `بريستودب_ترانساكتيون_ترانساكتيون_كوميت` | `prestodb.transaction.Transaction.commit` | دالة |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل` | `prestodb.transaction.IsolationLevel` | دالة |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل_تشيك` | `prestodb.transaction.IsolationLevel.check` | دالة |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل_قيم` | `prestodb.transaction.IsolationLevel.values` | دالة |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل_ليفيلس` | `prestodb.transaction.IsolationLevel.levels` | دالة |
| `بريستودب_دبابي_DBAPI_نوع_وبجيكت` | `prestodb.dbapi.DBAPITypeObject` | دالة |
| `بريستودب_دبابي_بيناري` | `prestodb.dbapi.Binary` | دالة |
| `بريستودب_دبابي_كورسور` | `prestodb.dbapi.Cursor` | دالة |
| `بريستودب_دبابي_كورسور_أغلق` | `prestodb.dbapi.Cursor.close` | دالة |
| `بريستودب_دبابي_كورسور_جينال` | `prestodb.dbapi.Cursor.genall` | دالة |
| `بريستودب_دبابي_كورسور_سيتاوتبوتسيز` | `prestodb.dbapi.Cursor.setoutputsize` | دالة |
| `بريستودب_دبابي_كورسور_سيتينبوتسيزيس` | `prestodb.dbapi.Cursor.setinputsizes` | دالة |
| `بريستودب_دبابي_كورسور_فيتشال` | `prestodb.dbapi.Cursor.fetchall` | دالة |
| `بريستودب_دبابي_كورسور_فيتشماني` | `prestodb.dbapi.Cursor.fetchmany` | دالة |
| `بريستودب_دبابي_كورسور_فيتشون` | `prestodb.dbapi.Cursor.fetchone` | دالة |
| `بريستودب_دبابي_كورسور_كانسيل` | `prestodb.dbapi.Cursor.cancel` | دالة |
| `بريستودب_دبابي_كورسور_يكسيكوت` | `prestodb.dbapi.Cursor.execute` | دالة |
| `بريستودب_دبابي_كورسور_يكسيكوتيماني` | `prestodb.dbapi.Cursor.executemany` | دالة |
| `بريستودب_دبابي_كونيكت` | `prestodb.dbapi.connect` | دالة |
| `بريستودب_دبابي_كونيكتيون` | `prestodb.dbapi.Connection` | دالة |
| `بريستودب_دبابي_كونيكتيون_أغلق` | `prestodb.dbapi.Connection.close` | دالة |
| `بريستودب_دبابي_كونيكتيون_بدء_ترانساكتيون` | `prestodb.dbapi.Connection.start_transaction` | دالة |
| `بريستودب_دبابي_كونيكتيون_رولباك` | `prestodb.dbapi.Connection.rollback` | دالة |
| `بريستودب_دبابي_كونيكتيون_كورسور` | `prestodb.dbapi.Connection.cursor` | دالة |
| `بريستودب_دبابي_كونيكتيون_كوميت` | `prestodb.dbapi.Connection.commit` | دالة |
| `بريستودب_دبابي_وقت_فروم_تيكس` | `prestodb.dbapi.TimeFromTicks` | دالة |
| `بريستودب_ريديريكت_جاتيوي_ريديريكت_هاندلير` | `prestodb.redirect.GatewayRedirectHandler` | دالة |
| `بريستودب_ريديريكت_جاتيوي_ريديريكت_هاندلير_هاندل` | `prestodb.redirect.GatewayRedirectHandler.handle` | دالة |
| `بريستودب_ريديريكت_ريديريكت_هاندلير` | `prestodb.redirect.RedirectHandler` | دالة |
| `بريستودب_ريديريكت_ريديريكت_هاندلير_هاندل` | `prestodb.redirect.RedirectHandler.handle` | دالة |
| `بريستودب_كلينت_بريستو_ريكويست` | `prestodb.client.PrestoRequest` | دالة |
| `بريستودب_كلينت_بريستو_ريكويست_احذف` | `prestodb.client.PrestoRequest.delete` | دالة |
| `بريستودب_كلينت_بريستو_ريكويست_بروسيس` | `prestodb.client.PrestoRequest.process` | دالة |
| `بريستودب_كلينت_بريستو_ريكويست_بوست` | `prestodb.client.PrestoRequest.post` | دالة |
| `بريستودب_كلينت_بريستو_ريكويست_جلب` | `prestodb.client.PrestoRequest.get` | دالة |
| `بريستودب_كلينت_بريستو_ريكويست_جلب_وث_توكين` | `prestodb.client.PrestoRequest.get_oauth_token` | دالة |
| `بريستودب_كلينت_بريستو_ريكويست_جلب_ورل` | `prestodb.client.PrestoRequest.get_url` | دالة |
| `بريستودب_كلينت_بريستو_ريكويست_ريس_ريسبونس_خطأ` | `prestodb.client.PrestoRequest.raise_response_error` | دالة |
| `بريستودب_كلينت_بريستو_ستاتوس` | `prestodb.client.PrestoStatus` | دالة |
| `بريستودب_كلينت_بريستو_كويري` | `prestodb.client.PrestoQuery` | دالة |
| `بريستودب_كلينت_بريستو_كويري_فيتش` | `prestodb.client.PrestoQuery.fetch` | دالة |
| `بريستودب_كلينت_بريستو_كويري_كانسيل` | `prestodb.client.PrestoQuery.cancel` | دالة |
| `بريستودب_كلينت_بريستو_كويري_هل_فينيشيد` | `prestodb.client.PrestoQuery.is_finished` | دالة |
| `بريستودب_كلينت_بريستو_كويري_يكسيكوت` | `prestodb.client.PrestoQuery.execute` | دالة |
| `بريستودب_كلينت_بريستو_نتيجة` | `prestodb.client.PrestoResult` | دالة |
| `بريستودب_كلينت_جلب_سيسيون_بروبيرتي_قيم` | `prestodb.client.get_session_property_values` | دالة |
| `بريستودب_كلينت_جلب_هيدير_قيم` | `prestodb.client.get_header_values` | دالة |
| `بريستودب_كلينت_كلينت_سيسيون` | `prestodb.client.ClientSession` | دالة |
| `بريستودب_يكسيبتيونس_إعادة_محاولة_ويث` | `prestodb.exceptions.retry_with` | دالة |
| `بريستودب_يكسيبتيونس_إعادة_محاولة_ويث_أسّي_باكوف` | `prestodb.exceptions.RetryWithExponentialBackoff` | دالة |
| `بريستودب_يكسيبتيونس_إعادة_محاولة_ويث_أسّي_باكوف_إعادة_محاولة` | `prestodb.exceptions.RetryWithExponentialBackoff.retry` | دالة |
| `بريستودب_يكسيبتيونس_بروجرامينج_خطأ` | `prestodb.exceptions.ProgrammingError` | دالة |
| `بريستودب_يكسيبتيونس_بريستو_خطأ` | `prestodb.exceptions.PrestoError` | دالة |
| `بريستودب_يكسيبتيونس_بريستو_كويري_خطأ` | `prestodb.exceptions.PrestoQueryError` | دالة |
| `بريستودب_يكسيبتيونس_بريستو_وسير_خطأ` | `prestodb.exceptions.PrestoUserError` | دالة |
| `بريستودب_يكسيبتيونس_بريستو_يكستيرنال_خطأ` | `prestodb.exceptions.PrestoExternalError` | دالة |
| `بريستودب_يكسيبتيونس_بريستو_ينتيرنال_خطأ` | `prestodb.exceptions.PrestoInternalError` | دالة |
| `بريستودب_يكسيبتيونس_بيانات_خطأ` | `prestodb.exceptions.DataError` | دالة |
| `بريستودب_يكسيبتيونس_تأخير_أسّي` | `prestodb.exceptions.DelayExponential` | دالة |
| `بريستودب_يكسيبتيونس_خطأ` | `prestodb.exceptions.Error` | دالة |
| `بريستودب_يكسيبتيونس_داتاباس_خطأ` | `prestodb.exceptions.DatabaseError` | دالة |
| `بريستودب_يكسيبتيونس_مهلة_خطأ` | `prestodb.exceptions.TimeoutError` | دالة |
| `بريستودب_يكسيبتيونس_نوت_سوبورتيد_خطأ` | `prestodb.exceptions.NotSupportedError` | دالة |
| `بريستودب_يكسيبتيونس_هتب_503_خطأ` | `prestodb.exceptions.Http503Error` | دالة |
| `بريستودب_يكسيبتيونس_هتب_خطأ` | `prestodb.exceptions.HttpError` | دالة |
| `بريستودب_يكسيبتيونس_وارنينج` | `prestodb.exceptions.Warning` | دالة |
| `بريستودب_يكسيبتيونس_وبيراتيونال_خطأ` | `prestodb.exceptions.OperationalError` | دالة |
| `بريستودب_يكسيبتيونس_ينتيجريتي_خطأ` | `prestodb.exceptions.IntegrityError` | دالة |
| `بريستودب_يكسيبتيونس_ينتيرفاك_خطأ` | `prestodb.exceptions.InterfaceError` | دالة |
| `بريستودب_يكسيبتيونس_ينتيرنال_خطأ` | `prestodb.exceptions.InternalError` | دالة |
| `بريستودب_ترانساكتيون_NO_ترانساكتيون` | `prestodb.transaction.NO_TRANSACTION` | ثابت |
| `بريستودب_ترانساكتيون_START_ترانساكتيون` | `prestodb.transaction.START_TRANSACTION` | ثابت |
| `بريستودب_ترانساكتيون_رولباك` | `prestodb.transaction.ROLLBACK` | ثابت |
| `بريستودب_ترانساكتيون_كوميت` | `prestodb.transaction.COMMIT` | ثابت |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل_READ_كوميتيد` | `prestodb.transaction.IsolationLevel.READ_COMMITTED` | ثابت |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل_READ_ونكوميتيد` | `prestodb.transaction.IsolationLevel.READ_UNCOMMITTED` | ثابت |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل_اوتوكوميت` | `prestodb.transaction.IsolationLevel.AUTOCOMMIT` | ثابت |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل_ريبيتابل_READ` | `prestodb.transaction.IsolationLevel.REPEATABLE_READ` | ثابت |
| `بريستودب_ترانساكتيون_يسولاتيون_ليفيل_سيرياليزابل` | `prestodb.transaction.IsolationLevel.SERIALIZABLE` | ثابت |
| `بريستودب_دبابي_NO_ترانساكتيون` | `prestodb.dbapi.NO_TRANSACTION` | ثابت |
| `بريستودب_كلينت_MAX_محاولات` | `prestodb.client.MAX_ATTEMPTS` | ثابت |
| `بريستودب_كلينت_NO_ترانساكتيون` | `prestodb.client.NO_TRANSACTION` | ثابت |
| `بريستودب_كونستانتس_GCS_READ_ONLY` | `prestodb.constants.GCS_READ_ONLY` | ثابت |
| `بريستودب_كونستانتس_GCS_كريدينتيالس_OAUTH_TOKEN_KEY` | `prestodb.constants.GCS_CREDENTIALS_OAUTH_TOKEN_KEY` | ثابت |
| `بريستودب_كونستانتس_HTTP` | `prestodb.constants.HTTP` | ثابت |
| `بريستودب_كونستانتس_HTTPS` | `prestodb.constants.HTTPS` | ثابت |
| `بريستودب_كونستانتس_URL_ستاتيمينت_PATH` | `prestodb.constants.URL_STATEMENT_PATH` | ثابت |
| `بريستودب_كونستانتس_افتراضي_MAX_محاولات` | `prestodb.constants.DEFAULT_MAX_ATTEMPTS` | ثابت |
| `بريستودب_كونستانتس_افتراضي_PORT` | `prestodb.constants.DEFAULT_PORT` | ثابت |
| `بريستودب_كونستانتس_افتراضي_ريكويست_مهلة` | `prestodb.constants.DEFAULT_REQUEST_TIMEOUT` | ثابت |
| `بريستودب_كونستانتس_افتراضي_ساورك` | `prestodb.constants.DEFAULT_SOURCE` | ثابت |
| `بريستودب_كونستانتس_بريستو_EXTRA_كريدينتيال` | `prestodb.constants.PRESTO_EXTRA_CREDENTIAL` | ثابت |
| `بريستودب_كونستانتس_هيدير_ADDED_بريبار` | `prestodb.constants.HEADER_ADDED_PREPARE` | ثابت |
| `بريستودب_كونستانتس_هيدير_CLEAR_سيسيون` | `prestodb.constants.HEADER_CLEAR_SESSION` | ثابت |
| `بريستودب_كونستانتس_هيدير_SET_سيسيون` | `prestodb.constants.HEADER_SET_SESSION` | ثابت |
| `بريستودب_كونستانتس_هيدير_USER` | `prestodb.constants.HEADER_USER` | ثابت |
| `بريستودب_كونستانتس_هيدير_بريباريد_ستاتيمينت` | `prestodb.constants.HEADER_PREPARED_STATEMENT` | ثابت |
| `بريستودب_كونستانتس_هيدير_بريفيكس` | `prestodb.constants.HEADER_PREFIX` | ثابت |
| `بريستودب_كونستانتس_هيدير_ترانساكتيون` | `prestodb.constants.HEADER_TRANSACTION` | ثابت |
| `بريستودب_كونستانتس_هيدير_ساورك` | `prestodb.constants.HEADER_SOURCE` | ثابت |
| `بريستودب_كونستانتس_هيدير_ستارتيد_ترانساكتيون` | `prestodb.constants.HEADER_STARTED_TRANSACTION` | ثابت |
| `بريستودب_كونستانتس_هيدير_ستشيما` | `prestodb.constants.HEADER_SCHEMA` | ثابت |
| `بريستودب_كونستانتس_هيدير_سيسيون` | `prestodb.constants.HEADER_SESSION` | ثابت |
| `بريستودب_كونستانتس_هيدير_كاتالوج` | `prestodb.constants.HEADER_CATALOG` | ثابت |
