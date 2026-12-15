"""مولّد تلقائياً — مكتبة libnmap لـ APL.

مكتبة libnmap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libnmap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBNMAP_FUNCS = {
    "ليبنماب_بارسير_نماب_بارسير": "libnmap.parser.NmapParser",
    "ليبنماب_بارسير_نماب_بارسير_استثناء": "libnmap.parser.NmapParserException",
    "ليبنماب_بارسير_نماب_بارسير_بارس": "libnmap.parser.NmapParser.parse",
    "ليبنماب_بارسير_نماب_بارسير_بارس_فرومديكت": "libnmap.parser.NmapParser.parse_fromdict",
    "ليبنماب_بارسير_نماب_بارسير_بارس_فرومسترينج": "libnmap.parser.NmapParser.parse_fromstring",
    "ليبنماب_بارسير_نماب_بارسير_بارس_فرومفيل": "libnmap.parser.NmapParser.parse_fromfile",
    "ليبنماب_بروسيس_مين": "libnmap.process.main",
    "ليبنماب_بروسيس_نماب_بروسيس": "libnmap.process.NmapProcess",
    "ليبنماب_بروسيس_نماب_بروسيس_إيقاف": "libnmap.process.NmapProcess.stop",
    "ليبنماب_بروسيس_نماب_بروسيس_جلب_كوماند_سطر": "libnmap.process.NmapProcess.get_command_line",
    "ليبنماب_بروسيس_نماب_بروسيس_سودو_شغّل": "libnmap.process.NmapProcess.sudo_run",
    "ليبنماب_بروسيس_نماب_بروسيس_سودو_شغّل_باكجراوند": "libnmap.process.NmapProcess.sudo_run_background",
    "ليبنماب_بروسيس_نماب_بروسيس_شغّل": "libnmap.process.NmapProcess.run",
    "ليبنماب_بروسيس_نماب_بروسيس_شغّل_باكجراوند": "libnmap.process.NmapProcess.run_background",
    "ليبنماب_بروسيس_نماب_بروسيس_هل_رونينج": "libnmap.process.NmapProcess.is_running",
    "ليبنماب_بروسيس_نماب_بروسيس_هل_سوكسيسفول": "libnmap.process.NmapProcess.is_successful",
    "ليبنماب_بروسيس_نماب_بروسيس_يملك_تيرميناتيد": "libnmap.process.NmapProcess.has_terminated",
    "ليبنماب_بروسيس_نماب_بروسيس_يملك_فيليد": "libnmap.process.NmapProcess.has_failed",
    "ليبنماب_بروسيس_نماب_تاسك": "libnmap.process.NmapTask",
    "ليبنماب_بلوجينس_باكيندبلوجين_فاكتوري_باكيند_بلوجين_فاكتوري": "libnmap.plugins.backendpluginFactory.BackendPluginFactory",
    "ليبنماب_بلوجينس_باكيندبلوجين_فاكتوري_باكيند_بلوجين_فاكتوري_إنشاء": "libnmap.plugins.backendpluginFactory.BackendPluginFactory.create",
    "ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين": "libnmap.plugins.backendplugin.NmapBackendPlugin",
    "ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين_أدرج": "libnmap.plugins.backendplugin.NmapBackendPlugin.insert",
    "ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين_احذف": "libnmap.plugins.backendplugin.NmapBackendPlugin.delete",
    "ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين_جلب": "libnmap.plugins.backendplugin.NmapBackendPlugin.get",
    "ليبنماب_بلوجينس_باكيندبلوجين_نماب_باكيند_بلوجين_جيتال": "libnmap.plugins.backendplugin.NmapBackendPlugin.getall",
    "ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين": "libnmap.plugins.sql.NmapSqlPlugin",
    "ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين_أدرج": "libnmap.plugins.sql.NmapSqlPlugin.insert",
    "ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين_احذف": "libnmap.plugins.sql.NmapSqlPlugin.delete",
    "ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين_جلب": "libnmap.plugins.sql.NmapSqlPlugin.get",
    "ليبنماب_بلوجينس_سقل_نماب_سقل_بلوجين_جيتال": "libnmap.plugins.sql.NmapSqlPlugin.getall",
    "ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين": "libnmap.plugins.mongodb.NmapMongodbPlugin",
    "ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين_أدرج": "libnmap.plugins.mongodb.NmapMongodbPlugin.insert",
    "ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين_احذف": "libnmap.plugins.mongodb.NmapMongodbPlugin.delete",
    "ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين_جلب": "libnmap.plugins.mongodb.NmapMongodbPlugin.get",
    "ليبنماب_بلوجينس_مونجودب_نماب_مونجودب_بلوجين_جيتال": "libnmap.plugins.mongodb.NmapMongodbPlugin.getall",
    "ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين": "libnmap.plugins.es.NmapElasticsearchPlugin",
    "ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين_أدرج": "libnmap.plugins.es.NmapElasticsearchPlugin.insert",
    "ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين_احذف": "libnmap.plugins.es.NmapElasticsearchPlugin.delete",
    "ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين_جلب": "libnmap.plugins.es.NmapElasticsearchPlugin.get",
    "ليبنماب_بلوجينس_يس_نماب_يلاستيكسيرتش_بلوجين_جيتال": "libnmap.plugins.es.NmapElasticsearchPlugin.getall",
    "ليبنماب_ديف_قاموس_ديفير": "libnmap.diff.DictDiffer",
    "ليبنماب_ديف_قاموس_ديفير_اديد": "libnmap.diff.DictDiffer.added",
    "ليبنماب_ديف_قاموس_ديفير_تشانجيد": "libnmap.diff.DictDiffer.changed",
    "ليبنماب_ديف_قاموس_ديفير_ريموفيد": "libnmap.diff.DictDiffer.removed",
    "ليبنماب_ديف_قاموس_ديفير_ونتشانجيد": "libnmap.diff.DictDiffer.unchanged",
    "ليبنماب_ديف_نماب_ديف": "libnmap.diff.NmapDiff",
    "ليبنماب_ديف_نماب_ديف_استثناء": "libnmap.diff.NmapDiffException",
    "ليبنماب_ريبورتجسون_ريبورت_ديكودير": "libnmap.reportjson.ReportDecoder",
    "ليبنماب_ريبورتجسون_ريبورت_ديكودير_ديكود": "libnmap.reportjson.ReportDecoder.decode",
    "ليبنماب_ريبورتجسون_ريبورت_ينكودير": "libnmap.reportjson.ReportEncoder",
    "ليبنماب_ريبورتجسون_ريبورت_ينكودير_افتراضي": "libnmap.reportjson.ReportEncoder.default",
    "ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت": "libnmap.objects.report.NmapReport",
    "ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_جلب_راو_بيانات": "libnmap.objects.report.NmapReport.get_raw_data",
    "ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_جلب_قاموس": "libnmap.objects.report.NmapReport.get_dict",
    "ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_جلب_هوست_بيد": "libnmap.objects.report.NmapReport.get_host_byid",
    "ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_ديف": "libnmap.objects.report.NmapReport.diff",
    "ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_ساف": "libnmap.objects.report.NmapReport.save",
    "ليبنماب_وبجيكتس_ريبورت_نماب_ريبورت_هل_كونسيستينت": "libnmap.objects.report.NmapReport.is_consistent",
    "ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك": "libnmap.objects.service.NmapService",
    "ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك_افتح": "libnmap.objects.service.NmapService.open",
    "ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك_تشانجيد": "libnmap.objects.service.NmapService.changed",
    "ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك_جلب_قاموس": "libnmap.objects.service.NmapService.get_dict",
    "ليبنماب_وبجيكتس_سيرفيك_نماب_سيرفيك_ديف": "libnmap.objects.service.NmapService.diff",
    "ليبنماب_وبجيكتس_كب_CPE": "libnmap.objects.cpe.CPE",
    "ليبنماب_وبجيكتس_كب_CPE_جلب_جزء": "libnmap.objects.cpe.CPE.get_part",
    "ليبنماب_وبجيكتس_كب_CPE_جلب_حدّث": "libnmap.objects.cpe.CPE.get_update",
    "ليبنماب_وبجيكتس_كب_CPE_جلب_ضرب": "libnmap.objects.cpe.CPE.get_product",
    "ليبنماب_وبجيكتس_كب_CPE_جلب_فيرسيون": "libnmap.objects.cpe.CPE.get_version",
    "ليبنماب_وبجيكتس_كب_CPE_جلب_فيندور": "libnmap.objects.cpe.CPE.get_vendor",
    "ليبنماب_وبجيكتس_كب_CPE_جلب_لانجواج": "libnmap.objects.cpe.CPE.get_language",
    "ليبنماب_وبجيكتس_كب_CPE_جلب_يديتيون": "libnmap.objects.cpe.CPE.get_edition",
    "ليبنماب_وبجيكتس_كب_CPE_هل_ابليكاتيون": "libnmap.objects.cpe.CPE.is_application",
    "ليبنماب_وبجيكتس_كب_CPE_هل_هاردوار": "libnmap.objects.cpe.CPE.is_hardware",
    "ليبنماب_وبجيكتس_كب_CPE_هل_وبيراتينج_سيستيم": "libnmap.objects.cpe.CPE.is_operating_system",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست": "libnmap.objects.host.NmapHost",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_تشانجيد": "libnmap.objects.host.NmapHost.changed",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_افتح_بورتس": "libnmap.objects.host.NmapHost.get_open_ports",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_بورتس": "libnmap.objects.host.NmapHost.get_ports",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_سيرفيك": "libnmap.objects.host.NmapHost.get_service",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_سيرفيك_بيد": "libnmap.objects.host.NmapHost.get_service_byid",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_جلب_قاموس": "libnmap.objects.host.NmapHost.get_dict",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_ديف": "libnmap.objects.host.NmapHost.diff",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_هل_وب": "libnmap.objects.host.NmapHost.is_up",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_وس_بورتس_وسيد": "libnmap.objects.host.NmapHost.os_ports_used",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_وس_طابق_بروبابيليتيس": "libnmap.objects.host.NmapHost.os_match_probabilities",
    "ليبنماب_وبجيكتس_هوست_نماب_هوست_وس_كلاس_بروبابيليتيس": "libnmap.objects.host.NmapHost.os_class_probabilities",
    "ليبنماب_وبجيكتس_وس_OSFP_بورت_وسيد": "libnmap.objects.os.OSFPPortUsed",
    "ليبنماب_وبجيكتس_وس_نماب_OS_طابق": "libnmap.objects.os.NmapOSMatch",
    "ليبنماب_وبجيكتس_وس_نماب_OS_طابق_أضف_وسكلاس": "libnmap.objects.os.NmapOSMatch.add_osclass",
    "ليبنماب_وبجيكتس_وس_نماب_OS_طابق_جلب_كب": "libnmap.objects.os.NmapOSMatch.get_cpe",
    "ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت": "libnmap.objects.os.NmapOSFingerprint",
    "ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت_جلب_وسماتش": "libnmap.objects.os.NmapOSFingerprint.get_osmatch",
    "ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت_وس_كبيليست": "libnmap.objects.os.NmapOSFingerprint.os_cpelist",
    "ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت_وسكلاس": "libnmap.objects.os.NmapOSFingerprint.osclass",
    "ليبنماب_وبجيكتس_وس_نماب_OS_فينجيربرينت_وسماتش": "libnmap.objects.os.NmapOSFingerprint.osmatch",
    "ليبنماب_وبجيكتس_وس_نماب_OS_كلاس": "libnmap.objects.os.NmapOSClass",
}

LIBNMAP_CONSTS = {
}

IMPORT_MODULES = ['libnmap', 'libnmap.diff', 'libnmap.objects.cpe', 'libnmap.objects.host', 'libnmap.objects.os', 'libnmap.objects.report', 'libnmap.objects.service', 'libnmap.parser', 'libnmap.plugins.backendplugin', 'libnmap.plugins.backendpluginFactory', 'libnmap.plugins.es', 'libnmap.plugins.mongodb', 'libnmap.plugins.sql', 'libnmap.process', 'libnmap.reportjson']
IMPORT_CHECK = r"(?<![\w.])(?:libnmap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBNMAP_HELP = [
    "# libnmap - مكتبة libnmap للغة APL",
]

_LIBNMAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libnmap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBNMAP_CONSTS:
        return LIBNMAP_CONSTS[word]
    if word in LIBNMAP_FUNCS:
        return LIBNMAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBNMAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBNMAP_TOKEN.sub(_libnmap_replace, text)
