"""B2: units 1-13 (unit 14 is the review and mock exam).

words:     concept | pos | English | Arabic | German | Dutch | Swedish
sentences: English | Arabic | German | Dutch | Swedish
"""

CAN_DO = [
    {"en": "Understand the main ideas of complex texts, including technical discussions", "ar": "تفهم الأفكار الأساسية في نصوص معقدة، حتى النقاشات المتخصصة"},
    {"en": "Talk fluently and spontaneously with native speakers", "ar": "تتكلم بطلاقة وتلقائية مع أهل اللغة"},
    {"en": "Write clear, detailed texts and argue for and against a view", "ar": "تكتب نصوص واضحة ومفصلة وتناقش الرأي بالمع والضد"},
]


def G(title, text, exercises, table=None):
    g = {"title": title, "text": text, "exercises": exercises}
    if table:
        g["table"] = table
    return g


UNITS = [
    {
        "key": "u01", "write_en": "the career you want in ten years and how you will get there", "write_ar": "الشغل اللي نفسك فيه بعد عشر سنين وإزاي هتوصله",
        "words": """
career | n | career | مسار مهني | die Karriere, Karrieren | de loopbaan, loopbanen | en karriär, karriärer
management | n | management | إدارة | die Geschäftsführung | de directie, directies | en ledning, ledningar
promotion | n | promotion (at work) | ترقية | die Beförderung, Beförderungen | de promotie, promoties | en befordran, befordringar
responsibility_job | n | area of responsibility | مسؤولية | die Verantwortung | de verantwoordelijkheid, verantwoordelijkheden | ett ansvar
negotiate | v | to negotiate | يتفاوض | verhandeln | onderhandelen | förhandla
decision | n | decision | قرار | die Entscheidung, Entscheidungen | de beslissing, beslissingen | ett beslut, beslut
development | n | development | تطوير | die Entwicklung, Entwicklungen | de ontwikkeling, ontwikkelingen | en utveckling, utvecklingar
achieve | v | to achieve | يحقق | erreichen | bereiken | uppnå
staff | n | staff, workforce | الموظفين | die Belegschaft, Belegschaften | het personeel | en personal
self_employed | adj | self-employed | شغال لحسابه | selbstständig | zelfstandig | egenföretagare
""",
        "sentences": """
The decision about my promotion comes next week. | القرار بتاع ترقيتي هيطلع الأسبوع الجاي. | Die Entscheidung über meine Beförderung kommt nächste Woche. | De beslissing over mijn promotie komt volgende week. | Beslutet om min befordran kommer nästa vecka.
The development of the staff is important to us. | تطوير الموظفين مهم بالنسبة لنا. | Die Entwicklung der Belegschaft ist uns wichtig. | De ontwikkeling van het personeel is belangrijk voor ons. | Personalens utveckling är viktig för oss.
She wants to achieve a lot in her career. | هي عايزة تحقق حاجات كتير في مسارها المهني. | Sie möchte in ihrer Karriere viel erreichen. | Ze wil veel bereiken in haar loopbaan. | Hon vill uppnå mycket i sin karriär.
""",
        "grammar": {
            "de": G(("Nominalisation", "تحويل الفعل لاسم"),
                    ("Formal German often turns verbs and adjectives into nouns. Common patterns:\n- verb stem + -ung (feminine): entscheiden → die Entscheidung, entwickeln → die Entwicklung\n- infinitive as a neuter noun: verhandeln → das Verhandeln\n- adjective + -heit/-keit (feminine): frei → die Freiheit, möglich → die Möglichkeit\n\nThe object of the verb becomes a genitive: Man entwickelt die Firma → die Entwicklung der Firma.",
                     "الألماني الرسمي بيحوّل أفعال وصفات كتير لأسماء. أشهر الطرق:\n- جذر الفعل + ‎-ung (مؤنث): entscheiden ← die Entscheidung، entwickeln ← die Entwicklung\n- المصدر كاسم محايد: verhandeln ← das Verhandeln\n- الصفة + ‎-heit/-keit (مؤنث): frei ← die Freiheit، möglich ← die Möglichkeit\n\nمفعول الفعل بيبقى في حالة الإضافة: Man entwickelt die Firma ← die Entwicklung der Firma."),
                    [("entscheiden → die ___", "Entscheidung", "entscheiden"), ("befördern → die ___", "Beförderung", "befördern"),
                     ("möglich → die ___", "Möglichkeit", "möglich"), ("die Entwicklung ___ Firma (genitive)", "der", "die")]),
            "nl": G(("Nominalisation", "تحويل الفعل لاسم"),
                    ("Dutch makes nouns from verbs and adjectives like this:\n- verb stem + -ing (de-word): beslissen → de beslissing, ontwikkelen → de ontwikkeling\n- infinitive as a het-word: het onderhandelen, het lezen\n- adjective + -heid (de-word): vrij → de vrijheid, verantwoordelijk → de verantwoordelijkheid\n\nThe object follows with van: de ontwikkeling van het personeel.",
                     "الهولندي بيعمل أسماء من الأفعال والصفات كده:\n- جذر الفعل + ‎-ing (كلمة de): beslissen ← de beslissing، ontwikkelen ← de ontwikkeling\n- المصدر ككلمة het: het onderhandelen، het lezen\n- الصفة + ‎-heid (كلمة de): vrij ← de vrijheid، verantwoordelijk ← de verantwoordelijkheid\n\nوالمفعول بييجي بعدها بـ van: de ontwikkeling van het personeel."),
                    [("beslissen → de ___", "beslissing", "beslissen"), ("ontwikkelen → de ___", "ontwikkeling", "ontwikkelen"),
                     ("vrij → de ___", "vrijheid", "vrij"), ("___ onderhandelen kost tijd. (article)", "Het", "het")]),
            "sv": {"title": ("Nominalisation", "تحويل الفعل لاسم"),
 "text": ("Formal Swedish likes nouns. Common endings: -ning / -ing (utveckla → utvecklingen, befordra → befordran), -else (känna → känsla, uppleva → upplevelse), -het (ansvarig → ansvarighet), and the bare stem (besluta → beslut).\n\nNouns in -ing/-ning, -het and -else are en words; the bare stem is often ett: ett beslut.\n\nCompare: Vi bestämmer i morgon → Beslutet kommer i morgon.",
          "السويدي الرسمي بيحب الأسماء. النهايات المشهورة: ‎-ning / ‎-ing (utveckla ← utvecklingen، befordra ← befordran)، ‎-else (uppleva ← upplevelse)، ‎-het (ansvarig ← ansvarighet)، والجذر لوحده (besluta ← beslut).\n\nالأسماء بـ ‎-ing و‎-het و‎-else كلمات en، والجذر لوحده غالبًا ett: ett beslut.\n\nقارن: Vi bestämmer i morgon ← Beslutet kommer i morgon (القرار جاي بكرة)."),
 "exercises": [("utveckla → en ___", "utveckling", "utveckla"), ("besluta → ett ___", "beslut", "besluta"),
               ("Hon vill ___ mycket i sin karriär. (achieve)", "uppnå", "uppnå"), ("Personalens ___ är viktig. (utveckla)", "utveckling", "utveckla")]},
        },
    },
    {
        "key": "u02", "write_en": "how globalisation changes the products you buy", "write_ar": "إزاي العولمة بتغيّر المنتجات اللي بتشتريها",
        "words": """
economy | n | economy | اقتصاد | die Wirtschaft | de economie, economieën | en ekonomi, ekonomier
market | n | market (economy) | سوق | der Markt, Märkte | de markt, markten | en marknad, marknader
trade | n | trade | تجارة | der Handel | de handel | en handel
growth | n | growth | نمو | das Wachstum | de groei | en tillväxt
export | v | to export | يصدّر | exportieren | exporteren | exportera
import_v | v | to import | يستورد | importieren | importeren | importera
competition | n | competition | منافسة | die Konkurrenz | de concurrentie | en konkurrens
consumer | n | consumer | مستهلك | der Verbraucher, Verbraucher | de consument, consumenten | en konsument, konsumenter
rise | v | to rise | يزيد | steigen | stijgen | stiga
crisis | n | crisis | أزمة | die Krise, Krisen | de crisis, crises | en kris, kriser
""",
        "sentences": """
The rising prices worry the consumers. | الأسعار اللي بتزيد مقلقة المستهلكين. | Die steigenden Preise beunruhigen die Verbraucher. | De stijgende prijzen maken de consumenten ongerust. | De stigande priserna oroar konsumenterna.
The economy grew after the crisis. | الاقتصاد نما بعد الأزمة. | Die Wirtschaft ist nach der Krise gewachsen. | De economie is na de crisis gegroeid. | Ekonomin växte efter krisen.
Germany exports many cars. | ألمانيا بتصدّر عربيات كتير. | Deutschland exportiert viele Autos. | Duitsland exporteert veel auto's. | Tyskland exporterar många bilar.
""",
        "grammar": {
            "de": G(("Extended participle attributes", "الصفة الممتدة بالـ Partizip"),
                    ("Written German packs a whole relative clause before the noun, using a participle as an adjective:\n- Partizip I (active, ongoing): die steigenden Preise = die Preise, die steigen\n- Partizip II (passive or completed): das im Ausland produzierte Auto = das Auto, das im Ausland produziert wurde\n\nEverything between the article and the noun belongs to the attribute: die seit Jahren stark wachsende Wirtschaft. The participle takes normal adjective endings.",
                     "الألماني المكتوب بيحط جملة موصولة كاملة قبل الاسم، وبيستخدم الـ Partizip كصفة:\n- Partizip I (فاعل، مستمر): die steigenden Preise = die Preise, die steigen\n- Partizip II (مبني للمجهول أو خلص): das im Ausland produzierte Auto = das Auto, das im Ausland produziert wurde\n\nكل اللي بين أداة التعريف والاسم تبع الصفة: die seit Jahren stark wachsende Wirtschaft. والـ Partizip بياخد نهايات الصفة العادية."),
                    [("die ___ Preise (steigen, Partizip I)", "steigenden", "steigen"), ("das im Ausland ___ Auto (produzieren, Partizip II)", "produzierte", "produzieren"),
                     ("die stark ___ Wirtschaft (wachsen, Partizip I)", "wachsende", "wachsen"), ("die ___ Waren (importieren, Partizip II)", "importierten", "importieren")]),
            "nl": G(("Participles as adjectives", "اسم الفاعل والمفعول كصفة"),
                    ("Dutch also uses participles before a noun, with the normal -e ending:\n- present participle (infinitive + -d): stijgen → de stijgende prijzen\n- past participle: de in China geproduceerde telefoon (= die in China is geproduceerd)\n\nThese structures are common in newspapers. In speech a relative clause is more usual: de prijzen die stijgen.",
                     "الهولندي برضه بيستخدم الـ participle قبل الاسم بالنهاية العادية ‎-e:\n- اسم الفاعل (المصدر + ‎-d): stijgen ← de stijgende prijzen\n- اسم المفعول: de in China geproduceerde telefoon (= die in China is geproduceerd)\n\nالتركيب ده منتشر في الجرايد. وفي الكلام الجملة الموصولة أشهر: de prijzen die stijgen."),
                    [("de ___ prijzen (stijgen)", "stijgende", "stijgen"), ("de in China ___ telefoon (produceren)", "geproduceerde", "produceren"),
                     ("de ___ economie (groeien, present)", "groeiende", "groeien"), ("het ___ product (importeren, past)", "geïmporteerde", "importeren")]),
            "sv": {"title": ("Participles before nouns", "اسم الفاعل والمفعول قبل الاسم"),
 "text": ("Participles can stand before a noun like adjectives: de stigande priserna (the rising prices), ett väl beskrivet problem.\n\nLong German-style chains are rare in Swedish; a som-clause is more natural: priserna som stiger, problemet som har beskrivits väl.\n\nPresent participles (-ande/-ende) never change; past participles agree: en ökad risk, ett ökat intresse, ökade priser.",
          "اسم الفاعل والمفعول ممكن ييجوا قبل الاسم زي الصفة: de stigande priserna (الأسعار اللي بتزيد)، ett väl beskrivet problem.\n\nالسلاسل الطويلة زي الألماني نادرة في السويدي؛ جملة som أطبع: priserna som stiger.\n\nاسم الفاعل (‎-ande/‎-ende) مش بيتغير؛ واسم المفعول بيتغير: en ökad risk، ett ökat intresse، ökade priser."),
 "exercises": [("De ___ priserna oroar konsumenterna. (stiga)", "stigande", "stiga"), ("Ekonomin ___ efter krisen. (växa, past)", "växte", "växa"),
               ("ett ___ intresse (ökad)", "ökat", "ökad"), ("Tyskland ___ många bilar. (export)", "exporterar", "exportera")]},
        },
    },
    {
        "key": "u03", "write_en": "a scientific discovery that changed everyday life", "write_ar": "اكتشاف علمي غيّر الحياة اليومية",
        "words": """
experiment | n | experiment | تجربة علمية | das Experiment, Experimente | het experiment, experimenten | ett experiment, experiment
theory | n | theory | نظرية | die Theorie, Theorien | de theorie, theorieën | en teori, teorier
result | n | result | نتيجة | das Ergebnis, Ergebnisse | het resultaat, resultaten | ett resultat, resultat
research_n | n | research | بحث علمي | die Forschung, Forschungen | het onderzoek, onderzoeken | en forskning, forskningar
researcher | n | researcher | باحث | der Forscher, Forscher | de onderzoeker, onderzoekers | en forskare, forskare
prove | v | to prove | يثبت | beweisen | bewijzen | bevisa
measure | v | to measure | يقيس | messen | meten | mäta
discovery | n | discovery | اكتشاف | die Entdeckung, Entdeckungen | de ontdekking, ontdekkingen | en upptäckt, upptäckter
explainable | adj | explainable | ممكن يتشرح | erklärbar | verklaarbaar | förklarlig
laboratory | n | laboratory | معمل | das Labor, Labore | het laboratorium, laboratoria | ett laboratorium, laboratorier
""",
        "sentences": """
The result can easily be measured. | النتيجة ممكن تتقاس بسهولة. | Das Ergebnis lässt sich leicht messen. | Het resultaat is makkelijk te meten. | Resultatet går lätt att mäta.
The theory has not been proven yet. | النظرية لسه ما اتثبتتش. | Die Theorie ist noch nicht bewiesen. | De theorie is nog niet bewezen. | Teorin har ännu inte bevisats.
The researcher works in a laboratory. | الباحث بيشتغل في معمل. | Der Forscher arbeitet in einem Labor. | De onderzoeker werkt in een laboratorium. | Forskaren arbetar i ett laboratorium.
""",
        "grammar": {
            "de": G(("Alternatives to the passive", "بدائل المبني للمجهول"),
                    ("Instead of kann ... werden, German often says:\n- sich lassen + infinitive: Das Ergebnis lässt sich messen. (= kann gemessen werden)\n- adjective in -bar: Das ist messbar / erklärbar.\n- sein + zu + infinitive (can or must): Das Problem ist leicht zu lösen. Die Regeln sind zu beachten.\n- man: Man misst das Ergebnis.",
                     "بدل kann ... werden، الألماني كتير بيقول:\n- sich lassen + مصدر: Das Ergebnis lässt sich messen. (= kann gemessen werden)\n- صفة بـ ‎-bar: Das ist messbar / erklärbar.\n- sein + zu + مصدر (ممكن أو لازم): Das Problem ist leicht zu lösen. Die Regeln sind zu beachten.\n- man: Man misst das Ergebnis."),
                    [("Das Ergebnis ___ sich leicht messen.", "lässt", "lassen"), ("Das ist leicht ___. (erklären → -bar)", "erklärbar", "erklären"),
                     ("Das Problem ist leicht ___ lösen.", "zu", "zu"), ("Das Ergebnis ist mess___. (-bar)", "bar", "-bar")]),
            "nl": G(("Alternatives to the passive", "بدائل المبني للمجهول"),
                    ("Dutch alternatives to kan ... worden:\n- adjective in -baar: meetbaar, verklaarbaar, bereikbaar\n- zijn + te + infinitive: Het resultaat is makkelijk te meten. Dat is niet te geloven.\n- men or je: Men meet het resultaat. Je kunt het meten.\n- laten + infinitive with zich is rare in Dutch: use te + infinitive instead.",
                     "بدائل الهولندي لـ kan ... worden:\n- صفة بـ ‎-baar: meetbaar، verklaarbaar، bereikbaar\n- zijn + te + مصدر: Het resultaat is makkelijk te meten. Dat is niet te geloven.\n- men أو je: Men meet het resultaat. Je kunt het meten.\n- laten + مصدر مع zich نادر في الهولندي: استخدم te + مصدر بداله."),
                    [("Het resultaat is makkelijk ___ meten.", "te", "te"), ("verklaren → ___ (-baar)", "verklaarbaar", "verklaren"),
                     ("Dat is niet te ___. (geloven)", "geloven", "geloven"), ("___ meet het resultaat. (formal 'one')", "Men", "men")]),
            "sv": {"title": ("Alternatives to the passive", "بدائل المبني للمجهول"),
 "text": ("Besides the -s passive, Swedish often uses:\n\nman + active verb: Man mäter resultatet (one measures).\n\ngå att + infinitive = can be done: Resultatet går lätt att mäta.\n\nvara + participle for a state: Teorin är inte bevisad. The perfect -s passive: Teorin har inte bevisats.",
          "غير المجهول بـ ‎-s، السويدي غالبًا بيستخدم:\n\nman + فعل عادي: Man mäter resultatet (الواحد بيقيس النتيجة).\n\ngå att + مصدر = ينفع يتعمل: Resultatet går lätt att mäta (النتيجة سهل تتقاس).\n\nvara + اسم المفعول للحالة: Teorin är inte bevisad. والتام المجهول بـ ‎-s: Teorin har inte bevisats."),
 "exercises": [("Resultatet går lätt ___ mäta.", "att", "gå att"), ("___ mäter resultatet varje dag. (one)", "Man", "man"),
               ("Teorin har inte ___. (bevisa, perfect passive)", "bevisats", "bevisa"), ("Forskaren arbetar i ett ___.", "laboratorium", "laboratorium")]},
        },
    },
    {
        "key": "u04", "write_en": "how you check if a news story is true", "write_ar": "إزاي بتتأكد إن الخبر صح",
        "words": """
source | n | source | مصدر | die Quelle, Quellen | de bron, bronnen | en källa, källor
claim | v | to claim | يدّعي | behaupten | beweren | påstå
report_v | v | to report | يبلّغ عن | berichten | berichten | rapportera om
fake | adj | fake | مزيف | gefälscht | nep | falsk
headline | n | headline | عنوان رئيسي | die Schlagzeile, Schlagzeilen | de kop, koppen | en rubrik, rubriker
journalist | n | journalist | صحفي | der Journalist, Journalisten | de journalist, journalisten | en journalist, journalister
reliable | adj | reliable | موثوق | zuverlässig | betrouwbaar | pålitlig
influence | n | influence | تأثير | der Einfluss, Einflüsse | de invloed, invloeden | ett inflytande, inflytanden
spread | v | to spread | ينتشر / ينشر | verbreiten | verspreiden | sprida
statement | n | statement | تصريح | die Aussage, Aussagen | de uitspraak, uitspraken | ett uttalande, uttalanden
""",
        "sentences": """
The minister claims that the source is reliable. | الوزير بيدّعي إن المصدر موثوق. | Der Minister behauptet, die Quelle sei zuverlässig. | De minister beweert dat de bron betrouwbaar is. | Ministern påstår att källan är pålitlig.
The journalist said he had no time. | الصحفي قال إنه ماكانش عنده وقت. | Der Journalist sagte, er habe keine Zeit gehabt. | De journalist zei dat hij geen tijd had gehad. | Journalisten sa att han inte hade haft tid.
Fake news spreads quickly. | الأخبار المزيفة بتنتشر بسرعة. | Gefälschte Nachrichten verbreiten sich schnell. | Nepnieuws verspreidt zich snel. | Falska nyheter sprids snabbt.
""",
        "grammar": {
            "de": G(("Indirect speech: Konjunktiv I", "الكلام المنقول: Konjunktiv I"),
                    ("News reports use Konjunktiv I to show that a statement is someone else's. Form: infinitive stem + -e, -est, -e, -en, -et, -en. In practice the 3rd person singular matters most: er habe, sie komme, er wisse, er könne. sein is irregular: ich sei, er sei, sie seien.\n\nPast: habe/sei + participle: Er sagte, er habe keine Zeit gehabt.\n\nWhen Konjunktiv I looks like the indicative (wir haben), use Konjunktiv II: Sie sagten, sie hätten keine Zeit.",
                     "الأخبار بتستخدم Konjunktiv I عشان توضّح إن الكلام ده كلام حد تاني. التكوين: جذر المصدر + ‎-e, -est, -e, -en, -et, -en. وعمليًا الغايب المفرد هو الأهم: er habe، sie komme، er wisse، er könne. وsein شاذ: ich sei، er sei، sie seien.\n\nالماضي: habe/sei + Partizip: Er sagte, er habe keine Zeit gehabt.\n\nولو الـ Konjunktiv I شبه الـ Indikativ (wir haben)، استخدم Konjunktiv II: Sie sagten, sie hätten keine Zeit."),
                    [("Er behauptet, die Quelle ___ zuverlässig. (sein)", "sei", "sein"), ("Sie sagt, sie ___ keine Zeit. (haben)", "habe", "haben"),
                     ("Er meint, er ___ morgen. (kommen)", "komme", "kommen"), ("Sie sagten, sie ___ keine Zeit. (haben, KII)", "hätten", "haben")],
                    [["", "sein", "haben", "können"], ["ich", "sei", "habe", "könne"], ["er/sie", "sei", "habe", "könne"], ["sie/Sie", "seien", "hätten", "könnten"]]),
            "nl": G(("Indirect speech", "الكلام المنقول"),
                    ("Dutch has no special verb form for indirect speech. Use dat + subordinate clause and shift the tense back after a past verb:\n- 'Ik heb geen tijd.' → Hij zei dat hij geen tijd had.\n- 'Ik heb het gedaan.' → Ze zei dat ze het had gedaan.\n- 'Ik kom morgen.' → Hij zei dat hij de volgende dag zou komen.\n\nQuestions use of or a question word: Ze vroeg of ik kwam. Ze vroeg waar ik woonde.",
                     "الهولندي مالوش صيغة فعل خاصة بالكلام المنقول. استخدم dat + جملة فرعية وارجع بالزمن لورا بعد فعل ماضي:\n- 'Ik heb geen tijd.' ← Hij zei dat hij geen tijd had.\n- 'Ik heb het gedaan.' ← Ze zei dat ze het had gedaan.\n- 'Ik kom morgen.' ← Hij zei dat hij de volgende dag zou komen.\n\nالأسئلة بتستخدم of أو أداة سؤال: Ze vroeg of ik kwam. Ze vroeg waar ik woonde."),
                    [("'Ik heb geen tijd.' → Hij zei dat hij geen tijd ___.", "had", "hebben"), ("'Ik kom morgen.' → Hij zei dat hij de volgende dag ___ komen.", "zou", "zullen"),
                     ("Ze vroeg ___ ik kwam. (whether)", "of", "of"), ("De minister beweert ___ de bron betrouwbaar is.", "dat", "dat")]),
            "sv": {"title": ("Reported speech and tense", "الكلام المنقول والأزمنة"),
 "text": ("Swedish has no special subjunctive for reported speech. You use att and usually shift the tense back after a past verb: Han sa: \"Jag har inte tid.\" → Han sa att han inte hade tid.\n\ninte moves before the verb in the att-clause.\n\nenligt (according to) and ska ha (is said to have) show distance: Enligt ministern är källan pålitlig. Han ska ha sagt det.",
          "السويدي مفيهوش صيغة خاصة للكلام المنقول. بنستخدم att وغالبًا بنرجّع الزمن لورا بعد فعل ماضي: Han sa: \"Jag har inte tid.\" ← Han sa att han inte hade tid.\n\ninte بتيجي قبل الفعل في جملة att.\n\nenligt (حسب) وska ha (بيقولوا إنه) بيبينوا إن ده مش كلامك: Enligt ministern är källan pålitlig. Han ska ha sagt det."),
 "exercises": [("Han sa att han inte ___ haft tid.", "hade", "ha"), ("___ ministern är källan pålitlig. (according to)", "Enligt", "enligt"),
               ("Falska nyheter ___ snabbt. (sprida, passive)", "sprids", "sprida"), ("Han sa att han ___ hade tid. (not)", "inte", "inte")]},
        },
    },
    {
        "key": "u05", "write_en": "a tradition from your country that you would keep or change", "write_ar": "عادة من بلدك تحب تحافظ عليها أو تغيّرها",
        "words": """
value | n | value (moral) | قيمة | der Wert, Werte | de waarde, waarden | ett värde, värden
equality | n | equality | مساواة | die Gleichberechtigung | de gelijkheid | en jämställdhet
tradition | n | tradition | تقليد | die Tradition, Traditionen | de traditie, tradities | en tradition, traditioner
respect_n | n | respect | احترام | der Respekt | het respect | en respekt
prejudice | n | prejudice | حكم مسبق | das Vorurteil, Vorurteile | het vooroordeel, vooroordelen | en fördom, fördomar
tolerant | adj | tolerant | متسامح | tolerant | tolerant | tolerant
religion | n | religion | دين | die Religion, Religionen | de religie, religies | en religion, religioner
society | n | society | مجتمع | die Gesellschaft, Gesellschaften | de samenleving, samenlevingen | ett samhälle, samhällen
justice | n | justice | عدالة | die Gerechtigkeit | de rechtvaardigheid | en rättvisa
generation | n | generation | جيل | die Generation, Generationen | de generatie, generaties | en generation, generationer
""",
        "sentences": """
Every society has its own values. | كل مجتمع ليه قيمه الخاصة. | Jede Gesellschaft hat ihre eigenen Werte. | Elke samenleving heeft haar eigen waarden. | Varje samhälle har sina egna värden.
Just look, that is an old tradition! | بص بقى، دي عادة قديمة! | Schau mal, das ist doch eine alte Tradition! | Kijk maar, dat is toch een oude traditie! | Titta, det är ju en gammal tradition!
The young generation is more tolerant. | الجيل الصغير أكتر تسامح. | Die junge Generation ist toleranter. | De jonge generatie is toleranter. | Den unga generationen är mer tolerant.
""",
        "grammar": {
            "de": G(("Modal particles: doch, mal, ja, eben", "كلمات النبرة: doch، mal، ja، eben"),
                    ("Modal particles add tone, not content. They are unstressed and come after the verb and pronouns:\n- ja: something we both know: Das ist ja interessant.\n- doch: contradiction or a gentle push: Komm doch mit! Das ist doch klar.\n- mal: makes a request casual: Schau mal! Kannst du mal helfen?\n- eben/halt: that's just how it is: Das ist eben so.",
                     "كلمات النبرة بتضيف إحساس مش معنى. بتيجي من غير ضغط بعد الفعل والضماير:\n- ja: حاجة إحنا الاتنين عارفينها: Das ist ja interessant.\n- doch: اعتراض أو دفعة لطيفة: Komm doch mit! Das ist doch klar.\n- mal: بتخلي الطلب خفيف: Schau mal! Kannst du mal helfen?\n- eben/halt: هو كده بقى: Das ist eben so."),
                    [("Komm ___ mit! (gentle push)", "doch", "doch"), ("Kannst du ___ helfen? (casual request)", "mal", "mal"),
                     ("Das ist ___ so. (that's how it is)", "eben", "eben"), ("Du weißt ___, dass ich keine Zeit habe. (shared knowledge)", "ja", "ja")]),
            "nl": G(("Modal particles: maar, even, toch, wel", "كلمات النبرة: maar، even، toch، wel"),
                    ("Dutch modal particles soften or colour a sentence:\n- even: makes a request short and polite: Kun je even helpen?\n- maar: encourages: Kom maar binnen. Kijk maar.\n- toch: you agree, don't you? / contradiction: Dat is toch duidelijk?\n- wel: yes, actually (against doubt): Hij komt wel. Dat is wel mooi.\nThey are often combined: Kom maar even zitten.",
                     "كلمات النبرة في الهولندي بتلطّف الجملة أو تلوّنها:\n- even: بتخلي الطلب قصير ومؤدب: Kun je even helpen?\n- maar: تشجيع: Kom maar binnen. Kijk maar.\n- toch: مش كده؟ / اعتراض: Dat is toch duidelijk?\n- wel: لأ، ده فعلًا (ضد الشك): Hij komt wel. Dat is wel mooi.\nوكتير بتتجمع: Kom maar even zitten."),
                    [("Kun je ___ helpen? (short, polite)", "even", "even"), ("Kom ___ binnen! (encouraging)", "maar", "maar"),
                     ("Dat is ___ duidelijk? (isn't it)", "toch", "toch"), ("Hij komt ___. (yes, he will)", "wel", "wel")]),
            "sv": {"title": ("Modal particles: ju, väl, nog, då", "كلمات النغمة: ju وväl وnog وdå"),
 "text": ("Small words change the tone of a sentence:\n\nju = as you know: Det är ju en gammal tradition!\nväl = I suppose, surely: Du kommer väl?\nnog = probably: Det är nog sant.\ndå = then, in that case, or for impatience: Kom då!\n\nThey come right after the verb (or after the subject pronoun).",
          "كلمات صغيرة بتغيّر نغمة الجملة:\n\nju = زي ما إنت عارف: Det är ju en gammal tradition! (دي عادة قديمة أصلًا!)\nväl = أكيد، أظن: Du kommer väl? (إنت جاي أكيد، صح؟)\nnog = غالبًا: Det är nog sant.\ndå = طب خلاص، أو استعجال: Kom då! (يلا تعالى!)\n\nبتيجي على طول بعد الفعل (أو بعد الضمير)."),
 "exercises": [("Det är ___ en gammal tradition! (as you know)", "ju", "ju"), ("Du kommer ___? (surely)", "väl", "väl"),
               ("Det är ___ sant. (probably)", "nog", "nog"), ("Varje samhälle har ___ egna värden.", "sina", "sin")]},
        },
    },
    {
        "key": "u06", "write_en": "what our cities will look like in 2050", "write_ar": "مدننا هتبقى شكلها إيه سنة ٢٠٥٠",
        "words": """
energy | n | energy | طاقة | die Energie, Energien | de energie | en energi
sustainable | adj | sustainable | مستدام | nachhaltig | duurzaam | hållbar
climate_change | n | climate change | تغير المناخ | der Klimawandel | de klimaverandering | en klimatförändring, klimatförändringar
solar_energy | n | solar energy | طاقة شمسية | die Solarenergie | de zonne-energie | en solenergi
emissions | n | emissions | انبعاثات | die Emission, Emissionen | de uitstoot | ett utsläpp, utsläpp
reduce | v | to reduce | يقلل | verringern | verminderen | minska
consumption | n | consumption | استهلاك | der Verbrauch | het verbruik | en förbrukning
resources | n | resources | موارد | die Ressource, Ressourcen | de grondstof, grondstoffen | en resurs, resurser
predict | v | to predict | يتوقع | vorhersagen | voorspellen | förutsäga
by_then | adv | by then | ساعتها | bis dahin | tegen die tijd | till dess
""",
        "sentences": """
By then we will have reduced our consumption. | ساعتها هنكون قللنا استهلاكنا. | Bis dahin werden wir unseren Verbrauch verringert haben. | Tegen die tijd zullen we ons verbruik verminderd hebben. | Till dess kommer vi att ha minskat vår förbrukning.
Solar energy is sustainable. | الطاقة الشمسية مستدامة. | Solarenergie ist nachhaltig. | Zonne-energie is duurzaam. | Solenergi är hållbar.
Nobody can predict the future exactly. | محدش يقدر يتوقع المستقبل بالظبط. | Niemand kann die Zukunft genau vorhersagen. | Niemand kan de toekomst precies voorspellen. | Ingen kan förutsäga framtiden exakt.
""",
        "grammar": {
            "de": G(("Future II and assumptions", "المستقبل التام والتخمين"),
                    ("Future II = werden + past participle + haben/sein. It says something will be finished by a point in the future: Bis 2050 werden wir den Verbrauch verringert haben.\n\nIt also expresses an assumption about the past: Er wird den Zug verpasst haben. (= He has probably missed the train.) Future I does the same for the present: Sie wird zu Hause sein. (= She is probably at home.)",
                     "المستقبل التام = werden + Partizip II + haben/sein. بيقول إن حاجة هتكون خلصت قبل وقت في المستقبل: Bis 2050 werden wir den Verbrauch verringert haben.\n\nوبيعبّر كمان عن تخمين عن الماضي: Er wird den Zug verpasst haben. (= غالبًا فاته القطر.) والمستقبل العادي بيعمل نفس الحاجة للحاضر: Sie wird zu Hause sein. (= غالبًا هي في البيت.)"),
                    [("Bis 2050 ___ wir den Verbrauch verringert haben.", "werden", "werden"), ("Er wird den Zug verpasst ___.", "haben", "haben"),
                     ("Sie wird schon nach Hause gegangen ___.", "sein", "sein"), ("Er ___ krank sein. (probably, present)", "wird", "werden")]),
            "nl": G(("Future perfect and assumptions", "المستقبل التام والتخمين"),
                    ("Future perfect = zullen + past participle + hebben/zijn: Tegen 2050 zullen we ons verbruik verminderd hebben.\n\nzullen also expresses a guess: Hij zal de trein wel gemist hebben. (= He probably missed the train.) Ze zal wel thuis zijn. The particle wel makes the guess clearer.",
                     "المستقبل التام = zullen + اسم مفعول + hebben/zijn: Tegen 2050 zullen we ons verbruik verminderd hebben.\n\nوzullen بيعبّر برضه عن تخمين: Hij zal de trein wel gemist hebben. (= غالبًا فاته القطر.) Ze zal wel thuis zijn. وكلمة wel بتوضّح إنه تخمين."),
                    [("Tegen 2050 ___ we ons verbruik verminderd hebben.", "zullen", "zullen"), ("Hij zal de trein wel gemist ___.", "hebben", "hebben"),
                     ("Ze zal ___ thuis zijn. (probably)", "wel", "wel"), ("Ze zullen al vertrokken ___.", "zijn", "zijn")]),
            "sv": {"title": ("Future perfect and assumptions", "المستقبل التام والتوقعات"),
 "text": ("Future perfect = kommer att ha + supine: Till dess kommer vi att ha minskat vår förbrukning.\n\nska ha + supine can also show something planned to be finished: Vi ska ha minskat utsläppen till 2030.\n\nGuesses about now use nog, säkert, förmodligen: Han är nog hemma.",
          "المستقبل التام = kommer att ha + supinum: Till dess kommer vi att ha minskat vår förbrukning (لحد ساعتها هنكون قللنا استهلاكنا).\n\nska ha + supinum ممكن تبين حاجة متخطط تخلص: Vi ska ha minskat utsläppen till 2030.\n\nالتخمين عن دلوقتي بـ nog وsäkert وförmodligen: Han är nog hemma."),
 "exercises": [("Till dess kommer vi att ___ minskat vår förbrukning.", "ha", "ha"), ("Solenergi är ___. (sustainable)", "hållbar", "hållbar"),
               ("Ingen kan ___ framtiden. (predict)", "förutsäga", "förutsäga"), ("Vi kommer att ha ___ utsläppen. (minska)", "minskat", "minska")]},
        },
    },
    {
        "key": "u07", "write_en": "how you deal with stress", "write_ar": "إزاي بتتعامل مع الضغط",
        "words": """
stress | n | stress | ضغط عصبي | der Stress | de stress | stress
mind | n | mind | عقل | der Verstand | het verstand | ett förstånd
behaviour | n | behaviour | سلوك | das Verhalten | het gedrag | ett beteende, beteenden
anxiety | n | anxiety | قلق | die Angst, Ängste | de angst, angsten | en ångest
self_confidence | n | self-confidence | ثقة بالنفس | das Selbstvertrauen | het zelfvertrouwen | ett självförtroende
depressed | adj | depressed | مكتئب | deprimiert | depressief | deprimerad
cope | v | to cope (with) | يتعامل مع | bewältigen | omgaan met | hantera
relax | v | to relax | يسترخي | sich entspannen | ontspannen | koppla av
therapy | n | therapy | علاج نفسي | die Therapie, Therapien | de therapie, therapieën | en terapi, terapier
burnout | n | burnout | احتراق نفسي | das Burn-out | de burn-out | en utbrändhet
""",
        "sentences": """
He must be very stressed. | أكيد عنده ضغط جامد. | Er muss sehr gestresst sein. | Hij moet erg gestrest zijn. | Han måste vara mycket stressad.
Therapy can help with anxiety. | العلاج النفسي ممكن يساعد في القلق. | Eine Therapie kann bei Angst helfen. | Therapie kan helpen bij angst. | Terapi kan hjälpa mot ångest.
She is said to have a lot of self-confidence. | بيقولوا عندها ثقة بالنفس كبيرة. | Sie soll viel Selbstvertrauen haben. | Ze schijnt veel zelfvertrouwen te hebben. | Hon lär ha mycket självförtroende.
""",
        "grammar": {
            "de": G(("Subjective use of modal verbs", "الاستخدام التقديري لأفعال الوجه"),
                    ("Modal verbs can show how sure the speaker is:\n- muss: almost certain: Er muss gestresst sein.\n- dürfte: probable: Das dürfte stimmen.\n- kann/könnte: possible: Sie könnte krank sein.\n- soll: people say: Sie soll sehr reich sein.\n- will: he claims: Er will alles allein geschafft haben.\n\nFor the past: modal + participle + haben/sein: Er muss den Bus verpasst haben.",
                     "أفعال الوجه ممكن توضّح المتكلم متأكد قد إيه:\n- muss: متأكد تقريبًا: Er muss gestresst sein.\n- dürfte: غالبًا: Das dürfte stimmen.\n- kann/könnte: ممكن: Sie könnte krank sein.\n- soll: الناس بتقول: Sie soll sehr reich sein.\n- will: هو بيدّعي: Er will alles allein geschafft haben.\n\nللماضي: فعل الوجه + Partizip + haben/sein: Er muss den Bus verpasst haben."),
                    [("Er ___ sehr gestresst sein. (almost certain)", "muss", "müssen"), ("Sie ___ viel Selbstvertrauen haben. (people say)", "soll", "sollen"),
                     ("Das ___ stimmen. (probable)", "dürfte", "dürfen"), ("Er muss den Bus verpasst ___.", "haben", "haben")]),
            "nl": G(("Modal verbs for probability", "أفعال الوجه للاحتمال"),
                    ("Dutch modals can also show how sure you are:\n- moet: almost certain: Hij moet erg gestrest zijn.\n- zal wel: probable: Dat zal wel kloppen.\n- kan/zou kunnen: possible: Ze zou ziek kunnen zijn.\n- zou: reportedly: Ze zou erg rijk zijn.\n- schijnen te: it seems: Ze schijnt veel zelfvertrouwen te hebben.",
                     "أفعال الوجه في الهولندي برضه بتوضّح إنت متأكد قد إيه:\n- moet: متأكد تقريبًا: Hij moet erg gestrest zijn.\n- zal wel: غالبًا: Dat zal wel kloppen.\n- kan/zou kunnen: ممكن: Ze zou ziek kunnen zijn.\n- zou: بيقولوا: Ze zou erg rijk zijn.\n- schijnen te: باين إن: Ze schijnt veel zelfvertrouwen te hebben."),
                    [("Hij ___ erg gestrest zijn. (almost certain)", "moet", "moeten"), ("Ze ___ veel zelfvertrouwen te hebben. (it seems)", "schijnt", "schijnen"),
                     ("Ze ___ erg rijk zijn. (reportedly)", "zou", "zullen"), ("Dat zal ___ kloppen. (probably)", "wel", "wel")]),
            "sv": {"title": ("Modal verbs for probability", "الأفعال المساعدة للاحتمال"),
 "text": ("Modals can show how sure the speaker is:\n\nmåste = must be (almost sure): Han måste vara mycket stressad.\nlär = is said to: Hon lär ha mycket självförtroende.\nkan = may: Det kan stämma.\nborde = should be (expected): De borde vara framme nu.",
          "الأفعال المساعدة بتبين المتكلم متأكد قد إيه:\n\nmåste = أكيد (متأكد تقريبًا): Han måste vara mycket stressad (أكيد متوتر جدًا).\nlär = بيقولوا إن: Hon lär ha mycket självförtroende (بيقولوا إن عندها ثقة كبيرة في نفسها).\nkan = ممكن: Det kan stämma.\nborde = المفروض (متوقع): De borde vara framme nu (المفروض يكونوا وصلوا)."),
 "exercises": [("Han ___ vara mycket stressad. (must be)", "måste", "måste"), ("Hon ___ ha mycket självförtroende. (is said to)", "lär", "lär"),
               ("Terapi kan hjälpa ___ ångest.", "mot", "mot"), ("De ___ vara framme nu. (should be)", "borde", "borde")]},
        },
    },
    {
        "key": "u08", "write_en": "a historical event from the point of view of someone who lived it", "write_ar": "حدث تاريخي من وجهة نظر حد عاشه",
        "words": """
history | n | history | تاريخ | die Geschichte | de geschiedenis | en historia
century | n | century | قرن | das Jahrhundert, Jahrhunderte | de eeuw, eeuwen | ett århundrade, århundraden
war | n | war | حرب | der Krieg, Kriege | de oorlog, oorlogen | ett krig, krig
peace | n | peace | سلام | der Frieden | de vrede | en fred
empire | n | empire | إمبراطورية | das Reich, Reiche | het rijk, rijken | ett rike, riken
king | n | king | ملك | der König, Könige | de koning, koningen | en kung, kungar
revolution | n | revolution | ثورة | die Revolution, Revolutionen | de revolutie, revoluties | en revolution, revolutioner
conquer | v | to conquer | يحتل / يفتح | erobern | veroveren | erövra
flee | v | to flee | يهرب | fliehen | vluchten | fly
border | n | border | حدود | die Grenze, Grenzen | de grens, grenzen | en gräns, gränser
""",
        "sentences": """
In the last century there was a long war. | في القرن اللي فات كان فيه حرب طويلة. | Im letzten Jahrhundert gab es einen langen Krieg. | In de vorige eeuw was er een lange oorlog. | Under förra århundradet var det ett långt krig.
Many people fled across the border. | ناس كتير هربوا عبر الحدود. | Viele Menschen flohen über die Grenze. | Veel mensen vluchtten over de grens. | Många människor flydde över gränsen.
After the revolution the king was gone. | بعد الثورة الملك كان مشي. | Nach der Revolution war der König weg. | Na de revolutie was de koning weg. | Efter revolutionen var kungen borta.
""",
        "grammar": {
            "de": G(("Präteritum in narrative texts", "الـ Präteritum في الحكي"),
                    ("Written stories and history texts use the Präteritum throughout, not the Perfekt. Many irregular verbs: geben → gab, fliehen → floh, ziehen → zog, sterben → starb, beginnen → begann, finden → fand.\n\nEvents before the story time use the Plusquamperfekt: hatte/war + participle: Nachdem der Krieg begonnen hatte, flohen viele.",
                     "الحكايات المكتوبة ونصوص التاريخ بتستخدم الـ Präteritum طول الوقت مش الـ Perfekt. أفعال شاذة كتير: geben ← gab، fliehen ← floh، ziehen ← zog، sterben ← starb، beginnen ← begann، finden ← fand.\n\nوالأحداث اللي قبل وقت الحكاية بتاخد Plusquamperfekt: hatte/war + Partizip: Nachdem der Krieg begonnen hatte, flohen viele."),
                    [("Viele Menschen ___ über die Grenze. (fliehen)", "flohen", "fliehen"), ("Im letzten Jahrhundert ___ es einen Krieg. (geben)", "gab", "geben"),
                     ("Der König ___ im Jahr 1888. (sterben)", "starb", "sterben"), ("Nachdem der Krieg begonnen ___, flohen viele.", "hatte", "haben")]),
            "nl": G(("Past tenses in narrative texts", "أزمنة الماضي في الحكي"),
                    ("Dutch stories mostly use the imperfectum for the sequence of events, and the perfectum for a summary or a link to now. Irregular verbs: geven → gaf, vluchten → vluchtte (regular), sterven → stierf, beginnen → begon, vinden → vond.\n\nEarlier events: plusquamperfectum: had/was + participle: Nadat de oorlog was begonnen, vluchtten velen.",
                     "الحكايات الهولندية غالبًا بتستخدم الـ imperfectum لتسلسل الأحداث، والـ perfectum للملخص أو للربط بالحاضر. أفعال شاذة: geven ← gaf، vluchten ← vluchtte (منتظم)، sterven ← stierf، beginnen ← begon، vinden ← vond.\n\nالأحداث اللي قبلها: plusquamperfectum: had/was + اسم مفعول: Nadat de oorlog was begonnen, vluchtten velen."),
                    [("Veel mensen ___ over de grens. (vluchten)", "vluchtten", "vluchten"), ("De koning ___ in 1890. (sterven)", "stierf", "sterven"),
                     ("De oorlog ___ in 1939. (beginnen)", "begon", "beginnen"), ("Nadat de oorlog ___ begonnen, vluchtten velen.", "was", "zijn")]),
            "sv": {"title": ("Past tenses in narrative texts", "أزمنة الماضي في الحكي"),
 "text": ("Stories and history are told in the past (preteritum): Många människor flydde över gränsen. Efter revolutionen var kungen borta.\n\nThe pluperfect (hade + supine) goes one step further back: Kriget hade pågått i tio år.\n\nThe perfect (har + supine) links to now and is not used with a finished time: not \"har flytt 1945\", but flydde 1945.",
          "الحكايات والتاريخ بيتحكوا بالماضي: Många människor flydde över gränsen (ناس كتير هربت عبر الحدود). Efter revolutionen var kungen borta.\n\nالماضي التام (hade + supinum) بيرجع خطوة لورا: Kriget hade pågått i tio år.\n\nوالتام (har + supinum) ليه علاقة بدلوقتي ومش بيتقال مع وقت خلص: مش \"har flytt 1945\" لكن flydde 1945."),
 "exercises": [("Många människor ___ över gränsen. (fly, past)", "flydde", "fly"), ("Efter revolutionen ___ kungen borta. (vara)", "var", "vara"),
               ("Kriget ___ pågått i tio år.", "hade", "ha"), ("Under förra ___ var det ett långt krig. (century)", "århundradet", "århundrade")]},
        },
    },
    {
        "key": "u09", "write_en": "a book, film or poem that moved you", "write_ar": "كتاب أو فيلم أو قصيدة أثرت فيك",
        "words": """
novel | n | novel | رواية | der Roman, Romane | de roman, romans | en roman, romaner
poem | n | poem | قصيدة | das Gedicht, Gedichte | het gedicht, gedichten | en dikt, dikter
author | n | author | مؤلف | der Autor, Autoren | de auteur, auteurs | en författare, författare
character | n | character (in a story) | شخصية | die Figur, Figuren | het personage, personages | en karaktär, karaktärer
publish | v | to publish | ينشر | veröffentlichen | publiceren | publicera
describe | v | to describe | يوصف | beschreiben | beschrijven | beskriva
imaginative | adj | imaginative | خيالي | fantasievoll | fantasierijk | fantasifull
unreadable | adj | unreadable | ما ينفعش يتقري | unlesbar | onleesbaar | oläslig
exhibition | n | exhibition | معرض | die Ausstellung, Ausstellungen | de tentoonstelling, tentoonstellingen | en utställning, utställningar
masterpiece | n | masterpiece | تحفة فنية | das Meisterwerk, Meisterwerke | het meesterwerk, meesterwerken | ett mästerverk, mästerverk
""",
        "sentences": """
The author published her first novel last year. | المؤلفة نشرت أول رواية ليها السنة اللي فاتت. | Die Autorin veröffentlichte letztes Jahr ihren ersten Roman. | De auteur publiceerde vorig jaar haar eerste roman. | Författaren publicerade sin första roman förra året.
The poem describes a sad character. | القصيدة بتوصف شخصية حزينة. | Das Gedicht beschreibt eine traurige Figur. | Het gedicht beschrijft een droevig personage. | Dikten beskriver en ledsen karaktär.
This painting is a masterpiece. | اللوحة دي تحفة فنية. | Dieses Bild ist ein Meisterwerk. | Dit schilderij is een meesterwerk. | Den här målningen är ett mästerverk.
""",
        "grammar": {
            "de": G(("Word formation: prefixes and suffixes", "تكوين الكلمات: سوابق ولواحق"),
                    ("Knowing affixes helps you guess new words:\n- un-: opposite: lesbar → unlesbar, klar → unklar\n- -los: without: arbeitslos, fantasielos\n- -voll: full of: fantasievoll, wertvoll\n- -lich/-ig: adjectives: Freund → freundlich, Lust → lustig\n- -er/-in: person: lesen → der Leser, die Leserin\n- -schaft, -tum: abstract nouns: Freundschaft, Eigentum",
                     "لو عارف السوابق واللواحق هتقدر تخمّن كلمات جديدة:\n- un-: العكس: lesbar ← unlesbar، klar ← unklar\n- ‎-los: من غير: arbeitslos، fantasielos\n- ‎-voll: مليان: fantasievoll، wertvoll\n- ‎-lich/-ig: صفات: Freund ← freundlich، Lust ← lustig\n- ‎-er/-in: شخص: lesen ← der Leser، die Leserin\n- ‎-schaft، ‎-tum: أسماء مجردة: Freundschaft، Eigentum"),
                    [("lesbar → ___ (opposite)", "unlesbar", "lesbar"), ("full of fantasy: fantasie___", "voll", "-voll"),
                     ("without work: arbeits___", "los", "-los"), ("Freund → ___schaft", "Freund", "Freund")]),
            "nl": G(("Word formation: prefixes and suffixes", "تكوين الكلمات: سوابق ولواحق"),
                    ("Common Dutch affixes:\n- on-: opposite: leesbaar → onleesbaar, duidelijk → onduidelijk\n- -loos: without: werkloos, fantasieloos\n- -rijk/-vol: full of: fantasierijk, waardevol\n- -lijk/-ig: adjectives: vriend → vriendelijk, lust → lustig\n- -er/-ster: person: lezen → de lezer, de lezeres\n- -schap, -heid: abstract nouns: vriendschap, vrijheid",
                     "سوابق ولواحق هولندية مشهورة:\n- on-: العكس: leesbaar ← onleesbaar، duidelijk ← onduidelijk\n- ‎-loos: من غير: werkloos، fantasieloos\n- ‎-rijk/-vol: مليان: fantasierijk، waardevol\n- ‎-lijk/-ig: صفات: vriend ← vriendelijk، lust ← lustig\n- ‎-er/-ster: شخص: lezen ← de lezer، de lezeres\n- ‎-schap، ‎-heid: أسماء مجردة: vriendschap، vrijheid"),
                    [("leesbaar → ___ (opposite)", "onleesbaar", "leesbaar"), ("without work: werk___", "loos", "-loos"),
                     ("full of fantasy: fantasie___", "rijk", "-rijk"), ("vriend → vriend___ (abstract noun)", "schap", "-schap")]),
            "sv": {"title": ("Word formation: prefixes and suffixes", "تكوين الكلمات: البادئات واللواحق"),
 "text": ("o- makes an opposite: läslig → oläslig, artig → oartig, möjlig → omöjlig.\n\nSuffixes: -bar (can be: förklarbar), -lig (förklarlig), -full (full of: fantasifull), -lös (without: arbetslös).\n\nCompounds are written as one word, and the last part decides en/ett: ett mästerverk (ett verk), en barnbok.",
          "o- بتعمل العكس: läslig ← oläslig (مش مقروء)، artig ← oartig، möjlig ← omöjlig.\n\nاللواحق: ‎-bar (ممكن يتعمل: förklarbar)، ‎-lig، ‎-full (مليان بـ: fantasifull)، ‎-lös (من غير: arbetslös).\n\nالكلمات المركبة بتتكتب كلمة واحدة، والجزء الأخير بيحدد en/ett: ett mästerverk (ett verk)، en barnbok."),
 "exercises": [("läslig → ___ (not readable)", "oläslig", "o-"), ("fantasi + full → ___", "fantasifull", "-full"),
               ("Författaren ___ sin första roman. (publicera, past)", "publicerade", "publicera"), ("ett ___ (master + work)", "mästerverk", "mästerverk")]},
        },
    },
    {
        "key": "u10", "write_en": "a problem with a landlord or a company and how you solved it", "write_ar": "مشكلة مع صاحب سكن أو شركة وحليتها إزاي",
        "words": """
law | n | law | قانون | das Gesetz, Gesetze | de wet, wetten | en lag, lagar
right_legal | n | right (legal) | حق | das Recht, Rechte | het recht, rechten | en rätt, rätter
court | n | court | محكمة | das Gericht, Gerichte | de rechtbank, rechtbanken | en domstol, domstolar
lawyer | n | lawyer | محامي | der Anwalt, Anwälte | de advocaat, advocaten | en advokat, advokater
complaint | n | complaint | شكوى | die Beschwerde, Beschwerden | de klacht, klachten | ett klagomål, klagomål
fine | n | fine (penalty) | غرامة | die Strafe, Strafen | de boete, boetes | ett bötesbelopp
guilty | adj | guilty | مذنب | schuldig | schuldig | skyldig
obligation | n | obligation, duty | واجب | die Pflicht, Pflichten | de plicht, plichten | en skyldighet, skyldigheter
due_to | prep | due to | بسبب | aufgrund | wegens | till följd av
despite | prep | despite | رغم | trotz | ondanks | trots
""",
        "sentences": """
Despite the rain the court case took place. | رغم المطر القضية اتعملت. | Trotz des Regens fand die Verhandlung statt. | Ondanks de regen vond de rechtszaak plaats. | Trots regnet hölls rättegången.
Due to the noise I made a complaint. | بسبب الدوشة قدمت شكوى. | Aufgrund des Lärms habe ich eine Beschwerde eingereicht. | Wegens het lawaai heb ik een klacht ingediend. | Till följd av oväsendet lämnade jag in ett klagomål.
Every tenant has rights and obligations. | كل ساكن ليه حقوق وعليه واجبات. | Jeder Mieter hat Rechte und Pflichten. | Elke huurder heeft rechten en plichten. | Varje hyresgäst har rättigheter och skyldigheter.
""",
        "grammar": {
            "de": G(("Prepositions with the genitive", "حروف الجر مع حالة الإضافة"),
                    ("Formal German uses prepositions with the genitive:\n- wegen / aufgrund: because of: aufgrund des Lärms\n- trotz: despite: trotz des Regens\n- während: during: während der Woche\n- statt: instead of: statt eines Briefes\n- innerhalb / außerhalb: inside / outside: innerhalb eines Monats\n\nGenitive endings: des/eines + -s/-es (masc./neut.), der/einer (fem./pl.). In speech many people use the dative with wegen and trotz.",
                     "الألماني الرسمي بيستخدم حروف جر مع الـ Genitiv:\n- wegen / aufgrund: بسبب: aufgrund des Lärms\n- trotz: رغم: trotz des Regens\n- während: خلال: während der Woche\n- statt: بدل: statt eines Briefes\n- innerhalb / außerhalb: جوه / بره: innerhalb eines Monats\n\nنهايات الـ Genitiv: des/eines + ‎-s/-es (مذكر/محايد)، der/einer (مؤنث/جمع). وفي الكلام ناس كتير بتستخدم الـ Dativ مع wegen وtrotz."),
                    [("Trotz ___ Regens fand es statt. (der Regen)", "des", "der"), ("Aufgrund ___ Lärms (der Lärm)", "des", "der"),
                     ("während ___ Woche (die Woche)", "der", "die"), ("innerhalb eines ___ (der Monat)", "Monats", "Monat")]),
            "nl": G(("Formal prepositions", "حروف الجر الرسمية"),
                    ("Dutch has no genitive case, but formal texts use special prepositions:\n- wegens / vanwege: because of: wegens het lawaai\n- ondanks: despite: ondanks de regen\n- tijdens: during: tijdens de week\n- volgens: according to: volgens de wet\n- in plaats van: instead of\n- binnen: within: binnen een maand\n\nWith a clause use omdat (because) and hoewel (although): Hoewel het regende, ...",
                     "الهولندي مالوش حالة إضافة، بس النصوص الرسمية بتستخدم حروف جر خاصة:\n- wegens / vanwege: بسبب: wegens het lawaai\n- ondanks: رغم: ondanks de regen\n- tijdens: خلال: tijdens de week\n- volgens: حسب: volgens de wet\n- in plaats van: بدل\n- binnen: في خلال: binnen een maand\n\nومع جملة استخدم omdat (عشان) وhoewel (رغم إن): Hoewel het regende, ..."),
                    [("___ de regen vond het plaats. (despite)", "Ondanks", "ondanks"), ("___ het lawaai heb ik geklaagd. (because of)", "Wegens", "wegens"),
                     ("___ de wet is dat verboden. (according to)", "Volgens", "volgens"), ("___ het regende, gingen we weg. (although)", "Hoewel", "hoewel")]),
            "sv": {"title": ("Complex prepositions", "حروف الجر المركبة"),
 "text": ("Formal texts use multi-word prepositions: på grund av (because of), till följd av (as a result of), trots (despite), i enlighet med (in accordance with), med hänsyn till (considering).\n\nThey all take a noun with no case change: Trots regnet hölls rättegången. Till följd av krisen steg priserna.\n\nWith a full clause use trots att, eftersom.",
          "النصوص الرسمية بتستخدم حروف جر من كذا كلمة: på grund av (بسبب)، till följd av (نتيجة لـ)، trots (رغم)، i enlighet med (طبقًا لـ)، med hänsyn till (مع مراعاة).\n\nكلهم بياخدوا اسم من غير تغيير: Trots regnet hölls rättegången (رغم المطر القضية اتنظرت).\n\nومع جملة كاملة استخدم trots att وeftersom."),
 "exercises": [("___ regnet hölls rättegången. (despite)", "Trots", "trots"), ("På ___ av oväsendet klagade jag.", "grund", "på grund av"),
               ("Trots ___ det regnade gick vi ut.", "att", "trots att"), ("Varje hyresgäst har rättigheter och ___.", "skyldigheter", "skyldighet")]},
        },
    },
    {
        "key": "u11", "write_en": "the advantages and dangers of social media", "write_ar": "مميزات ومخاطر السوشيال ميديا",
        "words": """
data | n | data | بيانات | die Daten | de gegevens | data
privacy | n | privacy | خصوصية | die Privatsphäre | de privacy | ett privatliv
password | n | password | باسورد | das Passwort, Passwörter | het wachtwoord, wachtwoorden | ett lösenord, lösenord
download | v | to download | ينزّل | herunterladen | downloaden | ladda ner
user | n | user | مستخدم | der Nutzer, Nutzer | de gebruiker, gebruikers | en användare, användare
network | n | network | شبكة | das Netzwerk, Netzwerke | het netwerk, netwerken | ett nätverk, nätverk
protect | v | to protect | يحمي | schützen | beschermen | skydda
addicted | adj | addicted | مدمن | süchtig | verslaafd | beroende
consequently | adv | consequently | وبالتالي | folglich | bijgevolg | följaktligen
nevertheless | adv | nevertheless | ومع ذلك | dennoch | desondanks | likväl
""",
        "sentences": """
Many users are addicted; consequently they sleep badly. | مستخدمين كتير مدمنين، وبالتالي بيناموا وحش. | Viele Nutzer sind süchtig, folglich schlafen sie schlecht. | Veel gebruikers zijn verslaafd; bijgevolg slapen ze slecht. | Många användare är beroende; följaktligen sover de dåligt.
The app is useful; nevertheless I protect my data. | الأبلكيشن مفيد، ومع ذلك بحمي بياناتي. | Die App ist nützlich, dennoch schütze ich meine Daten. | De app is handig; desondanks bescherm ik mijn gegevens. | Appen är användbar; likväl skyddar jag mina data.
Never share your password. | ما تشاركش الباسورد بتاعك أبدًا. | Teile nie dein Passwort. | Deel nooit je wachtwoord. | Dela aldrig ditt lösenord.
""",
        "grammar": {
            "de": G(("Connectors: folglich, dennoch, zumal", "أدوات الربط: folglich، dennoch، zumal"),
                    ("Adverb connectors take position 1, so the verb comes straight after:\n- folglich / deshalb / daher: consequence: Er ist süchtig, folglich schläft er schlecht.\n- dennoch / trotzdem: contrast: Die App ist nützlich, dennoch bin ich vorsichtig.\n\nzumal is a conjunction (verb to the end), meaning especially since: Ich lösche die App, zumal sie viele Daten sammelt.",
                     "أدوات الربط اللي هي ظروف بتاخد المكان الأول، فالفعل بييجي بعدها على طول:\n- folglich / deshalb / daher: نتيجة: Er ist süchtig, folglich schläft er schlecht.\n- dennoch / trotzdem: عكس: Die App ist nützlich, dennoch bin ich vorsichtig.\n\nوzumal أداة ربط (الفعل في الآخر) معناها خصوصًا إن: Ich lösche die App, zumal sie viele Daten sammelt."),
                    [("Er ist süchtig, folglich ___ er schlecht. (schlafen)", "schläft", "schlafen"), ("Sie ist nützlich, ___ bin ich vorsichtig. (nevertheless)", "dennoch", "dennoch"),
                     ("Ich lösche sie, zumal sie viele Daten ___. (sammeln)", "sammelt", "sammeln"), ("___ schütze ich meine Daten. (therefore)", "Deshalb", "deshalb")]),
            "nl": G(("Connectors: dus, daardoor, toch, aangezien", "أدوات الربط: dus، daardoor، toch، aangezien"),
                    ("Adverb connectors at the start take inversion: Daardoor slapen ze slecht. Desondanks bescherm ik mijn gegevens.\n- consequence: dus, daardoor, bijgevolg, daarom\n- contrast: toch, desondanks, echter\n\ndus can also stay in normal order: Hij is ziek, dus hij komt niet.\naangezien (since) is a subordinating conjunction: verb to the end: Aangezien de app gegevens verzamelt, ...",
                     "أدوات الربط اللي هي ظروف في أول الجملة بتقلب الترتيب: Daardoor slapen ze slecht. Desondanks bescherm ik mijn gegevens.\n- نتيجة: dus، daardoor، bijgevolg، daarom\n- عكس: toch، desondanks، echter\n\nوdus ممكن تفضل بالترتيب العادي: Hij is ziek, dus hij komt niet.\nوaangezien (بما إن) أداة ربط فرعية: الفعل في الآخر: Aangezien de app gegevens verzamelt, ..."),
                    [("Ze zijn verslaafd; daardoor ___ ze slecht. (slapen)", "slapen", "slapen"), ("De app is handig; ___ ben ik voorzichtig. (nevertheless)", "toch", "toch"),
                     ("Aangezien de app veel gegevens ___, ... (verzamelen)", "verzamelt", "verzamelen"), ("Hij is ziek, ___ hij komt niet. (so)", "dus", "dus")]),
            "sv": {"title": ("Connectors: följaktligen, likväl, dessutom", "أدوات الربط: följaktligen وlikväl وdessutom"),
 "text": ("Adverb connectors take first place and push the verb into second place: Många är beroende; följaktligen sover de dåligt.\n\nfölja(kt)ligen / därför = therefore, likväl / ändå = nevertheless, dessutom = moreover, däremot = on the other hand.\n\nConjunctions like eftersom and då (since) start a subordinate clause instead.",
          "أدوات الربط اللي هي ظروف بتاخد أول مكان وبتزق الفعل للمكان التاني: Många är beroende; följaktligen sover de dåligt.\n\nföljaktligen / därför = علشان كده، likväl / ändå = ومع ذلك، dessutom = كمان، däremot = بالعكس.\n\nوأدوات زي eftersom وdå (بما إن) بتبدأ جملة تابعة."),
 "exercises": [("Många är beroende; följaktligen ___ de dåligt. (sova)", "sover", "sova"), ("Appen är användbar; ___ skyddar jag mina data. (nevertheless)", "likväl", "likväl"),
               ("___ aldrig ditt lösenord! (share)", "Dela", "dela"), ("Därför ___ jag hemma. (stanna)", "stannar", "stanna")]},
        },
    },
    {
        "key": "u12", "write_en": "how people talk differently to friends and to a boss", "write_ar": "الناس بتتكلم إزاي مختلف مع صحابها ومع المدير",
        "words": """
dialect | n | dialect | لهجة | der Dialekt, Dialekte | het dialect, dialecten | en dialekt, dialekter
conversation | n | conversation | محادثة | das Gespräch, Gespräche | het gesprek, gesprekken | ett samtal, samtal
polite | adj | polite | مؤدب | höflich | beleefd | artig
rude | adj | rude | قليل الأدب | unhöflich | onbeleefd | oartig
misunderstanding | n | misunderstanding | سوء فهم | das Missverständnis, Missverständnisse | het misverstand, misverstanden | ett missförstånd, missförstånd
mother_tongue | n | mother tongue | لغة أم | die Muttersprache, Muttersprachen | de moedertaal, moedertalen | ett modersmål, modersmål
express | v | to express | يعبّر | ausdrücken | uitdrukken | uttrycka
interrupt | v | to interrupt | يقاطع | unterbrechen | onderbreken | avbryta
body_language | n | body language | لغة الجسد | die Körpersprache | de lichaamstaal | ett kroppsspråk
fluent | adj | fluent | بطلاقة | fließend | vloeiend | flytande
""",
        "sentences": """
Would you mind if I interrupted you briefly? | تسمح لي أقاطعك ثانية؟ | Würde es Sie stören, wenn ich Sie kurz unterbreche? | Zou u het erg vinden als ik u even onderbreek? | Skulle det störa er om jag avbröt er en kort stund?
That was a misunderstanding. | ده كان سوء فهم. | Das war ein Missverständnis. | Dat was een misverstand. | Det var ett missförstånd.
My mother tongue is Arabic. | لغتي الأم هي العربي. | Meine Muttersprache ist Arabisch. | Mijn moedertaal is Arabisch. | Mitt modersmål är arabiska.
""",
        "grammar": {
            "de": G(("Register and politeness", "مستوى الكلام والأدب"),
                    ("German has strong register differences:\n- du (friends, family, many workplaces) vs Sie (strangers, bosses, officials)\n- softening with Konjunktiv II: Könnten Sie ...? Würden Sie ...? Hätten Sie kurz Zeit?\n- indirect requests: Würde es Sie stören, wenn ...? Ich wollte fragen, ob ...\n- spoken shortcuts with friends: Haste mal Zeit? Geht's?\n\nUsually the older or senior person offers du.",
                     "الألماني فيه فروق كبيرة في مستوى الكلام:\n- du (صحاب، عيلة، شغلانات كتير) وSie (ناس غريبة، مدرا، موظفين حكومة)\n- التلطيف بـ Konjunktiv II: Könnten Sie ...? Würden Sie ...? Hätten Sie kurz Zeit?\n- طلبات غير مباشرة: Würde es Sie stören, wenn ...? Ich wollte fragen, ob ...\n- اختصارات الكلام مع الصحاب: Haste mal Zeit? Geht's?\n\nوعادةً الأكبر أو الأعلى في المنصب هو اللي بيعرض du."),
                    [("___ Sie mir helfen? (polite, können)", "Könnten", "können"), ("Würde es Sie ___, wenn ich kurz unterbreche?", "stören", "stören"),
                     ("___ Sie kurz Zeit? (polite, haben)", "Hätten", "haben"), ("Ich wollte fragen, ___ Sie Zeit haben.", "ob", "ob")]),
            "nl": G(("Register and politeness", "مستوى الكلام والأدب"),
                    ("Dutch moves to je/jij quickly, even at work, but u is used with older people, officials and in formal writing.\n- softening with zou: Zou u ... kunnen? Zou je het erg vinden als ...?\n- even and misschien soften requests: Heb je even tijd? Kun je misschien helpen?\n- directness is normal and not rude in Dutch: Dat klopt niet. is fine in a meeting.",
                     "الهولندي بينقل لـ je/jij بسرعة حتى في الشغل، بس u بتستخدم مع الكبار والموظفين وفي الكتابة الرسمية.\n- التلطيف بـ zou: Zou u ... kunnen? Zou je het erg vinden als ...?\n- even وmisschien بيلطّفوا الطلب: Heb je even tijd? Kun je misschien helpen?\n- الصراحة عادية ومش قلة أدب في الهولندي: Dat klopt niet. عادي في اجتماع."),
                    [("___ u mij kunnen helpen? (polite)", "Zou", "zullen"), ("Zou je het erg vinden ___ ik even onderbreek?", "als", "als"),
                     ("Heb je ___ tijd? (softener)", "even", "even"), ("Kun je ___ helpen? (maybe)", "misschien", "misschien")]),
            "sv": {"title": ("Register and politeness", "مستوى الكلام والأدب"),
 "text": ("Swedish politeness lives in the verb, not in titles: Skulle du kunna ...? Skulle det störa dig om jag ...? Får jag fråga en sak?\n\nThank a lot and often: tack, tack så mycket, tack för senast (thanks for last time).\n\nTalking at the same time is seen as rude; Swedes leave short pauses. avbryta = interrupt: Förlåt att jag avbryter.",
          "الأدب في السويدي في الفعل مش في الألقاب: Skulle du kunna ...? (ممكن حضرتك ...؟) Skulle det störa dig om jag ...? Får jag fråga en sak?\n\nبيشكروا كتير: tack، tack så mycket، tack för senast (شكرًا على المرة اللي فاتت).\n\nإنك تتكلم في نفس الوقت مع حد بيعتبر قلة ذوق؛ السويديين بيسيبوا سكتات قصيرة. avbryta = يقاطع: Förlåt att jag avbryter."),
 "exercises": [("___ du kunna hjälpa mig?", "Skulle", "skulle"), ("Förlåt att jag ___. (avbryta)", "avbryter", "avbryta"),
               ("Det var ett ___. (misunderstanding)", "missförstånd", "missförstånd"), ("Mitt ___ är arabiska. (mother tongue)", "modersmål", "modersmål")]},
        },
    },
    {
        "key": "u13", "write_en": "an essay for or against a four-day working week", "write_ar": "مقال مع أو ضد أسبوع شغل أربع أيام",
        "words": """
argument | n | argument (reason) | حجة | das Argument, Argumente | het argument, argumenten | ett argument, argument
debate | n | debate | مناظرة | die Debatte, Debatten | het debat, debatten | en debatt, debatter
agree | v | to agree | يوافق | zustimmen | het eens zijn | hålla med
contradict | v | to contradict | يعارض | widersprechen | tegenspreken | säga emot
advantage | n | advantage | ميزة | der Vorteil, Vorteile | het voordeel, voordelen | en fördel, fördelar
disadvantage | n | disadvantage | عيب | der Nachteil, Nachteile | het nadeel, nadelen | en nackdel, nackdelar
convince | v | to convince | يقنع | überzeugen | overtuigen | övertyga
in_conclusion | phr | in conclusion | في الختام | abschließend | tot slot | avslutningsvis
on_the_one_hand | phr | on the one hand | من ناحية | einerseits | enerzijds | å ena sidan
on_the_other_hand | phr | on the other hand | من ناحية تانية | andererseits | anderzijds | å andra sidan
""",
        "sentences": """
On the one hand it is cheaper, on the other hand it takes longer. | من ناحية أرخص، ومن ناحية تانية بياخد وقت أطول. | Einerseits ist es billiger, andererseits dauert es länger. | Enerzijds is het goedkoper, anderzijds duurt het langer. | Å ena sidan är det billigare, å andra sidan tar det längre tid.
Your argument does not convince me. | حجتك مش مقنعاني. | Dein Argument überzeugt mich nicht. | Jouw argument overtuigt me niet. | Ditt argument övertygar mig inte.
In conclusion, the advantages are bigger. | في الختام، المميزات أكبر. | Abschließend sind die Vorteile größer. | Tot slot zijn de voordelen groter. | Avslutningsvis är fördelarna större.
""",
        "grammar": {
            "de": G(("Structuring an argument", "ترتيب الحجة"),
                    ("A clear argument has signposts:\n- introducing: Zunächst möchte ich ... / Ein wichtiges Argument ist ...\n- adding: außerdem, darüber hinaus, hinzu kommt, dass ...\n- weighing: einerseits ... andererseits; zwar ... aber\n- conceding: Es stimmt zwar, dass ..., aber ...\n- concluding: abschließend, zusammenfassend, alles in allem\n\nAdverbs in position 1 take inversion: Andererseits dauert es länger.",
                     "الحجة الواضحة ليها علامات:\n- البداية: Zunächst möchte ich ... / Ein wichtiges Argument ist ...\n- الإضافة: außerdem، darüber hinaus، hinzu kommt, dass ...\n- الموازنة: einerseits ... andererseits؛ zwar ... aber\n- الاعتراف: Es stimmt zwar, dass ..., aber ...\n- الختام: abschließend، zusammenfassend، alles in allem\n\nوالظروف في المكان الأول بتقلب الترتيب: Andererseits dauert es länger."),
                    [("Einerseits ist es billiger, ___ dauert es länger.", "andererseits", "andererseits"), ("Es stimmt ___, dass es teuer ist, aber ...", "zwar", "zwar"),
                     ("Darüber ___ spart man Zeit.", "hinaus", "hinaus"), ("Alles in ___ bin ich dafür.", "allem", "alle")]),
            "nl": G(("Structuring an argument", "ترتيب الحجة"),
                    ("Signposts for a Dutch argument:\n- introducing: Ten eerste ... / Een belangrijk argument is ...\n- adding: bovendien, daarnaast, verder\n- weighing: enerzijds ... anderzijds; aan de ene kant ... aan de andere kant\n- conceding: Het is waar dat ..., maar ...\n- concluding: tot slot, kortom, al met al\n\nAdverbs at the start take inversion: Bovendien bespaar je tijd.",
                     "علامات الحجة في الهولندي:\n- البداية: Ten eerste ... / Een belangrijk argument is ...\n- الإضافة: bovendien، daarnaast، verder\n- الموازنة: enerzijds ... anderzijds؛ aan de ene kant ... aan de andere kant\n- الاعتراف: Het is waar dat ..., maar ...\n- الختام: tot slot، kortom، al met al\n\nوالظروف في الأول بتقلب الترتيب: Bovendien bespaar je tijd."),
                    [("Enerzijds is het goedkoper, ___ duurt het langer.", "anderzijds", "anderzijds"), ("___ bespaar je tijd. (moreover)", "Bovendien", "bovendien"),
                     ("Het is ___ dat het duur is, maar ...", "waar", "waar"), ("Al met ___ ben ik voor.", "al", "al")]),
            "sv": {"title": ("Structuring an argument", "ترتيب الحجة"),
 "text": ("Useful frames: å ena sidan ... å andra sidan (on the one hand ... on the other), för det första / för det andra (firstly, secondly), dessutom (moreover), avslutningsvis (in conclusion).\n\nThey take first place, so the verb comes next: Å ena sidan är det billigare. Avslutningsvis är fördelarna större.\n\nAgree and disagree: Jag håller med. Jag håller inte med. Det stämmer inte.",
          "عبارات مفيدة: å ena sidan ... å andra sidan (من ناحية ... ومن ناحية تانية)، för det första / för det andra (أولًا، تانيًا)، dessutom (كمان)، avslutningsvis (في النهاية).\n\nبتاخد أول مكان فالفعل بييجي بعدها: Å ena sidan är det billigare. Avslutningsvis är fördelarna större.\n\nالموافقة والرفض: Jag håller med (موافق). Jag håller inte med. Det stämmer inte."),
 "exercises": [("Å ena sidan är det billigare, å ___ sidan tar det längre tid.", "andra", "å andra sidan"), ("Avslutningsvis ___ fördelarna större. (vara)", "är", "vara"),
               ("Jag håller ___. (agree)", "med", "hålla med"), ("Ditt argument ___ mig inte. (convince)", "övertygar", "övertyga")]},
        },
    },
]
