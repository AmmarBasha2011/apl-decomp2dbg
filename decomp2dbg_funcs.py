"""مولّد تلقائياً — مكتبة decomp2dbg لـ APL.

مكتبة decomp2dbg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية decomp2dbg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DECOMP2DBG_FUNCS = {
    "ديكومب_2_دبج_سيرفير_بدء_سيرفير": "decomp2dbg.server.start_server",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير": "decomp2dbg.server.server.DecLibDecompilerServer",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_بدء_كسملربك_سيرفير": "decomp2dbg.server.server.DecLibDecompilerServer.start_xmlrpc_server",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_بريكبوينتس": "decomp2dbg.server.server.DecLibDecompilerServer.breakpoints",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_بيناري_مسار": "decomp2dbg.server.server.DecLibDecompilerServer.binary_path",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_بينج": "decomp2dbg.server.server.DecLibDecompilerServer.ping",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_جلوبال_فارس": "decomp2dbg.server.server.DecLibDecompilerServer.global_vars",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_ديكومبيل": "decomp2dbg.server.server.DecLibDecompilerServer.decompile",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_ريباس_ادر": "decomp2dbg.server.server.DecLibDecompilerServer.rebase_addr",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_ستروكتس": "decomp2dbg.server.server.DecLibDecompilerServer.structs",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_فوكوس_ادريس": "decomp2dbg.server.server.DecLibDecompilerServer.focus_address",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_فونكتيون_بيانات": "decomp2dbg.server.server.DecLibDecompilerServer.function_data",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_فونكتيون_هيديرس": "decomp2dbg.server.server.DecLibDecompilerServer.function_headers",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_فيرسيونس": "decomp2dbg.server.server.DecLibDecompilerServer.versions",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة": "decomp2dbg.server.server.DecompilationCache",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_جلب_ديكومبيلاتيون": "decomp2dbg.server.server.DecompilationCache.get_decompilation",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_جلب_سطر_فور_ادر": "decomp2dbg.server.server.DecompilationCache.get_line_for_addr",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ستور_ديكومبيلاتيون": "decomp2dbg.server.server.DecompilationCache.store_decompilation",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_جلوبال_فارس": "decomp2dbg.server.server.DecompilationCache.invalidate_global_vars",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_ستروكتس": "decomp2dbg.server.server.DecompilationCache.invalidate_structs",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_فونكتيون": "decomp2dbg.server.server.DecompilationCache.invalidate_function",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_فونكتيون_هيديرس": "decomp2dbg.server.server.DecompilationCache.invalidate_function_headers",
    "ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_كل": "decomp2dbg.server.server.DecompilationCache.invalidate_all",
    "ديكومب_2_دبج_سيرفير_سيرفير_ريكويست_هاندلير": "decomp2dbg.server.server.RequestHandler",
    "ديكومب_2_دبج_وتيلس_برينت": "decomp2dbg.utils.pprint",
    "ديكومب_2_دبج_وتيلس_تيتليفي": "decomp2dbg.utils.titlify",
    "ديكومب_2_دبج_وتيلس_جلب_تيرمينال_حجم": "decomp2dbg.utils.get_terminal_size",
    "ديكومب_2_دبج_وتيلس_جيف_بيسترينج": "decomp2dbg.utils.gef_pystring",
    "ديكومب_2_دبج_وتيلس_كولور": "decomp2dbg.utils.Color",
    "ديكومب_2_دبج_وتيلس_كولور_بلويفي": "decomp2dbg.utils.Color.blueify",
    "ديكومب_2_دبج_وتيلس_كولور_بلينكيفي": "decomp2dbg.utils.Color.blinkify",
    "ديكومب_2_دبج_وتيلس_كولور_بولديفي": "decomp2dbg.utils.Color.boldify",
    "ديكومب_2_دبج_وتيلس_كولور_بينكيفي": "decomp2dbg.utils.Color.pinkify",
    "ديكومب_2_دبج_وتيلس_كولور_جريفي": "decomp2dbg.utils.Color.grayify",
    "ديكومب_2_دبج_وتيلس_كولور_جرينيفي": "decomp2dbg.utils.Color.greenify",
    "ديكومب_2_دبج_وتيلس_كولور_ريديفي": "decomp2dbg.utils.Color.redify",
    "ديكومب_2_دبج_وتيلس_كولور_سيانيفي": "decomp2dbg.utils.Color.cyanify",
    "ديكومب_2_دبج_وتيلس_كولور_كولوريفي": "decomp2dbg.utils.Color.colorify",
    "ديكومب_2_دبج_وتيلس_كولور_ليغت_جريفي": "decomp2dbg.utils.Color.light_grayify",
    "ديكومب_2_دبج_وتيلس_كولور_هيغليغتيفي": "decomp2dbg.utils.Color.highlightify",
    "ديكومب_2_دبج_وتيلس_كولور_ونديرلينيفي": "decomp2dbg.utils.Color.underlinify",
    "ديكومب_2_دبج_وتيلس_كولور_يلويفي": "decomp2dbg.utils.Color.yellowify",
    "ديكومب_2_دبج_وتيلس_معلومات": "decomp2dbg.utils.info",
    "ديكومب_2_دبج_وتيلس_وارن": "decomp2dbg.utils.warn",
    "ديكومب_2_دبج_وتيلس_وك": "decomp2dbg.utils.ok",
    "ديكومب_2_دبج_وتيلس_ير": "decomp2dbg.utils.err",
    "ديكومب_2_دبج_ينستالير_D_2_د_ينستالير": "decomp2dbg.installer.D2dInstaller",
    "ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ديسبلي_برولوجوي": "decomp2dbg.installer.D2dInstaller.display_prologue",
    "ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_انجر": "decomp2dbg.installer.D2dInstaller.install_angr",
    "ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_بينجا": "decomp2dbg.installer.D2dInstaller.install_binja",
    "ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_جدب": "decomp2dbg.installer.D2dInstaller.install_gdb",
    "ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_غيدرا": "decomp2dbg.installer.D2dInstaller.install_ghidra",
    "ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_يدا": "decomp2dbg.installer.D2dInstaller.install_ida",
}

DECOMP2DBG_CONSTS = {
    "ديكومب_2_دبج_وتيلس_ANSI_SPLIT_RE": "decomp2dbg.utils.ANSI_SPLIT_RE",
    "ديكومب_2_دبج_وتيلس_CROSS": "decomp2dbg.utils.CROSS",
    "ديكومب_2_دبج_وتيلس_DOWN_ARROW": "decomp2dbg.utils.DOWN_ARROW",
    "ديكومب_2_دبج_وتيلس_LEFT_ARROW": "decomp2dbg.utils.LEFT_ARROW",
    "ديكومب_2_دبج_وتيلس_RIGHT_ARROW": "decomp2dbg.utils.RIGHT_ARROW",
    "ديكومب_2_دبج_وتيلس_TICK": "decomp2dbg.utils.TICK",
    "ديكومب_2_دبج_وتيلس_فيرتيكال_LINE": "decomp2dbg.utils.VERTICAL_LINE",
    "ديكومب_2_دبج_وتيلس_هوريزونتال_LINE": "decomp2dbg.utils.HORIZONTAL_LINE",
}

IMPORT_MODULES = ['decomp2dbg', 'decomp2dbg.installer', 'decomp2dbg.server', 'decomp2dbg.server.server', 'decomp2dbg.utils']
IMPORT_CHECK = r"(?<![\w.])(?:decomp2dbg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DECOMP2DBG_HELP = [
    "# decomp2dbg - مكتبة decomp2dbg للغة APL",
]

_DECOMP2DBG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _decomp2dbg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DECOMP2DBG_CONSTS:
        return DECOMP2DBG_CONSTS[word]
    if word in DECOMP2DBG_FUNCS:
        return DECOMP2DBG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DECOMP2DBG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DECOMP2DBG_TOKEN.sub(_decomp2dbg_replace, text)
