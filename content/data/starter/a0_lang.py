"""A0 grammar (sounds, questions), reading text and writing prompt, per language."""

GRAMMAR = {
    "de": {
        "sounds": {
            "title": {"ar": "أصوات الألماني", "en": "German sounds"},
            "explanation": {
                "en": "German is mostly read as it is written. A few letters and pairs work differently from English:\n\nei sounds like English 'eye' (drei), ie like 'ee' (vier). eu and äu sound like 'oy' (neu).\n\nch after a, o, u is a throat sound like Arabic خ (acht, Buch); after e and i it is softer, between ش and خ (ich, nicht).\n\nsch = ش (Schule). At the start of a word, sp and st sound like شب and شت (Sport, Stadt).\n\nw sounds like English v (Wasser), v usually like f (Vater), z like تس (zehn), j like y (ja). ß is a sharp s (groß).\n\nä is like e, ö and ü are rounded vowels with no English or Arabic match: say e or i with rounded lips. Nouns always start with a capital letter.",
                "ar": "الألماني غالبًا بيتقري زي ما بيتكتب. شوية حروف بتتنطق غير الإنجليزي:\n\nei بتتنطق «اي» (drei = دراي)، وie بتتنطق «ii» طويلة (vier = فير). eu وäu بتتنطق «وي» (neu = نوي).\n\nch بعد a وo وu بتتنطق زي الخاء (acht = أخت، Buch)، وبعد e وi بتبقى أخف، بين الشين والخاء (ich، nicht).\n\nsch = ش (Schule = شوله). وفي أول الكلمة sp وst بيتنطقوا «شب» و«شت» (Sport، Stadt = شتات).\n\nw بتتنطق ف/v (Wasser = فاسر)، وv غالبًا ف (Vater = فاتر)، وz بتتنطق «تس» (zehn = تسين)، وj بتتنطق ي (ja = يا). وß سين قوية (groß).\n\nä زي e، أما ö وü فحروف متحركة بشفايف مدوّرة مالهاش مقابل في العربي: قول e أو i وإنت مدوّر شفايفك. والأسماء دايمًا أول حرف فيها كابيتال.",
            },
            "table": {"headers": ["letters", "sounds like", "example"], "rows": [
                ["ei", "ai (eye) / اي", "drei, mein"], ["ie", "ee / ii", "vier, Liebe"],
                ["eu, äu", "oy / وي", "neu, Häuser"], ["ch (a, o, u)", "خ", "acht, Buch"],
                ["ch (e, i)", "soft ش/خ", "ich, nicht"], ["sch", "ش", "Schule"],
                ["sp-, st-", "شب، شت", "Sport, Stadt"], ["w", "v", "Wasser"], ["v", "f", "Vater"],
                ["z", "ts / تس", "zehn"], ["j", "y / ي", "ja"], ["ß", "s", "groß"],
                ["ä / ö / ü", "e / rounded e / rounded i", "Käse, schön, fünf"],
            ]},
            "examples": ["a02", "a07", "a09"],
            "exercises": [
                ("___ule (school, sounds 'shoo-leh')", "Sch", "sch"), ("dr___ (three, sounds 'dry')", "ei", "ei / ie"),
                ("v___r (four, sounds 'feer')", "ie", "ei / ie"), ("n___ (new, sounds 'noy')", "eu", "eu"),
                ("___asser (water, sounds 'vasser')", "W", "w / v"), ("___ehn (ten, sounds 'tsayn')", "z", "z"),
                ("gro___ (big, a sharp s)", "ß", "ß"), ("K___se (cheese, sounds 'kayzeh')", "ä", "ä"),
            ],
        },
        "questions": {
            "title": {"ar": "الأسئلة: الفعل في الأول أو التاني", "en": "Questions: the verb comes first or second"},
            "explanation": {
                "en": "In a German statement the verb is always the second element: Du lernst Deutsch.\n\nFor a yes/no question, put the verb first: Lernst du Deutsch?\n\nFor a question with a question word (W-Fragen), the question word comes first and the verb second: Was lernst du? Wo ist das Hotel? Wann kommt der Bus?\n\nQuestion words: was (what), wer (who), wo (where), wann (when), warum (why), wie (how), woher (where from).\n\nCareful: wer means who, not where. wo means where.",
                "ar": "في الجملة الخبرية الألماني الفعل دايمًا العنصر التاني: Du lernst Deutsch (إنت بتتعلم ألماني).\n\nفي سؤال إجابته أيوه أو لأ، الفعل بييجي الأول: Lernst du Deutsch? (بتتعلم ألماني؟)\n\nفي سؤال بكلمة سؤال، كلمة السؤال الأول والفعل التاني: Was lernst du? Wo ist das Hotel? Wann kommt der Bus?\n\nكلمات السؤال: was (إيه)، wer (مين)، wo (فين)، wann (إمتى)، warum (ليه)، wie (إزاي)، woher (منين).\n\nخد بالك: wer معناها مين، مش فين. وwo معناها فين.",
            },
            "table": {"headers": ["", "1", "2", "3"], "rows": [
                ["statement", "Du", "lernst", "Deutsch."], ["yes/no question", "Lernst", "du", "Deutsch?"],
                ["W-question", "Was", "lernst", "du?"], ["W-question", "Wo", "ist", "das Hotel?"],
            ]},
            "examples": ["a31", "a34", "a39"],
            "exercises": [
                ("___ ist das? (who)", "Wer", "wer / wo"), ("___ ist die Toilette? (where)", "Wo", "wer / wo"),
                ("___ kommt der Bus? (when)", "Wann", "wann"), ("___ lernst du Deutsch? (why)", "Warum", "warum"),
                ("___ ist das? (what)", "Was", "was"), ("___ du Deutsch? (lernen)", "Lernst", "lernen"),
                ("Ich lerne Deutsch ___ Schwedisch. (and)", "und", "und"), ("Ich spreche Englisch, ___ langsam. (but)", "aber", "aber"),
            ],
        },
    },
    "nl": {
        "sounds": {
            "title": {"ar": "أصوات الهولندي", "en": "Dutch sounds"},
            "explanation": {
                "en": "Dutch spelling is regular once you know a few rules:\n\ng and ch are throat sounds like Arabic خ (goed, acht). This is the most typical Dutch sound.\n\nij and ei sound the same, close to English 'eye' (mijn, klein). ui has no English match: start with 'a' and round your lips (huis, uit). ou and au sound like 'ow' (oud).\n\noe sounds like 'oo' (goed, moeder). eu is a rounded e (neus).\n\nA double vowel is a long vowel: aa, ee, oo, uu (jaar, twee). In an open syllable one letter is enough: ja-ren, ko-men.\n\nw is softer than English w, v is close to f (vader), j is y (ja). sch = s + خ (school). The -n at the end of -en is often not pronounced (eten sounds like 'ay-tuh').",
                "ar": "الكتابة الهولندي منتظمة لما تعرف شوية قواعد:\n\ng وch بيتنطقوا من الزور زي الخاء (goed = خوت، acht = أخت). ده أشهر صوت في الهولندي.\n\nij وei نفس الصوت، قريب من «اي» (mijn = ماين، klein). ui مالهاش مقابل: ابدأ بـ «أ» ودوّر شفايفك (huis، uit). ou وau بيتنطقوا «او» (oud = اوت).\n\noe بتتنطق «uu» (goed، moeder = مودر). eu حرف e بشفايف مدوّرة (neus).\n\nالحرف المتحرك المتكرر صوته طويل: aa وee وoo وuu (jaar = يااار، twee = تفيي). وفي المقطع المفتوح حرف واحد كفاية: ja-ren، ko-men.\n\nw أخف من الإنجليزي، وv قريبة من ف (vader = فادر)، وj بتتنطق ي (ja = يا). sch = س + خ (school = سخول). والـ n في آخر ‎-en غالبًا مش بتتنطق (eten = ايتة).",
            },
            "table": {"headers": ["letters", "sounds like", "example"], "rows": [
                ["g, ch", "خ", "goed, acht"], ["ij, ei", "ai (eye) / اي", "mijn, klein"],
                ["ui", "rounded 'a-u'", "huis, uit"], ["ou, au", "ow / او", "oud"],
                ["oe", "oo / uu", "goed, moeder"], ["eu", "rounded e", "neus"],
                ["aa, ee, oo, uu", "long vowel", "jaar, twee"], ["sch", "s + خ", "school"],
                ["v", "close to f", "vader"], ["w", "soft v/w", "water"], ["j", "y / ي", "ja"],
                ["-en", "-uh", "eten, komen"],
            ]},
            "examples": ["a02", "a07", "a09"],
            "exercises": [
                ("h___s (house, rounded 'a-u')", "ui", "ui / ij"), ("m___n (my, sounds 'mine')", "ij", "ui / ij"),
                ("g___d (good, sounds 'khoot')", "oe", "oe"), ("j___r (year, a long a)", "aa", "a / aa"),
                ("___ool (school, s + kh)", "sch", "sch"), ("tw___ (two, a long e)", "ee", "e / ee"),
                ("___d (old, sounds 'owt')", "ou", "ou"), ("kl___n (small, sounds 'kline')", "ei", "ei"),
            ],
        },
        "questions": {
            "title": {"ar": "الأسئلة: الفعل في الأول أو التاني", "en": "Questions: the verb comes first or second"},
            "explanation": {
                "en": "Dutch word order works like German. In a statement the verb is second: Jij leert Nederlands.\n\nFor a yes/no question, put the verb first: Leer jij Nederlands? Note that the -t disappears when jij or je follows the verb.\n\nWith a question word, the question word comes first and the verb second: Wat leer je? Waar is het hotel? Wanneer komt de bus?\n\nQuestion words: wat (what), wie (who), waar (where), wanneer (when), waarom (why), hoe (how).\n\nCareful if you also learn German: Dutch wie means who, but German wie means how.",
                "ar": "ترتيب الكلام في الهولندي زي الألماني. في الجملة الخبرية الفعل التاني: Jij leert Nederlands.\n\nفي سؤال إجابته أيوه أو لأ الفعل بييجي الأول: Leer jij Nederlands? خد بالك إن الـ ‎-t بتختفي لما jij أو je ييجوا بعد الفعل.\n\nمع كلمة سؤال، كلمة السؤال الأول والفعل التاني: Wat leer je? Waar is het hotel? Wanneer komt de bus?\n\nكلمات السؤال: wat (إيه)، wie (مين)، waar (فين)، wanneer (إمتى)، waarom (ليه)، hoe (إزاي).\n\nخلي بالك لو بتتعلم ألماني كمان: wie في الهولندي معناها مين، لكن في الألماني معناها إزاي.",
            },
            "table": {"headers": ["", "1", "2", "3"], "rows": [
                ["statement", "Jij", "leert", "Nederlands."], ["yes/no question", "Leer", "jij", "Nederlands?"],
                ["question word", "Wat", "leer", "je?"], ["question word", "Waar", "is", "het hotel?"],
            ]},
            "examples": ["a31", "a34", "a39"],
            "exercises": [
                ("___ is dat? (who)", "Wie", "wie / waar"), ("___ is het toilet? (where)", "Waar", "wie / waar"),
                ("___ komt de bus? (when)", "Wanneer", "wanneer"), ("___ leer je Nederlands? (why)", "Waarom", "waarom"),
                ("___ is dat? (what)", "Wat", "wat"), ("___ jij Engels? (spreken)", "Spreek", "spreken"),
                ("Ik leer Nederlands ___ Zweeds. (and)", "en", "en"), ("Ik leer Nederlands, ___ langzaam. (but)", "maar", "maar"),
            ],
        },
    },
    "sv": {
        "sounds": {
            "title": {"ar": "أصوات السويدي", "en": "Swedish sounds"},
            "explanation": {
                "en": "Swedish has nine vowels: a, e, i, o, u, y, å, ä, ö. Each can be long or short: a vowel is long before one consonant and short before two: glas (glass, long a) but glass (ice cream, short a).\n\nå sounds like 'aw' in 'saw' (två). o is often like 'oo' (bo, sko). y is like i with rounded lips, the German ü (ny, typ). ä is like 'e' in 'bed' (äta) and ö like German ö (kök, öl).\n\nk, g and sk change before the soft vowels e, i, y, ä, ö: k becomes a soft 'ch' (kök, kyrka), g becomes y (göra, ge), sk becomes the sj-sound (sked). tj also gives the soft 'ch' (tjugo).\n\nThe sj-sound (sj, skj, stj: sjö, skjorta) is a breathy 'hw' made with rounded lips. j is like English y (ja). rs sounds like 'sh' (Lars, först).\n\nSwedish sings: two word melodies keep words apart, like anden (the duck) and anden (the spirit).",
                "ar": "السويدي فيه تسع حروف متحركة: a وe وi وo وu وy وå وä وö. وكل واحد ممكن يبقى طويل أو قصير: الحرف بيبقى طويل قبل حرف ساكن واحد وقصير قبل اتنين: glas (كوباية، a طويلة) لكن glass (آيس كريم، a قصيرة).\n\nå بتتنطق «أو» مفتوحة (två = تفو). وo غالبًا «أوو» (bo = بوو، sko = سكوو). وy زي i بس بشفايف مدوّرة، زي ü الألماني (ny). وä زي «إ» (äta = إيتا)، وö زي ö الألماني (kök).\n\nk وg وsk بيتغيروا قبل الحروف الناعمة e وi وy وä وö: k بتبقى «ش» خفيفة (kök = شوك)، وg بتبقى ي (göra = يورا)، وsk بتبقى صوت sj (sked). وtj كمان بتدي «ش» الخفيفة (tjugo = شوجو).\n\nصوت sj (sj وskj وstj: sjö، skjorta) صوت هوا بشفايف مدوّرة، بين «ش» و«خ» الخفيفة. وj زي ي (ja = يا). وrs بتتنطق «ش» (Lars = لاش، först = فوشت).\n\nالسويدي بيغني: فيه لحنين للكلمات بيفرّقوا بينها، زي anden (البطة) وanden (الروح).",
            },
            "table": {"headers": ["letters", "sounds like", "example"], "rows": [
                ["å", "aw / أو", "två, åtta"], ["y", "German ü", "ny, typ"],
                ["ä / ö", "e in bed / German ö", "äta / kök"], ["o", "oo / أوو", "bo, sko"],
                ["k + e i y ä ö", "soft ch / ش", "kök, kyrka"], ["g + e i y ä ö", "y / ي", "göra, ge"],
                ["sj, skj, stj, sk + e i", "sj-sound", "sjö, skjorta"], ["tj", "soft ch / ش", "tjugo"],
                ["j, dj, gj, hj", "y / ي", "ja, hjälp"], ["rs", "sh / ش", "Lars, först"],
            ]},
            "examples": ["a02", "a07", "a09"],
            "exercises": [
                ("___tta (eight, sounds 'otta')", "å", "a / å"), ("n___ (new, rounded i)", "y", "i / y"),
                ("___ök (kitchen, sounds 'shök')", "k", "k / sj"), ("___ö (lake, sj-sound)", "sj", "sj / s"),
                ("___ugo (twenty, sounds 'shugo')", "tj", "tj / t"), ("___öra (to do, sounds 'yöra')", "g", "g / j"),
                ("Hotellet är st___rt. (big, long o)", "o", "o / å"), ("___a, tack! (yes)", "J", "j / y"),
            ],
        },
        "questions": {
            "title": {"ar": "الأسئلة: الفعل الأول وكلمات السؤال", "en": "Questions: verb first and question words"},
            "explanation": {
                "en": "For a yes/no question Swedish puts the verb first: Du pratar engelska. → Pratar du engelska? (Do you speak English?) There is no 'do' like in English.\n\nWith a question word, the question word comes first and the verb second: Vad är det? Var ligger hotellet? När kommer bussen?\n\nQuestion words: vad (what), vem (who), var (where), vart (where to), när (when), varför (why), hur (how), vilken (which).\n\nShort words: och (and), eller (or), men (but), också (also).",
                "ar": "في سؤال أيوه/لأ السويدي بيحط الفعل الأول: Du pratar engelska. ← Pratar du engelska? (بتتكلم إنجليزي؟) ومفيش كلمة زيادة زي do في الإنجليزي.\n\nمع كلمة سؤال، كلمة السؤال الأول وبعدها الفعل: Vad är det? (ده إيه؟) Var ligger hotellet? (الفندق فين؟) När kommer bussen? (الأتوبيس جاي إمتى؟)\n\nكلمات السؤال: vad (إيه)، vem (مين)، var (فين)، vart (على فين)، när (إمتى)، varför (ليه)، hur (إزاي)، vilken (أنهي).\n\nكلمات صغيرة: och (و)، eller (أو)، men (بس/لكن)، också (كمان).",
            },
            "table": {"headers": ["", "question", "meaning"], "rows": [
                ["yes/no", "Pratar du engelska?", "Do you speak English?"], ["vad", "Vad är det?", "What is that?"],
                ["var", "Var ligger hotellet?", "Where is the hotel?"], ["när", "När kommer bussen?", "When is the bus coming?"],
                ["varför", "Varför lär du dig svenska?", "Why are you learning Swedish?"],
            ]},
            "examples": ["a31", "a34", "a39"],
            "exercises": [
                ("___ är det? (who)", "Vem", "vem"), ("___ är toaletten? (where)", "Var", "var"),
                ("___ kommer bussen? (when)", "När", "när"), ("___ lär du dig svenska? (why)", "Varför", "varför"),
                ("___ är det? (what)", "Vad", "vad"), ("___ du engelska? (prata)", "Pratar", "prata"),
                ("Jag pratar arabiska ___ engelska. (and)", "och", "och"), ("Jag lär mig svenska, ___ långsamt. (but)", "men", "men"),
            ],
        },
    },
}

TEXT_EN = "Omar: Hello! Do you speak English? / Receptionist: A little. And {Len}? / Omar: I'm learning {Len}, but slowly. Where is the toilet? / Receptionist: There. / Omar: Thanks! And when is the taxi coming? / Receptionist: Today, at twelve o'clock."
TEXT_AR = "عمر: أهلًا! حضرتك بتتكلم إنجليزي؟ / موظفة الاستقبال: شوية. و{Lar}؟ / عمر: بتعلّم {Lar}، بس بالراحة. الحمّام فين؟ / الموظفة: هناك. / عمر: شكرًا! والتاكسي جاي إمتى؟ / الموظفة: النهارده، الساعة اتناشر."

TEXTS = {
    "de": {
        "title": "Im Hotel",
        "body": "Omar: Hallo! Sprechen Sie Englisch?\nRezeption: Ein bisschen. Und Deutsch?\nOmar: Ich lerne Deutsch, aber langsam. Wo ist die Toilette?\nRezeption: Dort.\nOmar: Danke! Und wann kommt das Taxi?\nRezeption: Heute, um zwölf Uhr.",
        "glossary": ["speak_english", "a_little", "learn", "slowly", "toilet", "there", "when", "taxi", "today", "oclock"],
        "questions": [
            ("Wer lernt Deutsch?", ["Omar", "Die Rezeption", "Das Taxi"], 0),
            ("Wo ist die Toilette?", ["Hier", "Dort", "Im Taxi"], 1),
            ("Wann kommt das Taxi?", ["Morgen", "Heute um zwölf Uhr", "Am Montag"], 1),
        ],
    },
    "nl": {
        "title": "In het hotel",
        "body": "Omar: Hallo! Spreekt u Engels?\nReceptie: Een beetje. En Nederlands?\nOmar: Ik leer Nederlands, maar langzaam. Waar is het toilet?\nReceptie: Daar.\nOmar: Dank u! En wanneer komt de taxi?\nReceptie: Vandaag, om twaalf uur.",
        "glossary": ["speak_english", "a_little", "learn", "slowly", "toilet", "there", "when", "taxi", "today", "oclock"],
        "questions": [
            ("Wie leert Nederlands?", ["Omar", "De receptie", "De taxi"], 0),
            ("Waar is het toilet?", ["Hier", "Daar", "In de taxi"], 1),
            ("Wanneer komt de taxi?", ["Morgen", "Vandaag om twaalf uur", "Op maandag"], 1),
        ],
    },
    "sv": {
        "title": "På hotellet",
        "body": "Omar: Hej! Pratar du engelska?\nReceptionen: Lite. Och svenska?\nOmar: Jag lär mig svenska, men långsamt. Var är toaletten?\nReceptionen: Där.\nOmar: Tack! Och när kommer taxin?\nReceptionen: I dag, klockan tolv.",
        "glossary": ["speak_english", "a_little", "learn", "slowly", "toilet", "there", "when", "taxi", "today", "oclock"],
        "questions": [
            ("Vem lär sig svenska?", ["Omar", "Receptionen", "Taxin"], 0),
            ("Var är toaletten?", ["Här", "Där", "I taxin"], 1),
            ("När kommer taxin?", ["I morgon", "I dag klockan tolv", "På måndag"], 1),
        ],
    },
}

WRITING = (
    "languages", 8,
    "Write 2 or 3 short sentences in {Len}: which languages do you speak, and which are you learning?",
    "اكتب جملتين أو تلاتة قصيرين بال{Lar}: بتتكلم لغات إيه، وبتتعلم إيه؟",
)


# One card per sound on the sounds page (how to say it, a tip, examples).
from .a0_sounds import SOUNDS as _SOUNDS  # noqa: E402

for _lang, _guide in _SOUNDS.items():
    GRAMMAR[_lang]["sounds"]["guide"] = _guide
