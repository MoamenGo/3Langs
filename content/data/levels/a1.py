"""A1 units 5-11 (units 1-4 are in content/data/starter/). Unit 12 is the
review and mock exam, built automatically.

words:     concept | pos | English | Arabic | German | Dutch | Swedish
           (nouns with article; ", plural" after the noun when useful)
sentences: English | Arabic | German | Dutch | Swedish
"""

UNITS = [
    {
        "key": "u05",
        "write_en": "what you buy every week and how much it costs",
        "write_ar": "إيه اللي بتشتريه كل أسبوع وبكام",
        "words": """
shop | n | shop | محل | das Geschäft, Geschäfte | de winkel, winkels | en affär, affärer
supermarket | n | supermarket | سوبر ماركت | der Supermarkt, Supermärkte | de supermarkt, supermarkten | en stormarknad, stormarknader
money | n | money | فلوس | das Geld | het geld | pengar
price | n | price | سعر | der Preis, Preise | de prijs, prijzen | ett pris, priser
euro | n | euro | يورو | der Euro, Euro | de euro, euro's | en euro, euro
cheap_a1 | adj | cheap | رخيص | billig | goedkoop | billig
buy | v | to buy | يشتري | kaufen | kopen | köpa
pay | v | to pay | يدفع | bezahlen | betalen | betala
cost | v | to cost | يكلّف، تمنه | kosten | kosten | kosta
how_much | phr | how much | بكام، قد إيه | wie viel | hoeveel | hur mycket
shirt | n | shirt | قميص | das Hemd, Hemden | het overhemd, overhemden | en skjorta, skjortor
bag | n | bag | شنطة | die Tasche, Taschen | de tas, tassen | en väska, väskor
""",
        "sentences": """
How much does the bread cost? | العيش بكام؟ | Wie viel kostet das Brot? | Hoeveel kost het brood? | Hur mycket kostar brödet?
The shirt costs twenty euros. | القميص بعشرين يورو. | Das Hemd kostet zwanzig Euro. | Het overhemd kost twintig euro. | Skjortan kostar tjugo euro.
I don't have any money. | معييش فلوس. | Ich habe kein Geld. | Ik heb geen geld. | Jag har inga pengar.
Can I pay by card? | ينفع أدفع بالكارت؟ | Kann ich mit Karte bezahlen? | Kan ik met de kaart betalen? | Kan jag betala med kort?
""",
        "grammar": {
            "de": {
                "title": ("kein or nicht?", "kein ولا nicht؟"),
                "text": (
                    "kein negates a noun that would have ein or no article: Ich habe kein Geld. Das ist keine Tasche. It takes the same endings as ein (kein, keine, keinen).\n\nnicht negates everything else: verbs, adjectives, nouns with der/die/das, names: Das Hemd ist nicht billig. Ich kaufe das Brot nicht.\n\nnicht usually goes at the end of the sentence, or before the word it negates.",
                    "kein بتنفي اسم كان هيبقى معاه ein أو من غير أداة: Ich habe kein Geld (معييش فلوس). Das ist keine Tasche. وبتاخد نفس نهايات ein (kein, keine, keinen).\n\nnicht بتنفي أي حاجة تانية: الأفعال، الصفات، الأسماء اللي معاها der/die/das، والأسماء: Das Hemd ist nicht billig. Ich kaufe das Brot nicht.\n\nnicht غالبًا بتيجي في آخر الجملة أو قبل الكلمة اللي بتنفيها.",
                ),
                "table": [["", "masc.", "fem.", "neut.", "plural"], ["nominative", "kein", "keine", "kein", "keine"], ["accusative", "keinen", "keine", "kein", "keine"]],
                "exercises": [
                    ("Ich habe ___ Geld.", "kein", "kein / nicht"),
                    ("Das Hemd ist ___ teuer.", "nicht", "kein / nicht"),
                    ("Er kauft ___ Tasche.", "keine", "kein"),
                    ("Wir haben ___ Supermarkt hier.", "keinen", "kein"),
                ],
            },
            "nl": {
                "title": ("geen or niet with prices and shopping", "geen ولا niet في الشرا"),
                "text": (
                    "Remember: geen replaces een or comes before a noun without an article: Ik heb geen geld. Dat is geen tas.\n\nniet negates the rest: Het overhemd is niet goedkoop. Ik koop het brood niet.\n\nPrices: twintig euro (no plural -s after a number), 2,50 = twee euro vijftig. Ask: Hoeveel kost ...? or Wat kost ...?",
                    "افتكر: geen بتيجي مكان een أو قبل اسم من غير أداة: Ik heb geen geld. Dat is geen tas.\n\nniet بتنفي الباقي: Het overhemd is niet goedkoop. Ik koop het brood niet.\n\nالأسعار: twintig euro (من غير ‎-s بعد الرقم)، و2,50 = twee euro vijftig. تسأل: Hoeveel kost ...? أو Wat kost ...?",
                ),
                "exercises": [
                    ("Ik heb ___ geld.", "geen", "geen / niet"),
                    ("Het overhemd is ___ duur.", "niet", "geen / niet"),
                    ("___ kost de tas?", "Hoeveel", "hoeveel"),
                    ("Dat is ___ supermarkt.", "geen", "geen / niet"),
                ],
            },
            "sv": {
                "title": ("inga or inte? Prices and ett/en", "inga ولا inte؟ والأسعار"),
                "text": (
                    "Swedish negates with inte, right after the verb in a main clause: Skjortan är inte billig. Jag köper inte brödet.\n\nBefore a noun you can also use ingen (en word), inget (ett word) or inga (plural): Jag har inga pengar. Det är ingen väska.\n\nPrices: tjugo euro, fem kronor. Ask: Hur mycket kostar ...? or Vad kostar ...? The verb only has one form for every person: jag kostar, du kostar, den kostar.",
                    "السويدي بينفي بـ inte، على طول بعد الفعل في الجملة الرئيسية: Skjortan är inte billig (القميص مش رخيص). Jag köper inte brödet.\n\nقبل الاسم ممكن تستخدم ingen (لكلمة en) أو inget (لكلمة ett) أو inga (للجمع): Jag har inga pengar (معييش فلوس). Det är ingen väska.\n\nالأسعار: tjugo euro، fem kronor. تسأل: Hur mycket kostar ...? أو Vad kostar ...? والفعل ليه شكل واحد لكل الأشخاص: jag kostar، du kostar، den kostar.",
                ),
                "table": [["", "en word", "ett word", "plural"], ["no / not any", "ingen", "inget", "inga"], ["example", "ingen väska", "inget pris", "inga pengar"]],
                "exercises": [
                    ("Jag har ___ pengar.", "inga", "ingen / inget / inga"),
                    ("Skjortan är ___ dyr.", "inte", "inte / inga"),
                    ("Hur mycket ___ väskan?", "kostar", "kosta"),
                    ("Det är ___ stormarknad här.", "ingen", "ingen / inget"),
                ],
            },
        },
    },
    {
        "key": "u06",
        "write_en": "your typical day from morning to evening",
        "write_ar": "يومك العادي من الصبح لبالليل",
        "words": """
get_up | v | to get up | يصحى، يقوم | aufstehen | opstaan | stiga upp
sleep | v | to sleep | ينام | schlafen | slapen | sova
work | v | to work | يشتغل | arbeiten | werken | arbeta
morning | n | morning | الصبح | der Morgen, Morgen | de ochtend, ochtenden | en morgon, morgnar
evening | n | evening | المسا، بالليل | der Abend, Abende | de avond, avonden | en kväll, kvällar
hour | n | hour | ساعة | die Stunde, Stunden | het uur, uren | en timme, timmar
clock_time | n | clock; o'clock | ساعة (الوقت) | die Uhr, Uhren | de klok, klokken | en klocka, klockor
always | adv | always | دايمًا | immer | altijd | alltid
often | adv | often | كتير، غالبًا | oft | vaak | ofta
today | adv | today | النهاردة | heute | vandaag | i dag
tomorrow | adv | tomorrow | بكرة | morgen | morgen | i morgon
late | adj | late | متأخر | spät | laat | sent
""",
        "sentences": """
I get up at seven o'clock. | بصحى الساعة سبعة. | Ich stehe um sieben Uhr auf. | Ik sta om zeven uur op. | Jag stiger upp klockan sju.
What time is it? | الساعة كام؟ | Wie spät ist es? | Hoe laat is het? | Vad är klockan?
Today I work until five. | النهاردة هشتغل لحد خمسة. | Heute arbeite ich bis fünf. | Vandaag werk ik tot vijf uur. | I dag arbetar jag till fem.
In the evening I often sleep late. | بالليل غالبًا بنام متأخر. | Am Abend schlafe ich oft spät. | 's Avonds slaap ik vaak laat. | På kvällen sover jag ofta sent.
""",
        "grammar": {
            "de": {
                "title": ("Separable verbs and verb second", "الأفعال اللي بتنفصل والفعل في المكان التاني"),
                "text": (
                    "Some verbs have a prefix that splits off: aufstehen → Ich stehe um sieben Uhr auf. The verb goes in position 2, the prefix goes to the very end.\n\nThe verb is always the second element in a statement, even when the sentence starts with a time: Heute arbeite ich bis fünf. (not: Heute ich arbeite).\n\nTime: um sieben Uhr = at seven o'clock; Wie spät ist es? = What time is it?",
                    "فيه أفعال ليها بادئة بتنفصل: aufstehen ← Ich stehe um sieben Uhr auf. الفعل في المكان التاني والبادئة في آخر الجملة خالص.\n\nالفعل دايمًا العنصر التاني في الجملة الخبرية، حتى لو الجملة بدأت بوقت: Heute arbeite ich bis fünf (مش Heute ich arbeite).\n\nالوقت: um sieben Uhr = الساعة سبعة؛ Wie spät ist es? = الساعة كام؟",
                ),
                "exercises": [
                    ("Ich ___ um sieben Uhr auf.", "stehe", "aufstehen"),
                    ("Er steht um sechs Uhr ___.", "auf", "aufstehen"),
                    ("Heute ___ ich bis fünf.", "arbeite", "arbeiten"),
                    ("Am Abend ___ er oft spät.", "schläft", "schlafen"),
                ],
            },
            "nl": {
                "title": ("Separable verbs and inversion", "الأفعال اللي بتنفصل وتقديم الفعل"),
                "text": (
                    "Like German, Dutch has separable verbs: opstaan → Ik sta om zeven uur op. The prefix goes to the end.\n\nThe verb comes second; if you start with a time, the subject moves after the verb: Vandaag werk ik tot vijf uur.\n\nTime: om zeven uur = at seven; Hoe laat is het? = What time is it? Watch out: half acht means 7:30 (half to eight), as in German halb acht.",
                    "زي الألماني، الهولندي فيه أفعال بتنفصل: opstaan ← Ik sta om zeven uur op. البادئة بتروح للآخر.\n\nالفعل في المكان التاني؛ لو بدأت بوقت، الفاعل ييجي بعد الفعل: Vandaag werk ik tot vijf uur.\n\nالوقت: om zeven uur = الساعة سبعة؛ Hoe laat is het? = الساعة كام؟ خلي بالك: half acht يعني سبعة ونص (نص قبل تمانية)، زي halb acht في الألماني.",
                ),
                "exercises": [
                    ("Ik ___ om zeven uur op.", "sta", "opstaan"),
                    ("Hij staat om zes uur ___.", "op", "opstaan"),
                    ("Vandaag ___ ik tot vijf uur.", "werk", "werken"),
                    ("'s Avonds ___ zij vaak laat.", "slaapt", "slapen"),
                ],
            },
            "sv": {
                "title": ("Verb second and telling the time", "الفعل في المكان التاني والساعة"),
                "text": (
                    "In a Swedish main clause the verb is always in second place. If the sentence starts with a time word, the subject moves after the verb: Jag arbetar i dag. I dag arbetar jag.\n\nParticle verbs: the small word stays after the verb and is stressed: stiga upp (get up): Jag stiger upp klockan sju.\n\nTime: Vad är klockan? Klockan är sju. halv åtta = 7:30 (half to eight, like German), kvart över sju = 7:15, kvart i åtta = 7:45.",
                    "في الجملة الرئيسية السويدي الفعل دايمًا في المكان التاني. لو الجملة بدأت بكلمة وقت، الفاعل بيروح بعد الفعل: Jag arbetar i dag. I dag arbetar jag.\n\nالأفعال اللي ليها جزء صغير: الجزء ده بييجي بعد الفعل وعليه الضغط: stiga upp (يصحى/يقوم): Jag stiger upp klockan sju.\n\nالساعة: Vad är klockan? (الساعة كام؟) Klockan är sju. halv åtta = سبعة ونص (نص لتمانية، زي الألماني)، kvart över sju = سبعة وربع، kvart i åtta = تمانية إلا ربع.",
                ),
                "table": [["", "1", "2 (verb)", "3"], ["normal", "Jag", "arbetar", "i dag."], ["time first", "I dag", "arbetar", "jag."], ["question word", "Vad", "är", "klockan?"]],
                "exercises": [
                    ("I dag ___ jag till fem. (arbeta)", "arbetar", "arbeta"),
                    ("Jag stiger ___ klockan sju.", "upp", "stiga upp"),
                    ("Vad ___ klockan?", "är", "vara"),
                    ("På kvällen ___ jag ofta sent. (sova)", "sover", "sova"),
                ],
            },
        },
    },
    {
        "key": "u07",
        "write_en": "what you like to do in your free time",
        "write_ar": "بتحب تعمل إيه في وقت فراغك",
        "words": """
play | v | to play | يلعب | spielen | spelen | spela
read | v | to read | يقرا | lesen | lezen | läsa
swim | v | to swim | يعوم | schwimmen | zwemmen | simma
cook | v | to cook | يطبخ | kochen | koken | laga mat
music | n | music | مزيكا | die Musik | de muziek | musik
football | n | football | كورة | der Fußball | het voetbal | fotboll
book | n | book | كتاب | das Buch, Bücher | het boek, boeken | en bok, böcker
film | n | film | فيلم | der Film, Filme | de film, films | en film, filmer
friend | n | friend | صاحب | der Freund, Freunde | de vriend, vrienden | en vän, vänner
weekend | n | weekend | الويك إند | das Wochenende, Wochenenden | het weekend, weekenden | en helg, helger
can | v | can, to be able to | يقدر | können | kunnen | kunna
gladly | adv | gladly (like to) | بحب، بكل سرور | gern | graag | gärna
""",
        "sentences": """
I like to read books. | بحب أقرا كتب. | Ich lese gern Bücher. | Ik lees graag boeken. | Jag läser gärna böcker.
Can you swim? | تعرف تعوم؟ | Kannst du schwimmen? | Kun jij zwemmen? | Kan du simma?
At the weekend I play football with friends. | في الويك إند بلعب كورة مع أصحابي. | Am Wochenende spiele ich mit Freunden Fußball. | In het weekend speel ik voetbal met vrienden. | På helgen spelar jag fotboll med vänner.
We want to see a film. | عايزين نشوف فيلم. | Wir wollen einen Film sehen. | We willen een film zien. | Vi vill se en film.
""",
        "grammar": {
            "de": {
                "title": ("gern and the modal verbs können, wollen", "gern والأفعال können وwollen"),
                "text": (
                    "To say you like doing something, add gern after the verb: Ich lese gern. Ich spiele gern Fußball. Not liking it: nicht gern.\n\nModal verbs push the main verb to the end in the infinitive: Ich kann schwimmen. Wir wollen einen Film sehen.\n\nkönnen: ich kann, du kannst, er kann, wir können, ihr könnt, sie können. wollen: ich will, du willst, er will, wir wollen, ihr wollt, sie wollen.",
                    "عشان تقول بتحب تعمل حاجة، زوّد gern بعد الفعل: Ich lese gern (بحب أقرا). Ich spiele gern Fußball. ومش بتحب: nicht gern.\n\nأفعال الوجه بتزق الفعل الأساسي لآخر الجملة في المصدر: Ich kann schwimmen. Wir wollen einen Film sehen.\n\nkönnen: ich kann, du kannst, er kann, wir können, ihr könnt, sie können. وwollen: ich will, du willst, er will, wir wollen, ihr wollt, sie wollen.",
                ),
                "table": [["", "können", "wollen"], ["ich", "kann", "will"], ["du", "kannst", "willst"], ["er/sie/es", "kann", "will"], ["wir", "können", "wollen"], ["ihr", "könnt", "wollt"], ["sie/Sie", "können", "wollen"]],
                "exercises": [
                    ("Ich lese ___ Bücher.", "gern", "gern"),
                    ("___ du schwimmen?", "Kannst", "können"),
                    ("Wir ___ einen Film sehen.", "wollen", "wollen"),
                    ("Er ___ gut kochen.", "kann", "können"),
                ],
            },
            "nl": {
                "title": ("graag and the modal verbs kunnen, willen", "graag والأفعال kunnen وwillen"),
                "text": (
                    "graag after the verb means you like doing it: Ik lees graag. Ik speel graag voetbal. Not: niet graag.\n\nModal verbs send the main verb to the end: Ik kan zwemmen. We willen een film zien.\n\nkunnen: ik kan, jij kunt (kun jij?), hij kan, wij kunnen. willen: ik wil, jij wilt (wil jij?), hij wil, wij willen.",
                    "graag بعد الفعل معناها إنك بتحب تعمله: Ik lees graag. Ik speel graag voetbal. ومش بتحب: niet graag.\n\nأفعال الوجه بتبعت الفعل الأساسي للآخر: Ik kan zwemmen. We willen een film zien.\n\nkunnen: ik kan, jij kunt (kun jij?), hij kan, wij kunnen. وwillen: ik wil, jij wilt (wil jij?), hij wil, wij willen.",
                ),
                "exercises": [
                    ("Ik lees ___ boeken.", "graag", "graag"),
                    ("___ jij zwemmen?", "Kun", "kunnen"),
                    ("Wij ___ een film zien.", "willen", "willen"),
                    ("Hij ___ goed koken.", "kan", "kunnen"),
                ],
            },
            "sv": {
                "title": ("gärna and the modal verbs kan, vill", "gärna وأفعال kan وvill"),
                "text": (
                    "gärna means 'gladly': Jag läser gärna böcker = I like reading books. It comes right after the verb.\n\nModal verbs take a plain infinitive with no att: Jag kan simma. Vi vill se en film. Present forms: kan (can), vill (want), ska (shall, will), måste (must).\n\nSwedish infinitives usually end in -a: läsa, spela, simma. The present adds -r: läser, spelar, simmar, the same for every person.",
                    "gärna معناها «بكل سرور/بحب»: Jag läser gärna böcker = بحب أقرا كتب. وبتيجي على طول بعد الفعل.\n\nالأفعال المساعدة بتاخد مصدر من غير att: Jag kan simma (أعرف أعوم). Vi vill se en film (عايزين نشوف فيلم). المضارع: kan (يقدر)، vill (عايز)، ska (هـ، المفروض)، måste (لازم).\n\nالمصدر السويدي غالبًا بيخلص بـ ‎-a: läsa، spela، simma. والمضارع بيزوّد ‎-r: läser، spelar، simmar، ونفس الشكل لكل الأشخاص.",
                ),
                "table": [["", "kunna", "vilja", "spela"], ["jag / du / hon", "kan", "vill", "spelar"], ["vi / ni / de", "kan", "vill", "spelar"]],
                "exercises": [
                    ("Jag läser ___ böcker. (gladly)", "gärna", "gärna"),
                    ("___ du simma? (can)", "Kan", "kunna"),
                    ("Vi ___ se en film. (want)", "vill", "vilja"),
                    ("På helgen ___ jag fotboll. (spela)", "spelar", "spela"),
                ],
            },
        },
    },
    {
        "key": "u08",
        "write_en": "the way from your home to a place you like in your city",
        "write_ar": "الطريق من بيتك لمكان بتحبه في مدينتك",
        "words": """
street | n | street | شارع | die Straße, Straßen | de straat, straten | en gata, gator
station | n | station | محطة | der Bahnhof, Bahnhöfe | het station, stations | en station, stationer
bank | n | bank | بنك | die Bank, Banken | de bank, banken | en bank, banker
pharmacy | n | pharmacy | صيدلية | die Apotheke, Apotheken | de apotheek, apotheken | ett apotek, apotek
museum | n | museum | متحف | das Museum, Museen | het museum, musea | ett museum, museer
park | n | park | جنينة، حديقة | der Park, Parks | het park, parken | en park, parker
left | adv | left | شمال | links | links | till vänster
right_dir | adv | right | يمين | rechts | rechts | till höger
straight_on | adv | straight on | على طول | geradeaus | rechtdoor | rakt fram
near | adj | near | قريب | nah | dichtbij | nära
far | adj | far | بعيد | weit | ver | långt
where | adv | where | فين | wo | waar | var
""",
        "sentences": """
Excuse me, where is the station? | لو سمحت، المحطة فين؟ | Entschuldigung, wo ist der Bahnhof? | Pardon, waar is het station? | Ursäkta, var ligger stationen?
Go straight on and then left. | امشي على طول وبعدين شمال. | Gehen Sie geradeaus und dann links. | Ga rechtdoor en dan links. | Gå rakt fram och sedan till vänster.
The pharmacy is next to the bank. | الصيدلية جنب البنك. | Die Apotheke ist neben der Bank. | De apotheek is naast de bank. | Apoteket ligger bredvid banken.
Is the museum far? No, it is near. | المتحف بعيد؟ لأ، قريب. | Ist das Museum weit? Nein, es ist nah. | Is het museum ver? Nee, het is dichtbij. | Ligger museet långt bort? Nej, det ligger nära.
""",
        "grammar": {
            "de": {
                "title": ("The imperative and in, an, bei + dative", "الأمر وin وan وbei مع الداتيف"),
                "text": (
                    "Imperative: polite form = verb + Sie: Gehen Sie geradeaus! Informal (du) = verb stem: Geh! Nimm den Bus!\n\nAfter in, an, bei, neben (answering wo?) the noun is in the dative: der/das → dem, die → der. Ich bin im Park (in + dem). Die Apotheke ist neben der Bank. Ich wohne bei meinem Bruder.",
                    "الأمر: الصيغة الرسمية = الفعل + Sie: Gehen Sie geradeaus! والعادية (du) = جذر الفعل: Geh! Nimm den Bus!\n\nبعد in وan وbei وneben (لما بتجاوب على wo؟ فين) الاسم بيبقى داتيف: der/das ← dem، وdie ← der. Ich bin im Park (in + dem). Die Apotheke ist neben der Bank. Ich wohne bei meinem Bruder.",
                ),
                "table": [["", "masc.", "fem.", "neut.", "plural"], ["dative", "dem", "der", "dem", "den (+n)"]],
                "exercises": [
                    ("___ Sie geradeaus! (gehen)", "Gehen", "gehen"),
                    ("Die Apotheke ist neben ___ Bank.", "der", "die"),
                    ("Ich bin ___ Park.", "im", "in + dem"),
                    ("Wo ___ der Bahnhof?", "ist", "sein"),
                ],
            },
            "nl": {
                "title": ("The imperative and asking the way", "الأمر والسؤال عن الطريق"),
                "text": (
                    "The Dutch imperative is just the stem: Ga rechtdoor! Neem de bus! Kom hier! For politeness add u after it (Gaat u rechtdoor) or add maar / even: Kijk even.\n\nDutch has no cases: prepositions don't change the article: naast de bank, in het park, bij het station.\n\nTo ask: Waar is ...? Hoe kom ik bij ...? (How do I get to ...?)",
                    "الأمر في الهولندي هو الجذر بس: Ga rechtdoor! Neem de bus! Kom hier! ولو عايز تبقى مؤدب زوّد u بعده (Gaat u rechtdoor) أو maar / even: Kijk even.\n\nالهولندي مفيهوش حالات إعرابية: حروف الجر مش بتغير الأداة: naast de bank، in het park، bij het station.\n\nتسأل: Waar is ...? وHoe kom ik bij ...? (أروح ... إزاي؟)",
                ),
                "exercises": [
                    ("___ rechtdoor! (gaan)", "Ga", "gaan"),
                    ("De apotheek is ___ de bank. (next to)", "naast", "naast"),
                    ("___ is het station?", "Waar", "waar"),
                    ("___ de bus! (nemen)", "Neem", "nemen"),
                ],
            },
            "sv": {
                "title": ("Where things are: ligger, and the imperative", "الحاجة فين: ligger، وصيغة الأمر"),
                "text": (
                    "For where buildings and places are, Swedish says ligger (lies): Var ligger stationen? Apoteket ligger bredvid banken.\n\nThe imperative is just the verb stem, the infinitive without -a when it ends in -a after a consonant: gå! (go), ta! (take), sväng! (turn, from svänga). It is the same for one or many people: Gå rakt fram!\n\nThe definite article is an ending: en station → stationen, ett apotek → apoteket.",
                    "عشان تقول المباني والأماكن فين، السويدي بيقول ligger (نايمة/موجودة): Var ligger stationen? (المحطة فين؟) Apoteket ligger bredvid banken (الصيدلية جنب البنك).\n\nصيغة الأمر هي جذر الفعل: gå! (امشي)، ta! (خد)، sväng! (لف، من svänga). ونفس الشكل لواحد أو لكذا حد: Gå rakt fram! (امشي على طول).\n\nأداة التعريف نهاية في آخر الكلمة: en station ← stationen، ett apotek ← apoteket.",
                ),
                "exercises": [
                    ("Var ___ stationen? (lie)", "ligger", "ligga"),
                    ("___ rakt fram! (go)", "Gå", "gå"),
                    ("Apoteket ligger bredvid ___. (the bank)", "banken", "en bank"),
                    ("Museet ligger ___ till höger. (turn: svänga)", "sväng", "svänga"),
                ],
            },
        },
    },
    {
        "key": "u09",
        "write_en": "a trip you took: where, how and with whom",
        "write_ar": "رحلة عملتها: فين وإزاي ومع مين",
        "words": """
train | n | train | قطر | der Zug, Züge | de trein, treinen | ett tåg, tåg
bus | n | bus | أتوبيس | der Bus, Busse | de bus, bussen | en buss, bussar
car | n | car | عربية | das Auto, Autos | de auto, auto's | en bil, bilar
plane | n | plane | طيارة | das Flugzeug, Flugzeuge | het vliegtuig, vliegtuigen | ett flygplan, flygplan
ticket | n | ticket | تذكرة | die Fahrkarte, Fahrkarten | het kaartje, kaartjes | en biljett, biljetter
suitcase | n | suitcase | شنطة سفر | der Koffer, Koffer | de koffer, koffers | en resväska, resväskor
travel | v | to travel | يسافر | reisen | reizen | resa
drive | v | to drive; to go (by vehicle) | يسوق؛ يروح بمواصلة | fahren | rijden | köra
fly | v | to fly | يطير، يسافر بالطيارة | fliegen | vliegen | flyga
must | v | must, to have to | لازم | müssen | moeten | måste
departure | n | departure | قيام، مغادرة | die Abfahrt, Abfahrten | het vertrek | en avgång, avgångar
holiday | n | holiday, vacation | إجازة | der Urlaub, Urlaube | de vakantie, vakanties | en semester, semestrar
""",
        "sentences": """
I go to work by train. | بروح الشغل بالقطر. | Ich fahre mit dem Zug zur Arbeit. | Ik ga met de trein naar mijn werk. | Jag åker tåg till jobbet.
We have to buy a ticket. | لازم نشتري تذكرة. | Wir müssen eine Fahrkarte kaufen. | We moeten een kaartje kopen. | Vi måste köpa en biljett.
When does the bus leave? | الأتوبيس بيقوم إمتى؟ | Wann fährt der Bus ab? | Wanneer vertrekt de bus? | När går bussen?
In the holidays we fly to Sweden. | في الإجازة هنسافر السويد بالطيارة. | Im Urlaub fliegen wir nach Schweden. | In de vakantie vliegen we naar Zweden. | På semestern flyger vi till Sverige.
""",
        "grammar": {
            "de": {
                "title": ("müssen, dürfen and mit + dative", "müssen وdürfen وmit مع الداتيف"),
                "text": (
                    "müssen (must): ich muss, du musst, er muss, wir müssen, ihr müsst, sie müssen. dürfen (may): ich darf, du darfst, er darf, wir dürfen. Hier darf man nicht rauchen = smoking is not allowed here.\n\nmit always takes the dative: mit dem Zug, mit der Bahn, mit dem Auto. Going by vehicle is fahren (ich fahre, du fährst, er fährt).",
                    "müssen (لازم): ich muss, du musst, er muss, wir müssen, ihr müsst, sie müssen. وdürfen (مسموح): ich darf, du darfst, er darf, wir dürfen. Hier darf man nicht rauchen = ممنوع التدخين هنا.\n\nmit دايمًا بتاخد داتيف: mit dem Zug، mit der Bahn، mit dem Auto. والسفر بمواصلة اسمه fahren (ich fahre, du fährst, er fährt).",
                ),
                "exercises": [
                    ("Wir ___ eine Fahrkarte kaufen.", "müssen", "müssen"),
                    ("Ich fahre mit ___ Zug.", "dem", "der"),
                    ("Hier ___ man nicht rauchen.", "darf", "dürfen"),
                    ("Er ___ mit dem Auto. (fahren)", "fährt", "fahren"),
                ],
            },
            "nl": {
                "title": ("moeten, mogen and travelling met", "moeten وmogen والسفر بـ met"),
                "text": (
                    "moeten (must): ik moet, jij moet, hij moet, wij moeten. mogen (may): ik mag, jij mag, hij mag, wij mogen. Hier mag je niet roken.\n\nBy train/bus = met de trein / met de bus. Dutch splits German fahren: rijden for driving (Ik rijd naar Utrecht), gaan for going in general (Ik ga met de trein).\n\nFalse friend: Dutch rijden is not reiten (to ride a horse) only; it is any driving.",
                    "moeten (لازم): ik moet, jij moet, hij moet, wij moeten. وmogen (مسموح): ik mag, jij mag, hij mag, wij mogen. Hier mag je niet roken.\n\nبالقطر/بالأتوبيس = met de trein / met de bus. الهولندي بيقسم fahren الألماني: rijden للسواقة (Ik rijd naar Utrecht)، وgaan للروحان عمومًا (Ik ga met de trein).\n\nخلي بالك: rijden في الهولندي مش ركوب الخيل بس زي reiten؛ دي أي سواقة.",
                ),
                "exercises": [
                    ("We ___ een kaartje kopen.", "moeten", "moeten"),
                    ("Ik ga ___ de trein.", "met", "met"),
                    ("Hier ___ je niet roken.", "mag", "mogen"),
                    ("Hij ___ naar Utrecht. (drive)", "rijdt", "rijden"),
                ],
            },
            "sv": {
                "title": ("måste, åka and the future with ska", "måste وåka والمستقبل بـ ska"),
                "text": (
                    "måste = must, have to: Vi måste köpa en biljett. Like other modals it takes an infinitive with no att.\n\nåka is to go by vehicle: Jag åker tåg (I go by train), Vi åker till Stockholm. gå is to walk, but also 'leave' for buses and trains: När går bussen?\n\nska + infinitive is used for plans: I morgon ska vi flyga till Sverige.",
                    "måste = لازم: Vi måste köpa en biljett (لازم نشتري تذكرة). وزي باقي الأفعال المساعدة بتاخد مصدر من غير att.\n\nåka يعني يروح بمواصلة: Jag åker tåg (بروح بالقطر)، Vi åker till Stockholm. وgå يعني يمشي، بس كمان «يتحرك» للأتوبيس والقطر: När går bussen? (الأتوبيس بيتحرك إمتى؟)\n\nska + مصدر للخطط: I morgon ska vi flyga till Sverige (بكرة هنسافر السويد بالطيارة).",
                ),
                "exercises": [
                    ("Vi ___ köpa en biljett. (must)", "måste", "måste"),
                    ("Jag ___ tåg till jobbet.", "åker", "åka"),
                    ("När ___ bussen?", "går", "gå"),
                    ("I morgon ___ vi flyga. (plan)", "ska", "ska"),
                ],
            },
        },
    },
    {
        "key": "u10",
        "write_en": "a time you were ill and what you did",
        "write_ar": "مرة كنت عيان وعملت إيه",
        "words": """
head | n | head | راس | der Kopf, Köpfe | het hoofd, hoofden | ett huvud, huvuden
belly | n | belly, stomach | بطن | der Bauch, Bäuche | de buik, buiken | en mage, magar
arm | n | arm | دراع | der Arm, Arme | de arm, armen | en arm, armar
leg | n | leg | رجل | das Bein, Beine | het been, benen | ett ben, ben
doctor | n | doctor | دكتور | der Arzt, Ärzte | de dokter, dokters | en läkare, läkare
medicine | n | medicine | دوا | das Medikament, Medikamente | het medicijn, medicijnen | ett läkemedel, läkemedel
ill | adj | ill, sick | عيان | krank | ziek | sjuk
healthy | adj | healthy | صحي، بصحة كويسة | gesund | gezond | frisk
hurt | v | to hurt | يوجع | wehtun | pijn doen | göra ont
pain | n | pain | وجع | der Schmerz, Schmerzen | de pijn | en smärta, smärtor
fever | n | fever | سخونية، حرارة | das Fieber | de koorts | feber
should | v | should, to be supposed to | المفروض | sollen | moeten | borde
""",
        "sentences": """
My head hurts. | راسي بتوجعني. | Mein Kopf tut weh. | Mijn hoofd doet pijn. | Jag har ont i huvudet.
I am ill and have a fever. | أنا عيان وعندي سخونية. | Ich bin krank und habe Fieber. | Ik ben ziek en heb koorts. | Jag är sjuk och har feber.
You should go to the doctor. | المفروض تروح للدكتور. | Du sollst zum Arzt gehen. | Je moet naar de dokter gaan. | Du borde gå till läkaren.
Take this medicine three times a day. | خد الدوا ده تلات مرات في اليوم. | Nehmen Sie das Medikament dreimal am Tag. | Neem dit medicijn drie keer per dag. | Ta det här läkemedlet tre gånger om dagen.
""",
        "grammar": {
            "de": {
                "title": ("sollen and pronouns in the accusative", "sollen والضمائر في الأكوزاتيف"),
                "text": (
                    "sollen passes on advice or an instruction from someone else: Du sollst zum Arzt gehen (the doctor says so). ich soll, du sollst, er soll, wir sollen.\n\nPersonal pronouns in the accusative: mich, dich, ihn, sie, es, uns, euch, sie/Sie. Der Arzt untersucht mich.\n\nPain: Mein Kopf tut weh. Ich habe Kopfschmerzen / Bauchschmerzen.",
                    "sollen بتنقل نصيحة أو تعليمات من حد تاني: Du sollst zum Arzt gehen (الدكتور قال كده). ich soll, du sollst, er soll, wir sollen.\n\nالضمائر في الأكوزاتيف: mich, dich, ihn, sie, es, uns, euch, sie/Sie. Der Arzt untersucht mich (الدكتور بيكشف عليّا).\n\nالوجع: Mein Kopf tut weh. Ich habe Kopfschmerzen / Bauchschmerzen.",
                ),
                "table": [["nominative", "ich", "du", "er", "sie", "es", "wir", "ihr", "sie/Sie"], ["accusative", "mich", "dich", "ihn", "sie", "es", "uns", "euch", "sie/Sie"]],
                "exercises": [
                    ("Du ___ zum Arzt gehen.", "sollst", "sollen"),
                    ("Der Arzt untersucht ___. (ich)", "mich", "ich"),
                    ("Mein Kopf tut ___.", "weh", "wehtun"),
                    ("Ich sehe ___ morgen. (er)", "ihn", "er"),
                ],
            },
            "nl": {
                "title": ("Pain, moeten for advice, object pronouns", "الوجع وmoeten للنصيحة وضماير المفعول"),
                "text": (
                    "Pain: Mijn hoofd doet pijn. Ik heb hoofdpijn / buikpijn.\n\nDutch has no sollen: use moeten for advice (Je moet naar de dokter gaan) or zou moeten for softer advice (Je zou moeten rusten).\n\nObject pronouns: mij (me), jou (je), hem, haar, ons, jullie, hen/hun (them). De dokter onderzoekt mij.",
                    "الوجع: Mijn hoofd doet pijn. Ik heb hoofdpijn / buikpijn.\n\nالهولندي مفيهوش sollen: استخدم moeten للنصيحة (Je moet naar de dokter gaan) أو zou moeten لنصيحة أخف (Je zou moeten rusten).\n\nضماير المفعول: mij (me)، jou (je)، hem، haar، ons، jullie، hen/hun. De dokter onderzoekt mij.",
                ),
                "exercises": [
                    ("Mijn hoofd doet ___.", "pijn", "pijn doen"),
                    ("Je ___ naar de dokter gaan.", "moet", "moeten"),
                    ("De dokter onderzoekt ___. (ik)", "mij", "ik"),
                    ("Ik zie ___ morgen. (hij)", "hem", "hij"),
                ],
            },
            "sv": {
                "title": ("ha ont i, borde and object pronouns", "ha ont i وborde وضماير المفعول"),
                "text": (
                    "Pain: jag har ont i + body part with the definite ending: Jag har ont i huvudet (my head hurts), ont i magen.\n\nborde = should (advice): Du borde gå till läkaren. måste is stronger: Du måste ta medicinen.\n\nObject pronouns: mig (me), dig (you), honom (him), henne (her), oss (us), er (you), dem (them). In speech mig, dig are said 'mej, dej'.",
                    "الوجع: jag har ont i + عضو الجسم بأداة التعريف في الآخر: Jag har ont i huvudet (راسي بتوجعني)، ont i magen (بطني بتوجعني).\n\nborde = المفروض (نصيحة): Du borde gå till läkaren (المفروض تروح للدكتور). وmåste أقوى: Du måste ta medicinen.\n\nضماير المفعول: mig (ـني)، dig (ـك)، honom (ـه)، henne (ـها)، oss (ـنا)، er (ـكم)، dem (ـهم). وفي الكلام mig وdig بيتنطقوا «مِي، دِي».",
                ),
                "table": [["subject", "object"], ["jag", "mig"], ["du", "dig"], ["han / hon", "honom / henne"], ["vi", "oss"], ["ni", "er"], ["de", "dem"]],
                "exercises": [
                    ("Jag har ont ___ huvudet.", "i", "i"),
                    ("Du ___ gå till läkaren. (should)", "borde", "borde"),
                    ("Kan du hjälpa ___? (me)", "mig", "jag"),
                    ("Jag ser ___. (him)", "honom", "han"),
                ],
            },
        },
    },
    {
        "key": "u11",
        "write_en": "what you did last week at work or school",
        "write_ar": "عملت إيه الأسبوع اللي فات في الشغل أو المدرسة",
        "words": """
job | n | job, work | شغل | die Arbeit | het werk | ett arbete
office | n | office | مكتب | das Büro, Büros | het kantoor, kantoren | ett kontor, kontor
colleague | n | colleague | زميل | der Kollege, Kollegen | de collega, collega's | en kollega, kollegor
boss | n | boss | مدير | der Chef, Chefs | de baas, bazen | en chef, chefer
school | n | school | مدرسة | die Schule, Schulen | de school, scholen | en skola, skolor
teacher | n | teacher | مدرس | der Lehrer, Lehrer | de leraar, leraren | en lärare, lärare
student | n | student | طالب | der Student, Studenten | de student, studenten | en student, studenter
learn | v | to learn | يتعلّم | lernen | leren | lära sig
write | v | to write | يكتب | schreiben | schrijven | skriva
make_do | v | to make, to do | يعمل | machen | maken | göra
yesterday | adv | yesterday | امبارح | gestern | gisteren | i går
why | adv | why | ليه | warum | waarom | varför
""",
        "sentences": """
Yesterday I worked a lot. | امبارح اشتغلت كتير. | Gestern habe ich viel gearbeitet. | Gisteren heb ik veel gewerkt. | I går arbetade jag mycket.
My colleague has written an email. | زميلي كتب إيميل. | Mein Kollege hat eine E-Mail geschrieben. | Mijn collega heeft een e-mail geschreven. | Min kollega har skrivit ett mejl.
Why are you learning Swedish? | بتتعلم سويدي ليه؟ | Warum lernst du Schwedisch? | Waarom leer je Zweeds? | Varför lär du dig svenska?
What did you do at school? | عملت إيه في المدرسة؟ | Was hast du in der Schule gemacht? | Wat heb je op school gedaan? | Vad har du gjort i skolan?
""",
        "grammar": {
            "de": {
                "title": ("Perfect tense with haben", "الماضي التام (Perfekt) مع haben"),
                "text": (
                    "Spoken German talks about the past with haben + past participle at the end: Ich habe viel gearbeitet.\n\nRegular verbs: ge- + stem + -t: machen → gemacht, lernen → gelernt, arbeiten → gearbeitet. Irregular verbs: ge- + stem + -en, often with a vowel change: schreiben → geschrieben, lesen → gelesen.\n\nQuestion words: wer, was, wo, wann, warum, wie.",
                    "الألماني في الكلام بيحكي عن الماضي بـ haben + اسم المفعول في آخر الجملة: Ich habe viel gearbeitet.\n\nالأفعال المنتظمة: ge- + الجذر + ‎-t: machen ← gemacht، lernen ← gelernt، arbeiten ← gearbeitet. والشاذة: ge- + الجذر + ‎-en وغالبًا الحرف المتحرك بيتغير: schreiben ← geschrieben، lesen ← gelesen.\n\nأدوات السؤال: wer (مين)، was (إيه)، wo (فين)، wann (إمتى)، warum (ليه)، wie (إزاي).",
                ),
                "exercises": [
                    ("Ich ___ viel gearbeitet.", "habe", "haben"),
                    ("Was hast du ___? (machen)", "gemacht", "machen"),
                    ("Er hat eine E-Mail ___. (schreiben)", "geschrieben", "schreiben"),
                    ("___ lernst du Schwedisch? (why)", "Warum", "warum"),
                ],
            },
            "nl": {
                "title": ("Perfect tense with hebben", "الماضي التام مع hebben"),
                "text": (
                    "The Dutch perfect: hebben + past participle at the end: Ik heb veel gewerkt.\n\nRegular verbs: ge- + stem + -t or -d. Use -t if the stem ends in a sound from 't kofschip (t, k, f, s, ch, p): werken → gewerkt, maken → gemaakt; otherwise -d: leren → geleerd, wonen → gewoond. Irregular: schrijven → geschreven, doen → gedaan.\n\nCompare German: gearbeitet / gewerkt, gemacht / gemaakt.",
                    "الماضي التام في الهولندي: hebben + اسم المفعول في الآخر: Ik heb veel gewerkt.\n\nالأفعال المنتظمة: ge- + الجذر + ‎-t أو ‎-d. استخدم ‎-t لو الجذر بيخلص بحرف من 't kofschip (t, k, f, s, ch, p): werken ← gewerkt، maken ← gemaakt؛ وإلا ‎-d: leren ← geleerd، wonen ← gewoond. والشاذة: schrijven ← geschreven، doen ← gedaan.\n\nقارن بالألماني: gearbeitet / gewerkt، gemacht / gemaakt.",
                ),
                "exercises": [
                    ("Ik ___ veel gewerkt.", "heb", "hebben"),
                    ("Wat heb je ___? (doen)", "gedaan", "doen"),
                    ("Hij heeft een e-mail ___. (schrijven)", "geschreven", "schrijven"),
                    ("Wij hebben Nederlands ___. (leren)", "geleerd", "leren"),
                ],
            },
            "sv": {
                "title": ("Past and perfect: arbetade, har skrivit", "الماضي والتام: arbetade وhar skrivit"),
                "text": (
                    "Swedish has a simple past and a perfect, like English. Past (preteritum): arbeta → arbetade, köpa → köpte, bo → bodde. Strong verbs change vowel: skriva → skrev, gå → gick.\n\nPerfect = har + supine: Jag har arbetat. Hon har skrivit ett mejl. Use it for things with a link to now; use the past with a finished time: I går arbetade jag mycket.\n\nThe verb stays in second place: I går arbetade jag mycket.",
                    "السويدي فيه ماضي بسيط وتام، زي الإنجليزي. الماضي: arbeta ← arbetade، köpa ← köpte، bo ← bodde. والأفعال القوية بيتغير فيها الحرف المتحرك: skriva ← skrev، gå ← gick.\n\nالتام = har + supinum: Jag har arbetat (اشتغلت). Hon har skrivit ett mejl (هي كتبت إيميل). بنستخدمه للحاجة اللي ليها علاقة بدلوقتي، والماضي البسيط مع وقت خلص: I går arbetade jag mycket (امبارح اشتغلت كتير).\n\nالفعل بيفضل في المكان التاني: I går arbetade jag mycket.",
                ),
                "table": [["infinitive", "past", "perfect"], ["arbeta", "arbetade", "har arbetat"], ["köpa", "köpte", "har köpt"], ["skriva", "skrev", "har skrivit"], ["göra", "gjorde", "har gjort"]],
                "exercises": [
                    ("I går ___ jag mycket. (arbeta, past)", "arbetade", "arbeta"),
                    ("Min kollega har ___ ett mejl. (skriva)", "skrivit", "skriva"),
                    ("Vad har du ___ i skolan? (göra)", "gjort", "göra"),
                    ("___ lär du dig svenska? (why)", "Varför", "varför"),
                ],
            },
        },
    },
]
