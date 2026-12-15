# مكتبة libnmap للغة APL

مكتبة libnmap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libnmap`.

## التثبيت

```
عمار مكتبة تحميل libnmap
```

أو من داخل مشروعك:

```apl
استورد libnmap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libnmap`، فلازم تكون متسطبة:

```
pip install python-libnmap
```

## الكلمات اللي بتضيفها

**97 عنصراً عربياً** (الدوال: 97، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبنماب_بارسير_نماب_بارسير` | `libnmap.parser.NmapParser` | دالة |
| `ليبنماب_بارسير_نماب_بارسير_استثناء` | `libnmap.parser.NmapParserException` | دالة |
| `ليبنماب_بارسير_نماب_بارسير_بارس` | `libnmap.parser.NmapParser.parse` | دالة |
| `ليبنماب_بارسير_نماب_بارسير_بارس_فرومديكت` | `libnmap.parser.NmapParser.parse_fromdict` | دالة |
| `ليبنماب_بارسير_نماب_بارسير_بارس_فرومسترينج` | `libnmap.parser.NmapParser.parse_fromstring` | دالة |
| `ليبنماب_بارسير_نماب_بارسير_بارس_فرومفيل` | `libnmap.parser.NmapParser.parse_fromfile` | دالة |
| `ليبنماب_بروسيس_مين` | `libnmap.process.main` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس` | `libnmap.process.NmapProcess` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_إيقاف` | `libnmap.process.NmapProcess.stop` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_جلب_كوماند_سطر` | `libnmap.process.NmapProcess.get_command_line` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_سودو_شغّل` | `libnmap.process.NmapProcess.sudo_run` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_سودو_شغّل_باكجراوند` | `libnmap.process.NmapProcess.sudo_run_background` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_شغّل` | `libnmap.process.NmapProcess.run` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_شغّل_باكجراوند` | `libnmap.process.NmapProcess.run_background` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_هل_رونينج` | `libnmap.process.NmapProcess.is_running` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_هل_سوكسيسفول` | `libnmap.process.NmapProcess.is_successful` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_يملك_تيرميناتيد` | `libnmap.process.NmapProcess.has_terminated` | دالة |
| `ليبنماب_بروسيس_نماب_بروسيس_يملك_فيليد` | `libnmap.process.NmapProcess.has_failed` | دالة |
| `ليبنماب_بروسيس_نماب_تاسك` | `libnmap.process.NmapTask` | دالة |
| `ليبنماب_بلوجينس_باكيندبلوجين_فاكتوري_باكيند_بلوجين_فاكتوري` | `libnmap.plugins.backendpluginFactory.BackendPluginFactory` | دالة |
| `ليبنماب_بلوجينس_باكيندبلوجين_فاكتوري_باكيند_بلوجين_فاكتوري_إنشاء` | `libnmap.plugins.backendpluginFactory.BackendPluginFactory.create` | دالة |
| `ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين` | `libnmap.plugins.backendplugin.NmapBackendPlugin` | دالة |
| `ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين_أدرج` | `libnmap.plugins.backendplugin.NmapBackendPlugin.insert` | دالة |
| `ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين_احذف` | `libnmap.plugins.backendplugin.NmapBackendPlugin.delete` | دالة |
| `ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين_جلب` | `libnmap.plugins.backendplugin.NmapBackendPlugin.get` | دالة |
| `ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين_جيتال` | `libnmap.plugins.backendplugin.NmapBackendPlugin.getall` | دالة |
| `ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين` | `libnmap.plugins.sql.NmapSqlPlugin` | دالة |
| `ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين_أدرج` | `libnmap.plugins.sql.NmapSqlPlugin.insert` | دالة |
| `ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين_احذف` | `libnmap.plugins.sql.NmapSqlPlugin.delete` | دالة |
| `ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين_جلب` | `libnmap.plugins.sql.NmapSqlPlugin.get` | دالة |
| `ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين_جيتال` | `libnmap.plugins.sql.NmapSqlPlugin.getall` | دالة |
| `ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين` | `libnmap.plugins.mongodb.NmapMongodbPlugin` | دالة |
| `ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين_أدرج` | `libnmap.plugins.mongodb.NmapMongodbPlugin.insert` | دالة |
| `ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين_احذف` | `libnmap.plugins.mongodb.NmapMongodbPlugin.delete` | دالة |
| `ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين_جلب` | `libnmap.plugins.mongodb.NmapMongodbPlugin.get` | دالة |
| `ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين_جيتال` | `libnmap.plugins.mongodb.NmapMongodbPlugin.getall` | دالة |
| `ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين` | `libnmap.plugins.es.NmapElasticsearchPlugin` | دالة |
| `ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين_أدرج` | `libnmap.plugins.es.NmapElasticsearchPlugin.insert` | دالة |
| `ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين_احذف` | `libnmap.plugins.es.NmapElasticsearchPlugin.delete` | دالة |
| `ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين_جلب` | `libnmap.plugins.es.NmapElasticsearchPlugin.get` | دالة |
| `ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين_جيتال` | `libnmap.plugins.es.NmapElasticsearchPlugin.getall` | دالة |
| `ليبنماب_ديف_قاموس_ديفير` | `libnmap.diff.DictDiffer` | دالة |
| `ليبنماب_ديف_قاموس_ديفير_اديد` | `libnmap.diff.DictDiffer.added` | دالة |
| `ليبنماب_ديف_قاموس_ديفير_تشانجيد` | `libnmap.diff.DictDiffer.changed` | دالة |
| `ليبنماب_ديف_قاموس_ديفير_ريموفيد` | `libnmap.diff.DictDiffer.removed` | دالة |
| `ليبنماب_ديف_قاموس_ديفير_ونتشانجيد` | `libnmap.diff.DictDiffer.unchanged` | دالة |
| `ليبنماب_ديف_نماب_ديف` | `libnmap.diff.NmapDiff` | دالة |
| `ليبنماب_ديف_نماب_ديف_استثناء` | `libnmap.diff.NmapDiffException` | دالة |
| `ليبنماب_ريبورتجسون_ريبورت_ديكودير` | `libnmap.reportjson.ReportDecoder` | دالة |
| `ليبنماب_ريبورتجسون_ريبورت_ديكودير_ديكود` | `libnmap.reportjson.ReportDecoder.decode` | دالة |
| `ليبنماب_ريبورتجسون_ريبورت_ينكودير` | `libnmap.reportjson.ReportEncoder` | دالة |
| `ليبنماب_ريبورتجسون_ريبورت_ينكودير_افتراضي` | `libnmap.reportjson.ReportEncoder.default` | دالة |
| `ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت` | `libnmap.objects.report.NmapReport` | دالة |
| `ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_جلب_راو_بيانات` | `libnmap.objects.report.NmapReport.get_raw_data` | دالة |
| `ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_جلب_قاموس` | `libnmap.objects.report.NmapReport.get_dict` | دالة |
| `ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_جلب_هوست_بيد` | `libnmap.objects.report.NmapReport.get_host_byid` | دالة |
| `ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_ديف` | `libnmap.objects.report.NmapReport.diff` | دالة |
| `ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_ساف` | `libnmap.objects.report.NmapReport.save` | دالة |
| `ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_هل_كونسيستينت` | `libnmap.objects.report.NmapReport.is_consistent` | دالة |
| `ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك` | `libnmap.objects.service.NmapService` | دالة |
| `ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك_افتح` | `libnmap.objects.service.NmapService.open` | دالة |
| `ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك_تشانجيد` | `libnmap.objects.service.NmapService.changed` | دالة |
| `ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك_جلب_قاموس` | `libnmap.objects.service.NmapService.get_dict` | دالة |
| `ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك_ديف` | `libnmap.objects.service.NmapService.diff` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE` | `libnmap.objects.cpe.CPE` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_جلب_جزء` | `libnmap.objects.cpe.CPE.get_part` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_جلب_حدّث` | `libnmap.objects.cpe.CPE.get_update` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_جلب_ضرب` | `libnmap.objects.cpe.CPE.get_product` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_جلب_فيرسيون` | `libnmap.objects.cpe.CPE.get_version` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_جلب_فيندور` | `libnmap.objects.cpe.CPE.get_vendor` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_جلب_لانجواج` | `libnmap.objects.cpe.CPE.get_language` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_جلب_يديتيون` | `libnmap.objects.cpe.CPE.get_edition` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_هل_ابليكاتيون` | `libnmap.objects.cpe.CPE.is_application` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_هل_هاردوار` | `libnmap.objects.cpe.CPE.is_hardware` | دالة |
| `ليبنماب_وبجيكتس_كب_CPE_هل_وبيراتينج_سيستيم` | `libnmap.objects.cpe.CPE.is_operating_system` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست` | `libnmap.objects.host.NmapHost` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_تشانجيد` | `libnmap.objects.host.NmapHost.changed` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_افتح_بورتس` | `libnmap.objects.host.NmapHost.get_open_ports` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_بورتس` | `libnmap.objects.host.NmapHost.get_ports` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_سيرفيك` | `libnmap.objects.host.NmapHost.get_service` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_سيرفيك_بيد` | `libnmap.objects.host.NmapHost.get_service_byid` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_قاموس` | `libnmap.objects.host.NmapHost.get_dict` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_ديف` | `libnmap.objects.host.NmapHost.diff` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_هل_وب` | `libnmap.objects.host.NmapHost.is_up` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_وس_بورتس_وسيد` | `libnmap.objects.host.NmapHost.os_ports_used` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_وس_طابق_بروبابيليتيس` | `libnmap.objects.host.NmapHost.os_match_probabilities` | دالة |
| `ليبنماب_وبجيكتس_هوست_نماب_هوست_وس_كلاس_بروبابيليتيس` | `libnmap.objects.host.NmapHost.os_class_probabilities` | دالة |
| `ليبنماب_وبجيكتس_وس_OSFP_بورت_وسيد` | `libnmap.objects.os.OSFPPortUsed` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_طابق` | `libnmap.objects.os.NmapOSMatch` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_طابق_أضف_وسكلاس` | `libnmap.objects.os.NmapOSMatch.add_osclass` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_طابق_جلب_كب` | `libnmap.objects.os.NmapOSMatch.get_cpe` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت` | `libnmap.objects.os.NmapOSFingerprint` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت_جلب_وسماتش` | `libnmap.objects.os.NmapOSFingerprint.get_osmatch` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت_وس_كبيليست` | `libnmap.objects.os.NmapOSFingerprint.os_cpelist` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت_وسكلاس` | `libnmap.objects.os.NmapOSFingerprint.osclass` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت_وسماتش` | `libnmap.objects.os.NmapOSFingerprint.osmatch` | دالة |
| `ليبنماب_وبجيكتس_وس_نماب_OS_كلاس` | `libnmap.objects.os.NmapOSClass` | دالة |
