"""مولّد تلقائياً — مكتبة oslo_context لـ APL.

مكتبة oslo_context للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_context، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_CONTEXT_FUNCS = {
    "وسلو_كونتيكست_كونتيكست_جلب_ادمين_كونتيكست": "oslo_context.context.get_admin_context",
    "وسلو_كونتيكست_كونتيكست_جلب_كورينت": "oslo_context.context.get_current",
    "وسلو_كونتيكست_كونتيكست_جلب_كونتيكست_فروم_فونكتيون_اند_ارجس": "oslo_context.context.get_context_from_function_and_args",
    "وسلو_كونتيكست_كونتيكست_جينيرات_ريكويست_يد": "oslo_context.context.generate_request_id",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست": "oslo_context.context.RequestContext",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_إلى_بوليسي_قيم": "oslo_context.context.RequestContext.to_policy_values",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_إلى_قاموس": "oslo_context.context.RequestContext.to_dict",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_تشيك_هل_ادمين": "oslo_context.context.RequestContext.check_is_admin",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_جلب_تسجيل_قيم": "oslo_context.context.RequestContext.get_logging_values",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_حدّث_ستور": "oslo_context.context.RequestContext.update_store",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_ريداكتيد_انسخ": "oslo_context.context.RequestContext.redacted_copy",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_فروم_قاموس": "oslo_context.context.RequestContext.from_dict",
    "وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_فروم_ينفيرون": "oslo_context.context.RequestContext.from_environ",
    "وسلو_كونتيكست_كونتيكست_هل_وسير_كونتيكست": "oslo_context.context.is_user_context",
}

OSLO_CONTEXT_CONSTS = {
}

IMPORT_MODULES = ['oslo_context', 'oslo_context.context']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_context)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_CONTEXT_HELP = [
    "# oslo_context - مكتبة oslo_context للغة APL",
]

_OSLO_CONTEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_context_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_CONTEXT_CONSTS:
        return OSLO_CONTEXT_CONSTS[word]
    if word in OSLO_CONTEXT_FUNCS:
        return OSLO_CONTEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_CONTEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_CONTEXT_TOKEN.sub(_oslo_context_replace, text)
