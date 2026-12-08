"""مولّد تلقائياً — مكتبة paper2d_root_motion_baker لـ APL.

مكتبة paper2d_root_motion_baker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paper2d_root_motion_baker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAPER2D_ROOT_MOTION_BAKER_FUNCS = {
    "بابير_2_د_روت_موتيون_باكير_إعداد_ماناجير_إعداد_ماناجير": "paper2d_root_motion_baker.config_manager.ConfigManager",
    "بابير_2_د_روت_موتيون_باكير_جسون_يكسبورتير_جسون_يكسبورتير": "paper2d_root_motion_baker.json_exporter.JsonExporter",
    "بابير_2_د_روت_موتيون_باكير_جسون_يكسبورتير_جسون_يكسبورتير_يكسبورت_موتيون_بيانات": "paper2d_root_motion_baker.json_exporter.JsonExporter.export_motion_data",
    "بابير_2_د_روت_موتيون_باكير_كلي_مين": "paper2d_root_motion_baker.cli.main",
    "بابير_2_د_روت_موتيون_باكير_ماركير_ديتيكتور_ماركير_ديتيكتور": "paper2d_root_motion_baker.marker_detector.MarkerDetector",
    "بابير_2_د_روت_موتيون_باكير_ماركير_ديتيكتور_ماركير_ديتيكتور_جد_ماركير": "paper2d_root_motion_baker.marker_detector.MarkerDetector.find_marker",
    "بابير_2_د_روت_موتيون_باكير_موتيون_كالكولاتور_روت_موتيون_كالكولاتور": "paper2d_root_motion_baker.motion_calculator.RootMotionCalculator",
    "بابير_2_د_روت_موتيون_باكير_موتيون_كالكولاتور_روت_موتيون_كالكولاتور_بروسيس_تسلسل": "paper2d_root_motion_baker.motion_calculator.RootMotionCalculator.process_sequence",
    "بابير_2_د_روت_موتيون_باكير_يماج_بروسيسور_يماج_تسلسل": "paper2d_root_motion_baker.image_processor.ImageSequence",
    "بابير_2_د_روت_موتيون_باكير_يماج_بروسيسور_يماج_تسلسل_جلب_يماج_ديمينسيونس": "paper2d_root_motion_baker.image_processor.ImageSequence.get_image_dimensions",
    "بابير_2_د_روت_موتيون_باكير_يماج_بروسيسور_يماج_تسلسل_حمّل_يماجيس": "paper2d_root_motion_baker.image_processor.ImageSequence.load_images",
}

PAPER2D_ROOT_MOTION_BAKER_CONSTS = {
    "بابير_2_د_روت_موتيون_باكير_إعداد_ماناجير_USE_بكجريساورسيس": "paper2d_root_motion_baker.config_manager.USE_PKGRESOURCES",
    "بابير_2_د_روت_موتيون_باكير_إعداد_ماناجير_USE_يمبورتليب": "paper2d_root_motion_baker.config_manager.USE_IMPORTLIB",
}

IMPORT_MODULES = ['paper2d_root_motion_baker', 'paper2d_root_motion_baker.cli', 'paper2d_root_motion_baker.config_manager', 'paper2d_root_motion_baker.image_processor', 'paper2d_root_motion_baker.json_exporter', 'paper2d_root_motion_baker.marker_detector', 'paper2d_root_motion_baker.motion_calculator']
IMPORT_CHECK = r"(?<![\w.])(?:paper2d_root_motion_baker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAPER2D_ROOT_MOTION_BAKER_HELP = [
    "# paper2d_root_motion_baker - مكتبة paper2d_root_motion_baker للغة APL",
]

_PAPER2D_ROOT_MOTION_BAKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paper2d_root_motion_baker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAPER2D_ROOT_MOTION_BAKER_CONSTS:
        return PAPER2D_ROOT_MOTION_BAKER_CONSTS[word]
    if word in PAPER2D_ROOT_MOTION_BAKER_FUNCS:
        return PAPER2D_ROOT_MOTION_BAKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAPER2D_ROOT_MOTION_BAKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAPER2D_ROOT_MOTION_BAKER_TOKEN.sub(_paper2d_root_motion_baker_replace, text)
