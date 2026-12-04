"""مولّد تلقائياً — مكتبة presto_python_client لـ APL.

مكتبة prestodb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prestodb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRESTO_PYTHON_CLIENT_FUNCS = {
    "بريستودب_اوث_اوثينتيكاتيون": "prestodb.auth.Authentication",
    "بريستودب_اوث_اوثينتيكاتيون_جلب_يكسيبتيونس": "prestodb.auth.Authentication.get_exceptions",
    "بريستودب_اوث_اوثينتيكاتيون_سيتوب": "prestodb.auth.Authentication.setup",
    "بريستودب_اوث_اوثينتيكاتيون_ضبط_كلينت_سيسيون": "prestodb.auth.Authentication.set_client_session",
    "بريستودب_اوث_اوثينتيكاتيون_ضبط_هتب_سيسيون": "prestodb.auth.Authentication.set_http_session",
    "بريستودب_اوث_اوثينتيكاتيون_هاندل_ير": "prestodb.auth.Authentication.handle_err",
    "بريستودب_اوث_باسيك_اوثينتيكاتيون": "prestodb.auth.BasicAuthentication",
    "بريستودب_اوث_باسيك_اوثينتيكاتيون_جلب_يكسيبتيونس": "prestodb.auth.BasicAuthentication.get_exceptions",
    "بريستودب_اوث_باسيك_اوثينتيكاتيون_سيتوب": "prestodb.auth.BasicAuthentication.setup",
    "بريستودب_اوث_باسيك_اوثينتيكاتيون_ضبط_كلينت_سيسيون": "prestodb.auth.BasicAuthentication.set_client_session",
    "بريستودب_اوث_باسيك_اوثينتيكاتيون_ضبط_هتب_سيسيون": "prestodb.auth.BasicAuthentication.set_http_session",
    "بريستودب_اوث_باسيك_اوثينتيكاتيون_هاندل_خطأ": "prestodb.auth.BasicAuthentication.handle_error",
    "بريستودب_اوث_كيربيروس_اوثينتيكاتيون": "prestodb.auth.KerberosAuthentication",
    "بريستودب_اوث_كيربيروس_اوثينتيكاتيون_جلب_يكسيبتيونس": "prestodb.auth.KerberosAuthentication.get_exceptions",
    "بريستودب_اوث_كيربيروس_اوثينتيكاتيون_سيتوب": "prestodb.auth.KerberosAuthentication.setup",
    "بريستودب_اوث_كيربيروس_اوثينتيكاتيون_ضبط_كلينت_سيسيون": "prestodb.auth.KerberosAuthentication.set_client_session",
    "بريستودب_اوث_كيربيروس_اوثينتيكاتيون_ضبط_هتب_سيسيون": "prestodb.auth.KerberosAuthentication.set_http_session",
    "بريستودب_اوث_كيربيروس_اوثينتيكاتيون_هاندل_خطأ": "prestodb.auth.KerberosAuthentication.handle_error",
    "بريستودب_ترانساكتيون_ترانساكتيون": "prestodb.transaction.Transaction",
    "بريستودب_ترانساكتيون_ترانساكتيون_بداية": "prestodb.transaction.Transaction.begin",
    "بريستودب_ترانساكتيون_ترانساكتيون_رولباك": "prestodb.transaction.Transaction.rollback",
    "بريستودب_ترانساكتيون_ترانساكتيون_كوميت": "prestodb.transaction.Transaction.commit",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل": "prestodb.transaction.IsolationLevel",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل_تشيك": "prestodb.transaction.IsolationLevel.check",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل_قيم": "prestodb.transaction.IsolationLevel.values",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل_ليفيلس": "prestodb.transaction.IsolationLevel.levels",
    "بريستودب_دبابي_DBAPI_نوع_وبجيكت": "prestodb.dbapi.DBAPITypeObject",
    "بريستودب_دبابي_بيناري": "prestodb.dbapi.Binary",
    "بريستودب_دبابي_كورسور": "prestodb.dbapi.Cursor",
    "بريستودب_دبابي_كورسور_أغلق": "prestodb.dbapi.Cursor.close",
    "بريستودب_دبابي_كورسور_جينال": "prestodb.dbapi.Cursor.genall",
    "بريستودب_دبابي_كورسور_سيتاوتبوتسيز": "prestodb.dbapi.Cursor.setoutputsize",
    "بريستودب_دبابي_كورسور_سيتينبوتسيزيس": "prestodb.dbapi.Cursor.setinputsizes",
    "بريستودب_دبابي_كورسور_فيتشال": "prestodb.dbapi.Cursor.fetchall",
    "بريستودب_دبابي_كورسور_فيتشماني": "prestodb.dbapi.Cursor.fetchmany",
    "بريستودب_دبابي_كورسور_فيتشون": "prestodb.dbapi.Cursor.fetchone",
    "بريستودب_دبابي_كورسور_كانسيل": "prestodb.dbapi.Cursor.cancel",
    "بريستودب_دبابي_كورسور_يكسيكوت": "prestodb.dbapi.Cursor.execute",
    "بريستودب_دبابي_كورسور_يكسيكوتيماني": "prestodb.dbapi.Cursor.executemany",
    "بريستودب_دبابي_كونيكت": "prestodb.dbapi.connect",
    "بريستودب_دبابي_كونيكتيون": "prestodb.dbapi.Connection",
    "بريستودب_دبابي_كونيكتيون_أغلق": "prestodb.dbapi.Connection.close",
    "بريستودب_دبابي_كونيكتيون_بدء_ترانساكتيون": "prestodb.dbapi.Connection.start_transaction",
    "بريستودب_دبابي_كونيكتيون_رولباك": "prestodb.dbapi.Connection.rollback",
    "بريستودب_دبابي_كونيكتيون_كورسور": "prestodb.dbapi.Connection.cursor",
    "بريستودب_دبابي_كونيكتيون_كوميت": "prestodb.dbapi.Connection.commit",
    "بريستودب_دبابي_وقت_فروم_تيكس": "prestodb.dbapi.TimeFromTicks",
    "بريستودب_ريديريكت_جاتيوي_ريديريكت_هاندلير": "prestodb.redirect.GatewayRedirectHandler",
    "بريستودب_ريديريكت_جاتيوي_ريديريكت_هاندلير_هاندل": "prestodb.redirect.GatewayRedirectHandler.handle",
    "بريستودب_ريديريكت_ريديريكت_هاندلير": "prestodb.redirect.RedirectHandler",
    "بريستودب_ريديريكت_ريديريكت_هاندلير_هاندل": "prestodb.redirect.RedirectHandler.handle",
    "بريستودب_كلينت_بريستو_ريكويست": "prestodb.client.PrestoRequest",
    "بريستودب_كلينت_بريستو_ريكويست_احذف": "prestodb.client.PrestoRequest.delete",
    "بريستودب_كلينت_بريستو_ريكويست_بروسيس": "prestodb.client.PrestoRequest.process",
    "بريستودب_كلينت_بريستو_ريكويست_بوست": "prestodb.client.PrestoRequest.post",
    "بريستودب_كلينت_بريستو_ريكويست_جلب": "prestodb.client.PrestoRequest.get",
    "بريستودب_كلينت_بريستو_ريكويست_جلب_وث_توكين": "prestodb.client.PrestoRequest.get_oauth_token",
    "بريستودب_كلينت_بريستو_ريكويست_جلب_ورل": "prestodb.client.PrestoRequest.get_url",
    "بريستودب_كلينت_بريستو_ريكويست_ريس_ريسبونس_خطأ": "prestodb.client.PrestoRequest.raise_response_error",
    "بريستودب_كلينت_بريستو_ستاتوس": "prestodb.client.PrestoStatus",
    "بريستودب_كلينت_بريستو_كويري": "prestodb.client.PrestoQuery",
    "بريستودب_كلينت_بريستو_كويري_فيتش": "prestodb.client.PrestoQuery.fetch",
    "بريستودب_كلينت_بريستو_كويري_كانسيل": "prestodb.client.PrestoQuery.cancel",
    "بريستودب_كلينت_بريستو_كويري_هل_فينيشيد": "prestodb.client.PrestoQuery.is_finished",
    "بريستودب_كلينت_بريستو_كويري_يكسيكوت": "prestodb.client.PrestoQuery.execute",
    "بريستودب_كلينت_بريستو_نتيجة": "prestodb.client.PrestoResult",
    "بريستودب_كلينت_جلب_سيسيون_بروبيرتي_قيم": "prestodb.client.get_session_property_values",
    "بريستودب_كلينت_جلب_هيدير_قيم": "prestodb.client.get_header_values",
    "بريستودب_كلينت_كلينت_سيسيون": "prestodb.client.ClientSession",
    "بريستودب_يكسيبتيونس_إعادة_محاولة_ويث": "prestodb.exceptions.retry_with",
    "بريستودب_يكسيبتيونس_إعادة_محاولة_ويث_أسّي_باكوف": "prestodb.exceptions.RetryWithExponentialBackoff",
    "بريستودب_يكسيبتيونس_إعادة_محاولة_ويث_أسّي_باكوف_إعادة_محاولة": "prestodb.exceptions.RetryWithExponentialBackoff.retry",
    "بريستودب_يكسيبتيونس_بروجرامينج_خطأ": "prestodb.exceptions.ProgrammingError",
    "بريستودب_يكسيبتيونس_بريستو_خطأ": "prestodb.exceptions.PrestoError",
    "بريستودب_يكسيبتيونس_بريستو_كويري_خطأ": "prestodb.exceptions.PrestoQueryError",
    "بريستودب_يكسيبتيونس_بريستو_وسير_خطأ": "prestodb.exceptions.PrestoUserError",
    "بريستودب_يكسيبتيونس_بريستو_يكستيرنال_خطأ": "prestodb.exceptions.PrestoExternalError",
    "بريستودب_يكسيبتيونس_بريستو_ينتيرنال_خطأ": "prestodb.exceptions.PrestoInternalError",
    "بريستودب_يكسيبتيونس_بيانات_خطأ": "prestodb.exceptions.DataError",
    "بريستودب_يكسيبتيونس_تأخير_أسّي": "prestodb.exceptions.DelayExponential",
    "بريستودب_يكسيبتيونس_خطأ": "prestodb.exceptions.Error",
    "بريستودب_يكسيبتيونس_داتاباس_خطأ": "prestodb.exceptions.DatabaseError",
    "بريستودب_يكسيبتيونس_مهلة_خطأ": "prestodb.exceptions.TimeoutError",
    "بريستودب_يكسيبتيونس_نوت_سوبورتيد_خطأ": "prestodb.exceptions.NotSupportedError",
    "بريستودب_يكسيبتيونس_هتب_503_خطأ": "prestodb.exceptions.Http503Error",
    "بريستودب_يكسيبتيونس_هتب_خطأ": "prestodb.exceptions.HttpError",
    "بريستودب_يكسيبتيونس_وارنينج": "prestodb.exceptions.Warning",
    "بريستودب_يكسيبتيونس_وبيراتيونال_خطأ": "prestodb.exceptions.OperationalError",
    "بريستودب_يكسيبتيونس_ينتيجريتي_خطأ": "prestodb.exceptions.IntegrityError",
    "بريستودب_يكسيبتيونس_ينتيرفاك_خطأ": "prestodb.exceptions.InterfaceError",
    "بريستودب_يكسيبتيونس_ينتيرنال_خطأ": "prestodb.exceptions.InternalError",
}

PRESTO_PYTHON_CLIENT_CONSTS = {
    "بريستودب_ترانساكتيون_NO_ترانساكتيون": "prestodb.transaction.NO_TRANSACTION",
    "بريستودب_ترانساكتيون_START_ترانساكتيون": "prestodb.transaction.START_TRANSACTION",
    "بريستودب_ترانساكتيون_رولباك": "prestodb.transaction.ROLLBACK",
    "بريستودب_ترانساكتيون_كوميت": "prestodb.transaction.COMMIT",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل_READ_كوميتيد": "prestodb.transaction.IsolationLevel.READ_COMMITTED",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل_READ_ونكوميتيد": "prestodb.transaction.IsolationLevel.READ_UNCOMMITTED",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل_اوتوكوميت": "prestodb.transaction.IsolationLevel.AUTOCOMMIT",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل_ريبيتابل_READ": "prestodb.transaction.IsolationLevel.REPEATABLE_READ",
    "بريستودب_ترانساكتيون_يسولاتيون_ليفيل_سيرياليزابل": "prestodb.transaction.IsolationLevel.SERIALIZABLE",
    "بريستودب_دبابي_NO_ترانساكتيون": "prestodb.dbapi.NO_TRANSACTION",
    "بريستودب_كلينت_MAX_محاولات": "prestodb.client.MAX_ATTEMPTS",
    "بريستودب_كلينت_NO_ترانساكتيون": "prestodb.client.NO_TRANSACTION",
    "بريستودب_كونستانتس_GCS_READ_ONLY": "prestodb.constants.GCS_READ_ONLY",
    "بريستودب_كونستانتس_GCS_كريدينتيالس_OAUTH_TOKEN_KEY": "prestodb.constants.GCS_CREDENTIALS_OAUTH_TOKEN_KEY",
    "بريستودب_كونستانتس_HTTP": "prestodb.constants.HTTP",
    "بريستودب_كونستانتس_HTTPS": "prestodb.constants.HTTPS",
    "بريستودب_كونستانتس_URL_ستاتيمينت_PATH": "prestodb.constants.URL_STATEMENT_PATH",
    "بريستودب_كونستانتس_افتراضي_MAX_محاولات": "prestodb.constants.DEFAULT_MAX_ATTEMPTS",
    "بريستودب_كونستانتس_افتراضي_PORT": "prestodb.constants.DEFAULT_PORT",
    "بريستودب_كونستانتس_افتراضي_ريكويست_مهلة": "prestodb.constants.DEFAULT_REQUEST_TIMEOUT",
    "بريستودب_كونستانتس_افتراضي_ساورك": "prestodb.constants.DEFAULT_SOURCE",
    "بريستودب_كونستانتس_بريستو_EXTRA_كريدينتيال": "prestodb.constants.PRESTO_EXTRA_CREDENTIAL",
    "بريستودب_كونستانتس_هيدير_ADDED_بريبار": "prestodb.constants.HEADER_ADDED_PREPARE",
    "بريستودب_كونستانتس_هيدير_CLEAR_سيسيون": "prestodb.constants.HEADER_CLEAR_SESSION",
    "بريستودب_كونستانتس_هيدير_SET_سيسيون": "prestodb.constants.HEADER_SET_SESSION",
    "بريستودب_كونستانتس_هيدير_USER": "prestodb.constants.HEADER_USER",
    "بريستودب_كونستانتس_هيدير_بريباريد_ستاتيمينت": "prestodb.constants.HEADER_PREPARED_STATEMENT",
    "بريستودب_كونستانتس_هيدير_بريفيكس": "prestodb.constants.HEADER_PREFIX",
    "بريستودب_كونستانتس_هيدير_ترانساكتيون": "prestodb.constants.HEADER_TRANSACTION",
    "بريستودب_كونستانتس_هيدير_ساورك": "prestodb.constants.HEADER_SOURCE",
    "بريستودب_كونستانتس_هيدير_ستارتيد_ترانساكتيون": "prestodb.constants.HEADER_STARTED_TRANSACTION",
    "بريستودب_كونستانتس_هيدير_ستشيما": "prestodb.constants.HEADER_SCHEMA",
    "بريستودب_كونستانتس_هيدير_سيسيون": "prestodb.constants.HEADER_SESSION",
    "بريستودب_كونستانتس_هيدير_كاتالوج": "prestodb.constants.HEADER_CATALOG",
}

IMPORT_MODULES = ['prestodb', 'prestodb.auth', 'prestodb.client', 'prestodb.constants', 'prestodb.dbapi', 'prestodb.exceptions', 'prestodb.redirect', 'prestodb.transaction']
IMPORT_CHECK = r"(?<![\w.])(?:prestodb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRESTO_PYTHON_CLIENT_HELP = [
    "# presto_python_client - مكتبة prestodb للغة APL",
]

_PRESTO_PYTHON_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _presto_python_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRESTO_PYTHON_CLIENT_CONSTS:
        return PRESTO_PYTHON_CLIENT_CONSTS[word]
    if word in PRESTO_PYTHON_CLIENT_FUNCS:
        return PRESTO_PYTHON_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRESTO_PYTHON_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRESTO_PYTHON_CLIENT_TOKEN.sub(_presto_python_client_replace, text)
