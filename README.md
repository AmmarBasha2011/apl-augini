Last updated: 2026-12-08

# مكتبة augini للغة APL

مكتبة augini للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `augini`.

## التثبيت

```
عمار مكتبة تحميل augini
```

أو من داخل مشروعك:

```apl
استورد augini
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `augini`، فلازم تكون متسطبة:

```
pip install augini
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 28، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوجيني_إعداد_اوجيني_إعداد` | `augini.config.AuginiConfig` | دالة |
| `اوجيني_إعداد_اوجيني_إعداد_إلى_ملف` | `augini.config.AuginiConfig.to_file` | دالة |
| `اوجيني_إعداد_اوجيني_إعداد_إنشاء_افتراضي` | `augini.config.AuginiConfig.create_default` | دالة |
| `اوجيني_إعداد_اوجيني_إعداد_فاليدات_سجل_ليفيل` | `augini.config.AuginiConfig.validate_log_level` | دالة |
| `اوجيني_إعداد_اوجيني_إعداد_فروم_ملف` | `augini.config.AuginiConfig.from_file` | دالة |
| `اوجيني_إعداد_اوجيني_إعداد_فروم_ينف` | `augini.config.AuginiConfig.from_env` | دالة |
| `اوجيني_بيانات_اناليزير_بيانات_اناليزير` | `augini.data_analyzer.DataAnalyzer` | دالة |
| `اوجيني_بيانات_اناليزير_بيانات_اناليزير_تشات` | `augini.data_analyzer.DataAnalyzer.chat` | دالة |
| `اوجيني_بيانات_اناليزير_بيانات_اناليزير_فيت` | `augini.data_analyzer.DataAnalyzer.fit` | دالة |
| `اوجيني_بيانات_اناليزير_تشات_ريسبونس` | `augini.data_analyzer.ChatResponse` | دالة |
| `اوجيني_بيانات_ينجينير_بيانات_ينجينير` | `augini.data_engineer.DataEngineer` | دالة |
| `اوجيني_بيانات_ينجينير_بيانات_ينجينير_جينيرات_فيتور` | `augini.data_engineer.DataEngineer.generate_feature` | دالة |
| `اوجيني_بيانات_ينجينير_بيانات_ينجينير_جينيرات_فيتوريس` | `augini.data_engineer.DataEngineer.generate_features` | دالة |
| `اوجيني_بيانات_ينجينير_فيتور_سبيك` | `augini.data_engineer.FeatureSpec` | دالة |
| `اوجيني_وتيلس_باتش_داتافرام` | `augini.utils.batch_dataframe` | دالة |
| `اوجيني_وتيلس_فاليدات_داتافرام` | `augini.utils.validate_dataframe` | دالة |
| `اوجيني_وتيلس_كونفيجور_تسجيل` | `augini.utils.configure_logging` | دالة |
| `اوجيني_وتيلس_وبتيميز_داتافرام` | `augini.utils.optimize_dataframe` | دالة |
| `اوجيني_وتيلس_يكستراكت_جسون` | `augini.utils.extract_json` | دالة |
| `اوجيني_يكسيبتيونس_API_خطأ` | `augini.exceptions.APIError` | دالة |
| `اوجيني_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `augini.exceptions.AuthenticationError` | دالة |
| `اوجيني_يكسيبتيونس_اوجيني_خطأ` | `augini.exceptions.AuginiError` | دالة |
| `اوجيني_يكسيبتيونس_بيانات_بروسيسينج_خطأ` | `augini.exceptions.DataProcessingError` | دالة |
| `اوجيني_يكسيبتيونس_بيانات_كواليتي_خطأ` | `augini.exceptions.DataQualityError` | دالة |
| `اوجيني_يكسيبتيونس_فاليداتيون_خطأ` | `augini.exceptions.ValidationError` | دالة |
| `اوجيني_يكسيبتيونس_كونفيجوراتيون_خطأ` | `augini.exceptions.ConfigurationError` | دالة |
| `اوجيني_يكسيبتيونس_معدل_حد_خطأ` | `augini.exceptions.RateLimitError` | دالة |
| `اوجيني_يكسيبتيونس_نيتورك_خطأ` | `augini.exceptions.NetworkError` | دالة |
