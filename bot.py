import re
import telebot

TOKEN = "8647695482:AAFZoZVT5bQ8lkYAeW44KGG3qvZeIBRZP_g"

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

EUR_TO_MDL = 20.0


REGION_ALIASES = {
    "botanica": ["botanica", "ботаника"],
    "centru": ["centru", "центр"],
    "rascanovca": ["rascanovca", "рашкановка", "riscani", "râșcani", "rascani"],
    "telecentru": ["telecentru", "телецентр"]
}

SERVICE_CATALOG = {
    "consultation": {
        "label": "Консультация",
        "aliases": [
            "консультация", "осмотр", "consult", "consultation",
            "первичная консультация", "прием", "приём"
        ]
    },
    "orthodontic_consultation": {
        "label": "Ортодонтическая консультация",
        "aliases": [
            "ортодонтическая консультация", "консультация ортодонта",
            "ортодонт консультация"
        ]
    },
    "ct_scan": {
        "label": "КТ / томография",
        "aliases": ["кт", "томография", "3d", "компьютерная томография", "ct"]
    },
    "panoramic_xray": {
        "label": "Панорамный снимок / ОПГ",
        "aliases": ["панорамный снимок", "опг", "ортопантомограмма", "ортопантомография"]
    },
    "target_xray": {
        "label": "Прицельный снимок",
        "aliases": ["прицельный снимок", "виззиография", "снимок зуба"]
    },
    "hygiene": {
        "label": "Профессиональная гигиена",
        "aliases": ["гигиена", "чистка", "airflow", "air flow", "профгигиена", "профессиональная гигиена", "ультразвук"]
    },
    "filling": {
        "label": "Пломба / лечение кариеса",
        "aliases": ["пломба", "кариес", "лечение кариеса", "обтурация"]
    },
    "restoration": {
        "label": "Эстетическая реставрация",
        "aliases": ["реставрация", "эстетическая реставрация", "восстановление зуба"]
    },
    "root_canal": {
        "label": "Лечение каналов",
        "aliases": ["каналы", "лечение каналов", "эндодонтия", "депульпация", "корневой канал", "root canal"]
    },
    "retreatment_root_canal": {
        "label": "Перелечивание каналов",
        "aliases": ["перелечивание каналов", "reendo", "повторное лечение каналов"]
    },
    "whitening": {
        "label": "Отбеливание",
        "aliases": ["отбеливание", "whitening", "белизна зубов"]
    },
    "veneer": {
        "label": "Виниры",
        "aliases": ["виниры", "винир", "veneer", "veneers"]
    },
    "veneer_emax": {
        "label": "Виниры E-Max",
        "aliases": ["e-max", "emax", "виниры e-max", "виниры emax"]
    },
    "crown_remove": {
        "label": "Снятие коронки",
        "aliases": ["снятие коронки", "снять коронку", "удалить коронку", "аблация коронки"]
    },
    "temporary_crown": {
        "label": "Временная коронка",
        "aliases": ["временная коронка", "временная коронка на зуб", "временная коронка на имплант"]
    },
    "crown_metal_ceramic": {
        "label": "Металлокерамическая коронка",
        "aliases": ["металлокерамическая коронка", "металлокерамика", "коронка металлокерамика"]
    },
    "crown_zirconia": {
        "label": "Циркониевая коронка",
        "aliases": ["циркониевая коронка", "коронка цирконий", "цирконий"]
    },
    "implant": {
        "label": "Имплант",
        "aliases": ["имплант", "имплантация", "implant", "зубной имплант"]
    },
    "gum_former": {
        "label": "Формирователь десны",
        "aliases": ["формирователь десны", "conformator", "healing abutment"]
    },
    "all_on_4": {
        "label": "All-on-4",
        "aliases": ["all on 4", "all-on-4", "все на 4", "all on four"]
    },
    "all_on_6": {
        "label": "All-on-6",
        "aliases": ["all on 6", "all-on-6", "все на 6", "all on six"]
    },
    "all_on_8": {
        "label": "All-on-8",
        "aliases": ["all on 8", "all-on-8", "все на 8", "all on eight"]
    },
    "braces_metal": {
        "label": "Металлические брекеты",
        "aliases": ["металлические брекеты", "брекеты металл", "metal braces"]
    },
    "braces_ceramic": {
        "label": "Керамические брекеты",
        "aliases": ["керамические брекеты", "ceramic braces"]
    },
    "braces_sapphire": {
        "label": "Сапфировые брекеты",
        "aliases": ["сапфировые брекеты", "сапфир", "sapphire braces"]
    },
    "braces_rhodium": {
        "label": "Родированные брекеты",
        "aliases": ["родированные брекеты", "брекеты с родием"]
    },
    "braces_self_ligating_metal": {
        "label": "Самолигирующие металлические брекеты",
        "aliases": [
            "самолигирующие металлические брекеты",
            "саморегулирующиеся металлические брекеты",
            "pitts металлические",
            "autoligating metal braces"
        ]
    },
    "braces_self_ligating_esthetic": {
        "label": "Самолигирующие эстетические брекеты",
        "aliases": [
            "самолигирующие эстетические брекеты",
            "эстетические самолигирующие брекеты",
            "pitts эстетические"
        ]
    },
    "aligners": {
        "label": "Элайнеры",
        "aliases": ["элайнеры", "элайнер", "aligners", "aligner", "прозрачные каппы"]
    },
    "retainer": {
        "label": "Ретейнер / ретенционная каппа",
        "aliases": ["ретейнер", "ретайнер", "ретенция", "ретенционная каппа", "retenție"]
    },
    "activation": {
        "label": "Активация",
        "aliases": ["активация", "активация брекетов", "activation"]
    },
    "simple_extraction": {
        "label": "Удаление зуба",
        "aliases": ["удаление зуба", "простое удаление", "экстракция зуба"]
    },
    "wisdom_extraction": {
        "label": "Удаление зуба мудрости",
        "aliases": ["удаление зуба мудрости", "зуб мудрости", "удаление восьмерки"]
    },
    "wisdom_extraction_complex": {
        "label": "Сложное удаление зуба мудрости",
        "aliases": ["сложное удаление зуба мудрости", "атипичное удаление", "сложная экстракция зуба мудрости"]
    },
    "sinus_lift_closed": {
        "label": "Закрытый синус-лифтинг",
        "aliases": ["закрытый синус лифтинг", "закрытый синус-лифтинг"]
    },
    "sinus_lift_open": {
        "label": "Открытый синус-лифтинг",
        "aliases": ["открытый синус лифтинг", "открытый синус-лифтинг"]
    },
    "bone_graft": {
        "label": "Наращивание кости",
        "aliases": ["наращивание кости", "костная пластика", "bone graft", "adiție osoasă"]
    },
    "prosthesis_fixed": {
        "label": "Несъёмный протез",
        "aliases": ["несъемный протез", "несъёмный протез", "фиксированный протез", "fixed prosthesis"]
    },
    "prosthesis_removable": {
        "label": "Съёмный протез",
        "aliases": ["съемный протез", "съёмный протез", "акриловый протез", "proteza"]
    }
}


def make_price(service_id, label, price_min=None, price_max=None, currency="MDL"):
    return {
        "service_id": service_id,
        "label": label,
        "price_min": price_min,
        "price_max": price_max,
        "currency": currency
    }


CLINICS = [
    {
        "name": "Terradent",
        "region": "botanica",
        "address": "Strada Trandafirilor, 7",
        "site": "https://terradent.md/",
        "prices_url": "https://terradent.md/preturi/",
        "phone_note": "Уточнение по телефону / на сайте",
        "services_known": [
            make_price("consultation", "Консультация", 0, 0, "MDL"),
            make_price("orthodontic_consultation", "Ортодонтическая консультация", 300, 300, "MDL"),
            make_price("panoramic_xray", "ОПГ", 220, 220, "MDL"),
            make_price("ct_scan", "3D томография", 400, 700, "MDL"),
            make_price("hygiene", "Профессиональная гигиена", 550, 1700, "MDL"),
            make_price("filling", "Пломба", 900, 1400, "MDL"),
            make_price("root_canal", "Лечение каналов", 750, 1800, "MDL"),
            make_price("retreatment_root_canal", "Перелечивание каналов", 950, 2200, "MDL"),
            make_price("whitening", "Отбеливание", 2500, 4500, "MDL"),
            make_price("veneer", "Композитные виниры", 200, 200, "EUR"),
            make_price("veneer_emax", "Виниры E-Max", 275, 275, "EUR"),
            make_price("simple_extraction", "Удаление постоянного зуба", 900, 900, "MDL"),
            make_price("wisdom_extraction", "Удаление зуба мудрости", 1000, 1000, "MDL"),
            make_price("wisdom_extraction_complex", "Сложное удаление зуба мудрости", 2500, 3500, "MDL"),
            make_price("implant", "Имплант JD Evolution Plus", 200, 200, "EUR"),
            make_price("implant", "Имплант MegaGen", 260, 260, "EUR"),
            make_price("implant", "Имплант IZEN", 325, 325, "EUR"),
            make_price("gum_former", "Формирователь десны", 40, 40, "EUR"),
            make_price("crown_metal_ceramic", "Металлокерамическая коронка", 150, 210, "EUR"),
            make_price("crown_zirconia", "Циркониевая коронка", 250, 350, "EUR"),
            make_price("temporary_crown", "Временная коронка", 400, 400, "MDL"),
            make_price("crown_remove", "Снятие коронки", 550, 750, "MDL"),
            make_price("all_on_4", "All-on-4 JD Evolution Plus", 2310, 2310, "EUR"),
            make_price("all_on_4", "All-on-4 MegaGen", 2550, 2550, "EUR"),
            make_price("all_on_4", "All-on-4 IZEN", 2810, 2810, "EUR"),
            make_price("all_on_6", "All-on-6 JD Evolution Plus", 2940, 2940, "EUR"),
            make_price("all_on_6", "All-on-6 MegaGen", 3300, 3300, "EUR"),
            make_price("all_on_6", "All-on-6 IZEN", 3690, 3690, "EUR"),
            make_price("all_on_8", "All-on-8 JD Evolution Plus", 3570, 3570, "EUR"),
            make_price("all_on_8", "All-on-8 MegaGen", 4050, 4050, "EUR"),
            make_price("all_on_8", "All-on-8 IZEN", 4570, 4570, "EUR"),
            make_price("braces_metal", "Металлические брекеты", 13000, 13000, "MDL"),
            make_price("braces_ceramic", "Керамические брекеты", 17000, 17000, "MDL"),
            make_price("braces_sapphire", "Сапфировые брекеты", 17000, 17000, "MDL"),
            make_price("aligners", "Элайнеры", 60000, 60000, "MDL"),
            make_price("activation", "Активация", 300, 300, "MDL"),
            make_price("retainer", "Ретейнер", 2000, 3000, "MDL"),
        ],
        "services_unknown": []
    },
    {
        "name": "Orthodontica",
        "region": "botanica",
        "address": "ул. Арборилор 3/1",
        "site": "https://orthodontica.md/ru/",
        "prices_url": "https://orthodontica.md/ru/oplata/",
        "phone_note": "Уточнение по телефону / на сайте",
        "services_known": [
            make_price("consultation", "Консультация", 0, 0, "MDL"),
            make_price("braces_metal", "Металлические брекеты", 13000, 15000, "MDL"),
            make_price("braces_ceramic", "Керамические брекеты", 15000, 17000, "MDL"),
            make_price("braces_sapphire", "Сапфировые брекеты", 16000, 18000, "MDL"),
            make_price("aligners", "Элайнеры", 13000, 19000, "MDL"),
            make_price("braces_rhodium", "Родированные брекеты", 14000, 17000, "MDL"),
        ],
        "services_unknown": []
    },
    {
        "name": "Natural Smile&Design",
        "region": "botanica",
        "address": "Strada Valea Trandafirilor 16",
        "site": "https://naturalsmile.md/",
        "prices_url": None,
        "phone_note": "Уточнение по телефону / на сайте",
        "services_known": [],
        "services_unknown": [
            "consultation",
            "hygiene",
            "whitening",
            "implant",
            "root_canal",
            "simple_extraction",
            "prosthesis_fixed",
            "aligners",
            "braces_metal"
        ]
    },
    {
        "name": "Monblanc",
        "region": "centru",
        "address": "Centru, Chișinău",
        "site": "https://monblanc.md/",
        "prices_url": None,
        "phone_note": "Уточнение по телефону / на сайте",
        "services_known": [],
        "services_unknown": [
            "simple_extraction",
            "root_canal",
            "braces_metal",
            "prosthesis_fixed",
            "implant",
            "consultation",
            "hygiene"
        ]
    },
    {
        "name": "Fulldent",
        "region": "centru",
        "address": "Bulevardul Ștefan cel Mare și Sfânt 6/2, Chișinău",
        "site": "https://www.fulldent.md/",
        "prices_url": None,
        "phone_note": "Уточнение по телефону / на сайте",
        "services_known": [],
        "services_unknown": [
            "consultation",
            "implant",
            "prosthesis_fixed",
            "root_canal",
            "hygiene",
            "whitening",
            "simple_extraction"
        ]
    },
    {
        "name": "CristiDent",
        "region": "rascanovca",
        "address": "Andrei Doga 28/6",
        "site": "https://www.cristident.md/",
        "prices_url": "https://www.cristident.md/prices",
        "phone_note": "Уточнение по телефону / на сайте",
        "services_known": [
            make_price("consultation", "Консультация врача", 0, 0, "MDL"),
            make_price("ct_scan", "Компьютерная томография", 700, 700, "MDL"),
            make_price("panoramic_xray", "Панорамный снимок", 200, 200, "MDL"),
            make_price("target_xray", "Прицельный снимок", 100, 100, "MDL"),
            make_price("hygiene", "Профессиональная гигиена + AirFlow", 1000, 1400, "MDL"),
            make_price("whitening", "Отбеливание лампой", 3500, 3500, "MDL"),
            make_price("veneer", "Виниры", 4000, 4000, "MDL"),
            make_price("veneer_emax", "Виниры E-Max", 5000, 5000, "MDL"),
            make_price("filling", "Пломба", 900, 1200, "MDL"),
            make_price("restoration", "Эстетическая реставрация переднего зуба", 1500, 1500, "MDL"),
            make_price("root_canal", "Лечение каналов", 1500, 2000, "MDL"),
            make_price("retreatment_root_canal", "Перелечивание каналов", 2000, 2500, "MDL"),
            make_price("crown_remove", "Снятие коронки", 200, 200, "MDL"),
            make_price("temporary_crown", "Временная коронка", 800, 3000, "MDL"),
            make_price("crown_metal_ceramic", "Металлокерамическая коронка", 2000, 4000, "MDL"),
            make_price("crown_zirconia", "Циркониевая коронка", 3000, 6000, "MDL"),
            make_price("simple_extraction", "Простое удаление зуба / корня", 600, 600, "MDL"),
            make_price("wisdom_extraction", "Удаление зуба мудрости", 1000, 1000, "MDL"),
            make_price("wisdom_extraction_complex", "Сложное удаление зуба мудрости", 1800, 1800, "MDL"),
            make_price("bone_graft", "Наращивание кости", 6000, 8000, "MDL"),
            make_price("sinus_lift_closed", "Закрытый синус-лифтинг", 4000, 4000, "MDL"),
            make_price("sinus_lift_open", "Открытый синус-лифтинг", 10000, 18000, "MDL"),
            make_price("implant", "Имплант AlphaBio", 4000, 4000, "MDL"),
            make_price("implant", "Имплант Megagen Anyone", 6000, 6000, "MDL"),
            make_price("implant", "Имплант Megagen AnyRidge", 8000, 8000, "MDL"),
            make_price("implant", "Имплант Blue Diamond", 8000, 8000, "MDL"),
            make_price("gum_former", "Формирователь десны", 300, 300, "MDL"),
            make_price("all_on_4", "ALL-ON-4", 38000, 44000, "MDL"),
            make_price("all_on_6", "ALL-ON-6", 50000, 58000, "MDL"),
        ],
        "services_unknown": []
    },
    {
        "name": "Dr. Mitachi",
        "region": "rascanovca",
        "address": "Strada academician Sergiu Rădăuțanu 9",
        "site": "https://mitachi.md/",
        "prices_url": "https://mitachi.md/preturi/",
        "phone_note": "Уточнение по телефону / на сайте",
        "services_known": [
            make_price("consultation", "Первичная консультация", 200, 200, "MDL"),
            make_price("hygiene", "Профессиональная гигиена", 1200, 1200, "MDL"),
            make_price("filling", "Пломба", 1200, 1600, "MDL"),
            make_price("restoration", "Эстетическая реставрация", 1800, 1800, "MDL"),
            make_price("root_canal", "Лечение каналов", 300, 1000, "MDL"),
            make_price("whitening", "Отбеливание", 2400, 7000, "MDL"),
            make_price("crown_metal_ceramic", "Металлокерамическая коронка", 4000, 6000, "MDL"),
            make_price("crown_zirconia", "Циркониевая коронка", 7000, 9000, "MDL"),
            make_price("veneer_emax", "Виниры E-max / Empress", 7000, 7000, "MDL"),
            make_price("temporary_crown", "Временная коронка", 400, 3000, "MDL"),
            make_price("crown_remove", "Снятие коронки", 300, 300, "MDL"),
            make_price("prosthesis_removable", "Акриловый протез", 2500, 10000, "MDL"),
            make_price("wisdom_extraction", "Удаление зуба мудрости", 1200, 1200, "MDL"),
            make_price("simple_extraction", "Удаление зуба", 800, 800, "MDL"),
            make_price("wisdom_extraction_complex", "Сложное удаление зуба", 2000, 5000, "MDL"),
            make_price("bone_graft", "Наращивание кости", 2000, 20000, "MDL"),
            make_price("sinus_lift_closed", "Закрытый синус-лифтинг", 5000, 5000, "MDL"),
            make_price("sinus_lift_open", "Открытый синус-лифтинг", 12000, 12000, "MDL"),
            make_price("implant", "Имплант Megagen AnyOne", 6000, 6000, "MDL"),
            make_price("implant", "Имплант Megagen AnyRidge", 8000, 8000, "MDL"),
            make_price("implant", "Имплант Straumann", 12000, 12000, "MDL"),
            make_price("gum_former", "Формирователь десны", 800, 1000, "MDL"),
            make_price("all_on_4", "Фиксированная челюсть на 4 имплантах Premium", 2349, 2349, "EUR"),
            make_price("all_on_6", "Фиксированная челюсть на 6 имплантах Premium", 2949, 2949, "EUR"),
            make_price("all_on_8", "Фиксированная челюсть на 8 имплантах Premium", 3449, 3449, "EUR"),
            make_price("aligners", "Элайнеры", 16000, 16000, "MDL"),
            make_price("braces_metal", "Металлические брекеты", 12000, 12000, "MDL"),
            make_price("braces_self_ligating_metal", "Самолигирующие металлические брекеты", 14000, 14000, "MDL"),
            make_price("braces_sapphire", "Сапфировые брекеты", 14000, 14000, "MDL"),
            make_price("activation", "Активация", 300, 300, "MDL"),
            make_price("retainer", "Ретенционная каппа / ретенция", 600, 800, "MDL"),
        ],
        "services_unknown": []
    },
    {
        "name": "Magnum Dent",
        "region": "telecentru",
        "address": "Улица Георге Асаки 71/A",
        "site": "https://magnumdent.md/ru/",
        "prices_url": "https://magnumdent.md/ru/tseny/",
        "phone_note": "Уточнение по телефону / на сайте",
        "services_known": [
            make_price("consultation", "Консультация", 0, 0, "MDL"),
            make_price("all_on_4", "All-on-4 INNO", 1700, 1700, "EUR"),
            make_price("all_on_6", "All-on-6 INNO", 2300, 2300, "EUR"),
            make_price("all_on_8", "All-on-8 INNO", 2800, 2800, "EUR"),
            make_price("all_on_4", "All-on-4 BREDENT", 2500, 2500, "EUR"),
            make_price("all_on_6", "All-on-6 BREDENT", 3200, 3200, "EUR"),
            make_price("all_on_8", "All-on-8 BREDENT", 3950, 3950, "EUR"),
            make_price("prosthesis_fixed", "12 металлокерамических зубов", 1500, 1500, "EUR"),
            make_price("prosthesis_fixed", "12 циркониевых зубов", 2000, 2000, "EUR"),
            make_price("veneer", "Виниры", 250, 250, "EUR"),
            make_price("crown_metal_ceramic", "Металлокерамическая коронка", 120, 120, "EUR"),
            make_price("crown_zirconia", "Полная циркониевая коронка", 160, 160, "EUR"),
            make_price("crown_zirconia", "Циркониевая коронка с керамикой", 260, 260, "EUR"),
            make_price("braces_metal", "Металлические брекеты", 550, 550, "EUR"),
            make_price("braces_metal", "Металлические брекеты mini", 600, 600, "EUR"),
            make_price("braces_ceramic", "Керамические брекеты", 700, 700, "EUR"),
            make_price("braces_sapphire", "Сапфировые брекеты", 775, 775, "EUR"),
            make_price("braces_self_ligating_metal", "Брекеты Pitts металлические", 800, 800, "EUR"),
            make_price("braces_self_ligating_esthetic", "Брекеты Pitts эстетические", 1000, 1000, "EUR"),
            make_price("wisdom_extraction", "Удаление зуба мудрости", 100, 100, "EUR"),
            make_price("wisdom_extraction_complex", "Сложное удаление зуба мудрости", 120, 120, "EUR"),
            make_price("crown_remove", "Сечение коронки", 35, 35, "EUR"),
            make_price("activation", "Активация", 15, 15, "EUR"),
        ],
        "services_unknown": []
    }
]


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower().strip())


def detect_region(query: str):
    query = normalize_text(query)
    for region, aliases in REGION_ALIASES.items():
        for alias in aliases:
            if alias in query:
                return region
    return None


def detect_budget(query: str):
    query = normalize_text(query)

    patterns = [
        r"до\s*(\d+)",
        r"under\s*(\d+)",
        r"below\s*(\d+)",
        r"budget\s*(\d+)",
        r"max\s*(\d+)",
        r"<=\s*(\d+)",
        r"(\d+)\s*(lei|mdl|eur|euro|usd|\$)"
    ]

    for pattern in patterns:
        match = re.search(pattern, query)
        if match:
            try:
                return int(match.group(1))
            except ValueError:
                pass

    return None


def detect_service_id(query: str):
    query = normalize_text(query)

    best_match = None
    best_len = 0

    for service_id, meta in SERVICE_CATALOG.items():
        for alias in meta["aliases"]:
            alias_norm = normalize_text(alias)
            if alias_norm in query and len(alias_norm) > best_len:
                best_match = service_id
                best_len = len(alias_norm)

    return best_match


def service_label(service_id: str) -> str:
    if service_id in SERVICE_CATALOG:
        return SERVICE_CATALOG[service_id]["label"]
    return service_id


def convert_to_mdl(price: float, currency: str):
    if price is None:
        return None
    if currency == "MDL":
        return float(price)
    if currency == "EUR":
        return float(price) * EUR_TO_MDL
    return float(price)


def format_price(price_min, price_max, currency):
    if price_min is None:
        return "Уточнение по телефону / на сайте"
    if price_max is not None and price_max != price_min:
        return f"{price_min}-{price_max} {currency}"
    return f"{price_min} {currency}"


def clinic_has_unknown_service(clinic: dict, requested_service_id: str) -> bool:
    return requested_service_id in clinic.get("services_unknown", [])


def find_best_price_for_service(clinic: dict, requested_service_id: str):
    matches = []

    for item in clinic.get("services_known", []):
        if item["service_id"] == requested_service_id:
            matches.append(item)

    if not matches:
        return None

    matches.sort(
        key=lambda x: (
            convert_to_mdl(x["price_min"], x["currency"]) if x["price_min"] is not None else 10**18
        )
    )
    return matches[0]


def get_consultation_info(clinic: dict):
    consult = find_best_price_for_service(clinic, "consultation")
    ortho_consult = find_best_price_for_service(clinic, "orthodontic_consultation")

    result_lines = []

    if consult:
        if consult["price_min"] == 0 and consult["price_max"] == 0:
            result_lines.append("Консультация: бесплатная")
        else:
            result_lines.append(
                f"Консультация: {format_price(consult['price_min'], consult['price_max'], consult['currency'])}"
            )
    elif clinic_has_unknown_service(clinic, "consultation"):
        result_lines.append("Консультация: уточнение по телефону / на сайте")

    if ortho_consult:
        if ortho_consult["price_min"] == 0 and ortho_consult["price_max"] == 0:
            result_lines.append("Ортодонтическая консультация: бесплатная")
        else:
            result_lines.append(
                f"Ортодонтическая консультация: {format_price(ortho_consult['price_min'], ortho_consult['price_max'], ortho_consult['currency'])}"
            )

    return result_lines


def search_clinics(query: str, top_n: int = 4):
    query = normalize_text(query)
    region = detect_region(query)
    budget = detect_budget(query)
    requested_service_id = detect_service_id(query)

    if not requested_service_id:
        return None, region, budget, []

    results = []

    for clinic in CLINICS:
        if region and clinic["region"] != region:
            continue

        best_price = find_best_price_for_service(clinic, requested_service_id)

        if best_price:
            normalized_price = convert_to_mdl(best_price["price_min"], best_price["currency"])
            within_budget = budget is None or (normalized_price is not None and normalized_price <= budget)

            results.append({
                "clinic": clinic,
                "service_item": best_price,
                "known_price": True,
                "normalized_price": normalized_price,
                "within_budget": within_budget
            })
        elif clinic_has_unknown_service(clinic, requested_service_id):
            results.append({
                "clinic": clinic,
                "service_item": {
                    "service_id": requested_service_id,
                    "label": service_label(requested_service_id),
                    "price_min": None,
                    "price_max": None,
                    "currency": ""
                },
                "known_price": False,
                "normalized_price": 10**18,
                "within_budget": False
            })

    results.sort(
        key=lambda x: (
            0 if x["known_price"] and x["within_budget"] else
            1 if x["known_price"] and not x["within_budget"] else
            2,
            x["normalized_price"]
        )
    )

    return requested_service_id, region, budget, results[:top_n]


def get_price_comparison_text(results):
    known = [r for r in results if r["known_price"]]
    if len(known) < 2:
        return None

    cheapest = known[0]
    second = known[1]

    p1 = cheapest["service_item"]
    p2 = second["service_item"]

    price1 = format_price(p1["price_min"], p1["price_max"], p1["currency"])
    price2 = format_price(p2["price_min"], p2["price_max"], p2["currency"])

    return (
        f"Самый дешёвый известный вариант: <b>{cheapest['clinic']['name']}</b> — {price1}\n"
        f"Следующий вариант: <b>{second['clinic']['name']}</b> — {price2}"
    )


def format_result_card(item: dict, index: int):
    clinic = item["clinic"]
    service_item = item["service_item"]

    lines = [
        f"<b>{index}. {clinic['name']}</b>",
        f"Район: {clinic['region'].title()}",
        f"Адрес: {clinic.get('address') or 'не указан'}",
        f"Услуга: {service_item['label']}",
    ]

    if item["known_price"]:
        lines.append(
            f"Цена: <b>{format_price(service_item['price_min'], service_item['price_max'], service_item['currency'])}</b>"
        )
    else:
        lines.append(f"Цена: <b>{clinic['phone_note']}</b>")

    consultation_lines = get_consultation_info(clinic)
    lines.extend(consultation_lines)

    if clinic.get("site"):
        lines.append(f"Сайт: {clinic['site']}")

    if clinic.get("prices_url"):
        lines.append(f"Прайс: {clinic['prices_url']}")

    return "\n".join(lines)


@bot.message_handler(commands=["start"])
def start_handler(message):
    text = (
        "<b>Dental Price Assistant</b>\n\n"
        "Бот ищет одинаковые услуги по клиникам, показывает цену и выбирает до 4 самых дешёвых вариантов.\n\n"
        "<b>Примеры запросов:</b>\n"
        "• металлические брекеты botanica\n"
        "• керамические брекеты\n"
        "• элайнеры botanica до 18000\n"
        "• имплант rascanovca\n"
        "• all-on-4\n"
        "• удаление зуба мудрости\n"
        "• снятие коронки rascanovca\n"
        "• циркониевая коронка\n"
        "• профессиональная гигиена centru\n\n"
        "В каждой карточке дополнительно показывается статус консультации."
    )
    bot.reply_to(message, text)


@bot.message_handler(commands=["services"])
def services_handler(message):
    names = [
        "Консультация",
        "Ортодонтическая консультация",
        "КТ / томография",
        "Панорамный снимок / ОПГ",
        "Прицельный снимок",
        "Профессиональная гигиена",
        "Пломба / лечение кариеса",
        "Эстетическая реставрация",
        "Лечение каналов",
        "Перелечивание каналов",
        "Отбеливание",
        "Виниры",
        "Виниры E-Max",
        "Снятие коронки",
        "Временная коронка",
        "Металлокерамическая коронка",
        "Циркониевая коронка",
        "Имплант",
        "Формирователь десны",
        "All-on-4 / 6 / 8",
        "Металлические брекеты",
        "Керамические брекеты",
        "Сапфировые брекеты",
        "Родированные брекеты",
        "Самолигирующие металлические брекеты",
        "Самолигирующие эстетические брекеты",
        "Элайнеры",
        "Ретейнер",
        "Активация",
        "Удаление зуба",
        "Удаление зуба мудрости",
        "Сложное удаление зуба мудрости",
        "Закрытый синус-лифтинг",
        "Открытый синус-лифтинг",
        "Наращивание кости",
        "Несъёмный протез",
        "Съёмный протез",
    ]
    bot.reply_to(message, "<b>Общие услуги для поиска:</b>\n\n" + "\n".join(f"• {x}" for x in names))


@bot.message_handler(func=lambda message: True, content_types=["text"])
def search_handler(message):
    query = message.text.strip()

    requested_service_id, region, budget, results = search_clinics(query, top_n=4)

    if not requested_service_id:
        bot.reply_to(
            message,
            "Не удалось понять услугу.\n\n"
            "Напиши конкретнее, например:\n"
            "• металлические брекеты\n"
            "• элайнеры botanica\n"
            "• имплант rascanovca\n"
            "• all-on-4\n"
            "• снятие коронки"
        )
        return

    if not results:
        bot.reply_to(
            message,
            f"По запросу <b>{service_label(requested_service_id)}</b> ничего не найдено."
        )
        return

    header = [
        "<b>Сравнение по услуге</b>",
        f"Услуга: <b>{service_label(requested_service_id)}</b>"
    ]

    if region:
        header.append(f"Район: <b>{region.title()}</b>")
    if budget is not None:
        header.append(f"Бюджет: <b>до {budget}</b>")

    comparison = get_price_comparison_text(results)
    parts = ["\n".join(header)]

    if comparison:
        parts.append(comparison)

    for idx, item in enumerate(results, start=1):
        parts.append(format_result_card(item, idx))

    final_text = "\n\n".join(parts)

    if len(final_text) > 3900:
        chunks = []
        current = ""
        for part in parts:
            if len(current) + len(part) + 2 > 3900:
                chunks.append(current)
                current = part
            else:
                current = current + ("\n\n" if current else "") + part
        if current:
            chunks.append(current)

        for chunk in chunks:
            bot.send_message(message.chat.id, chunk)
    else:
        bot.reply_to(message, final_text)


print("Bot is running...")
bot.infinity_polling(skip_pending=True)