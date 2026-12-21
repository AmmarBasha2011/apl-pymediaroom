"""مولّد تلقائياً — مكتبة pymediaroom لـ APL.

مكتبة pymediaroom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymediaroom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMEDIAROOM_FUNCS = {
    "باي_ميديا_روم_خطأ_بي_ميدياروم_خطأ": "pymediaroom.error.PyMediaroomError",
    "باي_ميديا_روم_ريموت_حالة": "pymediaroom.remote.State",
    "باي_ميديا_روم_ريموت_ديسكوفير": "pymediaroom.remote.discover",
    "باي_ميديا_روم_ريموت_ريموت": "pymediaroom.remote.Remote",
    "باي_ميديا_روم_ريموت_ريموت_تورن_عند": "pymediaroom.remote.Remote.turn_on",
    "باي_ميديا_روم_ريموت_ريموت_تورن_وف": "pymediaroom.remote.Remote.turn_off",
    "باي_ميديا_روم_ريموت_ريموت_ريسولف": "pymediaroom.remote.Remote.resolv",
    "باي_ميديا_روم_ريموت_ريموت_سيند_كمد": "pymediaroom.remote.Remote.send_cmd",
    "باي_ميديا_روم_ريموت_ريموت_نوتيفي_رد_نداء": "pymediaroom.remote.Remote.notify_callback",
    "باي_ميديا_روم_نوتيفي_إنشاء_سوكيت": "pymediaroom.notify.create_socket",
    "باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول": "pymediaroom.notify.MediaroomProtocol",
    "باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_أغلق": "pymediaroom.notify.MediaroomProtocol.close",
    "باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_خطأ_ريسيفيد": "pymediaroom.notify.MediaroomProtocol.error_received",
    "باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_داتاجرام_ريسيفيد": "pymediaroom.notify.MediaroomProtocol.datagram_received",
    "باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_كونيكتيون_لوست": "pymediaroom.notify.MediaroomProtocol.connection_lost",
    "باي_ميديا_روم_نوتيفي_ميدياروم_بروتوكول_كونيكتيون_ماد": "pymediaroom.notify.MediaroomProtocol.connection_made",
    "باي_ميديا_روم_نوتيفي_ميدياروم_نوتيفي": "pymediaroom.notify.MediaroomNotify",
    "باي_ميديا_روم_نوتيفي_ينستال_ميدياروم_بروتوكول": "pymediaroom.notify.install_mediaroom_protocol",
}

PYMEDIAROOM_CONSTS = {
    "باي_ميديا_روم_GEN_ID_فورمات": "pymediaroom.GEN_ID_FORMAT",
    "باي_ميديا_روم_GET_STATE_مهلة": "pymediaroom.GET_STATE_TIMEOUT",
    "باي_ميديا_روم_OPEN_كونترول_مهلة": "pymediaroom.OPEN_CONTROL_TIMEOUT",
    "باي_ميديا_روم_ريموت_GEN_ID_فورمات": "pymediaroom.remote.GEN_ID_FORMAT",
    "باي_ميديا_روم_ريموت_GET_STATE_مهلة": "pymediaroom.remote.GET_STATE_TIMEOUT",
    "باي_ميديا_روم_ريموت_OPEN_كونترول_مهلة": "pymediaroom.remote.OPEN_CONTROL_TIMEOUT",
    "باي_ميديا_روم_ريموت_ريموت_كونترول_PORT": "pymediaroom.remote.REMOTE_CONTROL_PORT",
    "باي_ميديا_روم_ريموت_كونترول_PORT": "pymediaroom.REMOTE_CONTROL_PORT",
    "باي_ميديا_روم_نوتيفي_GEN_ID_فورمات": "pymediaroom.notify.GEN_ID_FORMAT",
    "باي_ميديا_روم_نوتيفي_مهلة": "pymediaroom.notify.TIMEOUT",
    "باي_ميديا_روم_نوتيفي_ميدياروم_برودكاست_ADDR": "pymediaroom.notify.MEDIAROOM_BROADCAST_ADDR",
    "باي_ميديا_روم_نوتيفي_ميدياروم_برودكاست_PORT": "pymediaroom.notify.MEDIAROOM_BROADCAST_PORT",
}

IMPORT_MODULES = ['pymediaroom', 'pymediaroom.error', 'pymediaroom.notify', 'pymediaroom.remote']
IMPORT_CHECK = r"(?<![\w.])(?:pymediaroom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMEDIAROOM_HELP = [
    "# pymediaroom - مكتبة pymediaroom للغة APL",
]

_PYMEDIAROOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymediaroom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMEDIAROOM_CONSTS:
        return PYMEDIAROOM_CONSTS[word]
    if word in PYMEDIAROOM_FUNCS:
        return PYMEDIAROOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMEDIAROOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMEDIAROOM_TOKEN.sub(_pymediaroom_replace, text)
