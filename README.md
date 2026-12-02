# مكتبة interpret للغة APL

تفسير نماذج تعلم الآلة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `interpret`.

## التثبيت

```
عمار مكتبة تحميل interpret
```

أو من داخل مشروعك:

```apl
استورد interpret
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `interpret`، فلازم تكون متسطبة:

```
pip install interpret
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 62، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تفسير_ابي_أساس_يكسبلاناتيون_ميكسين` | `interpret.api.base.ExplanationMixin` | دالة |
| `تفسير_ابي_أساس_يكسبلاناتيون_ميكسين_بيانات` | `interpret.api.base.ExplanationMixin.data` | دالة |
| `تفسير_ابي_أساس_يكسبلاناتيون_ميكسين_فيسواليز` | `interpret.api.base.ExplanationMixin.visualize` | دالة |
| `تفسير_ابي_أساس_يكسبلينير_ميكسين` | `interpret.api.base.ExplainerMixin` | دالة |
| `تفسير_ابي_تيمبلاتيس_فيتور_قيمة_يكسبلاناتيون` | `interpret.api.templates.FeatureValueExplanation` | دالة |
| `تفسير_ابي_تيمبلاتيس_فيتور_قيمة_يكسبلاناتيون_بيانات` | `interpret.api.templates.FeatureValueExplanation.data` | دالة |
| `تفسير_ابي_تيمبلاتيس_فيتور_قيمة_يكسبلاناتيون_فيسواليز` | `interpret.api.templates.FeatureValueExplanation.visualize` | دالة |
| `تفسير_ديفيلوب_برينت_ديبوج_معلومات` | `interpret.develop.print_debug_info` | دالة |
| `تفسير_ديفيلوب_جلب_خيار` | `interpret.develop.get_option` | دالة |
| `تفسير_ديفيلوب_ديبوج_معلومات` | `interpret.develop.debug_info` | دالة |
| `تفسير_ديفيلوب_ديبوج_نمط` | `interpret.develop.debug_mode` | دالة |
| `تفسير_ديفيلوب_ديناميك_سيستيم_معلومات` | `interpret.develop.dynamic_system_info` | دالة |
| `تفسير_ديفيلوب_ريجيستير_سجل` | `interpret.develop.register_log` | دالة |
| `تفسير_ديفيلوب_ستاتيك_سيستيم_معلومات` | `interpret.develop.static_system_info` | دالة |
| `تفسير_ديفيلوب_ضبط_خيار` | `interpret.develop.set_option` | دالة |
| `تفسير_فيسوال_بلوت_بلوت_بار` | `interpret.visual.plot.plot_bar` | دالة |
| `تفسير_فيسوال_بلوت_بلوت_بيرفورمانك_كورف` | `interpret.visual.plot.plot_performance_curve` | دالة |
| `تفسير_فيسوال_بلوت_بلوت_بيرويس_هيتماب` | `interpret.visual.plot.plot_pairwise_heatmap` | دالة |
| `تفسير_فيسوال_بلوت_بلوت_دينسيتي` | `interpret.visual.plot.plot_density` | دالة |
| `تفسير_فيسوال_بلوت_بلوت_سطر` | `interpret.visual.plot.plot_line` | دالة |
| `تفسير_فيسوال_بلوت_بلوت_كونتينواوس_بار` | `interpret.visual.plot.plot_continuous_bar` | دالة |
| `تفسير_فيسوال_بلوت_بلوت_هوريزونتال_بار` | `interpret.visual.plot.plot_horizontal_bar` | دالة |
| `تفسير_فيسوال_بلوت_بلوت_يبم_مولتيبل_بولينس` | `interpret.visual.plot.plot_ebm_multiple_booleans` | دالة |
| `تفسير_فيسوال_بلوت_جلب_رتّب_ينديكسيس` | `interpret.visual.plot.get_sort_indexes` | دالة |
| `تفسير_فيسوال_بلوت_جلب_رتّب_ينديكسيس_1_د` | `interpret.visual.plot.get_sort_indexes_1d` | دالة |
| `تفسير_فيسوال_بلوت_جلب_رتّب_ينديكسيس_2_د` | `interpret.visual.plot.get_sort_indexes_2d` | دالة |
| `تفسير_فيسوال_بلوت_جلب_يكسبلاناتيون_فهرس` | `interpret.visual.plot.get_explanation_index` | دالة |
| `تفسير_فيسوال_بلوت_رتّب_خذ` | `interpret.visual.plot.sort_take` | دالة |
| `تفسير_فيسوال_بلوت_روليس_إلى_هتمل` | `interpret.visual.plot.rules_to_html` | دالة |
| `تفسير_فيسوال_بلوت_ملي_بلوت_هوريزونتال_بار` | `interpret.visual.plot.mli_plot_horizontal_bar` | دالة |
| `تفسير_فيسوال_بلوت_ملي_رتّب_خذ` | `interpret.visual.plot.mli_sort_take` | دالة |
| `تفسير_فيسوال_بلوت_يس_مولتيكلاس_جلوبال_بيانات_قاموس` | `interpret.visual.plot.is_multiclass_global_data_dict` | دالة |
| `تفسير_فيسوال_بلوت_يس_مولتيكلاس_لوكال_بيانات_قاموس` | `interpret.visual.plot.is_multiclass_local_data_dict` | دالة |
| `تفسير_فيسوال_داشبورد_اب_رونير` | `interpret.visual.dashboard.AppRunner` | دالة |
| `تفسير_فيسوال_داشبورد_اب_رونير_إيقاف` | `interpret.visual.dashboard.AppRunner.stop` | دالة |
| `تفسير_فيسوال_داشبورد_اب_رونير_بدء` | `interpret.visual.dashboard.AppRunner.start` | دالة |
| `تفسير_فيسوال_داشبورد_اب_رونير_بينج` | `interpret.visual.dashboard.AppRunner.ping` | دالة |
| `تفسير_فيسوال_داشبورد_اب_رونير_ديسبلي` | `interpret.visual.dashboard.AppRunner.display` | دالة |
| `تفسير_فيسوال_داشبورد_اب_رونير_ديسبلي_لينك` | `interpret.visual.dashboard.AppRunner.display_link` | دالة |
| `تفسير_فيسوال_داشبورد_اب_رونير_ريجيستير` | `interpret.visual.dashboard.AppRunner.register` | دالة |
| `تفسير_فيسوال_داشبورد_اب_رونير_ستاتوس` | `interpret.visual.dashboard.AppRunner.status` | دالة |
| `تفسير_فيسوال_داشبورد_ديسباتشير_اب` | `interpret.visual.dashboard.DispatcherApp` | دالة |
| `تفسير_فيسوال_داشبورد_ديسباتشير_اب_ريجيستير` | `interpret.visual.dashboard.DispatcherApp.register` | دالة |
| `تفسير_فيسوال_داشبورد_ديسباتشير_اب_وبج_يد` | `interpret.visual.dashboard.DispatcherApp.obj_id` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_بلاكبوكس_يكسبلينير` | `interpret.ext.examples.ExampleBlackboxExplainer` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_بلاكبوكس_يكسبلينير_يكسبلين_لوكال` | `interpret.ext.examples.ExampleBlackboxExplainer.explain_local` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_بيانات_يكسبلينير` | `interpret.ext.examples.ExampleDataExplainer` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_بيانات_يكسبلينير_يكسبلين_بيانات` | `interpret.ext.examples.ExampleDataExplainer.explain_data` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_بيرف_يكسبلينير` | `interpret.ext.examples.ExamplePerfExplainer` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_بيرف_يكسبلينير_يكسبلين_بيرف` | `interpret.ext.examples.ExamplePerfExplainer.explain_perf` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_جريبوكس_يكسبلينير` | `interpret.ext.examples.ExampleGreyboxExplainer` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_جريبوكس_يكسبلينير_يكسبلين_لوكال` | `interpret.ext.examples.ExampleGreyboxExplainer.explain_local` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_جلاسبوكس_يكسبلينير` | `interpret.ext.examples.ExampleGlassboxExplainer` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_جلاسبوكس_يكسبلينير_بريديكت` | `interpret.ext.examples.ExampleGlassboxExplainer.predict` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_جلاسبوكس_يكسبلينير_فيت` | `interpret.ext.examples.ExampleGlassboxExplainer.fit` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_جلاسبوكس_يكسبلينير_يكسبلين_لوكال` | `interpret.ext.examples.ExampleGlassboxExplainer.explain_local` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_فيسواليز_بروفيدير` | `interpret.ext.examples.ExampleVisualizeProvider` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_فيسواليز_بروفيدير_ريندير` | `interpret.ext.examples.ExampleVisualizeProvider.render` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_يكسبلاناتيون` | `interpret.ext.examples.ExampleExplanation` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_يكسبلاناتيون_بيانات` | `interpret.ext.examples.ExampleExplanation.data` | دالة |
| `تفسير_يكست_يكسامبليس_يكسامبل_يكسبلاناتيون_فيسواليز` | `interpret.ext.examples.ExampleExplanation.visualize` | دالة |
| `تفسير_يكست_يكستينسيون_وتيلس_حمّل_كلاس_يكستينسيونس` | `interpret.ext.extension_utils.load_class_extensions` | دالة |
| `تفسير_يكست_بروفيدير_بروفيدير_يكستينسيون_KEY` | `interpret.ext.provider.PROVIDER_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_بلاكبوكس_بلاكبوكس_يكستينسيون_KEY` | `interpret.ext.blackbox.BLACKBOX_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_بيانات_DATA_يكستينسيون_KEY` | `interpret.ext.data.DATA_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_بيرف_PERF_يكستينسيون_KEY` | `interpret.ext.perf.PERF_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_جريبوكس_جريبوكس_يكستينسيون_KEY` | `interpret.ext.greybox.GREYBOX_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_جلاسبوكس_جلاسبوكس_يكستينسيون_KEY` | `interpret.ext.glassbox.GLASSBOX_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_يكستينسيون_DATA_يكستينسيون_KEY` | `interpret.ext.extension.DATA_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_يكستينسيون_PERF_يكستينسيون_KEY` | `interpret.ext.extension.PERF_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_يكستينسيون_بروفيدير_يكستينسيون_KEY` | `interpret.ext.extension.PROVIDER_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_يكستينسيون_بلاكبوكس_يكستينسيون_KEY` | `interpret.ext.extension.BLACKBOX_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_يكستينسيون_جريبوكس_يكستينسيون_KEY` | `interpret.ext.extension.GREYBOX_EXTENSION_KEY` | ثابت |
| `تفسير_يكست_يكستينسيون_جلاسبوكس_يكستينسيون_KEY` | `interpret.ext.extension.GLASSBOX_EXTENSION_KEY` | ثابت |
