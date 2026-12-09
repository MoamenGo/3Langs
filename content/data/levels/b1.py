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
        "key": "u01",
        "pos": 1, "write_en": "how you learn best and a good teacher you remember", "write_ar": "إزاي بتتعلم أحسن ومدرس كويس فاكره",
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
effort | n | effort | مجهود | die Anstrengung, Anstrengungen | de inspanning, inspanningen | ansträngningen
progress | n | progress | تقدم | der Fortschritt | de vooruitgang | framstegen
motivation | n | motivation | دافع | die Motivation | de motivatie | motivationen
discipline | n | discipline | انضباط | die Disziplin | de discipline | disciplinen
curiosity | n | curiosity | فضول | die Neugier | de nieuwsgierigheid | nyfikenheten
seminar | n | seminar | سيمنار | das Seminar, Seminare | het seminar, seminars | seminariet, seminarierna
tutor | n | tutor | مدرس خصوصي | der Tutor, Tutoren | de begeleider, begeleiders | handledaren
graduate | v | to graduate | يتخرج | absolvieren | afstuderen | ta examen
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
textbook | n | textbook | كتاب دراسي | das Lehrbuch, Lehrbücher | het leerboek, leerboeken | läroboken
vocabulary | n | vocabulary | مفردات | der Wortschatz | de woordenschat | ordförrådet
grammar_rule | n | grammar rule | قاعدة نحوية | die Grammatikregel, Grammatikregeln | de grammaticaregel | grammatikregeln
fluency | n | fluency | طلاقة | die Geläufigkeit | de vloeiendheid | flytet
translation | n | translation | ترجمة | die Übersetzung, Übersetzungen | de vertaling, vertalingen | översättningen
revision | n | revision | مراجعة | die Wiederholung, Wiederholungen | de herhaling, herhalingen | repetitionen
plagiarism | n | plagiarism | سرقة علمية | das Plagiat, Plagiate | het plagiaat | plagiatet
distance_learning | n | distance learning | تعلم عن بعد | der Fernunterricht | het afstandsonderwijs | distansundervisningen
improvement | n | improvement | تحسين | die Verbesserung, Verbesserungen | de verbetering, verbeteringen | förbättringen
future | n | future | المستقبل | die Zukunft | de toekomst | en framtid
tuition_fee | n | tuition fee | رسوم دراسة | die Studiengebühr, Studiengebühren | het collegegeld | studieavgiften
course_details | n | course details | تفاصيل الكورس | die Kursdetails | de cursusdetails | kursdetaljerna
enrolment | n | enrolment | تسجيل | die Einschreibung, Einschreibungen | de inschrijving, inschrijvingen | inskrivningen
attendance | n | attendance | حضور | die Anwesenheit | de aanwezigheid | närvaron
absence_edu | n | absence | غياب | die Abwesenheit, Abwesenheiten | de afwezigheid | frånvaron
graduate_v | v | to graduate | يتخرج | abschließen | afstuderen | ta examen
dropout | n | dropout | منقطع عن الدراسة | der Schulabbrecher, Schulabbrecher | de schoolverlater, schoolverlaters | avhopparen
literacy | n | literacy | إلمام بالقراءة | die Lesefähigkeit | de geletterdheid | läskunnigheten
numeracy | n | numeracy | مهارة حسابية | die Rechenfähigkeit | de rekenvaardigheid | räknefärdigheten
vocational | adj | vocational | مهني | berufsbildend | beroepsgericht | yrkesinriktad
bilingual | adj | bilingual | ثنائي اللغة | zweisprachig | tweetalig | tvåspråkig
grammar_b1 | n | grammar | قواعد | die Grammatik, Grammatiken | de grammatica | grammatiken
motivate | v | to motivate | يحفز | motivieren | motiveren | motivera
curious | adj | curious | فضولي | neugierig | nieuwsgierig | nyfiken
comprehension | n | comprehension | استيعاب | das Verständnis | het begrip | förståelsen
knowledge_b1 | n | knowledge | معرفة | die Kenntnis, Kenntnisse | de kennis | kunskapen
insight | n | insight | بصيرة | die Erkenntnis, Erkenntnisse | het inzicht, inzichten | insikten
expectation | n | expectation | توقع | die Erwartung, Erwartungen | de verwachting, verwachtingen | förväntan
selection | n | selection | اختيار | die Auswahl, Auswahlen | de selectie, selecties | urvalet
planning | n | planning | تخطيط | die Planung, Planungen | de planning | planeringen
comparison_edu | n | self-assessment | تقييم ذاتي | die Selbsteinschätzung, Selbsteinschätzungen | de zelfevaluatie | självskattningen
lecture_hall | n | lecture hall | مدرج | der Hörsaal, Hörsäle | de collegezaal, collegezalen | föreläsningssalen
campus | n | campus | حرم جامعي | der Campus, Campus | de campus, campussen | campus
student_union | n | student council | اتحاد طلاب | der Studierendenausschuss | de studentenraad | studentkåren
advanced_course | n | advanced course | دورة متقدمة | der Aufbaukurs, Aufbaukurse | de vervolgcursus, vervolgcursussen | fortsättningskursen
tutorial | n | tutorial | درس تطبيقي | die Übung, Übungen | het werkcollege, werkcolleges | övningen
paragraph | n | paragraph | فقرة | der Absatz, Absätze | de alinea, alinea's | stycket
""",
        "sentences": """
Last year I passed the exam. | السنة اللي فاتت نجحت في الامتحان. | Letztes Jahr bestand ich die Prüfung. | Vorig jaar slaagde ik voor het examen. | Förra året klarade jag tentan.
The teacher explained the grammar very well. | المدرس شرح القواعد كويس جدًا. | Die Lehrerin erklärte die Grammatik sehr gut. | De lerares legde de grammatica heel goed uit. | Läraren förklarade grammatiken mycket bra.
I want to improve my knowledge. | عايز أحسّن معرفتي. | Ich möchte mein Wissen verbessern. | Ik wil mijn kennis verbeteren. | Jag vill förbättra mina kunskaper.
I passed the exam and now I study at university. | نجحت في الامتحان ودلوقتي بدرس في الجامعة. | Ich habe die Prüfung bestanden und studiere jetzt an der Universität. | Ik ben geslaagd voor het examen en studeer nu aan de universiteit. | Jag klarade tentan och studerar nu på universitetet.
This course improves your ability to explain your ideas. | الكورس ده بيحسن قدرتك على شرح أفكارك. | Dieser Kurs verbessert deine Fähigkeit, deine Ideen zu erklären. | Deze cursus verbetert je vermogen om je ideeën uit te leggen. | Den här kursen förbättrar din förmåga att förklara dina idéer.
My favourite subject is history, but I find the exams difficult. | مادتي المفضلة التاريخ، بس الامتحانات صعبة عندي. | Mein Lieblingsfach ist Geschichte, aber ich finde die Prüfungen schwierig. | Mijn favoriete vak is geschiedenis, maar ik vind de examens moeilijk. | Mitt favoritämne är historia men jag tycker att tentorna är svåra.
Education gives young people better chances. | التعليم بيدي للشباب فرص أحسن. | Bildung gibt jungen Menschen bessere Chancen. | Onderwijs geeft jongeren betere kansen. | Utbildning ger unga bättre möjligheter.
I do not understand this exercise; can you explain it again? | مش فاهم التمرين ده، تقدر تشرحه تاني؟ | Ich verstehe diese Übung nicht; kannst du sie noch einmal erklären? | Ik begrijp deze oefening niet; kun je die nog eens uitleggen? | Jag förstår inte den här övningen; kan du förklara den igen?
I understand your argument, but I see the problem from another perspective. | فاهم حجتك، بس شايف المشكلة من منظور تاني. | Ich verstehe dein Argument, aber ich sehe das Problem aus einer anderen Perspektive. | Ik begrijp je argument, maar ik zie het probleem vanuit een ander perspectief. | Jag förstår ditt argument men jag ser problemet ur ett annat perspektiv.
The training course is part of my qualification. | الدورة التدريبية جزء من مؤهلي. | Der Lehrgang ist Teil meiner Qualifikation. | De cursus is een deel van mijn kwalificatie. | Utbildningen är en del av min kvalifikation.
Research makes progress every day. | البحث بيتقدم كل يوم. | Die Forschung macht jeden Tag Fortschritte. | Het onderzoek boekt elke dag vooruitgang. | Forskningen gör framsteg varje dag.
The lecture starts at nine and the seminar at eleven. | المحاضرة بتبدأ تسعة والسيمينار حداشر. | Die Vorlesung beginnt um neun und das Seminar um elf. | Het college begint om negen en het seminar om elf. | Föreläsningen börjar nio och seminariet elva.
The scholarship covers the tuition fee for one semester. | المنحة بتغطي مصاريف الدراسة لترم واحد. | Das Stipendium deckt die Studiengebühr für ein Semester. | De beurs dekt het collegegeld voor één semester. | Stipendiet täcker studieavgiften för en termin.
Attendance is a prerequisite for the exam. | الحضور شرط مسبق للامتحان. | Die Anwesenheit ist eine Voraussetzung für die Prüfung. | Aanwezigheid is een voorwaarde voor het examen. | Närvaro är ett förkunskapskrav för tentan.
I need your feedback on the first paragraph of my essay. | محتاج ملاحظاتك على الفقرة الأولى في مقالي. | Ich brauche deine Rückmeldung zum ersten Absatz meines Aufsatzes. | Ik heb je feedback nodig op de eerste alinea van mijn opstel. | Jag behöver din återkoppling på första stycket i min uppsats.
She graduated with a good degree and a certificate in numeracy. | هي اتخرجت بدرجة كويسة وشهادة في المهارات الحسابية. | Sie schloss mit einem guten Abschluss und einem Zertifikat in Rechenfähigkeit ab. | Ze studeerde af met een goede graad en een certificaat in rekenvaardigheid. | Hon tog examen med bra betyg och ett intyg i räknefärdighet.
Bilingual pupils often reach a high level of literacy. | التلامذة اللي بيتكلموا لغتين بيوصلوا لمستوى عالي في القراءة. | Zweisprachige Schüler erreichen oft ein hohes Niveau in der Lesefähigkeit. | Tweetalige leerlingen bereiken vaak een hoog niveau in geletterdheid. | Tvåspråkiga elever når ofta en hög nivå av läskunnighet.
To improve your pronunciation, practise ten minutes a day. | عشان تحسن نطقك، اتمرن عشر دقايق كل يوم. | Um deine Aussprache zu verbessern, übe täglich zehn Minuten. | Om je uitspraak te verbeteren, oefen je tien minuten per dag. | För att förbättra ditt uttal, öva tio minuter om dagen.
With discipline and patience she makes progress, and her motivation grows. | بالانضباط والصبر بتعمل تقدم، وحماسها بيكبر. | Mit Disziplin und Geduld macht sie Fortschritte, und ihre Motivation wächst. | Met discipline en geduld boekt ze vooruitgang en haar motivatie groeit. | Med disciplin och tålamod gör hon framsteg och hennes motivation växer.
The tutor gives feedback, and curiosity helps more than memorising. | المدرّس بيدي ملاحظات، والفضول بيساعد أكتر من الحفظ. | Der Tutor gibt Rückmeldung, und Neugier hilft mehr als auswendig lernen. | De begeleider geeft feedback en nieuwsgierigheid helpt meer dan uit het hoofd leren. | Handledaren ger återkoppling och nyfikenhet hjälper mer än att memorera.
To pass the exam you need effort and the ability to concentrate. | عشان تنجح في الامتحان محتاج مجهود وقدرة على التركيز. | Um die Prüfung zu bestehen, brauchst du Anstrengung und die Fähigkeit, sich zu konzentrieren. | Om het examen te halen heb je inspanning en het vermogen je te concentreren nodig. | För att klara examen behöver du ansträngning och förmågan att koncentrera sig.
""",
                "text": {'slug': 'starting_school_again',
 'title': {'de': 'Warum ich noch einmal angefangen habe', 'nl': 'Waarom ik opnieuw ben begonnen', 'sv': 'Varför jag började om'},
 'body': {'de': 'Mit siebzehn habe ich die Schule ohne Abschluss verlassen. Ich arbeitete in einem Lager und verdiente wenig. Mit fünfundzwanzig habe ich mich für einen Abendkurs angemeldet. Der '
                'Unterricht war anstrengend: tagsüber Arbeit, abends Vorlesungen. Meine Anwesenheit war nicht immer perfekt, und einmal habe ich eine Prüfung nicht bestanden. Aber die Rückmeldung '
                'meiner Lehrerin war klar: Du lernst langsam, aber du lernst richtig. Nach zwei Semestern hatte ich mein Zertifikat. Bildung ist kein Wettlauf.',
          'nl': 'Op mijn zeventiende verliet ik de school zonder diploma. Ik werkte in een magazijn en verdiende weinig. Op mijn vijfentwintigste schreef ik me in voor een avondcursus. De lessen '
                "waren zwaar: overdag werk, 's avonds colleges. Mijn aanwezigheid was niet altijd perfect en één keer slaagde ik niet voor een examen. Maar de feedback van mijn lerares was "
                'duidelijk: je leert langzaam, maar je leert het goed. Na twee semesters had ik mijn certificaat. Onderwijs is geen wedstrijd.',
          'sv': 'När jag var sjutton lämnade jag skolan utan betyg. Jag arbetade på ett lager och tjänade lite. När jag var tjugofem anmälde jag mig till en kvällskurs. Undervisningen var tuff: '
                'arbete på dagen, föreläsningar på kvällen. Min närvaro var inte alltid perfekt och en gång klarade jag inte en tenta. Men min lärares återkoppling var tydlig: du lär dig långsamt, '
                'men du lär dig rätt. Efter två terminer hade jag mitt intyg. Utbildning är inget lopp.'},
 'en': 'At seventeen I left school without a qualification. I worked in a warehouse and earned little. At twenty-five I signed up for an evening course. The lessons were hard: work during the day, '
       "lectures in the evening. My attendance was not always perfect, and once I failed an exam. But my teacher's feedback was clear: you learn slowly, but you learn it properly. After two "
       'semesters I had my certificate. Education is not a race.',
 'ar': 'في سبعتاشر سنة سبت المدرسة من غير شهادة. اشتغلت في مخزن وكنت بقبض قليل. في خمسة وعشرين سنة سجلت في كورس مسائي. الدروس كانت تعب: شغل بالنهار ومحاضرات بالليل. حضوري مكانش دايما كامل، ومرة م '
       'نجحتش في امتحان. بس ملاحظات المدرسة كانت واضحة: بتتعلم ببطء، بس بتتعلم صح. بعد ترمين أخدت الشهادة. التعليم مش سباق.',
 'glossary': ['feedback', 'attendance', 'pass_exam'],
 'questions': {'de': [('Mit wie vielen Jahren verließ er die Schule?', ['Mit fünfzehn', 'Mit siebzehn', 'Mit fünfundzwanzig'], 1),
                      ('Wann hatte er Unterricht?', ['Am Morgen', 'Am Abend', 'Am Wochenende'], 1),
                      ('Was sagte die Lehrerin?', ['Du lernst zu langsam', 'Du lernst langsam, aber richtig', 'Du solltest aufhören'], 1)],
               'nl': [('Hoe oud was hij toen hij de school verliet?', ['Vijftien', 'Zeventien', 'Vijfentwintig'], 1),
                      ('Wanneer had hij les?', ['In de ochtend', 'In de avond', 'In het weekend'], 1),
                      ('Wat zei de lerares?', ['Je leert te langzaam', 'Je leert langzaam, maar goed', 'Je moet stoppen'], 1)],
               'sv': [('Hur gammal var han när han lämnade skolan?', ['Femton', 'Sjutton', 'Tjugofem'], 1),
                      ('När hade han lektioner?', ['På morgonen', 'På kvällen', 'På helgen'], 1),
                      ('Vad sade läraren?', ['Du lär dig för långsamt', 'Du lär dig långsamt men rätt', 'Du borde sluta'], 1)]}},
        "grammar": {
            "de": G(("The Präteritum", "الماضي البسيط (Präteritum)"),
                    ("In writing and stories German uses the Präteritum. Regular verbs: stem + -te: ich erklärte, du erklärtest, er erklärte, wir erklärten. Irregular verbs change their vowel and have no ending for ich/er: gehen → ging, kommen → kam, bestehen → bestand, verstehen → verstand.\n\nModal verbs: konnte, musste, wollte, durfte, sollte.",
                     "في الكتابة والحكايات الألماني بيستخدم الـ Präteritum. الأفعال المنتظمة: الجذر + ‎-te: ich erklärte, du erklärtest, er erklärte, wir erklärten. والشاذة بيتغير حرفها المتحرك ومن غير نهاية مع ich/er: gehen ← ging، kommen ← kam، bestehen ← bestand، verstehen ← verstand.\n\nالأفعال الناقصة: konnte، musste، wollte، durfte، sollte."),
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
        "key": "u02",
        "pos": 4, "write_en": "an application email for a job you would like", "write_ar": "إيميل تقديم على شغلانة نفسك فيها",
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
contract_type | n | permanent contract | عقد دائم | der unbefristete Vertrag | het vaste contract | en tillsvidareanställning 
overtime_pay | n | overtime pay | أجر إضافي | die Überstundenvergütung | de overwerkvergoeding | övertidsersättningen
training_on_job | n | further training | تدريب إضافي | die Fortbildung, Fortbildungen | de bijscholing, bijscholingen | vidareutbildningen
ambition_job | n | career goal | هدف مهني | das Berufsziel, Berufsziele | het loopbaandoel, loopbaandoelen | karriärmålet
candidate | n | candidate | متقدم للوظيفة | der Bewerber, Bewerber | de kandidaat, kandidaten | kandidaten, kandidaterna
feedback_work | n | performance review | تقييم أداء | die Leistungsbeurteilung | het functioneringsgesprek | medarbetarsamtalet
freelance | adj | freelance | فريلانس | freiberuflich | freelance | frilans
shortlist | n | shortlist | قائمة مختصرة | die Auswahlliste, Auswahllisten | de shortlist, shortlists | slutlistan
reference_letter | n | reference letter | خطاب توصية | das Empfehlungsschreiben | de aanbevelingsbrief | rekommendationsbrevet
job_advert | n | job advert | إعلان وظيفة | die Stellenanzeige, Stellenanzeigen | de vacature, vacatures | platsannonsen
full_time_job | n | full-time job | شغل كامل الوقت | die Vollzeitstelle, Vollzeitstellen | de fulltimebaan, fulltimebanen | heltidsjobbet
home_office | n | working from home | شغل من البيت | das Homeoffice | het thuiswerken | distansarbetet
supervisor | n | supervisor | مشرف | der Vorgesetzte, Vorgesetzten | de leidinggevende, leidinggevenden | chefen
strike_n | n | strike | إضراب | der Streik, Streiks | de staking, stakingen | strejken
holiday_entitlement | n | holiday entitlement | رصيد الإجازات | der Urlaubsanspruch | de vakantiedagen | semesterdagarna
maternity_leave | n | parental leave | إجازة وضع | die Elternzeit | het ouderschapsverlof | föräldraledigheten
workplace | n | workplace | مكان العمل | der Arbeitsplatz, Arbeitsplätze | de werkplek, werkplekken | arbetsplatsen
safety_at_work | n | safety at work | سلامة العمل | die Arbeitssicherheit | de veiligheid op het werk | arbetssäkerheten
review_n | n | review | نقد | die Kritik, Kritiken | de recensie, recensies | recensionen
recruitment | n | recruitment | استقطاب موظفين | die Personalbeschaffung | de werving | rekryteringen
redundancy | n | redundancy | تسريح | die Personalreduzierung, Personalreduzierungen | het ontslag om bedrijfsredenen | arbetsbristen
cover_letter | n | cover letter | خطاب تقديم | das Anschreiben, Anschreiben | de sollicitatiebrief, sollicitatiebrieven | personliga brevet
apprentice | n | apprentice | متدرب مهني | der Auszubildende, Auszubildenden | de stagiair, stagiairs | lärlingen
equipment | n | equipment | معدات | die Ausrüstung, Ausrüstungen | de uitrusting | utrustningen
flexible_b1 | adj | flexible | مرن | flexibel | flexibel | flexibel
efficiency_work | n | productivity | إنتاجية | die Produktivität | de productiviteit | produktiviteten
wage_gap | n | pay gap | فجوة الأجور | die Lohnlücke, Lohnlücken | de loonkloof | lönegapet
retirement | n | retirement | تقاعد | der Ruhestand | het pensioen | pensioneringen
seniority | n | seniority | أقدمية | das Dienstalter | de anciënniteit | anställningstiden
turnover | n | staff turnover | دوران الموظفين | die Personalfluktuation | het personeelsverloop | personalomsättningen
retention | n | retention | الاحتفاظ بالموظفين | die Mitarbeiterbindung | het behoud van personeel | personalbehållet
promotion_path | n | career path | مسار وظيفي | die Laufbahn, Laufbahnen | het loopbaantraject | karriärvägen
job_rotation | n | shift plan | جدول ورديات | der Schichtplan, Schichtpläne | het dienstrooster | skiftschemat
mentor | n | mentor | مرشد مهني | der Mentor, Mentoren | de mentor, mentoren | mentorn
coaching | n | coaching | تدريب فردي | das Coaching | de coaching | coachningen
workshop_n | n | workshop | ورشة عمل | der Workshop, Workshops | de workshop, workshops | workshoppen
temp_work | n | temporary work | عمل مؤقت | die Zeitarbeit | het uitzendwerk | bemanningsarbetet
shift_work | n | shift work | عمل بالورديات | die Schichtarbeit | het ploegendienst | skiftarbetet
redundancy_pay | n | severance pay | تعويض إنهاء خدمة | die Abfindung, Abfindungen | de ontslagvergoeding | avgångsvederlaget
academic_supervisor | n | supervisor | مشرف أكاديمي | der Betreuer, Betreuer | de begeleider, begeleiders | handledaren
workload_study | n | study load | عبء الدراسة | die Arbeitsbelastung im Studium | de studiedruk | studiebördan
qualification_level | n | level | مستوى | das Niveau, Niveaus | het niveau, niveaus | nivån
""",
        "sentences": """
I am applying for a job that suits me. | بقدّم على شغلانة تناسبني. | Ich bewerbe mich um eine Stelle, die zu mir passt. | Ik solliciteer naar een functie die bij me past. | Jag söker en tjänst som passar mig.
This is the contract that I signed. | ده العقد اللي مضيته. | Das ist der Vertrag, den ich unterschrieben habe. | Dit is het contract dat ik heb ondertekend. | Det här är kontraktet som jag skrev under.
The customer wants to speak to the manager. | الزبون عايز يكلم المدير. | Der Kunde möchte mit dem Chef sprechen. | De klant wil de manager spreken. | Kunden vill prata med chefen.
Inflation and unemployment are the main topics of the debate. | التضخم والبطالة أهم مواضيع المناقشة. | Inflation und Arbeitslosigkeit sind die Hauptthemen der Debatte. | Inflatie en werkloosheid zijn de belangrijkste onderwerpen van het debat. | Inflation och arbetslöshet är debattens huvudämnen.
The trade union started a negotiation about the workload. | النقابة بدأت مفاوضات عن حجم العمل. | Die Gewerkschaft begann eine Verhandlung über die Arbeitsbelastung. | De vakbond begon een onderhandeling over de werkdruk. | Facket inledde en förhandling om arbetsbelastningen.
He sent his cover letter and his reference to the department. | بعت خطاب التقديم والتوصية للقسم. | Er schickte sein Anschreiben und sein Zeugnis an die Abteilung. | Hij stuurde zijn sollicitatiebrief en zijn referentie naar de afdeling. | Han skickade sitt personliga brev och sin referens till avdelningen.
After the internship she got a full-time job, and later a promotion. | بعد التدريب أخدت شغل دوام كامل وبعدين ترقية. | Nach dem Praktikum bekam sie eine Vollzeitstelle und später eine Beförderung. | Na de stage kreeg ze een fulltimebaan en later promotie. | Efter praktiken fick hon en heltidstjänst och senare befordran.
Remote work is flexible, but it needs good teamwork. | العمل عن بعد مرن، بس محتاج عمل جماعي كويس. | Homeoffice ist flexibel, braucht aber gute Teamarbeit. | Thuiswerken is flexibel, maar het vraagt goed teamwork. | Distansarbete är flexibelt men kräver bra lagarbete.
Unemployed applicants need work experience and a qualification. | المتقدمين العاطلين محتاجين خبرة ومؤهل. | Arbeitslose Bewerber brauchen Berufserfahrung und eine Qualifikation. | Werkloze kandidaten hebben werkervaring en een kwalificatie nodig. | Arbetslösa kandidater behöver arbetserfarenhet och en kvalifikation.
The salary negotiation is a prerequisite for the permanent contract. | التفاوض على الراتب شرط للعقد الدائم. | Die Gehaltsverhandlung ist die Voraussetzung für den unbefristeten Vertrag. | De salarisonderhandeling is de vereiste voor het vaste contract. | Löneförhandlingen är förutsättningen för den tillsvidareanställning.
Overtime pay and further training are part of the career goal. | أجر الساعات الإضافية والتدريب المستمر جزء من هدف المسار المهني. | Überstundenvergütung und Fortbildung gehören zum Berufsziel. | Overwerkvergoeding en bijscholing horen bij het loopbaandoel. | Övertidsersättning och vidareutbildning hör till karriärmålet.
Freelancers have a performance review once a year. | المستقلين عندهم تقييم أداء مرة في السنة. | Freiberuflich Tätige haben einmal im Jahr eine Leistungsbeurteilung. | Freelancers hebben één keer per jaar een functioneringsgesprek. | Frilansare har ett medarbetarsamtal en gång om året.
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
        "key": "u03",
        "pos": 2, "write_en": "rules for living together in a shared flat", "write_ar": "قواعد للعيشة في شقة مشتركة",
        "words": """
flatmate | n | flatmate | شريك في السكن | der Mitbewohner, Mitbewohner | de huisgenoot, huisgenoten | en rumskamrat, rumskamrater
rule | n | rule | قاعدة | die Regel, Regeln | de regel, regels | en regel, regler
noise | n | noise | دوشة | der Lärm | het lawaai | ett oväsen
clean | v | to clean | ينضّف | putzen | schoonmaken | städa
rubbish | n | rubbish | زبالة | der Müll | het afval | sopor
share | v | to share | يشارك، يقسم | teilen | delen | dela
complain | v | to complain | يشتكي | sich beschweren | klagen | klaga
conflict | n | conflict | خلاف | der Konflikt, Konflikte | het conflict, conflicten | en konflikt, konflikter
let | v | to let, to have (something done) | يخلّي | lassen | laten | låta
house_rule | n | house rule | قاعدة في الشقة | die Hausordnung, Hausordnungen | het huisreglement, huisreglementen | ordningsregeln
tidy | adj | tidy | مرتب | ordentlich | netjes | städad
chore | n | chore | شغل البيت | die Hausarbeit, Hausarbeiten | het huishoudelijk werk | hushållssysslan
argue_flat | v | to argue about | يتخانق على | sich streiten über | ruziemaken over | gräla om
guest_visit | n | visitor | زائر | der Besuch, Besuche | het bezoek, bezoeken | besöket, besöken
quiet_hours | n | quiet hours | ساعات الهدوء | die Ruhezeiten | de stille uren | tysta timmarna
repair_request | n | repair request | طلب إصلاح | die Reparaturmeldung, Reparaturmeldungen | de reparatieaanvraag | reparationsanmälan
sublet | v | to sublet | يؤجر من الباطن | untervermieten | onderverhuren | hyra ut i andra hand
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
termination_notice | n | notice to quit | إخطار إخلاء | die Kündigung der Wohnung | de opzegging van de huur | uppsägningen av lägenheten
inventory | n | inventory | جرد | das Übergabeprotokoll, Übergabeprotokolle | de inspectielijst | besiktningsprotokollet
co_tenant | n | co-tenant | ساكن معاك | der Mitmieter, Mitmieter | de medehuurder, medehuurders | medhyresgästen
shared_cost | n | shared cost | تكلفة مشتركة | die gemeinsamen Kosten | de gedeelde kosten | den delade kostnaden
clean_schedule | n | cleaning rota | جدول تنظيف | der Putzplan, Putzpläne | het schoonmaakschema | städschemat
visitor_rule | n | visitor rule | قاعدة الزوار | die Besuchsregel, Besuchsregeln | de bezoekregel | besöksregeln
conflict_mediate | v | to mediate | يتوسط | vermitteln | bemiddelen | medla
neighbourly | adj | considerate | مراعي | rücksichtsvoll | attent | hänsynsfull
room_size | n | room size | مساحة الأوضة | die Zimmergröße, Zimmergrößen | de kamergrootte | rumsstorleken
volunteer_cleanup | n | clean-up day | يوم تنظيف | der Aufräumtag | de opruimdag | städdagen
rent_control | n | rent control | تحديد الإيجار | die Mietpreisbremse | de huurprijsbeheersing | hyresregleringen
complain_city | v | to complain to the council | يشتكي للمجلس | sich beim Rat beschweren | bij de gemeente klagen | klaga hos kommunen
""",
        "sentences": """
In my opinion, this approach has more advantages than disadvantages. | في رأيي، النهج ده له مميزات أكتر من عيوبه. | Meiner Meinung nach hat diese Herangehensweise mehr Vorteile als Nachteile. | Volgens mij heeft deze aanpak meer voordelen dan nadelen. | Enligt min mening har det här angreppssättet fler fördelar än nackdelar.
On average, the proportion of women in this job is rising. | في المتوسط، نسبة الستات في الشغل ده بتزيد. | Im Durchschnitt steigt der Anteil der Frauen in diesem Beruf. | Gemiddeld stijgt het aandeel vrouwen in dit beroep. | I genomsnitt ökar andelen kvinnor i det här yrket.
That is the flatmate with whom I share the kitchen. | ده الشريك اللي بقسم معاه المطبخ. | Das ist der Mitbewohner, mit dem ich die Küche teile. | Dat is de huisgenoot met wie ik de keuken deel. | Det är rumskamraten som jag delar köket med.
The neighbours complain about the noise. | الجيران بيشتكوا من الدوشة. | Die Nachbarn beschweren sich über den Lärm. | De buren klagen over het lawaai. | Grannarna klagar på oväsendet.
My flatmate and I share the rent and the cleaning. | أنا وشريكي في السكن بنقسم الإيجار والنضافة. | Mein Mitbewohner und ich teilen uns die Miete und das Putzen. | Mijn huisgenoot en ik delen de huur en het schoonmaken. | Min rumskamrat och jag delar hyran och städningen.
The house rule says the rubbish goes out on Monday. | قاعدة البيت بتقول الزبالة بتطلع يوم الاتنين. | Die Hausordnung sagt, dass der Müll am Montag rausgeht. | De huisregel zegt dat het afval op maandag buiten gaat. | Husregeln säger att soporna ställs ut på måndag.
We had a conflict about the noise at night. | كان عندنا خلاف على الدوشة بالليل. | Wir hatten einen Konflikt wegen des Lärms in der Nacht. | We hadden een conflict over de herrie 's nachts. | Vi hade en konflikt om bullret på natten.
I complained to the landlord, but nothing changed. | اشتكيت لصاحب العقار، بس مفيش حاجة اتغيرت. | Ich beschwerte mich beim Vermieter, aber nichts änderte sich. | Ik klaagde bij de verhuurder, maar er veranderde niets. | Jag klagade hos hyresvärden men inget förändrades.
There is a rule about quiet hours in the house rules. | في قانون عن ساعات الهدوء في لائحة البيت. | Es gibt eine Regel zu den Ruhezeiten in der Hausordnung. | Er is een regel over stille uren in het huisreglement. | Det finns en regel om tysta timmar i ordningsregeln.
They argue about the housework and about the shared responsibility. | بيتخانقوا على شغل البيت والمسؤولية المشتركة. | Sie streiten über die Hausarbeit und über die gemeinsame Verantwortung. | Ze ruziemaken over het huishoudelijk werk en de gedeelde verantwoordelijkheid. | De grälar om hushållssysslan och det gemensamma ansvaret.
The visit was fine, but the household was not tidy. | الزيارة كانت كويسة، بس البيت مكانش مرتب. | Der Besuch war in Ordnung, aber der Haushalt war nicht ordentlich. | Het bezoek was prima, maar het huishouden was niet netjes. | Besöket var okej men hushållet var inte städat.
She reports the repair and sublets one room. | بتبلّغ عن الإصلاح وبتأجّر أوضة من الباطن. | Sie meldet die Reparatur und vermietet ein Zimmer unter. | Ze meldt de reparatie en verhuurt een kamer onder. | Hon anmäler reparationen och hyr ut ett rum i andra hand.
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
        "key": "u04",
        "pos": 3, "write_en": "what you spend money on and how you save", "write_ar": "بتصرف فلوسك على إيه وبتحوّش إزاي",
        "words": """
rent_share | n | share of the rent | نصيب الإيجار | der Mietanteil, Mietanteile | het deel van de huur | hyresandelen
heating_bill | n | heating bill | فاتورة تدفئة | die Heizkostenrechnung | de verwarmingsrekening | värmekostnaden
rent_increase | n | rent increase | زيادة الإيجار | die Mieterhöhung, Mieterhöhungen | de huurverhoging, huurverhogingen | hyreshöjningen
spend | v | to spend (money) | يصرف | ausgeben | uitgeven | lägga ut
save | v | to save (money) | يحوّش | sparen | sparen | spara
account | n | bank account | حساب بنكي | das Konto, Konten | de rekening, rekeningen | ett bankkonto, bankkonton
debt | n | debt | دين | die Schulden | de schuld, schulden | en skuld, skulder
receipt | n | receipt | إيصال | die Quittung, Quittungen | de bon, bonnen | ett kvitto, kvitton
exchange | v | to exchange (goods) | يبدّل، يرجّع | umtauschen | ruilen | byta
expensive_b1 | adj | costly, valuable | قيّم، غالي | wertvoll | waardevol | värdefull
budget | n | budget | ميزانية | der Haushaltsplan, Haushaltspläne | het budget, budgetten | budgeten
expense | n | expense | مصروف | die Ausgabe, Ausgaben | de uitgave, uitgaven | utgiften, utgifterna
interest_rate | n | interest rate | سعر فايدة | der Zinssatz, Zinssätze | de rente, rentes | räntan, räntorna
instalment | n | instalment | قسط | die Rate, Raten | de termijn, termijnen | avbetalningen
account_bank | n | bank account | حساب بنكي | das Bankkonto, Bankkonten | de bankrekening, bankrekeningen | bankkontot
transfer_money | v | to transfer money | يحوّل فلوس | überweisen | overmaken | överföra
withdraw | v | to withdraw cash | يسحب كاش | abheben | opnemen | ta ut
exchange_currency | v | to exchange currency | يصرف عملة | Geld wechseln | geld wisselen | växla pengar
bargain | n | bargain | حاجة رخيصة | das Schnäppchen, Schnäppchen | het koopje, koopjes | fyndet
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
mortgage | n | mortgage | رهن عقاري | die Hypothek, Hypotheken | de hypotheek, hypotheken | bolånet
local_tax | n | local tax | ضريبة محلية | die Gemeindesteuer, Gemeindesteuern | de gemeentebelasting | kommunalskatten
glossary | n | glossary | قائمة مصطلحات | das Glossar, Glossare | de woordenlijst, woordenlijsten | ordlistan
cultural_exchange | n | cultural exchange | تبادل ثقافي | der Kulturaustausch | de culturele uitwisseling | kulturutbytet
""",
        "sentences": """
The product can be exchanged. | المنتج ممكن يتبدّل. | Das Produkt kann umgetauscht werden. | Het product kan worden geruild. | Produkten kan bytas.
I spend too much money on clothes. | بصرف فلوس كتير أوي على الهدوم. | Ich gebe zu viel Geld für Kleidung aus. | Ik geef te veel geld uit aan kleding. | Jag lägger ut för mycket pengar på kläder.
I need a bank statement for the visa application. | محتاج كشف حساب للتأشيرة. | Ich brauche einen Kontoauszug für den Visumantrag. | Ik heb een bankafschrift nodig voor de visumaanvraag. | Jag behöver ett kontoutdrag för visumansökan.
The cash machine at the station is out of order. | ماكينة الصراف في المحطة عطلانة. | Der Geldautomat am Bahnhof ist außer Betrieb. | De geldautomaat op het station is buiten werking. | Bankomaten på stationen är ur funktion.
My standing order leaves the account on the first of the month. | الخصم التلقائي بيخرج من الحساب أول الشهر. | Mein Dauerauftrag verlässt das Konto am Ersten des Monats. | Mijn automatische incasso gaat op de eerste van de maand van de rekening. | Mitt autogiro dras den första i månaden.
We agreed on an instalment plan of six months. | اتفقنا على تقسيط ست شهور. | Wir haben einen Ratenplan über sechs Monate vereinbart. | We zijn een afbetalingsplan van zes maanden overeengekomen. | Vi kom överens om en avbetalningsplan på sex månader.
The price increase was higher than we expected. | غلاء الأسعار كان أعلى من اللي توقعناه. | Die Preiserhöhung war höher als erwartet. | De prijsverhoging was hoger dan verwacht. | Prishöjningen var högre än väntat.
I keep every receipt in a folder. | بحتفظ بكل إيصال في فولدر. | Ich bewahre jeden Beleg in einem Ordner auf. | Ik bewaar elke bon in een map. | Jag sparar varje kvitto i en mapp.
The petition against the rent increase collected three thousand signatures. | العريضة ضد زيادة الإيجار جمعت تلات آلاف توقيع. | Die Petition gegen die Mieterhöhung sammelte dreitausend Unterschriften. | De petitie tegen de huurverhoging verzamelde drieduizend handtekeningen. | Namninsamlingen mot hyreshöjningen samlade tre tusen underskrifter.
The notice period in my contract is three months. | فترة الإشعار في عقدي تلات شهور. | Die Kündigungsfrist in meinem Vertrag beträgt drei Monate. | De opzegtermijn in mijn contract is drie maanden. | Uppsägningstiden i mitt avtal är tre månader.
A hacker tried to get access to my account. | هاكر حاول يوصل لحسابي. | Ein Hacker versuchte, Zugang zu meinem Konto zu bekommen. | Een hacker probeerde toegang tot mijn account te krijgen. | En hacker försökte få åtkomst till mitt konto.
The rent share and the heating bill are in the budget. | نصيب الإيجار وفاتورة التدفئة في الميزانية. | Der Mietanteil und die Heizkostenrechnung stehen im Haushaltsplan. | Het deel van de huur en de verwarmingsrekening staan in het budget. | Hyresandelen och värmekostnaden finns i budgeten.
He has debts, so he pays in instalments and watches the interest rate. | عليه ديون، فبيدفع بالتقسيط ويراقب الفايدة. | Er hat Schulden, zahlt in Raten und achtet auf den Zinssatz. | Hij heeft schulden, betaalt in termijnen en let op de rente. | Han har skuld, betalar i avbetalningar och håller koll på räntan.
You can exchange the item and transfer the money to the bank account. | تقدر تبدّل الحاجة وتحوّل الفلوس على الحساب البنكي. | Du kannst die Ware umtauschen und das Geld auf das Bankkonto überweisen. | Je kunt het artikel ruilen en het geld naar de bankrekening overmaken. | Du kan byta varan och överföra pengarna till bankkontot.
Spending less is valuable when every expense counts. | الصرف أقل حاجة مفيدة لما كل مصروف بيفرق. | Weniger ausgeben ist wertvoll, wenn jede Ausgabe zählt. | Minder uitgeven is waardevol als elke uitgave telt. | Att lägga ut mindre är värdefullt när varje utgift räknas.
""",
        "grammar": {
            "de": G(("Passive with modal verbs; n-declension", "المجهول مع الأفعال الناقصة؛ تصريف n"),
                    ("Modal verb + participle + werden (at the end): Das Produkt kann umgetauscht werden. Die Rechnung muss bezahlt werden.\n\nSome masculine nouns add -(e)n in every case except the nominative singular: der Kunde → den Kunden, dem Kunden, des Kunden. Others: der Kollege, der Student, der Mensch, der Nachbar, der Herr (Herrn).",
                     "فعل وجه + اسم المفعول + werden (في الآخر): Das Produkt kann umgetauscht werden. Die Rechnung muss bezahlt werden.\n\nفيه أسماء مذكرة بتزود ‎-(e)n في كل الحالات إلا الفاعل المفرد: der Kunde ← den Kunden، dem Kunden، des Kunden. وغيرها: der Kollege، der Student، der Mensch، der Nachbar، der Herr (Herrn)."),
                    [("Das Produkt kann umgetauscht ___.", "werden", "werden"), ("Die Rechnung ___ bezahlt werden.", "muss", "müssen"),
                     ("Ich spreche mit dem ___. (Kunde)", "Kunden", "der Kunde"), ("Ich gebe zu viel Geld ___. (ausgeben)", "aus", "ausgeben")]),
            "nl": G(("Passive with modal verbs; uitgeven aan", "المجهول مع الأفعال الناقصة؛ uitgeven aan"),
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
        "key": "u05",
        "pos": 7, "write_en": "an environmental problem in your city and what could be done", "write_ar": "مشكلة بيئية في مدينتك وممكن يتعمل إيه",
        "words": """
waste_separation | n | waste separation | فصل الزبالة | die Mülltrennung | de afvalscheiding | avfallssorteringen
damage_report | n | damage report | تقرير ضرر | die Schadensmeldung, Schadensmeldungen | de schademelding | skaderapporten
environment | n | environment | البيئة | die Umwelt | het milieu | en miljö
nature | n | nature | الطبيعة | die Natur | de natuur | en natur
climate | n | climate | المناخ | das Klima | het klimaat | ett klimat
pollution | n | pollution | تلوث | die Verschmutzung | de vervuiling | en förorening, föroreningar
recycle | v | to recycle | يعيد التدوير | recyceln | recyclen | återvinna
tree | n | tree | شجرة | der Baum, Bäume | de boom, bomen | ett träd, träd
waste_v | v | to waste | يهدر | verschwenden | verspillen | slösa
renewable | adj | renewable | متجدد | erneuerbar | hernieuwbaar | förnybar
solar_panel | n | solar panel | خلايا شمسية | die Solaranlage, Solaranlagen | het zonnepaneel, zonnepanelen | solpanelen, solpanelerna
wind_turbine | n | wind turbine | توربينة هواء | das Windrad, Windräder | de windturbine, windturbines | vindkraftverket
species | n | species | أنواع | die Art, Arten | de soort, soorten | arten, arterna
plastic_waste | n | plastic waste | مخلفات بلاستيك | der Plastikmüll | het plastic afval | plastavfallet
footprint | n | carbon footprint | أثر كربوني | der ökologische Fußabdruck | de ecologische voetafdruk | ekologiska fotavtrycket
green_area | n | green space | مساحة خضراء | die Grünfläche, Grünflächen | de groenvoorziening | grönområdet
air_quality | n | air quality | جودة الهواء | die Luftqualität | de luchtkwaliteit | luftkvaliteten
waste_sorting | n | waste sorting | فرز الزبالة | die Mülltrennung | de afvalscheiding | avfallssorteringen
compost | n | compost | سماد | der Kompost | de compost | komposten
water_shortage | n | water shortage | نقص مياه | die Wasserknappheit | het watertekort | vattenbristen
temperature_rise | n | temperature rise | ارتفاع الحرارة | der Temperaturanstieg | de temperatuurstijging | temperaturökningen
extreme_weather | n | extreme weather | طقس متطرف | das Extremwetter | het extreme weer | extremvädret
insect | n | insect | حشرة | das Insekt, Insekten | het insect, insecten | insekten, insekterna
behaviour_change | n | change in behaviour | تغيير سلوك | die Verhaltensänderung | de gedragsverandering | beteendeförändringen
responsible | adj | responsible | مسؤول | verantwortlich | verantwoordelijk | ansvarig
reusable | adj | reusable | قابل لإعادة الاستخدام | wiederverwendbar | herbruikbaar | återanvändbar
packaging | n | packaging | تغليف | die Verpackung, Verpackungen | de verpakking, verpakkingen | förpackningen
local_produce | n | local produce | منتجات محلية | regionale Produkte | streekproducten | lokalproducerat
agriculture | n | agriculture | زراعة | die Landwirtschaft | de landbouw | jordbruket
irrigation | n | irrigation | ري | die Bewässerung | de irrigatie | bevattningen
dams | n | dam | سد | der Staudamm, Staudämme | de stuwdam, stuwdammen | dammen, dammarna
solar_park | n | solar farm | محطة طاقة شمسية | der Solarpark, Solarparks | het zonnepark | solcellsparken
wind_farm | n | wind farm | مزرعة رياح | der Windpark, Windparks | het windpark | vindkraftsparken
carbon_tax | n | carbon tax | ضريبة كربون | die CO2-Steuer | de CO2-belasting | koldioxidskatten
carbon | n | carbon | كربون | der Kohlenstoff | de koolstof | kolet
energy_saving | n | energy saving | ترشيد الطاقة | die Energieeinsparung | de energiebesparing | energibesparingen
extinction | n | extinction | انقراض | das Aussterben | het uitsterven | utrotningen
harvest_b1 | n | harvest | حصاد | die Ernte, Ernten | de oogst, oogsten | skörden
fertiliser | n | fertiliser | سماد | der Dünger | de kunstmest | gödseln
pesticide | n | pesticide | مبيد حشري | das Pestizid, Pestizide | het bestrijdingsmiddel | bekämpningsmedlet
greenhouse | n | greenhouse | صوبة | das Gewächshaus, Gewächshäuser | de kas, kassen | växthuset
environmental_impact | n | environmental impact | أثر بيئي | die Umweltbelastung | de milieubelasting | miljöpåverkan
increase_v | v | to increase | يزيد | erhöhen | verhogen | öka
groundwater | n | groundwater | مياه جوفية | das Grundwasser | het grondwater | grundvattnet
erosion | n | erosion | تعرية | die Erosion | de erosie | erosionen
insulation | n | insulation | عزل حراري | die Dämmung, Dämmungen | de isolatie | isoleringen
renewable_energy | n | renewables | طاقة متجددة | die erneuerbaren Energien | de hernieuwbare energie | förnybar energi
fossil_fuel | n | fossil fuel | وقود أحفوري | der fossile Brennstoff, fossile Brennstoffe | de fossiele brandstof | det fossila bränslet
biodiversity | n | biodiversity | تنوع بيولوجي | die Artenvielfalt | de biodiversiteit | den biologiska mångfalden
habitat | n | habitat | موطن طبيعي | der Lebensraum, Lebensräume | het leefgebied, leefgebieden | livsmiljön
recycling_rate | n | recycling rate | نسبة إعادة التدوير | die Recyclingquote, Recyclingquoten | het recyclingpercentage | återvinningsgraden
landfill | n | landfill | مقلب قمامة | die Deponie, Deponien | de stortplaats, stortplaatsen | soptippen
carbon_tax_n | n | levy | رسم بيئي | die Abgabe, Abgaben | de heffing, heffingen | avgiften
power_grid | n | power grid | شبكة كهرباء | das Stromnetz, Stromnetze | het stroomnet, stroomnetten | elnätet
blackout | n | blackout | انقطاع كهرباء | der Stromausfall, Stromausfälle | de stroomstoring, stroomstoringen | strömavbrottet
renovation | n | renovation | تجديد | die Sanierung, Sanierungen | de renovatie, renovaties | renoveringen
retrofit | n | retrofitting | تحديث المباني | die Gebäudesanierung | de verduurzaming | energieeffektiviseringen
hydro_power | n | hydropower | طاقة مائية | die Wasserkraft | de waterkracht | vattenkraften
energy_mix | n | energy mix | مزيج الطاقة | der Energiemix | de energiemix | energimixen
carbon_offset | n | carbon offset | تعويض كربوني | die CO2-Kompensation | de CO2-compensatie | klimatkompensationen
compost_bin | n | compost bin | صندوق سماد | der Kompostbehälter, Kompostbehälter | de compostbak, compostbakken | kompostbehållaren
digital_footprint | n | digital footprint | أثر رقمي | der digitale Fußabdruck | de digitale voetafdruk | det digitala fotavtrycket
""",
        "sentences": """
Every year many trees are cut down. | كل سنة شجر كتير بيتقطع. | Jedes Jahr werden viele Bäume gefällt. | Elk jaar worden veel bomen gekapt. | Varje år huggs många träd ner.
The climate is getting warmer. | المناخ بيسخن. | Das Klima wird wärmer. | Het klimaat wordt warmer. | Klimatet blir varmare.
We must protect nature. | لازم نحمي الطبيعة. | Wir müssen die Natur schützen. | We moeten de natuur beschermen. | Vi måste skydda naturen.
We recycle paper and glass to protect the environment. | بنعيد تدوير الورق والزجاج عشان نحمي البيئة. | Wir recyceln Papier und Glas, um die Umwelt zu schützen. | We recyclen papier en glas om het milieu te beschermen. | Vi återvinner papper och glas för att skydda miljön.
Pollution in the city is bad for nature and for our health. | التلوث في المدينة وحش على الطبيعة وعلى صحتنا. | Die Verschmutzung in der Stadt ist schlecht für die Natur und für unsere Gesundheit. | De vervuiling in de stad is slecht voor de natuur en voor onze gezondheid. | Föroreningen i staden är dålig för naturen och för vår hälsa.
Renewable energy from the sun and the wind is cheaper now. | الطاقة المتجددة من الشمس والريح بقت أرخص. | Erneuerbare Energie aus Sonne und Wind ist jetzt billiger. | Hernieuwbare energie uit zon en wind is nu goedkoper. | Förnybar energi från sol och vind är billigare nu.
They put a solar panel on the roof and a wind turbine in the field. | حطوا خلايا شمسية على السطح وتوربينة هواء في الأرض. | Sie bauten eine Solaranlage aufs Dach und ein Windrad aufs Feld. | Ze zetten een zonnepaneel op het dak en een windturbine in het veld. | De satte en solpanel på taket och ett vindkraftverk på fältet.
Do not waste water; the climate is getting drier. | متضيعش المية؛ المناخ بيبقى أنشف. | Verschwende kein Wasser; das Klima wird trockener. | Verspil geen water; het klimaat wordt droger. | Slösa inte med vatten; klimatet blir torrare.
Solar power and wind power are renewable energies. | الطاقة الشمسية وطاقة الرياح طاقات متجددة. | Sonnenenergie und Windkraft sind erneuerbare Energien. | Zonne-energie en windenergie zijn hernieuwbare energie. | Solenergi och vindkraft är förnybar energi.
The drought destroyed the harvest in the south. | الجفاف دمر الحصاد في الجنوب. | Die Dürre zerstörte die Ernte im Süden. | De droogte verwoestte de oogst in het zuiden. | Torkan förstörde skörden i söder.
We separate our waste and recycle the packaging. | بنفصل القمامة وبنعيد تدوير التغليف. | Wir trennen unseren Abfall und recyceln die Verpackung. | We scheiden ons afval en recyclen de verpakking. | Vi sorterar vårt avfall och återvinner förpackningen.
Several species are in danger of extinction. | كذا فصيلة في خطر الانقراض. | Mehrere Arten sind vom Aussterben bedroht. | Verschillende soorten worden met uitsterven bedreigd. | Flera arter är hotade av utrotning.
The air quality in the city centre is poor. | جودة الهواء في وسط البلد ضعيفة. | Die Luftqualität im Stadtzentrum ist schlecht. | De luchtkwaliteit in het stadscentrum is slecht. | Luftkvaliteten i stadskärnan är dålig.
The power grid failed and the whole district had a blackout. | شبكة الكهرباء وقعت والحي كله قطع. | Das Stromnetz fiel aus, und der ganze Bezirk hatte einen Stromausfall. | Het stroomnet viel uit en de hele wijk had een stroomstoring. | Elnätet föll och hela stadsdelen fick strömavbrott.
The report assesses the environmental impact of the project. | التقرير بيقيم الأثر البيئي للمشروع. | Der Bericht bewertet die Umweltbelastung des Projekts. | Het rapport beoordeelt de milieubelasting van het project. | Rapporten bedömer projektets miljöpåverkan.
Waste separation, the compost and the green space belong to the neighbourhood. | فصل الزبالة والكمبوست والمساحة الخضراء جزء من الحي. | Mülltrennung, Kompost und Grünfläche gehören zum Viertel. | Afvalscheiding, compost en groenvoorziening horen bij de buurt. | Avfallssorteringen, komposten och grönområdet hör till området.
The solar panel and the wind turbine should cut the ecological footprint. | الخلية الشمسية والتوربينة المفروض يقللوا البصمة البيئية. | Die Solaranlage und das Windrad sollen den ökologischen Fußabdruck senken. | Het zonnepaneel en de windturbine moeten de ecologische voetafdruk verlagen. | Solpanelen och vindkraftverket ska minska det ekologiska fotavtrycket.
Plastic waste, the species and the insect suffer from the temperature rise. | البلاستيك والنوع والحشرة بيعانوا من ارتفاع الحرارة. | Plastikmüll, die Art und das Insekt leiden unter dem Temperaturanstieg. | Plastic afval, de soort en het insect lijden onder de temperatuurstijging. | Plastavfallet, arten och insekten lider av temperaturökningen.
The damage report mentions the water shortage and the extreme weather. | تقرير الضرر بيذكر نقص المياه والطقس المتطرف. | Die Schadensmeldung nennt die Wasserknappheit und das Extremwetter. | De schaderapport noemt het watertekort en het extreme weer. | Skaderapporten nämner vattenbristen och extremvädret.
""",
        "text": {'slug': 'car_or_no_car',
 'title': {'de': 'Brauchen wir das Auto noch?', 'nl': 'Hebben we de auto nog nodig?', 'sv': 'Behöver vi bilen ännu?'},
 'body': {'de': 'In meiner Stadt wird oft über das Auto diskutiert. Meiner Meinung nach brauchen die meisten Menschen in der Stadt kein eigenes Auto. Der wichtigste Faktor ist der Platz: Parkplätze '
                'kosten die Stadt viel Geld, und die Luft wird schlechter. Ein Gegenargument ist, dass Familien auf dem Land ein Auto brauchen. Das stimmt, aber in der Stadt gibt es Busse, '
                'Straßenbahnen und Radwege. Der Trend zeigt: Immer mehr junge Leute fahren mit dem Rad zur Arbeit. Das Ergebnis ist klar - weniger Verkehr, weniger Lärm und mehr Platz für Menschen.',
          'nl': 'In mijn stad gaat het gesprek vaak over de auto. Volgens mij hebben de meeste mensen in de stad geen eigen auto nodig. De belangrijkste factor is de ruimte: parkeerplaatsen kosten '
                'de stad veel geld en de lucht wordt slechter. Een tegenargument is dat gezinnen op het platteland een auto nodig hebben. Dat klopt, maar in de stad zijn er bussen, trams en '
                'fietspaden. De trend laat zien: steeds meer jonge mensen gaan met de fiets naar het werk. De uitkomst is duidelijk: minder verkeer, minder lawaai en meer ruimte voor mensen.',
          'sv': 'I min stad handlar diskussionen ofta om bilen. Enligt min mening behöver de flesta i staden ingen egen bil. Den viktigaste faktorn är utrymmet: parkeringsplatser kostar staden '
                'mycket pengar och luften blir sämre. Ett motargument är att familjer på landsbygden behöver en bil. Det stämmer, men i staden finns bussar, spårvagnar och cykelbanor. Trenden visar: '
                'allt fler unga cyklar till jobbet. Utfallet är tydligt: mindre trafik, mindre buller och mer plats för människor.'},
 'en': 'In my city the car is often the topic of discussion. In my opinion most people in the city do not need their own car. The most important factor is space: parking spaces cost the city a lot '
       'of money, and the air gets worse. A counterargument is that families in the countryside need a car. That is true, but in the city there are buses, trams and cycle lanes. The trend shows: '
       'more and more young people cycle to work. The outcome is clear: less traffic, less noise and more space for people.',
 'ar': 'في مدينتي الكلام كتير عن العربية. في رأيي معظم الناس في المدينة مش محتاجين عربية خاصة. أهم عامل هو المساحة: الجراجات بتكلف المدينة فلوس كتير، والهوا بيبقى أوحش. في حجة مضادة إن الأسر في '
       'الريف محتاجة عربية. ده صح، بس في المدينة فيه أتوبيسات وترامات وحارات دراجات. الاتجاه بيوضح إن الشباب بقوا بيروحوا الشغل بالعجلة. النتيجة واضحة: مرور أقل، دوشة أقل، ومساحة أكتر للناس.',
 'glossary': ['environment', 'air_quality', 'pollution', 'green_area'],
 'questions': {'de': [('Was ist laut dem Text der wichtigste Faktor?', ['Der Preis', 'Der Platz', 'Die Geschwindigkeit'], 1),
                      ('Was sagt der Text über junge Leute?', ['Sie fahren mehr Auto', 'Sie fahren mit dem Rad', 'Sie fahren nur Bus'], 1),
                      ('Welches Gegenargument nennt der Text?', ['Familien auf dem Land brauchen ein Auto', 'Autos sind zu teuer', 'Busse sind zu langsam'], 0)],
               'nl': [('Wat is volgens de tekst de belangrijkste factor?', ['De prijs', 'De ruimte', 'De snelheid'], 1),
                      ('Wat zegt de tekst over jonge mensen?', ['Ze rijden meer auto', 'Ze fietsen', 'Ze nemen alleen de bus'], 1),
                      ('Welk tegenargument noemt de tekst?', ['Gezinnen op het platteland hebben een auto nodig', "Auto's zijn te duur", 'Bussen zijn te langzaam'], 0)],
               'sv': [('Vad är enligt texten den viktigaste faktorn?', ['Priset', 'Utrymmet', 'Hastigheten'], 1),
                      ('Vad säger texten om unga människor?', ['De kör mer bil', 'De cyklar', 'De åker bara buss'], 1),
                      ('Vilket motargument nämner texten?', ['Familjer på landsbygden behöver bil', 'Bilar är för dyra', 'Bussar är för långsamma'], 0)]}},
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
        "key": "u06",
        "pos": 8, "write_en": "a piece of news you read recently and what you think of it", "write_ar": "خبر قريته قريب ورأيك فيه",
        "words": """
editor | n | editor | محرر | der Redakteur, Redakteure | de redacteur, redacteuren | redaktören
broadcast | v | to broadcast | يبث | senden | uitzenden | sända
fake_news | n | fake news | أخبار مزيفة | die Falschnachricht, Falschnachrichten | het nepnieuws | falska nyheter
censorship | n | censorship | رقابة | die Zensur | de censuur | censuren
press_freedom | n | press freedom | حرية الصحافة | die Pressefreiheit | de persvrijheid | pressfriheten
biased | adj | biased | متحيز | einseitig | eenzijdig | partisk
statistics | n | statistics | إحصاءات | die Statistik, Statistiken | de statistiek | statistiken
survey | n | survey | استبيان | die Umfrage, Umfragen | de enquête, enquêtes | undersökningen
news | n | news | أخبار | die Nachrichten | het nieuws | nyheter
article | n | article | مقالة | der Artikel, Artikel | het artikel, artikelen | en artikel, artiklar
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
coverage | n | reporting | تغطية إعلامية | die Berichterstattung | de berichtgeving | rapporteringen
claim_media | n | allegation | اتهام | der Vorwurf, Vorwürfe | de beschuldiging, beschuldigingen | anklagelsen
retraction | n | correction | تصحيح | die Richtigstellung, Richtigstellungen | de rectificatie | rättelsen
headline_writer | n | editorial | افتتاحية | der Leitartikel, Leitartikel | het hoofdartikel, hoofdartikelen | ledaren
target_group | n | target group | جمهور مستهدف | die Zielgruppe, Zielgruppen | de doelgroep, doelgroepen | målgruppen
transparency_media | n | credibility | مصداقية | die Glaubwürdigkeit | de geloofwaardigheid | trovärdigheten
clickbait | n | clickbait | عنوان مضلل | der Klickköder, Klickköder | de clickbait | klickbetet
echo_chamber | n | filter bubble | فقاعة معلوماتية | die Filterblase, Filterblasen | de filterbubbel | filterbubblan
framing | n | framing | تأطير | die Rahmung, Rahmungen | de framing | inramningen
source_check | n | cross-check | تحقق متقاطع | die Gegenprüfung, Gegenprüfungen | de tegencontrole | korsvis kontroll
eye_witness | n | eyewitness | شاهد عيان | der Augenzeuge, Augenzeugen | de ooggetuige, ooggetuigen | ögonvittnet
headline_analysis | n | caption | تعليق مصور | die Bildunterschrift, Bildunterschriften | het onderschrift, onderschriften | bildtexten
press_release | n | press release | بيان صحفي | die Pressemitteilung, Pressemitteilungen | het persbericht, persberichten | pressmeddelandet
panel_discussion | n | panel discussion | حلقة نقاش | die Podiumsdiskussion, Podiumsdiskussionen | het paneldiscussie | en paneldebatt, paneldebatter 
live_broadcast | n | live broadcast | بث مباشر | die Live-Sendung, Live-Sendungen | de live-uitzending | direktsändningen
weekly_newspaper | n | weekly paper | جريدة أسبوعية | die Wochenzeitung, Wochenzeitungen | de weekkrant, weekkranten | veckotidningen
newsletter | n | newsletter | نشرة بريدية | der Newsletter, Newsletter | de nieuwsbrief, nieuwsbrieven | nyhetsbrevet
""",
        "sentences": """
The man who interviewed me was very friendly. | الراجل اللي عمل معايا الانترفيو كان لطيف جدًا. | Der Mann, der mich interviewt hat, war sehr freundlich. | De man die me interviewde, was heel vriendelijk. | Mannen som intervjuade mig var mycket vänlig.
The headline was misleading and the article had no sources. | العنوان كان مضلل والمقال مفيهوش مصادر. | Die Schlagzeile war irreführend, und der Artikel hatte keine Quellen. | De kop was misleidend en het artikel had geen bronnen. | Rubriken var vilseledande och artikeln hade inga källor.
The newspaper published a correction on the front page. | الجرانة نشرت تصحيح في الصفحة الأولى. | Die Zeitung veröffentlichte eine Richtigstellung auf der Titelseite. | De krant publiceerde een rectificatie op de voorpagina. | Tidningen publicerade en rättelse på förstasidan.
The editor refused to name the source. | المحرر رفض يذكر المصدر. | Der Redakteur weigerte sich, die Quelle zu nennen. | De redacteur weigerde de bron te noemen. | Redaktören vägrade ange källan.
The press release arrived two hours before the deadline. | البيان الصحفي وصل قبل الموعد بساعتين. | Die Pressemitteilung kam zwei Stunden vor der Frist. | Het persbericht kwam twee uur voor de deadline. | Pressmeddelandet kom två timmar före tidsfristen.
I check the reporting of two different newspapers. | براجع تغطية جرانتين مختلفتين. | Ich prüfe die Berichterstattung zweier verschiedener Zeitungen. | Ik controleer de berichtgeving van twee verschillende kranten. | Jag granskar rapporteringen i två olika tidningar.
The interview lasted an hour and was broadcast live. | المقابلة استمرت ساعة واتذاعت على الهوا. | Das Interview dauerte eine Stunde und wurde live gesendet. | Het interview duurde een uur en werd live uitgezonden. | Intervjun varade en timme och sändes live.
The news agency broadcasts the press conference, but the channel is biased. | وكالة الأنباء بتبث المؤتمر الصحفي، بس القناة متحيزة. | Die Nachrichtenagentur sendet die Pressekonferenz, aber der Sender ist voreingenommen. | Het persbureau zendt de persconferentie uit, maar de zender is partijdig. | Nyhetsbyrån sänder presskonferensen men kanalen är partisk.
Fake news and censorship threaten press freedom. | الأخبار المفبركة والرقابة بيهددوا حرية الصحافة. | Falschnachrichten und Zensur bedrohen die Pressefreiheit. | Nepnieuws en censuur bedreigen de persvrijheid. | Falska nyheter och censuren hotar pressfriheten.
The survey and the statistics show how the circulation fell. | الاستطلاع والإحصاء بيوضحوا إزاي التوزيع قل. | Die Umfrage und die Statistik zeigen, wie die Auflage sank. | De enquête en de statistiek tonen hoe de oplage daalde. | Undersökningen och statistiken visar hur upplagan sjönk.
The correspondent wrote a column about the latest news. | المراسل كتب عمود عن آخر الأخبار. | Der Korrespondent schrieb eine Kolumne über die neuesten Nachrichten. | De correspondent schreef een column over het laatste nieuws. | Korrespondenten skrev en krönika om den senaste nyheten.
""",
                "text": {'slug': 'how_i_read_the_news',
 'title': {'de': 'Wie ich Nachrichten lese', 'nl': 'Hoe ik het nieuws lees', 'sv': 'Hur jag läser nyheterna'},
 'body': {'de': 'Früher habe ich jeden Morgen eine Zeitung gekauft. Heute lese ich die Nachrichten online, aber ich bin vorsichtiger geworden. Viele Schlagzeilen sind irreführend, und manche Artikel '
                'nennen ihre Quellen nicht. Deshalb prüfe ich eine Nachricht in zwei verschiedenen Zeitungen. Wenn beide dieselbe Zahl nennen, ist die Information wahrscheinlich richtig. Besonders '
                'wichtig ist die Berichterstattung über Politik: Eine Zeitung ohne klare Quellen verliert schnell ihre Glaubwürdigkeit. Meine Regel ist einfach - erst prüfen, dann teilen.',
          'nl': 'Vroeger kocht ik elke ochtend een krant. Tegenwoordig lees ik het nieuws online, maar ik ben voorzichtiger geworden. Veel koppen zijn misleidend en sommige artikelen noemen hun '
                'bronnen niet. Daarom controleer ik een bericht in twee verschillende kranten. Als beide hetzelfde cijfer noemen, is de informatie waarschijnlijk juist. Vooral de berichtgeving over '
                'politiek is belangrijk: een krant zonder duidelijke bronnen verliest snel haar geloofwaardigheid. Mijn regel is simpel: eerst controleren, dan delen.',
          'sv': 'Förr köpte jag en tidning varje morgon. I dag läser jag nyheterna online, men jag har blivit försiktigare. Många rubriker är vilseledande och en del artiklar anger inte sina källor. '
                'Därför kontrollerar jag en nyhet i två olika tidningar. Om båda nämner samma siffra är informationen troligen riktig. Särskilt viktig är rapporteringen om politik: en tidning utan '
                'tydliga källor förlorar snabbt sin trovärdighet. Min regel är enkel: först kontrollera, sedan dela.'},
 'en': 'In the past I bought a newspaper every morning. Today I read the news online, but I have become more careful. Many headlines are misleading, and some articles do not name their sources. That '
       'is why I check a piece of news in two different newspapers. If both name the same figure, the information is probably correct. Reporting on politics is especially important: a newspaper '
       'without clear sources quickly loses its credibility. My rule is simple: check first, then share.',
 'ar': 'زمان كنت بشتري جرانة كل صباح. النهاردة بقرا الأخبار أونلاين، بس بقيت أحوط أكتر. عناوين كتير مضللة، ومقالات كتير مش بتذكر مصادرها. عشان كده براجع الخبر في جرانتين مختلفتين. لو الاتنين ذكروا '
       'نفس الرقم، المعلومة غالبا صح. التغطية السياسية مهمة بشكل خاص: جرانة من غير مصادر واضحة بتفقد مصداقيتها بسرعة. قاعدتي بسيطة: راجع الأول، وبعدين شير.',
 'glossary': ['news', 'article', 'misleading', 'coverage', 'transparency_media'],
 'questions': {'de': [('Wo liest der Erzähler heute die Nachrichten?', ['In der Zeitung', 'Online', 'Im Radio'], 1),
                      ('Was macht er, wenn er eine Nachricht prüfen will?', ['Er fragt einen Freund', 'Er liest zwei Zeitungen', 'Er wartet einen Tag'], 1),
                      ('Was verliert eine Zeitung ohne klare Quellen?', ['Geld', 'Leser', 'Glaubwürdigkeit'], 2)],
               'nl': [('Waar leest de verteller tegenwoordig het nieuws?', ['In de krant', 'Online', 'Op de radio'], 1),
                      ('Wat doet hij om een bericht te controleren?', ['Hij vraagt een vriend', 'Hij leest twee kranten', 'Hij wacht een dag'], 1),
                      ('Wat verliest een krant zonder duidelijke bronnen?', ['Geld', 'Lezers', 'Geloofwaardigheid'], 2)],
               'sv': [('Var läser berättaren nyheterna i dag?', ['I tidningen', 'Online', 'I radion'], 1),
                      ('Vad gör han för att kontrollera en nyhet?', ['Han frågar en vän', 'Han läser två tidningar', 'Han väntar en dag'], 1),
                      ('Vad förlorar en tidning utan tydliga källor?', ['Pengar', 'Läsare', 'Trovärdighet'], 2)]}},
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
        "key": "u07",
        "pos": 6, "write_en": "how the health system works in your country", "write_ar": "النظام الصحي في بلدك شغال إزاي",
        "words": """
emergency_fund | n | emergency fund | احتياطي طوارئ | die Rücklage, Rücklagen | het reservepotje | bufferten
diagnosis | n | diagnosis | تشخيص | die Diagnose, Diagnosen | de diagnose, diagnoses | diagnosen
vaccination | n | vaccination | تطعيم | die Impfung, Impfungen | de vaccinatie, vaccinaties | vaccineringen
side_effect | n | side effect | أثر جانبي | die Nebenwirkung, Nebenwirkungen | de bijwerking, bijwerkingen | biverkningen
chronic | adj | chronic | مزمن | chronisch | chronisch | kronisk
referral | n | referral | تحويل طبي | die Überweisung, Überweisungen | de verwijzing, verwijzingen | remissen
addiction | n | addiction | إدمان | die Sucht, Süchte | de verslaving, verslavingen | beroendet
health_insurance | n | health insurance | تأمين صحي | die Krankenversicherung | de zorgverzekering | en sjukförsäkring
hospital | n | hospital | مستشفى | das Krankenhaus, Krankenhäuser | het ziekenhuis, ziekenhuizen | ett sjukhus, sjukhus
patient | n | patient | مريض | der Patient, Patienten | de patiënt, patiënten | en patient, patienter
prescription | n | prescription | روشتة | das Rezept, Rezepte | het recept, recepten | ett recept på medicin
treatment | n | treatment | علاج | die Behandlung, Behandlungen | de behandeling, behandelingen | en behandling, behandlingar
emergency | n | emergency | طوارئ | der Notfall, Notfälle | het noodgeval, noodgevallen | en nödsituation, nödsituationer
nurse | n | nurse | ممرض | die Pflegekraft, Pflegekräfte | de verpleegkundige, verpleegkundigen | en sjuksköterska, sjuksköterskor
appointment_hospital | n | hospital appointment | ميعاد في المستشفى | der Kliniktermin, Kliniktermine | de ziekenhuisafspraak | sjukhusbesöket
health_centre | n | health centre | مركز صحي | das Gesundheitszentrum, Gesundheitszentren | het gezondheidscentrum | vårdcentralen
medical_record | n | medical record | ملف طبي | die Krankenakte, Krankenakten | het medisch dossier | journalen
dose | n | dose | جرعة | die Dosis, Dosen | de dosis, doses | dosen, doserna
ointment | n | ointment | مرهم | die Salbe, Salben | de zalf, zalven | salvan, salvorna
fracture | n | fracture | كسر | der Bruch, Brüche | de breuk, breuken | frakturen
burn_n | n | burn | حرق | die Verbrennung, Verbrennungen | de brandwond, brandwonden | brännskadan
infection | n | infection | عدوى | die Infektion, Infektionen | de infectie, infecties | infektionen
exhausted | adj | exhausted | مرهق | erschöpft | uitgeput | utmattad
dizzy | adj | dizzy | دايخ | schwindelig | duizelig | yr
nausea | n | nausea | غثيان | die Übelkeit | de misselijkheid | illamåendet
rash | n | rash | طفح | der Hautausschlag, Hautausschläge | de huiduitslag | hudutslaget
swelling | n | swelling | تورم | die Schwellung, Schwellungen | de zwelling, zwellingen | svullnaden
first_aid | n | first aid | إسعافات أولية | die Erste Hilfe | de eerste hulp | första hjälpen
medical_leave | n | sick note | إجازة مرضية | die Arbeitsunfähigkeitsbescheinigung | de ziekmelding | sjukintyget
rehabilitation | n | rehabilitation | تأهيل | die Rehabilitation | de revalidatie | rehabiliteringen
immunity | n | immunity | مناعة | die Immunität | de immuniteit | immuniteten
anaesthetic | n | anaesthetic | تخدير | die Betäubung, Betäubungen | de verdoving, verdovingen | bedövningen
chronic_pain | n | chronic pain | ألم مزمن | der Dauerschmerz | de chronische pijn | den kroniska värken
therapy_session | n | counselling | استشارة نفسية | die Beratung, Beratungen | de begeleiding | rådgivningen
medical_certificate | n | medical certificate | شهادة طبية | das ärztliche Attest, ärztliche Atteste | de medische verklaring | det medicinska intyget
paramedic | n | paramedic | مسعف | der Sanitäter, Sanitäter | de ambulancemedewerker | ambulanssjukvårdaren
rehabilitation_n | n | physiotherapy | علاج طبيعي | die Physiotherapie | de fysiotherapie | sjukgymnastiken
wellbeing | n | wellbeing | عافية | das Wohlbefinden | het welzijn | välbefinnandet
vaccine | n | vaccine | لقاح | der Impfstoff, Impfstoffe | het vaccin, vaccins | vaccinet
booster | n | booster | جرعة تنشيطية | die Auffrischungsimpfung, Auffrischungsimpfungen | de boosterprik, boosterprikken | påfyllnadsdosen
contagious | adj | contagious | معدي | ansteckend | besmettelijk | smittsam
quarantine | n | quarantine | حجر صحي | die Quarantäne, Quarantänen | de quarantaine | karantänen
epidemic | n | epidemic | وباء | die Epidemie, Epidemien | de epidemie, epidemieën | epidemin
hygiene | n | hygiene | نظافة | die Hygiene | de hygiëne | hygienen
supplement_n | n | supplement | مكمل غذائي | das Nahrungsergänzungsmittel | het supplement, supplementen | kosttillskottet
""",
        "sentences": """
The bank charges a fee for every transfer. | البنك بياخد رسم على كل تحويل. | Die Bank verlangt eine Gebühr für jede Überweisung. | De bank rekent een vergoeding voor elke overschrijving. | Banken tar en avgift för varje överföring.
I go to the doctor in order to get a prescription. | بروح للدكتور عشان آخد روشتة. | Ich gehe zum Arzt, um ein Rezept zu bekommen. | Ik ga naar de dokter om een recept te krijgen. | Jag går till läkaren för att få ett recept.
It is important to have health insurance. | مهم يكون عندك تأمين صحي. | Es ist wichtig, eine Krankenversicherung zu haben. | Het is belangrijk om een zorgverzekering te hebben. | Det är viktigt att ha en sjukförsäkring.
The nurse explains it so that the patient understands. | الممرضة بتشرح عشان المريض يفهم. | Die Pflegekraft erklärt es, damit der Patient es versteht. | De verpleegkundige legt het uit, zodat de patiënt het begrijpt. | Sjuksköterskan förklarar så att patienten förstår.
The doctor gave me a prescription for a painkiller. | الدكتور كتبلي روشتة مسكن. | Der Arzt gab mir ein Rezept für ein Schmerzmittel. | De dokter gaf me een recept voor een pijnstiller. | Läkaren gav mig ett recept på smärtstillande.
I have to collect the medicine from the pharmacy. | لازم أستلم الدوا من الصيدلية. | Ich muss das Medikament aus der Apotheke holen. | Ik moet het medicijn bij de apotheek ophalen. | Jag måste hämta medicinen på apoteket.
The treatment lasted three weeks and the recovery was slow. | العلاج استمر تلات أسابيع والتعافي كان بطيء. | Die Behandlung dauerte drei Wochen, und die Genesung war langsam. | De behandeling duurde drie weken en het herstel was traag. | Behandlingen varade i tre veckor och återhämtningen var långsam.
My sister has an appointment at the health centre tomorrow. | أختي عندها ميعاد في المركز الصحي بكرة. | Meine Schwester hat morgen einen Termin im Gesundheitszentrum. | Mijn zus heeft morgen een afspraak in het gezondheidscentrum. | Min syster har en tid på vårdcentralen i morgon.
The side effects of this tablet are dizziness and nausea. | الأعراض الجانبية للقرص ده دوخة وغثيان. | Die Nebenwirkungen dieser Tablette sind Schwindel und Übelkeit. | De bijwerkingen van deze tablet zijn duizeligheid en misselijkheid. | Biverkningarna av den här tabletten är yrsel och illamående.
The vaccination protects children against this infection. | التطعيم بيحمي الأطفال من العدوى دي. | Die Impfung schützt Kinder vor dieser Infektion. | De vaccinatie beschermt kinderen tegen deze infectie. | Vaccinationen skyddar barn mot den här infektionen.
He had to stay in quarantine for a week. | كان لازم يقعد في حجر صحي أسبوع. | Er musste eine Woche in Quarantäne bleiben. | Hij moest een week in quarantaine blijven. | Han måste stanna i karantän en vecka.
The waiting time at the clinic was two hours. | وقت الانتظار في العيادة كان ساعتين. | Die Wartezeit in der Praxis betrug zwei Stunden. | De wachttijd in de praktijk was twee uur. | Väntetiden på vårdcentralen var två timmar.
The diagnosis was chronic, and the vaccination caused a side effect. | التشخيص كان مزمن، والتطعيم عمل أثر جانبي. | Die Diagnose war chronisch, und die Impfung verursachte eine Nebenwirkung. | De diagnose was chronisch en de vaccinatie veroorzaakte een bijwerking. | Diagnosen var kronisk och vaccineringen gav en biverkning.
The referral, the dose and the ointment are on the record. | التحويل والجرعة والمرهم في الملف. | Die Überweisung, die Dosis und die Salbe stehen in der Patientenakte. | De verwijzing, de dosis en de zalf staan in het dossier. | Remissen, dosen och salvan finns i journalen.
In an emergency the hospital visit is free. | في حالة طارئة زيارة المستشفى مجانية. | Im Notfall ist der Krankenhausbesuch kostenlos. | In een noodgeval is het ziekenhuisbezoek gratis. | I en nödsituation är sjukhusbesöket gratis.
A fracture or a burn heals in a few weeks. Addiction is different: it needs treatment and time. | الكسر أو الحرق بيطيب في كام أسبوع. الإدمان حاجة تانية: محتاج علاج ووقت. | Ein Bruch oder eine Verbrennung heilt in ein paar Wochen. Abhängigkeit ist anders: sie braucht Behandlung und Zeit. | Een breuk of een brandwond geneest in een paar weken. Verslaving is anders: ze vraagt behandeling en tijd. | En fraktur eller en brännskada läker på några veckor. Beroende är annorlunda: det behöver behandling och tid.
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
        "key": "u08",
        "pos": 10, "write_en": "a film, concert or exhibition you saw and what had happened before", "write_ar": "فيلم أو حفلة أو معرض شفته وإيه اللي حصل قبلها",
        "words": """
part_time_job | n | part-time job | شغل جزء من الوقت | die Teilzeitstelle, Teilzeitstellen | de deeltijdbaan, deeltijdbanen | deltidsjobbet
performance | n | performance | أداء | die Leistung, Leistungen | de prestatie, prestaties | prestationen
agreement_partial | n | consensus | توافق | der Konsens, Konsense | de consensus | konsensus
main_character | n | main character | الشخصية الرئيسية | die Hauptfigur, Hauptfiguren | de hoofdpersoon, hoofdpersonen | huvudpersonen
rehearsal | n | rehearsal | بروفة | die Probe, Proben | de repetitie, repetities | repetitionen
gallery | n | gallery | جاليري | die Galerie, Galerien | de galerie, galeries | galleriet
sculpture | n | sculpture | تمثال | die Skulptur, Skulpturen | het beeldhouwwerk | skulpturen
genre | n | genre | نوع فني | die Gattung, Gattungen | het genre, genres | genren
satire | n | satire | سخرية | die Satire, Satiren | de satire | satiren
parody | n | parody | محاكاة ساخرة | die Parodie, Parodien | de parodie, parodieën | parodin
art | n | art | فن | die Kunst | de kunst | konst 
painting | n | painting (picture) | لوحة | das Gemälde, Gemälde | het schilderij, schilderijen | en målning, målningar
artist | n | artist | فنان | der Künstler, Künstler | de kunstenaar, kunstenaars | en konstnär, konstnärer
concert | n | concert | حفلة موسيقية | das Konzert, Konzerte | het concert, concerten | en konsert, konserter
theatre | n | theatre | مسرح | das Theater, Theater | het theater, theaters | en teater, teatrar
famous | adj | famous | مشهور | berühmt | beroemd | berömd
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
art_critic | n | art review | نقد فني | die Kunstkritik, Kunstkritiken | de kunstrecensie | konstrecensionen
plot_twist | n | narrative | سرد | die Erzählung, Erzählungen | het verhaal, verhalen | berättelsen
review_culture | n | review | مراجعة عمل فني | die Rezension, Rezensionen | de recensie, recensies | recensionen
literature | n | literature | أدب | die Literatur | de literatuur | litteraturen
aesthetic | n | aesthetic | جماليات | die Ästhetik | de esthetiek | estetiken
motif | n | motif | فكرة متكررة | das Motiv, Motive | het motief, motieven | motivet
interpretation | n | interpretation | تأويل | die Deutung, Deutungen | de interpretatie, interpretaties | tolkningen
adaptation_film | n | adaptation | اقتباس فني | die Verfilmung, Verfilmungen | de verfilming, verfilmingen | filmatiseringen
premiere | n | premiere | عرض أول | die Premiere, Premieren | de première, premières | premiären
curator | n | curator | أمين معرض | der Kurator, Kuratoren | de curator, curatoren | curatorn
craft_n | n | craft | حرفة | das Handwerk | het ambacht | hantverket
classic_n | n | classic | عمل كلاسيكي | der Klassiker, Klassiker | de klassieker, klassiekers | klassikern
contemporary | adj | contemporary | معاصر | zeitgenössisch | hedendaags | samtida
anonymous | adj | anonymous | مجهول | anonym | anoniem | anonym
original_adj | adj | original | أصلي | ursprünglich | origineel | originell
climax | n | climax | ذروة | der Höhepunkt, Höhepunkte | het hoogtepunt, hoogtepunten | höjdpunkten
epilogue | n | epilogue | خاتمة | der Epilog, Epiloge | de epiloog, epilogen | epilogen
sequel | n | sequel | جزء تالٍ | die Fortsetzung, Fortsetzungen | het vervolg, vervolgen | uppföljaren
bestseller | n | bestseller | الأكثر مبيعا | der Bestseller, Bestseller | de bestseller, bestsellers | bästsäljaren
anthology | n | anthology | مختارات | die Anthologie, Anthologien | de bloemlezing, bloemlezingen | antologin
manuscript | n | manuscript | مخطوطة | das Manuskript, Manuskripte | het manuscript, manuscripten | manuskriptet
publisher | n | publisher | ناشر | der Verlag, Verlage | de uitgeverij, uitgeverijen | förlaget
festival_b1 | n | festival | مهرجان | das Festival, Festivals | het festival, festivals | festivalen
tradition2 | n | folk festival | مهرجان شعبي | das Volksfest, Volksfeste | het volksfeest, volksfeesten | folkfesten
encounter | n | encounter | لقاء | die Begegnung, Begegnungen | de ontmoeting, ontmoetingen | mötet
""",
        "sentences": """
This genre of film is popular with a young audience. | النوع ده من الأفلام محبوب عند الجمهور الشاب. | Diese Gattung von Filmen ist beim jungen Publikum beliebt. | Dit genre films is populair bij een jong publiek. | Den här genren av film är populär bland unga.
Satire can criticise politics without being rude. | السخرية تقدر تنتقد السياسة من غير وقاحة. | Satire kann Politik kritisieren, ohne unhöflich zu sein. | Satire kan de politiek bekritiseren zonder onbeleefd te zijn. | Satir kan kritisera politik utan att vara ohövlig.
After we had eaten, we went to the concert. | بعد ما كنا أكلنا، رحنا الحفلة. | Nachdem wir gegessen hatten, gingen wir ins Konzert. | Nadat we hadden gegeten, gingen we naar het concert. | Efter att vi hade ätit gick vi på konserten.
The artist is very famous. | الفنان مشهور جدًا. | Der Künstler ist sehr berühmt. | De kunstenaar is heel beroemd. | Konstnären är mycket berömd.
The curator explained the idea behind the exhibition. | أمين المعرض شرح الفكرة ورا المعرض. | Der Kurator erklärte die Idee hinter der Ausstellung. | De curator legde het idee achter de tentoonstelling uit. | Curatorn förklarade idén bakom utställningen.
The novel has a surprising climax and a short epilogue. | الرواية فيها ذروة مفاجئة وخاتمة قصيرة. | Der Roman hat einen überraschenden Höhepunkt und einen kurzen Epilog. | De roman heeft een verrassend hoogtepunt en een korte epiloog. | Romanen har en överraskande höjdpunkt och en kort epilog.
The sequel was weaker than the first film. | الجزء التاني كان أضعف من الفيلم الأول. | Die Fortsetzung war schwächer als der erste Film. | Het vervolg was zwakker dan de eerste film. | Uppföljaren var svagare än den första filmen.
The publisher sent the manuscript back with comments. | الناشر رجّع المخطوطة بملاحظات. | Der Verlag schickte das Manuskript mit Anmerkungen zurück. | De uitgeverij stuurde het manuscript met opmerkingen terug. | Förlaget skickade tillbaka manuskriptet med kommentarer.
We read a poem from an anthology in class. | قرينا قصيدة من مختارات في الكلاس. | Wir lasen im Unterricht ein Gedicht aus einer Anthologie. | We lazen in de les een gedicht uit een bloemlezing. | Vi läste en dikt ur en antologi på lektionen.
The painting is a classic of contemporary art. | اللوحة دي كلاسيكي في الفن المعاصر. | Das Gemälde ist ein Klassiker der zeitgenössischen Kunst. | Het schilderij is een klassieker van de hedendaagse kunst. | Målningen är en klassiker inom samtida konst.
The author stayed anonymous for many years. | المؤلف فضل يبقى مجهول سنين. | Der Autor blieb viele Jahre anonym. | De auteur bleef vele jaren anoniem. | Författaren var anonym i många år.
The orchestra rehearsed the soundtrack for three days. | الأوركسترا اتمرنت على موسيقى الفيلم تلات أيام. | Das Orchester probte die Filmmusik drei Tage lang. | Het orkest oefende drie dagen op de filmmuziek. | Orkestern repeterade filmmusiken i tre dagar.
The protagonist has the leading role in the screenplay. | البطل عنده الدور الرئيسي في السيناريو. | Die Hauptfigur hat die Hauptrolle im Drehbuch. | De hoofdpersoon heeft de hoofdrol in het scenario. | Huvudpersonen har huvudrollen i manuset.
The gallery shows a sculpture that the poet described in a chapter. | الجاليري بيعرض تمثال الشاعر وصفه في فصل. | Die Galerie zeigt eine Skulptur, die der Dichter in einem Kapitel beschrieb. | De galerie toont een sculptuur die de dichter in een hoofdstuk beschreef. | Galleriet visar en skulptur som poeten beskrev i ett kapitel.
Satire and parody need consensus about the subtitles. | السخرية والمحاكاة الساخرة محتاجين اتفاق على الترجمة. | Satire und Parodie brauchen einen Konsens über die Untertitel. | Satire en parodie vragen consensus over de ondertitels. | Satiren och parodin behöver konsensus om undertexten.
The part-time job affected the performance, and the biography says so. | الشغل الجزئي أثّر على الأداء، والسيرة بتقول كده. | Der Teilzeitjob beeinflusste die Leistung, und die Biografie sagt das auch. | De parttimebaan beïnvloedde de prestatie en de biografie zegt dat ook. | Deltidsjobbet påverkade prestationen och biografin säger detsamma.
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
        "key": "u09",
        "pos": 11, "write_en": "how you get around and the problems of traffic in your city", "write_ar": "بتتنقل إزاي ومشاكل المرور في مدينتك",
        "words": """
deforestation | n | deforestation | إزالة الغابات | die Abholzung | de ontbossing | avskogningen
ticket_office | n | ticket office | شباك تذاكر | die Kasse, Kassen | de kassa, kassa's | biljettkassan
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
traffic | n | traffic | مرور، زحمة | der Verkehr | het verkeer | en trafik
traffic_jam | n | traffic jam | زحمة | der Stau, Staus | de file, files | en bilkö, bilköer 
delay | n | delay | تأخير | die Verspätung, Verspätungen | de vertraging, vertragingen | en försening, förseningar
bicycle | n | bicycle | عجلة | das Fahrrad, Fahrräder | de fiets, fietsen | en cykel, cyklar
connection | n | connection (transport) | مواصلة | die Verbindung, Verbindungen | de verbinding, verbindingen | en förbindelse, förbindelser
public_transport | n | public transport | مواصلات عامة | die öffentlichen Verkehrsmittel | het openbaar vervoer | kollektivtrafik
arrive | v | to arrive | يوصل | ankommen | aankomen | komma fram
miss | v | to miss (a train) | يفوّت | verpassen | missen | missa
pavement_wide | n | footpath | رصيف | der Gehweg, Gehwege | het voetpad, voetpaden | gångbanan
roundabout | n | roundabout | ميدان | der Kreisverkehr, Kreisverkehre | de rotonde, rotondes | rondellen
speed_limit | n | speed limit | سرعة محددة | die Geschwindigkeitsbegrenzung | de maximumsnelheid | hastighetsgränsen
public_transport_b1 | n | public transport | مواصلات عامة | der Nahverkehr | het openbaar vervoer | kollektivtrafiken
mobility | n | mobility | حركة وتنقل | die Mobilität | de mobiliteit | rörligheten
cycle_lane | n | cycle lane | حارة دراجات | der Radweg, Radwege | het fietspad | cykelbanan
accommodation | n | accommodation | سكن | die Unterkunft, Unterkünfte | de accommodatie, accommodaties | boendet
guided_tour | n | guided tour | جولة بمرشد | die Führung, Führungen | de rondleiding, rondleidingen | rundturen
domestic | adj | domestic | داخلي | inländisch | binnenlands | inhemsk
refund_ticket | n | refund | استرداد | die Erstattung, Erstattungen | de terugbetaling, terugbetalingen | återbetalningen
explore | v | to explore | يستكشف | erkunden | verkennen | utforska
pack_v | v | to pack | يحزم | packen | inpakken | packa
delay_v | v | to delay | يؤجل | verschieben | uitstellen | skjuta upp
ticket_machine | n | ticket machine | ماكينة تذاكر | der Fahrkartenautomat, Fahrkartenautomaten | de kaartautomaat | biljettautomaten
accommodation2 | n | guesthouse | بيت ضيافة | die Pension, Pensionen | het pension, pensions | pensionatet
booking_ref | n | booking reference | رقم الحجز | die Buchungsnummer, Buchungsnummern | het boekingsnummer | bokningsnumret
insurance_travel | n | cancellation insurance | تأمين إلغاء | die Reiserücktrittsversicherung | de annuleringsverzekering | avbeställningsskyddet
scenery | n | scenery | منظر طبيعي | die Landschaft, Landschaften | het landschap, landschappen | landskapet
layover | n | layover | توقف بين رحلتين | der Zwischenstopp, Zwischenstopps | de tussenstop, tussenstops | mellanlandningen
jet_lag | n | jet lag | إجهاد السفر | der Jetlag | de jetlag | jetlag
duty_free | n | duty-free shop | سوق حرة | der Duty-free-Shop, Duty-free-Shops | de taxfreewinkel | taxfreebutiken
homestay | n | host family | أسرة مضيفة | die Gastfamilie, Gastfamilien | het gastgezin, gastgezinnen | värdfamiljen
souvenir_shop | n | gift shop | محل هدايا | der Souvenirladen, Souvenirläden | de souvenirwinkel | souvenirbutiken
time_zone | n | time zone | منطقة زمنية | die Zeitzone, Zeitzonen | de tijdzone, tijdzones | tidszonen
peak_season | n | peak season | موسم الذروة | die Hochsaison | het hoogseizoen | högsäsongen
off_season | n | off season | موسم هادي | die Nebensaison | het laagseizoen | lågsäsongen
itinerary_plan | n | travel plan | خطة سفر | die Reiseplanung | de reisplanning | reseplaneringen
stopover | n | stopover | توقف | der Aufenthalt, Aufenthalte | de tussenlanding, tussenlandingen | uppehållet
transfer_desk | n | transfer desk | مكتب تحويل | der Transferschalter, Transferschalter | de balie voor overstappen | transferdisken
boarding | n | boarding | صعود الطائرة | das Boarding | het boarden | boardningen
city_tour | n | city tour | جولة في المدينة | die Stadtrundfahrt, Stadtrundfahrten | de stadsrondrit, stadsrondritten | stadsrundturen
hiking_trail | n | hiking trail | ممر مشي | der Wanderweg, Wanderwege | het wandelpad, wandelpaden | vandringsleden
mountain_range | n | mountain range | سلسلة جبال | das Gebirge, Gebirge | het gebergte, gebergten | bergskedjan
backpacker | n | backpacker | رحالة | der Rucksacktourist, Rucksacktouristen | de backpacker, backpackers | ryggsäcksresenären
""",
        "sentences": """
I am having my bike repaired. | بصلّح العجلة (عند حد). | Ich lasse mein Fahrrad reparieren. | Ik laat mijn fiets repareren. | Jag låter reparera min cykel.
Because of the traffic jam I missed the train. | بسبب الزحمة فوّت القطر. | Wegen des Staus habe ich den Zug verpasst. | Vanwege de file heb ik de trein gemist. | På grund av bilkön missade jag tåget. 
During the journey the train had a delay. | خلال الرحلة القطر اتأخر. | Während der Fahrt hatte der Zug Verspätung. | Tijdens de reis had de trein vertraging. | Under resan var tåget försenat.
Instead of the car I take the bike. | بدل العربية باخد العجلة. | Statt des Autos nehme ich das Fahrrad. | In plaats van de auto neem ik de fiets. | I stället för bilen tar jag cykeln.
The tenant signed a tenancy agreement for two years. | المستأجر وقع عقد إيجار لسنتين. | Der Mieter unterschrieb einen Mietvertrag für zwei Jahre. | De huurder ondertekende een huurcontract voor twee jaar. | Hyresgästen skrev under ett hyresavtal på två år.
The deadline for the residence permit is next Friday. | آخر ميعاد للإقامة الجمعة الجاية. | Die Frist für die Aufenthaltserlaubnis ist nächsten Freitag. | De deadline voor de verblijfsvergunning is volgende vrijdag. | Tidsfristen för uppehållstillståndet är nästa fredag.
A new cycle lane makes the road safer for pedestrians. | حارة دراجات جديدة بتخلي الطريق أأمن للماشي. | Ein neuer Radweg macht die Straße für Fußgänger sicherer. | Een nieuw fietspad maakt de weg veiliger voor voetgangers. | En ny cykelbana gör vägen säkrare för fotgängare.
We had a three-hour layover in Istanbul. | كان عندنا توقف تلات ساعات في إسطنبول. | Wir hatten einen dreistündigen Zwischenstopp in Istanbul. | We hadden een tussenstop van drie uur in Istanbul. | Vi hade en tre timmar lång mellanlandning i Istanbul. 
Jet lag made me tired for two days. | إجهاد السفر خلاني تعبان يومين. | Der Jetlag machte mich zwei Tage lang müde. | De jetlag maakte me twee dagen moe. | Jetlaggen gjorde mig trött i två dagar.
The duty-free shop is next to the gate. | السوق الحرة جنب البوابة. | Der Duty-free-Shop ist neben dem Gate. | De taxfreewinkel is naast de gate. | Taxfreebutiken ligger bredvid gaten.
We booked a guided tour and an excursion to the coast. | حجزنا جولة بمرشد ورحلة للساحل. | Wir buchten eine Führung und einen Ausflug an die Küste. | We boekten een rondleiding en een uitstapje naar de kust. | Vi bokade en rundtur och en utflykt till kusten.
The guidebook recommends a hiking trail along the mountain range. | الدليل السياحي بينصح بممر مشي على سلسلة الجبال. | Der Reiseführer empfiehlt einen Wanderweg entlang des Gebirges. | De reisgids raadt een wandelpad langs het gebergte aan. | Reseguiden rekommenderar en vandringsled längs bergskedjan.
In peak season the seaside is full of backpackers. | في موسم الذروة الساحل مليان رحالة. | In der Hochsaison ist die Küste voller Rucksacktouristen. | In het hoogseizoen staat de kust vol backpackers. | Under högsäsongen är havskusten full av ryggsäcksresenärer.
The time zone changed by two hours during the flight. | المنطقة الزمنية اتغيرت ساعتين في الرحلة. | Die Zeitzone änderte sich während des Flugs um zwei Stunden. | De tijdzone veranderde twee uur tijdens de vlucht. | Tidszonen ändrades två timmar under flyget.
Our host family cooked a local dish for us. | الأسرة المضيفة طبختلنا أكلة بلدية. | Unsere Gastfamilie kochte ein lokales Gericht für uns. | Ons gastgezin kookte een lokaal gerecht voor ons. | Vår värdfamilj lagade en lokal rätt åt oss.
There is a ticket office next to the motorway. Cyclists stop there to buy their season ticket. | جنب الأوتوستراد فيه شباك تذاكر. الراكبين بيقفوا هناك ويشتروا اشتراكهم. | Neben der Autobahn gibt es einen Fahrkartenschalter. Radfahrer halten dort an und kaufen ihre Zeitkarte. | Naast de snelweg is er een loket. Fietsers stoppen daar om hun abonnement te kopen. | Bredvid motorvägen finns en biljettkassa. Cyklister stannar där och köper sitt periodkort.
The electric car stopped at the charging station. The traffic jam started right there. | العربية الكهربا وقفت عند محطة الشحن. والزحمة بدأت من هناك بالظبط. | Das Elektroauto blieb an der Ladestation stehen. Genau dort begann der Stau. | De elektrische auto viel stil bij het laadstation. Precies daar begon de file. | Elbilen stannade vid laddstationen. Det var där köbildningen började.
""",
        "text": {'slug': 'three_days_in_lisbon',
 'title': {'de': 'Drei Tage in Lissabon', 'nl': 'Drie dagen in Lissabon', 'sv': 'Tre dagar i Lissabon'},
 'body': {'de': 'Unsere Reise begann mit einem Zwischenstopp in Madrid. Der Anschluss war knapp, und unser Gepäck kam erst am nächsten Tag. In Lissabon wohnten wir in einer kleinen Pension im alten '
                'Viertel. Am ersten Morgen machten wir eine Führung durch die Altstadt; der Reiseführer erklärte uns die Geschichte jeder Straße. Am zweiten Tag fuhren wir mit der Straßenbahn an die '
                'Küste. Am letzten Abend aßen wir in einem kleinen Restaurant und hörten Fado. Fazit: Die Verspätung war ärgerlich, aber die Reise war es wert.',
          'nl': 'Onze reis begon met een tussenstop in Madrid. De overstap was krap en onze bagage kwam pas de volgende dag. In Lissabon woonden we in een klein pension in de oude wijk. De eerste '
                'ochtend maakten we een rondleiding door de oude stad; de gids vertelde ons de geschiedenis van elke straat. De tweede dag namen we de tram naar de kust. De laatste avond aten we in '
                'een klein restaurant en luisterden naar fado. Conclusie: de vertraging was vervelend, maar de reis was het waard.',
          'sv': 'Vår resa började med en mellanlandning i Madrid. Bytet var knappt och vårt bagage kom först nästa dag. I Lissabon bodde vi på ett litet pensionat i den gamla stadsdelen. Första '
                'morgonen gjorde vi en rundtur i gamla stan; guiden berättade historien bakom varje gata. Andra dagen tog vi spårvagnen till kusten. Sista kvällen åt vi på en liten restaurang och '
                'lyssnade på fado. Slutsats: förseningen var irriterande, men resan var värd det.'},
 'en': 'Our trip began with a layover in Madrid. The connection was tight, and our luggage only arrived the next day. In Lisbon we stayed in a small guesthouse in the old quarter. On the first '
       'morning we took a guided tour of the old town; the guide told us the history of every street. On the second day we took the tram to the coast. On the last evening we ate in a small '
       'restaurant and listened to fado. Verdict: the delay was annoying, but the trip was worth it.',
 'ar': 'رحلتنا بدأت بتوقف في مدريد. الربط كان ضيق، وعفشنا وصل تاني يوم. في لشبونة قعدنا في بيت ضيافة صغير في الحي القديم. أول صباح عملنا جولة في البلدة القديمة؛ المرشد حكالنا تاريخ كل شارع. تاني يوم '
       'أخدنا الترام للساحل. آخر ليلة أكلنا في مطعم صغير وسمعنا فادو. الخلاصة: التأخير كان مزعج، بس الرحلة كانت تستاهل.',
 'glossary': ['congestion', 'guided_tour', 'accommodation2', 'layover'],
 'questions': {'de': [('Wo war der Zwischenstopp?', ['In Lissabon', 'In Madrid', 'In Porto'], 1),
                      ('Wann kam das Gepäck?', ['Am ersten Tag', 'Am nächsten Tag', 'Gar nicht'], 1),
                      ('Was machten sie am letzten Abend?', ['Sie gingen ins Museum', 'Sie hörten Fado', 'Sie fuhren an die Küste'], 1)],
               'nl': [('Waar was de tussenstop?', ['In Lissabon', 'In Madrid', 'In Porto'], 1),
                      ('Wanneer kwam de bagage?', ['Op de eerste dag', 'De volgende dag', 'Helemaal niet'], 1),
                      ('Wat deden ze de laatste avond?', ['Ze gingen naar het museum', 'Ze luisterden naar fado', 'Ze gingen naar de kust'], 1)],
               'sv': [('Var var mellanlandningen?', ['I Lissabon', 'I Madrid', 'I Porto'], 1),
                      ('När kom bagaget?', ['Första dagen', 'Nästa dag', 'Aldrig'], 1),
                      ('Vad gjorde de sista kvällen?', ['De gick på museum', 'De lyssnade på fado', 'De åkte till kusten'], 1)]}},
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
 "exercises": [("På grund av bilkön ___ jag tåget. (missa, past)", "missade", "missa"), ("I stället ___ bilen tar jag cykeln.", "för", "i stället för"),
               ("___ resan var tåget försenat. (during)", "Under", "under"), ("Jag kom sent ___ det var kö. (because)", "eftersom", "eftersom")]},
        },
    },
    {
        "key": "u10",
        "pos": 9, "write_en": "what you would change if you were the mayor of your city", "write_ar": "كنت هتغير إيه لو كنت محافظ مدينتك",
        "words": """
negotiation_opinion | n | discussion | مناقشة | die Diskussion, Diskussionen | de discussie, discussies | diskussionen
tendency2 | n | trend | اتجاه عام | der Trend, Trends | de trend, trends | trenden
outcome | n | outcome | محصلة | das Resultat, Resultate | de uitkomst, uitkomsten | utfallet
factor | n | factor | عامل | der Faktor, Faktoren | de factor, factoren | faktorn
counterargument | n | counterargument | حجة مضادة | das Gegenargument, Gegenargumente | het tegenargument, tegenargumenten | motargumentet
awareness | n | awareness | وعي | das Bewusstsein | het bewustzijn | medvetenheten
campaign | n | campaign | حملة | die Kampagne, Kampagnen | de campagne, campagnes | kampanjen, kampanjerna
protest | n | protest | احتجاج | der Protest, Proteste | het protest, protesten | protesten, protesterna
petition | n | petition | عريضة | die Petition, Petitionen | de petitie, petities | namninsamlingen
awareness_campaign | n | awareness campaign | حملة توعية | die Aufklärungskampagne | de bewustwordingscampagne | informationskampanjen
opinion | n | opinion | رأي | die Meinung, Meinungen | de mening, meningen | en åsikt, åsikter
mayor | n | mayor | محافظ | der Bürgermeister, Bürgermeister | de burgemeester, burgemeesters | borgmästaren
council | n | council | مجلس محلي | der Stadtrat, Stadträte | de gemeenteraad, gemeenteraden | kommunfullmäktige
public_space | n | public space | مساحة عامة | der öffentliche Raum | de openbare ruimte | den offentliga platsen
infrastructure | n | infrastructure | بنية تحتية | die Infrastruktur | de infrastructuur | infrastrukturen
referendum | n | referendum | استفتاء | der Volksentscheid, Volksentscheide | het referendum, referenda | folkomröstningen
transparency | n | transparency | شفافية | die Transparenz | de transparantie | öppenheten
corruption | n | corruption | فساد | die Korruption | de corruptie | korruptionen
citizenship | n | citizenship | مواطنة | die Staatsangehörigkeit | het staatsburgerschap | medborgarskapet
housing_benefit | n | housing benefit | دعم سكن | das Wohngeld | de huurtoeslag | bostadsbidraget
poverty | n | poverty | فقر | die Armut | de armoede | fattigdomen
inequality | n | inequality | عدم مساواة | die Ungleichheit, Ungleichheiten | de ongelijkheid | ojämlikheten
migration | n | migration | هجرة | die Migration, Migrationen | de migratie | migrationen
refugee_b1 | n | refugee | لاجئ | der Flüchtling, Flüchtlinge | de vluchteling, vluchtelingen | flyktingen
eviction | n | eviction | إخلاء | die Wohnungskündigung, Wohnungskündigungen | de huisuitzetting | vräkningen
bureaucracy | n | bureaucracy | بيروقراطية | die Bürokratie | de bureaucratie | byråkratin
demonstration_b1 | n | demonstration | مظاهرة | die Demonstration, Demonstrationen | de demonstratie, demonstraties | demonstrationen
candidate_politics | n | candidate | مرشح | der Kandidat, Kandidaten | de kandidaat, kandidaten | kandidaten
minority | n | minority | أقلية | die Minderheit, Minderheiten | de minderheid | minoriteten
community_centre | n | community centre | مركز شباب | das Bürgerhaus, Bürgerhäuser | het buurthuis | medborgarhuset
discrimination | n | discrimination | تمييز | die Diskriminierung | de discriminatie | diskrimineringen
public_opinion | n | public opinion | رأي عام | die öffentliche Meinung | de publieke opinie | den allmänna opinionen
civic_duty | n | civic duty | واجب مدني | die Bürgerpflicht, Bürgerpflichten | de burgerplicht | medborgerliga plikten
entitlement | n | entitlement | استحقاق | der Anspruch, Ansprüche | het recht, rechten | rätten
solidarity | n | solidarity | تضامن | die Solidarität | de solidariteit | solidariteten
inflation | n | inflation | تضخم | die Inflation | de inflatie | inflationen
recession | n | recession | كساد | die Rezession, Rezessionen | de recessie, recessies | lågkonjunkturen
deficit | n | deficit | عجز | das Defizit, Defizite | het tekort, tekorten | underskottet
surplus | n | surplus | فائض | der Überschuss, Überschüsse | het overschot, overschotten | överskottet
stereotype | n | stereotype | صورة نمطية | das Klischee, Klischees | het stereotype, stereotypen | stereotypen
suspicion | n | suspicion | ريبة | der Verdacht | het vermoeden | misstanken
loyalty | n | loyalty | ولاء | die Loyalität | de loyaliteit | lojaliteten
liability | n | liability | مسؤولية قانونية | die Haftung | de aansprakelijkheid | ansvaret
mediation | n | mediation | وساطة | die Vermittlung, Vermittlungen | de bemiddeling | medlingen
controversy | n | controversy | جدل | die Kontroverse, Kontroversen | de controverse, controverses | kontroversen
welfare | n | welfare | رفاهية | die Fürsorge | het welzijn | välfärden
wealth | n | wealth | ثروة | der Wohlstand | de welvaart | välståndet
revenue | n | revenue | إيرادات | die Einnahmen | de inkomsten | intäkterna
funding | n | funding | تمويل | die Finanzierung, Finanzierungen | de financiering | finansieringen
expenditure | n | expenditure | إنفاق | die Ausgaben | de uitgaven | utgifterna
stability | n | stability | استقرار | die Stabilität | de stabiliteit | stabiliteten
government | n | government | حكومة | die Regierung, Regierungen | de regering, regeringen | en regering, regeringar
election | n | election | انتخابات | die Wahl, Wahlen | de verkiezing, verkiezingen | ett val, val
vote | v | to vote | ينتخب، يصوّت | wählen | stemmen | rösta
citizen | n | citizen | مواطن | der Bürger, Bürger | de burger, burgers | en medborgare, medborgare
equal | adj | equal | متساوي | gleich | gelijk | lika
council_meeting | n | council meeting | جلسة المجلس | die Ratssitzung, Ratssitzungen | de raadsvergadering | kommunfullmäktigemötet
grant | n | grant | منحة | der Zuschuss, Zuschüsse | de subsidie, subsidies | anslaget
promise_politics | n | election promise | وعد انتخابي | das Wahlversprechen, Wahlversprechen | de verkiezingsbelofte | vallöftet
confidence | n | confidence | ثقة | das Vertrauen | het vertrouwen | förtroendet
sympathy | n | sympathy | تعاطف | das Mitgefühl | het medeleven | medkänslan
measure_env | n | measure | إجراء | die Maßnahme, Maßnahmen | de maatregel, maatregelen | åtgärden
impact_n | n | impact | أثر | die Auswirkung, Auswirkungen | de uitwerking, uitwerkingen | effekten
increase_n | n | increase | زيادة | die Zunahme, Zunahmen | de toename | ökningen
decrease_n | n | decrease | نقصان | die Abnahme, Abnahmen | de afname | minskningen
decline_n | n | decline | تراجع | der Rückgang | de teruggang | nedgången
burden | n | burden | عبء | die Belastung, Belastungen | de belasting, belastingen | belastningen
demand_n | n | demand | طلب كبير | die Nachfrage, Nachfragen | de vraag | efterfrågan
measurement | n | measurement | قياس | die Messung, Messungen | de meting, metingen | mätningen
threshold | n | threshold | حد أدنى | der Grenzwert, Grenzwerte | de grenswaarde, grenswaarden | gränsvärdet
incentive | n | incentive | حافز | der Anreiz, Anreize | de stimulans, stimulansen | incitamentet
""",
        "sentences": """
The trend shows that young people read fewer newspapers. | الاتجاه بيوضح إن الشباب بيقروا جرانل أقل. | Der Trend zeigt, dass junge Leute weniger Zeitungen lesen. | De trend laat zien dat jongeren minder kranten lezen. | Trenden visar att unga läser färre tidningar.
The outcome of the discussion was a clear compromise. | محصلة المناقشة كانت حل وسط واضح. | Das Resultat der Diskussion war ein klarer Kompromiss. | De uitkomst van de discussie was een duidelijk compromis. | Utfallet av diskussionen var en tydlig kompromiss.
One important factor is the price. | عامل مهم واحد هو السعر. | Ein wichtiger Faktor ist der Preis. | Een belangrijke factor is de prijs. | En viktig faktor är priset.
Please give me one example and one counterargument. | اديني مثال واحد وحجة مضادة واحدة. | Gib mir bitte ein Beispiel und ein Gegenargument. | Geef me alsjeblieft één voorbeeld en één tegenargument. | Ge mig ett exempel och ett motargument.
Housing benefit helps families with a low income. | دعم السكن بيساعد الأسر اللي دخلها قليل. | Das Wohngeld hilft Familien mit niedrigem Einkommen. | De huurtoeslag helpt gezinnen met een laag inkomen. | Bostadsbidraget hjälper familjer med låg inkomst.
Before the election, every candidate promised more transparency. | قبل الانتخابات كل مرشح وعد بشفافية أكتر. | Vor der Wahl versprach jeder Kandidat mehr Transparenz. | Voor de verkiezing beloofde elke kandidaat meer transparantie. | Före valet lovade varje kandidat mer transparens.
The majority voted for the new regulation. | الأغلبية صوتت للائحة الجديدة. | Die Mehrheit stimmte für die neue Verordnung. | De meerderheid stemde voor de nieuwe verordening. | Majoriteten röstade för den nya förordningen.
The authority sent me the application form by post. | الجهة الرسمية بعتتلي الاستمارة بالبريد. | Die Behörde schickte mir das Antragsformular per Post. | De instantie stuurde me het aanvraagformulier per post. | Myndigheten skickade ansökningsformuläret med posten.
If I had voted, the result would have been different. | لو كنت صوّت، النتيجة كانت هتبقى مختلفة. | Wenn ich gewählt hätte, wäre das Ergebnis anders gewesen. | Als ik had gestemd, was de uitslag anders geweest. | Om jag hade röstat hade resultatet blivit annorlunda.
The more people vote, the better. | كل ما الناس تصوّت أكتر، كل ما يبقى أحسن. | Je mehr Menschen wählen, desto besser. | Hoe meer mensen stemmen, hoe beter. | Ju fler som röstar, desto bättre.
All citizens have equal rights. | كل المواطنين ليهم حقوق متساوية. | Alle Bürger haben gleiche Rechte. | Alle burgers hebben gelijke rechten. | Alla medborgare har lika rättigheter.
The government wants to reduce emissions by half. | الحكومة عايزة تقلل الانبعاثات للنص. | Die Regierung will die Emissionen halbieren. | De regering wil de uitstoot halveren. | Regeringen vill halvera utsläppen.
My browser asks for the password every time I log in. | المتصفح بيطلب كلمة السر كل مرة أدخل. | Mein Browser fragt bei jeder Anmeldung nach dem Passwort. | Mijn browser vraagt bij elke inlog naar het wachtwoord. | Min webbläsare frågar efter lösenordet varje gång jag loggar in.
The most important factor in the campaign is awareness. The counterargument only came later. | أهم عامل في الحملة هو الوعي. والحجة المضادة جت متأخر. | Der wichtigste Faktor in der Kampagne ist das Bewusstsein. Das Gegenargument kam erst später. | De belangrijkste factor in de campagne is het bewustzijn. Het tegenargument kwam pas later. | Den viktigaste faktorn i kampanjen är medvetenheten. Motargumentet kom först senare.
The protest and the petition made the mayor invest in infrastructure. | الاحتجاج والعريضة خلوا المحافظ يستثمر في البنية التحتية. | Der Protest und die Petition brachten den Bürgermeister dazu, in die Infrastruktur zu investieren. | Het protest en de petitie zorgden dat de burgemeester in de infrastructuur investeerde. | Protesten och namninsamlingen fick borgmästaren att satsa på infrastrukturen.
""",
                "text": {'slug': 'one_form_three_weeks',
 'title': {'de': 'Ein Formular, drei Wochen', 'nl': 'Eén formulier, drie weken', 'sv': 'Ett formulär, tre veckor'},
 'body': {'de': 'Als ich in die neue Wohnung zog, brauchte ich eine Aufenthaltserlaubnis. Der Beamte gab mir ein Formular und sagte: Die Frist ist drei Wochen. Ich füllte das Antragsformular am '
                'Abend aus und brachte alle Papiere zur Behörde. Nach zwei Wochen kam ein Brief: Ein Dokument fehlte. Ich war frustriert, aber die Frau am Schalter half mir. Am Ende dauerte alles '
                'fünf Wochen. Heute weiß ich: Bürokratie ist langsam, aber mit Geduld und klaren Kopien funktioniert sie.',
          'nl': 'Toen ik naar het nieuwe appartement verhuisde, had ik een verblijfsvergunning nodig. De ambtenaar gaf me een formulier en zei: de deadline is drie weken. Ik vulde het '
                "aanvraagformulier 's avonds in en bracht alle papieren naar de instantie. Na twee weken kwam er een brief: er ontbrak een document. Ik was gefrustreerd, maar de vrouw aan de balie "
                'hielp me. Uiteindelijk duurde alles vijf weken. Vandaag weet ik: bureaucratie is traag, maar met geduld en duidelijke kopieën werkt het.',
          'sv': 'När jag flyttade till den nya lägenheten behövde jag ett uppehållstillstånd. Tjänstemannen gav mig ett formulär och sade: tidsfristen är tre veckor. Jag fyllde i '
                'ansökningsformuläret på kvällen och lämnade alla papper till myndigheten. Efter två veckor kom ett brev: ett dokument saknades. Jag var frustrerad, men kvinnan i luckan hjälpte mig. '
                'Till slut tog allt fem veckor. I dag vet jag: byråkratin är långsam, men med tålamod och tydliga kopior fungerar den.'},
 'en': 'When I moved into the new flat I needed a residence permit. The official gave me a form and said: the deadline is three weeks. I filled in the application form in the evening and took all '
       'the papers to the authority. After two weeks a letter arrived: one document was missing. I was frustrated, but the woman at the counter helped me. In the end everything took five weeks. '
       'Today I know: bureaucracy is slow, but with patience and clear copies it works.',
 'ar': 'لما عزلت الشقة الجديدة كنت محتاج إقامة. الموظف إداني استمارة وقال: آخر ميعاد تلات أسابيع. مليت الاستمارة بالليل ووديت كل الورق للجهة. بعد أسبوعين وصل جواب: ناقص مستند. اتضايقت، بس الست اللي '
       'على الشباك ساعدتني. في الآخر كله خد خمس أسابيع. النهاردة عارف إن البيروقراطية بطيئة، بس بالصبر والصور الواضحة بتشتغل.',
 'glossary': ['bureaucracy', 'entitlement', 'citizenship', 'transparency'],
 'questions': {'de': [('Was brauchte der Erzähler?', ['Eine Arbeitserlaubnis', 'Eine Aufenthaltserlaubnis', 'Ein Visum'], 1),
                      ('Wie lange war die Frist?', ['Zwei Wochen', 'Drei Wochen', 'Fünf Wochen'], 1),
                      ('Warum kam nach zwei Wochen ein Brief?', ['Ein Dokument fehlte', 'Der Antrag war zu spät', 'Das Formular war falsch'], 0)],
               'nl': [('Wat had de verteller nodig?', ['Een werkvergunning', 'Een verblijfsvergunning', 'Een visum'], 1),
                      ('Hoe lang was de deadline?', ['Twee weken', 'Drie weken', 'Vijf weken'], 1),
                      ('Waarom kwam er na twee weken een brief?', ['Er ontbrak een document', 'De aanvraag was te laat', 'Het formulier was fout'], 0)],
               'sv': [('Vad behövde berättaren?', ['Arbetstillstånd', 'Uppehållstillstånd', 'Visum'], 1),
                      ('Hur lång var tidsfristen?', ['Två veckor', 'Tre veckor', 'Fem veckor'], 1),
                      ('Varför kom ett brev efter två veckor?', ['Ett dokument saknades', 'Ansökan var för sen', 'Formuläret var fel'], 0)]}},
        "grammar": {
            "de": G(("Konjunktiv II past; je ... desto", "الـ Konjunktiv II في الماضي؛ je ... desto"),
                    ("Unreal past: hätte/wäre + participle: Wenn ich gewählt hätte, wäre das Ergebnis anders gewesen. Ich hätte das nicht gemacht. With modal verbs: Ich hätte kommen können.\n\nje + comparative (verb at the end), desto + comparative + verb: Je mehr Menschen wählen, desto besser ist es.",
                     "الماضي غير الحقيقي: hätte/wäre + اسم المفعول: Wenn ich gewählt hätte, wäre das Ergebnis anders gewesen. Ich hätte das nicht gemacht. ومع الأفعال الناقصة: Ich hätte kommen können.\n\nje + صيغة مقارنة (الفعل في الآخر)، desto + صيغة مقارنة + الفعل: Je mehr Menschen wählen, desto besser ist es."),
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
        "key": "u11",
        "pos": 12, "write_en": "a person who is important to you and why", "write_ar": "شخص مهم بالنسبالك وليه",
        "words": """
respect | v | to respect | يحترم | respektieren | respecteren | respektera
tolerance | n | tolerance | تسامح | die Toleranz | de tolerantie | toleransen
consideration | n | consideration | مراعاة | die Rücksicht | de consideratie | hänsynen
emotional | adj | emotional | عاطفي | emotional | emotioneel | känslomässig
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
relationship | n | relationship | علاقة | die Beziehung, Beziehungen | de relatie, relaties | relationen
friendship_n | n | friendship | صداقة | die Freundschaft, Freundschaften | de vriendschap, vriendschappen | vänskapen
partner_n | n | partner | شريك | der Partner, Partner | de partner, partners | partnern
marriage | n | marriage | جواز | die Ehe, Ehen | het huwelijk, huwelijken | äktenskapet
divorce_n | n | divorce | طلاق | die Scheidung, Scheidungen | de scheiding, scheidingen | skilsmässan
quarrel_n | n | quarrel | خناقة | der Wortwechsel, Wortwechsel | de ruzie, ruzies | grälet
apology | n | apology | اعتذار | die Entschuldigung, Entschuldigungen | de verontschuldiging, verontschuldigingen | ursäkten
forgiveness | n | forgiveness | مسامحة | die Vergebung | de vergeving | förlåtelsen
affection | n | affection | حنان | die Zuneigung | de genegenheid | tillgivenheten
heartbreak | n | heartbreak | انكسار القلب | der Liebeskummer | het liefdesverdriet | hjärtesorgen
closeness | n | closeness | قرب | die Nähe | de nabijheid | närheten
in_laws | n | in-laws | أهل الزوج | die Schwiegereltern | de schoonouders | svärföräldrarna
relative_n | n | relative | قريب | der Verwandte, Verwandten | de familielid, familieleden | släktingen
upbringing | n | upbringing | تربية | die Erziehung | de opvoeding | uppfostran
to_miss_someone | v | to miss (someone) | يوحشه | vermissen | missen | sakna
to_forgive | v | to forgive | يسامح | verzeihen | vergeven | förlåta
to_break_up | v | to break up | ينفصل | sich trennen | uit elkaar gaan | göra slut
to_get_engaged | v | to get engaged | يتخطب | sich verloben | zich verloven | förlova sig
supportive | adj | supportive | داعم | unterstützend | ondersteunend | stöttande
caring | adj | caring | حنين | fürsorglich | zorgzaam | omtänksam
distant_adj | adj | distant | بعيد | distanziert | afstandelijk | distanserad 
jealousy_n | n | envy | حسد | der Neid | de afgunst | avundsjukan
empathy_n | n | understanding | تفهم | das Verständnis | het begrip | förståelsen
""",
        "sentences": """
You have to respect the quiet hours in the building. | لازم تحترم ساعات الهدوء في العمارة. | Du musst die Ruhezeiten im Haus respektieren. | Je moet de stille uren in het gebouw respecteren. | Du måste respektera de tysta timmarna i huset.
I often think of my family. | بفكر في عيلتي كتير. | Ich denke oft an meine Familie. | Ik denk vaak aan mijn familie. | Jag tänker ofta på min familj.
She dreams of a house by the sea. | بتحلم ببيت على البحر. | Sie träumt von einem Haus am Meer. | Ze droomt van een huis aan zee. | Hon drömmer om ett hus vid havet.
I work overtime twice a month. | بعمل عمل إضافي مرتين في الشهر. | Ich mache zweimal im Monat Überstunden. | Ik werk twee keer per maand over. | Jag jobbar övertid två gånger i månaden.
Tolerance and consideration matter more than rules here. The question is emotional, not a question of loneliness. | التسامح والمراعاة أهم من القواعد هنا. المسألة عاطفية، ومش مسألة وحدة. | Hier zählen Toleranz und Rücksicht mehr als Regeln. Die Frage ist emotional und keine Frage der Einsamkeit. | Hier tellen tolerantie en consideratie meer dan regels. De kwestie is emotioneel en gaat niet over eenzaamheid. | Här spelar tolerans och hänsyn större roll än regler. Frågan är känslomässig och handlar inte om ensamhet.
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
        "key": "u12",
        "pos": 13, "write_en": "a technology you use every day and how it has changed your life", "write_ar": "تكنولوجيا بتستخدمها كل يوم وغيّرت حياتك إزاي",
        "words": """
research_paper | n | research paper | بحث | die Hausarbeit, Hausarbeiten | de scriptie, scripties | uppsatsen
citation | n | source reference | مرجع | die Quellenangabe, Quellenangaben | de bronvermelding | källhänvisningen
internet_contract | n | internet contract | عقد إنترنت | der Internetvertrag, Internetverträge | het internetcontract | internetavtalet
software | n | software | برمجيات | die Software | de software | programvaran
hardware | n | hardware | أجهزة | die Hardware | de hardware | hårdvaran
digital | adj | digital | رقمي | digital | digitaal | digital
hacker | n | hacker | هاكر | der Hacker, Hacker | de hacker, hackers | hackaren
security_online | n | online security | أمان أونلاين | die Sicherheit im Netz | de online veiligheid | nätsäkerheten
update_software | n | update | تحديث | die Aktualisierung, Aktualisierungen | de update, updates | uppdateringen
science | n | science | علم | die Wissenschaft, Wissenschaften | de wetenschap, wetenschappen | en vetenskap, vetenskaper
invention | n | invention | اختراع | die Erfindung, Erfindungen | de uitvinding, uitvindingen | en uppfinning, uppfinningar
develop | v | to develop | يطوّر | entwickeln | ontwikkelen | utveckla
device | n | device | جهاز | das Gerät, Geräte | het apparaat, apparaten | en apparat, apparater
growing | adj | growing | متزايد | wachsend | groeiend | växande
developed | adj | developed | متطور | entwickelt | ontwikkeld | utvecklad
academic_writing | n | academic writing | كتابة أكاديمية | das wissenschaftliche Schreiben | het academisch schrijven | akademiskt skrivande
bibliography | n | bibliography | قائمة مراجع | das Literaturverzeichnis, Literaturverzeichnisse | de literatuurlijst | litteraturlistan
dissertation | n | dissertation | أطروحة | die Dissertation, Dissertationen | de dissertatie | avhandlingen
methodology | n | methodology | منهجية | die Methodik, Methodiken | de methodiek | metodiken
variable | n | variable | متغير | die Variable, Variablen | de variabele, variabelen | variabeln
assess_v | v | to assess | يقدر | einschätzen | beoordelen | bedöma
evaluate_v | v | to evaluate | يقيم | bewerten | evalueren | utvärdera
estimate_v | v | to estimate | يخمن | schätzen | schatten | uppskatta
determine_v | v | to determine | يحدد | bestimmen | bepalen | fastställa
distinguish_v | v | to distinguish | يميز | unterscheiden | onderscheiden | skilja
identify_v | v | to identify | يتعرف على | erkennen | identificeren | identifiera
interpret_v | v | to interpret | يفسر | deuten | interpreteren | tolka
obtain_v | v | to obtain | يحصل على | erlangen | verkrijgen | erhålla
perceive_v | v | to perceive | يدرك | wahrnehmen | waarnemen | uppfatta
require_v | v | to require | يستلزم | erfordern | vereisen | kräva
reveal_v | v | to reveal | يكشف | aufdecken | onthullen | avslöja
specify_v | v | to specify | يحدد بدقة | genau angeben | specificeren | precisera
verify_v | v | to verify | يتحقق | überprüfen | verifiëren | verifiera
imply_v | v | to imply | يستلزم معنى | andeuten | impliceren | antyda
attribute_v | v | to attribute | ينسب | zuschreiben | toeschrijven | tillskriva
respond_v | v | to respond | يستجيب | reagieren | reageren | svara
appropriate | adj | appropriate | مناسب | angemessen | passend | lämplig
adequate | adj | adequate | كافٍ | ausreichend | toereikend | tillräcklig
complex_adj | adj | complex | معقد | komplex | complex | komplex
distinct | adj | distinct | متميز | deutlich | duidelijk | tydlig
evident | adj | evident | بديهي | ersichtlich | blijkbaar | uppenbar
essential | adj | essential | أساسي | wesentlich | essentieel | väsentlig
frequent | adj | frequent | متكرر | häufig | frequent | frekvent
diverse | adj | diverse | متنوع | vielfältig | divers | varierad
minor | adj | minor | بسيط | geringfügig | gering | mindre
moderate | adj | moderate | معتدل | mäßig | gematigd | måttlig
mutual | adj | mutual | متبادل | gegenseitig | wederzijds | ömsesidig
potential_adj | adj | potential | محتمل | potenziell | potentieel | potentiell
precise | adj | precise | دقيق | präzise | precies | precis
typical | adj | typical | نمطي | typisch | typisch | typisk
vague | adj | vague | غامض | vage | vaag | vag
widespread | adj | widespread | منتشر | weit verbreitet | wijdverbreid | utbredd
search_engine | n | search engine | محرك بحث | die Suchmaschine, Suchmaschinen | de zoekmachine, zoekmachines | sökmotorn
automation | n | automation | أتمتة | die Automatisierung | de automatisering | automatiseringen
digitalisation | n | digitalisation | رقمنة | die Digitalisierung | de digitalisering | digitaliseringen
online_banking | n | online banking | بنك أونلاين | das Onlinebanking | het internetbankieren | nätbanken
fraud | n | fraud | نصب | der Betrug | de fraude | bedrägeriet
digital_skills | n | digital skills | مهارات رقمية | die Medienkompetenz | de digitale vaardigheid | digital kompetens
efficiency | n | efficiency | كفاءة | die Effizienz | de efficiëntie | effektiviteten
server | n | server | سيرفر | der Server, Server | de server, servers | servern
database | n | database | قاعدة بيانات | die Datenbank, Datenbanken | de database, databases | databasen
platform_digital | n | online platform | منصة إلكترونية | die Plattform, Plattformen | het platform, platforms | plattformen
automation_risk | n | job loss | فقدان وظائف | der Arbeitsplatzverlust, Arbeitsplatzverluste | het baanverlies | jobbförlusten
browser | n | browser | متصفح | der Browser, Browser | de browser, browsers | webbläsaren
copyright | n | copyright | حقوق نشر | das Urheberrecht | het auteursrecht | upphovsrätten
terms_conditions | n | terms and conditions | شروط الاستخدام | die Nutzungsbedingungen | de gebruiksvoorwaarden | användarvillkoren
""",
        "sentences": """
The concept is clear, but the definition is still vague. | المفهوم واضح، بس التعريف لسه غامض. | Das Konzept ist klar, aber die Definition ist noch vage. | Het concept is duidelijk, maar de definitie is nog vaag. | Konceptet är tydligt men definitionen är fortfarande vag.
The newly developed device is very fast. | الجهاز اللي اتطور جديد سريع جدًا. | Das neu entwickelte Gerät ist sehr schnell. | Het nieuw ontwikkelde apparaat is heel snel. | Den nyutvecklade apparaten är mycket snabb.
The growing amount of data is a problem. | كمية البيانات المتزايدة مشكلة. | Die wachsende Menge an Daten ist ein Problem. | De groeiende hoeveelheid gegevens is een probleem. | Den växande mängden data är ett problem.
The timetable for the second semester is online. | جدول الترم التاني أونلاين. | Der Stundenplan für das zweite Semester ist online. | Het rooster voor het tweede semester staat online. | Schemat för andra terminen finns online.
It is difficult to distinguish between the two definitions. | صعب تفرق بين التعريفين. | Es ist schwierig, zwischen den beiden Definitionen zu unterscheiden. | Het is moeilijk om onderscheid te maken tussen de twee definities. | Det är svårt att skilja mellan de två definitionerna.
The results reveal a clear trend. | النتايج بتكشف اتجاه واضح. | Die Ergebnisse zeigen einen klaren Trend. | De resultaten onthullen een duidelijke trend. | Resultaten visar en tydlig trend.
There is no evidence for this claim, so we cannot verify it. | مفيش دليل على الادعاء ده، فمش نقدر نتحققه. | Für diese Behauptung gibt es keine Belege, deshalb können wir sie nicht überprüfen. | Er is geen bewijs voor deze bewering, dus we kunnen die niet verifiëren. | Det finns inga bevis för påståendet, så vi kan inte verifiera det.
A precise answer requires a complex calculation. | الإجابة الدقيقة محتاجة حساب معقد. | Eine präzise Antwort erfordert eine komplexe Berechnung. | Een precies antwoord vereist een complexe berekening. | Ett exakt svar kräver en komplex beräkning.
Mutual respect is essential for a good discussion. | الاحترام المتبادل أساسي لمناقشة كويسة. | Gegenseitiger Respekt ist wesentlich für eine gute Diskussion. | Wederzijds respect is essentieel voor een goede discussie. | Ömsesidig respekt är väsentligt för en bra diskussion.
The data is stored on a server and backed up every night. | البيانات محفوظة على سيرفر وبتتعمل نسخة احتياطية كل ليلة. | Die Daten liegen auf einem Server und werden jede Nacht gesichert. | De gegevens staan op een server en worden elke nacht geback-upt. | Uppgifterna ligger på en server och säkerhetskopieras varje natt.
The app sends a notification when the update is ready. | التطبيق بيبعت إشعار لما التحديث يبقى جاهز. | Die App schickt eine Benachrichtigung, wenn die Aktualisierung fertig ist. | De app stuurt een melding wanneer de update klaar is. | Appen skickar en avisering när uppdateringen är klar.
The platform stores a copy of every message in its database. | المنصة بتحفظ نسخة من كل رسالة في قاعدة البيانات. | Die Plattform speichert eine Kopie jeder Nachricht in ihrer Datenbank. | Het platform bewaart een kopie van elk bericht in zijn database. | Plattformen sparar en kopia av varje meddelande i sin databas.
Digital skills are part of media literacy. | المهارات الرقمية جزء من الوعي الإعلامي. | Digitale Fähigkeiten gehören zur Medienkompetenz. | Digitale vaardigheid hoort bij mediageletterdheid. | Digital kompetens hör till mediekunnigheten.
The hacker changed the software, so the report on network security had to be rewritten. The source citation is still missing. | الهاكر غيّر البرنامج، فتقرير أمن الشبكة اتكتب من أول وجديد. والإشارة المرجعية لسه ناقصة. | Der Hacker veränderte die Software, deshalb musste der Bericht zur Netzsicherheit neu geschrieben werden. Die Quellenangabe fehlt noch. | De hacker veranderde de software, dus het rapport over netwerkveiligheid moest opnieuw. De bronvermelding ontbreekt nog. | Hackaren ändrade programvaran, så rapporten om nätsäkerheten måste skrivas om. Källhänvisningen saknas fortfarande.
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
        "key": "u13",
        "pos": 14, "write_en": "a sport or hobby you would recommend and why", "write_ar": "رياضة أو هواية تنصح بيها وليه",
        "words": """
championship | n | championship | بطولة | die Meisterschaft, Meisterschaften | het kampioenschap | mästerskapet
referee | n | referee | حكم | der Schiedsrichter, Schiedsrichter | de scheidsrechter, scheidsrechters | domaren
stadium | n | stadium | استاد | das Stadion, Stadien | het stadion, stadions | stadion, stadion
member | n | member | عضو | das Mitglied, Mitglieder | het lid, leden | medlemmen
volunteer_work | n | voluntary work | عمل تطوعي | die ehrenamtliche Arbeit | het vrijwilligerswerk | volontärarbetet
team | n | team | فريق | die Mannschaft, Mannschaften | het team, teams | ett lag, lag
match | n | match, game | ماتش | das Spiel, Spiele | de wedstrijd, wedstrijden | en match, matcher
win | v | to win | يكسب | gewinnen | winnen | vinna
lose | v | to lose | يخسر | verlieren | verliezen | förlora
training | n | training | تمرين | das Training | de training, trainingen | en träning
competition | n | competition | مسابقة | der Wettbewerb, Wettbewerbe | de competitie, competities | en tävling, tävlingar
hobby | n | hobby | هواية | das Hobby, Hobbys | de hobby, hobby's | en hobby, hobbyer
both_and | conj | both ... and | سواء ... أو، الاتنين | sowohl ... als auch | zowel ... als | både ... och
neither_nor | conj | neither ... nor | لا ... ولا | weder ... noch | noch ... noch | varken ... eller
either_or | conj | either ... or | يا ... يا | entweder ... oder | óf ... óf | antingen ... eller
fitness | n | fitness | لياقة | die Fitness | de conditie | konditionen
workout | n | workout | تمرين | das Workout, Workouts | de work-out, work-outs | träningspasset
membership | n | membership | عضوية | die Mitgliedschaft, Mitgliedschaften | het lidmaatschap, lidmaatschappen | medlemskapet
coach_n | n | coach | مدرب | der Trainer, Trainer | de trainer, trainers | tränaren
score_n | n | score | نتيجة الماتش | der Spielstand, Spielstände | de stand, standen | ställningen
goal_sport | n | goal | هدف في الملعب | das Tor, Tore | het doelpunt, doelpunten | målet
tournament | n | tournament | بطولة | das Turnier, Turniere | het toernooi, toernooien | turneringen
league | n | league | دوري | die Liga, Ligen | de competitie, competities | ligan
spectator | n | spectator | متفرج | der Zuschauer, Zuschauer | de toeschouwer, toeschouwers | åskådaren
injury_sport | n | injury | إصابة | die Verletzung, Verletzungen | de blessure, blessures | skadan
stretching | n | stretching | تمدد | das Stretching | de stretching | stretchingen
swimming | n | swimming | سباحة | das Schwimmen | het zwemmen | simningen
cycling_n | n | cycling | ركوب العجل | das Radfahren | het fietsen | cyklingen
hiking | n | hiking | مشي جبلي | das Wandern | het wandelen | vandringen
board_game | n | board game | لعبة طاولة | das Brettspiel, Brettspiele | het bordspel, bordspellen | brädspelet
concert_visit | n | concert visit | حضور حفلة | der Konzertbesuch, Konzertbesuche | het concertbezoek, concertbezoeken | konsertbesöket
ticket_booking | n | booking | حجز تذاكر | die Kartenreservierung, Kartenreservierungen | de kaartreservering, kaartreserveringen | biljettbokningen
to_train | v | to train | يتمرن | trainieren | trainen | träna
to_compete | v | to compete | ينافس | an Wettkämpfen teilnehmen | aan wedstrijden deelnemen | tävla
leisure_time | n | leisure time | وقت فراغ | die Freizeit | de vrije tijd | fritiden
""",
        "sentences": """
I like both football and tennis. | بحب الكورة والتنس الاتنين. | Ich mag sowohl Fußball als auch Tennis. | Ik hou zowel van voetbal als van tennis. | Jag gillar både fotboll och tennis.
Our team neither won nor lost. | فريقنا لا كسب ولا خسر. | Unsere Mannschaft hat weder gewonnen noch verloren. | Ons team heeft noch gewonnen noch verloren. | Vårt lag varken vann eller förlorade.
Either we train today or tomorrow. | يا نتمرن النهاردة يا بكرة. | Entweder trainieren wir heute oder morgen. | Óf we trainen vandaag, óf morgen. | Antingen tränar vi i dag eller i morgon.
We can assume that the figures are correct. | نقدر نفترض إن الأرقام صح. | Wir können annehmen, dass die Zahlen stimmen. | We kunnen aannemen dat de cijfers kloppen. | Vi kan anta att siffrorna stämmer.
Please specify the exact date in your proposal. | حدد التاريخ بالظبط في اقتراحك. | Bitte gib das genaue Datum in deinem Vorschlag an. | Geef de exacte datum in je voorstel. | Ange det exakta datumet i ditt förslag.
The referee ended the training session at the stadium before the championship. | الحكم أنهى التمرين في الاستاد قبل البطولة. | Der Schiedsrichter beendete das Training im Stadion vor der Meisterschaft. | De scheidsrechter beëindigde de training in het stadion voor het kampioenschap. | Domaren blåste av träningspasset på stadion före mästerskapet.
""",
        "grammar": {
            "de": G(("Two-part conjunctions", "أدوات الربط المزدوجة"),
                    ("sowohl ... als auch = both ... and; weder ... noch = neither ... nor; entweder ... oder = either ... or; nicht nur ... sondern auch = not only ... but also; zwar ... aber = admittedly ... but.\n\nentweder at the start can be followed directly by the verb: Entweder trainieren wir heute oder morgen.",
                     "sowohl ... als auch = الاتنين؛ weder ... noch = لا ... ولا؛ entweder ... oder = يا ... يا؛ nicht nur ... sondern auch = مش بس ... لكن كمان؛ zwar ... aber = صحيح ... بس.\n\nentweder في أول الجملة ممكن ييجي بعدها الفعل على طول: Entweder trainieren wir heute oder morgen."),
                    [("Ich mag sowohl Fußball ___ auch Tennis.", "als", "sowohl ... als auch"), ("Wir haben weder gewonnen ___ verloren.", "noch", "weder ... noch"),
                     ("___ heute oder morgen.", "Entweder", "entweder ... oder"), ("nicht nur schnell, ___ auch stark", "sondern", "nicht nur ... sondern auch")]),
            "nl": G(("Two-part conjunctions", "أدوات الربط المزدوجة"),
                    ("zowel ... als = both ... and; noch ... noch = neither ... nor; óf ... óf = either ... or (the accent separates it from of = or; it is not a stress mark); niet alleen ... maar ook = not only ... but also.\n\nNote: German weder ... noch vs. Dutch noch ... noch; German sowohl ... als auch vs. Dutch zowel ... als.",
                     "zowel ... als = الاتنين؛ noch ... noch = لا ... ولا؛ óf ... óf = يا ... يا (الشدة بيفرّقها عن of = أو، ومش علامة تشديد)؛ niet alleen ... maar ook = مش بس ... لكن كمان.\n\nخلي بالك: الألماني weder ... noch والهولندي noch ... noch؛ والألماني sowohl ... als auch والهولندي zowel ... als."),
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
        "key": "u14",
        "pos": 15, "write_en": "your plans for living or studying abroad", "write_ar": "خططك للعيشة أو الدراسة برة",
        "words": """
abroad_study | n | semester abroad | فصل دراسي بالخارج | das Auslandssemester | het buitenlandsemester | utbytesterminen
culture_shock | n | culture shock | صدمة ثقافية | der Kulturschock | de cultuurschok | kulturchocken
foreigner | n | foreigner | أجنبي | der Ausländer, Ausländer | de buitenlander, buitenlanders | en utlänning, utlänningar
culture | n | culture | ثقافة | die Kultur, Kulturen | de cultuur, culturen | en kultur, kulturer
language | n | language | لغة | die Sprache, Sprachen | de taal, talen | ett språk, språk
get_used | v | to get used to | يتعوّد | sich gewöhnen an | wennen aan | vänja sig vid
plan_v | v | to plan | يخطط | planen | plannen | planera
visa | n | visa | فيزا | das Visum, Visa | het visum, visa | ett visum, visum
probably | adv | probably | غالبًا، على الأرجح | wahrscheinlich | waarschijnlijk | förmodligen
adapt | v | to adapt | يتأقلم | sich anpassen | zich aanpassen | anpassa sig
multilingual | adj | multilingual | متعدد اللغات | mehrsprachig | meertalig | flerspråkig
emigration | n | emigration | هجرة | die Auswanderung, Auswanderungen | de emigratie, emigraties | emigrationen
expat | n | expat | مغترب | der Auswanderer, Auswanderer | de expat, expats | utlandssvensken
residence_n | n | residence | محل إقامة | der Wohnsitz, Wohnsitze | de woonplaats, woonplaatsen | bosättningen
naturalisation | n | naturalisation | تجنيس | die Einbürgerung, Einbürgerungen | de naturalisatie, naturalisaties | medborgarskapsprocessen
work_permit | n | work permit | تصريح عمل | die Arbeitserlaubnis, Arbeitserlaubnisse | de werkvergunning, werkvergunningen | arbetstillståndet
embassy | n | embassy | سفارة | die Botschaft, Botschaften | de ambassade, ambassades | ambassaden
consulate | n | consulate | قنصلية | das Konsulat, Konsulate | het consulaat, consulaten | konsulatet
language_course | n | language course | كورس لغة | der Sprachkurs, Sprachkurse | de taalcursus, taalcursussen | språkkursen
homesick | adj | homesick | مشتاق للبيت | heimwehkrank | met heimwee | hemlängtande
foreign_language | n | foreign language | لغة أجنبية | die Fremdsprache, Fremdsprachen | de vreemde taal, vreemde talen | främmande språk
to_settle | v | to settle down | يستقر | sich niederlassen | zich vestigen | slå sig ner
to_return_home | v | to return home | يرجع بلده | in die Heimat zurückkehren | naar huis terugkeren | återvända hem
exchange_rate | n | exchange rate | سعر الصرف | der Wechselkurs, Wechselkurse | de wisselkoers, wisselkoersen | växelkursen
paperwork | n | paperwork | أوراق رسمية | der Papierkram | het papierwerk | pappersarbetet
to_adapt_culture | v | to adjust | يتأقلم | sich einleben | wennen | vänja sig
""",
        "sentences": """
Next year I will move to Sweden. | السنة الجاية هعزّل السويد. | Nächstes Jahr werde ich nach Schweden ziehen. | Volgend jaar ga ik naar Zweden verhuizen. | Nästa år ska jag flytta till Sverige.
I will probably have homesickness. | غالبًا هيوحشني بلدي. | Ich werde wahrscheinlich Heimweh haben. | Ik zal waarschijnlijk heimwee hebben. | Jag kommer förmodligen att ha hemlängtan.
You get used to a new culture. | الواحد بيتعوّد على ثقافة جديدة. | Man gewöhnt sich an eine neue Kultur. | Je went aan een nieuwe cultuur. | Man vänjer sig vid en ny kultur.
Encryption protects your data when you pay online. | التشفير بيحمي بياناتك لما تدفع أونلاين. | Die Verschlüsselung schützt deine Daten, wenn du online bezahlst. | De versleuteling beschermt je gegevens als je online betaalt. | Krypteringen skyddar dina uppgifter när du betalar online.
Check the privacy settings in the settings menu. | بص على إعدادات الخصوصية في قائمة الإعدادات. | Prüfe die Privatsphäre in den Einstellungen. | Controleer de privacy in de instellingen. | Kontrollera integriteten i inställningarna.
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
        "key": "u15",
        "pos": 5, "write_en": "a formal email asking for information about a course", "write_ar": "إيميل رسمي تسأل فيه عن معلومات كورس",
        "words": """
agenda | n | agenda | جدول أعمال | die Tagesordnung, Tagesordnungen | de agenda, agenda's | dagordningen
minute_taking | n | minutes | محضر اجتماع | das Protokoll, Protokolle | de notulen | protokollet
although | conj | although | رغم إن | obwohl | hoewel | fast
nevertheless | adv | nevertheless | ومع ذلك | trotzdem | toch | ändå
true | adj | true | حقيقي، صح | wahr | waar | sann
avoid | v | to avoid | يتجنّب | vermeiden | vermijden | undvika
in_order_to | conj | in order to | عشان (هدف) | um ... zu | om ... te | för att
so_that | conj | so that | عشان (يحصل كذا) | damit | zodat | så att
after_conj | conj | after (doing) | بعد ما | nachdem | nadat | efter att
before_conj | conj | before (doing) | قبل ما | bevor | voordat | innan
because_of | prep | because of | بسبب | wegen | vanwege | på grund av
instead_of | prep | instead of | بدل | statt | in plaats van | i stället för
the_more | conj | the more ... the more | كل ما ... كل ما | je ... desto | hoe ... hoe | ju ... desto
staff_meeting | n | staff meeting | اجتماع عمل | die Teambesprechung, Teambesprechungen | de teamvergadering, teamvergaderingen | personalmötet
workplace_agreement | n | agreement | اتفاق | die Vereinbarung, Vereinbarungen | de overeenkomst, overeenkomsten | överenskommelsen
instruction_b1 | n | instruction | تعليمات | die Anweisung, Anweisungen | de instructie, instructies | instruktionen
brief_n | n | briefing | تعليمات مختصرة | die Einweisung, Einweisungen | de instructie, instructies | genomgången
settlement | n | settlement | تسوية | die Einigung, Einigungen | de schikking, schikkingen | förlikningen
delegation | n | delegation | تفويض | die Delegation, Delegationen | de delegatie | delegeringen
enquiry | n | enquiry | استفسار | die Anfrage, Anfragen | de navraag, navragen | förfrågan
confirmation | n | confirmation | تأكيد | die Bestätigung, Bestätigungen | de bevestiging, bevestigingen | bekräftelsen
polite_closing | n | closing formula | صيغة ختام | die Grußformel, Grußformeln | de slotformule | avslutningsfrasen
deadline_apply | n | application deadline | آخر موعد للتقديم | die Bewerbungsfrist | de aanmeldingstermijn | ansökningstiden
requirement_entry | n | entry requirement | شرط قبول | die Zulassungsvoraussetzung | de toelatingseis | behörighetskravet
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
cancellation | n | cancellation | إلغاء | die Stornierung, Stornierungen | de annulering, annuleringen | avbokningen
salutation | n | salutation | تحية الافتتاح | die Anrede, Anreden | de aanhef, aanheffen | hälsningsfrasen
subject_line | n | subject line | موضوع الرسالة | die Betreffzeile, Betreffzeilen | de onderwerpregel, onderwerpregels | ämnesraden
attachment_n | n | attachment | مرفق | der Anhang, Anhänge | de bijlage, bijlagen | bilagan
signature_n | n | signature | توقيع | die Unterschrift, Unterschriften | de handtekening, handtekeningen | underskriften
complaint_letter | n | letter of complaint | خطاب شكوى | der Beschwerdebrief, Beschwerdebriefe | de klachtenbrief, klachtenbrieven | klagobrevet
covering_letter | n | covering letter | خطاب مرافق | das Begleitschreiben, Begleitschreiben | de begeleidende brief | följebrevet
reference_number | n | reference number | رقم مرجعي | das Aktenzeichen, Aktenzeichen | het referentienummer, referentienummers | referensnumret
to_enclose | v | to enclose | يرفق | beifügen | bijvoegen | bifoga
formal_tone | adj | formal | رسمي | formell | formeel | formell
reply_deadline | n | reply deadline | آخر ميعاد للرد | die Antwortfrist, Antwortfristen | de reactietermijn, reactietermijnen | svarstiden
to_acknowledge | v | to acknowledge | يقر باستلام | bestätigen | bevestigen | bekräfta
""",
        "sentences": """
Please check the refund policy before you pay. | بص على سياسة الاسترداد قبل ما تدفع. | Bitte prüfe die Rückgaberegelung, bevor du bezahlst. | Controleer het terugbetalingsbeleid voordat je betaalt. | Kontrollera återbetalningsvillkoren innan du betalar.
The journalist says that the news is true. | الصحفي بيقول إن الخبر صح. | Der Journalist sagt, die Nachricht sei wahr. | De journalist zegt dat het nieuws waar is. | Journalisten säger att nyheten är sann.
Although it was late, I read the article. | رغم إن الوقت كان متأخر، قريت المقالة. | Obwohl es spät war, habe ich den Artikel gelesen. | Hoewel het laat was, heb ik het artikel gelezen. | Fast det var sent läste jag artikeln.
It was raining; nevertheless we went out. | كانت بتمطر؛ ومع ذلك خرجنا. | Es regnete; trotzdem sind wir hinausgegangen. | Het regende; toch zijn we naar buiten gegaan. | Det regnade; ändå gick vi ut.
Before the exhibition opened, many people were waiting. | قبل ما المعرض يفتح، ناس كتير كانوا مستنيين. | Bevor die Ausstellung öffnete, warteten viele Leute. | Voordat de tentoonstelling openging, wachtten veel mensen. | Innan utställningen öppnade väntade många människor.
What are you waiting for? – For the bus. | مستني إيه؟ – الأتوبيس. | Worauf wartest du? – Auf den Bus. | Waarop wacht je? – Op de bus. | Vad väntar du på? – På bussen.
My supervisor asked me to join the staff meeting. | المشرف طلب مني أحضر اجتماع العمل. | Mein Vorgesetzter bat mich, an der Teambesprechung teilzunehmen. | Mijn leidinggevende vroeg me om de teamvergadering bij te wonen. | Min chef bad mig delta i personalmötet.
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

THEME_OF = {'ability': 1,
 'abroad_study': 14,
 'absence_edu': 1,
 'academic_supervisor': 2,
 'academic_writing': 12,
 'accommodation': 9,
 'accommodation2': 9,
 'account': 4,
 'account_bank': 4,
 'adapt': 14,
 'adaptation_film': 8,
 'addiction': 7,
 'adequate': 12,
 'advanced_course': 1,
 'advertisement_media': 6,
 'aesthetic': 8,
 'afford': 4,
 'after_conj': 15,
 'agenda': 15,
 'agreement_partial': 8,
 'agriculture': 5,
 'air_quality': 5,
 'although': 15,
 'ambition': 1,
 'ambition_job': 2,
 'anaesthetic': 7,
 'anger': 11,
 'angry': 11,
 'anonymous': 8,
 'anthology': 8,
 'application': 2,
 'apply': 2,
 'appointment_hospital': 7,
 'apprentice': 2,
 'appropriate': 12,
 'argue_flat': 3,
 'arrive': 9,
 'art': 8,
 'art_critic': 8,
 'article': 6,
 'artist': 8,
 'assess_v': 12,
 'assessment': 1,
 'attach': 15,
 'attachment_n': 15,
 'attendance': 1,
 'attribute_v': 12,
 'automation': 12,
 'automation_risk': 12,
 'avoid': 15,
 'awareness': 10,
 'awareness_campaign': 10,
 'backpacker': 9,
 'balcony_use': 3,
 'bank_statement': 4,
 'bargain': 4,
 'be_afraid': 11,
 'because_of': 15,
 'before_conj': 15,
 'behaviour_change': 5,
 'bestseller': 8,
 'biased': 6,
 'bibliography': 12,
 'bicycle': 9,
 'bilingual': 1,
 'bin_day': 3,
 'biodiversity': 5,
 'biography': 8,
 'blackout': 5,
 'blog': 6,
 'board_game': 13,
 'boarding': 9,
 'booking_ref': 9,
 'booster': 7,
 'both_and': 13,
 'breakdown': 9,
 'breaking_news': 6,
 'brief_n': 15,
 'broadcast': 6,
 'browser': 12,
 'budget': 4,
 'budget_plan': 4,
 'burden': 10,
 'bureaucracy': 10,
 'burn_n': 7,
 'campaign': 10,
 'campus': 1,
 'cancel': 15,
 'cancellation': 15,
 'candidate': 2,
 'candidate_politics': 10,
 'car_sharing': 9,
 'carbon': 5,
 'carbon_offset': 5,
 'carbon_tax': 5,
 'carbon_tax_n': 5,
 'censorship': 6,
 'championship': 13,
 'chapter': 8,
 'charging_station': 9,
 'charity_donation': 4,
 'cheque': 4,
 'choir': 8,
 'chore': 3,
 'chronic': 7,
 'chronic_pain': 7,
 'circulation': 6,
 'citation': 12,
 'citizen': 10,
 'citizenship': 10,
 'city_tour': 9,
 'civic_duty': 10,
 'claim_media': 6,
 'classic_n': 8,
 'clean': 3,
 'clean_schedule': 3,
 'clickbait': 6,
 'climate': 5,
 'climax': 8,
 'closeness': 11,
 'co_tenant': 3,
 'coaching': 2,
 'coin': 4,
 'column': 6,
 'comment_section': 6,
 'community_centre': 10,
 'comparison_edu': 1,
 'competition': 13,
 'complain': 3,
 'complain_city': 3,
 'complaint_letter': 15,
 'complex_adj': 12,
 'compost': 5,
 'compost_bin': 5,
 'comprehension': 1,
 'concentrate': 1,
 'concert': 8,
 'concert_visit': 13,
 'confidence': 10,
 'confirm': 15,
 'confirmation': 15,
 'conflict': 3,
 'conflict_mediate': 3,
 'congestion': 9,
 'connection': 9,
 'consideration': 11,
 'contagious': 7,
 'contemporary': 8,
 'contract_type': 2,
 'controversy': 10,
 'copyright': 12,
 'correspondent': 6,
 'corruption': 10,
 'council': 10,
 'council_meeting': 10,
 'counterargument': 10,
 'course': 1,
 'course_details': 1,
 'cover_letter': 2,
 'coverage': 6,
 'covering_letter': 15,
 'craft_n': 8,
 'credit_card': 4,
 'critic': 8,
 'cultural_exchange': 4,
 'culture': 14,
 'culture_shock': 14,
 'curator': 8,
 'curiosity': 1,
 'curious': 1,
 'curriculum': 1,
 'cv': 2,
 'cycle_lane': 9,
 'cyclist': 9,
 'damage_report': 5,
 'dams': 5,
 'database': 12,
 'deadline_apply': 15,
 'dear_formal': 15,
 'debit_card': 4,
 'debt': 4,
 'decline_n': 10,
 'decrease_n': 10,
 'deficit': 10,
 'deforestation': 9,
 'delay': 9,
 'delay_v': 9,
 'delegation': 15,
 'demand_n': 10,
 'demonstration_b1': 10,
 'determine_v': 12,
 'develop': 12,
 'developed': 12,
 'device': 12,
 'diagnosis': 7,
 'digital': 12,
 'digital_footprint': 5,
 'digital_skills': 12,
 'digitalisation': 12,
 'diploma': 1,
 'discipline': 1,
 'discrimination': 10,
 'dissertation': 12,
 'distance_learning': 1,
 'distinct': 12,
 'distinguish_v': 12,
 'diverse': 12,
 'dizzy': 7,
 'domestic': 9,
 'dose': 7,
 'dream': 11,
 'dropout': 1,
 'duty_free': 9,
 'echo_chamber': 6,
 'editor': 6,
 'education': 1,
 'efficiency': 12,
 'efficiency_work': 2,
 'effort': 1,
 'either_or': 13,
 'election': 10,
 'electric_car': 9,
 'emergency': 7,
 'emergency_fund': 7,
 'emigration': 14,
 'emotional': 11,
 'empathy': 11,
 'empathy_n': 11,
 'employer': 2,
 'encounter': 8,
 'energy_mix': 5,
 'energy_saving': 5,
 'enquiry': 15,
 'enrolment': 1,
 'entitlement': 10,
 'environment': 5,
 'environmental_impact': 5,
 'epidemic': 7,
 'epilogue': 8,
 'equal': 10,
 'equipment': 2,
 'erosion': 5,
 'essay': 1,
 'essay_culture': 8,
 'essential': 12,
 'estimate_v': 12,
 'evaluate_v': 12,
 'eviction': 10,
 'evident': 12,
 'exam': 1,
 'exchange': 4,
 'exchange_currency': 4,
 'exchange_rate': 4,
 'exhausted': 7,
 'exhibition_visit': 8,
 'expat': 14,
 'expectation': 1,
 'expenditure': 10,
 'expense': 4,
 'expensive_b1': 4,
 'expensive_habit': 4,
 'experience': 2,
 'experience_job': 2,
 'explain': 1,
 'explore': 9,
 'extinction': 5,
 'extreme_weather': 5,
 'eye_witness': 6,
 'fact_check': 6,
 'factor': 10,
 'fake_news': 6,
 'famous': 8,
 'feedback': 1,
 'feedback_work': 2,
 'feeling': 11,
 'fertiliser': 5,
 'festival_b1': 8,
 'financial_plan': 4,
 'financial_problem': 4,
 'first_aid': 7,
 'flatmate': 3,
 'flexible_b1': 2,
 'fluency': 1,
 'footprint': 5,
 'foreign_language': 14,
 'foreigner': 14,
 'fossil_fuel': 5,
 'fracture': 7,
 'framing': 6,
 'fraud': 12,
 'freelance': 2,
 'frequent': 12,
 'friendship_n': 11,
 'front_page': 6,
 'full_time_job': 2,
 'funding': 10,
 'furniture_assembly': 3,
 'future': 1,
 'gallery': 8,
 'gallery_b1': 8,
 'genre': 8,
 'get_used': 14,
 'glossary': 4,
 'goal_sport': 13,
 'government': 10,
 'graduate': 1,
 'graduate_v': 1,
 'grammar_b1': 1,
 'grammar_rule': 1,
 'grant': 10,
 'grateful': 15,
 'green_area': 5,
 'greenhouse': 5,
 'groundwater': 5,
 'growing': 12,
 'guest_visit': 3,
 'guided_tour': 9,
 'habitat': 5,
 'hacker': 12,
 'happy': 11,
 'hardware': 12,
 'harvest_b1': 5,
 'headline_analysis': 6,
 'headline_writer': 6,
 'health_centre': 7,
 'health_insurance': 7,
 'heartbreak': 11,
 'heating_bill': 4,
 'hiking': 13,
 'hiking_trail': 9,
 'hobby': 13,
 'holiday_entitlement': 2,
 'home_office': 2,
 'homestay': 9,
 'hope_n': 11,
 'hospital': 7,
 'house_meeting': 3,
 'house_rule': 3,
 'household': 3,
 'housing_benefit': 10,
 'hydro_power': 5,
 'hygiene': 7,
 'identify_v': 12,
 'immunity': 7,
 'impact_n': 10,
 'imply_v': 12,
 'improve': 1,
 'improvement': 1,
 'in_order_to': 15,
 'incentive': 10,
 'increase_n': 10,
 'increase_v': 5,
 'inequality': 10,
 'infection': 7,
 'inflation': 10,
 'inform': 15,
 'infrastructure': 10,
 'injury_sport': 13,
 'insect': 5,
 'insight': 1,
 'instalment': 4,
 'instalment_plan': 4,
 'instead_of': 15,
 'instruction_b1': 15,
 'insulation': 5,
 'insurance_policy': 4,
 'insurance_travel': 9,
 'interest_rate': 4,
 'internet_contract': 12,
 'interpret_v': 12,
 'interpretation': 8,
 'interview': 2,
 'interview_media': 6,
 'invention': 12,
 'inventory': 3,
 'investment': 4,
 'irrigation': 5,
 'itinerary_plan': 9,
 'jealous': 11,
 'jealousy': 11,
 'jealousy_n': 11,
 'jet_lag': 9,
 'job_advert': 2,
 'job_rotation': 2,
 'key_handover': 3,
 'knowledge': 1,
 'knowledge_b1': 1,
 'landfill': 5,
 'lane': 9,
 'language': 14,
 'language_course': 14,
 'laundry_room': 3,
 'layover': 9,
 'lecture_hall': 1,
 'leisure_time': 13,
 'let': 3,
 'liability': 10,
 'literacy': 1,
 'literature': 8,
 'live_broadcast': 6,
 'local_produce': 5,
 'local_tax': 4,
 'loneliness': 11,
 'lose': 13,
 'loss': 4,
 'loyalty': 10,
 'main_character': 8,
 'main_role': 8,
 'manuscript': 8,
 'match': 13,
 'maternity_leave': 2,
 'mayor': 10,
 'measure_env': 10,
 'measurement': 10,
 'mediation': 10,
 'medical_certificate': 7,
 'medical_leave': 7,
 'medical_record': 7,
 'member': 13,
 'memorise': 1,
 'mentor': 2,
 'methodology': 12,
 'migration': 10,
 'minor': 12,
 'minority': 10,
 'minute_taking': 15,
 'misleading': 6,
 'miss': 9,
 'mobility': 9,
 'moderate': 12,
 'mortgage': 4,
 'motif': 8,
 'motivate': 1,
 'motivation': 1,
 'motorway': 9,
 'mountain_range': 9,
 'moving_box': 3,
 'multilingual': 14,
 'mutual': 12,
 'nature': 5,
 'nausea': 7,
 'negotiation_opinion': 10,
 'neighbourly': 3,
 'neighbourly_help': 3,
 'neither_nor': 13,
 'nevertheless': 15,
 'news': 6,
 'news_agency': 6,
 'newsletter': 6,
 'noise': 3,
 'noise_complaint': 3,
 'note_bank': 4,
 'note_n': 1,
 'numeracy': 1,
 'nurse': 7,
 'objectivity': 6,
 'obtain_v': 12,
 'off_season': 9,
 'ointment': 7,
 'online_banking': 12,
 'opinion': 10,
 'orchestra': 8,
 'original_adj': 8,
 'outcome': 10,
 'overdraft': 4,
 'overtime_pay': 2,
 'owe_money': 4,
 'pack_v': 9,
 'packaging': 5,
 'painting': 8,
 'panel_discussion': 6,
 'paragraph': 1,
 'paramedic': 7,
 'parody': 8,
 'part_time_job': 8,
 'partner_n': 8,
 'pass_exam': 1,
 'patience': 1,
 'patience_n': 11,
 'patient': 7,
 'pavement_wide': 9,
 'peak_season': 9,
 'pedestrian': 9,
 'pension_fund': 4,
 'perceive_v': 12,
 'performance': 8,
 'pesticide': 5,
 'pet_rule': 3,
 'petition': 10,
 'plagiarism': 1,
 'plan_v': 14,
 'planning': 1,
 'plastic_waste': 5,
 'platform_digital': 12,
 'plot_twist': 8,
 'poet': 8,
 'polite_closing': 15,
 'pollution': 5,
 'position': 2,
 'potential_adj': 12,
 'poverty': 10,
 'power_grid': 5,
 'precise': 12,
 'premiere': 8,
 'prescription': 7,
 'press_conference': 6,
 'press_freedom': 6,
 'press_release': 6,
 'price_increase': 4,
 'probably': 14,
 'profit': 4,
 'progress': 1,
 'promise_politics': 10,
 'promotion_path': 2,
 'protest': 10,
 'public_opinion': 10,
 'public_space': 10,
 'public_transport': 9,
 'public_transport_b1': 9,
 'publisher': 8,
 'qualification': 2,
 'qualification_level': 2,
 'quarantine': 7,
 'quiet_hours': 3,
 'quotation': 6,
 'rash': 7,
 'rating': 6,
 'receipt': 4,
 'receipt_keep': 4,
 'receipt_number': 4,
 'recession': 10,
 'recruitment': 2,
 'recycle': 5,
 'recycling_rate': 5,
 'redundancy': 2,
 'redundancy_pay': 2,
 'referee': 13,
 'reference_letter': 2,
 'referendum': 10,
 'referral': 7,
 'refugee_b1': 10,
 'refund_policy': 4,
 'refund_ticket': 9,
 'regards': 15,
 'registration': 15,
 'rehabilitation': 7,
 'rehabilitation_n': 7,
 'rehearsal': 8,
 'relief': 11,
 'renewable': 5,
 'renewable_energy': 5,
 'renovation': 5,
 'rent_control': 3,
 'rent_increase': 4,
 'rent_share': 4,
 'repair_request': 3,
 'reply_n': 15,
 'request': 15,
 'require_v': 12,
 'requirement': 2,
 'requirement_entry': 15,
 'research_paper': 12,
 'respect': 11,
 'respond_v': 12,
 'responsibility_share': 3,
 'responsible': 5,
 'retention': 2,
 'retirement': 2,
 'retraction': 6,
 'retrofit': 5,
 'reusable': 5,
 'reveal_v': 12,
 'revenue': 10,
 'review_culture': 8,
 'review_n': 2,
 'revision': 1,
 'room_size': 3,
 'roundabout': 9,
 'rubbish': 3,
 'rule': 3,
 'rumour': 6,
 'sad': 11,
 'safety_at_work': 2,
 'salary_negotiation': 2,
 'salary_payment': 4,
 'salary_slip': 4,
 'satire': 8,
 'save': 4,
 'save_money': 4,
 'saving_account': 4,
 'scenery': 9,
 'science': 12,
 'screenplay': 8,
 'sculpture': 8,
 'sculpture_b1': 8,
 'search_engine': 12,
 'season_ticket': 9,
 'security_online': 12,
 'selection': 1,
 'seminar': 1,
 'seniority': 2,
 'sequel': 8,
 'server': 12,
 'settlement': 15,
 'share': 3,
 'share_v': 3,
 'shared_cost': 3,
 'shared_kitchen': 3,
 'shift_work': 2,
 'shortlist': 2,
 'side_effect': 7,
 'signature_n': 15,
 'skill': 2,
 'smoking_rule': 3,
 'so_that': 15,
 'software': 12,
 'solar_panel': 5,
 'solar_park': 5,
 'solidarity': 10,
 'soundtrack': 8,
 'source_check': 6,
 'souvenir_shop': 9,
 'species': 5,
 'specify_v': 12,
 'speed_limit': 9,
 'spend': 4,
 'spend_money': 4,
 'sponsor': 6,
 'stability': 10,
 'stadium': 13,
 'staff_meeting': 15,
 'stage': 8,
 'standing_order': 4,
 'statistics': 6,
 'stereotype': 10,
 'stopover': 9,
 'strike_n': 2,
 'student_union': 1,
 'subject': 1,
 'subject_line': 15,
 'sublet': 3,
 'subscription_cost': 4,
 'subtitle': 8,
 'summarise': 6,
 'supervisor': 2,
 'supplement_n': 7,
 'surplus': 10,
 'survey': 6,
 'suspicion': 10,
 'swelling': 7,
 'sympathy': 10,
 'target_group': 6,
 'tax': 4,
 'team': 13,
 'temp_work': 2,
 'temperature_rise': 5,
 'tendency2': 10,
 'termination_notice': 3,
 'terms_conditions': 12,
 'textbook': 1,
 'the_more': 15,
 'theatre': 8,
 'therapy_session': 7,
 'think_of': 11,
 'threshold': 10,
 'ticket_machine': 9,
 'ticket_office': 9,
 'tidy': 3,
 'time_zone': 9,
 'to_acknowledge': 1,
 'to_adapt_culture': 14,
 'to_enclose': 13,
 'to_miss_someone': 9,
 'tolerance': 11,
 'tradition2': 8,
 'traffic': 9,
 'traffic_jam': 9,
 'training': 13,
 'training_on_job': 2,
 'transfer_desk': 9,
 'transfer_fee': 4,
 'transfer_money': 4,
 'translation': 1,
 'transparency': 10,
 'transparency_media': 6,
 'treatment': 7,
 'tree': 5,
 'true': 15,
 'trust': 11,
 'trust_v': 11,
 'tuition_fee': 1,
 'turnover': 2,
 'tutor': 1,
 'tutorial': 1,
 'typical': 12,
 'understand': 1,
 'unemployed': 2,
 'university': 1,
 'update_software': 12,
 'utility_invoice': 4,
 'vaccination': 7,
 'vaccine': 7,
 'vague': 12,
 'value_for_money': 4,
 'variable': 12,
 'verify_v': 12,
 'visa': 14,
 'visitor_rule': 3,
 'vocabulary': 1,
 'vocational': 1,
 'volunteer_cleanup': 3,
 'volunteer_work': 13,
 'vote': 10,
 'wage_gap': 2,
 'wait_for': 11,
 'waste_separation': 5,
 'waste_sorting': 5,
 'waste_v': 5,
 'water_shortage': 5,
 'wealth': 10,
 'weekly_newspaper': 6,
 'welfare': 10,
 'wellbeing': 7,
 'widespread': 12,
 'win': 13,
 'wind_farm': 5,
 'wind_turbine': 5,
 'withdraw': 4,
 'workload': 2,
 'workload_study': 2,
 'workplace': 2,
 'workplace_agreement': 15,
 'workshop_n': 2}
