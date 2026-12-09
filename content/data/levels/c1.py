"""C1: units 1-11 (unit 12 is the review and mock exam).

words:     concept | pos | English | Arabic | German | Dutch | Swedish
sentences: English | Arabic | German | Dutch | Swedish
"""

CAN_DO = [
    {"en": "Understand long, demanding texts and recognise implicit meaning", "ar": "تفهم نصوص طويلة وصعبة وتلقط المعنى اللي بين السطور"},
    {"en": "Express yourself fluently without obviously searching for words", "ar": "تعبّر عن نفسك بطلاقة من غير ما تبان بتدوّر على الكلام"},
    {"en": "Use language flexibly for social, academic and professional purposes", "ar": "تستخدم اللغة بمرونة في الحياة الاجتماعية والدراسة والشغل"},
]


def G(title, text, exercises, table=None):
    g = {"title": title, "text": text, "exercises": exercises}
    if table:
        g["table"] = table
    return g


UNITS = [
    {
        "key": "u01",
        "pos": 1, "write_en": "a short abstract of a study you find interesting", "write_ar": "ملخص قصير لدراسة شايفها مهمة",
        "words": """
thesis | n | thesis | رسالة علمية | die Abschlussarbeit, Abschlussarbeiten | de scriptie, scripties | en uppsats, uppsatser
analysis | n | analysis | تحليل | die Analyse, Analysen | de analyse, analyses | en analys, analyser
lecture | n | lecture | محاضرة | die Vorlesung, Vorlesungen | het college, colleges | en föreläsning, föreläsningar
hypothesis | n | hypothesis | فرضية | die Hypothese, Hypothesen | de hypothese, hypothesen | en hypotes, hypoteser
investigate | v | to investigate | يبحث في | untersuchen | onderzoeken | undersöka
quote_v | v | to quote | يقتبس | zitieren | citeren | citera
summary | n | summary | ملخص | die Zusammenfassung, Zusammenfassungen | de samenvatting, samenvattingen | en sammanfattning, sammanfattningar
footnote | n | footnote | هامش | die Fußnote, Fußnoten | de voetnoot, voetnoten | en fotnot, fotnoter
relevant | adj | relevant | مرتبط بالموضوع | relevant | relevant | relevant
empirical | adj | empirical | تجريبي | empirisch | empirisch | empirisk
findings | n | findings | نتايج البحث | der Befund, Befunde | de bevinding, bevindingen | ett fynd, fynd
""",
        "sentences": """
The analysis of the data confirms the hypothesis. | تحليل البيانات بيأكد الفرضية. | Die Analyse der Daten bestätigt die Hypothese. | De analyse van de gegevens bevestigt de hypothese. | Analysen av data bekräftar hypotesen.
In my thesis I investigate the use of dialects. | في رسالتي ببحث في استخدام اللهجات. | In meiner Abschlussarbeit untersuche ich den Gebrauch von Dialekten. | In mijn scriptie onderzoek ik het gebruik van dialecten. | I min uppsats undersöker jag användningen av dialekter.
The summary presents the main findings. | الملخص بيعرض أهم نتايج البحث. | Die Zusammenfassung stellt die wichtigsten Befunde dar. | De samenvatting presenteert de belangrijkste bevindingen. | Sammanfattningen presenterar de viktigaste fynden.
""",
        "grammar": {
            "de": G(("Academic nominal style", "الأسلوب الاسمي الأكاديمي"),
                    ("Academic German packs meaning into noun phrases. A verb clause becomes a noun with genitive and prepositional attributes:\n- Man analysiert die Daten. → die Analyse der Daten\n- Nachdem die Studie veröffentlicht wurde, ... → Nach der Veröffentlichung der Studie ...\n- Weil die Preise steigen, ... → Aufgrund der steigenden Preise ...\n\nTo read such texts, unpack the noun back into a clause.",
                     "الألماني الأكاديمي بيحط المعنى في عبارات اسمية. جملة فعلية بتبقى اسم مع إضافة وحروف جر:\n- Man analysiert die Daten. ← die Analyse der Daten\n- Nachdem die Studie veröffentlicht wurde, ... ← Nach der Veröffentlichung der Studie ...\n- Weil die Preise steigen, ... ← Aufgrund der steigenden Preise ...\n\nعشان تقرا النصوص دي، فكّ الاسم وارجعه جملة."),
                    [("Nach der ___ der Studie (veröffentlichen)", "Veröffentlichung", "veröffentlichen"), ("die Analyse ___ Daten", "der", "die"),
                     ("Weil die Preise steigen → Aufgrund der ___ Preise", "steigenden", "steigen"), ("untersuchen → die ___", "Untersuchung", "untersuchen")]),
            "nl": G(("Academic nominal style", "الأسلوب الاسمي الأكاديمي"),
                    ("Academic Dutch also prefers nouns, linked with van and other prepositions:\n- Men analyseert de gegevens. → de analyse van de gegevens\n- Nadat de studie was gepubliceerd → Na de publicatie van de studie\n- Omdat de prijzen stijgen → Door de stijging van de prijzen\n\nDutch style guides warn against too many nouns: in plain writing, prefer a verb.",
                     "الهولندي الأكاديمي برضه بيفضّل الأسماء، مربوطة بـ van وحروف جر تانية:\n- Men analyseert de gegevens. ← de analyse van de gegevens\n- Nadat de studie was gepubliceerd ← Na de publicatie van de studie\n- Omdat de prijzen stijgen ← Door de stijging van de prijzen\n\nوأدلة الكتابة الهولندية بتحذّر من الأسماء الكتير: في الكتابة البسيطة، الفعل أحسن."),
                    [("Na de ___ van de studie (publiceren)", "publicatie", "publiceren"), ("de analyse ___ de gegevens", "van", "van"),
                     ("Door de ___ van de prijzen (stijgen)", "stijging", "stijgen"), ("onderzoeken → het ___", "onderzoek", "onderzoeken")]),
            "sv": {"title": ("Academic nominal style", "الأسلوب الأكاديمي الاسمي"),
 "text": ("Academic Swedish packs information into nouns and compounds: användningen av dialekter, dataanalysen, forskningsresultaten.\n\nThe -s passive and man are common, the writer rarely says jag: Hypotesen bekräftas av analysen. Man kan konstatera att ...\n\nTypical verbs: undersöka (investigate), konstatera (state), påvisa (demonstrate), redogöra för (give an account of).",
          "السويدي الأكاديمي بيحط المعلومات في أسماء وكلمات مركبة: användningen av dialekter، dataanalysen، forskningsresultaten.\n\nالمجهول بـ ‎-s وman شائعين، والكاتب نادرًا ما بيقول jag: Hypotesen bekräftas av analysen. Man kan konstatera att ...\n\nأفعال مشهورة: undersöka (يبحث)، konstatera (يقرر)، påvisa (يثبت)، redogöra för (يعرض)."),
 "exercises": [("Hypotesen ___ av analysen. (bekräfta, passive)", "bekräftas", "bekräfta"), ("I min uppsats ___ jag dialekter. (investigate)", "undersöker", "undersöka"),
               ("Sammanfattningen presenterar de viktigaste ___.", "fynden", "fynd"), ("___ kan konstatera att ... (one)", "Man", "man")]},
        },
    },
    {
        "key": "u02",
        "pos": 3, "write_en": "whether freedom or security matters more", "write_ar": "الحرية ولا الأمان أهم",
        "words": """
moral | adj | moral | أخلاقي | moralisch | moreel | moralisk
freedom | n | freedom | حرية | die Freiheit, Freiheiten | de vrijheid, vrijheden | en frihet, friheter
conscience | n | conscience | ضمير | das Gewissen | het geweten | ett samvete
dignity | n | dignity | كرامة | die Würde | de waardigheid | en värdighet
dilemma | n | dilemma | معضلة | das Dilemma, Dilemmas | het dilemma, dilemma's | ett dilemma, dilemman
justify | v | to justify | يبرر | rechtfertigen | rechtvaardigen | rättfärdiga
virtue | n | virtue | فضيلة | die Tugend, Tugenden | de deugd, deugden | en dygd, dygder
consequence | n | consequence | عاقبة | die Folge, Folgen | het gevolg, gevolgen | en konsekvens, konsekvenser
philosopher | n | philosopher | فيلسوف | der Philosoph, Philosophen | de filosoof, filosofen | en filosof, filosofer
ought_to | v | to ought to | المفروض | sollte | zou moeten | borde egentligen
selfish | adj | selfish | أناني | egoistisch | egoïstisch | självisk
""",
        "sentences": """
Whoever has a conscience cannot justify that. | اللي عنده ضمير ما يقدرش يبرر ده. | Wer ein Gewissen hat, kann das nicht rechtfertigen. | Wie een geweten heeft, kan dat niet rechtvaardigen. | Den som har ett samvete kan inte rättfärdiga det.
Freedom without responsibility has consequences. | الحرية من غير مسؤولية ليها عواقب. | Freiheit ohne Verantwortung hat Folgen. | Vrijheid zonder verantwoordelijkheid heeft gevolgen. | Frihet utan ansvar får konsekvenser.
The philosopher describes a moral dilemma. | الفيلسوف بيوصف معضلة أخلاقية. | Der Philosoph beschreibt ein moralisches Dilemma. | De filosoof beschrijft een moreel dilemma. | Filosofen beskriver ett moraliskt dilemma.
""",
        "grammar": {
            "de": G(("Complex subordinate clauses", "الجمل الفرعية المركبة"),
                    ("C1 texts nest clauses inside clauses. Useful patterns:\n- wer ..., (der) ...: Wer ein Gewissen hat, (der) kann das nicht rechtfertigen.\n- was after alles, nichts, etwas, das: Alles, was er sagt, ...\n- je ... desto/umso: Je länger ich nachdenke, desto unsicherer werde ich.\n- ohne dass / anstatt dass / als ob + subjunctive: Er tut, als ob er nichts wüsste.\n\nIn every subordinate clause the verb goes to the end; with two infinitives the finite verb comes first: ..., dass er es hätte wissen müssen.",
                     "نصوص C1 بتحط جمل جوه جمل. تراكيب مفيدة:\n- wer ..., (der) ...: Wer ein Gewissen hat, (der) kann das nicht rechtfertigen.\n- was بعد alles وnichts وetwas وdas: Alles, was er sagt, ...\n- je ... desto/umso: Je länger ich nachdenke, desto unsicherer werde ich.\n- ohne dass / anstatt dass / als ob + Konjunktiv: Er tut, als ob er nichts wüsste.\n\nفي كل جملة فرعية الفعل بيروح الآخر؛ ومع مصدرين الفعل المصرّف بييجي الأول: ..., dass er es hätte wissen müssen."),
                    [("___ ein Gewissen hat, kann das nicht rechtfertigen.", "Wer", "wer"), ("Alles, ___ er sagt, stimmt.", "was", "was"),
                     ("Je länger ich nachdenke, ___ unsicherer werde ich.", "desto", "desto"), ("Er tut, als ob er nichts ___. (wissen, KII)", "wüsste", "wissen")]),
            "nl": G(("Complex subordinate clauses", "الجمل الفرعية المركبة"),
                    ("Useful patterns for complex Dutch sentences:\n- wie ..., (die) ...: Wie een geweten heeft, kan dat niet rechtvaardigen.\n- wat after alles, niets, iets: Alles wat hij zegt, ...\n- hoe ... hoe/des te: Hoe langer ik nadenk, hoe onzekerder ik word.\n- zonder dat / in plaats van te / alsof: Hij doet alsof hij niets weet.\n\nThe verb cluster at the end may be in either order: ..., dat hij het had moeten weten.",
                     "تراكيب مفيدة للجمل الهولندية المركبة:\n- wie ..., (die) ...: Wie een geweten heeft, kan dat niet rechtvaardigen.\n- wat بعد alles وniets وiets: Alles wat hij zegt, ...\n- hoe ... hoe/des te: Hoe langer ik nadenk, hoe onzekerder ik word.\n- zonder dat / in plaats van te / alsof: Hij doet alsof hij niets weet.\n\nمجموعة الأفعال في الآخر ممكن تيجي بأي ترتيب: ..., dat hij het had moeten weten."),
                    [("___ een geweten heeft, kan dat niet rechtvaardigen.", "Wie", "wie"), ("Alles ___ hij zegt, klopt.", "wat", "wat"),
                     ("Hoe langer ik nadenk, ___ onzekerder ik word.", "hoe", "hoe"), ("Hij doet ___ hij niets weet. (as if)", "alsof", "alsof")]),
            "sv": {"title": ("Complex subordinate clauses", "الجمل التابعة المعقدة"),
 "text": ("den som / det som = whoever, whatever: Den som har ett samvete kan inte rättfärdiga det.\n\nvilket refers back to a whole clause: Han kom inte, vilket förvånade alla.\n\nIn every subordinate clause, adverbs like inte, aldrig, alltid come before the finite verb: ... som aldrig har ljugit. When several clauses are stacked, each keeps this order.",
          "den som / det som = اللي (أي حد/أي حاجة): Den som har ett samvete kan inte rättfärdiga det (اللي عنده ضمير ميقدرش يبرر ده).\n\nvilket بترجع على الجملة كلها: Han kom inte, vilket förvånade alla (مجاش، وده فاجئ الكل).\n\nفي كل جملة تابعة، ظروف زي inte وaldrig وalltid بتيجي قبل الفعل: ... som aldrig har ljugit."),
 "exercises": [("___ som har ett samvete kan inte rättfärdiga det.", "Den", "den som"), ("Han kom inte, ___ förvånade alla.", "vilket", "vilket"),
               ("... som ___ har ljugit. (never)", "aldrig", "aldrig"), ("Frihet utan ansvar får ___.", "konsekvenser", "konsekvens")]},
        },
    },
    {
        "key": "u03",
        "pos": 4, "write_en": "a reply to a client who complains about a late delivery", "write_ar": "رد على عميل بيشتكي من تأخير الطلب",
        "words": """
negotiation | n | negotiation | مفاوضة | die Verhandlung, Verhandlungen | de onderhandeling, onderhandelingen | en förhandling, förhandlingar
client | n | client | عميل | der Kunde, Kunden | de klant, klanten | en klient, klienter
offer_n | n | offer, quote | عرض سعر | das Angebot, Angebote | de offerte, offertes | en offert, offerter
deadline | n | deadline | ميعاد التسليم | die Frist, Fristen | de deadline, deadlines | en tidsfrist, tidsfrister
delivery | n | delivery | توصيل | die Lieferung, Lieferungen | de levering, leveringen | en leverans, leveranser
invoice | n | invoice | فاتورة | die Rechnung, Rechnungen | de factuur, facturen | en faktura, fakturor
compromise | n | compromise | حل وسط | der Kompromiss, Kompromisse | het compromis, compromissen | en kompromiss, kompromisser
condition | n | condition (of contract) | شرط | die Bedingung, Bedingungen | de voorwaarde, voorwaarden | ett villkor, villkor
take_into_account | phr | to take into account | ياخد في الاعتبار | berücksichtigen | rekening houden met | ta hänsyn till
make_decision | phr | to make a decision | ياخد قرار | eine Entscheidung treffen | een beslissing nemen | fatta ett beslut
take_measures | phr | to take measures | ياخد إجراءات | Maßnahmen ergreifen | maatregelen nemen | vidta åtgärder
""",
        "sentences": """
We have to make a decision before the deadline. | لازم ناخد قرار قبل ميعاد التسليم. | Wir müssen vor Ablauf der Frist eine Entscheidung treffen. | We moeten voor de deadline een beslissing nemen. | Vi måste fatta ett beslut innan tidsfristen går ut.
We will take your wishes into account. | هناخد طلباتك في الاعتبار. | Wir werden Ihre Wünsche berücksichtigen. | We zullen rekening houden met uw wensen. | Vi kommer att ta hänsyn till era önskemål.
After long negotiations we found a compromise. | بعد مفاوضات طويلة لقينا حل وسط. | Nach langen Verhandlungen haben wir einen Kompromiss gefunden. | Na lange onderhandelingen hebben we een compromis gevonden. | Efter långa förhandlingar hittade vi en kompromiss.
""",
        "grammar": {
            "de": G(("Functional verb structures (Funktionsverbgefüge)", "التراكيب الفعلية الاسمية"),
                    ("Formal German often replaces a simple verb with noun + 'light' verb. The noun carries the meaning:\n- entscheiden → eine Entscheidung treffen\n- berücksichtigen → in Betracht ziehen\n- anwenden → zur Anwendung kommen\n- fragen → eine Frage stellen\n- handeln → Maßnahmen ergreifen\n- beeinflussen → Einfluss nehmen auf\n\nLearn them as fixed pairs: you cannot swap the verb.",
                     "الألماني الرسمي كتير بيبدّل فعل بسيط بـ اسم + فعل 'خفيف'. الاسم هو اللي شايل المعنى:\n- entscheiden ← eine Entscheidung treffen\n- berücksichtigen ← in Betracht ziehen\n- anwenden ← zur Anwendung kommen\n- fragen ← eine Frage stellen\n- handeln ← Maßnahmen ergreifen\n- beeinflussen ← Einfluss nehmen auf\n\nاحفظهم كأزواج ثابتة: ما ينفعش تغيّر الفعل."),
                    [("eine Entscheidung ___", "treffen", "treffen"), ("eine Frage ___", "stellen", "stellen"),
                     ("Maßnahmen ___", "ergreifen", "ergreifen"), ("in Betracht ___", "ziehen", "ziehen")]),
            "nl": G(("Fixed verb-noun combinations", "تراكيب فعل واسم ثابتة"),
                    ("Formal Dutch has many fixed noun + verb combinations:\n- beslissen → een beslissing nemen\n- vragen → een vraag stellen\n- rekening houden met (take into account)\n- maatregelen nemen / treffen\n- invloed uitoefenen op\n- in aanmerking komen voor (be eligible for)\n\nNote that Dutch uses nemen where German uses treffen: een beslissing nemen.",
                     "الهولندي الرسمي فيه تراكيب كتير ثابتة من اسم + فعل:\n- beslissen ← een beslissing nemen\n- vragen ← een vraag stellen\n- rekening houden met (ياخد في الاعتبار)\n- maatregelen nemen / treffen\n- invloed uitoefenen op\n- in aanmerking komen voor (يستحق / مؤهل لـ)\n\nلاحظ إن الهولندي بيستخدم nemen والألماني treffen: een beslissing nemen."),
                    [("een beslissing ___", "nemen", "nemen"), ("een vraag ___", "stellen", "stellen"),
                     ("rekening ___ met", "houden", "houden"), ("invloed ___ op", "uitoefenen", "uitoefenen")]),
            "sv": {"title": ("Verb + noun collocations", "تركيبات فعل + اسم"),
 "text": ("Formal Swedish uses fixed verb + noun pairs instead of a single verb: fatta ett beslut (make a decision), vidta åtgärder (take measures), ta hänsyn till (take into account), ställa krav (make demands), dra slutsatser (draw conclusions), komma överens (agree).\n\nThe verb is fixed: you fattar a decision, you never gör it.",
          "السويدي الرسمي بيستخدم أزواج ثابتة فعل + اسم بدل فعل واحد: fatta ett beslut (ياخد قرار)، vidta åtgärder (ياخد إجراءات)، ta hänsyn till (يراعي)، ställa krav (يحط شروط)، dra slutsatser (يستنتج)، komma överens (يتفقوا).\n\nالفعل ثابت: بتقول fatta ett beslut ومتقولش göra ett beslut."),
 "exercises": [("Vi måste ___ ett beslut. (make)", "fatta", "fatta ett beslut"), ("Vi kommer att ta ___ till era önskemål.", "hänsyn", "ta hänsyn till"),
               ("Regeringen ___ åtgärder. (take)", "vidtar", "vidta"), ("Efter långa förhandlingar hittade vi en ___.", "kompromiss", "kompromiss")]},
        },
    },
    {
        "key": "u04",
        "pos": 5, "write_en": "a news report about a decision of the European Parliament", "write_ar": "خبر عن قرار للبرلمان الأوروبي",
        "words": """
parliament | n | parliament | برلمان | das Parlament, Parlamente | het parlement, parlementen | ett parlament, parlament
policy | n | policy | سياسة | die Politik | het beleid | en policy, policyer
union | n | union | اتحاد | die Union, Unionen | de unie, unies | en union, unioner
member_state | n | member state | دولة عضو | der Mitgliedstaat, Mitgliedstaaten | de lidstaat, lidstaten | en medlemsstat, medlemsstater
legislation | n | legislation | تشريع | die Gesetzgebung | de wetgeving | en lagstiftning
spokesperson | n | spokesperson | متحدث رسمي | der Sprecher, Sprecher | de woordvoerder, woordvoerders | en talesperson, talespersoner
opposition | n | opposition | معارضة | die Opposition, Oppositionen | de oppositie, opposities | en opposition, oppositioner
majority | n | majority | أغلبية | die Mehrheit, Mehrheiten | de meerderheid, meerderheden | en majoritet, majoriteter
coalition | n | coalition | ائتلاف | die Koalition, Koalitionen | de coalitie, coalities | en koalition, koalitioner
reject | v | to reject | يرفض | ablehnen | verwerpen | förkasta
treaty | n | treaty | معاهدة | der Vertrag, Verträge | het verdrag, verdragen | ett fördrag, fördrag
""",
        "sentences": """
The spokesperson said the majority had rejected the law. | المتحدث الرسمي قال إن الأغلبية رفضت القانون. | Der Sprecher sagte, die Mehrheit habe das Gesetz abgelehnt. | De woordvoerder zei dat de meerderheid de wet had verworpen. | Talespersonen sa att majoriteten hade förkastat lagen.
Every member state must sign the treaty. | كل دولة عضو لازم تمضي على المعاهدة. | Jeder Mitgliedstaat muss den Vertrag unterzeichnen. | Elke lidstaat moet het verdrag ondertekenen. | Varje medlemsstat måste underteckna fördraget.
The coalition needs the opposition. | الائتلاف محتاج المعارضة. | Die Koalition braucht die Opposition. | De coalitie heeft de oppositie nodig. | Koalitionen behöver oppositionen.
""",
        "grammar": {
            "de": G(("Konjunktiv I in reporting", "Konjunktiv I في نقل الأخبار"),
                    ("Journalists keep a distance from what they report by using Konjunktiv I throughout, often without dass:\n- Der Sprecher sagte, die Mehrheit habe das Gesetz abgelehnt. Man werde weiter verhandeln.\n- Future: werde + infinitive: Die Union werde handeln.\n- Questions: ob / question word: Er fragte, ob das stimme.\n- Commands: sollen/mögen: Er forderte, man solle schneller handeln.\n\nReporting verbs: betonen, erklären, kritisieren, einräumen (admit), bestreiten (deny).",
                     "الصحفيين بيبعدوا نفسهم عن الكلام اللي بينقلوه باستخدام Konjunktiv I طول الوقت، وكتير من غير dass:\n- Der Sprecher sagte, die Mehrheit habe das Gesetz abgelehnt. Man werde weiter verhandeln.\n- المستقبل: werde + مصدر: Die Union werde handeln.\n- الأسئلة: ob / أداة سؤال: Er fragte, ob das stimme.\n- الأوامر: sollen/mögen: Er forderte, man solle schneller handeln.\n\nأفعال النقل: betonen، erklären، kritisieren، einräumen (يعترف)، bestreiten (ينكر)."),
                    [("Er sagte, die Mehrheit ___ das Gesetz abgelehnt. (haben)", "habe", "haben"), ("Man ___ weiter verhandeln. (werden, KI)", "werde", "werden"),
                     ("Er fragte, ob das ___. (stimmen, KI)", "stimme", "stimmen"), ("Er forderte, man ___ schneller handeln. (sollen, KI)", "solle", "sollen")]),
            "nl": G(("Reporting in the news", "نقل الكلام في الأخبار"),
                    ("Dutch news reports use dat-clauses, zou for unconfirmed claims, and a rich set of reporting verbs:\n- Volgens de woordvoerder heeft de meerderheid de wet verworpen.\n- De minister zou op de hoogte zijn geweest. (= reportedly knew)\n- verbs: benadrukken (stress), toegeven (admit), ontkennen (deny), stellen (state), verklaren\n\nzou + infinitive is the Dutch way to keep a distance, close to German Konjunktiv I.",
                     "الأخبار الهولندية بتستخدم جمل dat، وzou للادعاءات اللي مش متأكدة، وأفعال نقل كتير:\n- Volgens de woordvoerder heeft de meerderheid de wet verworpen.\n- De minister zou op de hoogte zijn geweest. (= بيقولوا إنه كان عارف)\n- أفعال: benadrukken (يأكّد)، toegeven (يعترف)، ontkennen (ينكر)، stellen (يقرر)، verklaren\n\nوzou + مصدر هي طريقة الهولندي عشان يبعد نفسه، قريبة من Konjunktiv I الألماني."),
                    [("De minister ___ op de hoogte zijn geweest. (reportedly)", "zou", "zullen"), ("___ de woordvoerder is dat niet waar. (according to)", "Volgens", "volgens"),
                     ("Hij ___ dat hij fouten had gemaakt. (admitted, toegeven)", "gaf", "toegeven"), ("Ze ___ alles. (denied, ontkennen)", "ontkende", "ontkennen")]),
            "sv": {"title": ("Reporting in the news", "النقل في الأخبار"),
 "text": ("News Swedish keeps distance with:\n\nenligt + source: Enligt talespersonen har majoriteten förkastat lagen.\nska ha + supine = reportedly: Ministern ska ha sagt att ...\nuppges / sägs + infinitive: Fem personer uppges vara skadade.\n\nReported statements use att and backshift: Hon sa att majoriteten hade förkastat lagen.",
          "الأخبار السويدي بتحافظ على المسافة بـ:\n\nenligt + المصدر: Enligt talespersonen har majoriteten förkastat lagen.\nska ha + supinum = بيقال إن: Ministern ska ha sagt att ... (الوزير بيقال إنه قال ...).\nuppges / sägs + مصدر: Fem personer uppges vara skadade (بيقال إن خمسة اتصابوا).\n\nوالكلام المنقول بـ att ورجوع الزمن: Hon sa att majoriteten hade förkastat lagen."),
 "exercises": [("___ talespersonen har lagen förkastats. (according to)", "Enligt", "enligt"), ("Ministern ska ___ sagt det.", "ha", "ska ha"),
               ("Fem personer ___ vara skadade. (are reported)", "uppges", "uppges"), ("Varje medlemsstat måste ___ fördraget. (sign)", "underteckna", "underteckna")]},
        },
    },
    {
        "key": "u05",
        "pos": 6, "write_en": "a popular science article on a health study", "write_ar": "مقال علمي مبسّط عن دراسة صحية",
        "words": """
evidence | n | evidence | دليل | der Nachweis, Nachweise | het bewijs, bewijzen | ett belägg, belägg
method | n | method | منهج | die Methode, Methoden | de methode, methodes | en metod, metoder
sample | n | sample (study) | عينة | die Stichprobe, Stichproben | de steekproef, steekproeven | ett urval, urval
correlation | n | correlation | ارتباط | der Zusammenhang, Zusammenhänge | het verband, verbanden | ett samband, samband
significant | adj | significant | ملحوظ | erheblich | aanzienlijk | betydande
presumably | adv | presumably | على الأرجح | vermutlich | vermoedelijk | antagligen
apparently | adv | apparently | على ما يبدو | anscheinend | blijkbaar | tydligen
tend_to | v | to tend to | يميل إلى | dazu neigen | geneigd zijn | tendera att
suggest_indicate | v | to suggest, indicate | يشير إلى | darauf hindeuten | erop wijzen | tyda på
assumption | n | assumption | افتراض | die Annahme, Annahmen | de aanname, aannames | ett antagande, antaganden
limitation | n | limitation | قصور | die Einschränkung, Einschränkungen | de beperking, beperkingen | en begränsning, begränsningar
""",
        "sentences": """
The results suggest a correlation. | النتايج بتشير إلى ارتباط. | Die Ergebnisse deuten auf einen Zusammenhang hin. | De resultaten wijzen op een verband. | Resultaten tyder på ett samband.
The sample was apparently too small. | العينة على ما يبدو كانت صغيرة أوي. | Die Stichprobe war anscheinend zu klein. | De steekproef was blijkbaar te klein. | Urvalet var tydligen för litet.
This is presumably not the only cause. | ده على الأرجح مش السبب الوحيد. | Das ist vermutlich nicht die einzige Ursache. | Dat is vermoedelijk niet de enige oorzaak. | Detta är antagligen inte den enda orsaken.
""",
        "grammar": {
            "de": G(("Hedging and stance", "التحفظ والموقف"),
                    ("Careful writers avoid absolute claims. German tools:\n- adverbs: vermutlich, wahrscheinlich, anscheinend, offenbar, möglicherweise\n- verbs: scheinen zu, darauf hindeuten, sich zeigen, lassen vermuten\n- Konjunktiv II: Das könnte bedeuten, dass ... Man müsste prüfen, ob ...\n- impersonal phrases: Es ist anzunehmen, dass ... Es lässt sich nicht ausschließen, dass ...",
                     "الكتّاب الحريصين بيبعدوا عن الأحكام المطلقة. أدوات الألماني:\n- ظروف: vermutlich، wahrscheinlich، anscheinend، offenbar، möglicherweise\n- أفعال: scheinen zu، darauf hindeuten، sich zeigen، lassen vermuten\n- Konjunktiv II: Das könnte bedeuten, dass ... Man müsste prüfen, ob ...\n- عبارات غير شخصية: Es ist anzunehmen, dass ... Es lässt sich nicht ausschließen, dass ..."),
                    [("Das ___ bedeuten, dass ... (KII, können)", "könnte", "können"), ("Die Ergebnisse deuten ___ einen Zusammenhang hin.", "auf", "auf"),
                     ("Es ist ___, dass ... (anzunehmen)", "anzunehmen", "annehmen"), ("Er ___ müde zu sein. (scheinen)", "scheint", "scheinen")]),
            "nl": G(("Hedging and stance", "التحفظ والموقف"),
                    ("Dutch hedging tools:\n- adverbs: vermoedelijk, waarschijnlijk, blijkbaar, kennelijk, mogelijk\n- verbs: lijken te, schijnen te, erop wijzen dat, doen vermoeden\n- zou/zouden: Dat zou kunnen betekenen dat ...\n- impersonal: Het is aannemelijk dat ... Het valt niet uit te sluiten dat ...",
                     "أدوات التحفظ في الهولندي:\n- ظروف: vermoedelijk، waarschijnlijk، blijkbaar، kennelijk، mogelijk\n- أفعال: lijken te، schijnen te، erop wijzen dat، doen vermoeden\n- zou/zouden: Dat zou kunnen betekenen dat ...\n- عبارات غير شخصية: Het is aannemelijk dat ... Het valt niet uit te sluiten dat ..."),
                    [("Dat ___ kunnen betekenen dat ...", "zou", "zullen"), ("De resultaten wijzen ___ een verband.", "op", "op"),
                     ("Het valt niet uit te ___ dat ...", "sluiten", "sluiten"), ("Hij ___ moe te zijn. (lijken)", "lijkt", "lijken")]),
            "sv": {"title": ("Hedging and stance", "التحفظ وإبداء الموقف"),
 "text": ("Careful writing avoids too strong claims: antagligen (presumably), tydligen (apparently), troligen (probably), torde (formal: is likely to), verkar / tycks (seems).\n\nResultaten tyder på ett samband (suggest). Det verkar som om urvalet var för litet.\n\nStance: Jag menar att ..., Enligt min mening ..., Det är rimligt att anta att ...",
          "الكتابة الحذرة بتتجنب الكلام القاطع: antagligen (على الأرجح)، tydligen (على ما يبدو)، troligen (غالبًا)، torde (رسمي: يُرجّح)، verkar / tycks (يبان).\n\nResultaten tyder på ett samband (النتايج بتشير لعلاقة). Det verkar som om urvalet var för litet.\n\nإبداء الرأي: Jag menar att ...، Enligt min mening ...، Det är rimligt att anta att ..."),
 "exercises": [("Resultaten ___ på ett samband. (suggest)", "tyder", "tyda på"), ("Urvalet var ___ för litet. (apparently)", "tydligen", "tydligen"),
               ("Det ___ som om urvalet var för litet. (seems)", "verkar", "verka"), ("Detta är ___ inte den enda orsaken. (presumably)", "antagligen", "antagligen")]},
        },
    },
    {
        "key": "u06",
        "pos": 7, "write_en": "a review of a film that uses an unusual style", "write_ar": "نقد لفيلم بأسلوب غير معتاد",
        "words": """
scene | n | scene | مشهد | die Szene, Szenen | de scène, scènes | en scen, scener
plot | n | plot | حبكة | die Handlung, Handlungen | de plot, plots | en handling, handlingar
narrator | n | narrator | راوي | der Erzähler, Erzähler | de verteller, vertellers | en berättare, berättare
protagonist | n | protagonist | بطل القصة | der Protagonist, Protagonisten | de hoofdpersoon, hoofdpersonen | en huvudperson, huvudpersoner
metaphor | n | metaphor | استعارة | die Metapher, Metaphern | de metafoor, metaforen | en metafor, metaforer
irony | n | irony | سخرية | die Ironie | de ironie | en ironi
tension | n | tension, suspense | توتر / تشويق | die Spannung, Spannungen | de spanning, spanningen | en spänning, spänningar
subtle | adj | subtle | خفي | subtil | subtiel | subtil
depict | v | to depict | يصوّر | darstellen | uitbeelden | skildra
director | n | film director | مخرج | der Regisseur, Regisseure | de regisseur, regisseurs | en regissör, regissörer
moving | adj | moving | مؤثر | ergreifend | ontroerend | gripande
""",
        "sentences": """
The director depicts the war with subtle irony. | المخرج بيصوّر الحرب بسخرية خفية. | Der Regisseur stellt den Krieg mit subtiler Ironie dar. | De regisseur beeldt de oorlog uit met subtiele ironie. | Regissören skildrar kriget med subtil ironi.
The tension rises from scene to scene. | التشويق بيزيد من مشهد لمشهد. | Die Spannung steigt von Szene zu Szene. | De spanning stijgt van scène tot scène. | Spänningen stiger från scen till scen.
The narrator is not the protagonist. | الراوي مش بطل القصة. | Der Erzähler ist nicht der Protagonist. | De verteller is niet de hoofdpersoon. | Berättaren är inte huvudpersonen.
""",
        "grammar": {
            "de": G(("Stylistic devices", "الأدوات البلاغية"),
                    ("To discuss style, name the device and its effect:\n- die Metapher: Das Leben ist eine Reise.\n- der Vergleich (simile): stark wie ein Bär\n- die Wiederholung / Anapher: Ich kam, ich sah, ich siegte.\n- die Ironie: saying the opposite of what is meant\n- die rhetorische Frage\n- word order for emphasis: Den Film habe ich nicht verstanden. (object first = focus)\n\nUseful verbs: Der Autor verwendet ..., um ... zu ...; Dadurch wird ... betont.",
                     "عشان تتكلم عن الأسلوب، سمّي الأداة وأثرها:\n- die Metapher: Das Leben ist eine Reise.\n- der Vergleich (تشبيه): stark wie ein Bär\n- die Wiederholung / Anapher: Ich kam, ich sah, ich siegte.\n- die Ironie: إنك تقول عكس اللي تقصده\n- die rhetorische Frage (سؤال بلاغي)\n- ترتيب الكلمات للتأكيد: Den Film habe ich nicht verstanden. (المفعول الأول = تركيز)\n\nأفعال مفيدة: Der Autor verwendet ..., um ... zu ...؛ Dadurch wird ... betont."),
                    [("stark ___ ein Bär (simile)", "wie", "wie"), ("Der Autor verwendet Ironie, ___ Kritik zu üben.", "um", "um"),
                     ("Dadurch ___ die Spannung betont. (passive)", "wird", "werden"), ("Das Leben ist eine Reise: eine ___", "Metapher", "Metapher")]),
            "nl": G(("Stylistic devices", "الأدوات البلاغية"),
                    ("Naming devices in Dutch:\n- de metafoor: Het leven is een reis.\n- de vergelijking: sterk als een beer\n- de herhaling / anafoor\n- de ironie, de retorische vraag\n- inversion for emphasis: Die film heb ik niet begrepen.\n\nUseful phrases: De schrijver gebruikt ... om ... te ...; Daardoor wordt ... benadrukt.",
                     "أسماء الأدوات بالهولندي:\n- de metafoor: Het leven is een reis.\n- de vergelijking (تشبيه): sterk als een beer\n- de herhaling / anafoor\n- de ironie، de retorische vraag\n- قلب الترتيب للتأكيد: Die film heb ik niet begrepen.\n\nعبارات مفيدة: De schrijver gebruikt ... om ... te ...؛ Daardoor wordt ... benadrukt."),
                    [("sterk ___ een beer (simile)", "als", "als"), ("De schrijver gebruikt ironie ___ kritiek te geven.", "om", "om"),
                     ("Daardoor ___ de spanning benadrukt.", "wordt", "worden"), ("Het leven is een reis: een ___", "metafoor", "metafoor")]),
            "sv": {"title": ("Stylistic devices", "الأدوات الأسلوبية"),
 "text": ("Swedish writers move words to the front for emphasis; the verb still comes second: Med subtil ironi skildrar regissören kriget.\n\nCommon devices: metafor (metaphor), liknelse (simile: som en ...), ironi, upprepning (repetition), kontrast.\n\nNarratives switch to the present for drama (historiskt presens): Plötsligt öppnas dörren.",
          "الكتّاب السويديين بيقدّموا كلمات للأول للتأكيد، والفعل برضه تاني: Med subtil ironi skildrar regissören kriget.\n\nأدوات مشهورة: metafor (استعارة)، liknelse (تشبيه: som en ...)، ironi، upprepning (تكرار)، kontrast.\n\nالحكي ساعات بيتحول للمضارع عشان الدراما: Plötsligt öppnas dörren (فجأة الباب بيتفتح)."),
 "exercises": [("Med subtil ironi ___ regissören kriget. (skildra)", "skildrar", "skildra"), ("Spänningen ___ från scen till scen. (stiga)", "stiger", "stiga"),
               ("Berättaren är inte ___. (the protagonist)", "huvudpersonen", "huvudperson"), ("Han var stark ___ en björn. (like)", "som", "som")]},
        },
    },
    {
        "key": "u07",
        "pos": 8, "write_en": "what home means to someone who lives between two countries", "write_ar": "يعني إيه وطن لحد عايش بين بلدين",
        "words": """
identity | n | identity | هوية | die Identität, Identitäten | de identiteit, identiteiten | en identitet, identiteter
belonging | n | belonging | انتماء | die Zugehörigkeit | het erbij horen | en tillhörighet
homeland | n | homeland | وطن | die Heimat | het vaderland | ett hemland, hemländer
integration | n | integration | اندماج | die Integration | de integratie | en integration
emigrate | v | to emigrate | يهاجر | auswandern | emigreren | utvandra
residence_permit | n | residence permit | إقامة | die Aufenthaltserlaubnis | de verblijfsvergunning, verblijfsvergunningen | ett uppehållstillstånd, uppehållstillstånd
diversity | n | diversity | تنوع | die Vielfalt | de diversiteit | en mångfald
homesickness | n | homesickness | حنين للوطن | das Heimweh | het heimwee | en hemlängtan
roots | n | roots | جذور | die Wurzel, Wurzeln | de wortel, wortels | en rot, rötter
whereas | conj | whereas | في حين إن | während | terwijl | medan
insofar_as | conj | insofar as | بقدر ما | insofern | voor zover | i den mån
""",
        "sentences": """
My roots are in Egypt, whereas my children feel Dutch. | جذوري في مصر، في حين إن ولادي حاسين إنهم هولنديين. | Meine Wurzeln liegen in Ägypten, während meine Kinder sich als Niederländer fühlen. | Mijn wortels liggen in Egypte, terwijl mijn kinderen zich Nederlands voelen. | Mina rötter finns i Egypten, medan mina barn känner sig som nederländare.
Homesickness is part of my identity. | الحنين للوطن جزء من هويتي. | Heimweh ist Teil meiner Identität. | Heimwee hoort bij mijn identiteit. | Hemlängtan är en del av min identitet.
Diversity enriches a society. | التنوع بيغني المجتمع. | Vielfalt bereichert eine Gesellschaft. | Diversiteit verrijkt een samenleving. | Mångfald berikar ett samhälle.
""",
        "grammar": {
            "de": G(("Advanced connectors", "أدوات ربط متقدمة"),
                    ("Precise connectors show exact logical relations:\n- während / wohingegen: contrast: Ich bleibe, wohingegen er auswandert.\n- insofern (als): to the extent that: Das stimmt insofern, als ...\n- sofern / vorausgesetzt, dass: provided that\n- indem: by (doing): Man lernt, indem man spricht.\n- geschweige denn: let alone\n- zumal / zumindest / allerdings / immerhin\n\nwährend, wohingegen, sofern and indem send the verb to the end.",
                     "أدوات الربط الدقيقة بتوضّح العلاقة المنطقية بالظبط:\n- während / wohingegen: مقارنة: Ich bleibe, wohingegen er auswandert.\n- insofern (als): بقدر ما: Das stimmt insofern, als ...\n- sofern / vorausgesetzt, dass: بشرط إن\n- indem: عن طريق: Man lernt, indem man spricht.\n- geschweige denn: ناهيك عن\n- zumal / zumindest / allerdings / immerhin\n\nwährend وwohingegen وsofern وindem بيبعتوا الفعل للآخر."),
                    [("Man lernt, ___ man spricht. (by)", "indem", "indem"), ("Ich bleibe, ___ er auswandert. (whereas)", "wohingegen", "wohingegen"),
                     ("Das stimmt insofern, ___ ...", "als", "als"), ("Er spricht kein Englisch, geschweige ___ Deutsch.", "denn", "denn")]),
            "nl": G(("Advanced connectors", "أدوات ربط متقدمة"),
                    ("Precise Dutch connectors:\n- terwijl / daarentegen: contrast: Ik blijf, terwijl hij emigreert.\n- voor zover: insofar as\n- mits / op voorwaarde dat: provided that\n- doordat / door te: by, because of: Je leert door te spreken.\n- laat staan: let alone\n- althans, overigens, immers\n\nterwijl, mits and doordat take subordinate word order.",
                     "أدوات ربط هولندية دقيقة:\n- terwijl / daarentegen: مقارنة: Ik blijf, terwijl hij emigreert.\n- voor zover: بقدر ما\n- mits / op voorwaarde dat: بشرط إن\n- doordat / door te: عن طريق، بسبب: Je leert door te spreken.\n- laat staan: ناهيك عن\n- althans، overigens، immers\n\nterwijl وmits وdoordat بياخدوا ترتيب الجملة الفرعية."),
                    [("Je leert door ___ spreken.", "te", "te"), ("Ik blijf, ___ hij emigreert. (whereas)", "terwijl", "terwijl"),
                     ("Ik kom, ___ het niet regent. (provided that)", "mits", "mits"), ("Hij spreekt geen Engels, laat ___ Nederlands.", "staan", "staan")]),
            "sv": {"title": ("Advanced connectors", "أدوات ربط متقدمة"),
 "text": ("medan = while, whereas: Mina rötter finns i Egypten, medan mina barn känner sig som nederländare.\n\ni den mån = insofar as: i den mån det är möjligt.\n\nsåvida inte = unless; emellertid = however (formal); varvid = whereupon; därmed = thereby.\n\nmedan, i den mån and såvida start subordinate clauses; emellertid and därmed are adverbs.",
          "medan = بينما: Mina rötter finns i Egypten, medan mina barn känner sig som nederländare.\n\ni den mån = بقدر ما: i den mån det är möjligt.\n\nsåvida inte = إلا إذا؛ emellertid = ومع ذلك (رسمي)؛ varvid = وعندها؛ därmed = وبكده.\n\nmedan وi den mån وsåvida بيبدأوا جمل تابعة، وemellertid وdärmed ظروف."),
 "exercises": [("Mina rötter finns i Egypten, ___ mina barn känner sig svenska. (whereas)", "medan", "medan"), ("i den ___ det är möjligt", "mån", "i den mån"),
               ("Mångfald ___ ett samhälle. (berika)", "berikar", "berika"), ("Vi kommer, ___ det inte regnar. (unless)", "såvida", "såvida inte")]},
        },
    },
    {
        "key": "u08",
        "pos": 10, "write_en": "a funny misunderstanding you had in a foreign language", "write_ar": "سوء فهم مضحك حصل لك في لغة أجنبية",
        "words": """
joke | n | joke | نكتة | der Witz, Witze | de grap, grappen | ett skämt, skämt
idiom | n | idiom | تعبير اصطلاحي | die Redewendung, Redewendungen | de uitdrukking, uitdrukkingen | ett idiomatiskt uttryck
pun | n | pun | تلاعب بالألفاظ | das Wortspiel, Wortspiele | de woordspeling, woordspelingen | en ordlek, ordlekar
sarcastic | adj | sarcastic | ساخر | sarkastisch | sarcastisch | sarkastisk
exaggerate | v | to exaggerate | يبالغ | übertreiben | overdrijven | överdriva
tease | v | to tease | يغلّس على / يهزر مع | necken | plagen | retas
laugh_at | v | to laugh at | يضحك على | auslachen | uitlachen | skratta åt
punchline | n | punchline | قفلة النكتة | die Pointe, Pointen | de clou, clous | en poäng, poänger
not_my_cup_of_tea | phr | not my cup of tea | مش بتاعي | nicht mein Ding | niet mijn ding | inte min grej
piece_of_cake | phr | a piece of cake | سهلة جدًا | ein Kinderspiel | een eitje | en barnlek
pull_someones_leg | phr | to pull someone's leg | يشتغل حد | jemanden auf den Arm nehmen | iemand voor de gek houden | driva med någon
""",
        "sentences": """
Are you pulling my leg? | إنت بتشتغلني؟ | Willst du mich auf den Arm nehmen? | Hou je me voor de gek? | Driver du med mig?
The exam was a piece of cake. | الامتحان كان سهل جدًا. | Die Prüfung war ein Kinderspiel. | Het examen was een eitje. | Tentan var en barnlek.
Opera is not my cup of tea. | الأوبرا مش بتاعتي. | Oper ist nicht mein Ding. | Opera is niet mijn ding. | Opera är inte min grej.
""",
        "grammar": {
            "de": G(("Idiomatic expressions", "التعبيرات الاصطلاحية"),
                    ("Idioms cannot be translated word for word. Learn them as whole chunks with their register:\n- Ich verstehe nur Bahnhof. (I don't understand a thing)\n- Das ist nicht mein Bier. (not my business)\n- Tomaten auf den Augen haben (to miss the obvious)\n- jemanden auf den Arm nehmen (pull someone's leg)\n- Daumen drücken (keep your fingers crossed)\n\nThe verb inside an idiom still conjugates and moves: Ich drücke dir die Daumen.",
                     "التعبيرات الاصطلاحية ما بتتترجمش كلمة كلمة. احفظها كقطعة واحدة مع مستواها:\n- Ich verstehe nur Bahnhof. (مش فاهم حاجة)\n- Das ist nicht mein Bier. (مش شغلي)\n- Tomaten auf den Augen haben (مش شايف الحاجة الواضحة)\n- jemanden auf den Arm nehmen (يشتغل حد)\n- Daumen drücken (يتمنى له الحظ)\n\nوالفعل جوه التعبير بيتصرّف ويتحرك عادي: Ich drücke dir die Daumen."),
                    [("Ich verstehe nur ___. (nothing)", "Bahnhof", "Bahnhof"), ("Ich drücke dir die ___.", "Daumen", "Daumen"),
                     ("Willst du mich auf den ___ nehmen?", "Arm", "Arm"), ("Das ist nicht mein ___. (not my business)", "Bier", "Bier")]),
            "nl": G(("Idiomatic expressions", "التعبيرات الاصطلاحية"),
                    ("Dutch idioms to learn as chunks:\n- Nu komt de aap uit de mouw. (now the truth comes out)\n- Dat is een eitje. (piece of cake)\n- iemand voor de gek houden (pull someone's leg)\n- de kat uit de boom kijken (wait and see)\n- duimen voor iemand (keep your fingers crossed)\n- Ik snap er geen bal van. (informal: I don't get it at all)",
                     "تعبيرات هولندية تحفظها كقطعة واحدة:\n- Nu komt de aap uit de mouw. (دلوقتي الحقيقة بانت)\n- Dat is een eitje. (سهلة جدًا)\n- iemand voor de gek houden (يشتغل حد)\n- de kat uit de boom kijken (يستنى ويشوف)\n- duimen voor iemand (يتمنى له الحظ)\n- Ik snap er geen bal van. (عامية: مش فاهم أي حاجة)"),
                    [("Nu komt de aap uit de ___.", "mouw", "mouw"), ("Dat is een ___. (easy)", "eitje", "eitje"),
                     ("Hou je me voor de ___?", "gek", "gek"), ("de kat uit de ___ kijken", "boom", "boom")]),
            "sv": {"title": ("Idiomatic expressions", "التعبيرات الاصطلاحية"),
 "text": ("Swedish idioms you will hear: driva med någon (pull someone's leg), en barnlek (a piece of cake), inte min grej (not my thing), det är ingen ko på isen (no need to worry, literally: there's no cow on the ice), ana ugglor i mossen (smell a rat, literally: sense owls in the bog), lagom (just the right amount).\n\nUse them in informal speech; avoid them in formal writing.",
          "تعبيرات سويدي هتسمعها: driva med någon (يهزر مع حد/يشتغله)، en barnlek (سهلة جدًا)، inte min grej (مش بتاعتي)، det är ingen ko på isen (مفيش داعي للقلق، حرفيًا: مفيش بقرة على التلج)، ana ugglor i mossen (يحس إن فيه حاجة غلط، حرفيًا: يحس بوم في المستنقع)، lagom (بالظبط على قد المطلوب).\n\nاستخدمها في الكلام العادي واتجنبها في الكتابة الرسمية."),
 "exercises": [("Driver du ___ mig?", "med", "driva med"), ("Tentan var en ___. (piece of cake)", "barnlek", "barnlek"),
               ("Opera är inte min ___.", "grej", "grej"), ("Det är ingen ko på ___.", "isen", "is")]},
        },
    },
    {
        "key": "u09",
        "pos": 9, "write_en": "should AI decide who gets a loan or a job", "write_ar": "هل الذكاء الاصطناعي المفروض يقرر مين ياخد قرض أو شغلانة",
        "words": """
artificial_intelligence | n | artificial intelligence | ذكاء اصطناعي | die künstliche Intelligenz | de kunstmatige intelligentie | en artificiell intelligens
robot | n | robot | روبوت | der Roboter, Roboter | de robot, robots | en robot, robotar
algorithm | n | algorithm | خوارزمية | der Algorithmus, Algorithmen | het algoritme, algoritmes | en algoritm, algoritmer
risk | n | risk | خطر | das Risiko, Risiken | het risico, risico's | en risk, risker
surveillance | n | surveillance | مراقبة | die Überwachung | het toezicht | en övervakning
automate | v | to automate | يميكن | automatisieren | automatiseren | automatisera
replace | v | to replace | يستبدل | ersetzen | vervangen | ersätta
transparent | adj | transparent | شفاف | transparent | transparant | transparent
bias | n | bias | تحيز | die Voreingenommenheit | de vooringenomenheid | en partiskhet
regulate | v | to regulate | ينظّم بقانون | regulieren | reguleren | reglera
accountable | adj | accountable | مسؤول (يتحاسب) | rechenschaftspflichtig | verantwoordelijk | ansvarig
""",
        "sentences": """
The decisions made by the algorithm must be transparent. | القرارات اللي بتاخدها الخوارزمية لازم تبقى شفافة. | Die vom Algorithmus getroffenen Entscheidungen müssen transparent sein. | De door het algoritme genomen beslissingen moeten transparant zijn. | Besluten som fattas av algoritmen måste vara transparenta.
Many jobs are being replaced by robots. | شغلانات كتير بتتبدل بروبوتات. | Viele Arbeitsplätze werden durch Roboter ersetzt. | Veel banen worden door robots vervangen. | Många jobb ersätts av robotar.
Artificial intelligence has to be regulated. | الذكاء الاصطناعي لازم يتنظّم بقانون. | Künstliche Intelligenz muss reguliert werden. | Kunstmatige intelligentie moet gereguleerd worden. | Artificiell intelligens måste regleras.
""",
        "grammar": {
            "de": G(("Advanced passive and participle constructions", "المبني للمجهول والـ Partizip المتقدم"),
                    ("Advanced passive forms:\n- with modals: muss reguliert werden; hätte geprüft werden müssen\n- state passive (sein): Die Daten sind gespeichert.\n- agents: von (person/agent) vs durch (means): durch Roboter ersetzt\n- participle attributes with agent: die vom Algorithmus getroffenen Entscheidungen\n- zu + Partizip I (must be done): die zu prüfenden Daten (= die Daten, die geprüft werden müssen)",
                     "صيغ مبني للمجهول متقدمة:\n- مع الأفعال الناقصة: muss reguliert werden؛ hätte geprüft werden müssen\n- مبني للمجهول للحالة (sein): Die Daten sind gespeichert.\n- الفاعل: von (شخص/فاعل) وdurch (وسيلة): durch Roboter ersetzt\n- صفات Partizip مع فاعل: die vom Algorithmus getroffenen Entscheidungen\n- zu + Partizip I (لازم يتعمل): die zu prüfenden Daten (= die Daten, die geprüft werden müssen)"),
                    [("KI muss reguliert ___.", "werden", "werden"), ("die vom Algorithmus ___ Entscheidungen (treffen)", "getroffenen", "treffen"),
                     ("Viele Jobs werden ___ Roboter ersetzt. (means)", "durch", "durch"), ("die zu ___ Daten (prüfen, must be checked)", "prüfenden", "prüfen")]),
            "nl": G(("Advanced passive constructions", "المبني للمجهول المتقدم"),
                    ("Advanced Dutch passive forms:\n- with modals: moet gereguleerd worden; had gecontroleerd moeten worden\n- worden (action) vs zijn (result): De gegevens worden opgeslagen. / zijn opgeslagen.\n- agent with door: door robots vervangen\n- participle attributes with agent: de door het algoritme genomen beslissingen\n- te + infinitive: de te controleren gegevens (= that must be checked)",
                     "صيغ مبني للمجهول هولندية متقدمة:\n- مع الأفعال الناقصة: moet gereguleerd worden؛ had gecontroleerd moeten worden\n- worden (فعل) وzijn (نتيجة): De gegevens worden opgeslagen. / zijn opgeslagen.\n- الفاعل بـ door: door robots vervangen\n- صفات بالـ participle مع فاعل: de door het algoritme genomen beslissingen\n- te + مصدر: de te controleren gegevens (= اللي لازم تتراجع)"),
                    [("KI moet gereguleerd ___.", "worden", "worden"), ("de door het algoritme ___ beslissingen (nemen)", "genomen", "nemen"),
                     ("Banen worden ___ robots vervangen.", "door", "door"), ("de ___ controleren gegevens (must be checked)", "te", "te")]),
            "sv": {"title": ("Advanced passive and participle constructions", "المجهول المتقدم وتركيبات اسم المفعول"),
 "text": ("Passive forms side by side: ersätts (is replaced), ersattes (was replaced), har ersatts (has been replaced), måste regleras (must be regulated), håller på att ersättas (is being replaced).\n\nA participle can replace a som-clause: besluten som fattas av algoritmen = de av algoritmen fattade besluten (very formal).\n\nbli + participle for a result: Många jobb har blivit ersatta av robotar.",
          "أشكال المجهول جنب بعض: ersätts (بيتبدل)، ersattes (اتبدل)، har ersatts (اتبدل)، måste regleras (لازم يتنظم)، håller på att ersättas (في طريقه إنه يتبدل).\n\nاسم المفعول ممكن ييجي بدل جملة som: besluten som fattas av algoritmen = de av algoritmen fattade besluten (رسمي جدًا).\n\nbli + اسم المفعول للنتيجة: Många jobb har blivit ersatta av robotar."),
 "exercises": [("Många jobb ___ av robotar. (ersätta, present passive)", "ersätts", "ersätta"), ("AI måste ___. (reglera, passive)", "regleras", "reglera"),
               ("Jobben har ___ av robotar. (ersätta, perfect passive)", "ersatts", "ersätta"), ("Besluten måste vara ___. (transparent)", "transparenta", "transparent")]},
        },
    },
    {
        "key": "u10",
        "pos": 11, "write_en": "differences you noticed between regions of one country", "write_ar": "فروق لاحظتها بين مناطق في نفس البلد",
        "words": """
austria | n | Austria | النمسا | Österreich | Oostenrijk | Österrike
switzerland | n | Switzerland | سويسرا | die Schweiz | Zwitserland | Schweiz
flanders | n | Flanders | فلاندرز | Flandern | Vlaanderen | Flandern
finland | n | Finland | فنلندا | Finnland | Finland | Finland
accent | n | accent | لكنة | der Akzent, Akzente | het accent, accenten | en brytning, brytningar
variety | n | variety (of a language) | نوع / صيغة | die Varietät, Varietäten | de variant, varianten | en varietet, varieteter
standard_language | n | standard language | اللغة الفصحى | die Standardsprache | de standaardtaal | ett standardspråk
pronunciation | n | pronunciation | نطق | die Aussprache | de uitspraak | ett uttal
region | n | region | منطقة | die Region, Regionen | de regio, regio's | en region, regioner
regional | adj | regional | إقليمي | regional | regionaal | regional
local | adj | local | محلي | einheimisch | plaatselijk | lokal
""",
        "sentences": """
In Austria people say Jänner instead of Januar. | في النمسا بيقولوا Jänner بدل Januar. | In Österreich sagt man Jänner statt Januar. | In Oostenrijk zegt men Jänner in plaats van Januar. | I Österrike säger man Jänner i stället för Januar.
In Flanders the pronunciation is softer. | في فلاندرز النطق أنعم. | In Flandern ist die Aussprache weicher. | In Vlaanderen is de uitspraak zachter. | I Flandern är uttalet mjukare.
In Finland people speak Swedish with a different melody. | في فنلندا بيتكلموا سويدي بلحن مختلف. | In Finnland spricht man Schwedisch mit einer anderen Melodie. | In Finland spreekt men Zweeds met een andere melodie. | I Finland pratar man svenska med en annan melodi.
""",
        "grammar": {
            "de": G(("Regional variation", "الاختلاف الإقليمي"),
                    ("German is a pluricentric language: Germany, Austria and Switzerland each have a standard.\n- Austria: Jänner (Januar), Paradeiser (Tomate), heuer (dieses Jahr), Sackerl (Tüte); perfect of sitzen/stehen/liegen with sein: Ich bin gesessen.\n- Switzerland: no ß (Strasse), Velo (Fahrrad), parkieren (parken), grüezi.\n- South Germany: Grüß Gott, Servus; north: Moin.",
                     "الألماني لغة ليها أكتر من مركز: ألمانيا والنمسا وسويسرا كل واحدة ليها فصحى.\n- النمسا: Jänner (Januar)، Paradeiser (Tomate)، heuer (dieses Jahr)، Sackerl (Tüte)؛ والماضي التام لـ sitzen/stehen/liegen بـ sein: Ich bin gesessen.\n- سويسرا: مفيش ß (Strasse)، Velo (Fahrrad)، parkieren (parken)، grüezi.\n- جنوب ألمانيا: Grüß Gott، Servus؛ والشمال: Moin."),
                    [("Austria: Januar → ___", "Jänner", "Januar"), ("Switzerland: Fahrrad → ___", "Velo", "Fahrrad"),
                     ("Austria: Ich ___ gesessen. (auxiliary)", "bin", "sein"), ("Switzerland: Straße → ___", "Strasse", "Straße")]),
            "nl": G(("Netherlands and Flanders", "هولندا وفلاندرز"),
                    ("Dutch has two main standards, Netherlands Dutch and Belgian Dutch (Flemish):\n- Flemish uses gij/ge in speech and the diminutive -ke: manneke.\n- vocabulary: NL pinnen / BE bankkaart gebruiken, NL leuk / BE plezant (fun), NL bellen / BE telefoneren, NL op dit moment / BE momenteel, BE goesting (= zin).\n- Flemish pronunciation has a soft g and less 'r' variation; Dutch in the north has a hard g.",
                     "الهولندي ليه فصحتين أساسيتين: هولندي هولندا وهولندي بلجيكا (الفلمنكي):\n- الفلمنكي بيستخدم gij/ge في الكلام والتصغير ‎-ke: manneke.\n- كلمات: NL pinnen / BE bankkaart gebruiken، NL leuk / BE plezant (لطيف)، NL bellen / BE telefoneren، BE goesting (= zin، رغبة).\n- النطق الفلمنكي فيه g ناعمة؛ والهولندي في الشمال فيه g خشنة."),
                    [("Flemish 'you' in speech: ___", "gij", "jij"), ("Flemish: leuk → ___", "plezant", "leuk"),
                     ("Flemish diminutive: man → mann___", "eke", "-tje"), ("Flemish: zin → ___", "goesting", "zin")]),
            "sv": {"title": ("Sweden, Finland and the dialects", "السويد وفنلندا واللهجات"),
 "text": ("Standard Swedish (rikssvenska) is based on the Stockholm area. In the south, Skåne has a uvular r (like French) and diphthongs: ja sounds like 'jau'. In Finland about 5% speak Swedish (finlandssvenska) with an even melody, fewer sj-sounds and some words from Finnish, like kiva (nice).\n\nThe sj-sound (sjö, skjorta) varies a lot by region. Norwegians and Danes can often understand Swedish; Norwegian is closest.",
          "السويدي الفصيح (rikssvenska) معتمد على منطقة ستوكهولم. في الجنوب، سكونه (Skåne) فيها r من الحلق (زي الفرنساوي) وحروف مزدوجة: ja بتتنطق «ياو». في فنلندا حوالي 5% بيتكلموا سويدي (finlandssvenska) بلحن مستوي وأصوات sj أقل، وبيستخدموا كلمات من الفنلندي زي kiva (حلو).\n\nصوت sj (sjö، skjorta) بيختلف كتير من منطقة لمنطقة. النرويجيين والدنماركيين غالبًا بيفهموا السويدي، والنرويجي هو الأقرب."),
 "exercises": [("I Finland pratar man svenska med en annan ___.", "melodi", "melodi"), ("I Skåne låter r som på ___. (French)", "franska", "franska"),
               ("Standardsvenska heter också ___.", "rikssvenska", "rikssvenska"), ("I Flandern är uttalet ___. (softer)", "mjukare", "mjuk")]},
        },
    },
    {
        "key": "u11",
        "pos": 2, "write_en": "the conclusion of a presentation on your favourite topic", "write_ar": "ختام عرض تقديمي عن موضوعك المفضل",
        "words": """
presentation | n | presentation | عرض تقديمي | die Präsentation, Präsentationen | de presentatie, presentaties | en presentation, presentationer
audience | n | audience | جمهور | das Publikum | het publiek | en publik
conclusion | n | conclusion | خاتمة | das Fazit, Fazits | de conclusie, conclusies | en slutsats, slutsatser
slide | n | slide (presentation) | شريحة | die Folie, Folien | de dia, dia's | en bild, bilder
emphasise | v | to emphasise | يأكّد على | hervorheben | benadrukken | betona
illustrate | v | to illustrate | يوضّح | veranschaulichen | illustreren | illustrera
refute | v | to refute | يفنّد | widerlegen | weerleggen | motbevisa
moreover | adv | moreover | علاوة على ذلك | darüber hinaus | bovendien | dessutom
first_of_all | phr | first of all | أولًا | zunächst | allereerst | först och främst
to_sum_up | phr | to sum up | باختصار | zusammenfassend | samenvattend | sammanfattningsvis
as_mentioned | phr | as mentioned | زي ما قلت | wie bereits erwähnt | zoals gezegd | som tidigare nämnts
""",
        "sentences": """
First of all I would like to thank the audience. | أولًا حابب أشكر الجمهور. | Zunächst möchte ich dem Publikum danken. | Allereerst wil ik het publiek bedanken. | Först och främst vill jag tacka publiken.
This slide illustrates the problem. | الشريحة دي بتوضّح المشكلة. | Diese Folie veranschaulicht das Problem. | Deze dia illustreert het probleem. | Den här bilden illustrerar problemet.
To sum up, I would like to emphasise three points. | باختصار، حابب أأكّد على تلات نقط. | Zusammenfassend möchte ich drei Punkte hervorheben. | Samenvattend wil ik drie punten benadrukken. | Sammanfattningsvis vill jag betona tre punkter.
""",
        "grammar": {
            "de": G(("Discourse markers", "علامات الخطاب"),
                    ("Discourse markers guide listeners through a talk:\n- opening: Zunächst möchte ich ... / Im Folgenden werde ich ...\n- moving on: Damit komme ich zum nächsten Punkt. / Kommen wir nun zu ...\n- referring back: Wie bereits erwähnt, ...\n- emphasising: Hervorzuheben ist, dass ... / Entscheidend ist ...\n- example: Nehmen wir zum Beispiel ...\n- closing: Zusammenfassend lässt sich sagen, dass ... / Vielen Dank für Ihre Aufmerksamkeit.",
                     "علامات الخطاب بتوجّه المستمعين خلال العرض:\n- البداية: Zunächst möchte ich ... / Im Folgenden werde ich ...\n- الانتقال: Damit komme ich zum nächsten Punkt. / Kommen wir nun zu ...\n- الرجوع لحاجة: Wie bereits erwähnt, ...\n- التأكيد: Hervorzuheben ist, dass ... / Entscheidend ist ...\n- مثال: Nehmen wir zum Beispiel ...\n- الختام: Zusammenfassend lässt sich sagen, dass ... / Vielen Dank für Ihre Aufmerksamkeit."),
                    [("Damit ___ ich zum nächsten Punkt.", "komme", "kommen"), ("Wie bereits ___, ...", "erwähnt", "erwähnen"),
                     ("Zusammenfassend ___ sich sagen, dass ...", "lässt", "lassen"), ("Vielen Dank für Ihre ___.", "Aufmerksamkeit", "Aufmerksamkeit")]),
            "nl": G(("Discourse markers", "علامات الخطاب"),
                    ("Signposts for a Dutch presentation:\n- opening: Allereerst wil ik ... / In deze presentatie ga ik ...\n- moving on: Dan kom ik nu bij het volgende punt.\n- referring back: Zoals gezegd, ... / Zoals ik al eerder zei, ...\n- emphasising: Belangrijk is dat ... / Ik wil benadrukken dat ...\n- example: Neem bijvoorbeeld ...\n- closing: Samenvattend kun je zeggen dat ... / Bedankt voor uw aandacht.",
                     "علامات لعرض تقديمي بالهولندي:\n- البداية: Allereerst wil ik ... / In deze presentatie ga ik ...\n- الانتقال: Dan kom ik nu bij het volgende punt.\n- الرجوع لحاجة: Zoals gezegd, ... / Zoals ik al eerder zei, ...\n- التأكيد: Belangrijk is dat ... / Ik wil benadrukken dat ...\n- مثال: Neem bijvoorbeeld ...\n- الختام: Samenvattend kun je zeggen dat ... / Bedankt voor uw aandacht."),
                    [("Dan ___ ik nu bij het volgende punt.", "kom", "komen"), ("Zoals ___, ... (as mentioned)", "gezegd", "zeggen"),
                     ("___ bijvoorbeeld ... (take)", "Neem", "nemen"), ("Bedankt voor uw ___.", "aandacht", "aandacht")]),
            "sv": {"title": ("Discourse markers in presentations", "علامات الكلام في العروض"),
 "text": ("Open: Först och främst vill jag tacka ... Jag ska tala om ...\nAdd: dessutom, vidare, för det andra.\nRefer back: som tidigare nämnts (as mentioned), som jag sa.\nReformulate: med andra ord, det vill säga (dvs.).\nClose: sammanfattningsvis, avslutningsvis, tack för att ni lyssnade.\n\nAll of them take first place, so the verb comes next: Sammanfattningsvis vill jag betona tre punkter.",
          "البداية: Först och främst vill jag tacka ... Jag ska tala om ...\nالإضافة: dessutom، vidare، för det andra.\nالرجوع لحاجة: som tidigare nämnts (زي ما اتقال)، som jag sa.\nإعادة الصياغة: med andra ord (بمعنى تاني)، det vill säga (dvs.).\nالختام: sammanfattningsvis، avslutningsvis، tack för att ni lyssnade.\n\nكلهم بياخدوا أول مكان، فالفعل بييجي بعدهم: Sammanfattningsvis vill jag betona tre punkter."),
 "exercises": [("Först och ___ vill jag tacka publiken.", "främst", "först och främst"), ("Sammanfattningsvis ___ jag betona tre punkter. (vilja)", "vill", "vilja"),
               ("Med ___ ord: det fungerar.", "andra", "med andra ord"), ("Den här bilden ___ problemet. (illustrate)", "illustrerar", "illustrera")]},
        },
    },
]
