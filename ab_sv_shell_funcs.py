"""مولّد تلقائياً — مكتبة ab_sv_shell لـ APL.

مكتبة sv_shell للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sv_shell، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AB_SV_SHELL_FUNCS = {
    "سف_شيل_جينيراتور_بورت_ديكل": "sv_shell.generator.PortDecl",
    "سف_شيل_جينيراتور_جينيرات_شيل_فروم_ملف": "sv_shell.generator.generate_shell_from_file",
    "سف_شيل_جينيراتور_شيل_جينيراتيون_خطأ": "sv_shell.generator.ShellGenerationError",
    "سف_شيل_كلي_بويلد_بارسير": "sv_shell.cli.build_parser",
    "سف_شيل_كلي_مين": "sv_shell.cli.main",
}

AB_SV_SHELL_CONSTS = {
}

IMPORT_MODULES = ['sv_shell', 'sv_shell.cli', 'sv_shell.generator']
IMPORT_CHECK = r"(?<![\w.])(?:sv_shell)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AB_SV_SHELL_HELP = [
    "# ab_sv_shell - مكتبة sv_shell للغة APL",
]

_AB_SV_SHELL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ab_sv_shell_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AB_SV_SHELL_CONSTS:
        return AB_SV_SHELL_CONSTS[word]
    if word in AB_SV_SHELL_FUNCS:
        return AB_SV_SHELL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AB_SV_SHELL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AB_SV_SHELL_TOKEN.sub(_ab_sv_shell_replace, text)
