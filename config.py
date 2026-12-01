import os

APP_NAME = "iTunes App Opener"
APP_ID = "itunes.app.opener"

APPDATA = os.environ.get("APPDATA") or os.path.expanduser("~")
SETTINGS_DIR = os.path.join(APPDATA, APP_NAME)
SETTINGS_FILE = os.path.join(SETTINGS_DIR, "settings.json")
os.makedirs(SETTINGS_DIR, exist_ok=True)

ACCENT       = ("#0071E3", "#0A84FF")
ACCENT_HOVER = ("#0062C4", "#409CFF")
ACCENT_SOFT  = ("#E8F0FE", "#1C2C44")
SUCCESS      = ("#28A745", "#34C759")
DANGER       = ("#D70015", "#FF3B30")
MUTED        = ("#86868B", "#8E8E93")
TEXT         = ("#1D1D1F", "#F5F5F7")
CARD         = ("#FFFFFF", "#2C2C2E")
PANEL        = ("#F5F5F7", "#1C1C1E")
SEPARATOR    = ("#E5E5EA", "#38383A")

FONT_DISPLAY = ("Fixedsys", 26, "bold")
FONT_TITLE   = ("Segoe UI", 18, "bold")
FONT_BODY    = ("Segoe UI", 14)
FONT_BODY_B  = ("Segoe UI", 13, "bold")
FONT_SMALL   = ("Segoe UI", 13)
FONT_TINY    = ("Segoe UI", 12)
FONT_INPUT   = ("Segoe UI", 17, "bold")

ALL_REGIONS = [
    "ae","ag","ai","al","am","ao","ar","at","au","az","ba","bb","be","bf","bg","bh",
    "bj","bm","bn","bo","br","bs","bt","bw","by","bz","ca","cg","ch","ci","cl","cm",
    "cn","co","cr","cv","cy","cz","de","dk","dm","do","dz","ec","ee","eg","es","fi",
    "fj","fm","fr","gb","gd","gh","gm","gr","gt","gw","gy","hk","hn","hr","hu","id",
    "ie","il","in","is","it","jm","jo","jp","ke","kg","kh","kn","kr","kw","ky","kz",
    "la","lb","lc","lk","lr","lt","lu","lv","ly","ma","md","me","mg","mk","ml","mm",
    "mn","mo","mr","ms","mt","mu","mv","mw","mx","my","mz","na","ne","ng","ni","nl",
    "no","np","nz","om","pa","pe","pg","ph","pk","pl","pt","pw","py","qa","ro","ru",
    "rw","sa","sb","sc","se","sg","si","sk","sl","sn","sr","sv","sz","tc","td","th",
    "tj","tm","tn","tr","tt","tw","tz","ua","ug","us","uy","uz","vc","ve","vg","vn",
    "ye","za","zm","zw"
]

ALL_LANGUAGES = {
    "aa": "Afaraf", "ab": "Аҧсуа", "ae": "Avesta", "af": "Afrikaans",
    "ak": "Akan", "am": "አማርኛ", "an": "Aragonés", "ar": "العربية",
    "as": "অসমীয়া", "av": "Авар", "ay": "Aymar aru", "az": "Azərbaycan",
    "ba": "Башҡорт", "be": "Беларуская", "bg": "Български", "bh": "भोजपुरी",
    "bi": "Bislama", "bm": "Bamanankan", "bn": "বাংলা", "bo": "བོད་ཡིག",
    "br": "Brezhoneg", "bs": "Bosanski", "ca": "Català", "ce": "Нохчийн",
    "ch": "Chamoru", "co": "Corsu", "cr": "ᓀᐦᐃᔭᐍᐏᐣ", "cs": "Čeština",
    "cu": "Словѣ́ньскъ", "cv": "Чӑваш", "cy": "Cymraeg", "da": "Dansk",
    "de": "Deutsch", "dv": "ދިވެހި", "dz": "རྫོང་ཁ", "ee": "Eʋegbe",
    "el": "Ελληνικά", "en": "English", "eo": "Esperanto", "es": "Español",
    "et": "Eesti", "eu": "Euskara", "fa": "فارسی", "ff": "Fulfulde",
    "fi": "Suomi", "fj": "Vosa Vakaviti", "fo": "Føroyskt", "fr": "Français",
    "fy": "Frysk", "ga": "Gaeilge", "gd": "Gàidhlig", "gl": "Galego",
    "gn": "Avañe'ẽ", "gu": "ગુજરાતી", "gv": "Gaelg", "ha": "هَوُسَ",
    "he": "עברית", "hi": "हिन्दी", "ho": "Hiri Motu", "hr": "Hrvatski",
    "ht": "Kreyòl ayisyen", "hu": "Magyar", "hy": "Հայերեն", "hz": "Otjiherero",
    "ia": "Interlingua", "id": "Bahasa Indonesia", "ie": "Interlingue",
    "ig": "Igbo", "ii": "ꆈꌠ꒿", "ik": "Iñupiaq", "io": "Ido",
    "is": "Íslenska", "it": "Italiano", "iu": "ᐃᓄᒃᑎᑐᑦ", "ja": "日本語",
    "jv": "Basa Jawa", "ka": "ქართული", "kg": "Kikongo", "ki": "Gĩkũyũ",
    "kj": "Kuanyama", "kk": "Қазақ", "kl": "Kalaallisut", "km": "ខ្មែរ",
    "kn": "ಕನ್ನಡ", "ko": "한국어", "kr": "Kanuri", "ks": "कॉशुर",
    "ku": "Kurdî", "kv": "Коми", "kw": "Kernewek", "ky": "Кыргызча",
    "la": "Latina", "lb": "Lëtzebuergesch", "lg": "Luganda", "li": "Limburgs",
    "ln": "Lingála", "lo": "ລາວ", "lt": "Lietuvių", "lu": "Kiluba",
    "lv": "Latviešu", "mg": "Malagasy", "mh": "Kajin M̧ajeļ", "mi": "Te Reo Māori",
    "mk": "Македонски", "ml": "മലയാളം", "mn": "Монгол", "mr": "मराठी",
    "ms": "Bahasa Melayu", "mt": "Malti", "my": "ဗမာ", "na": "Dorerin Naoero",
    "nb": "Norsk bokmål", "nd": "isiNdebele", "ne": "नेपाली", "ng": "Owambo",
    "nl": "Nederlands", "nn": "Norsk nynorsk", "no": "Norsk", "nr": "isiNdebele",
    "nv": "Diné bizaad", "ny": "ChiCheŵa", "oc": "Occitan", "oj": "ᐊᓂᔑᓈᐯᒧᐎᓐ",
    "om": "Oromoo", "or": "ଓଡ଼ିଆ", "os": "Ирон", "pa": "ਪੰਜਾਬੀ",
    "pi": "पाऴि", "pl": "Polski", "ps": "پښتو", "pt": "Português",
    "qu": "Runa Simi", "rm": "Rumantsch", "rn": "Ikirundi", "ro": "Română",
    "ru": "Русский", "rw": "Kinyarwanda", "sa": "संस्कृतम्", "sc": "Sardu",
    "sd": "سنڌي", "se": "Davvisámegiella", "sg": "Sängö", "si": "සිංහල",
    "sk": "Slovenčina", "sl": "Slovenščina", "sm": "Gagana Sāmoa", "sn": "chiShona",
    "so": "Soomaaliga", "sq": "Shqip", "sr": "Српски", "ss": "SiSwati",
    "st": "Sesotho", "su": "Basa Sunda", "sv": "Svenska", "sw": "Kiswahili",
    "ta": "தமிழ்", "te": "తెలుగు", "tg": "Тоҷикӣ", "th": "ไทย",
    "ti": "ትግርኛ", "tk": "Türkmen", "tl": "Tagalog", "tn": "Setswana",
    "to": "Lea Fakatonga", "tr": "Türkçe", "ts": "Xitsonga", "tt": "Татар",
    "tw": "Twi", "ty": "Reo Tahiti", "ug": "ئۇيغۇرچە", "uk": "Українська",
    "ur": "اردو", "uz": "Oʻzbek", "ve": "Tshivenḓa", "vi": "Tiếng Việt",
    "vo": "Volapük", "wa": "Walon", "wo": "Wollof", "xh": "isiXhosa",
    "yi": "ייִדיש", "yo": "Yorùbá", "za": "Vahcuengh", "zh": "中文",
    "zu": "isiZulu",
}
