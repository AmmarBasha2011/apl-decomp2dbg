Last updated: 2026-12-05

# مكتبة decomp2dbg للغة APL

مكتبة decomp2dbg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `decomp2dbg`.

## التثبيت

```
عمار مكتبة تحميل decomp2dbg
```

أو من داخل مشروعك:

```apl
استورد decomp2dbg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `decomp2dbg`، فلازم تكون متسطبة:

```
pip install decomp2dbg
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 53، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديكومب_2_دبج_سيرفير_بدء_سيرفير` | `decomp2dbg.server.start_server` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير` | `decomp2dbg.server.server.DecLibDecompilerServer` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_بدء_كسملربك_سيرفير` | `decomp2dbg.server.server.DecLibDecompilerServer.start_xmlrpc_server` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_بريكبوينتس` | `decomp2dbg.server.server.DecLibDecompilerServer.breakpoints` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_بيناري_مسار` | `decomp2dbg.server.server.DecLibDecompilerServer.binary_path` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_بينج` | `decomp2dbg.server.server.DecLibDecompilerServer.ping` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_جلوبال_فارس` | `decomp2dbg.server.server.DecLibDecompilerServer.global_vars` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_ديكومبيل` | `decomp2dbg.server.server.DecLibDecompilerServer.decompile` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_ريباس_ادر` | `decomp2dbg.server.server.DecLibDecompilerServer.rebase_addr` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_ستروكتس` | `decomp2dbg.server.server.DecLibDecompilerServer.structs` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_فوكوس_ادريس` | `decomp2dbg.server.server.DecLibDecompilerServer.focus_address` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_فونكتيون_بيانات` | `decomp2dbg.server.server.DecLibDecompilerServer.function_data` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_فونكتيون_هيديرس` | `decomp2dbg.server.server.DecLibDecompilerServer.function_headers` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديك_ليب_ديكومبيلير_سيرفير_فيرسيونس` | `decomp2dbg.server.server.DecLibDecompilerServer.versions` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة` | `decomp2dbg.server.server.DecompilationCache` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_جلب_ديكومبيلاتيون` | `decomp2dbg.server.server.DecompilationCache.get_decompilation` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_جلب_سطر_فور_ادر` | `decomp2dbg.server.server.DecompilationCache.get_line_for_addr` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ستور_ديكومبيلاتيون` | `decomp2dbg.server.server.DecompilationCache.store_decompilation` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_جلوبال_فارس` | `decomp2dbg.server.server.DecompilationCache.invalidate_global_vars` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_ستروكتس` | `decomp2dbg.server.server.DecompilationCache.invalidate_structs` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_فونكتيون` | `decomp2dbg.server.server.DecompilationCache.invalidate_function` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_فونكتيون_هيديرس` | `decomp2dbg.server.server.DecompilationCache.invalidate_function_headers` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ديكومبيلاتيون_ذاكرة_مؤقتة_ينفاليدات_كل` | `decomp2dbg.server.server.DecompilationCache.invalidate_all` | دالة |
| `ديكومب_2_دبج_سيرفير_سيرفير_ريكويست_هاندلير` | `decomp2dbg.server.server.RequestHandler` | دالة |
| `ديكومب_2_دبج_وتيلس_برينت` | `decomp2dbg.utils.pprint` | دالة |
| `ديكومب_2_دبج_وتيلس_تيتليفي` | `decomp2dbg.utils.titlify` | دالة |
| `ديكومب_2_دبج_وتيلس_جلب_تيرمينال_حجم` | `decomp2dbg.utils.get_terminal_size` | دالة |
| `ديكومب_2_دبج_وتيلس_جيف_بيسترينج` | `decomp2dbg.utils.gef_pystring` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور` | `decomp2dbg.utils.Color` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_بلويفي` | `decomp2dbg.utils.Color.blueify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_بلينكيفي` | `decomp2dbg.utils.Color.blinkify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_بولديفي` | `decomp2dbg.utils.Color.boldify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_بينكيفي` | `decomp2dbg.utils.Color.pinkify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_جريفي` | `decomp2dbg.utils.Color.grayify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_جرينيفي` | `decomp2dbg.utils.Color.greenify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_ريديفي` | `decomp2dbg.utils.Color.redify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_سيانيفي` | `decomp2dbg.utils.Color.cyanify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_كولوريفي` | `decomp2dbg.utils.Color.colorify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_ليغت_جريفي` | `decomp2dbg.utils.Color.light_grayify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_هيغليغتيفي` | `decomp2dbg.utils.Color.highlightify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_ونديرلينيفي` | `decomp2dbg.utils.Color.underlinify` | دالة |
| `ديكومب_2_دبج_وتيلس_كولور_يلويفي` | `decomp2dbg.utils.Color.yellowify` | دالة |
| `ديكومب_2_دبج_وتيلس_معلومات` | `decomp2dbg.utils.info` | دالة |
| `ديكومب_2_دبج_وتيلس_وارن` | `decomp2dbg.utils.warn` | دالة |
| `ديكومب_2_دبج_وتيلس_وك` | `decomp2dbg.utils.ok` | دالة |
| `ديكومب_2_دبج_وتيلس_ير` | `decomp2dbg.utils.err` | دالة |
| `ديكومب_2_دبج_ينستالير_D_2_د_ينستالير` | `decomp2dbg.installer.D2dInstaller` | دالة |
| `ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ديسبلي_برولوجوي` | `decomp2dbg.installer.D2dInstaller.display_prologue` | دالة |
| `ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_انجر` | `decomp2dbg.installer.D2dInstaller.install_angr` | دالة |
| `ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_بينجا` | `decomp2dbg.installer.D2dInstaller.install_binja` | دالة |
| `ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_جدب` | `decomp2dbg.installer.D2dInstaller.install_gdb` | دالة |
| `ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_غيدرا` | `decomp2dbg.installer.D2dInstaller.install_ghidra` | دالة |
| `ديكومب_2_دبج_ينستالير_D_2_د_ينستالير_ينستال_يدا` | `decomp2dbg.installer.D2dInstaller.install_ida` | دالة |
| `ديكومب_2_دبج_وتيلس_ANSI_SPLIT_RE` | `decomp2dbg.utils.ANSI_SPLIT_RE` | ثابت |
| `ديكومب_2_دبج_وتيلس_CROSS` | `decomp2dbg.utils.CROSS` | ثابت |
| `ديكومب_2_دبج_وتيلس_DOWN_ARROW` | `decomp2dbg.utils.DOWN_ARROW` | ثابت |
| `ديكومب_2_دبج_وتيلس_LEFT_ARROW` | `decomp2dbg.utils.LEFT_ARROW` | ثابت |
| `ديكومب_2_دبج_وتيلس_RIGHT_ARROW` | `decomp2dbg.utils.RIGHT_ARROW` | ثابت |
| `ديكومب_2_دبج_وتيلس_TICK` | `decomp2dbg.utils.TICK` | ثابت |
| `ديكومب_2_دبج_وتيلس_فيرتيكال_LINE` | `decomp2dbg.utils.VERTICAL_LINE` | ثابت |
| `ديكومب_2_دبج_وتيلس_هوريزونتال_LINE` | `decomp2dbg.utils.HORIZONTAL_LINE` | ثابت |
