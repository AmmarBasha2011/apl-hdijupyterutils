"""مولّد تلقائياً — مكتبة hdijupyterutils لـ APL.

مكتبة hdijupyterutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hdijupyterutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HDIJUPYTERUTILS_FUNCS = {
    "هديجوبيتيروتيلس_جويد_وبجيكت_ويث_جويد": "hdijupyterutils.guid.ObjectWithGuid",
    "هديجوبيتيروتيلس_سجل_تسجيل_إعداد": "hdijupyterutils.log.logging_config",
    "هديجوبيتيروتيلس_سجل_سجل": "hdijupyterutils.log.Log",
    "هديجوبيتيروتيلس_سجل_سجل_خطأ": "hdijupyterutils.log.Log.error",
    "هديجوبيتيروتيلس_سجل_سجل_ديبوج": "hdijupyterutils.log.Log.debug",
    "هديجوبيتيروتيلس_سجل_سجل_معلومات": "hdijupyterutils.log.Log.info",
    "هديجوبيتيروتيلس_فيليسيستيمريديروريتير_ملف_سيستيم_ريدير_وريتير": "hdijupyterutils.filesystemreaderwriter.FileSystemReaderWriter",
    "هديجوبيتيروتيلس_فيليسيستيمريديروريتير_ملف_سيستيم_ريدير_وريتير_اقرأ_أسطر": "hdijupyterutils.filesystemreaderwriter.FileSystemReaderWriter.read_lines",
    "هديجوبيتيروتيلس_فيليسيستيمريديروريتير_ملف_سيستيم_ريدير_وريتير_وفيروريت_ويث_سطر": "hdijupyterutils.filesystemreaderwriter.FileSystemReaderWriter.overwrite_with_line",
    "هديجوبيتيروتيلس_فيليسيستيمريديروريتير_ملف_سيستيم_ريدير_وريتير_ينسور_مسار_يكسيستس": "hdijupyterutils.filesystemreaderwriter.FileSystemReaderWriter.ensure_path_exists",
    "هديجوبيتيروتيلس_فيليسيستيمريديروريتير_ملف_سيستيم_ريدير_وريتير_ينسور_ملف_يكسيستس": "hdijupyterutils.filesystemreaderwriter.FileSystemReaderWriter.ensure_file_exists",
    "هديجوبيتيروتيلس_فيليهاندلير_ماجيكس_ملف_هاندلير": "hdijupyterutils.filehandler.MagicsFileHandler",
    "هديجوبيتيروتيلس_كونفيجوراتيون_وفيريد": "hdijupyterutils.configuration.override",
    "هديجوبيتيروتيلس_كونفيجوراتيون_وفيريد_كل": "hdijupyterutils.configuration.override_all",
    "هديجوبيتيروتيلس_كونفيجوراتيون_ويث_وفيريد": "hdijupyterutils.configuration.with_override",
    "هديجوبيتيروتيلس_وتيلس_اربط_باثس": "hdijupyterutils.utils.join_paths",
    "هديجوبيتيروتيلس_وتيلس_جلب_ينستانك_يد": "hdijupyterutils.utils.get_instance_id",
    "هديجوبيتيروتيلس_وتيلس_جينيرات_ويد": "hdijupyterutils.utils.generate_uuid",
    "هديجوبيتيروتيلس_وتيلس_يكسباند_مسار": "hdijupyterutils.utils.expand_path",
    "هديجوبيتيروتيلس_يبيثونديسبلي_يبيثون_ديسبلي": "hdijupyterutils.ipythondisplay.IpythonDisplay",
    "هديجوبيتيروتيلس_يبيثونديسبلي_يبيثون_ديسبلي_اكتب": "hdijupyterutils.ipythondisplay.IpythonDisplay.write",
    "هديجوبيتيروتيلس_يبيثونديسبلي_يبيثون_ديسبلي_ديسبلي": "hdijupyterutils.ipythondisplay.IpythonDisplay.display",
    "هديجوبيتيروتيلس_يبيثونديسبلي_يبيثون_ديسبلي_ستداوت_فلوش": "hdijupyterutils.ipythondisplay.IpythonDisplay.stdout_flush",
    "هديجوبيتيروتيلس_يبيثونديسبلي_يبيثون_ديسبلي_ستدير_فلوش": "hdijupyterutils.ipythondisplay.IpythonDisplay.stderr_flush",
    "هديجوبيتيروتيلس_يبيثونديسبلي_يبيثون_ديسبلي_سيند_خطأ": "hdijupyterutils.ipythondisplay.IpythonDisplay.send_error",
    "هديجوبيتيروتيلس_يبيثونديسبلي_يبيثون_ديسبلي_هتمل": "hdijupyterutils.ipythondisplay.IpythonDisplay.html",
    "هديجوبيتيروتيلس_يبيثونديسبلي_يبيثون_ديسبلي_وريتيلن": "hdijupyterutils.ipythondisplay.IpythonDisplay.writeln",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_سوبميت_بوتون": "hdijupyterutils.ipywidgetfactory.SubmitButton",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_سوبميت_بوتون_سوبميت_كليكيد": "hdijupyterutils.ipywidgetfactory.SubmitButton.submit_clicked",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_اوتبوت": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_output",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_باسورد": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_password",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_بوتون": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_button",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_تاب": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_tab",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_تشيكبوكس": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_checkbox",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_توجل_بوتونس": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_toggle_buttons",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_دروبدون": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_dropdown",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_سوبميت_بوتون": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_submit_button",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_فبوكس": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_vbox",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_نص": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_text",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_نص_اري": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_text_area",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_هبوكس": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_hbox",
    "هديجوبيتيروتيلس_يبيويدجيتفاكتوري_يبي_ويدجيت_فاكتوري_جلب_هتمل": "hdijupyterutils.ipywidgetfactory.IpyWidgetFactory.get_html",
    "هديجوبيتيروتيلس_يفينتس_يفينتس": "hdijupyterutils.events.Events",
    "هديجوبيتيروتيلس_يفينتس_يفينتس_جلب_وتك_تاريخ_وقت": "hdijupyterutils.events.Events.get_utc_date_time",
    "هديجوبيتيروتيلس_يفينتس_يفينتس_سيند_إلى_هاندلير": "hdijupyterutils.events.Events.send_to_handler",
    "هديجوبيتيروتيلس_يفينتشاندلير_يفينتس_هاندلير": "hdijupyterutils.eventshandler.EventsHandler",
    "هديجوبيتيروتيلس_يفينتشاندلير_يفينتس_هاندلير_هاندل_يفينت": "hdijupyterutils.eventshandler.EventsHandler.handle_event",
}

HDIJUPYTERUTILS_CONSTS = {
    "هديجوبيتيروتيلس_سجل_تسجيل_إعداد_CLASS_NAME": "hdijupyterutils.log.LOGGING_CONFIG_CLASS_NAME",
    "هديجوبيتيروتيلس_كونستانتس_EVENT_NAME": "hdijupyterutils.constants.EVENT_NAME",
    "هديجوبيتيروتيلس_كونستانتس_تسجيل_إعداد_CLASS_NAME": "hdijupyterutils.constants.LOGGING_CONFIG_CLASS_NAME",
    "هديجوبيتيروتيلس_كونستانتس_تيميستامب": "hdijupyterutils.constants.TIMESTAMP",
    "هديجوبيتيروتيلس_كونستانتس_يفينتس_هاندلير_CLASS_NAME": "hdijupyterutils.constants.EVENTS_HANDLER_CLASS_NAME",
    "هديجوبيتيروتيلس_كونستانتس_ينستانك_ID": "hdijupyterutils.constants.INSTANCE_ID",
    "هديجوبيتيروتيلس_يفينتس_ينستانك_ID": "hdijupyterutils.events.INSTANCE_ID",
}

IMPORT_MODULES = ['hdijupyterutils', 'hdijupyterutils.configuration', 'hdijupyterutils.constants', 'hdijupyterutils.events', 'hdijupyterutils.eventshandler', 'hdijupyterutils.filehandler', 'hdijupyterutils.filesystemreaderwriter', 'hdijupyterutils.guid', 'hdijupyterutils.ipythondisplay', 'hdijupyterutils.ipywidgetfactory', 'hdijupyterutils.log', 'hdijupyterutils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hdijupyterutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HDIJUPYTERUTILS_HELP = [
    "# hdijupyterutils - مكتبة hdijupyterutils للغة APL",
]

_HDIJUPYTERUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hdijupyterutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HDIJUPYTERUTILS_CONSTS:
        return HDIJUPYTERUTILS_CONSTS[word]
    if word in HDIJUPYTERUTILS_FUNCS:
        return HDIJUPYTERUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HDIJUPYTERUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HDIJUPYTERUTILS_TOKEN.sub(_hdijupyterutils_replace, text)
