"""مولّد تلقائياً — مكتبة flclient لـ APL.

مكتبة flclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLCLIENT_FUNCS = {
    "فلكلينت_فلكلينت_افتراضي_بريفيكس_نص": "flclient.flclient.default_prefix_string",
    "فلكلينت_فلكلينت_افتراضي_بريفيكسيس": "flclient.flclient.default_prefixes",
    "فلكلينت_فلكلينت_ديكود_جسون_قيمة": "flclient.flclient.decode_json_value",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت": "flclient.flclient.FitLayoutClient",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_أضف_تاج": "flclient.flclient.FitLayoutClient.add_tag",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_أضف_كواد_ليتيرال": "flclient.flclient.FitLayoutClient.add_quad_literal",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_أضف_كواد_وبجيكت": "flclient.flclient.FitLayoutClient.add_quad_object",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_احذف_ارتيفاكت": "flclient.flclient.FitLayoutClient.delete_artifact",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_احذف_كواد": "flclient.flclient.FitLayoutClient.delete_quad",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_ارتيفاكتس": "flclient.flclient.FitLayoutClient.artifacts",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_امسح_ريبوسيتوري": "flclient.flclient.FitLayoutClient.clear_repository",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_بينج": "flclient.flclient.FitLayoutClient.ping",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_جلب_ارتيفاكت": "flclient.flclient.FitLayoutClient.get_artifact",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_جلب_ارتيفاكت_معلومات": "flclient.flclient.FitLayoutClient.get_artifact_info",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_جلب_ارتيفاكت_يماج": "flclient.flclient.FitLayoutClient.get_artifact_image",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_ريبو_يندبوينت": "flclient.flclient.FitLayoutClient.repo_endpoint",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_سبارقل": "flclient.flclient.FitLayoutClient.sparql",
    "فلكلينت_فلكلينت_فيت_لياوت_كلينت_ينفوك_ارتيفاكت_سيرفيك": "flclient.flclient.FitLayoutClient.invoke_artifact_service",
    "فلكلينت_كلي_ب": "flclient.cli.p",
    "فلكلينت_كلي_فيت_لياوت_CLI": "flclient.cli.FitLayoutCLI",
    "فلكلينت_كلي_فيت_لياوت_CLI_احذف_ارتيفاكت": "flclient.cli.FitLayoutCLI.delete_artifact",
    "فلكلينت_كلي_فيت_لياوت_CLI_امسح_ريبوسيتوري": "flclient.cli.FitLayoutCLI.clear_repository",
    "فلكلينت_كلي_فيت_لياوت_CLI_بينج": "flclient.cli.FitLayoutCLI.ping",
    "فلكلينت_كلي_فيت_لياوت_CLI_جلب_ارتيفاكت": "flclient.cli.FitLayoutCLI.get_artifact",
    "فلكلينت_كلي_فيت_لياوت_CLI_جلب_ارتيفاكتس": "flclient.cli.FitLayoutCLI.get_artifacts",
    "فلكلينت_كلي_فيت_لياوت_CLI_ريندير": "flclient.cli.FitLayoutCLI.render",
    "فلكلينت_كلي_فيت_لياوت_CLI_سيجمينت": "flclient.cli.FitLayoutCLI.segment",
    "فلكلينت_كلي_فيت_لياوت_CLI_فرّغ": "flclient.cli.FitLayoutCLI.dump",
    "فلكلينت_كلي_فيت_لياوت_CLI_قائمة_ارتيفاكتس": "flclient.cli.FitLayoutCLI.list_artifacts",
    "فلكلينت_كلي_فيت_لياوت_CLI_قائمة_تاجس": "flclient.cli.FitLayoutCLI.list_tags",
    "فلكلينت_كلي_فيت_لياوت_CLI_كويري": "flclient.cli.FitLayoutCLI.query",
    "فلكلينت_كلي_فيت_لياوت_CLI_معلومات": "flclient.cli.FitLayoutCLI.info",
    "فلكلينت_كلي_فيت_لياوت_CLI_يكسبورت": "flclient.cli.FitLayoutCLI.export",
    "فلكلينت_كلي_فيت_لياوت_CLI_يكسبورت_ارتيفاكت": "flclient.cli.FitLayoutCLI.export_artifact",
    "فلكلينت_كلي_فيت_لياوت_CLI_يكسبورت_يماج": "flclient.cli.FitLayoutCLI.export_image",
    "فلكلينت_كلي_فيت_لياوت_CLI_يمبورت_ملف": "flclient.cli.FitLayoutCLI.import_file",
    "فلكلينت_كلي_مين": "flclient.cli.main",
}

FLCLIENT_CONSTS = {
    "فلكلينت_BOX": "flclient.BOX",
    "فلكلينت_R": "flclient.R",
    "فلكلينت_SEGM": "flclient.SEGM",
    "فلكلينت_فلكلينت_BOX": "flclient.flclient.BOX",
    "فلكلينت_فلكلينت_FL": "flclient.flclient.FL",
    "فلكلينت_فلكلينت_R": "flclient.flclient.R",
    "فلكلينت_فلكلينت_SEGM": "flclient.flclient.SEGM",
    "فلكلينت_كلي_BOX": "flclient.cli.BOX",
    "فلكلينت_كلي_R": "flclient.cli.R",
    "فلكلينت_كلي_SEGM": "flclient.cli.SEGM",
}

IMPORT_MODULES = ['flclient', 'flclient.cli', 'flclient.flclient']
IMPORT_CHECK = r"(?<![\w.])(?:flclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLCLIENT_HELP = [
    "# flclient - مكتبة flclient للغة APL",
]

_FLCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLCLIENT_CONSTS:
        return FLCLIENT_CONSTS[word]
    if word in FLCLIENT_FUNCS:
        return FLCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLCLIENT_TOKEN.sub(_flclient_replace, text)
