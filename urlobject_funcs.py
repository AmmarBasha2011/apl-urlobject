"""مولّد تلقائياً — مكتبة urlobject لـ APL.

مكتبة urlobject للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية urlobject، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

URLOBJECT_FUNCS = {
    "ورلوبجيكت_سيكس_أضف_موف": "urlobject.six.add_move",
    "ورلوبجيكت_سيكس_احذف_موف": "urlobject.six.remove_move",
    "ورلوبجيكت_سيكس_ب": "urlobject.six.b",
    "ورلوبجيكت_سيكس_جلب_ونباوند_فونكتيون": "urlobject.six.get_unbound_function",
    "ورلوبجيكت_سيكس_ريريس": "urlobject.six.reraise",
    "ورلوبجيكت_سيكس_موفيد_اتريبوت": "urlobject.six.MovedAttribute",
    "ورلوبجيكت_سيكس_موفيد_مودول": "urlobject.six.MovedModule",
    "ورلوبجيكت_سيكس_و": "urlobject.six.u",
    "ورلوبجيكت_سيكس_ويث_ميتاكلاس": "urlobject.six.with_metaclass",
    "ورلوبجيكت_سيكس_يتيرفالويس": "urlobject.six.itervalues",
    "ورلوبجيكت_سيكس_يتيركيس": "urlobject.six.iterkeys",
    "ورلوبجيكت_سيكس_يتيريتيمس": "urlobject.six.iteritems",
    "ورلوبجيكت_كويري_نص_جلب_بارامس_قائمة": "urlobject.query_string.get_params_list",
    "ورلوبجيكت_كويري_نص_كويري_نص": "urlobject.query_string.QueryString",
    "ورلوبجيكت_كويري_نص_كويري_نص_أضف_بارام": "urlobject.query_string.QueryString.add_param",
    "ورلوبجيكت_كويري_نص_كويري_نص_أضف_بارامس": "urlobject.query_string.QueryString.add_params",
    "ورلوبجيكت_كويري_نص_كويري_نص_ديل_بارام": "urlobject.query_string.QueryString.del_param",
    "ورلوبجيكت_كويري_نص_كويري_نص_ديل_بارام_قيمة": "urlobject.query_string.QueryString.del_param_value",
    "ورلوبجيكت_كويري_نص_كويري_نص_ديل_بارامس": "urlobject.query_string.QueryString.del_params",
    "ورلوبجيكت_كويري_نص_كويري_نص_ضبط_بارام": "urlobject.query_string.QueryString.set_param",
    "ورلوبجيكت_كويري_نص_كويري_نص_ضبط_بارامس": "urlobject.query_string.QueryString.set_params",
    "ورلوبجيكت_مسار_URL_مسار": "urlobject.path.URLPath",
    "ورلوبجيكت_مسار_URL_مسار_أضف": "urlobject.path.URLPath.add",
    "ورلوبجيكت_مسار_URL_مسار_أضف_سيجمينت": "urlobject.path.URLPath.add_segment",
    "ورلوبجيكت_مسار_URL_مسار_اربط_سيجمينتس": "urlobject.path.URLPath.join_segments",
    "ورلوبجيكت_مسار_URL_مسار_روت": "urlobject.path.URLPath.root",
    "ورلوبجيكت_مسار_URL_مسار_ريلاتيف": "urlobject.path.URLPath.relative",
    "ورلوبجيكت_مسار_روت": "urlobject.path.Root",
    "ورلوبجيكت_نيتلوك_نيتلوك": "urlobject.netloc.Netloc",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويث_اوث": "urlobject.netloc.Netloc.with_auth",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويث_باسورد": "urlobject.netloc.Netloc.with_password",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويث_بورت": "urlobject.netloc.Netloc.with_port",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويث_هوستنام": "urlobject.netloc.Netloc.with_hostname",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويث_وسيرنام": "urlobject.netloc.Netloc.with_username",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويثاوت_اوث": "urlobject.netloc.Netloc.without_auth",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويثاوت_باسورد": "urlobject.netloc.Netloc.without_password",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويثاوت_بورت": "urlobject.netloc.Netloc.without_port",
    "ورلوبجيكت_نيتلوك_نيتلوك_ويثاوت_وسيرنام": "urlobject.netloc.Netloc.without_username",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت": "urlobject.urlobject.URLObject",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_أضف_كويري_بارام": "urlobject.urlobject.URLObject.add_query_param",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_أضف_كويري_بارامس": "urlobject.urlobject.URLObject.add_query_params",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_أضف_مسار": "urlobject.urlobject.URLObject.add_path",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_أضف_مسار_سيجمينت": "urlobject.urlobject.URLObject.add_path_segment",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ديل_كويري_بارام": "urlobject.urlobject.URLObject.del_query_param",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ديل_كويري_بارام_قيمة": "urlobject.urlobject.URLObject.del_query_param_value",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ديل_كويري_بارامس": "urlobject.urlobject.URLObject.del_query_params",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ريلاتيف": "urlobject.urlobject.URLObject.relative",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ضبط_كويري_بارام": "urlobject.urlobject.URLObject.set_query_param",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ضبط_كويري_بارامس": "urlobject.urlobject.URLObject.set_query_params",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_فروم_يري": "urlobject.urlobject.URLObject.from_iri",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_اوث": "urlobject.urlobject.URLObject.with_auth",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_باسورد": "urlobject.urlobject.URLObject.with_password",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_بورت": "urlobject.urlobject.URLObject.with_port",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_ستشيم": "urlobject.urlobject.URLObject.with_scheme",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_فراجمينت": "urlobject.urlobject.URLObject.with_fragment",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_كويري": "urlobject.urlobject.URLObject.with_query",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_مسار": "urlobject.urlobject.URLObject.with_path",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_نيتلوك": "urlobject.urlobject.URLObject.with_netloc",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_هوستنام": "urlobject.urlobject.URLObject.with_hostname",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويث_وسيرنام": "urlobject.urlobject.URLObject.with_username",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويثاوت_اوث": "urlobject.urlobject.URLObject.without_auth",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويثاوت_باسورد": "urlobject.urlobject.URLObject.without_password",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويثاوت_بورت": "urlobject.urlobject.URLObject.without_port",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويثاوت_فراجمينت": "urlobject.urlobject.URLObject.without_fragment",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويثاوت_كويري": "urlobject.urlobject.URLObject.without_query",
    "ورلوبجيكت_ورلوبجيكت_URL_وبجيكت_ويثاوت_وسيرنام": "urlobject.urlobject.URLObject.without_username",
}

URLOBJECT_CONSTS = {
    "ورلوبجيكت_سيكس_PY2": "urlobject.six.PY2",
    "ورلوبجيكت_سيكس_PY3": "urlobject.six.PY3",
    "ورلوبجيكت_سيكس_أقصى_حجم": "urlobject.six.MAXSIZE",
    "ورلوبجيكت_كويري_نص_PY2": "urlobject.query_string.PY2",
}

IMPORT_MODULES = ['urlobject', 'urlobject.netloc', 'urlobject.path', 'urlobject.query_string', 'urlobject.six', 'urlobject.urlobject']
IMPORT_CHECK = r"(?<![\w.])(?:urlobject)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

URLOBJECT_HELP = [
    "# urlobject - مكتبة urlobject للغة APL",
]

_URLOBJECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _urlobject_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in URLOBJECT_CONSTS:
        return URLOBJECT_CONSTS[word]
    if word in URLOBJECT_FUNCS:
        return URLOBJECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def URLOBJECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _URLOBJECT_TOKEN.sub(_urlobject_replace, text)
