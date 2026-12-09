"""B1: units 1-15 (unit 16 is the review and mock exam).

words:     concept | pos | English | Arabic | German | Dutch | Swedish
sentences: English | Arabic | German | Dutch | Swedish
"""

CAN_DO = [
    {"en": "Follow the main points of clear talk on familiar topics", "ar": "تفهم النقط الأساسية في كلام واضح عن مواضيع مألوفة"},
    {"en": "Deal with most situations while travelling and living abroad", "ar": "تتصرف في أغلب المواقف وإنت مسافر أو عايش برة"},
    {"en": "Give reasons and explanations for opinions and plans", "ar": "تدي أسباب وتوضيح لآرائك وخططك"},
]


def G(title, text, exercises, table=None):
    g = {"title": title, "text": text, "exercises": exercises}
    if table:
        g["table"] = table
    return g


UNITS = [
    {
        "key": "u01", "write_en": "how you learn best and a good teacher you remember", "write_ar": "إزاي بتتعلم أحسن ومدرس كويس فاكره",
        "words": """
education | n | education | تعليم | die Bildung | het onderwijs | en utbildning
university | n | university | جامعة | die Universität, Universitäten | de universiteit, universiteiten | ett universitet, universitet
course | n | course | كورس | der Kurs, Kurse | de cursus, cursussen | en kurs, kurser
exam | n | exam | امتحان | die Prüfung, Prüfungen | het examen, examens | en tenta, tentor
pass_exam | v | to pass (an exam) | ينجح | bestehen | slagen | klara
subject | n | subject (at school) | مادة | das Fach, Fächer | het vak, vakken | ett ämne, ämnen
knowledge | n | knowledge | معرفة | das Wissen | de kennis | en kunskap, kunskaper
understand | v | to understand | يفهم | verstehen | begrijpen | förstå
explain | v | to explain | يشرح | erklären | uitleggen | förklara
improve | v | to improve | يحسّن | verbessern | verbeteren | förbättra
ability | n | ability | قدرة | die Fähigkeit, Fähigkeiten | de vaardigheid, vaardigheden | förmågan, förmågorna
talent | n | talent | موهبة | das Talent, Talente | het talent, talenten | talangen, talangerna
effort | n | effort | مجهود | die Anstrengung, Anstrengungen | de inspanning, inspanningen | ansträngningen
progress | n | progress | تقدم | der Fortschritt | de vooruitgang | framstegen
motivation | n | motivation | دافع | die Motivation | de motivatie | motivationen
discipline | n | discipline | انضباط | die Disziplin | de discipline | disciplinen
curiosity | n | curiosity | فضول | die Neugier | de nieuwsgierigheid | nyfikenheten
attention | n | attention | انتباه | die Aufmerksamkeit | de aandacht | uppmärksamheten
strategy | n | strategy | استراتيجية | die Strategie, Strategien | de strategie, strategieën | strategin, strategierna
seminar | n | seminar | سيمنار | das Seminar, Seminare | het seminar, seminars | seminariet, seminarierna
tutor | n | tutor | مدرس خصوصي | der Tutor, Tutoren | de begeleider, begeleiders | handledaren
graduate | v | to graduate | يتخرج | absolvieren | afstuderen | ta examen
practical | adj | practical | عملي | praktisch | praktisch | praktisk
feedback | n | feedback | ملاحظات | die Rückmeldung, Rückmeldungen | de feedback | återkopplingen
patience | n | patience | صبر | die Geduld | het geduld | tålamodet
concentrate | v | to concentrate | يركز | sich konzentrieren | zich concentreren | koncentrera sig
memorise | v | to memorise | يحفظ | auswendig lernen | uit het hoofd leren | memorera
note_n | n | note | ملاحظة | die Notiz, Notizen | de notitie, notities | anteckningen
ambition | n | ambition | طموح | der Ehrgeiz | de ambitie, ambities | ambitionen
curriculum | n | syllabus | منهج | der Lehrplan, Lehrpläne | het lesprogramma, lesprogramma's | läroplanen
diploma | n | diploma | دبلومة | das Diplom, Diplome | het diploma, diploma's | diplomet
assessment | n | assessment | تقييم | die Bewertung, Bewertungen | de beoordeling, beoordelingen | bedömningen
essay | n | essay | مقال | der Aufsatz, Aufsätze | het opstel, opstellen | uppsatsen
library_card | n | library card | كارنيه مكتبة | der Bibliotheksausweis | de bibliotheekpas | bibliotekskortet
textbook | n | textbook | كتاب دراسي | das Lehrbuch, Lehrbücher | het leerboek, leerboeken | läroboken
vocabulary | n | vocabulary | مفردات | der Wortschatz | de woordenschat | ordförrådet
grammar_rule | n | grammar rule | قاعدة نحوية | die Grammatikregel, Grammatikregeln | de grammaticaregel | grammatikregeln
fluency | n | fluency | طلاقة | die Flüssigkeit | de vloeiendheid | flytet
translation | n | translation | ترجمة | die Übersetzung, Übersetzungen | de vertaling, vertalingen | översättningen
mistake_correct | v | to correct a mistake | يصحح غلطة | einen Fehler korrigieren | een fout verbeteren | rätta ett fel
revision | n | revision | مراجعة | die Wiederholung, Wiederholungen | de herhaling, herhalingen | repetitionen
deadline_study | n | submission deadline | موعد التسليم | die Abgabefrist, Abgabefristen | de inleverdatum | inlämningsdatumet
group_project | n | group project | مشروع جماعي | die Gruppenarbeit, Gruppenarbeiten | het groepswerk | grupparbetet
research_paper | n | research paper | بحث | die Hausarbeit, Hausarbeiten | de scriptie, scripties | uppsatsen
citation | n | source reference | مرجع | die Quellenangabe, Quellenangaben | de bronvermelding | källhänvisningen
plagiarism | n | plagiarism | سرقة علمية | das Plagiat, Plagiate | het plagiaat | plagiatet
distance_learning | n | distance learning | تعلم عن بعد | der Fernunterricht | het afstandsonderwijs | distansundervisningen
evening_class | n | evening class | حصة مسائية | der Abendkurs, Abendkurse | de avondcursus, avondcursussen | kvällskursen
level_test | n | placement test | اختبار تحديد مستوى | der Einstufungstest, Einstufungstests | de niveautest, niveautests | nivåtestet
progress_report | n | progress report | تقرير تقدم | der Fortschrittsbericht | het voortgangsverslag | framstegsrapporten
self_study | n | self-study | دراسة ذاتية | das Selbststudium | de zelfstudie | självstudierna
""",
        "sentences": """
Last year I passed the exam. | السنة اللي فاتت نجحت في الامتحان. | Letztes Jahr bestand ich die Prüfung. | Vorig jaar slaagde ik voor het examen. | Förra året klarade jag tentan.
The teacher explained the grammar very well. | المدرس شرح القواعد كويس جدًا. | Die Lehrerin erklärte die Grammatik sehr gut. | De lerares legde de grammatica heel goed uit. | Läraren förklarade grammatiken mycket bra.
I want to improve my knowledge. | عايز أحسّن معرفتي. | Ich möchte mein Wissen verbessern. | Ik wil mijn kennis verbeteren. | Jag vill förbättra mina kunskaper.
""",
        "grammar": {
            "de": G(("The Präteritum", "الماضي البسيط (Präteritum)"),
                    ("In writing and stories German uses the Präteritum. Regular verbs: stem + -te: ich erklärte, du erklärtest, er erklärte, wir erklärten. Irregular verbs change their vowel and have no ending for ich/er: gehen → ging, kommen → kam, bestehen → bestand, verstehen → verstand.\n\nModal verbs: konnte, musste, wollte, durfte, sollte.",
                     "في الكتابة والحكايات الألماني بيستخدم الـ Präteritum. الأفعال المنتظمة: الجذر + ‎-te: ich erklärte, du erklärtest, er erklärte, wir erklärten. والشاذة بيتغير حرفها المتحرك ومن غير نهاية مع ich/er: gehen ← ging، kommen ← kam، bestehen ← bestand، verstehen ← verstand.\n\nأفعال الوجه: konnte، musste، wollte، durfte، sollte."),
                    [("Die Lehrerin ___ die Grammatik. (erklären)", "erklärte", "erklären"), ("Letztes Jahr ___ ich die Prüfung. (bestehen)", "bestand", "bestehen"),
                     ("Wir ___ nach Hause. (gehen)", "gingen", "gehen"), ("Ich ___ nicht kommen. (können)", "konnte", "können")]),
            "nl": G(("The imperfectum (simple past)", "الماضي البسيط (imperfectum)"),
                    ("Regular verbs: stem + -te(n) or -de(n), by the same 't kofschip rule as the participle: werken → werkte, werkten; leren → leerde, leerden; uitleggen → legde uit.\n\nIrregular verbs change the vowel: gaan → ging, komen → kwam, begrijpen → begreep, slagen is regular (slaagde).\n\nDutch uses the perfect more in speech, the imperfectum in stories.",
                     "الأفعال المنتظمة: الجذر + ‎-te(n) أو ‎-de(n)، بنفس قاعدة 't kofschip: werken ← werkte، werkten؛ leren ← leerde، leerden؛ uitleggen ← legde uit.\n\nالشاذة بيتغير حرفها المتحرك: gaan ← ging، komen ← kwam، begrijpen ← begreep، وslagen منتظم (slaagde).\n\nالهولندي في الكلام بيستخدم الـ perfect أكتر، والـ imperfectum في الحكايات."),
                    [("Vorig jaar ___ ik voor het examen. (slagen)", "slaagde", "slagen"), ("De lerares ___ de grammatica uit. (uitleggen)", "legde", "uitleggen"),
                     ("Wij ___ naar huis. (gaan)", "gingen", "gaan"), ("Hij ___ het niet. (begrijpen)", "begreep", "begrijpen")]),
            "sv": {"title": ("Strong verbs in the past", "الأفعال القوية في الماضي"),
 "text": ("Most verbs are regular (förklara → förklarade, klara → klarade), but the common ones are strong and change their vowel: skriva → skrev → skrivit, förstå → förstod → förstått, ta → tog → tagit, se → såg → sett, finnas → fanns.\n\nLearn them in threes: infinitive, past, supine. The past is used for stories and finished time: Förra året klarade jag tentan.\n\nförra året = last year, nästa år = next year.",
          "أغلب الأفعال منتظمة (förklara ← förklarade، klara ← klarade)، بس الأفعال المشهورة قوية وبيتغير حرفها: skriva ← skrev ← skrivit، förstå ← förstod ← förstått، ta ← tog ← tagit، se ← såg ← sett، finnas ← fanns.\n\nاحفظهم تلاتة تلاتة: المصدر، الماضي، والـ supinum. والماضي بنستخدمه للحكايات والوقت اللي خلص: Förra året klarade jag tentan (السنة اللي فاتت نجحت في الامتحان).\n\nförra året = السنة اللي فاتت، nästa år = السنة الجاية."),
 "exercises": [("Läraren ___ grammatiken bra. (förklara)", "förklarade", "förklara"), ("Jag ___ inte frågan. (förstå)", "förstod", "förstå"),
               ("Hon ___ ett mejl i går. (skriva)", "skrev", "skriva"), ("Vi ___ bussen till skolan. (ta)", "tog", "ta")],
 "table": [["infinitive", "past", "supine"], ["skriva", "skrev", "skrivit"], ["förstå", "förstod", "förstått"], ["ta", "tog", "tagit"], ["se", "såg", "sett"]]},
        },
    },
    {
        "key": "u02", "write_en": "an application email for a job you would like", "write_ar": "إيميل تقديم على شغلانة نفسك فيها",
        "words": """
application | n | application | طلب تقديم | die Bewerbung, Bewerbungen | de sollicitatie, sollicitaties | en ansökan, ansökningar
apply | v | to apply | يقدّم على | sich bewerben | solliciteren | söka
cv | n | CV | سي في | der Lebenslauf, Lebensläufe | het cv, cv's | ett cv, cv:n
experience | n | experience | خبرة | die Erfahrung, Erfahrungen | de ervaring, ervaringen | en erfarenhet, erfarenheter
interview | n | job interview | انترفيو | das Vorstellungsgespräch, Vorstellungsgespräche | het sollicitatiegesprek, sollicitatiegesprekken | en anställningsintervju, anställningsintervjuer
position | n | position, post | وظيفة | die Stelle, Stellen | de functie, functies | en tjänst, tjänster
skill | n | skill | مهارة | die Fähigkeit, Fähigkeiten | de vaardigheid, vaardigheden | en färdighet, färdigheter
employer | n | employer | صاحب الشغل | der Arbeitgeber, Arbeitgeber | de werkgever, werkgevers | en arbetsgivare, arbetsgivare
unemployed | adj | unemployed | عاطل | arbeitslos | werkloos | arbetslös
qualification | n | qualification | مؤهل | die Qualifikation, Qualifikationen | de kwalificatie, kwalificaties | kvalifikationen
requirement | n | requirement | شرط | die Voraussetzung, Voraussetzungen | de vereiste, vereisten | förutsättningen
workload | n | workload | حجم الشغل | die Arbeitsbelastung | de werkdruk | arbetsbelastningen
experience_job | n | work experience | خبرة عمل | die Berufserfahrung | de werkervaring | arbetserfarenheten
salary_negotiation | n | salary negotiation | تفاوض على المرتب | die Gehaltsverhandlung, Gehaltsverhandlungen | de salarisonderhandeling | löneförhandlingen
contract_type | n | permanent contract | عقد دائم | der unbefristete Vertrag | het vaste contract | den tillsvidareanställning
overtime_pay | n | overtime pay | أجر إضافي | die Überstundenvergütung | de overwerkvergoeding | övertidsersättningen
training_on_job | n | further training | تدريب إضافي | die Fortbildung, Fortbildungen | de bijscholing, bijscholingen | vidareutbildningen
ambition_job | n | career goal | هدف مهني | das Berufsziel, Berufsziele | het loopbaandoel, loopbaandoelen | karriärmålet
candidate | n | candidate | متقدم للوظيفة | der Bewerber, Bewerber | de kandidaat, kandidaten | kandidaten, kandidaterna
feedback_work | n | performance review | تقييم أداء | die Leistungsbeurteilung | de functioneringsgesprek | medarbetarsamtalet
unemployed | adj | unemployed | عاطل | arbeitslos | werkloos | arbetslös
freelance | adj | freelance | فريلانس | freiberuflich | freelance | frilans
shortlist | n | shortlist | قائمة مختصرة | die Auswahlliste, Auswahllisten | de shortlist, shortlists | slutlistan
reference_letter | n | reference letter | خطاب توصية | das Empfehlungsschreiben | de aanbevelingsbrief | rekommendationsbrevet
job_advert | n | job advert | إعلان وظيفة | die Stellenanzeige, Stellenanzeigen | de vacature, vacatures | platsannonsen
part_time_job | n | part-time job | شغل جزء من الوقت | die Teilzeitstelle, Teilzeitstellen | de deeltijdbaan, deeltijdbanen | deltidsjobbet
full_time_job | n | full-time job | شغل كامل الوقت | die Vollzeitstelle, Vollzeitstellen | de fulltimebaan, fulltimebanen | heltidsjobbet
home_office | n | working from home | شغل من البيت | das Homeoffice | het thuiswerken | distansarbetet
supervisor | n | supervisor | مشرف | der Vorgesetzte, Vorgesetzten | de leidinggevende, leidinggevenden | chefen
agenda | n | agenda | جدول أعمال | die Tagesordnung, Tagesordnungen | de agenda, agenda's | dagordningen
minute_taking | n | minutes | محضر اجتماع | das Protokoll, Protokolle | de notulen | protokollet
performance | n | performance | أداء | die Leistung, Leistungen | de prestatie, prestaties | prestationen
strike_n | n | strike | إضراب | der Streik, Streiks | de staking, stakingen | strejken
holiday_entitlement | n | holiday entitlement | رصيد الإجازات | der Urlaubsanspruch | de vakantiedagen | semesterdagarna
maternity_leave | n | parental leave | إجازة وضع | die Elternzeit | het ouderschapsverlof | föräldraledigheten
workplace | n | workplace | مكان العمل | der Arbeitsplatz, Arbeitsplätze | de werkplek, werkplekken | arbetsplatsen
safety_at_work | n | safety at work | سلامة العمل | die Arbeitssicherheit | de veiligheid op het werk | arbetssäkerheten
""",
        "sentences": """
I am applying for a job that suits me. | بقدّم على شغلانة تناسبني. | Ich bewerbe mich um eine Stelle, die zu mir passt. | Ik solliciteer naar een functie die bij me past. | Jag söker en tjänst som passar mig.
The man who interviewed me was very friendly. | الراجل اللي عمل معايا الانترفيو كان لطيف جدًا. | Der Mann, der mich interviewt hat, war sehr freundlich. | De man die me interviewde, was heel vriendelijk. | Mannen som intervjuade mig var mycket vänlig.
This is the contract that I signed. | ده العقد اللي مضيته. | Das ist der Vertrag, den ich unterschrieben habe. | Dit is het contract dat ik heb ondertekend. | Det här är kontraktet som jag skrev under.
""",
        "grammar": {
            "de": G(("Relative clauses (nominative, accusative)", "الجمل الموصولة (فاعل ومفعول)"),
                    ("A relative clause describes a noun and sends the verb to the end. The relative pronoun has the gender of the noun and the case of its role in the clause.\n\nNominative: der, die, das, die (pl.): Der Mann, der mich interviewt hat, ... Accusative: den, die, das, die: Der Vertrag, den ich unterschrieben habe, ...",
                     "الجملة الموصولة بتوصف اسم وبتبعت الفعل للآخر. ضمير الوصل بياخد جنس الاسم وحالته من دوره في الجملة.\n\nفاعل: der, die, das, die (جمع): Der Mann, der mich interviewt hat, ... ومفعول: den, die, das, die: Der Vertrag, den ich unterschrieben habe, ..."),
                    [("Der Mann, ___ mich interviewt hat, war nett.", "der", "der"), ("Der Vertrag, ___ ich unterschrieben habe, ...", "den", "der"),
                     ("Die Stelle, ___ zu mir passt, ...", "die", "die"), ("Das Gespräch, ___ ich hatte, war gut.", "das", "das")],
                    [["", "masc.", "fem.", "neut.", "plural"], ["nominative", "der", "die", "das", "die"], ["accusative", "den", "die", "das", "die"]]),
            "nl": G(("Relative clauses with die and dat", "الجمل الموصولة بـ die وdat"),
                    ("Dutch relative pronouns: die for de-words and all plurals, dat for het-words. The verb goes to the end: De man die me interviewde, ... Het contract dat ik heb ondertekend, ...\n\nThere is no case change: die/dat is the same as subject or object. After a preposition, use wie for people: de collega met wie ik werk.",
                     "ضماير الوصل في الهولندي: die لكلمات de وكل الجمع، وdat لكلمات het. والفعل بيروح للآخر: De man die me interviewde, ... Het contract dat ik heb ondertekend, ...\n\nمفيش تغيير بالحالة: die/dat زي ما هي فاعل أو مفعول. وبعد حرف جر استخدم wie للأشخاص: de collega met wie ik werk."),
                    [("De man ___ me interviewde, was aardig.", "die", "die / dat"), ("Het contract ___ ik heb ondertekend.", "dat", "die / dat"),
                     ("De functies ___ ik zoek, ...", "die", "die / dat"), ("De collega met ___ ik werk.", "wie", "wie")]),
            "sv": {"title": ("Relative clauses with som", "جمل الصلة بـ som"),
 "text": ("som = who, which, that, for people and things alike: en tjänst som passar mig, mannen som intervjuade mig.\n\nWhen som is the object it can be left out: kontraktet (som) jag skrev under. When it is the subject it must stay: mannen som intervjuade mig.\n\nIn the relative clause inte goes before the verb: en kurs som inte är dyr.",
          "som = اللي، للأشخاص والحاجات: en tjänst som passar mig (وظيفة تناسبني)، mannen som intervjuade mig (الراجل اللي عمل معايا الإنترفيو).\n\nلما som تبقى مفعول ممكن تتشال: kontraktet (som) jag skrev under (العقد اللي مضيته). ولما تبقى فاعل لازم تفضل.\n\nفي جملة الصلة inte بتيجي قبل الفعل: en kurs som inte är dyr."),
 "exercises": [("Jag söker en tjänst ___ passar mig.", "som", "som"), ("Mannen som ___ mig var vänlig. (intervjua, past)", "intervjuade", "intervjua"),
               ("Det är kontraktet som jag ___ under. (skriva, past)", "skrev", "skriva"), ("En kurs som ___ är dyr. (not)", "inte", "inte")]},
        },
    },
    {
        "key": "u03", "write_en": "rules for living together in a shared flat", "write_ar": "قواعد للعيشة في شقة مشتركة",
        "words": """
flatmate | n | flatmate | شريك في السكن | der Mitbewohner, Mitbewohner | de huisgenoot, huisgenoten | en rumskamrat, rumskamrater
rule | n | rule | قاعدة | die Regel, Regeln | de regel, regels | en regel, regler
noise | n | noise | دوشة | der Lärm | het lawaai | ett oväsen
clean | v | to clean | ينضّف | putzen | schoonmaken | städa
rubbish | n | rubbish | زبالة | der Müll | het afval | sopor
share | v | to share | يشارك، يقسم | teilen | delen | dela
respect | v | to respect | يحترم | respektieren | respecteren | respektera
complain | v | to complain | يشتكي | sich beschweren | klagen | klaga
conflict | n | conflict | خلاف | der Konflikt, Konflikte | het conflict, conflicten | en konflikt, konflikter
let | v | to let, to have (something done) | يخلّي | lassen | laten | låta
flatmate | n | flatmate | شريك في الشقة | der Mitbewohner, Mitbewohner | de huisgenoot, huisgenoten | rumskamraten
house_rule | n | house rule | قاعدة في الشقة | die Hausordnung, Hausordnungen | het huisreglement, huisreglementen | ordningsregeln
tidy | adj | tidy | مرتب | ordentlich | netjes | städad
rent_share | n | share of the rent | نصيب الإيجار | der Mietanteil, Mietanteile | het deel van de huur | hyresandelen
internet_contract | n | internet contract | عقد إنترنت | der Internetvertrag, Internetverträge | het internetcontract | internetavtalet
chore | n | chore | شغل البيت | die Hausarbeit, Hausarbeiten | het huishoudelijk werk | hushållssysslan
share_v | v | to share | يتشارك | teilen | delen | dela
argue_flat | v | to argue about | يتخانق على | sich streiten über | ruziemaken over | gräla om
tolerance | n | tolerance | تسامح | die Toleranz | de tolerantie | toleransen
guest_visit | n | visitor | زائر | der Besuch, Besuche | het bezoek, bezoeken | besöket, besöken
quiet_hours | n | quiet hours | ساعات الهدوء | die Ruhezeiten | de stille uren | tysta timmarna
repair_request | n | repair request | طلب إصلاح | die Reparaturmeldung, Reparaturmeldungen | de reparatieaanvraag | reparationsanmälan
sublet | v | to sublet | يؤجر من الباطن | untervermieten | onderverhuren | hyra ut i andra hand
heating_bill | n | heating bill | فاتورة تدفئة | die Heizkostenrechnung | de verwarmingsrekening | värmekostnaden
waste_separation | n | waste separation | فصل الزبالة | die Mülltrennung | de afvalscheiding | avfallssorteringen
household | n | household | بيت وأسرة | der Haushalt, Haushalte | het huishouden, huishoudens | hushållet
responsibility_share | n | shared responsibility | مسؤولية مشتركة | die gemeinsame Verantwortung | de gedeelde verantwoordelijkheid | det gemensamma ansvaret
neighbourly_help | n | help from neighbours | مساعدة الجيران | die Nachbarschaftshilfe | de burenhulp | grannhjälpen
shared_kitchen | n | shared kitchen | مطبخ مشترك | die Gemeinschaftsküche, Gemeinschaftsküchen | de gedeelde keuken | det gemensamma köket
house_meeting | n | house meeting | اجتماع سكان | die Hausversammlung, Hausversammlungen | de bewonersvergadering | husmötet
smoking_rule | n | smoking rule | قاعدة التدخين | das Rauchverbot | het rookverbod | rökförbudet
pet_rule | n | pet rule | قاعدة الحيوانات | die Haustierregel | de huisdierenregel | husdjursregeln
key_handover | n | key handover | تسليم المفاتيح | die Schlüsselübergabe, Schlüsselübergaben | de sleuteloverdracht | nyckelöverlämningen
moving_box | n | moving box | كرتونة نقل | der Umzugskarton, Umzugskartons | de verhuisdoos, verhuisdozen | flyttkartongen
furniture_assembly | n | assembling furniture | تركيب أثاث | der Möbelaufbau | het in elkaar zetten van meubels | möbelmonteringen
laundry_room | n | laundry room | غرفة غسيل | der Waschraum, Waschräume | de wasruimte, wasruimtes | tvättstugan
bin_day | n | bin day | يوم الزبالة | der Müllabfuhrtag | de ophaaldag van het afval | sophämtningsdagen
balcony_use | n | balcony use | استخدام البلكونة | die Balkonnutzung | het gebruik van het balkon | balkonganvändningen
noise_complaint | n | noise complaint | شكوى ضوضاء | die Lärmbeschwerde, Lärmbeschwerden | de geluidsoverlastklacht | bullerstörningen
rent_increase | n | rent increase | زيادة الإيجار | die Mieterhöhung, Mieterhöhungen | de huurverhoging, huurverhogingen | hyreshöjningen
termination_notice | n | notice to quit | إخطار إخلاء | die Kündigung der Wohnung | de opzegging van de huur | uppsägningen av lägenheten
inventory | n | inventory | جرد | das Übergabeprotokoll, Übergabeprotokolle | de inspectielijst | besiktningsprotokollet
damage_report | n | damage report | تقرير ضرر | die Schadensmeldung, Schadensmeldungen | de schademelding | skaderapporten
co_tenant | n | co-tenant | ساكن معاك | der Mitmieter, Mitmieter | de medehuurder, medehuurders | medhyresgästen
shared_cost | n | shared cost | تكلفة مشتركة | die gemeinsamen Kosten | de gedeelde kosten | den delade kostnaden
clean_schedule | n | cleaning rota | جدول تنظيف | der Putzplan, Putzpläne | het schoonmaakschema | städschemat
visitor_rule | n | visitor rule | قاعدة الزوار | die Besuchsregel, Besuchsregeln | de bezoekregel | besöksregeln
conflict_mediate | v | to mediate | يتوسط | vermitteln | bemiddelen | medla
neighbourly | adj | considerate | مراعي | rücksichtsvoll | attent | hänsynsfull
consideration | n | consideration | مراعاة | die Rücksicht | de consideratie | hänsynen
room_size | n | room size | مساحة الأوضة | die Zimmergröße, Zimmergrößen | de kamergrootte | rumsstorleken
""",
        "sentences": """
That is the flatmate with whom I share the kitchen. | ده الشريك اللي بقسم معاه المطبخ. | Das ist der Mitbewohner, mit dem ich die Küche teile. | Dat is de huisgenoot met wie ik de keuken deel. | Det är rumskamraten som jag delar köket med.
I am having my bike repaired. | بصلّح العجلة (عند حد). | Ich lasse mein Fahrrad reparieren. | Ik laat mijn fiets repareren. | Jag låter reparera min cykel.
The neighbours complain about the noise. | الجيران بيشتكوا من الدوشة. | Die Nachbarn beschweren sich über den Lärm. | De buren klagen over het lawaai. | Grannarna klagar på oväsendet.
""",
        "grammar": {
            "de": G(("Relative clauses with prepositions; lassen", "الجمل الموصولة مع حروف الجر؛ lassen"),
                    ("When the relative pronoun follows a preposition, the preposition decides the case: der Mitbewohner, mit dem ich die Küche teile (mit + dative); die Wohnung, in der ich wohne.\n\nlassen = to let, or to have something done: Ich lasse mein Fahrrad reparieren (someone else repairs it). Lass mich in Ruhe! = Leave me alone.",
                     "لما ضمير الوصل ييجي بعد حرف جر، حرف الجر هو اللي بيحدد الحالة: der Mitbewohner, mit dem ich die Küche teile (mit + داتيف)؛ die Wohnung, in der ich wohne.\n\nlassen = يخلّي، أو يخلّي حد يعمل حاجة: Ich lasse mein Fahrrad reparieren (حد تاني بيصلحها). Lass mich in Ruhe! = سيبني في حالي."),
                    [("Der Mitbewohner, mit ___ ich wohne.", "dem", "der"), ("Die Wohnung, in ___ ich wohne.", "der", "die"),
                     ("Ich ___ mein Fahrrad reparieren.", "lasse", "lassen"), ("Die Nachbarn beschweren ___ über den Lärm.", "sich", "sich")]),
            "nl": G(("Prepositions in relative clauses; laten", "حروف الجر في الجمل الموصولة؛ laten"),
                    ("With people: preposition + wie: de huisgenoot met wie ik deel. With things: waar + preposition: het huis waarin ik woon, de regels waarover we praten.\n\nlaten = to let or have done: Ik laat mijn fiets repareren. Laat me met rust! = Leave me alone.\n\nklagen over = to complain about.",
                     "مع الأشخاص: حرف الجر + wie: de huisgenoot met wie ik deel. ومع الحاجات: waar + حرف الجر: het huis waarin ik woon، de regels waarover we praten.\n\nlaten = يخلّي أو يخلّي حد يعمل: Ik laat mijn fiets repareren. Laat me met rust! = سيبني في حالي.\n\nklagen over = يشتكي من."),
                    [("De huisgenoot met ___ ik de keuken deel.", "wie", "wie"), ("Het huis ___ ik woon. (in which)", "waarin", "waar + in"),
                     ("Ik ___ mijn fiets repareren.", "laat", "laten"), ("De buren klagen ___ het lawaai.", "over", "over")]),
            "sv": {"title": ("Prepositions at the end; låta", "حرف الجر في الآخر؛ låta"),
 "text": ("In a som-clause the preposition goes to the end: rumskamraten som jag delar köket med (the flatmate I share the kitchen with). Questions do the same: Vem bor du med?\n\nlåta + infinitive = let, or have something done: Låt mig tänka. Jag låter reparera cykeln.\n\nklaga på = complain about: Grannarna klagar på oväsendet.",
          "في جملة som حرف الجر بيروح للآخر: rumskamraten som jag delar köket med (شريك السكن اللي بشاركه المطبخ). والسؤال نفس الكلام: Vem bor du med? (ساكن مع مين؟)\n\nlåta + مصدر = يخلّي، أو يخلّي حد يعمل حاجة: Låt mig tänka (خليني أفكر). Jag låter reparera cykeln (بخليهم يصلحوا العجلة).\n\nklaga på = يشتكي من: Grannarna klagar på oväsendet."),
 "exercises": [("Det är rumskamraten som jag delar köket ___.", "med", "med"), ("___ mig tänka. (let)", "Låt", "låta"),
               ("Grannarna klagar ___ oväsendet.", "på", "klaga på"), ("Vem bor du ___?", "med", "med")]},
        },
    },
    {
        "key": "u04", "write_en": "what you spend money on and how you save", "write_ar": "بتصرف فلوسك على إيه وبتحوّش إزاي",
        "words": """
spend | v | to spend (money) | يصرف | ausgeben | uitgeven | lägga ut
save | v | to save (money) | يحوّش | sparen | sparen | spara
account | n | bank account | حساب بنكي | das Konto, Konten | de rekening, rekeningen | ett bankkonto, bankkonton
debt | n | debt | دين | die Schulden | de schuld, schulden | en skuld, skulder
receipt | n | receipt | إيصال | die Quittung, Quittungen | de bon, bonnen | ett kvitto, kvitton
exchange | v | to exchange (goods) | يبدّل، يرجّع | umtauschen | ruilen | byta
expensive_b1 | adj | costly, valuable | قيّم، غالي | wertvoll | waardevol | värdefull
budget | n | budget | ميزانية | der Haushaltsplan, Haushaltspläne | het budget, budgetten | budgeten
expense | n | expense | مصروف | die Ausgabe, Ausgaben | de uitgave, uitgaven | utgiften, utgifterna
debt | n | debt | دين | die Schulden | de schuld, schulden | skulden, skulderna
interest_rate | n | interest rate | سعر فايدة | der Zinssatz, Zinssätze | de rente, rentes | räntan, räntorna
instalment | n | instalment | قسط | die Rate, Raten | de termijn, termijnen | avbetalningen
account_bank | n | bank account | حساب بنكي | das Bankkonto, Bankkonten | de bankrekening, bankrekeningen | bankkontot
transfer_money | v | to transfer money | يحوّل فلوس | überweisen | overmaken | överföra
withdraw | v | to withdraw cash | يسحب كاش | abheben | opnemen | ta ut
exchange_currency | v | to exchange currency | يصرف عملة | Geld wechseln | geld wisselen | växla pengar
bargain | n | bargain | حاجة رخيصة | das Schnäppchen, Schnäppchen | de koopje, koopjes | fyndet
expensive_habit | n | expensive habit | عادة مكلفة | die teure Gewohnheit | de dure gewoonte | den dyra vanan
save_money | v | to save money | يحوّش | sparen | sparen | spara
spend_money | v | to spend money | يصرف فلوس | ausgeben | uitgeven | spendera
owe_money | v | to owe money | يبقى مديون | Schulden haben | schulden hebben | vara skyldig pengar
afford | v | to afford | يقدر على فلوسه | sich leisten | zich veroorloven | ha råd med
salary_payment | n | monthly payment | القسط الشهري | die Monatsrate, Monatsraten | de maandtermijn | månadsbetalningen
tax | n | tax | ضريبة | die Steuer, Steuern | de belasting, belastingen | skatten, skatterna
insurance_policy | n | insurance policy | وثيقة تأمين | die Versicherungspolice, Versicherungspolicen | de verzekeringspolis | försäkringsbrevet
pension_fund | n | pension fund | صندوق معاش | die Rentenkasse | het pensioenfonds | pensionsfonden
investment | n | investment | استثمار | die Investition, Investitionen | de investering, investeringen | investeringen
profit | n | profit | مكسب | der Gewinn, Gewinne | de winst, winsten | vinsten, vinsterna
loss | n | loss | خسارة | der Verlust, Verluste | het verlies, verliezen | förlusten, förlusterna
receipt_keep | v | to keep receipts | يحفظ الفواتير | Belege aufbewahren | bonnen bewaren | spara kvitton
financial_problem | n | financial problem | مشكلة مالية | die Geldsorgen | de geldzorgen | penningproblemen
value_for_money | n | value for money | قيمة مقابل الفلوس | das Preis-Leistungs-Verhältnis | de prijs-kwaliteitverhouding | prisvärdheten
bank_statement | n | bank statement | كشف حساب | der Kontoauszug, Kontoauszüge | het bankafschrift, bankafschriften | kontoutdraget
standing_order | n | standing order | خصم تلقائي | der Dauerauftrag, Daueraufträge | de automatische incasso | autogirot
overdraft | n | overdraft | سحب على المكشوف | die Überziehung, Überziehungen | het rood staan | övertrasseringen
receipt_number | n | receipt number | رقم الإيصال | die Belegnummer, Belegnummern | het bonnummer | kvittonumret
price_increase | n | price increase | غلاء | die Preiserhöhung, Preiserhöhungen | de prijsverhoging, prijsverhogingen | prishöjningen
refund_policy | n | refund policy | سياسة الاسترداد | die Rückgaberegelung | de terugbetalingsregeling | återbetalningsvillkoren
instalment_plan | n | instalment plan | تقسيط | der Ratenplan, Ratenpläne | het afbetalingsplan | avbetalningsplanen
cheque | n | cheque | شيك | der Scheck, Schecks | de cheque, cheques | checken, checkarna
coin | n | coin | عملة معدنية | die Münze, Münzen | de munt, munten | myntet
note_bank | n | banknote | ورقة نقدية | der Geldschein, Geldscheine | het bankbiljet, bankbiljetten | sedeln, sedlarna
charity_donation | n | donation | تبرع | die Spende, Spenden | de donatie, donaties | donationen
subscription_cost | n | monthly subscription | اشتراك شهري | das Monatsabo, Monatsabos | het maandabonnement | månadsabonnemanget
utility_invoice | n | utility invoice | فاتورة خدمات | die Nebenkostenabrechnung | de servicekostenrekening | avgiftsfakturan
salary_slip | n | payslip | قسيمة مرتب | die Gehaltsabrechnung, Gehaltsabrechnungen | de loonstrook, loonstroken | lönespecifikationen
budget_plan | v | to plan a budget | يعمل ميزانية | einen Haushalt planen | een budget opstellen | planera en budget
saving_account | n | savings account | حساب توفير | das Sparkonto, Sparkonten | de spaarrekening, spaarrekeningen | sparkontot
credit_card | n | credit card | كارت ائتمان | die Kreditkarte, Kreditkarten | de creditcard, creditcards | kreditkortet
debit_card | n | debit card | كارت خصم | die EC-Karte, EC-Karten | de pinpas, pinpassen | betalkortet
transfer_fee | n | transfer fee | رسم تحويل | die Überweisungsgebühr | de overschrijvingskosten | överföringsavgiften
financial_plan | n | financial plan | خطة مالية | der Finanzplan, Finanzpläne | het financiële plan | den ekonomiska planen
emergency_fund | n | emergency fund | احتياطي طوارئ | die Rücklage, Rücklagen | het reservepotje | bufferten
""",
        "sentences": """
The product can be exchanged. | المنتج ممكن يتبدّل. | Das Produkt kann umgetauscht werden. | Het product kan worden geruild. | Produkten kan bytas.
I spend too much money on clothes. | بصرف فلوس كتير أوي على الهدوم. | Ich gebe zu viel Geld für Kleidung aus. | Ik geef te veel geld uit aan kleding. | Jag lägger ut för mycket pengar på kläder.
The customer wants to speak to the manager. | الزبون عايز يكلم المدير. | Der Kunde möchte mit dem Chef sprechen. | De klant wil de manager spreken. | Kunden vill prata med chefen.
""",
        "grammar": {
            "de": G(("Passive with modal verbs; n-declension", "المجهول مع أفعال الوجه؛ تصريف n"),
                    ("Modal verb + participle + werden (at the end): Das Produkt kann umgetauscht werden. Die Rechnung muss bezahlt werden.\n\nSome masculine nouns add -(e)n in every case except the nominative singular: der Kunde → den Kunden, dem Kunden, des Kunden. Others: der Kollege, der Student, der Mensch, der Nachbar, der Herr (Herrn).",
                     "فعل وجه + اسم المفعول + werden (في الآخر): Das Produkt kann umgetauscht werden. Die Rechnung muss bezahlt werden.\n\nفيه أسماء مذكرة بتزود ‎-(e)n في كل الحالات إلا الفاعل المفرد: der Kunde ← den Kunden، dem Kunden، des Kunden. وغيرها: der Kollege، der Student، der Mensch، der Nachbar، der Herr (Herrn)."),
                    [("Das Produkt kann umgetauscht ___.", "werden", "werden"), ("Die Rechnung ___ bezahlt werden.", "muss", "müssen"),
                     ("Ich spreche mit dem ___. (Kunde)", "Kunden", "der Kunde"), ("Ich gebe zu viel Geld ___. (ausgeben)", "aus", "ausgeben")]),
            "nl": G(("Passive with modal verbs; uitgeven aan", "المجهول مع أفعال الوجه؛ uitgeven aan"),
                    ("Modal + worden + participle (both orders are fine at the end): Het product kan worden geruild / kan geruild worden. De rekening moet worden betaald.\n\nDutch nouns don't decline: de klant, met de klant.\n\nSpend on = uitgeven aan: Ik geef te veel geld uit aan kleding.",
                     "فعل وجه + worden + اسم المفعول (الترتيبين ينفعوا في الآخر): Het product kan worden geruild / kan geruild worden. De rekening moet worden betaald.\n\nالأسماء الهولندية مش بتتصرف: de klant، met de klant.\n\nيصرف على = uitgeven aan: Ik geef te veel geld uit aan kleding."),
                    [("Het product kan worden ___. (ruilen)", "geruild", "ruilen"), ("De rekening ___ worden betaald.", "moet", "moeten"),
                     ("Ik geef te veel geld uit ___ kleding.", "aan", "aan"), ("Ik geef te veel geld ___.", "uit", "uitgeven")]),
            "sv": {"title": ("Passive with modal verbs", "المبني للمجهول مع الأفعال المساعدة"),
 "text": ("After a modal verb the passive is infinitive + s: Produkten kan bytas (can be exchanged). Det måste göras i dag.\n\nPresent passive ends in -s (often -as or -s after -r is dropped): byts, köps, görs, skrivs.\n\nlägga ut pengar på = spend money on: Jag lägger ut för mycket pengar på kläder.",
          "بعد الفعل المساعد المجهول = مصدر + s: Produkten kan bytas (المنتج ممكن يتبدل). Det måste göras i dag (لازم يتعمل النهارده).\n\nالمضارع المجهول بيخلص بـ ‎-s: byts، köps، görs، skrivs.\n\nlägga ut pengar på = يصرف فلوس على: Jag lägger ut för mycket pengar på kläder."),
 "exercises": [("Produkten kan ___. (byta, passive)", "bytas", "byta"), ("Det måste ___ i dag. (göra, passive)", "göras", "göra"),
               ("Jag lägger ut för mycket pengar ___ kläder.", "på", "på"), ("Kunden vill prata ___ chefen.", "med", "med")]},
        },
    },
    {
        "key": "u05", "write_en": "an environmental problem in your city and what could be done", "write_ar": "مشكلة بيئية في مدينتك وممكن يتعمل إيه",
        "words": """
environment | n | environment | البيئة | die Umwelt | het milieu | en miljö
nature | n | nature | الطبيعة | die Natur | de natuur | en natur
climate | n | climate | المناخ | das Klima | het klimaat | ett klimat
pollution | n | pollution | تلوث | die Verschmutzung | de vervuiling | en förorening, föroreningar
recycle | v | to recycle | يعيد التدوير | recyceln | recyclen | återvinna
tree | n | tree | شجرة | der Baum, Bäume | de boom, bomen | ett träd, träd
waste_v | v | to waste | يهدر | verschwenden | verspillen | slösa
future | n | future | المستقبل | die Zukunft | de toekomst | en framtid
renewable | adj | renewable | متجدد | erneuerbar | hernieuwbaar | förnybar
solar_panel | n | solar panel | خلايا شمسية | die Solaranlage, Solaranlagen | het zonnepaneel, zonnepanelen | solpanelen, solpanelerna
wind_turbine | n | wind turbine | توربينة هواء | das Windrad, Windräder | de windturbine, windturbines | vindkraftverket
species | n | species | أنواع | die Art, Arten | de soort, soorten | arten, arterna
plastic_waste | n | plastic waste | مخلفات بلاستيك | der Plastikmüll | het plastic afval | plastavfallet
footprint | n | carbon footprint | أثر كربوني | der ökologische Fußabdruck | de ecologische voetafdruk | ekologiska fotavtrycket
awareness | n | awareness | وعي | das Bewusstsein | het bewustzijn | medvetenheten
campaign | n | campaign | حملة | die Kampagne, Kampagnen | de campagne, campagnes | kampanjen, kampanjerna
protest | n | protest | احتجاج | der Protest, Proteste | het protest, protesten | protesten, protesterna
petition | n | petition | عريضة | die Petition, Petitionen | de petitie, petities | namninsamlingen
editor | n | editor | محرر | der Redakteur, Redakteure | de redacteur, redacteuren | redaktören
broadcast | v | to broadcast | يبث | senden | uitzenden | sända
fake_news | n | fake news | أخبار مزيفة | die Falschnachricht, Falschnachrichten | het nepnieuws | falska nyheter
censorship | n | censorship | رقابة | die Zensur | de censuur | censuren
press_freedom | n | press freedom | حرية الصحافة | die Pressefreiheit | de persvrijheid | pressfriheten
biased | adj | biased | متحيز | einseitig | eenzijdig | partisk
statistics | n | statistics | إحصاءات | die Statistik, Statistiken | de statistiek | statistiken
survey | n | survey | استبيان | die Umfrage, Umfragen | de enquête, enquêtes | undersökningen
green_area | n | green space | مساحة خضراء | die Grünfläche, Grünflächen | de groenvoorziening | grönområdet
air_quality | n | air quality | جودة الهواء | die Luftqualität | de luchtkwaliteit | luftkvaliteten
waste_sorting | n | waste sorting | فرز الزبالة | die Mülltrennung | de afvalscheiding | avfallssorteringen
compost | n | compost | سماد | der Kompost | de compost | komposten
water_shortage | n | water shortage | نقص مياه | die Wasserknappheit | het watertekort | vattenbristen
deforestation | n | deforestation | إزالة الغابات | die Abholzung | de ontbossing | avskogningen
temperature_rise | n | temperature rise | ارتفاع الحرارة | der Temperaturanstieg | de temperatuurstijging | temperaturökningen
extreme_weather | n | extreme weather | طقس متطرف | das Extremwetter | het extreme weer | extremvädret
insect | n | insect | حشرة | das Insekt, Insekten | het insect, insecten | insekten, insekterna
behaviour_change | n | change in behaviour | تغيير سلوك | die Verhaltensänderung | de gedragsverandering | beteendeförändringen
responsible | adj | responsible | مسؤول | verantwortlich | verantwoordelijk | ansvarig
awareness_campaign | n | awareness campaign | حملة توعية | die Aufklärungskampagne | de bewustwordingscampagne | informationskampanjen
volunteer_cleanup | n | clean-up day | يوم تنظيف | der Aufräumtag | de opruimdag | städdagen
reusable | adj | reusable | قابل لإعادة الاستخدام | wiederverwendbar | herbruikbaar | återanvändbar
packaging | n | packaging | تغليف | die Verpackung, Verpackungen | de verpakking, verpakkingen | förpackningen
local_produce | n | local produce | منتجات محلية | regionale Produkte | streekproducten | lokalproducerat
agriculture | n | agriculture | زراعة | die Landwirtschaft | de landbouw | jordbruket
irrigation | n | irrigation | ري | die Bewässerung | de irrigatie | bevattningen
dams | n | dam | سد | der Staudamm, Staudämme | de stuwdam, stuwdammen | dammen, dammarna
solar_park | n | solar farm | محطة طاقة شمسية | der Solarpark, Solarparks | het zonnepark | solcellsparken
wind_farm | n | wind farm | مزرعة رياح | der Windpark, Windparks | het windpark | vindkraftsparken
carbon_tax | n | carbon tax | ضريبة كربون | die CO2-Steuer | de CO2-belasting | koldioxidskatten
""",
        "sentences": """
Every year many trees are cut down. | كل سنة شجر كتير بيتقطع. | Jedes Jahr werden viele Bäume gefällt. | Elk jaar worden veel bomen gekapt. | Varje år huggs många träd ner.
The climate is getting warmer. | المناخ بيسخن. | Das Klima wird wärmer. | Het klimaat wordt warmer. | Klimatet blir varmare.
We must protect nature. | لازم نحمي الطبيعة. | Wir müssen die Natur schützen. | We moeten de natuur beschermen. | Vi måste skydda naturen.
""",
        "grammar": {
            "de": G(("The passive in all tenses; werden as main verb", "المجهول في كل الأزمنة؛ werden كفعل أساسي"),
                    ("Passive = werden + participle. Present: Die Bäume werden gefällt. Präteritum: Die Bäume wurden gefällt. Perfect: Die Bäume sind gefällt worden (worden, not geworden). The agent: von + dative: von der Stadt.\n\nwerden alone means to become: Das Klima wird wärmer. Er ist Lehrer geworden.",
                     "المجهول = werden + اسم المفعول. المضارع: Die Bäume werden gefällt. الـ Präteritum: Die Bäume wurden gefällt. الـ Perfekt: Die Bäume sind gefällt worden (worden مش geworden). والفاعل: von + داتيف: von der Stadt.\n\nwerden لوحدها معناها يبقى/يصير: Das Klima wird wärmer. Er ist Lehrer geworden."),
                    [("Jedes Jahr ___ viele Bäume gefällt.", "werden", "werden"), ("Die Bäume ___ letztes Jahr gefällt. (past)", "wurden", "werden"),
                     ("Die Bäume sind gefällt ___.", "worden", "werden"), ("Das Klima ___ wärmer.", "wird", "werden")]),
            "nl": G(("The passive in different tenses; worden", "المجهول في الأزمنة المختلفة؛ worden"),
                    ("Present: Er worden bomen gekapt. Past: Er werden bomen gekapt. Perfect: Er zijn bomen gekapt (Dutch drops geworden in the perfect passive). Agent: door: door de gemeente.\n\nworden = to become: Het klimaat wordt warmer. Hij is leraar geworden.\n\nWith an indefinite subject Dutch likes er: Er worden veel bomen gekapt.",
                     "المضارع: Er worden bomen gekapt. الماضي: Er werden bomen gekapt. والـ perfect: Er zijn bomen gekapt (الهولندي بيشيل geworden في المجهول التام). والفاعل: door: door de gemeente.\n\nworden = يبقى: Het klimaat wordt warmer. Hij is leraar geworden.\n\nمع فاعل غير محدد الهولندي بيحب er: Er worden veel bomen gekapt."),
                    [("Elk jaar ___ veel bomen gekapt.", "worden", "worden"), ("Vorig jaar ___ veel bomen gekapt.", "werden", "worden"),
                     ("De bomen zijn gekapt ___ de gemeente.", "door", "door"), ("Het klimaat ___ warmer.", "wordt", "worden")]),
            "sv": {"title": ("The passive in all tenses; bli", "المجهول في كل الأزمنة؛ bli"),
 "text": ("Swedish has two passives. The -s passive is common in writing and for general facts: Varje år huggs många träd ner. Past: höggs. Perfect: har huggits.\n\nbli + past participle stresses a change or one event: Huset blev sålt. Träden blir fällda.\n\nbli on its own = become: Klimatet blir varmare.",
          "السويدي فيه طريقتين للمجهول. ‎-s شائعة في الكتابة والحقايق العامة: Varje år huggs många träd ner (كل سنة شجر كتير بيتقطع). الماضي: höggs. التام: har huggits.\n\nbli + اسم المفعول بتركّز على تغيير أو حدث واحد: Huset blev sålt (البيت اتباع).\n\nوbli لوحدها = يبقى/يصير: Klimatet blir varmare (الجو بيبقى أدفى)."),
 "exercises": [("Varje år ___ många träd ner. (hugga, passive)", "huggs", "hugga"), ("Klimatet ___ varmare. (become)", "blir", "bli"),
               ("Vi måste ___ naturen. (protect)", "skydda", "skydda"), ("Huset ___ sålt förra året. (bli, past)", "blev", "bli")]},
        },
    },
    {
        "key": "u06", "write_en": "a piece of news you read recently and what you think of it", "write_ar": "خبر قريته قريب ورأيك فيه",
        "words": """
news | n | news | أخبار | die Nachrichten | het nieuws | nyheter
article | n | article | مقالة | der Artikel, Artikel | het artikel, artikelen | en artikel, artiklar
opinion | n | opinion | رأي | die Meinung, Meinungen | de mening, meningen | en åsikt, åsikter
although | conj | although | رغم إن | obwohl | hoewel | fast
nevertheless | adv | nevertheless | ومع ذلك | trotzdem | toch | ändå
true | adj | true | حقيقي، صح | wahr | waar | sann
diagnosis | n | diagnosis | تشخيص | die Diagnose, Diagnosen | de diagnose, diagnoses | diagnosen
vaccination | n | vaccination | تطعيم | die Impfung, Impfungen | de vaccinatie, vaccinaties | vaccineringen
side_effect | n | side effect | أثر جانبي | die Nebenwirkung, Nebenwirkungen | de bijwerking, bijwerkingen | biverkningen
chronic | adj | chronic | مزمن | chronisch | chronisch | kronisk
referral | n | referral | تحويل طبي | die Überweisung, Überweisungen | de verwijzing, verwijzingen | remissen
addiction | n | addiction | إدمان | die Sucht, Süchte | de verslaving, verslavingen | beroendet
main_character | n | main character | الشخصية الرئيسية | die Hauptfigur, Hauptfiguren | de hoofdpersoon, hoofdpersonen | huvudpersonen
rehearsal | n | rehearsal | بروفة | die Probe, Proben | de repetitie, repetities | repetitionen
ticket_office | n | ticket office | شباك تذاكر | die Kasse, Kassen | de kassa, kassa's | biljettkassan
gallery | n | gallery | جاليري | die Galerie, Galerien | de galerie, galeries | galleriet
sculpture | n | sculpture | تمثال | die Skulptur, Skulpturen | het beeldhouwwerk | skulpturen
review_n | n | review | نقد | die Kritik, Kritiken | de recensie, recensies | recensionen
performance | n | performance | أداء | die Aufführung, Aufführungen | de voorstelling, voorstellingen | föreställningen
lane | n | lane | حارة مرور | die Spur, Spuren | de rijstrook, rijstroken | körfältet
column | n | column | عمود | die Kolumne, Kolumnen | de column, columns | krönikan
interview_media | n | interview | مقابلة | das Interview, Interviews | het interview, interviews | intervjun
press_conference | n | press conference | مؤتمر صحفي | die Pressekonferenz, Pressekonferenzen | de persconferentie | presskonferensen
breaking_news | n | breaking news | خبر عاجل | die Eilmeldung, Eilmeldungen | het laatste nieuws | den senaste nyheten
news_agency | n | news agency | وكالة أنباء | die Nachrichtenagentur, Nachrichtenagenturen | het persbureau | nyhetsbyrån
correspondent | n | correspondent | مراسل | der Korrespondent, Korrespondenten | de correspondent, correspondenten | korrespondenten
front_page | n | front page | الصفحة الأولى | die Titelseite, Titelseiten | de voorpagina, voorpagina's | förstasidan
circulation | n | circulation | توزيع | die Auflage, Auflagen | de oplage, oplagen | upplagan
advertisement_media | n | advertisement | إعلان | die Anzeige, Anzeigen | de advertentie, advertenties | annonsen
sponsor | n | sponsor | راعي | der Sponsor, Sponsoren | de sponsor, sponsors | sponsorn
rating | n | viewer rating | نسبة مشاهدة | die Einschaltquote, Einschaltquoten | de kijkcijfer | tittarsiffran
blog | n | blog | بلوج | der Blog, Blogs | de blog, blogs | bloggen
comment_section | n | comments section | تعليقات | der Kommentarbereich | de reactiesectie | kommentarsfältet
rumour | n | rumour | شائعة | das Gerücht, Gerüchte | het gerucht, geruchten | ryktet
quotation | n | quotation | اقتباس | das Zitat, Zitate | het citaat, citaten | citatet
fact_check | n | fact check | تدقيق معلومات | die Faktenprüfung | de factcheck | faktakontrollen
misleading | adj | misleading | مضلل | irreführend | misleidend | vilseledande
objectivity | n | objectivity | موضوعية | die Objektivität | de objectiviteit | objektiviteten
summarise | v | to summarise | يلخص | zusammenfassen | samenvatten | sammanfatta
""",
        "sentences": """
The journalist says that the news is true. | الصحفي بيقول إن الخبر صح. | Der Journalist sagt, die Nachricht sei wahr. | De journalist zegt dat het nieuws waar is. | Journalisten säger att nyheten är sann.
Although it was late, I read the article. | رغم إن الوقت كان متأخر، قريت المقالة. | Obwohl es spät war, habe ich den Artikel gelesen. | Hoewel het laat was, heb ik het artikel gelezen. | Fast det var sent läste jag artikeln.
It was raining; nevertheless we went out. | كانت بتمطر؛ ومع ذلك خرجنا. | Es regnete; trotzdem sind wir hinausgegangen. | Het regende; toch zijn we naar buiten gegaan. | Det regnade; ändå gick vi ut.
""",
        "grammar": {
            "de": G(("obwohl vs. trotzdem; indirect speech (intro)", "obwohl ولا trotzdem؛ الكلام المنقول (مقدمة)"),
                    ("obwohl (although) starts a subordinate clause, verb at the end: Obwohl es spät war, ... trotzdem (nevertheless) is an adverb in position 1 or 3, followed by the verb: Es regnete. Trotzdem sind wir hinausgegangen.\n\nNews reports use Konjunktiv I for reported speech, mainly er sei / er habe: Er sagt, die Nachricht sei wahr. In speech, dass + indicative is fine.",
                     "obwohl (رغم إن) بتبدأ جملة فرعية والفعل في الآخر: Obwohl es spät war, ... وtrotzdem (ومع ذلك) ظرف في المكان الأول أو التالت وبعده الفعل: Es regnete. Trotzdem sind wir hinausgegangen.\n\nالأخبار بتستخدم Konjunktiv I للكلام المنقول، غالبًا er sei / er habe: Er sagt, die Nachricht sei wahr. وفي الكلام العادي dass + المضارع العادي تمام."),
                    [("___ es spät war, las ich den Artikel.", "Obwohl", "obwohl / trotzdem"), ("Es regnete. ___ gingen wir hinaus.", "Trotzdem", "obwohl / trotzdem"),
                     ("Er sagt, die Nachricht ___ wahr.", "sei", "sein, Konj. I"), ("Sie sagt, sie ___ keine Zeit.", "habe", "haben, Konj. I")]),
            "nl": G(("hoewel vs. toch; reported speech", "hoewel ولا toch؛ الكلام المنقول"),
                    ("hoewel (although) sends the verb to the end: Hoewel het laat was, ... toch (still, nevertheless) is an adverb followed by the verb: Het regende; toch zijn we gegaan.\n\nDutch has no special verb form for reported speech: Hij zegt dat het nieuws waar is. Volgens de krant ... = according to the paper.",
                     "hoewel (رغم إن) بتبعت الفعل للآخر: Hoewel het laat was, ... وtoch (ومع ذلك) ظرف وبعده الفعل: Het regende; toch zijn we gegaan.\n\nالهولندي مفيهوش صيغة خاصة للكلام المنقول: Hij zegt dat het nieuws waar is. وVolgens de krant ... = حسب الجرنال."),
                    [("___ het laat was, las ik het artikel.", "Hoewel", "hoewel / toch"), ("Het regende; ___ gingen we naar buiten.", "toch", "hoewel / toch"),
                     ("Hij zegt ___ het waar is.", "dat", "dat"), ("___ de krant is het waar. (according to)", "Volgens", "volgens")]),
            "sv": {"title": ("fast vs. ändå; reporting with att", "fast مقابل ändå؛ النقل بـ att"),
 "text": ("fast (or fastän) = although, starts a subordinate clause: Fast det var sent läste jag artikeln.\n\nändå = nevertheless, is an adverb: Det regnade; ändå gick vi ut. After ändå at the start, the verb comes second: Ändå gick vi ut.\n\nReported speech needs no special verb form, just att: Journalisten säger att nyheten är sann.",
          "fast (أو fastän) = رغم إن، بتبدأ جملة تابعة: Fast det var sent läste jag artikeln (رغم إن الوقت كان متأخر قريت المقالة).\n\nändå = ومع ذلك، ظرف: Det regnade; ändå gick vi ut. ولو بدأت بيها الجملة الفعل بييجي تاني: Ändå gick vi ut.\n\nالكلام المنقول مش محتاج صيغة خاصة، بس att: Journalisten säger att nyheten är sann."),
 "exercises": [("___ det var sent läste jag artikeln. (although)", "Fast", "fast"), ("Det regnade; ___ gick vi ut. (nevertheless)", "ändå", "ändå"),
               ("Han säger ___ nyheten är sann.", "att", "att"), ("Ändå ___ vi ut. (gå, past)", "gick", "gå")]},
        },
    },
    {
        "key": "u07", "write_en": "how the health system works in your country", "write_ar": "النظام الصحي في بلدك شغال إزاي",
        "words": """
health_insurance | n | health insurance | تأمين صحي | die Krankenversicherung | de zorgverzekering | en sjukförsäkring
hospital | n | hospital | مستشفى | das Krankenhaus, Krankenhäuser | het ziekenhuis, ziekenhuizen | ett sjukhus, sjukhus
patient | n | patient | مريض | der Patient, Patienten | de patiënt, patiënten | en patient, patienter
prescription | n | prescription | روشتة | das Rezept, Rezepte | het recept, recepten | ett recept på medicin
treatment | n | treatment | علاج | die Behandlung, Behandlungen | de behandeling, behandelingen | en behandling, behandlingar
emergency | n | emergency | طوارئ | der Notfall, Notfälle | het noodgeval, noodgevallen | en nödsituation, nödsituationer
nurse | n | nurse | ممرض | die Pflegekraft, Pflegekräfte | de verpleegkundige, verpleegkundigen | en sjuksköterska, sjuksköterskor
avoid | v | to avoid | يتجنّب | vermeiden | vermijden | undvika
in_order_to | conj | in order to | عشان (هدف) | um ... zu | om ... te | för att
so_that | conj | so that | عشان (يحصل كذا) | damit | zodat | så att
motorway | n | motorway | طريق سريع | die Autobahn, Autobahnen | de snelweg, snelwegen | motorvägen
pedestrian | n | pedestrian | ماشي | der Fußgänger, Fußgänger | de voetganger, voetgangers | fotgängaren
cyclist | n | cyclist | راكب عجلة | der Radfahrer, Radfahrer | de fietser, fietsers | cyklisten
season_ticket | n | season ticket | اشتراك مواصلات | die Monatskarte, Monatskarten | de abonnementkaart | periodkortet
car_sharing | n | car sharing | مشاركة عربية | das Carsharing | de autodelen | bilpoolen
electric_car | n | electric car | عربية كهربا | das Elektroauto, Elektroautos | de elektrische auto | elbilen
charging_station | n | charging station | محطة شحن | die Ladestation, Ladestationen | het laadstation, laadstations | laddstationen
congestion | n | congestion | زحمة مرورية | der Stau, Staus | de file, files | köbildningen
breakdown | n | breakdown | عطل | die Panne, Pannen | de pech | motorstoppet
mayor | n | mayor | محافظ | der Bürgermeister, Bürgermeister | de burgemeester, burgemeesters | borgmästaren
council | n | council | مجلس محلي | der Stadtrat, Stadträte | de gemeenteraad, gemeenteraden | kommunfullmäktige
public_space | n | public space | مساحة عامة | der öffentliche Raum | de openbare ruimte | den offentliga platsen
infrastructure | n | infrastructure | بنية تحتية | die Infrastruktur | de infrastructuur | infrastrukturen
appointment_hospital | n | hospital appointment | ميعاد في المستشفى | der Kliniktermin, Kliniktermine | de ziekenhuisafspraak | sjukhusbesöket
health_centre | n | health centre | مركز صحي | das Gesundheitszentrum, Gesundheitszentren | het gezondheidscentrum | vårdcentralen
medical_record | n | medical record | ملف طبي | die Krankenakte, Krankenakten | het medisch dossier | journalen
dose | n | dose | جرعة | die Dosis, Dosen | de dosis, doses | dosen, doserna
ointment | n | ointment | مرهم | die Salbe, Salben | de zalf, zalven | salvan, salvorna
fracture | n | fracture | كسر | der Bruch, Brüche | de breuk, breuken | frakturen
burn_n | n | burn | حرق | die Verbrennung, Verbrennungen | de brandwond, brandwonden | brännskadan
infection | n | infection | عدوى | die Infektion, Infektionen | de infectie, infecties | infektionen
exhausted | adj | exhausted | مرهق | erschöpft | uitgeput | utmattad
dizzy | adj | dizzy | دايب | schwindelig | duizelig | yr
nausea | n | nausea | غثيان | die Übelkeit | de misselijkheid | illamåendet
rash | n | rash | طفح | der Hautausschlag, Hautausschläge | de huiduitslag | hudutslaget
swelling | n | swelling | تورم | die Schwellung, Schwellungen | de zwelling, zwellingen | svullnaden
first_aid | n | first aid | إسعافات أولية | die Erste Hilfe | de eerste hulp | första hjälpen
medical_leave | n | sick note | إجازة مرضية | die Arbeitsunfähigkeitsbescheinigung | de ziekmelding | sjukintyget
rehabilitation | n | rehabilitation | تأهيل | die Rehabilitation | de revalidatie | rehabiliteringen
""",
        "sentences": """
I go to the doctor in order to get a prescription. | بروح للدكتور عشان آخد روشتة. | Ich gehe zum Arzt, um ein Rezept zu bekommen. | Ik ga naar de dokter om een recept te krijgen. | Jag går till läkaren för att få ett recept.
It is important to have health insurance. | مهم يكون عندك تأمين صحي. | Es ist wichtig, eine Krankenversicherung zu haben. | Het is belangrijk om een zorgverzekering te hebben. | Det är viktigt att ha en sjukförsäkring.
The nurse explains it so that the patient understands. | الممرضة بتشرح عشان المريض يفهم. | Die Pflegekraft erklärt es, damit der Patient es versteht. | De verpleegkundige legt het uit, zodat de patiënt het begrijpt. | Sjuksköterskan förklarar så att patienten förstår.
""",
        "grammar": {
            "de": G(("zu + infinitive; um ... zu and damit", "zu + مصدر؛ um ... zu وdamit"),
                    ("Many verbs and phrases take zu + infinitive at the end: Es ist wichtig, eine Versicherung zu haben. Ich versuche, gesund zu leben. With separable verbs zu goes inside: anzurufen.\n\nPurpose: um ... zu when the subject is the same (Ich gehe zum Arzt, um ein Rezept zu bekommen); damit when it is different (..., damit der Patient es versteht).",
                     "أفعال وتعبيرات كتير بتاخد zu + مصدر في الآخر: Es ist wichtig, eine Versicherung zu haben. Ich versuche, gesund zu leben. ومع الأفعال المنفصلة zu بتدخل جوه: anzurufen.\n\nالهدف: um ... zu لما الفاعل واحد (Ich gehe zum Arzt, um ein Rezept zu bekommen)؛ وdamit لما الفاعل مختلف (..., damit der Patient es versteht)."),
                    [("Es ist wichtig, eine Versicherung ___ haben.", "zu", "zu"), ("Ich gehe zum Arzt, ___ ein Rezept zu bekommen.", "um", "um ... zu"),
                     ("Sie erklärt es, ___ er es versteht.", "damit", "damit"), ("Vergiss nicht, mich ___! (anrufen)", "anzurufen", "anrufen")]),
            "nl": G(("om ... te and zodat", "om ... te وzodat"),
                    ("Dutch puts te before the infinitive at the end, often with om: Het is belangrijk om een verzekering te hebben. Purpose: om ... te with the same subject: Ik ga naar de dokter om een recept te krijgen.\n\nWith a different subject: zodat + verb at the end: ..., zodat de patiënt het begrijpt.\n\nSeparable verbs: op te bellen.",
                     "الهولندي بيحط te قبل المصدر في الآخر، وغالبًا مع om: Het is belangrijk om een verzekering te hebben. والهدف: om ... te لما الفاعل واحد: Ik ga naar de dokter om een recept te krijgen.\n\nلما الفاعل مختلف: zodat + الفعل في الآخر: ..., zodat de patiënt het begrijpt.\n\nالأفعال المنفصلة: op te bellen."),
                    [("Het is belangrijk om een verzekering ___ hebben.", "te", "te"), ("Ik ga naar de dokter ___ een recept te krijgen.", "om", "om ... te"),
                     ("Ze legt het uit, ___ hij het begrijpt.", "zodat", "zodat"), ("Vergeet niet me op ___ bellen.", "te", "te")]),
            "sv": {"title": ("för att and så att", "för att وså att"),
 "text": ("för att + infinitive = in order to: Jag går till läkaren för att få ett recept.\n\nså att + clause = so that: Hon förklarar så att patienten förstår.\n\natt + infinitive after adjectives: Det är viktigt att ha en försäkring. Det är svårt att förstå.",
          "för att + مصدر = عشان: Jag går till läkaren för att få ett recept (بروح للدكتور عشان آخد روشتة).\n\nså att + جملة = بحيث: Hon förklarar så att patienten förstår (بتشرح بحيث المريض يفهم).\n\natt + مصدر بعد الصفات: Det är viktigt att ha en försäkring (مهم يكون عندك تأمين)."),
 "exercises": [("Jag går till läkaren för ___ få ett recept.", "att", "för att"), ("Hon förklarar ___ att patienten förstår.", "så", "så att"),
               ("Det är viktigt ___ ha en försäkring.", "att", "att"), ("Vi måste ___ stress. (avoid)", "undvika", "undvika")]},
        },
    },
    {
        "key": "u08", "write_en": "a film, concert or exhibition you saw and what had happened before", "write_ar": "فيلم أو حفلة أو معرض شفته وإيه اللي حصل قبلها",
        "words": """
art | n | art | فن | die Kunst | de kunst | en konst
painting | n | painting (picture) | لوحة | das Gemälde, Gemälde | de schilderij-tentoonstelling | en målning, målningar
artist | n | artist | فنان | der Künstler, Künstler | de kunstenaar, kunstenaars | en konstnär, konstnärer
concert | n | concert | حفلة موسيقية | das Konzert, Konzerte | het concert, concerten | en konsert, konserter
theatre | n | theatre | مسرح | das Theater, Theater | het theater, theaters | en teater, teatrar
after_conj | conj | after (doing) | بعد ما | nachdem | nadat | efter att
before_conj | conj | before (doing) | قبل ما | bevor | voordat | innan
famous | adj | famous | مشهور | berühmt | beroemd | berömd
rent_control | n | rent control | تحديد الإيجار | die Mietpreisbremse | de huurprijsbeheersing | hyresregleringen
referendum | n | referendum | استفتاء | der Volksentscheid, Volksentscheide | het referendum, referenda | folkomröstningen
transparency | n | transparency | شفافية | die Transparenz | de transparantie | öppenheten
corruption | n | corruption | فساد | die Korruption | de corruptie | korruptionen
poet | n | poet | شاعر | der Dichter, Dichter | de dichter, dichters | poeten, poeterna
chapter | n | chapter | فصل في كتاب | das Kapitel, Kapitel | het hoofdstuk, hoofdstukken | kapitlet, kapitlen
main_role | n | main role | الدور الرئيسي | die Hauptrolle, Hauptrollen | de hoofdrol, hoofdrollen | huvudrollen
screenplay | n | screenplay | سيناريو | das Drehbuch, Drehbücher | het scenario, scenario's | manuset
subtitle | n | subtitle | ترجمة فيلم | der Untertitel, Untertitel | de ondertitel, ondertitels | undertexten
soundtrack | n | soundtrack | موسيقى الفيلم | die Filmmusik | de filmmuziek | filmmusiken
biography | n | biography | سيرة | die Biografie, Biografien | de biografie, biografieën | biografin
essay_culture | n | essay | مقال أدبي | der Essay, Essays | het essay, essays | essän
critic | n | critic | ناقد | der Kritiker, Kritiker | de criticus, critici | kritikern
exhibition_visit | n | exhibition visit | زيارة معرض | der Ausstellungsbesuch, Ausstellungsbesuche | het bezoek aan de tentoonstelling | utställningsbesöket
stage | n | stage | خشبة المسرح | die Bühne, Bühnen | het podium, podia | scenen, scenerna
orchestra | n | orchestra | أوركسترا | das Orchester, Orchester | het orkest, orkesten | orkestern
choir | n | choir | كورال | der Chor, Chöre | het koor, koren | kören, körerna
sculpture_b1 | n | sculpture | تمثال | die Skulptur, Skulpturen | het beeld, beelden | skulpturen
gallery_b1 | n | gallery | جاليري | die Galerie, Galerien | de galerie, galeries | galleriet
art_critic | n | art review | نقد فني | die Kunstkritik, Kunstkritiken | de kunstrecensie | konstrecensionen
""",
        "sentences": """
After we had eaten, we went to the concert. | بعد ما كنا أكلنا، رحنا الحفلة. | Nachdem wir gegessen hatten, gingen wir ins Konzert. | Nadat we hadden gegeten, gingen we naar het concert. | Efter att vi hade ätit gick vi på konserten.
Before the exhibition opened, many people were waiting. | قبل ما المعرض يفتح، ناس كتير كانوا مستنيين. | Bevor die Ausstellung öffnete, warteten viele Leute. | Voordat de tentoonstelling openging, wachtten veel mensen. | Innan utställningen öppnade väntade många människor.
The artist is very famous. | الفنان مشهور جدًا. | Der Künstler ist sehr berühmt. | De kunstenaar is heel beroemd. | Konstnären är mycket berömd.
""",
        "grammar": {
            "de": G(("Plusquamperfekt; nachdem, bevor", "الماضي الأسبق (Plusquamperfekt)؛ nachdem وbevor"),
                    ("The past before the past: hatte/war + participle: Wir hatten gegessen. Er war schon gegangen.\n\nnachdem (after) usually goes with Plusquamperfekt in the clause and Präteritum/Perfekt in the main clause: Nachdem wir gegessen hatten, gingen wir ins Konzert.\n\nbevor (before) takes the same tense as the main clause: Bevor die Ausstellung öffnete, warteten viele Leute.",
                     "الماضي قبل الماضي: hatte/war + اسم المفعول: Wir hatten gegessen. Er war schon gegangen.\n\nnachdem (بعد ما) غالبًا مع الـ Plusquamperfekt في جملتها، والـ Präteritum/Perfekt في الجملة الأساسية: Nachdem wir gegessen hatten, gingen wir ins Konzert.\n\nbevor (قبل ما) بتاخد نفس زمن الجملة الأساسية: Bevor die Ausstellung öffnete, warteten viele Leute."),
                    [("Nachdem wir gegessen ___, gingen wir.", "hatten", "haben"), ("Er ___ schon gegangen. (past perfect)", "war", "sein"),
                     ("___ die Ausstellung öffnete, warteten wir.", "Bevor", "bevor / nachdem"), ("___ er angekommen war, aßen wir.", "Nachdem", "bevor / nachdem")]),
            "nl": G(("Plusquamperfectum; nadat, voordat", "الماضي الأسبق؛ nadat وvoordat"),
                    ("had/was + participle: We hadden gegeten. Hij was al vertrokken.\n\nnadat (after) + past perfect, verb at the end: Nadat we hadden gegeten, gingen we naar het concert. voordat (before): Voordat de tentoonstelling openging, wachtten veel mensen.\n\nNote: nadat/voordat are conjunctions; na/voor are prepositions: na het eten, voor het concert.",
                     "had/was + اسم المفعول: We hadden gegeten. Hij was al vertrokken.\n\nnadat (بعد ما) + الماضي الأسبق والفعل في الآخر: Nadat we hadden gegeten, gingen we naar het concert. وvoordat (قبل ما): Voordat de tentoonstelling openging, wachtten veel mensen.\n\nخلي بالك: nadat/voordat أدوات ربط؛ وna/voor حروف جر: na het eten، voor het concert."),
                    [("Nadat we ___ gegeten, gingen we.", "hadden", "hebben"), ("Hij ___ al vertrokken. (past perfect)", "was", "zijn"),
                     ("___ de tentoonstelling openging, wachtten we.", "Voordat", "voordat"), ("___ het eten gingen we weg. (after, prep.)", "Na", "na")]),
            "sv": {"title": ("Pluperfect; efter att and innan", "الماضي التام؛ efter att وinnan"),
 "text": ("Pluperfect = hade + supine: Vi hade ätit (we had eaten). It shows what happened before another past event.\n\nefter att (after) and innan (before) start subordinate clauses: Efter att vi hade ätit gick vi på konserten. Innan utställningen öppnade väntade många.\n\nWhen the subordinate clause comes first, the main clause starts with the verb.",
          "الماضي التام = hade + supinum: Vi hade ätit (كنا أكلنا). بيوضح اللي حصل قبل حدث تاني في الماضي.\n\nefter att (بعد ما) وinnan (قبل ما) بيبدأوا جمل تابعة: Efter att vi hade ätit gick vi på konserten. Innan utställningen öppnade väntade många.\n\nلما الجملة التابعة تيجي الأول، الجملة الرئيسية بتبدأ بالفعل."),
 "exercises": [("Efter att vi ___ ätit gick vi ut.", "hade", "ha"), ("___ utställningen öppnade väntade många. (before)", "Innan", "innan"),
               ("Vi hade ___ middag. (äta, supine)", "ätit", "äta"), ("Konstnären är mycket ___. (famous)", "berömd", "berömd")]},
        },
    },
    {
        "key": "u09", "write_en": "how you get around and the problems of traffic in your city", "write_ar": "بتتنقل إزاي ومشاكل المرور في مدينتك",
        "words": """
traffic | n | traffic | مرور، زحمة | der Verkehr | het verkeer | en trafik
traffic_jam | n | traffic jam | زحمة | der Stau, Staus | de file, files | en kö, köer
delay | n | delay | تأخير | die Verspätung, Verspätungen | de vertraging, vertragingen | en försening, förseningar
bicycle | n | bicycle | عجلة | das Fahrrad, Fahrräder | de fiets, fietsen | en cykel, cyklar
connection | n | connection (transport) | مواصلة | die Verbindung, Verbindungen | de verbinding, verbindingen | en förbindelse, förbindelser
public_transport | n | public transport | مواصلات عامة | die öffentlichen Verkehrsmittel | het openbaar vervoer | kollektivtrafik
because_of | prep | because of | بسبب | wegen | vanwege | på grund av
instead_of | prep | instead of | بدل | statt | in plaats van | i stället för
arrive | v | to arrive | يوصل | ankommen | aankomen | komma fram
miss | v | to miss (a train) | يفوّت | verpassen | missen | missa
lane | n | lane | حارة مرور | die Spur, Spuren | de rijstrook, rijstroken | körfältet
motorway | n | motorway | طريق سريع | die Autobahn, Autobahnen | de snelweg, snelwegen | motorvägen
pedestrian | n | pedestrian | ماشي | der Fußgänger, Fußgänger | de voetganger, voetgangers | fotgängaren
cyclist | n | cyclist | راكب عجلة | der Radfahrer, Radfahrer | de fietser, fietsers | cyklisten
season_ticket | n | season ticket | اشتراك مواصلات | die Monatskarte, Monatskarten | de abonnementkaart | periodkortet
car_sharing | n | car sharing | مشاركة عربية | das Carsharing | de autodelen | bilpoolen
electric_car | n | electric car | عربية كهربا | das Elektroauto, Elektroautos | de elektrische auto | elbilen
charging_station | n | charging station | محطة شحن | die Ladestation, Ladestationen | het laadstation, laadstations | laddstationen
congestion | n | congestion | زحمة مرورية | der Stau, Staus | de file, files | köbildningen
breakdown | n | breakdown | عطل | die Panne, Pannen | de pech | motorstoppet
pavement_wide | n | footpath | رصيف | der Gehweg, Gehwege | het voetpad, voetpaden | gångbanan
roundabout | n | roundabout | ميدان | der Kreisverkehr, Kreisverkehre | de rotonde, rotondes | rondellen
speed_limit | n | speed limit | سرعة محددة | die Geschwindigkeitsbegrenzung | de maximumsnelheid | hastighetsgränsen
mayor | n | mayor | محافظ | der Bürgermeister, Bürgermeister | de burgemeester, burgemeesters | borgmästaren
""",
        "sentences": """
Because of the traffic jam I missed the train. | بسبب الزحمة فوّت القطر. | Wegen des Staus habe ich den Zug verpasst. | Vanwege de file heb ik de trein gemist. | På grund av kön missade jag tåget.
During the journey the train had a delay. | خلال الرحلة القطر اتأخر. | Während der Fahrt hatte der Zug Verspätung. | Tijdens de reis had de trein vertraging. | Under resan var tåget försenat.
Instead of the car I take the bike. | بدل العربية باخد العجلة. | Statt des Autos nehme ich das Fahrrad. | In plaats van de auto neem ik de fiets. | I stället för bilen tar jag cykeln.
""",
        "grammar": {
            "de": G(("Genitive and genitive prepositions", "الجينيتيف وحروف الجر بتاعته"),
                    ("wegen (because of), während (during), statt (instead of), trotz (despite) take the genitive in writing: wegen des Staus, während der Fahrt, statt des Autos, trotz des Regens. Masculine and neuter nouns add -(e)s.\n\nIn speech you often hear the dative: wegen dem Stau.",
                     "wegen (بسبب)، während (خلال)، statt (بدل)، trotz (رغم) بياخدوا جينيتيف في الكتابة: wegen des Staus، während der Fahrt، statt des Autos، trotz des Regens. والمذكر والمحايد بيزودوا ‎-(e)s.\n\nفي الكلام بتسمع الداتيف كتير: wegen dem Stau."),
                    [("Wegen ___ Staus kam ich zu spät.", "des", "der Stau"), ("Während ___ Fahrt schlief ich.", "der", "die Fahrt"),
                     ("Statt des ___ nehme ich das Fahrrad.", "Autos", "das Auto"), ("Trotz ___ Regens gingen wir.", "des", "der Regen")]),
            "nl": G(("vanwege, tijdens, in plaats van, ondanks", "vanwege وtijdens وin plaats van وondanks"),
                    ("Dutch uses these prepositions without any case change: vanwege de file, tijdens de reis, in plaats van de auto, ondanks de regen.\n\nmissen = to miss (a train, a person): Ik heb de trein gemist. Ik mis je. Note German vermissen for people, verpassen for trains.",
                     "الهولندي بيستخدم حروف الجر دي من غير تغيير: vanwege de file، tijdens de reis، in plaats van de auto، ondanks de regen.\n\nmissen = يفوّت (قطر) أو يوحشه (شخص): Ik heb de trein gemist. Ik mis je. وخلي بالك: الألماني بيقول vermissen للأشخاص وverpassen للقطر."),
                    [("___ de file kwam ik te laat. (because of)", "Vanwege", "vanwege"), ("In ___ van de auto neem ik de fiets.", "plaats", "in plaats van"),
                     ("Ik heb de trein ___. (missen)", "gemist", "missen"), ("___ de regen gingen we. (despite)", "Ondanks", "ondanks")]),
            "sv": {"title": ("på grund av, i stället för, under", "på grund av وi stället för وunder"),
 "text": ("Swedish has no cases, so these prepositions simply go before the noun: på grund av kön (because of the queue), i stället för bilen (instead of the car), under resan (during the journey), trots regnet (despite the rain).\n\nWith a clause use eftersom instead of på grund av: Jag missade tåget eftersom det var kö.\n\nmissa = miss (a train), förlora = lose.",
          "السويدي مفيهوش إعراب، فحروف الجر دي بتيجي قبل الاسم بس: på grund av kön (بسبب الزحمة)، i stället för bilen (بدل العربية)، under resan (خلال الرحلة)، trots regnet (رغم المطر).\n\nمع جملة استخدم eftersom بدل på grund av: Jag missade tåget eftersom det var kö.\n\nmissa = يفوّت (قطر)، وförlora = يخسر/يضيّع."),
 "exercises": [("På grund av kön ___ jag tåget. (missa, past)", "missade", "missa"), ("I stället ___ bilen tar jag cykeln.", "för", "i stället för"),
               ("___ resan var tåget försenat. (during)", "Under", "under"), ("Jag kom sent ___ det var kö. (because)", "eftersom", "eftersom")]},
        },
    },
    {
        "key": "u10", "write_en": "what you would change if you were the mayor of your city", "write_ar": "كنت هتغير إيه لو كنت محافظ مدينتك",
        "words": """
government | n | government | حكومة | die Regierung, Regierungen | de regering, regeringen | en regering, regeringar
election | n | election | انتخابات | die Wahl, Wahlen | de verkiezing, verkiezingen | ett val, val
vote | v | to vote | ينتخب، يصوّت | wählen | stemmen | rösta
citizen | n | citizen | مواطن | der Bürger, Bürger | de burger, burgers | en medborgare, medborgare
equal | adj | equal | متساوي | gleich | gelijk | lika
the_more | conj | the more ... the more | كل ما ... كل ما | je ... desto | hoe ... hoe | ju ... desto
council | n | council | مجلس محلي | der Stadtrat, Stadträte | de gemeenteraad, gemeenteraden | kommunfullmäktige
public_space | n | public space | مساحة عامة | der öffentliche Raum | de openbare ruimte | den offentliga platsen
infrastructure | n | infrastructure | بنية تحتية | die Infrastruktur | de infrastructuur | infrastrukturen
rent_control | n | rent control | تحديد الإيجار | die Mietpreisbremse | de huurprijsbeheersing | hyresregleringen
referendum | n | referendum | استفتاء | der Volksentscheid, Volksentscheide | het referendum, referenda | folkomröstningen
transparency | n | transparency | شفافية | die Transparenz | de transparantie | öppenheten
corruption | n | corruption | فساد | die Korruption | de corruptie | korruptionen
council_meeting | n | council meeting | جلسة المجلس | die Ratssitzung, Ratssitzungen | de raadsvergadering | kommunfullmäktigemötet
local_tax | n | local tax | ضريبة محلية | die Gemeindesteuer, Gemeindesteuern | de gemeentebelasting | kommunalskatten
grant | n | grant | منحة | der Zuschuss, Zuschüsse | de subsidie, subsidies | anslaget
complain_city | v | to complain to the council | يشتكي للمجلس | sich beim Rat beschweren | bij de gemeente klagen | klaga hos kommunen
promise_politics | n | election promise | وعد انتخابي | das Wahlversprechen, Wahlversprechen | de verkiezingsbelofte | vallöftet
confidence | n | confidence | ثقة | das Vertrauen | het vertrouwen | förtroendet
sympathy | n | sympathy | تعاطف | das Mitgefühl | het medeleven | medkänslan
""",
        "sentences": """
If I had voted, the result would have been different. | لو كنت صوّت، النتيجة كانت هتبقى مختلفة. | Wenn ich gewählt hätte, wäre das Ergebnis anders gewesen. | Als ik had gestemd, was de uitslag anders geweest. | Om jag hade röstat hade resultatet blivit annorlunda.
The more people vote, the better. | كل ما الناس تصوّت أكتر، كل ما يبقى أحسن. | Je mehr Menschen wählen, desto besser. | Hoe meer mensen stemmen, hoe beter. | Ju fler som röstar, desto bättre.
All citizens have equal rights. | كل المواطنين ليهم حقوق متساوية. | Alle Bürger haben gleiche Rechte. | Alle burgers hebben gelijke rechten. | Alla medborgare har lika rättigheter.
""",
        "grammar": {
            "de": G(("Konjunktiv II past; je ... desto", "الـ Konjunktiv II في الماضي؛ je ... desto"),
                    ("Unreal past: hätte/wäre + participle: Wenn ich gewählt hätte, wäre das Ergebnis anders gewesen. Ich hätte das nicht gemacht. With modal verbs: Ich hätte kommen können.\n\nje + comparative (verb at the end), desto + comparative + verb: Je mehr Menschen wählen, desto besser ist es.",
                     "الماضي غير الحقيقي: hätte/wäre + اسم المفعول: Wenn ich gewählt hätte, wäre das Ergebnis anders gewesen. Ich hätte das nicht gemacht. ومع أفعال الوجه: Ich hätte kommen können.\n\nje + صيغة مقارنة (الفعل في الآخر)، desto + صيغة مقارنة + الفعل: Je mehr Menschen wählen, desto besser ist es."),
                    [("Wenn ich gewählt ___, ...", "hätte", "haben"), ("..., ___ das Ergebnis anders gewesen.", "wäre", "sein"),
                     ("___ mehr Menschen wählen, desto besser.", "Je", "je"), ("Je früher, ___ besser.", "desto", "desto")]),
            "nl": G(("Unreal past; hoe ... hoe", "الماضي غير الحقيقي؛ hoe ... hoe"),
                    ("Unreal past in Dutch often uses the past perfect: Als ik had gestemd, was de uitslag anders geweest. Or with zou: ..., zou de uitslag anders zijn geweest.\n\nThe more ... the more: hoe + comparative ..., hoe + comparative: Hoe meer mensen stemmen, hoe beter. Also: hoe ..., des te ...",
                     "الماضي غير الحقيقي في الهولندي غالبًا بالماضي الأسبق: Als ik had gestemd, was de uitslag anders geweest. أو بـ zou: ..., zou de uitslag anders zijn geweest.\n\nكل ما ... كل ما: hoe + صيغة مقارنة ...، hoe + صيغة مقارنة: Hoe meer mensen stemmen, hoe beter. وكمان: hoe ..., des te ..."),
                    [("Als ik ___ gestemd, ...", "had", "hebben"), ("..., ___ de uitslag anders geweest.", "was", "zijn"),
                     ("___ meer mensen stemmen, hoe beter.", "Hoe", "hoe"), ("..., zou het anders zijn ___.", "geweest", "zijn")]),
            "sv": {"title": ("Past unreal conditions; ju ... desto", "الشرط غير الحقيقي في الماضي؛ ju ... desto"),
 "text": ("If ... had ... would have: Om jag hade röstat, hade resultatet blivit annorlunda. Both halves use hade + supine. You can also say skulle ha: ... skulle resultatet ha blivit annorlunda.\n\nju + comparative ..., desto + comparative = the more ..., the more: Ju fler som röstar, desto bättre. Ju mer jag läser, desto mer förstår jag.",
          "لو كان ... كان ...: Om jag hade röstat, hade resultatet blivit annorlunda (لو كنت صوّت كانت النتيجة اختلفت). الجزئين بـ hade + supinum. وممكن تقول skulle ha كمان.\n\nju + مقارنة ...، desto + مقارنة = كل ما ... كل ما: Ju fler som röstar, desto bättre (كل ما ناس أكتر صوتت كل ما أحسن)."),
 "exercises": [("Om jag ___ röstat, hade resultatet blivit annorlunda.", "hade", "ha"), ("___ fler som röstar, desto bättre.", "Ju", "ju"),
               ("Ju mer jag läser, ___ mer förstår jag.", "desto", "desto"), ("Alla medborgare har ___ rättigheter. (equal)", "lika", "lika")]},
        },
    },
    {
        "key": "u11", "write_en": "a person who is important to you and why", "write_ar": "شخص مهم بالنسبالك وليه",
        "words": """
feeling | n | feeling | إحساس | das Gefühl, Gefühle | het gevoel, gevoelens | en känsla, känslor
happy | adj | happy | مبسوط، سعيد | glücklich | gelukkig | lycklig
sad | adj | sad | زعلان | traurig | verdrietig | ledsen
angry | adj | angry | متضايق، غضبان | wütend | boos | arg
jealous | adj | jealous | غيران | eifersüchtig | jaloers | svartsjuk
trust | v | to trust | يثق | vertrauen | vertrouwen | lita på
wait_for | v | to wait for | يستنى (حد) | warten auf | wachten op | vänta på
think_of | v | to think of | يفكر في | denken an | denken aan | tänka på
be_afraid | v | to be afraid of | يخاف من | Angst haben vor | bang zijn voor | vara rädd för
dream | v | to dream of | يحلم بـ | träumen von | dromen van | drömma om
loneliness | n | loneliness | وحدة | die Einsamkeit | de eenzaamheid | ensamheten
jealousy | n | jealousy | غيرة | die Eifersucht | de jaloezie | svartsjukan
anger | n | anger | غضب | die Wut | de woede | ilskan
hope_n | n | hope | أمل | die Hoffnung, Hoffnungen | de hoop | hoppet
relief | n | relief | ارتياح | die Erleichterung | de opluchting | lättnaden
patience_n | n | patience | صبر | die Geduld | het geduld | tålamodet
empathy | n | empathy | تعاطف | die Empathie | het inlevingsvermogen | empatin
software | n | software | برمجيات | die Software | de software | programvaran
hardware | n | hardware | أجهزة | die Hardware | de hardware | hårdvaran
digital | adj | digital | رقمي | digital | digitaal | digital
hacker | n | hacker | هاكر | der Hacker, Hacker | de hacker, hackers | hackaren
security_online | n | online security | أمان أونلاين | die Sicherheit im Netz | de online veiligheid | nätsäkerheten
update_software | n | update | تحديث | die Aktualisierung, Aktualisierungen | de update, updates | uppdateringen
""",
        "sentences": """
I often think of my family. | بفكر في عيلتي كتير. | Ich denke oft an meine Familie. | Ik denk vaak aan mijn familie. | Jag tänker ofta på min familj.
What are you waiting for? – For the bus. | مستني إيه؟ – الأتوبيس. | Worauf wartest du? – Auf den Bus. | Waarop wacht je? – Op de bus. | Vad väntar du på? – På bussen.
She dreams of a house by the sea. | بتحلم ببيت على البحر. | Sie träumt von einem Haus am Meer. | Ze droomt van een huis aan zee. | Hon drömmer om ett hus vid havet.
""",
        "grammar": {
            "de": G(("Verbs with prepositions; da- and wo- words", "أفعال مع حروف جر؛ كلمات da- وwo-"),
                    ("Many verbs have a fixed preposition: denken an (+acc.), warten auf (+acc.), träumen von (+dat.), Angst haben vor (+dat.), sich freuen auf/über.\n\nFor things, questions use wo(r)- + preposition: Worauf wartest du? Wovon träumst du? Answers can use da(r)-: Ich warte darauf. For people: Auf wen wartest du? Ich warte auf ihn.",
                     "أفعال كتير ليها حرف جر ثابت: denken an (+أكوزاتيف)، warten auf (+أكوزاتيف)، träumen von (+داتيف)، Angst haben vor (+داتيف)، sich freuen auf/über.\n\nللحاجات، السؤال بـ wo(r)- + حرف الجر: Worauf wartest du? Wovon träumst du? والإجابة ممكن بـ da(r)-: Ich warte darauf. وللأشخاص: Auf wen wartest du? Ich warte auf ihn."),
                    [("Ich denke oft ___ meine Familie.", "an", "denken an"), ("___ wartest du? (what for)", "Worauf", "wo + auf"),
                     ("Sie träumt ___ einem Haus.", "von", "träumen von"), ("Ich warte ___. (for it)", "darauf", "da + auf")]),
            "nl": G(("Verbs with prepositions; waar- and er-", "أفعال مع حروف جر؛ waar- وer-"),
                    ("Fixed prepositions: denken aan, wachten op, dromen van, bang zijn voor, houden van.\n\nFor things: waar + preposition in questions (Waarop wacht je? Waarvan droom je?), er + preposition in answers (Ik wacht erop). Often split: Waar wacht je op? Ik wacht er al lang op.\n\nFor people: Op wie wacht je?",
                     "حروف جر ثابتة: denken aan، wachten op، dromen van، bang zijn voor، houden van.\n\nللحاجات: waar + حرف الجر في السؤال (Waarop wacht je? Waarvan droom je?)، وer + حرف الجر في الإجابة (Ik wacht erop). وغالبًا بيتفصلوا: Waar wacht je op? Ik wacht er al lang op.\n\nللأشخاص: Op wie wacht je?"),
                    [("Ik denk vaak ___ mijn familie.", "aan", "denken aan"), ("___ wacht je? (what for)", "Waarop", "waar + op"),
                     ("Ze droomt ___ een huis aan zee.", "van", "dromen van"), ("Ik wacht ___. (for it)", "erop", "er + op")]),
            "sv": {"title": ("Verbs with prepositions", "أفعال بحروف جر ثابتة"),
 "text": ("Many verbs have a fixed preposition, often different from German and Dutch: tänka på (think of), vänta på (wait for), drömma om (dream of), lita på (trust), vara rädd för (be afraid of), tycka om (like).\n\nIn questions the preposition goes to the end: Vad väntar du på? Vem tänker du på?\n\nThe short answer keeps the preposition: På bussen.",
          "أفعال كتير ليها حرف جر ثابت، وغالبًا مختلف عن الألماني والهولندي: tänka på (يفكر في)، vänta på (يستنى)، drömma om (يحلم بـ)، lita på (يثق في)، vara rädd för (يخاف من)، tycka om (يحب).\n\nفي السؤال حرف الجر بيروح للآخر: Vad väntar du på? (مستني إيه؟) Vem tänker du på?\n\nوالرد القصير بيحتفظ بحرف الجر: På bussen."),
 "exercises": [("Jag tänker ofta ___ min familj.", "på", "tänka på"), ("Vad väntar du ___?", "på", "vänta på"),
               ("Hon drömmer ___ ett hus vid havet.", "om", "drömma om"), ("Han är rädd ___ hundar.", "för", "vara rädd för")]},
        },
    },
    {
        "key": "u12", "write_en": "a technology you use every day and how it has changed your life", "write_ar": "تكنولوجيا بتستخدمها كل يوم وغيّرت حياتك إزاي",
        "words": """
science | n | science | علم | die Wissenschaft, Wissenschaften | de wetenschap, wetenschappen | en vetenskap, vetenskaper
invention | n | invention | اختراع | die Erfindung, Erfindungen | de uitvinding, uitvindingen | en uppfinning, uppfinningar
develop | v | to develop | يطوّر | entwickeln | ontwikkelen | utveckla
device | n | device | جهاز | das Gerät, Geräte | het apparaat, apparaten | en apparat, apparater
progress | n | progress | تقدم | der Fortschritt, Fortschritte | de vooruitgang | ett framsteg, framsteg
growing | adj | growing | متزايد | wachsend | groeiend | växande
developed | adj | developed | متطور | entwickelt | ontwikkeld | utvecklad
championship | n | championship | بطولة | die Meisterschaft, Meisterschaften | het kampioenschap | mästerskapet
referee | n | referee | حكم | der Schiedsrichter, Schiedsrichter | de scheidsrechter, scheidsrechters | domaren
stadium | n | stadium | استاد | das Stadion, Stadien | het stadion, stadions | stadion, stadion
member | n | member | عضو | das Mitglied, Mitglieder | het lid, leden | medlemmen
volunteer_work | n | voluntary work | عمل تطوعي | die ehrenamtliche Arbeit | het vrijwilligerswerk | volontärarbetet
abroad_study | n | semester abroad | فصل دراسي بالخارج | das Auslandssemester | het buitenlandsemester | utbytesterminen
tuition_fee | n | tuition fee | رسوم دراسة | die Studiengebühr, Studiengebühren | het collegegeld | studieavgiften
accommodation | n | accommodation | سكن | die Unterkunft, Unterkünfte | de accommodatie, accommodaties | boendet
culture_shock | n | culture shock | صدمة ثقافية | der Kulturschock | de cultuurschok | kulturchocken
enquiry | n | enquiry | استفسار | die Anfrage, Anfragen | de navraag, navragen | förfrågan
course_details | n | course details | تفاصيل الكورس | die Kursdetails | de cursusdetails | kursdetaljerna
""",
        "sentences": """
The newly developed device is very fast. | الجهاز اللي اتطور جديد سريع جدًا. | Das neu entwickelte Gerät ist sehr schnell. | Het nieuw ontwikkelde apparaat is heel snel. | Den nyutvecklade apparaten är mycket snabb.
The growing amount of data is a problem. | كمية البيانات المتزايدة مشكلة. | Die wachsende Menge an Daten ist ein Problem. | De groeiende hoeveelheid gegevens is een probleem. | Den växande mängden data är ett problem.
Research makes progress every day. | البحث بيتقدم كل يوم. | Die Forschung macht jeden Tag Fortschritte. | Het onderzoek boekt elke dag vooruitgang. | Forskningen gör framsteg varje dag.
""",
        "grammar": {
            "de": G(("Participles as adjectives", "اسم الفاعل واسم المفعول كصفات"),
                    ("Present participle = infinitive + d, describes something happening: wachsen → wachsend: die wachsende Menge. Past participle describes something done: entwickeln → entwickelt: das entwickelte Gerät.\n\nBefore a noun both take normal adjective endings: ein schnell wachsender Markt, die neu entwickelten Geräte.",
                     "اسم الفاعل = المصدر + d، بيوصف حاجة بتحصل: wachsen ← wachsend: die wachsende Menge. واسم المفعول بيوصف حاجة اتعملت: entwickeln ← entwickelt: das entwickelte Gerät.\n\nقبل الاسم الاتنين بياخدوا نهايات الصفات العادية: ein schnell wachsender Markt، die neu entwickelten Geräte."),
                    [("die ___ Menge (wachsen)", "wachsende", "wachsen"), ("das neu ___ Gerät (entwickeln)", "entwickelte", "entwickeln"),
                     ("ein ___ Kind (schlafen)", "schlafendes", "schlafen"), ("die ___ Daten (speichern)", "gespeicherten", "speichern")]),
            "nl": G(("Participles as adjectives", "اسم الفاعل واسم المفعول كصفات"),
                    ("Present participle = infinitive + d(e): groeien → groeiend, de groeiende hoeveelheid. Past participle: ontwikkelen → ontwikkeld, het ontwikkelde apparaat. They follow the normal adjective -e rule: een groeiende markt, een ontwikkeld land.\n\nboeken here means to achieve: vooruitgang boeken = to make progress.",
                     "اسم الفاعل = المصدر + d(e): groeien ← groeiend، de groeiende hoeveelheid. واسم المفعول: ontwikkelen ← ontwikkeld، het ontwikkelde apparaat. وبيمشوا على قاعدة ‎-e العادية: een groeiende markt، een ontwikkeld land.\n\nboeken هنا معناها يحقق: vooruitgang boeken = يتقدم."),
                    [("de ___ hoeveelheid (groeien)", "groeiende", "groeien"), ("het nieuw ___ apparaat (ontwikkelen)", "ontwikkelde", "ontwikkelen"),
                     ("een ___ land (ontwikkelen)", "ontwikkeld", "ontwikkelen"), ("Het onderzoek boekt ___.", "vooruitgang", "vooruitgang")]),
            "sv": {"title": ("Participles as adjectives", "اسم الفاعل واسم المفعول كصفة"),
 "text": ("Present participle: -ande / -ende: växa → växande (growing), gå → gående. It works like an adjective that never changes: den växande mängden.\n\nPast participle: utvecklad (developed), stängd, skriven. It agrees like an adjective: en utvecklad apparat, ett utvecklat land, utvecklade länder.\n\nPrefixes can join: nyutvecklad = newly developed.",
          "اسم الفاعل: ‎-ande / ‎-ende: växa ← växande (بيكبر)، gå ← gående. بيشتغل زي صفة مش بتتغير: den växande mängden.\n\nاسم المفعول: utvecklad (متطور)، stängd، skriven. وبيتغير زي الصفة: en utvecklad apparat، ett utvecklat land، utvecklade länder.\n\nوممكن يتلزق فيه حاجة قدامه: nyutvecklad = متطور حديثًا."),
 "exercises": [("Den ___ mängden data är ett problem. (växa)", "växande", "växa"), ("Den nyutvecklade apparaten är ___. (fast)", "snabb", "snabb"),
               ("Ett ___ land. (utvecklad)", "utvecklat", "utvecklad"), ("Forskningen gör ___ varje dag.", "framsteg", "framsteg")]},
        },
    },
    {
        "key": "u13", "write_en": "a sport or hobby you would recommend and why", "write_ar": "رياضة أو هواية تنصح بيها وليه",
        "words": """
team | n | team | فريق | die Mannschaft, Mannschaften | het team, teams | ett lag, lag
match | n | match, game | ماتش | das Spiel, Spiele | de wedstrijd, wedstrijden | en match, matcher
win | v | to win | يكسب | gewinnen | winnen | vinna
lose | v | to lose | يخسر | verlieren | verliezen | förlora
training | n | training | تمرين | das Training | de training, trainingen | en träning
competition | n | competition | مسابقة | der Wettbewerb, Wettbewerbe | de wedstrijd-competitie | en tävling, tävlingar
hobby | n | hobby | هواية | das Hobby, Hobbys | de hobby, hobby's | en hobby, hobbyer
both_and | conj | both ... and | سواء ... أو، الاتنين | sowohl ... als auch | zowel ... als | både ... och
neither_nor | conj | neither ... nor | لا ... ولا | weder ... noch | noch ... noch | varken ... eller
either_or | conj | either ... or | يا ... يا | entweder ... oder | óf ... óf | antingen ... eller
confirmation | n | confirmation | تأكيد | die Bestätigung, Bestätigungen | de bevestiging, bevestigingen | bekräftelsen
polite_closing | n | closing formula | صيغة ختام | die Grußformel, Grußformeln | de slotformule | avslutningsfrasen
deadline_apply | n | application deadline | آخر موعد للتقديم | die Bewerbungsfrist | de aanmeldingstermijn | ansökningstiden
requirement_entry | n | entry requirement | شرط قبول | die Zulassungsvoraussetzung | de toelatingseis | behörighetskravet
""",
        "sentences": """
I like both football and tennis. | بحب الكورة والتنس الاتنين. | Ich mag sowohl Fußball als auch Tennis. | Ik hou zowel van voetbal als van tennis. | Jag gillar både fotboll och tennis.
Our team neither won nor lost. | فريقنا لا كسب ولا خسر. | Unsere Mannschaft hat weder gewonnen noch verloren. | Ons team heeft noch gewonnen noch verloren. | Vårt lag varken vann eller förlorade.
Either we train today or tomorrow. | يا نتمرن النهاردة يا بكرة. | Entweder trainieren wir heute oder morgen. | Óf we trainen vandaag, óf morgen. | Antingen tränar vi i dag eller i morgon.
""",
        "grammar": {
            "de": G(("Two-part conjunctions", "أدوات الربط المزدوجة"),
                    ("sowohl ... als auch = both ... and; weder ... noch = neither ... nor; entweder ... oder = either ... or; nicht nur ... sondern auch = not only ... but also; zwar ... aber = admittedly ... but.\n\nentweder at the start can be followed directly by the verb: Entweder trainieren wir heute oder morgen.",
                     "sowohl ... als auch = الاتنين؛ weder ... noch = لا ... ولا؛ entweder ... oder = يا ... يا؛ nicht nur ... sondern auch = مش بس ... لكن كمان؛ zwar ... aber = صحيح ... بس.\n\nentweder في أول الجملة ممكن ييجي بعدها الفعل على طول: Entweder trainieren wir heute oder morgen."),
                    [("Ich mag sowohl Fußball ___ auch Tennis.", "als", "sowohl ... als auch"), ("Wir haben weder gewonnen ___ verloren.", "noch", "weder ... noch"),
                     ("___ heute oder morgen.", "Entweder", "entweder ... oder"), ("nicht nur schnell, ___ auch stark", "sondern", "nicht nur ... sondern auch")]),
            "nl": G(("Two-part conjunctions", "أدوات الربط المزدوجة"),
                    ("zowel ... als = both ... and; noch ... noch = neither ... nor; óf ... óf = either ... or (with accents for stress); niet alleen ... maar ook = not only ... but also.\n\nNote: German weder ... noch vs. Dutch noch ... noch; German sowohl ... als auch vs. Dutch zowel ... als.",
                     "zowel ... als = الاتنين؛ noch ... noch = لا ... ولا؛ óf ... óf = يا ... يا (بعلامة للتأكيد)؛ niet alleen ... maar ook = مش بس ... لكن كمان.\n\nخلي بالك: الألماني weder ... noch والهولندي noch ... noch؛ والألماني sowohl ... als auch والهولندي zowel ... als."),
                    [("Ik hou zowel van voetbal ___ van tennis.", "als", "zowel ... als"), ("We hebben noch gewonnen ___ verloren.", "noch", "noch ... noch"),
                     ("niet alleen snel, ___ ook sterk", "maar", "niet alleen ... maar ook"), ("___ vandaag, óf morgen.", "Óf", "óf ... óf")]),
            "sv": {"title": ("Two-part conjunctions", "أدوات الربط اللي من جزئين"),
 "text": ("både ... och = both ... and: Jag gillar både fotboll och tennis.\n\nvarken ... eller = neither ... nor: Vårt lag varken vann eller förlorade. In a main clause varken comes after the verb.\n\nantingen ... eller = either ... or: Antingen tränar vi i dag eller i morgon.",
          "både ... och = الاتنين: Jag gillar både fotboll och tennis (بحب الكورة والتنس الاتنين).\n\nvarken ... eller = لا ... ولا: Vårt lag varken vann eller förlorade (فريقنا لا كسب ولا خسر). وفي الجملة الرئيسية varken بتيجي بعد الفعل.\n\nantingen ... eller = يا ... يا: Antingen tränar vi i dag eller i morgon."),
 "exercises": [("Jag gillar ___ fotboll och tennis. (both)", "både", "både ... och"), ("Laget varken vann ___ förlorade.", "eller", "varken ... eller"),
               ("___ tränar vi i dag eller i morgon. (either)", "Antingen", "antingen"), ("Vårt lag ___ i går. (vinna, past)", "vann", "vinna")]},
        },
    },
    {
        "key": "u14", "write_en": "your plans for living or studying abroad", "write_ar": "خططك للعيشة أو الدراسة برة",
        "words": """
foreigner | n | foreigner | أجنبي | der Ausländer, Ausländer | de buitenlander, buitenlanders | en utlänning, utlänningar
culture | n | culture | ثقافة | die Kultur, Kulturen | de cultuur, culturen | en kultur, kulturer
language | n | language | لغة | die Sprache, Sprachen | de taal, talen | ett språk, språk
get_used | v | to get used to | يتعوّد | sich gewöhnen an | wennen aan | vänja sig vid
plan_v | v | to plan | يخطط | planen | plannen | planera
visa | n | visa | فيزا | das Visum, Visa | het visum, visa | ett visum, visum
probably | adv | probably | غالبًا، على الأرجح | wahrscheinlich | waarschijnlijk | förmodligen
""",
        "sentences": """
Next year I will move to Sweden. | السنة الجاية هعزّل السويد. | Nächstes Jahr werde ich nach Schweden ziehen. | Volgend jaar ga ik naar Zweden verhuizen. | Nästa år ska jag flytta till Sverige.
I will probably have homesickness. | غالبًا هيوحشني بلدي. | Ich werde wahrscheinlich Heimweh haben. | Ik zal waarschijnlijk heimwee hebben. | Jag kommer förmodligen att ha hemlängtan.
You get used to a new culture. | الواحد بيتعوّد على ثقافة جديدة. | Man gewöhnt sich an eine neue Kultur. | Je went aan een nieuwe cultuur. | Man vänjer sig vid en ny kultur.
""",
        "grammar": {
            "de": G(("The future with werden", "المستقبل بـ werden"),
                    ("Future = werden + infinitive at the end: Nächstes Jahr werde ich nach Schweden ziehen. ich werde, du wirst, er wird, wir werden, ihr werdet, sie werden.\n\nIn everyday speech the present with a time word is usual: Nächstes Jahr ziehe ich nach Schweden. werden + infinitive also expresses a guess: Er wird wohl krank sein.",
                     "المستقبل = werden + مصدر في الآخر: Nächstes Jahr werde ich nach Schweden ziehen. ich werde, du wirst, er wird, wir werden, ihr werdet, sie werden.\n\nفي الكلام اليومي المضارع مع كلمة وقت هو المعتاد: Nächstes Jahr ziehe ich nach Schweden. وwerden + مصدر بتعبر كمان عن توقع: Er wird wohl krank sein (غالبًا عيان)."),
                    [("Nächstes Jahr ___ ich nach Schweden ziehen.", "werde", "werden"), ("Du ___ Heimweh haben.", "wirst", "werden"),
                     ("Man gewöhnt sich ___ eine neue Kultur.", "an", "an"), ("Er ___ wohl krank sein.", "wird", "werden")]),
            "nl": G(("The future with zullen and gaan", "المستقبل بـ zullen وgaan"),
                    ("Dutch has two futures: gaan + infinitive for plans (Volgend jaar ga ik verhuizen) and zullen + infinitive for predictions and promises (Ik zal waarschijnlijk heimwee hebben. Ik zal je helpen).\n\nzullen: ik zal, jij zult/zal, hij zal, wij zullen.\n\nwennen aan = to get used to: Je went eraan.",
                     "الهولندي فيه مستقبلين: gaan + مصدر للخطط (Volgend jaar ga ik verhuizen)، وzullen + مصدر للتوقعات والوعود (Ik zal waarschijnlijk heimwee hebben. Ik zal je helpen).\n\nzullen: ik zal, jij zult/zal, hij zal, wij zullen.\n\nwennen aan = يتعوّد على: Je went eraan."),
                    [("Volgend jaar ___ ik naar Zweden verhuizen. (plan)", "ga", "gaan"), ("Ik ___ waarschijnlijk heimwee hebben.", "zal", "zullen"),
                     ("Je went ___ een nieuwe cultuur.", "aan", "aan"), ("Wij ___ je helpen. (promise)", "zullen", "zullen")]),
            "sv": {"title": ("The future: ska, kommer att", "المستقبل: ska وkommer att"),
 "text": ("Swedish has no future ending. Use:\n\nska + infinitive for plans and decisions: Nästa år ska jag flytta till Sverige.\n\nkommer att + infinitive for predictions: Jag kommer förmodligen att ha hemlängtan.\n\nThe present with a time word also works: I morgon flyttar jag.",
          "السويدي مفيهوش نهاية للمستقبل. بنستخدم:\n\nska + مصدر للخطط والقرارات: Nästa år ska jag flytta till Sverige (السنة الجاية هعزّل السويد).\n\nkommer att + مصدر للتوقعات: Jag kommer förmodligen att ha hemlängtan (غالبًا هيوحشني بلدي).\n\nوالمضارع مع كلمة وقت ينفع كمان: I morgon flyttar jag."),
 "exercises": [("Nästa år ___ jag flytta till Sverige. (plan)", "ska", "ska"), ("Jag kommer ___ ha hemlängtan.", "att", "kommer att"),
               ("Man vänjer sig ___ en ny kultur.", "vid", "vänja sig vid"), ("Det ___ att regna i morgon. (prediction)", "kommer", "kommer att")]},
        },
    },
    {
        "key": "u15", "write_en": "a formal email asking for information about a course", "write_ar": "إيميل رسمي تسأل فيه عن معلومات كورس",
        "words": """
request | n | request | طلب | die Anfrage, Anfragen | het verzoek, verzoeken | en förfrågan, förfrågningar
inform | v | to inform | يبلّغ | informieren | informeren | informera
attach | v | to attach | يرفق | anhängen | bijvoegen | bifoga
reply_n | n | reply | رد | die Antwort, Antworten | het antwoord, antwoorden | ett svar, svar
regards | phr | kind regards | مع خالص التحية | mit freundlichen Grüßen | met vriendelijke groet | med vänliga hälsningar
dear_formal | phr | Dear Sir or Madam | السادة الأفاضل | sehr geehrte Damen und Herren | geachte heer, mevrouw | till berörda
confirm | v | to confirm | يأكّد | bestätigen | bevestigen | bekräfta
cancel | v | to cancel | يلغي | absagen | afzeggen | ställa in
registration | n | registration | تسجيل | die Anmeldung, Anmeldungen | de aanmelding, aanmeldingen | en anmälan, anmälningar
grateful | adj | grateful | ممتن | dankbar | dankbaar | tacksam
""",
        "sentences": """
I would be grateful for a quick reply. | أكون ممتن لو رديتوا بسرعة. | Für eine schnelle Antwort wäre ich Ihnen dankbar. | Ik zou u dankbaar zijn voor een snel antwoord. | Jag vore tacksam för ett snabbt svar.
Please find my CV attached. | مرفق السي في بتاعي. | Im Anhang finden Sie meinen Lebenslauf. | Bijgevoegd vindt u mijn cv. | Bifogat finns mitt cv.
I would like to confirm my registration. | حابب أأكد تسجيلي. | Ich möchte meine Anmeldung bestätigen. | Ik wil graag mijn aanmelding bevestigen. | Jag vill bekräfta min anmälan.
""",
        "grammar": {
            "de": G(("Formal register and nominal style", "الأسلوب الرسمي والأسلوب الاسمي"),
                    ("Formal letters use Sie, Ihnen, Ihr with capitals, and open with Sehr geehrte Damen und Herren, / Sehr geehrter Herr Weber, / Sehr geehrte Frau Klein, and close with Mit freundlichen Grüßen.\n\nWritten German likes nouns instead of verbs: anmelden → die Anmeldung, antworten → die Antwort: Für eine schnelle Antwort wäre ich dankbar (instead of: wenn Sie schnell antworten). Polite forms: Ich möchte ..., Könnten Sie ...?, Ich wäre Ihnen dankbar, wenn ...",
                     "الجوابات الرسمية بتستخدم Sie وIhnen وIhr بحرف كبير، وبتبدأ بـ Sehr geehrte Damen und Herren, / Sehr geehrter Herr Weber, / Sehr geehrte Frau Klein، وتخلص بـ Mit freundlichen Grüßen.\n\nالألماني المكتوب بيحب الأسماء بدل الأفعال: anmelden ← die Anmeldung، antworten ← die Antwort: Für eine schnelle Antwort wäre ich dankbar (بدل: wenn Sie schnell antworten). والصيغ المؤدبة: Ich möchte ...، Könnten Sie ...?، Ich wäre Ihnen dankbar, wenn ..."),
                    [("Sehr ___ Damen und Herren,", "geehrte", "geehrt"), ("Mit freundlichen ___", "Grüßen", "Gruß"),
                     ("___ Sie mir bitte helfen? (polite, können)", "Könnten", "können"), ("Ich möchte meine ___ bestätigen. (anmelden → noun)", "Anmeldung", "anmelden")]),
            "nl": G(("Formal register in emails", "الأسلوب الرسمي في الإيميلات"),
                    ("Formal Dutch uses u and uw (lower case): Kunt u mij informeren? Ik stuur u mijn cv.\n\nOpenings: Geachte heer Jansen, / Geachte mevrouw De Vries, / Geachte heer, mevrouw,. Closing: Met vriendelijke groet.\n\nPolite phrases: Ik zou graag ... willen, Zou u ... kunnen ...?, Bijgevoegd vindt u ...",
                     "الهولندي الرسمي بيستخدم u وuw (بحرف صغير): Kunt u mij informeren? Ik stuur u mijn cv.\n\nالبداية: Geachte heer Jansen, / Geachte mevrouw De Vries, / Geachte heer, mevrouw,. والنهاية: Met vriendelijke groet.\n\nتعبيرات مؤدبة: Ik zou graag ... willen، Zou u ... kunnen ...?، Bijgevoegd vindt u ..."),
                    [("___ heer Jansen,", "Geachte", "geacht"), ("Met vriendelijke ___", "groet", "groet"),
                     ("___ u mij kunnen helpen?", "Zou", "zullen"), ("Bijgevoegd vindt u ___ cv. (my)", "mijn", "mijn")]),
            "sv": {"title": ("Formal register: du, ni and letters", "اللغة الرسمية: du وni والجوابات"),
 "text": ("In Sweden almost everyone says du, even to a boss or a stranger. ni for one person sounds old-fashioned or very formal; ni is normal for several people.\n\nEmails often begin Hej + name, even when formal. End with Med vänliga hälsningar.\n\nPolite forms: Jag vore tacksam för ... (I would be grateful for), Jag skulle vilja ... , Bifogat finns ... (Please find attached).",
          "في السويد تقريبًا كله بيقول du، حتى للمدير أو حد غريب. ni لشخص واحد بتبان قديمة أو رسمية جدًا، وni عادية لكذا شخص.\n\nالإيميلات غالبًا بتبدأ بـ Hej + الاسم حتى لو رسمية، وبتخلص بـ Med vänliga hälsningar (مع أطيب التحيات).\n\nصيغ مؤدبة: Jag vore tacksam för ... (أكون ممتن لـ)، Jag skulle vilja ...، Bifogat finns ... (مرفق ...)."),
 "exercises": [("Jag ___ tacksam för ett snabbt svar.", "vore", "vara"), ("Med vänliga ___", "hälsningar", "hälsning"),
               ("Jag skulle ___ bekräfta min anmälan.", "vilja", "vilja"), ("___ finns mitt cv. (attached)", "Bifogat", "bifoga")]},
        },
    },
]
