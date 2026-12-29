Last updated: 2026-12-08

# مكتبة ab_sv_shell للغة APL

مكتبة sv_shell للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sv_shell`.

## التثبيت

```
عمار مكتبة تحميل ab_sv_shell
```

أو من داخل مشروعك:

```apl
استورد sv_shell
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sv_shell`، فلازم تكون متسطبة:

```
pip install ab-sv-shell
```

## الكلمات اللي بتضيفها

**5 عنصراً عربياً** (الدوال: 5، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سف_شيل_جينيراتور_بورت_ديكل` | `sv_shell.generator.PortDecl` | دالة |
| `سف_شيل_جينيراتور_جينيرات_شيل_فروم_ملف` | `sv_shell.generator.generate_shell_from_file` | دالة |
| `سف_شيل_جينيراتور_شيل_جينيراتيون_خطأ` | `sv_shell.generator.ShellGenerationError` | دالة |
| `سف_شيل_كلي_بويلد_بارسير` | `sv_shell.cli.build_parser` | دالة |
| `سف_شيل_كلي_مين` | `sv_shell.cli.main` | دالة |
