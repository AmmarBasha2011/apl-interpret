"""مولّد تلقائياً — مكتبة interpret لـ APL.

تفسير نماذج تعلم الآلة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية interpret، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTERPRET_FUNCS = {
    "تفسير_ابي_أساس_يكسبلاناتيون_ميكسين": "interpret.api.base.ExplanationMixin",
    "تفسير_ابي_أساس_يكسبلاناتيون_ميكسين_بيانات": "interpret.api.base.ExplanationMixin.data",
    "تفسير_ابي_أساس_يكسبلاناتيون_ميكسين_فيسواليز": "interpret.api.base.ExplanationMixin.visualize",
    "تفسير_ابي_أساس_يكسبلينير_ميكسين": "interpret.api.base.ExplainerMixin",
    "تفسير_ابي_تيمبلاتيس_فيتور_قيمة_يكسبلاناتيون": "interpret.api.templates.FeatureValueExplanation",
    "تفسير_ابي_تيمبلاتيس_فيتور_قيمة_يكسبلاناتيون_بيانات": "interpret.api.templates.FeatureValueExplanation.data",
    "تفسير_ابي_تيمبلاتيس_فيتور_قيمة_يكسبلاناتيون_فيسواليز": "interpret.api.templates.FeatureValueExplanation.visualize",
    "تفسير_ديفيلوب_برينت_ديبوج_معلومات": "interpret.develop.print_debug_info",
    "تفسير_ديفيلوب_جلب_خيار": "interpret.develop.get_option",
    "تفسير_ديفيلوب_ديبوج_معلومات": "interpret.develop.debug_info",
    "تفسير_ديفيلوب_ديبوج_نمط": "interpret.develop.debug_mode",
    "تفسير_ديفيلوب_ديناميك_سيستيم_معلومات": "interpret.develop.dynamic_system_info",
    "تفسير_ديفيلوب_ريجيستير_سجل": "interpret.develop.register_log",
    "تفسير_ديفيلوب_ستاتيك_سيستيم_معلومات": "interpret.develop.static_system_info",
    "تفسير_ديفيلوب_ضبط_خيار": "interpret.develop.set_option",
    "تفسير_فيسوال_بلوت_بلوت_بار": "interpret.visual.plot.plot_bar",
    "تفسير_فيسوال_بلوت_بلوت_بيرفورمانك_كورف": "interpret.visual.plot.plot_performance_curve",
    "تفسير_فيسوال_بلوت_بلوت_بيرويس_هيتماب": "interpret.visual.plot.plot_pairwise_heatmap",
    "تفسير_فيسوال_بلوت_بلوت_دينسيتي": "interpret.visual.plot.plot_density",
    "تفسير_فيسوال_بلوت_بلوت_سطر": "interpret.visual.plot.plot_line",
    "تفسير_فيسوال_بلوت_بلوت_كونتينواوس_بار": "interpret.visual.plot.plot_continuous_bar",
    "تفسير_فيسوال_بلوت_بلوت_هوريزونتال_بار": "interpret.visual.plot.plot_horizontal_bar",
    "تفسير_فيسوال_بلوت_بلوت_يبم_مولتيبل_بولينس": "interpret.visual.plot.plot_ebm_multiple_booleans",
    "تفسير_فيسوال_بلوت_جلب_رتّب_ينديكسيس": "interpret.visual.plot.get_sort_indexes",
    "تفسير_فيسوال_بلوت_جلب_رتّب_ينديكسيس_1_د": "interpret.visual.plot.get_sort_indexes_1d",
    "تفسير_فيسوال_بلوت_جلب_رتّب_ينديكسيس_2_د": "interpret.visual.plot.get_sort_indexes_2d",
    "تفسير_فيسوال_بلوت_جلب_يكسبلاناتيون_فهرس": "interpret.visual.plot.get_explanation_index",
    "تفسير_فيسوال_بلوت_رتّب_خذ": "interpret.visual.plot.sort_take",
    "تفسير_فيسوال_بلوت_روليس_إلى_هتمل": "interpret.visual.plot.rules_to_html",
    "تفسير_فيسوال_بلوت_ملي_بلوت_هوريزونتال_بار": "interpret.visual.plot.mli_plot_horizontal_bar",
    "تفسير_فيسوال_بلوت_ملي_رتّب_خذ": "interpret.visual.plot.mli_sort_take",
    "تفسير_فيسوال_بلوت_يس_مولتيكلاس_جلوبال_بيانات_قاموس": "interpret.visual.plot.is_multiclass_global_data_dict",
    "تفسير_فيسوال_بلوت_يس_مولتيكلاس_لوكال_بيانات_قاموس": "interpret.visual.plot.is_multiclass_local_data_dict",
    "تفسير_فيسوال_داشبورد_اب_رونير": "interpret.visual.dashboard.AppRunner",
    "تفسير_فيسوال_داشبورد_اب_رونير_إيقاف": "interpret.visual.dashboard.AppRunner.stop",
    "تفسير_فيسوال_داشبورد_اب_رونير_بدء": "interpret.visual.dashboard.AppRunner.start",
    "تفسير_فيسوال_داشبورد_اب_رونير_بينج": "interpret.visual.dashboard.AppRunner.ping",
    "تفسير_فيسوال_داشبورد_اب_رونير_ديسبلي": "interpret.visual.dashboard.AppRunner.display",
    "تفسير_فيسوال_داشبورد_اب_رونير_ديسبلي_لينك": "interpret.visual.dashboard.AppRunner.display_link",
    "تفسير_فيسوال_داشبورد_اب_رونير_ريجيستير": "interpret.visual.dashboard.AppRunner.register",
    "تفسير_فيسوال_داشبورد_اب_رونير_ستاتوس": "interpret.visual.dashboard.AppRunner.status",
    "تفسير_فيسوال_داشبورد_ديسباتشير_اب": "interpret.visual.dashboard.DispatcherApp",
    "تفسير_فيسوال_داشبورد_ديسباتشير_اب_ريجيستير": "interpret.visual.dashboard.DispatcherApp.register",
    "تفسير_فيسوال_داشبورد_ديسباتشير_اب_وبج_يد": "interpret.visual.dashboard.DispatcherApp.obj_id",
    "تفسير_يكست_يكسامبليس_يكسامبل_بلاكبوكس_يكسبلينير": "interpret.ext.examples.ExampleBlackboxExplainer",
    "تفسير_يكست_يكسامبليس_يكسامبل_بلاكبوكس_يكسبلينير_يكسبلين_لوكال": "interpret.ext.examples.ExampleBlackboxExplainer.explain_local",
    "تفسير_يكست_يكسامبليس_يكسامبل_بيانات_يكسبلينير": "interpret.ext.examples.ExampleDataExplainer",
    "تفسير_يكست_يكسامبليس_يكسامبل_بيانات_يكسبلينير_يكسبلين_بيانات": "interpret.ext.examples.ExampleDataExplainer.explain_data",
    "تفسير_يكست_يكسامبليس_يكسامبل_بيرف_يكسبلينير": "interpret.ext.examples.ExamplePerfExplainer",
    "تفسير_يكست_يكسامبليس_يكسامبل_بيرف_يكسبلينير_يكسبلين_بيرف": "interpret.ext.examples.ExamplePerfExplainer.explain_perf",
    "تفسير_يكست_يكسامبليس_يكسامبل_جريبوكس_يكسبلينير": "interpret.ext.examples.ExampleGreyboxExplainer",
    "تفسير_يكست_يكسامبليس_يكسامبل_جريبوكس_يكسبلينير_يكسبلين_لوكال": "interpret.ext.examples.ExampleGreyboxExplainer.explain_local",
    "تفسير_يكست_يكسامبليس_يكسامبل_جلاسبوكس_يكسبلينير": "interpret.ext.examples.ExampleGlassboxExplainer",
    "تفسير_يكست_يكسامبليس_يكسامبل_جلاسبوكس_يكسبلينير_بريديكت": "interpret.ext.examples.ExampleGlassboxExplainer.predict",
    "تفسير_يكست_يكسامبليس_يكسامبل_جلاسبوكس_يكسبلينير_فيت": "interpret.ext.examples.ExampleGlassboxExplainer.fit",
    "تفسير_يكست_يكسامبليس_يكسامبل_جلاسبوكس_يكسبلينير_يكسبلين_لوكال": "interpret.ext.examples.ExampleGlassboxExplainer.explain_local",
    "تفسير_يكست_يكسامبليس_يكسامبل_فيسواليز_بروفيدير": "interpret.ext.examples.ExampleVisualizeProvider",
    "تفسير_يكست_يكسامبليس_يكسامبل_فيسواليز_بروفيدير_ريندير": "interpret.ext.examples.ExampleVisualizeProvider.render",
    "تفسير_يكست_يكسامبليس_يكسامبل_يكسبلاناتيون": "interpret.ext.examples.ExampleExplanation",
    "تفسير_يكست_يكسامبليس_يكسامبل_يكسبلاناتيون_بيانات": "interpret.ext.examples.ExampleExplanation.data",
    "تفسير_يكست_يكسامبليس_يكسامبل_يكسبلاناتيون_فيسواليز": "interpret.ext.examples.ExampleExplanation.visualize",
    "تفسير_يكست_يكستينسيون_وتيلس_حمّل_كلاس_يكستينسيونس": "interpret.ext.extension_utils.load_class_extensions",
}

INTERPRET_CONSTS = {
    "تفسير_يكست_بروفيدير_بروفيدير_يكستينسيون_KEY": "interpret.ext.provider.PROVIDER_EXTENSION_KEY",
    "تفسير_يكست_بلاكبوكس_بلاكبوكس_يكستينسيون_KEY": "interpret.ext.blackbox.BLACKBOX_EXTENSION_KEY",
    "تفسير_يكست_بيانات_DATA_يكستينسيون_KEY": "interpret.ext.data.DATA_EXTENSION_KEY",
    "تفسير_يكست_بيرف_PERF_يكستينسيون_KEY": "interpret.ext.perf.PERF_EXTENSION_KEY",
    "تفسير_يكست_جريبوكس_جريبوكس_يكستينسيون_KEY": "interpret.ext.greybox.GREYBOX_EXTENSION_KEY",
    "تفسير_يكست_جلاسبوكس_جلاسبوكس_يكستينسيون_KEY": "interpret.ext.glassbox.GLASSBOX_EXTENSION_KEY",
    "تفسير_يكست_يكستينسيون_DATA_يكستينسيون_KEY": "interpret.ext.extension.DATA_EXTENSION_KEY",
    "تفسير_يكست_يكستينسيون_PERF_يكستينسيون_KEY": "interpret.ext.extension.PERF_EXTENSION_KEY",
    "تفسير_يكست_يكستينسيون_بروفيدير_يكستينسيون_KEY": "interpret.ext.extension.PROVIDER_EXTENSION_KEY",
    "تفسير_يكست_يكستينسيون_بلاكبوكس_يكستينسيون_KEY": "interpret.ext.extension.BLACKBOX_EXTENSION_KEY",
    "تفسير_يكست_يكستينسيون_جريبوكس_يكستينسيون_KEY": "interpret.ext.extension.GREYBOX_EXTENSION_KEY",
    "تفسير_يكست_يكستينسيون_جلاسبوكس_يكستينسيون_KEY": "interpret.ext.extension.GLASSBOX_EXTENSION_KEY",
}

IMPORT_MODULES = ['interpret', 'interpret.api.base', 'interpret.api.templates', 'interpret.develop', 'interpret.ext.blackbox', 'interpret.ext.data', 'interpret.ext.examples', 'interpret.ext.extension', 'interpret.ext.extension_utils', 'interpret.ext.glassbox', 'interpret.ext.greybox', 'interpret.ext.perf', 'interpret.ext.provider', 'interpret.visual.dashboard', 'interpret.visual.plot']
IMPORT_CHECK = r"(?<![\w.])(?:interpret)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTERPRET_HELP = [
    "# interpret - تفسير نماذج تعلم الآلة",
]

_INTERPRET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _interpret_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTERPRET_CONSTS:
        return INTERPRET_CONSTS[word]
    if word in INTERPRET_FUNCS:
        return INTERPRET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTERPRET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTERPRET_TOKEN.sub(_interpret_replace, text)
