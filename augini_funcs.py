"""مولّد تلقائياً — مكتبة augini لـ APL.

مكتبة augini للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية augini، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUGINI_FUNCS = {
    "اوجيني_إعداد_اوجيني_إعداد": "augini.config.AuginiConfig",
    "اوجيني_إعداد_اوجيني_إعداد_إلى_ملف": "augini.config.AuginiConfig.to_file",
    "اوجيني_إعداد_اوجيني_إعداد_إنشاء_افتراضي": "augini.config.AuginiConfig.create_default",
    "اوجيني_إعداد_اوجيني_إعداد_فاليدات_سجل_ليفيل": "augini.config.AuginiConfig.validate_log_level",
    "اوجيني_إعداد_اوجيني_إعداد_فروم_ملف": "augini.config.AuginiConfig.from_file",
    "اوجيني_إعداد_اوجيني_إعداد_فروم_ينف": "augini.config.AuginiConfig.from_env",
    "اوجيني_بيانات_اناليزير_بيانات_اناليزير": "augini.data_analyzer.DataAnalyzer",
    "اوجيني_بيانات_اناليزير_بيانات_اناليزير_تشات": "augini.data_analyzer.DataAnalyzer.chat",
    "اوجيني_بيانات_اناليزير_بيانات_اناليزير_فيت": "augini.data_analyzer.DataAnalyzer.fit",
    "اوجيني_بيانات_اناليزير_تشات_ريسبونس": "augini.data_analyzer.ChatResponse",
    "اوجيني_بيانات_ينجينير_بيانات_ينجينير": "augini.data_engineer.DataEngineer",
    "اوجيني_بيانات_ينجينير_بيانات_ينجينير_جينيرات_فيتور": "augini.data_engineer.DataEngineer.generate_feature",
    "اوجيني_بيانات_ينجينير_بيانات_ينجينير_جينيرات_فيتوريس": "augini.data_engineer.DataEngineer.generate_features",
    "اوجيني_بيانات_ينجينير_فيتور_سبيك": "augini.data_engineer.FeatureSpec",
    "اوجيني_وتيلس_باتش_داتافرام": "augini.utils.batch_dataframe",
    "اوجيني_وتيلس_فاليدات_داتافرام": "augini.utils.validate_dataframe",
    "اوجيني_وتيلس_كونفيجور_تسجيل": "augini.utils.configure_logging",
    "اوجيني_وتيلس_وبتيميز_داتافرام": "augini.utils.optimize_dataframe",
    "اوجيني_وتيلس_يكستراكت_جسون": "augini.utils.extract_json",
    "اوجيني_يكسيبتيونس_API_خطأ": "augini.exceptions.APIError",
    "اوجيني_يكسيبتيونس_اوثينتيكاتيون_خطأ": "augini.exceptions.AuthenticationError",
    "اوجيني_يكسيبتيونس_اوجيني_خطأ": "augini.exceptions.AuginiError",
    "اوجيني_يكسيبتيونس_بيانات_بروسيسينج_خطأ": "augini.exceptions.DataProcessingError",
    "اوجيني_يكسيبتيونس_بيانات_كواليتي_خطأ": "augini.exceptions.DataQualityError",
    "اوجيني_يكسيبتيونس_فاليداتيون_خطأ": "augini.exceptions.ValidationError",
    "اوجيني_يكسيبتيونس_كونفيجوراتيون_خطأ": "augini.exceptions.ConfigurationError",
    "اوجيني_يكسيبتيونس_معدل_حد_خطأ": "augini.exceptions.RateLimitError",
    "اوجيني_يكسيبتيونس_نيتورك_خطأ": "augini.exceptions.NetworkError",
}

AUGINI_CONSTS = {
}

IMPORT_MODULES = ['augini', 'augini.config', 'augini.data_analyzer', 'augini.data_engineer', 'augini.exceptions', 'augini.utils']
IMPORT_CHECK = r"(?<![\w.])(?:augini)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUGINI_HELP = [
    "# augini - مكتبة augini للغة APL",
]

_AUGINI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _augini_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUGINI_CONSTS:
        return AUGINI_CONSTS[word]
    if word in AUGINI_FUNCS:
        return AUGINI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUGINI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUGINI_TOKEN.sub(_augini_replace, text)
