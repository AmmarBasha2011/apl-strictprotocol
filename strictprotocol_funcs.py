"""مولّد تلقائياً — مكتبة strictprotocol لـ APL.

مكتبة strictprotocol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strictprotocol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRICTPROTOCOL_FUNCS = {
    "ستريكتبروتوكول_ساف_تيبينج_جلب_كالابل_سيجناتور": "strictprotocol.safe_typing.get_callable_signature",
    "ستريكتبروتوكول_ساف_تيبينج_ريسولف_فوروارد_ريف": "strictprotocol.safe_typing.resolve_forward_ref",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب": "strictprotocol.safe_typing.safe_subtype",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_اتحاد": "strictprotocol.safe_typing.safe_subtype_of_union",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_انوتاتيد": "strictprotocol.safe_typing.safe_subtype_of_annotated",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_تيبيفار": "strictprotocol.safe_typing.safe_subtype_of_typevar",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_صف": "strictprotocol.safe_typing.safe_subtype_of_tuple",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_ضبط": "strictprotocol.safe_typing.safe_subtype_of_set",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_فوروارد_ريف": "strictprotocol.safe_typing.safe_subtype_of_forward_ref",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_قائمة": "strictprotocol.safe_typing.safe_subtype_of_list",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_قاموس": "strictprotocol.safe_typing.safe_subtype_of_dict",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_كالابل": "strictprotocol.safe_typing.safe_subtype_of_callable",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_ليتيرال": "strictprotocol.safe_typing.safe_subtype_of_literal",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_سوبتيب_من_نوع": "strictprotocol.safe_typing.safe_subtype_of_type",
    "ستريكتبروتوكول_ساف_تيبينج_ساف_يسينستانك": "strictprotocol.safe_typing.safe_isinstance",
    "ستريكتبروتوكول_ساف_تيبينج_هل_باوند_ميثود": "strictprotocol.safe_typing.is_bound_method",
    "ستريكتبروتوكول_ساف_تيبينج_هل_سيرفيك_كلاس": "strictprotocol.safe_typing.is_service_class",
    "ستريكتبروتوكول_ساف_تيبينج_هل_نوع_وبجيكت": "strictprotocol.safe_typing.is_type_object",
    "ستريكتبروتوكول_ساف_تيبينج_هل_ونباوند_ميثود": "strictprotocol.safe_typing.is_unbound_method",
    "ستريكتبروتوكول_كور_بروتوكول_خطأ": "strictprotocol.core.ProtocolError",
    "ستريكتبروتوكول_كور_تشيك_كلس": "strictprotocol.core.check_cls",
    "ستريكتبروتوكول_كور_تشيك_نمط": "strictprotocol.core.CheckMode",
    "ستريكتبروتوكول_كور_جلب_بيست_يفورت_انوتاتيونس": "strictprotocol.core.get_best_effort_annotations",
    "ستريكتبروتوكول_كور_جلب_فيلد_ميمبيرس": "strictprotocol.core.get_field_members",
    "ستريكتبروتوكول_كور_جلب_كالابل_ميمبيرس": "strictprotocol.core.get_callable_members",
    "ستريكتبروتوكول_كور_صارم_بروتوكول": "strictprotocol.core.StrictProtocol",
    "ستريكتبروتوكول_كور_هل_سيجناتور_كومباتيبل": "strictprotocol.core.is_signature_compatible",
}

STRICTPROTOCOL_CONSTS = {
    "ستريكتبروتوكول_كور_تشيك_نمط_LOOSE": "strictprotocol.core.CheckMode.LOOSE",
    "ستريكتبروتوكول_كور_تشيك_نمط_صارم": "strictprotocol.core.CheckMode.STRICT",
    "ستريكتبروتوكول_كور_تشيك_نمط_لينينت": "strictprotocol.core.CheckMode.LENIENT",
}

IMPORT_MODULES = ['strictprotocol', 'strictprotocol.core', 'strictprotocol.safe_typing']
IMPORT_CHECK = r"(?<![\w.])(?:strictprotocol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRICTPROTOCOL_HELP = [
    "# strictprotocol - مكتبة strictprotocol للغة APL",
]

_STRICTPROTOCOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strictprotocol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRICTPROTOCOL_CONSTS:
        return STRICTPROTOCOL_CONSTS[word]
    if word in STRICTPROTOCOL_FUNCS:
        return STRICTPROTOCOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRICTPROTOCOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRICTPROTOCOL_TOKEN.sub(_strictprotocol_replace, text)
