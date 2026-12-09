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
        "key": "u01",
        "pos": 1, "write_en": "the career you want in ten years and how you will get there", "write_ar": "الشغل اللي نفسك فيه بعد عشر سنين وإزاي هتوصله",
        "words": """
career | n | career | مسار مهني | die Karriere, Karrieren | de loopbaan, loopbanen | en karriär, karriärer
management | n | management | إدارة | die Geschäftsführung | de directie, directies | en ledning, ledningar
promotion | n | promotion (at work) | ترقية | die Beförderung, Beförderungen | de promotie, promoties | en befordran, befordringar
responsibility_job | n | area of responsibility | مسؤولية | die Verantwortung | de verantwoordelijkheid, verantwoordelijkheden | ett ansvar
negotiate | v | to negotiate | يتفاوض | verhandeln | onderhandelen | förhandla
decision | n | decision | قرار | die Entscheidung, Entscheidungen | de beslissing, beslissingen | ett beslut, beslut
development | n | development | تطوير | die Entwicklung, Entwicklungen | de ontwikkeling, ontwikkelingen | en utveckling, utvecklingar
achieve | v | to achieve | يحقق | erreichen | bereiken | uppnå
staff | n | staff, workforce | الموظفين | die Belegschaft, Belegschaften | het personeel | personal 
self_employed | adj | self-employed | شغال لحسابه | selbstständig | zelfstandig | egenföretagare
leadership | n | leadership | قيادة | die Führungskompetenz, Führungskompetenzen | de leiderschapsvaardigheid, leiderschapsvaardigheden | ledarskapskompetens, ledarskapskompetenser
teamwork | n | teamwork | شغل جماعي | die Teamarbeit | het teamwork | lagarbete
deadline_n | n | deadline | ميعاد نهائي | die Frist, Fristen | de deadline, deadlines | tidsfristen, tidsfrister
workload | n | workload | حجم الشغل | die Arbeitsbelastung, Arbeitsbelastungen | de werkdruk | arbetsbelastning, arbetsbelastningar
overtime | n | overtime | ساعات إضافية | die Überstunde, Überstunden | het overwerk | övertid, övertider
colleague | n | colleague | زميل شغل | der Kollege, Kollegen | de collega, collega's | kollegan, kollegor
employer | n | employer | صاحب العمل | der Arbeitgeber, Arbeitgeber | de werkgever, werkgevers | arbetsgivaren, arbetsgivare
employee | n | employee | موظف | der Arbeitnehmer, Arbeitnehmer | de werknemer, werknemers | arbetstagaren, arbetstagare
qualification | n | qualification | مؤهل | die Qualifikation, Qualifikationen | de kwalificatie, kwalificaties | kvalifikationen, kvalifikationer
skill | n | skill | مهارة | die Fertigkeit, Fertigkeiten | de vaardigheid, vaardigheden | färdigheten, färdigheter
internship | n | internship | تدريب عملي | das Praktikum, Praktika | de stage, stages | praktiken, praktiker
mentor | n | mentor | مرشد مهني | der Mentor, Mentoren | de mentor, mentoren | mentorn, mentorer
feedback_n | n | feedback | ملاحظات على الشغل | die Rückmeldung, Rückmeldungen | de feedback | återkopplingen, återkopplingar
appraisal | n | performance review | تقييم أداء | das Mitarbeitergespräch, Mitarbeitergespräche | het functioneringsgesprek, functioneringsgesprekken | medarbetarsamtalet, medarbetarsamtal
target_n | n | target | هدف رقمي | das Ziel, Ziele | de doelstelling, doelstellingen | målet, mål
objective | n | objective | غرض | das Vorhaben, Vorhaben | de doelstelling, doelstellingen | målsättningen, målsättningar
delegate | v | to delegate | يفوّض | delegieren | delegeren | delegera
supervise | v | to supervise | يشرف على | beaufsichtigen | toezicht houden op | övervaka
subordinate_n | n | subordinate | مرؤوس | der Untergebene, Untergebenen | de ondergeschikte, ondergeschikten | underställd, underställda
department | n | department | قسم | die Abteilung, Abteilungen | de afdeling, afdelingen | avdelningen, avdelningar
hierarchy | n | hierarchy | تسلسل إداري | die Hierarchie, Hierarchien | de hiërarchie, hiërarchieën | hierarkin, hierarkier
recruit | v | to recruit | يوظّف | einstellen | werven | rekrytera
resign | v | to resign | يستقيل | kündigen | ontslag nemen | säga upp sig
retire | v | to retire | يتقاعد | in Rente gehen | met pensioen gaan | gå i pension
contract_job | n | employment contract | عقد شغل | der Arbeitsvertrag, Arbeitsverträge | het arbeidscontract, arbeidscontracten | anställningsavtalet, anställningsavtal
wage | n | wage | أجر يومي | der Lohn, Löhne | het loon, lonen | lönen, löner
bonus | n | bonus | مكافأة | der Bonus, Boni | de bonus, bonussen | bonusen, bonusar
pension_job | n | company pension | معاش | die Betriebsrente, Betriebsrenten | het bedrijfspensioen, bedrijfspensioenen | tjänstepensionen, tjänstepensioner
probation | n | probation period | فترة تجربة | die Probezeit, Probezeiten | de proeftijd, proeftijden | provanställningen, provanställningar
vacancy | n | vacancy | وظيفة خالية | die offene Stelle, offene Stellen | de vacature, vacatures | ledig tjänst, lediga tjänster
candidate | n | candidate | متقدم للوظيفة | der Bewerber, Bewerber | de kandidaat, kandidaten | kandidaten, kandidater
cv | n | CV | سيرة ذاتية | der Lebenslauf, Lebensläufe | het cv, cv's | cv:t, cv:n
cover_letter | n | cover letter | خطاب تقديم | das Anschreiben, Anschreiben | de sollicitatiebrief, sollicitatiebrieven | personliga brevet, personliga brev
flexible_hours | n | flexible hours | مواعيد مرنة | die Gleitzeit | de flexibele werktijden | flextiden
remote_work | n | remote work | شغل من البيت | das Homeoffice | het thuiswerken | distansarbete
commute | v | to commute | يتنقل للشغل | pendeln | forenzen | pendla
productive | adj | productive | منتج | produktiv | productief | produktiv
efficient | adj | efficient | فعّال | effizient | efficiënt | effektiv
ambitious | adj | ambitious | طموح | ehrgeizig | ambitieus | ambitiös
autonomous | adj | autonomous | مستقل في شغله | eigenverantwortlich | zelfstandig | självständig
motivate | v | to motivate | يحفّز | motivieren | motiveren | motivera
reward | v | to reward | يكافئ | belohnen | belonen | belöna
dismiss | v | to dismiss | يفصل من الشغل | entlassen | ontslaan | avskeda
application_job | n | job application | طلب وظيفة | die Bewerbung, Bewerbungen | de sollicitatie, sollicitaties | ansökan, ansökningar
shift_n | n | shift | وردية | die Schicht, Schichten | de dienst, diensten | skiftet, skiften
workplace | n | workplace | مكان الشغل | der Arbeitsplatz, Arbeitsplätze | de werkplek, werkplekken | arbetsplatsen, arbetsplatser
supervisor | n | supervisor | مشرف | der Vorgesetzte, Vorgesetzten | de leidinggevende, leidinggevenden | arbetsledaren, arbetsledare
training_course | n | training course | دورة تدريبية | die Schulung, Schulungen | de training, trainingen | utbildningen, utbildningar
workshop_n | n | workshop | ورشة عمل | der Workshop, Workshops | de workshop, workshops | workshopen, workshops
certificate | n | certificate | شهادة | das Zertifikat, Zertifikate | het certificaat, certificaten | certifikatet, certifikat
reference_letter | n | reference | توصية | das Empfehlungsschreiben, Empfehlungsschreiben | de aanbevelingsbrief, aanbevelingsbrieven | rekommendationsbrevet, rekommendationsbrev
expenses | n | expenses | مصاريف | die Auslagen | de onkosten | utläggen
timesheet | n | timesheet | كشف ساعات العمل | der Stundenzettel, Stundenzettel | de urenlijst, urenlijsten | tidrapporten, tidrapporter
safety_at_work | n | workplace safety | سلامة في الشغل | die Arbeitssicherheit | de veiligheid op het werk | arbetsmiljön
meeting_agenda | n | agenda | جدول أعمال | die Tagesordnung, Tagesordnungen | de agenda, agenda's | dagordningen, dagordningar
minutes_meeting | n | minutes | محضر اجتماع | das Protokoll, Protokolle | de notulen | protokollet, protokoll
task_deadline | n | task | مهمة | die Aufgabe, Aufgaben | de taak, taken | uppgiften, uppgifter
team_leader | n | team leader | قائد فريق | der Teamleiter, Teamleiter | de teamleider, teamleiders | teamledaren, teamledare
job_rotation | n | job rotation | تبادل مهام | die Jobrotation | de functieroulatie | arbetsrotationen
salary | n | salary | راتب | das Gehalt, Gehälter | het salaris, salarissen | en lön, löner
pay_rise | n | pay rise | زيادة في الراتب | die Gehaltserhöhung, Gehaltserhöhungen | de loonsverhoging, loonsverhogingen | löneökningen, löneökningar
application_form | n | application form | استمارة تقديم | das Bewerbungsformular, Bewerbungsformulare | het sollicitatieformulier, sollicitatieformulieren | ansökningsformuläret, ansökningsformulär
workplace_conflict | n | conflict at work | خلاف في الشغل | der Konflikt am Arbeitsplatz | het conflict op het werk | konflikten på jobbet
career_change | n | career change | تغيير مسار مهني | der Berufswechsel, Berufswechsel | de carrièreswitch, carrièreswitches | karriärbytet, karriärbyten
job_advert | n | job advert | إعلان وظيفة | die Stellenanzeige, Stellenanzeigen | de vacaturetekst, vacatureteksten | platsannonsen, platsannonser
salary_band | n | salary band | فئة راتب | die Gehaltsstufe, Gehaltsstufen | de salarisschaal, salarisschalen | löneintervallet, löneintervall
annual_leave | n | annual leave | إجازة سنوية | der Jahresurlaub | de vakantiedagen | semesterledigheten
parental_leave | n | parental leave | إجازة أبوة | die Elternzeit | het ouderschapsverlof | föräldraledigheten
resignation | n | resignation | استقالة | die Kündigung, Kündigungen | de opzegging, opzeggingen | uppsägningen, uppsägningar
staff_meeting | n | staff meeting | اجتماع موظفين | die Teambesprechung, Teambesprechungen | de teambijeenkomst, teambijeenkomsten | personalmötet, personalmöten
overtime_pay | n | overtime pay | أجر إضافي | die Überstundenvergütung | de overwerkvergoeding, overwerkvergoedingen | övertidsersättningen
work_ethic | n | work ethic | انضباط في الشغل | die Arbeitsmoral | de arbeidsmoraal | arbetsmoralen
payslip | n | payslip | قسيمة راتب | die Gehaltsabrechnung, Gehaltsabrechnungen | de loonstrook, loonstroken | lönespecifikationen, lönespecifikationer
desk_job | n | desk | مكتب | der Schreibtisch, Schreibtische | het bureau, bureaus | skrivbordet, skrivbord
secondment | n | secondment | انتقال مؤقت لمنصب | die Abordnung, Abordnungen | de detachering, detacheringen | en utlåning, utlåningar
recruitment_fee | n | recruitment fee | عمولة توظيف | die Vermittlungsgebühr, Vermittlungsgebühren | de wervingskosten | en rekryteringsavgift, rekryteringsavgifter
payroll | n | payroll | كشف الرواتب | die Lohnbuchhaltung | de loonadministratie | en löneadministration
pension_scheme | n | pension scheme | نظام معاش | die betriebliche Altersvorsorge | de pensioenregeling, pensioenregelingen | en tjänstepension, tjänstepensioner
sabbatical | n | sabbatical | إجازة تفرغ | das Sabbatjahr, Sabbatjahre | het sabbatical, sabbatsicals | en sabbatsår, sabbatsår
mentoring | n | mentoring | إرشاد مهني | die Mentorenschaft | de mentoring | en mentorskap
stakeholder | n | stakeholder | صاحب مصلحة | der Stakeholder, Stakeholder | de belanghebbende, belanghebbenden | en intressent, intressenter
benchmark | n | benchmark | معيار مقارنة | der Vergleichswert, Vergleichswerte | de benchmark, benchmarks | en jämförelsetal, jämförelsetal
dividend | n | dividend | أرباح الأسهم | die Dividende, Dividenden | het dividend, dividenden | en utdelning, utdelningar
tax_evasion | n | tax evasion | تهرب ضريبي | die Steuerhinterziehung | de belastingontduiking | en skatteflykt
conflict_interest | n | conflict of interest | تضارب مصالح | der Interessenkonflikt, Interessenkonflikte | de belangenverstrengeling | en intressekonflikt, intressekonflikter
code_conduct | n | code of conduct | مدونة سلوك | der Verhaltenskodex, Verhaltenskodizes | de gedragscode, gedragscodes | en uppförandekod, uppförandekoder
due_diligence | n | due diligence | فحص نافي للجهالة | die Sorgfaltspflicht | de zorgvuldigheidsplicht | en aktsamhetsplikt
insolvency | n | insolvency | إعسار | die Insolvenz, Insolvenzen | de insolventie, insolventies | en insolvens
subsidiary | n | subsidiary | شركة تابعة | die Tochtergesellschaft, Tochtergesellschaften | de dochteronderneming, dochterondernemingen | en dotterbolag, dotterbolag
quota | n | quota | حصة محددة | die Quote, Quoten | het quotum, quota | en kvot, kvoter
embargo | n | embargo | حظر تجاري | das Embargo, Embargos | het embargo, embargo's | en embargo, embargoer
collective_agreement | n | collective agreement | اتفاقية عمل جماعية | der Tarifvertrag, Tarifverträge | de cao, cao's | en kollektivavtal, kollektivavtal
workplace_injury | n | workplace injury | إصابة عمل | der Arbeitsunfall, Arbeitsunfälle | het arbeidsongeval, arbeidsongevallen | en arbetsolycka, arbetsolyckor
whistleblowing | n | whistleblowing | الإبلاغ عن المخالفات | das Whistleblowing | de klokkenluiderspraktijk | en visselblåsning
anticorruption | n | anti-corruption | مكافحة الفساد | die Korruptionsbekämpfung | de corruptiebestrijding | en korruptionsbekämpning
stakeholder_dialogue | n | stakeholder dialogue | حوار مع أصحاب المصلحة | der Dialog mit Interessengruppen | de dialoog met belanghebbenden | en dialog med intressenter
job_description | n | job description | وصف وظيفي | die Stellenbeschreibung, Stellenbeschreibungen | de functiebeschrijving, functiebeschrijvingen | en arbetsbeskrivning, arbetsbeskrivningar
""",
        "sentences": """
The decision about my promotion comes next week. | القرار بتاع ترقيتي هيطلع الأسبوع الجاي. | Die Entscheidung über meine Beförderung kommt nächste Woche. | De beslissing over mijn promotie komt volgende week. | Beslutet om min befordran kommer nästa vecka.
The development of the staff is important to us. | تطوير الموظفين مهم بالنسبة لنا. | Die Entwicklung der Belegschaft ist uns wichtig. | De ontwikkeling van het personeel is belangrijk voor ons. | Personalens utveckling är viktig för oss.
She wants to achieve a lot in her career. | هي عايزة تحقق حاجات كتير في مسارها المهني. | Sie möchte in ihrer Karriere viel erreichen. | Ze wil veel bereiken in haar loopbaan. | Hon vill uppnå mycket i sin karriär.
The deadline for the application is Friday. | آخر ميعاد للتقديم يوم الجمعة. | Die Frist für die Bewerbung ist am Freitag. | De deadline voor de sollicitatie is vrijdag. | Tidsfristen för ansökan är på fredag.
My workload has grown since the promotion. | حجم شغلي زاد بعد الترقية. | Meine Arbeitsbelastung ist seit der Beförderung gestiegen. | Mijn werkdruk is gegroeid sinds de promotie. | Min arbetsbelastning har ökat sedan befordran.
She wants to negotiate flexible hours. | هي عايزة تتفاوض على مواعيد مرنة. | Sie möchte flexible Arbeitszeiten verhandeln. | Ze wil flexibele werktijden onderhandelen. | Hon vill förhandla om flextid.
The employer pays overtime and a bonus. | صاحب العمل بيدفع ساعات إضافية ومكافأة. | Der Arbeitgeber zahlt Überstunden und einen Bonus. | De werkgever betaalt overwerk en een bonus. | Arbetsgivaren betalar övertid och bonus.
He resigned before the probation period ended. | استقال قبل ما فترة التجربة تخلص. | Er kündigte, bevor die Probezeit endete. | Hij nam ontslag voordat de proeftijd afliep. | Han sade upp sig innan provanställningen tog slut.
He is responsible for the whole project. | هو مسؤول عن المشروع كله. | Er trägt die Verantwortung für das ganze Projekt. | Hij draagt de verantwoordelijkheid voor het hele project. | Han bär ansvaret för hela projektet.
She is doing an internship at a bank. | هي بتعمل تدريب عملي في بنك. | Sie macht ein Praktikum bei einer Bank. | Ze loopt stage bij een bank. | Hon gör praktik på en bank.
A good manager can delegate tasks. | مدير شاطر يعرف يفوّض المهام. | Ein guter Chef kann Aufgaben delegieren. | Een goede baas kan taken delegeren. | En bra chef kan delegera uppgifter.
The hierarchy in this company is flat. | التسلسل الإداري في الشركة دي مسطح. | Die Hierarchie in dieser Firma ist flach. | De hiërarchie in dit bedrijf is plat. | Hierarkin i det här företaget är platt.
We have flexible hours and can start later. | عندنا مواعيد مرنة ونقدر نبدأ متأخر. | Wir haben Gleitzeit und können später anfangen. | We hebben flexibele werktijden en kunnen later beginnen. | Vi har flextid och kan börja senare.
During the internship she carries responsibility for a small project and can delegate tasks. | في التدريب العملي هي مسؤولة عن مشروع صغير وتقدر تفوّض مهام. | Im Praktikum trägt sie die Verantwortung für ein kleines Projekt und kann Aufgaben delegieren. | Tijdens haar stage draagt ze de verantwoordelijkheid voor een klein project en kan ze taken delegeren. | Under praktiken bär hon ansvaret för ett litet projekt och kan delegera uppgifter.
In a flat hierarchy the supervisor does not need to check every subordinate. | في تسلسل إداري مسطح المشرف مش محتاج يراقب كل مرؤوس. | In einer flachen Hierarchie muss der Vorgesetzte nicht jeden Untergebenen beaufsichtigen. | In een platte hiërarchie hoeft de leidinggevende niet elke ondergeschikte te controleren. | I en platt hierarki behöver arbetsledaren inte övervaka varje underställd.
The employment contract mentions flexible hours and a company pension. | عقد الشغل فيه مواعيد مرنة ومعاش شركة. | Der Arbeitsvertrag nennt Gleitzeit und eine Betriebsrente. | Het arbeidscontract vermeldt flexibele werktijden en een bedrijfspensioen. | Anställningsavtalet nämner flextid och tjänstepension.
After the probation period the application and the CV go into the file. | بعد فترة التجربة الطلب والسيرة الذاتية بيتحطوا في الملف. | Nach der Probezeit kommen die Bewerbung und der Lebenslauf in die Akte. | Na de proeftijd gaan de sollicitatie en het cv in het dossier. | Efter provanställningen läggs ansökan och cv:t i akten.
The cover letter explains the plan and shows that she works independently. | خطاب التقديم بيشرح الخطة وبيوضح إنها بتشتغل باستقلالية. | Das Anschreiben erklärt das Vorhaben und zeigt, dass sie selbstständig arbeitet. | De sollicitatiebrief legt het voornemen uit en toont dat ze zelfstandig werkt. | Det personliga brevet förklarar planen och visar att hon arbetar självständigt.
""",
        "text": {
            "slug": "a_year_without_a_plan",
            "title": {"de": "Ein Jahr ohne Plan", "nl": "Een jaar zonder plan", "sv": "Ett år utan plan"},
            "body": {
                "de": "Mit neunundzwanzig kündigte Sara ihren Job in der Werbeagentur. Sie hatte keinen Plan, nur eine Zahl auf dem Konto, die für elf Monate reichte. Am Anfang war die Freiheit ein Geschenk: kein Wecker, kein Chef, keine E-Mail um zehn Uhr abends. Nach drei Monaten wurde die Stille unangenehm. Sie vermisste die Kollegen mehr als die Aufgaben. Also bewarb sie sich bei einer kleinen Firma, die Solaranlagen baut, und nahm weniger Gehalt für mehr Verantwortung. Heute sagt sie: Der Mut war nicht die Kündigung, sondern die Bewerbung danach.",
                "nl": "Op haar negenentwintigste zei Sara haar baan bij het reclamebureau op. Ze had geen plan, alleen een bedrag op haar rekening dat elf maanden meeging. In het begin was de vrijheid een geschenk: geen wekker, geen baas, geen e-mail om tien uur 's avonds. Na drie maanden werd de stilte onaangenaam. Ze miste de collega's meer dan de taken. Dus solliciteerde ze bij een klein bedrijf dat zonnepanelen bouwt, en nam minder salaris voor meer verantwoordelijkheid. Vandaag zegt ze: de moed was niet het ontslag, maar de sollicitatie daarna.",
                "sv": "När Sara var tjugonio sade hon upp sig från jobbet på reklambyrån. Hon hade ingen plan, bara en summa på kontot som räckte i elva månader. I början var friheten en gåva: ingen väckarklocka, ingen chef, inget mejl klockan tio på kvällen. Efter tre månader blev tystnaden obehaglig. Hon saknade kollegorna mer än arbetsuppgifterna. Så sökte hon jobb på ett litet företag som bygger solpaneler och tog lägre lön för mer ansvar. I dag säger hon: modet var inte uppsägningen, utan ansökan efteråt.",
            },
            "en": "At twenty-nine Sara quit her job at the advertising agency. She had no plan, only an amount in her account that would last eleven months. At first the freedom felt like a gift: no alarm clock, no boss, no email at ten at night. After three months the silence became unpleasant. She missed her colleagues more than the tasks. So she applied to a small company that builds solar panels, and took a lower salary for more responsibility. Today she says: the courage was not the resignation, but the application afterwards.",
            "ar": "سارة استقالت من شغلها في وكالة الدعاية وهي عندها ٢٩ سنة. مكانش عندها خطة، بس مبلغ في الحساب يكفي ١١ شهر. في الأول الحرية كانت هدية: مفيش منبه، مفيش مدير، مفيش إيميل الساعة عشرة بالليل. بعد تلات شهور السكوت بقى مش مريح. وحشتلها زمايلها أكتر من الشغل نفسه. فقدمت في شركة صغيرة بتبني ألواح شمسية، وخدت راتب أقل مقابل مسؤولية أكبر. النهارده بتقول: الشجاعة مكانتش الاستقالة، الشجاعة كانت التقديم اللي بعدها.",
            "glossary": ["resignation", "internship", "salary_band", "responsibility_job"],
            "questions": {
                "de": [("Warum kündigte Sara?", ["Sie hatte einen neuen Job", "Sie hatte einen Plan für ein Jahr", "Sie hatte Geld für elf Monate"], 2),
                       ("Was fehlte ihr nach drei Monaten?", ["Das Gehalt", "Die Kollegen", "Der Wecker"], 1),
                       ("Was bedeutet ihre Aussage am Ende?", ["Die Kündigung war der mutige Teil", "Die neue Bewerbung war der mutige Teil", "Der neue Job zahlt mehr"], 1)],
                "nl": [("Waarom zei Sara haar baan op?", ["Ze had een nieuwe baan", "Ze had een plan voor een jaar", "Ze had geld voor elf maanden"], 2),
                       ("Wat miste ze na drie maanden?", ["Het salaris", "De collega's", "De wekker"], 1),
                       ("Wat bedoelt ze met haar laatste zin?", ["Het ontslag was het dappere deel", "De nieuwe sollicitatie was het dappere deel", "De nieuwe baan betaalt meer"], 1)],
                "sv": [("Varför sade Sara upp sig?", ["Hon hade ett nytt jobb", "Hon hade en plan för ett år", "Hon hade pengar för elva månader"], 2),
                       ("Vad saknade hon efter tre månader?", ["Lönen", "Kollegan", "Väckarklockan"], 1),
                       ("Vad menar hon med sin sista mening?", ["Uppsägningen var det modiga", "Den nya ansökan var det modiga", "Det nya jobbet betalar mer"], 1)],
            },
        },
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
 "text": ("Formal Swedish likes nouns. Common endings: -ning / -ing (utveckla → utvecklingen, befordra → befordran), -else (hända → händelse, uppleva → upplevelse), -het (ansvarig → ansvarighet), and the bare stem (besluta → beslut).\n\nNouns in -ing/-ning, -het and -else are en words; the bare stem is often ett: ett beslut.\n\nCompare: Vi bestämmer i morgon → Beslutet kommer i morgon.",
          "السويدي الرسمي بيحب الأسماء. النهايات المشهورة: ‎-ning / ‎-ing (utveckla ← utvecklingen، befordra ← befordran)، ‎-else (uppleva ← upplevelse)، ‎-het (ansvarig ← ansvarighet)، والجذر لوحده (besluta ← beslut).\n\nالأسماء بـ ‎-ing و‎-het و‎-else كلمات en، والجذر لوحده غالبًا ett: ett beslut.\n\nقارن: Vi bestämmer i morgon ← Beslutet kommer i morgon (القرار جاي بكرة)."),
 "exercises": [("utveckla → en ___", "utveckling", "utveckla"), ("besluta → ett ___", "beslut", "besluta"),
               ("Hon vill ___ mycket i sin karriär. (achieve)", "uppnå", "uppnå"), ("Personalens ___ är viktig. (utveckla)", "utveckling", "utveckla")]},
        },
    },
    {
        "key": "u02",
        "pos": 3, "write_en": "how globalisation changes the products you buy", "write_ar": "إزاي العولمة بتغيّر المنتجات اللي بتشتريها",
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
globalisation | n | globalisation | عولمة | die Globalisierung | de globalisering | globaliseringen
supply_chain | n | supply chain | سلسلة توريد | die Lieferkette, Lieferketten | de toeleveringsketen, toeleveringsketens | leveranskedjan, leveranskedjor
tariff | n | tariff | تعريفة جمركية | der Zoll, Zölle | het tarief, tarieven | tullen, tullar
investment | n | investment | استثمار | die Investition, Investitionen | de investering, investeringen | investeringen, investeringar
profit | n | profit | ربح | der Gewinn, Gewinne | de winst | vinsten, vinster
loss_fin | n | loss | خسارة | der Verlust, Verluste | het verlies, verliezen | förlusten, förluster
turnover | n | turnover | حجم المبيعات | der Umsatz, Umsätze | de omzet | omsättningen, omsättningar
shareholder | n | shareholder | مساهم | der Aktionär, Aktionäre | de aandeelhouder, aandeelhouders | aktieägaren, aktieägare
merger | n | merger | اندماج شركات | die Fusion, Fusionen | de fusie, fusies | fusionen, fusioner
bankrupt | adj | bankrupt | مفلس | zahlungsunfähig | failliet | konkursmässig
subsidy | n | subsidy | دعم حكومي | die Subvention, Subventionen | de subsidie, subsidies | subventionen, subventioner
tax | n | tax | ضريبة | die Steuer, Steuern | de belasting, belastingen | skatten, skatter
inflation_rate | n | inflation rate | معدل التضخم | die Inflationsrate, Inflationsraten | de inflatie, inflaties | inflationstakten, inflationstakter
currency | n | currency | عملة | die Währung, Währungen | de munteenheid, munteenheden | valutan, valutor
exchange_rate | n | exchange rate | سعر الصرف | der Wechselkurs, Wechselkurse | de wisselkoers, wisselkoersen | växelkursen, växelkurser
labour_market | n | labour market | سوق العمل | der Arbeitsmarkt, Arbeitsmärkte | de arbeidsmarkt, arbeidsmarkten | arbetsmarknaden, arbetsmarknader
outsourcing | n | outsourcing | نقل الشغل لبره | die Auslagerung, Auslagerungen | de uitbesteding, uitbestedingen | utkontraktering, utkontrakteringar
brand | n | brand | علامة تجارية | die Marke, Marken | het merk, merken | varumärket, varumärken
advertise | v | to advertise | يعمل دعاية | werben | adverteren | annonsera
purchase | v | to purchase | يشتري | erwerben | aanschaffen | införskaffa
wholesale | adj | wholesale | بالجملة | im Großhandel | groothandel | grossist
retail | n | retail | بيع بالقطاعي | der Einzelhandel | de detailhandel | detaljhandeln
productivity | n | productivity | إنتاجية | die Produktivität | de productiviteit | produktiviteten
competitiveness | n | competitiveness | قدرة على المنافسة | die Wettbewerbsfähigkeit | het concurrentievermogen | konkurrenskraften
monopoly | n | monopoly | احتكار | das Monopol, Monopole | het monopolie, monopolies | monopolet, monopol
sanction | n | sanction | عقوبة اقتصادية | die Sanktion, Sanktionen | de sanctie, sancties | sanktionen, sanktioner
trade_deal | n | trade agreement | اتفاقية تجارية | das Handelsabkommen, Handelsabkommen | de handelsovereenkomst, handelsovereenkomsten | handelsavtalet, handelsavtal
deficit_budget | n | deficit | عجز في الميزانية | das Defizit, Defizite | het tekort, tekorten | underskottet, underskott
surplus_budget | n | surplus | فائض | der Überschuss, Überschüsse | het overschot, overschotten | överskottet, överskott
debt | n | debt | دين | die Schuld, Schulden | de schuld, schulden | skulden, skulder
loan | n | loan | قرض | das Darlehen, Darlehen | de lening, leningen | lånet, lån
interest_rate | n | interest rate | فايدة | der Zinssatz, Zinssätze | de rente, rentes | räntan, räntor
insolvent | adj | insolvent | مايقدرش يسدد | überschuldet | insolvent | insolvent
stake | n | stake | حصة في شركة | die Beteiligung, Beteiligungen | het belang, belangen | andelen, andelar
entrepreneur | n | entrepreneur | رجل أعمال | der Unternehmer, Unternehmer | de ondernemer, ondernemers | entreprenören, entreprenörer
startup | n | startup | شركة ناشئة | das Start-up, Start-ups | de startup, startups | startupföretaget, startupföretag
prosperity | n | prosperity | رخاء | der Wohlstand | de welvaart | välståndet
poverty_line | n | poverty line | خط الفقر | die Armutsgrenze, Armutsgrenzen | de armoedegrens, armoedegrenzen | fattigdomsgränsen, fattigdomsgränser
income | n | income | دخل | das Einkommen, Einkommen | het inkomen, inkomens | inkomsten, inkomster
wealth_gap | n | wealth gap | فجوة الثروة | die Vermögensschere | de welvaartskloof | förmögenhetsklyftan
efficiency_gain | n | efficiency gain | مكسب في الكفاءة | der Effizienzgewinn, Effizienzgewinne | de efficiëntiewinst, efficiëntiewinsten | effektivitetsvinsten, effektivitetsvinster
consumer_rights | n | consumer rights | حقوق المستهلك | die Verbraucherrechte | de consumentenrechten | konsumenträtten
trade_fair | n | trade fair | معرض تجاري | die Messe, Messen | de beurs, beurzen | mässan, mässor
invoice_payment | n | payment terms | شروط الدفع | die Zahlungsbedingungen | de betalingsvoorwaarden | betalningsvillkoren
stock_market | n | stock market | سوق الأسهم | die Börse, Börsen | de beurs, beurzen | börsen, börserna
share_price | n | share price | سعر السهم | der Aktienkurs, Aktienkurse | de aandelenkoers, aandelenkoersen | aktiekursen, aktiekurser
branch_office | n | branch | فرع | die Filiale, Filialen | de vestiging, vestigingen | filialen, filialer
headquarters | n | headquarters | مقر رئيسي | der Hauptsitz, Hauptsitze | het hoofdkantoor, hoofdkantoren | huvudkontoret, huvudkontor
small_business | n | small business | شركة صغيرة | der Kleinbetrieb, Kleinbetriebe | het kleinbedrijf, kleinbedrijven | småföretaget, småföretag
franchise | n | franchise | امتياز تجاري | das Franchise, Franchises | de franchise, franchises | franchisekedjan, franchisekedjor
raw_material | n | raw material | مادة خام | der Rohstoff, Rohstoffe | de grondstof, grondstoffen | råvaran, råvaror
customs_duty | n | customs duty | رسوم جمركية | die Zollgebühr, Zollgebühren | de douanerechten | tullavgiften, tullavgifter
shipping_cost | n | shipping cost | مصاريف شحن | die Versandkosten | de verzendkosten | fraktkostnaden, fraktkostnader
warehouse | n | warehouse | مخزن | das Lager, Lager | het magazijn, magazijnen | lagret, lager
delivery_time | n | delivery time | مدة التوصيل | die Lieferzeit, Lieferzeiten | de levertijd, levertijden | leveranstiden, leveranstider
demand_n | n | demand | طلب على منتج | die Nachfrage | de vraag | efterfrågan
competitor | n | competitor | منافس | der Konkurrent, Konkurrenten | de concurrent, concurrenten | konkurrenten, konkurrenter
market_share | n | market share | حصة سوقية | der Marktanteil, Marktanteile | het marktaandeel, marktaandelen | marknadsandelen, marknadsandelar
price_wage | n | price war | حرب أسعار | der Preiskampf, Preiskämpfe | de prijzenoorlog, prijzenoorlogen | priskriget, priskrig
discount_n | n | discount | خصم | der Rabatt, Rabatte | de korting, kortingen | rabatten, rabatter
loyalty_programme | n | loyalty programme | برنامج ولاء | das Kundenprogramm, Kundenprogramme | het loyaliteitsprogramma, loyaliteitsprogramma's | lojalitetsprogrammet, lojalitetsprogram
ethical_trade | n | fair trade | تجارة عادلة | der faire Handel | de eerlijke handel | rättvis handel
balance_sheet | n | balance sheet | ميزانية | die Bilanz, Bilanzen | de balans, balansen | balansräkningen, balansräkningar
cash_flow | n | cash flow | تدفق نقدي | der Cashflow | de cashflow | kassaflödet, kassaflöden
break_even | n | break-even point | نقطة التعادل | die Gewinnschwelle, Gewinnschwellen | het break-evenpunt, break-evenpunten | nollpunkten, nollpunkter
market_research | n | market research | بحث سوقي | die Marktforschung | het marktonderzoek | marknadsundersökningen, marknadsundersökningar
target_group | n | target group | جمهور مستهدف | die Zielgruppe, Zielgruppen | de doelgroep, doelgroepen | målgruppen, målgrupper
price_tag | n | price tag | بطاقة سعر | das Preisschild, Preisschilder | het prijskaartje, prijskaartjes | prislappen, prislappar
budget_plan | n | budget | ميزانية | das Budget, Budgets | het budget, budgetten | budgeten, budgetar
debt_ceiling | n | debt ceiling | سقف الدين | die Schuldenbremse | het schuldenplafond | skuldtaket, skuldtak
voucher | n | voucher | قسيمة شراء | der Gutschein, Gutscheine | de waardebon, waardebonnen | presentkortet, presentkort
receipt_shop | n | shop receipt | إيصال شراء | der Kassenbon, Kassenbons | de kassabon, kassabonnen | kassakvittot, kassakvitton
""",
        "sentences": """
The rising prices worry the consumers. | الأسعار اللي بتزيد مقلقة المستهلكين. | Die steigenden Preise beunruhigen die Verbraucher. | De stijgende prijzen maken de consumenten ongerust. | De stigande priserna oroar konsumenterna.
The economy grew after the crisis. | الاقتصاد نما بعد الأزمة. | Die Wirtschaft ist nach der Krise gewachsen. | De economie is na de crisis gegroeid. | Ekonomin växte efter krisen.
Germany exports many cars. | ألمانيا بتصدّر عربيات كتير. | Deutschland exportiert viele Autos. | Duitsland exporteert veel auto's. | Tyskland exporterar många bilar.
The supply chain broke down during the crisis. | سلسلة التوريد اتقطعت وقت الأزمة. | Die Lieferkette brach während der Krise zusammen. | De toeleveringsketen viel stil tijdens de crisis. | Leveranskedjan bröt samman under krisen.
Inflation lowered the value of the currency. | التضخم قلّل قيمة العملة. | Die Inflation senkte den Wert der Währung. | De inflatie verlaagde de waarde van de munteenheid. | Inflationen sänkte valutan.
The company made a profit for the first time. | الشركة عملت ربح لأول مرة. | Die Firma machte zum ersten Mal Gewinn. | Het bedrijf maakte voor het eerst winst. | Företaget gjorde vinst för första gången.
They invested in the labour market and in training. | استثمروا في سوق العمل والتدريب. | Sie investierten in den Arbeitsmarkt und in Schulungen. | Ze investeerden in de arbeidsmarkt en in training. | De investerade i arbetsmarknaden och i utbildning.
Small shops cannot compete with the big chains. | المحلات الصغيرة مش قادرة تنافس السلاسل الكبيرة. | Kleine Läden können mit den großen Ketten nicht konkurrieren. | Kleine winkels kunnen niet concurreren met de grote ketens. | Små butiker kan inte konkurrera med de stora kedjorna.
The merger of the two banks was announced yesterday. | اندماج البنكين اتعلن امبارح. | Die Fusion der beiden Banken wurde gestern bekannt. | De fusie van de twee banken werd gisteren bekend. | Fusionen av de två bankerna blev känd i går.
The company advertises the new product on television. | الشركة بتعمل دعاية للمنتج الجديد في التليفزيون. | Die Firma wirbt im Fernsehen für das neue Produkt. | Het bedrijf adverteert op televisie voor het nieuwe product. | Företaget annonserar i tv för den nya produkten.
The merger failed because one bank was insolvent. | الاندماج فشل لأن بنك منهم كان مش قادر يسدد. | Die Fusion scheiterte, weil eine der Banken zahlungsunfähig war. | De fusie mislukte omdat een van de banken insolvent was. | Fusionen misslyckades eftersom en av bankerna var insolvent.
Outsourcing cut costs, but the brand lost trust. | نقل الشغل لبره قلل التكاليف، بس العلامة التجارية خسرت الثقة. | Die Auslagerung senkte die Kosten, aber die Marke verlor Vertrauen. | De uitbesteding verlaagde de kosten, maar het merk verloor vertrouwen. | Utkontrakteringen sänkte kostnaderna men varumärket förlorade förtroende.
They export machines and import raw materials. | بيصدّروا ماكينات وبيستوردوا مواد خام. | Sie exportieren Maschinen und importieren Rohstoffe. | Ze exporteren machines en importeren grondstoffen. | De exporterar maskiner och importerar råvaror.
Competition and rising prices changed the whole trade. | المنافسة والأسعار اللي بتزيد غيرت التجارة كلها. | Die Konkurrenz und steigende Preise veränderten den ganzen Handel. | De concurrentie en stijgende prijzen veranderden de hele handel. | Konkurrensen och stigande priser förändrade hela handeln.
Turnover grew, and every shareholder got a share. | حجم المبيعات كبر، وكل مساهم خد نصيبه. | Der Umsatz wuchs, und jeder Aktionär bekam seinen Anteil. | De omzet groeide en elke aandeelhouder kreeg zijn deel. | Omsättningen växte och varje aktieägare fick sin del.
""",
        "text": {
            "slug": "what_is_in_a_tshirt",
            "title": {"de": "Was steckt in einem T-Shirt?", "nl": "Wat zit er in een T-shirt?", "sv": "Vad finns i en t-shirt?"},
            "body": {
                "de": "Ein T-Shirt für zwölf Euro hat eine lange Lieferkette. Die Baumwolle wächst in Indien, der Stoff wird in der Türkei gewebt, genäht wird in Bangladesch. Jede Station senkt den Preis und erhöht den Druck auf die Menschen, die dort arbeiten. Der Zoll und die Subventionen entscheiden mit: Wo ein Staat seine Landwirtschaft stützt, bleibt Baumwolle teuer. Der Umsatz der Marken wächst trotzdem, weil wir billig kaufen wollen. Wer den Preis ändern will, muss zuerst die Lieferkette verstehen.",
                "nl": "Een T-shirt van twaalf euro heeft een lange toeleveringsketen. Het katoen groeit in India, de stof wordt in Turkije geweven, genaaid wordt in Bangladesh. Elke stap verlaagt de prijs en verhoogt de druk op de mensen die daar werken. Het tarief en de subsidies beslissen mee: waar een staat zijn landbouw steunt, blijft katoen duur. De omzet van de merken groeit toch, omdat we goedkoop willen kopen. Wie de prijs wil veranderen, moet eerst de toeleveringsketen begrijpen.",
                "sv": "En t-shirt för tolv euro har en lång leveranskedja. Bomullen odlas i Indien, tyget vävs i Turkiet, det sys i Bangladesh. Varje steg sänker priset och ökar pressen på människorna som arbetar där. Tullen och subventionerna är med och avgör: där en stat stöder sitt jordbruk blir bomullen dyr. Varumärkenas omsättning växer ändå, eftersom vi vill köpa billigt. Den som vill ändra priset måste först förstå leveranskedjan.",
            },
            "en": "A twelve-euro T-shirt has a long supply chain. The cotton grows in India, the fabric is woven in Turkey, and it is sewn in Bangladesh. Every stage lowers the price and raises the pressure on the people who work there. Tariffs and subsidies decide too: where a state supports its farming, cotton stays expensive. The brands' turnover grows anyway, because we want to buy cheaply. Anyone who wants to change the price has to understand the supply chain first.",
            "ar": "تيشيرت بـ١٢ يورو وراه سلسلة توريد طويلة. القطن بيزرع في الهند، والقماش بيتنسج في تركيا، والخياطة في بنجلاديش. كل مرحلة بتقلل السعر وبتزود الضغط على الناس اللي بتشتغل هناك. التعريفة الجمركية والدعم الحكومي بيدخلوا في القرار: البلد اللي بيدعم زراعته القطن فيها بيفضل غالي. حجم مبيعات الماركات بيكبر برضه، لأننا عايزين نشتري رخيص. اللي عايز يغيّر السعر لازم يفهم سلسلة التوريد الأول.",
            "glossary": ["supply_chain", "turnover", "merger", "brand"],
            "questions": {
                "de": [("Wo wird der Stoff gewebt?", ["In Indien", "In der Türkei", "In Bangladesch"], 1),
                       ("Was hält den Baumwollpreis hoch?", ["Der Zoll", "Die Subventionen für die Landwirtschaft", "Der Umsatz"], 1),
                       ("Warum wächst der Umsatz der Marken?", ["Weil die Preise steigen", "Weil die Kunden billig kaufen wollen", "Weil es weniger Zoll gibt"], 1)],
                "nl": [("Waar wordt de stof geweven?", ["In India", "In Turkije", "In Bangladesh"], 1),
                       ("Wat houdt de katoenprijs hoog?", ["Het tarief", "De subsidies voor de landbouw", "De omzet"], 1),
                       ("Waarom groeit de omzet van de merken?", ["Omdat de prijzen stijgen", "Omdat klanten goedkoop willen kopen", "Omdat er minder tarief is"], 1)],
                "sv": [("Var vävs tyget?", ["I Indien", "I Turkiet", "I Bangladesh"], 1),
                       ("Vad håller bomullspriset högt?", ["Tullen", "Subventionerna för jordbruket", "Omsättningen"], 1),
                       ("Varför växer varumärkenas omsättning?", ["Eftersom priserna stiger", "Eftersom kunderna vill köpa billigt", "Eftersom tullen är lägre"], 1)],
            },
        },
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
        "key": "u03",
        "pos": 4, "write_en": "a scientific discovery that changed everyday life", "write_ar": "اكتشاف علمي غيّر الحياة اليومية",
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
evidence | n | evidence | دليل | der Beleg, Belege | het bewijs | beviset, bevis
sample_size | n | sample size | حجم العينة | die Stichprobengröße, Stichprobengrößen | de steekproefomvang, steekproefomvangen | urvalsstorleken, urvalsstorlekar
variable | n | variable | متغير | die Variable, Variablen | de variabele, variabelen | variabeln, variabler
correlation | n | correlation | ارتباط | die Korrelation, Korrelationen | de correlatie, correlaties | korrelationen, korrelationer
causation | n | causation | علاقة سبب ونتيجة | die Kausalität | de causaliteit | kausaliteten
peer_review | n | peer review | مراجعة علمية | die Begutachtung durch Fachkollegen | de peerreview | peer review-granskningen
publication | n | publication | نشر بحث | die Veröffentlichung, Veröffentlichungen | de publicatie, publicaties | publikationen, publikationer
citation | n | citation | إشارة مرجعية | die Quellenangabe, Quellenangaben | de bronvermelding, bronvermeldingen | källhänvisningen, källhänvisningar
methodology | n | methodology | منهجية | die Methodik, Methodiken | de methodologie, methodologieën | metodiken, metodiker
verify | v | to verify | يتحقق | überprüfen | verifiëren | verifiera
replicate | v | to replicate | يعيد التجربة | wiederholen | repliceren | replikera
statistically | adv | statistically | إحصائياً | statistisch | statistisch | statistiskt
significance | n | significance | دلالة إحصائية | die Signifikanz | de significantie | signifikansen
error_margin | n | margin of error | هامش خطأ | der Fehlerbereich, Fehlerbereiche | de foutmarge, foutmarges | felmarginalen, felmarginaler
observation | n | observation | ملاحظة | die Beobachtung, Beobachtungen | de waarneming, waarnemingen | observationen, observationer
measurement | n | measurement | قياس | die Messung, Messungen | de meting, metingen | mätningen, mätningar
microscope | n | microscope | ميكروسكوب | das Mikroskop, Mikroskope | de microscoop, microscopen | mikroskopet, mikroskop
molecule | n | molecule | جزيء | das Molekül, Moleküle | het molecuul, moleculen | molekylen, molekyler
gene | n | gene | جين | das Gen, Gene | het gen, genen | genen, gener
protein | n | protein | بروتين | das Protein, Proteine | het eiwit, eiwitten | proteinet, proteiner
vaccine | n | vaccine | تطعيم | der Impfstoff, Impfstoffe | het vaccin, vaccins | vaccinet, vacciner
immune | adj | immune | مناعي | immun | immuun | immun
virus | n | virus | فيروس | das Virus, Viren | het virus, virussen | viruset, virus
bacteria | n | bacteria | بكتيريا | die Bakterie, Bakterien | de bacterie, bacteriën | bakterien, bakterier
diagnosis | n | diagnosis | تشخيص | die Diagnose, Diagnosen | de diagnose, diagnoses | diagnosen, diagnoser
treatment | n | treatment | علاج | die Behandlung, Behandlungen | de behandeling, behandelingen | behandlingen, behandlingar
side_effect | n | side effect | أثر جانبي | die Nebenwirkung, Nebenwirkungen | de bijwerking, bijwerkingen | biverkningen, biverkningar
clinical_trial | n | clinical trial | تجربة إكلينيكية | die klinische Studie, klinische Studien | de klinische proef, klinische proeven | kliniska prövningen, kliniska prövningar
patent | n | patent | براءة اختراع | das Patent, Patente | het patent, patenten | patentet, patent
innovation | n | innovation | ابتكار | die Innovation, Innovationen | de innovatie, innovaties | innovationen, innovationer
breakthrough | n | breakthrough | اكتشاف كبير | der Durchbruch, Durchbrüche | de doorbraak, doorbraken | genombrottet, genombrott
prototype | n | prototype | نموذج أولي | der Prototyp, Prototypen | het prototype, prototypes | prototypen, prototyper
engineer | n | engineer | مهندس | der Ingenieur, Ingenieure | de ingenieur, ingenieurs | ingenjören, ingenjörer
technical | adj | technical | تقني | technisch | technisch | teknisk
funding_research | n | research funding | تمويل بحث | die Forschungsförderung | de onderzoeksfinanciering | forskningsfinansieringen
ethics | n | ethics | أخلاقيات | die Ethik | de ethiek | etiken
uncertainty | n | uncertainty | عدم يقين | die Unsicherheit, Unsicherheiten | de onzekerheid, onzekerheden | osäkerheten, osäkerheter
conclusion_research | n | conclusion | استنتاج | die Schlussfolgerung, Schlussfolgerungen | de conclusie, conclusies | slutsatsen, slutsatser
data_set | n | data set | مجموعة بيانات | der Datensatz, Datensätze | de dataset, datasets | datamängden, datamängder
trend_data | n | trend | اتجاه في البيانات | der Trend, Trends | de trend, trends | trenden, trender
test_tube | n | test tube | أنبوبة اختبار | das Reagenzglas, Reagenzgläser | de reageerbuis, reageerbuizen | provröret, provrör
laboratory_assistant | n | lab assistant | مساعد مختبر | der Laborassistent, Laborassistenten | de laborant, laboranten | laboranten, laboranter
formula | n | formula | صيغة | die Formel, Formeln | de formule, formules | formeln, formler
unit_of_measure | n | unit of measurement | وحدة قياس | die Maßeinheit, Maßeinheiten | de maateenheid, maateenheden | måttenheten, måttenheter
accuracy | n | accuracy | دقة | die Genauigkeit | de nauwkeurigheid | noggrannheten
random | adj | random | عشوائي | zufällig | willekeurig | slumpmässig
control_group | n | control group | مجموعة ضابطة | die Kontrollgruppe, Kontrollgruppen | de controlegroep, controlegroepen | kontrollgruppen, kontrollgrupper
blind_study | n | blind study | دراسة معمّاة | die Blindstudie, Blindstudien | de blinde studie, blinde studies | blindstudien, blindstudier
funding_body | n | funding body | جهة تمويل | der Geldgeber, Geldgeber | de financier, financiers | finansiären, finansiärer
journal_paper | n | journal article | مقال في دورية | der Fachartikel, Fachartikel | het vakartikel, vakartikelen | fackartikeln, fackartiklar
data_collection | n | data collection | جمع بيانات | die Datenerhebung, Datenerhebungen | de gegevensverzameling | datainsamlingen
statistics | n | statistics | إحصاء | die Statistik, Statistiken | de statistiek, statistieken | statistiken, statistik
graph_n | n | graph | رسم بياني | das Diagramm, Diagramme | de grafiek, grafieken | diagrammet, diagram
temperature_rise | n | rise in temperature | ارتفاع الحرارة | der Temperaturanstieg | de temperatuurstijging, temperatuurstijgingen | temperaturökningen, temperaturökningar
soil_sample | n | soil sample | عينة تربة | die Bodenprobe, Bodenproben | het bodemmonster, bodemmonsters | jordprovet, jordprov
species | n | species | نوع بيولوجي | die Art, Arten | de soort, soorten | arten, arter
evolution | n | evolution | تطور | die Evolution | de evolutie | evolutionen
cell_bio | n | cell | خلية | die Zelle, Zellen | de cel, cellen | cellen, celler
nervous_system | n | nervous system | جهاز عصبي | das Nervensystem, Nervensysteme | het zenuwstelsel, zenuwstelsels | nervsystemet, nervsystem
research_grant | n | research grant | منحة بحثية | das Forschungsstipendium, Forschungsstipendien | de onderzoeksbeurs, onderzoeksbeurzen | forskningsanslaget, forskningsanslag
friction | n | friction | احتكاك | die Reibung | de wrijving | friktionen
gravity | n | gravity | جاذبية | die Schwerkraft | de zwaartekracht | gravitationen
radiation | n | radiation | إشعاع | die Strahlung | de straling | strålningen
circuit | n | circuit | دائرة كهربائية | der Stromkreis, Stromkreise | het circuit, circuits | kretsen, kretsar
sensor | n | sensor | حساس | der Sensor, Sensoren | de sensor, sensoren | sensorn, sensorer
laser | n | laser | ليزر | der Laser, Laser | de laser, lasers | lasern, lasrar
vacuum | n | vacuum | فراغ | das Vakuum, Vakua | het vacuüm, vacuums | vakuumet, vakuum
measuring_cylinder | n | measuring cylinder | أسطوانة قياس | der Messzylinder, Messzylinder | de maatcilinder, maatcilinders | mätcylindern, mätcylindrar
""",
        "sentences": """
The result can easily be measured. | النتيجة ممكن تتقاس بسهولة. | Das Ergebnis lässt sich leicht messen. | Het resultaat is makkelijk te meten. | Resultatet går lätt att mäta.
The theory has not been proven yet. | النظرية لسه ما اتثبتتش. | Die Theorie ist noch nicht bewiesen. | De theorie is nog niet bewezen. | Teorin har ännu inte bevisats.
The researcher works in a laboratory. | الباحث بيشتغل في معمل. | Der Forscher arbeitet in einem Labor. | De onderzoeker werkt in een laboratorium. | Forskaren arbetar i ett laboratorium.
The researchers checked the sample size before the test. | الباحثين راجعوا حجم العينة قبل التجربة. | Die Forscher prüften die Stichprobengröße vor dem Test. | De onderzoekers controleerden de steekproefomvang voor de test. | Forskarna kontrollerade urvalsstorleken före testet.
The data show a correlation, not a causation. | البيانات بتوضح ارتباط مش علاقة سبب ونتيجة. | Die Daten zeigen eine Korrelation, keine Kausalität. | De gegevens tonen een correlatie, geen causaliteit. | Data visar en korrelation, inte en kausalitet.
The result was published after peer review. | النتيجة اتنشرت بعد المراجعة العلمية. | Das Ergebnis wurde nach der Begutachtung veröffentlicht. | Het resultaat werd na de peerreview gepubliceerd. | Resultatet publicerades efter peer review-granskning.
The vaccine had one serious side effect. | التطعيم كان له أثر جانبي خطير واحد. | Der Impfstoff hatte eine ernste Nebenwirkung. | Het vaccin had één ernstige bijwerking. | Vaccinet hade en allvarlig biverkning.
They replicated the experiment twice. | كرروا التجربة مرتين. | Sie wiederholten das Experiment zweimal. | Ze herhaalden het experiment twee keer. | De upprepade experimentet två gånger.
In the lab they study the cells under the microscope. | في المعمل بيدرسوا الخلايا تحت الميكروسكوب. | Im Labor untersuchen sie die Zellen unter dem Mikroskop. | In het lab onderzoeken ze de cellen onder de microscoop. | I laboratoriet undersöker de cellerna i mikroskopet.
Under the microscope they found a molecule that carries the gene. | تحت الميكروسكوب لقوا جزيء شايل الجين. | Unter dem Mikroskop fanden sie ein Molekül, das das Gen trägt. | Onder de microscoop vonden ze een molecuul dat het gen draagt. | Under mikroskopet hittade de en molekyl som bär genen.
The evidence has to prove the claim. It also has to stay explainable to someone who was not there. | الدليل لازم يثبت الادعاء. وكمان لازم يفضل مفهوم لواحد ماكانش موجود. | Der Beleg muss die Behauptung beweisen. Er muss außerdem für jemanden erklärbar bleiben, der nicht dabei war. | Het bewijs moet de bewering bewijzen. Het moet ook verklaarbaar blijven voor iemand die er niet bij was. | Beviset måste bevisa påståendet. Det måste också förbli förklarligt för någon som inte var där.
Peer review delayed the publication by three months. | المراجعة العلمية أجّلت النشر تلات شهور. | Die Begutachtung durch Fachkollegen verzögerte die Veröffentlichung um drei Monate. | De peerreview stelde de publicatie drie maanden uit. | Peer review-granskningen försenade publikationen tre månader.
Statistically the significance is small, and the margin of error is wide. | إحصائياً الدلالة صغيرة، وهامش الخطأ واسع. | Statistisch ist die Signifikanz klein, und die Fehlermarge ist breit. | Statistisch is de significantie klein en de foutmarge breed. | Statistiskt är signifikansen liten och felmarginalen bred.
Careful observation led to the discovery. | الملاحظة الدقيقة وصلت للاكتشاف. | Die genaue Beobachtung führte zu der Entdeckung. | De nauwkeurige waarneming leidde tot de ontdekking. | Den noggranna observationen ledde till upptäckten.
The correlation does not prove causation, but the clinical trial and the patent point to a real innovation. | الارتباط مش بيثبت السببية، بس التجربة الإكلينيكية وبراءة الاختراع بيشاوروا على ابتكار حقيقي. | Die Korrelation beweist keine Kausalität, aber die klinische Studie und das Patent deuten auf eine echte Innovation. | De correlatie bewijst geen causaliteit, maar de klinische proef en het patent wijzen op echte innovatie. | Korrelationen bevisar inte kausaliteten men den kliniska prövningen och patentet pekar på en verklig innovation.
""",
        "text": {
            "slug": "the_result_nobody_believed",
            "title": {"de": "Das Ergebnis, an das niemand glaubte", "nl": "Het resultaat dat niemand geloofde", "sv": "Resultatet som ingen trodde på"},
            "body": {
                "de": "Die Studie war klein: achtzig Personen, eine Klinik, sechs Monate. Als das Team die Zahlen auswertete, war der Unterschied zwischen den beiden Gruppen größer, als irgendjemand erwartet hatte. Der Leiter der Studie wollte die Ergebnisse trotzdem nicht veröffentlichen. Die Stichprobe war zu klein, und ein einzelnes Ergebnis beweist nichts. Also wiederholten sie den Versuch in drei weiteren Kliniken. Erst nach der Begutachtung durch Fachkollegen, zwei Jahre später, stand fest: Der Effekt war real, aber kleiner als beim ersten Mal. Genau deshalb prüft man Ergebnisse, bevor man sie feiert.",
                "nl": "De studie was klein: tachtig personen, één kliniek, zes maanden. Toen het team de cijfers analyseerde, was het verschil tussen de twee groepen groter dan iemand had verwacht. De leider van de studie wilde de resultaten toch niet publiceren. De steekproef was te klein en één resultaat bewijst niets. Dus herhaalden ze het experiment in drie andere klinieken. Pas na de peerreview, twee jaar later, stond vast: het effect was echt, maar kleiner dan de eerste keer. Precies daarom toetst men resultaten voordat men ze viert.",
                "sv": "Studien var liten: åttio personer, en klinik, sex månader. När teamet analyserade siffrorna var skillnaden mellan de två grupperna större än någon hade väntat sig. Ledaren för studien ville ändå inte publicera resultaten. Urvalet var för litet och ett enda resultat bevisar ingenting. Så de upprepade experimentet på tre andra kliniker. Först efter peer review-granskningen, två år senare, stod det klart: effekten var verklig men mindre än första gången. Just därför prövar man resultat innan man firar dem.",
            },
            "en": "The study was small: eighty people, one clinic, six months. When the team analysed the numbers, the difference between the two groups was larger than anyone had expected. The head of the study still did not want to publish the results. The sample was too small, and a single result proves nothing. So they repeated the experiment in three more clinics. Only after peer review, two years later, was it clear: the effect was real, but smaller than the first time. That is exactly why results are checked before they are celebrated.",
            "ar": "الدراسة كانت صغيرة: ٨٠ شخص، عيادة واحدة، ست شهور. لما الفريق حلّل الأرقام، الفرق بين المجموعتين كان أكبر من أي حد توقع. رئيس الدراسة برضه مارضيش ينشر النتائج. حجم العينة صغير أوي، ونتيجة واحدة مش بتثبت حاجة. فكرروا التجربة في تلات عيادات تانية. وبعد المراجعة العلمية، بعد سنتين، اتأكد إن التأثير حقيقي بس أصغر من أول مرة. وعشان كده بالظبط بنراجع النتائج قبل ما نحتفل بيها.",
            "glossary": ["evidence", "sample_size", "peer_review", "clinical_trial"],
            "questions": {
                "de": [("Warum wollte der Leiter nicht veröffentlichen?", ["Die Zahlen waren falsch", "Die Stichprobe war zu klein", "Die Klinik war zu teuer"], 1),
                       ("Was geschah nach der Wiederholung?", ["Der Effekt war größer", "Der Effekt war kleiner", "Es gab keinen Effekt"], 1),
                       ("Wann stand das Ergebnis fest?", ["Sofort nach der ersten Studie", "Nach der Begutachtung durch Fachkollegen", "Vor dem Versuch"], 1)],
                "nl": [("Waarom wilde de leider niet publiceren?", ["De cijfers waren fout", "De steekproef was te klein", "De kliniek was te duur"], 1),
                       ("Wat gebeurde er na de herhaling?", ["Het effect was groter", "Het effect was kleiner", "Er was geen effect"], 1),
                       ("Wanneer stond het resultaat vast?", ["Direct na de eerste studie", "Na de peerreview", "Voor het experiment"], 1)],
                "sv": [("Varför ville ledaren inte publicera?", ["Siffrorna var fel", "Urvalet var för litet", "Kliniken var för dyr"], 1),
                       ("Vad hände efter upprepningen?", ["Effekten var större", "Effekten var mindre", "Det fanns ingen effekt"], 1),
                       ("När stod resultatet klart?", ["Direkt efter den första studien", "Efter peer review-granskningen", "Före experimentet"], 1)],
            },
        },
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
        "key": "u04",
        "pos": 5, "write_en": "how you check if a news story is true", "write_ar": "إزاي بتتأكد إن الخبر صح",
        "words": """
source | n | source | مصدر | die Quelle, Quellen | de bron, bronnen | en källa, källor
claim | v | to claim | يدّعي | behaupten | beweren | påstå
report_v | v | to report | يبلّغ عن | berichten | berichten | rapportera om
fake | adj | fake | مزيف | gefälscht | nep | falsk
headline | n | headline | عنوان رئيسي | die Schlagzeile, Schlagzeilen | de kop, koppen | en rubrik, rubriker
journalist | n | journalist | صحفي | der Journalist, Journalisten | de journalist, journalisten | en journalist, journalister
reliable | adj | reliable | موثوق | zuverlässig | betrouwbaar | pålitlig
influence | n | influence | تأثير | der Einfluss, Einflüsse | de invloed, invloeden | ett inflytande, inflytanden
spread | v | to spread | ينتشر | verbreiten | verspreiden | sprida
statement | n | statement | تصريح | die Aussage, Aussagen | de uitspraak, uitspraken | ett uttalande, uttalanden
editor | n | editor | محرر | der Redakteur, Redakteure | de redacteur, redacteurs | redaktören, redaktörer
broadcast | v | to broadcast | يبث | senden | uitzenden | sända
coverage_n | n | coverage | تغطية إعلامية | die Berichterstattung, Berichterstattungen | de berichtgeving | bevakningen, bevakningar
censorship | n | censorship | رقابة على الإعلام | die Zensur | de censuur | censuren
propaganda | n | propaganda | دعاية سياسية | die Propaganda | de propaganda | propagandan
objectivity | n | objectivity | موضوعية | die Objektivität | de objectiviteit | objektiviteten
anonymous | adj | anonymous | مجهول | anonym | anoniem | anonym
verify_fact | v | to fact-check | يتأكد من الخبر | überprüfen | factchecken | faktagranska
misinformation | n | misinformation | معلومات غلط | die Falschinformation, Falschinformationen | de desinformatie | felinformationen
disinformation | n | disinformation | تضليل متعمد | die Desinformation | de desinformatie | desinformationen
clickbait | n | clickbait | عنوان مثير للضغط | der Klickköder, Klickköder | de clickbait | klickbetet, klickbeten
filter_bubble | n | filter bubble | فقاعة تصفية | die Filterblase, Filterblasen | de filterbubbel, filterbubbels | filterbubblan, filterbubblor
circulation | n | circulation | توزيع النسخ | die Auflage, Auflagen | de oplage, oplagen | upplagan, upplagor
subscription | n | subscription | اشتراك | das Abonnement, Abonnements | het abonnement, abonnementen | prenumerationen, prenumerationer
press_freedom | n | press freedom | حرية الصحافة | die Pressefreiheit | de persvrijheid | pressfriheten
interview_n | n | interview | مقابلة | das Interview, Interviews | het interview, interviews | intervjun, intervjuer
press_release | n | press release | بيان صحفي | die Pressemitteilung, Pressemitteilungen | het persbericht, persberichten | pressmeddelandet, pressmeddelanden
tabloid | n | tabloid | صحيفة شعبية | die Boulevardzeitung, Boulevardzeitungen | de boulevardkrant, boulevardkranten | kvällstidningen, kvällstidningar
documentary | n | documentary | فيلم وثائقي | die Dokumentation, Dokumentationen | de documentaire, documentaires | dokumentären, dokumentärer
commentary | n | commentary | تعليق | der Kommentar, Kommentare | het commentaar, commentaren | kommentaren, kommentarer
opinion_piece | n | opinion piece | مقال رأي | der Meinungsbeitrag, Meinungsbeiträge | het opinieartikel, opinieartikelen | debattartikeln, debattartiklar
rumour | n | rumour | شائعة | das Gerücht, Gerüchte | het gerucht, geruchten | ryktet, rykten
witness | n | witness | شاهد | der Zeuge, Zeugen | de getuige, getuigen | vittnet, vittnen
leak | v | to leak | يسرّب | durchsickern lassen | lekken | läcka
transparency_media2 | n | transparency | شفافية | die Transparenz | de transparantie | transparensen
accountability | n | accountability | مساءلة | die Rechenschaftspflicht | de verantwoordingsplicht | ansvarsskyldigheten
narrative | n | narrative | سرد | das Narrativ, Narrative | het narratief, narratieven | narrativet, narrativ
framing | n | framing | صياغة الخبر | die Rahmung, Rahmungen | de framing | inramningen, inramningar
manipulate | v | to manipulate | يتلاعب | manipulieren | manipuleren | manipulera
credible | adj | credible | موثوق | glaubwürdig | geloofwaardig | trovärdig
outlet | n | media outlet | وسيلة إعلامية | das Medium, Medien | het medium, media | mediet, medier
correspondent | n | correspondent | مراسل | der Korrespondent, Korrespondenten | de correspondent, correspondenten | korrespondenten, korrespondenter
archive | n | archive | أرشيف | das Archiv, Archive | het archief, archieven | arkivet, arkiv
editorial | n | editorial | افتتاحية | der Leitartikel, Leitartikel | het hoofdartikel, hoofdartikelen | ledaren, ledare
controversy | n | controversy | جدل | die Kontroverse, Kontroversen | de controverse, controverses | kontroversen, kontroverser
mislead | v | to mislead | يضلل | irreführen | misleiden | vilseleda
impartial | adj | impartial | محايد | unparteiisch | onpartijdig | opartisk
verify_source | v | to check a source | يراجع المصدر | die Quelle prüfen | de bron controleren | kontrollera källan
newsroom | n | newsroom | غرفة الأخبار | die Redaktion, Redaktionen | de redactie, redacties | redaktionen, redaktioner
wire_service | n | news agency | وكالة أنباء | die Nachrichtenagentur, Nachrichtenagenturen | het persbureau, persbureaus | nyhetsbyrån, nyhetsbyråer
photojournalist | n | photojournalist | مصور صحفي | der Fotojournalist, Fotojournalisten | de fotojournalist, fotojournalisten | fotojournalisten, fotojournalister
column | n | column | عمود صحفي | die Kolumne, Kolumnen | de column, columns | kolumnen, kolumner
subscription_cancel | n | cancellation | إلغاء اشتراك | die Kündigung, Kündigungen | de opzegging, opzeggingen | uppsägningen, uppsägningar
advertorial | n | advertorial | إعلان في شكل خبر | die Anzeige, Anzeigen | de advertentie, advertenties | annonsen, annonser
fact_check | n | fact check | تحقق من الخبر | die Faktenprüfung, Faktenprüfungen | de factcheck, factchecks | faktagranskningen, faktagranskningar
public_opinion | n | public opinion | رأي عام | die öffentliche Meinung | de publieke opinie | den allmänna opinionen
poll_n | n | poll | استطلاع رأي | die Umfrage, Umfragen | de peiling, peilingen | opinionsundersökningen, opinionsundersökningar
media_landscape | n | media landscape | مشهد إعلامي | die Medienlandschaft, Medienlandschaften | het medialandschap, medialandschappen | medielandskapet, medielandskap
publisher_news | n | publisher | ناشر صحفي | der Herausgeber, Herausgeber | de uitgever, uitgevers | utgivaren, utgivare
reader_letter | n | letter to the editor | خطاب للتحرير | der Leserbrief, Leserbriefe | de lezersbrief, lezersbrieven | insändaren, insändare
exclusive_n | n | exclusive | خبر حصري | die Exklusivmeldung, Exklusivmeldungen | het exclusieve bericht, exclusieve berichten | exklusiven, exklusiver
update_live | n | live update | تغطية مباشرة | die Live-Berichterstattung | de liveverslaggeving | direktsändningen
verify_photo | v | to authenticate | يتحقق من صحة | authentifizieren | authenticeren | autentisera
source_protection | n | source protection | حماية المصادر | der Quellenschutz | de bronbescherming | källskyddet
news_cycle | n | news cycle | دورة الأخبار | der Nachrichtenzyklus, Nachrichtenzyklen | de nieuwscyclus, nieuwscycli | nyhetscykeln, nyhetscykler
bias_confirmation | n | confirmation bias | تحيز التأكيد | die Bestätigungsfehler | de bevestigingsbias | bekräftelsebiasen
subscription_model | n | paywall | جدار دفع | die Bezahlschranke, Bezahlschranken | de betaalmuur, betaalmuren | betalväggen, betalväggar
media_literacy | n | media literacy | وعي إعلامي | die Medienkompetenz | de mediawijsheid | mediekunnigheten
obituary | n | obituary | نعي | der Nachruf, Nachrufe | de overlijdensadvertentie, overlijdensadvertenties | dödsannonsen, dödsannonser
weather_bulletin | n | weather bulletin | نشرة جوية | der Wetterbericht, Wetterberichte | het weerbericht, weerberichten | väderrapporten, väderrapporter
breaking_news | n | breaking news | خبر عاجل | die Eilmeldung, Eilmeldungen | het breaking news | det senaste nytt
press_conference | n | press conference | مؤتمر صحفي | die Pressekonferenz, Pressekonferenzen | de persconferentie, persconferenties | presskonferensen, presskonferenser
opinion_poll | n | opinion poll | استطلاع رأي | die Meinungsumfrage, Meinungsumfragen | de opiniepeiling, opiniepeilingen | opinionsmätningen, opinionsmätningar
weekly_magazine | n | weekly magazine | مجلة أسبوعية | die Wochenzeitschrift, Wochenzeitschriften | het weekblad, weekbladen | veckotidningen, veckotidningar
radio_host | n | radio host | مذيع راديو | der Moderator, Moderatoren | de presentator, presentatoren | programledaren, programledare
news_ticker | n | news ticker | شريط أخبار | der Nachrichtenticker, Nachrichtenticker | de nieuwsticker, nieuwstickers | nyhetsticken, nyhetstickers
""",
        "sentences": """
The minister claims that the source is reliable. | الوزير بيدّعي إن المصدر موثوق. | Der Minister behauptet, die Quelle sei zuverlässig. | De minister beweert dat de bron betrouwbaar is. | Ministern påstår att källan är pålitlig.
The journalist said he had no time. | الصحفي قال إنه ماكانش عنده وقت. | Der Journalist sagte, er habe keine Zeit gehabt. | De journalist zei dat hij geen tijd had gehad. | Journalisten sa att han inte hade haft tid.
Fake news spreads quickly. | الأخبار المزيفة بتنتشر بسرعة. | Gefälschte Nachrichten verbreiten sich schnell. | Nepnieuws verspreidt zich snel. | Falska nyheter sprids snabbt.
The editor checked every source in the article. | المحرر راجع كل مصدر في المقال. | Der Redakteur prüfte jede Quelle im Artikel. | De redacteur controleerde elke bron in het artikel. | Redaktören kontrollerade varje källa i artikeln.
The headline was misleading, so they corrected it. | العنوان كان مضلل، فصححوه. | Die Schlagzeile war irreführend, deshalb korrigierten sie sie. | De kop was misleidend, dus ze corrigeerden hem. | Rubriken var vilseledande, så de rättade den.
Anonymous sources make a story hard to verify. | المصادر المجهولة بتصعّب التأكد من الخبر. | Anonyme Quellen machen eine Geschichte schwer überprüfbar. | Anonieme bronnen maken een verhaal moeilijk te verifiëren. | Anonyma källor gör en historia svår att verifiera.
The paper lost readers after the paywall. | الجريدة خسرت قراء بعد جدار الدفع. | Die Zeitung verlor Leser nach der Bezahlschranke. | De krant verloor lezers na de betaalmuur. | Tidningen förlorade läsare efter betalväggen.
She works as a correspondent in Brussels. | هي بتشتغل مراسلة في بروكسل. | Sie arbeitet als Korrespondentin in Brüssel. | Ze werkt als correspondent in Brussel. | Hon arbetar som korrespondent i Bryssel.
The witness told the truth in court. | الشاهد قال الحقيقة في المحكمة. | Der Zeuge sagte vor Gericht die Wahrheit. | De getuige vertelde de waarheid voor de rechter. | Vittnet berättade sanningen i domstolen.
I cancelled my newspaper subscription. | ألغيت اشتراكي في الجريدة. | Ich habe mein Abonnement für die Zeitung gekündigt. | Ik heb mijn abonnement op de krant opgezegd. | Jag har sagt upp min prenumeration på tidningen.
The witness made a statement, and nobody could prove the opposite. | الشاهد عمل إفادة، ومحدش قدر يثبت العكس. | Der Zeuge machte eine Aussage, und niemand konnte das Gegenteil beweisen. | De getuige legde een verklaring af en niemand kon het tegendeel bewijzen. | Vittnet lämnade ett vittnesmål och ingen kunde bevisa motsatsen.
Propaganda and misinformation spread faster than corrections. | الدعاية السياسية والمعلومات الغلط بتنتشر أسرع من التصحيح. | Propaganda und Falschinformation verbreiten sich schneller als Korrekturen. | Propaganda en desinformatie verspreiden zich sneller dan correcties. | Propaganda och felinformation sprids snabbare än rättelser.
The tabloid published an opinion piece behind its paywall. | الصحيفة الشعبية نشرت مقال رأي ورا جدار الدفع. | Die Boulevardzeitung veröffentlichte einen Meinungsbeitrag hinter ihrer Bezahlschranke. | De boulevardkrant publiceerde een opinieartikel achter haar betaalmuur. | Kvällstidningen publicerade en debattartikel bakom sin betalvägg.
Accountability matters more than a good narrative. | المساءلة أهم من سرد حلو. | Rechenschaftspflicht ist wichtiger als ein gutes Narrativ. | Verantwoordingsplicht is belangrijker dan een goed narratief. | Ansvarsskyldighet är viktigare än ett bra narrativ.
The information leaked, and its influence was huge. | المعلومات اتسربت، وتأثيرها كان ضخم. | Die Information sickerte durch, und ihr Einfluss war riesig. | De informatie lekte uit en de invloed ervan was enorm. | Informationen läckte ut och dess inflytande var enormt.
""",
        "text": {
            "slug": "three_questions_to_every_headline",
            "title": {"de": "Drei Fragen an jede Schlagzeile", "nl": "Drie vragen bij elke kop", "sv": "Tre frågor till varje rubrik"},
            "body": {
                "de": "Eine Schlagzeile behauptet, ein Artikel erklärt. Wer nur die Schlagzeile liest, glaubt an diesem Morgen mehr, als er weiß. Ich stelle jeder Nachricht drei Fragen. Erstens: Wer behauptet das, und was weiß diese Person wirklich? Zweitens: Welche Zahl steht im Text, und woher kommt sie? Drittens: Wer hat den Satz bestätigt, und wer hat ihn nur weitergegeben? Meistens fehlt die Antwort auf die dritte Frage. Dann schreibe ich die Geschichte nicht weiter, auch wenn sie spannend klingt. Eine Nachricht, die niemand bestätigen kann, ist keine Nachricht, sondern ein Gerücht mit Datum.",
                "nl": "Een kop beweert, een artikel legt uit. Wie alleen de kop leest, gelooft die ochtend meer dan hij weet. Ik stel elk bericht drie vragen. Ten eerste: wie beweert dit, en wat weet die persoon echt? Ten tweede: welk cijfer staat in de tekst, en waar komt het vandaan? Ten derde: wie heeft de zin bevestigd, en wie heeft hem alleen doorgegeven? Meestal ontbreekt het antwoord op de derde vraag. Dan schrijf ik het verhaal niet verder, ook al klinkt het spannend. Een bericht dat niemand kan bevestigen is geen bericht, maar een gerucht met een datum.",
                "sv": "En rubrik påstår, en artikel förklarar. Den som bara läser rubriken tror att han vet mer den morgonen än han faktiskt gör. Jag ställer tre frågor till varje nyhet. För det första: vem påstår det här, och vad vet den personen egentligen? För det andra: vilken siffra står i texten, och var kommer den ifrån? För det tredje: vem har bekräftat meningen, och vem har bara fört den vidare? Oftast saknas svaret på den tredje frågan. Då skriver jag inte vidare på historien, även om den låter spännande. En nyhet som ingen kan bekräfta är ingen nyhet utan ett rykte med datum.",
            },
            "en": "A headline claims, an article explains. Anyone who reads only the headline believes more that morning than they know. I ask every news item three questions. First: who claims this, and what does that person actually know? Second: which number is in the text, and where does it come from? Third: who confirmed the sentence, and who only passed it on? Most of the time the answer to the third question is missing. Then I do not carry the story further, even if it sounds exciting. A news item that nobody can confirm is not news but a rumour with a date.",
            "ar": "العنوان بيدّعي، والمقال بيشرح. اللي بيقرا العنوان بس بيصدّق الصبح أكتر من اللي يعرفه. أنا بسأل كل خبر تلات أسئلة. الأول: مين اللي بيقول كده، وهو عارف إيه بالظبط؟ التاني: أنهي رقم في النص، وجاي منين؟ التالت: مين اللي أكد الجملة، ومين اللي نقلها بس؟ في الغالب إجابة السؤال التالت ناقصة. وقتها مابكملش القصة، حتى لو شكلها مشوقة. الخبر اللي محدش يقدر يأكده مش خبر، ده شائعة بتاريخ.",
            "glossary": ["claim", "headline", "reliable", "statement"],
            "questions": {
                "de": [("Was behauptet eine Schlagzeile?", ["Eine Erklärung", "Eine Behauptung", "Eine Zahl ohne Quelle"], 1),
                       ("Welche Frage fehlt meistens?", ["Wer das behauptet", "Wer den Satz bestätigt hat", "Welche Zahl im Text steht"], 1),
                       ("Was ist ein unbestätigter Bericht für den Autor?", ["Ein Gerücht mit Datum", "Eine gute Geschichte", "Ein Beweis"], 0)],
                "nl": [("Wat doet een kop?", ["Hij legt uit", "Hij beweert", "Hij geeft een cijfer zonder bron"], 1),
                       ("Welke vraag ontbreekt meestal?", ["Wie dit beweert", "Wie de zin bevestigd heeft", "Welk cijfer in de tekst staat"], 1),
                       ("Wat is een onbevestigd bericht voor de schrijver?", ["Een gerucht met een datum", "Een goed verhaal", "Een bewijs"], 0)],
                "sv": [("Vad gör en rubrik?", ["Den förklarar", "Den påstår", "Den ger en siffra utan källa"], 1),
                       ("Vilken fråga saknas oftast?", ["Vem som påstår det", "Vem som har bekräftat meningen", "Vilken siffra som står i texten"], 1),
                       ("Vad är en obekräftad nyhet för skribenten?", ["Ett rykte med datum", "En bra historia", "Ett bevis"], 0)],
            },
        },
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
        "key": "u05",
        "pos": 6, "write_en": "a tradition from your country that you would keep or change", "write_ar": "عادة من بلدك تحب تحافظ عليها أو تغيّرها",
        "words": """
value | n | value (moral) | قيمة | der Wert, Werte | de waarde, waarden | ett värde, värden
equality | n | equality | مساواة | die Gleichberechtigung | de gelijkheid | jämställdhet 
tradition | n | tradition | تقليد | die Tradition, Traditionen | de traditie, tradities | en tradition, traditioner
respect_n | n | respect | احترام | der Respekt | het respect | respekt 
prejudice | n | prejudice | حكم مسبق | das Vorurteil, Vorurteile | het vooroordeel, vooroordelen | en fördom, fördomar
tolerant | adj | tolerant | متسامح | tolerant | tolerant | tolerant
religion | n | religion | دين | die Religion, Religionen | de religie, religies | en religion, religioner
society | n | society | مجتمع | die Gesellschaft, Gesellschaften | de samenleving, samenlevingen | ett samhälle, samhällen
justice | n | justice | عدالة | die Gerechtigkeit | de rechtvaardigheid | rättvisa 
generation | n | generation | جيل | die Generation, Generationen | de generatie, generaties | en generation, generationer
heritage | n | heritage | تراث | das Erbe | het erfgoed | arvet
custom_n | n | custom | عرف | der Brauch, Bräuche | de gewoonte, gewoonten | sedvänjan, sedvänjor
ritual | n | ritual | طقس | das Ritual, Rituale | het ritueel, rituelen | ritualen, ritualer
festival | n | festival | مهرجان | das Fest, Feste | het festival, festivals | festivalen, festivaler
ceremony | n | ceremony | حفل | die Zeremonie, Zeremonien | de ceremonie, ceremonies | ceremonin, ceremonier
superstition | n | superstition | خرافة | der Aberglaube | het bijgeloof | vidskepelsen
belonging | n | sense of belonging | إحساس بالانتماء | das Zusammengehörigkeitsgefühl | het saamhorigheidsgevoel | samhörighetskänslan
tolerance | n | tolerance | تسامح | die Toleranz | de tolerantie | toleransen
discrimination | n | discrimination | تمييز | die Diskriminierung, Diskriminierungen | de discriminatie | diskrimineringen
stereotype | n | stereotype | صورة نمطية | das Klischee, Klischees | het stereotype, stereotypen | stereotypen, stereotyper
assimilation | n | assimilation | ذوبان في المجتمع | die Assimilation | de assimilatie | assimilationen
tradition_keep | v | to preserve | يحافظ على | bewahren | bewaren | bevara
generation_gap | n | generation gap | فجوة الأجيال | die Generationskluft | de generatiekloof | generationsklyftan
ancestor | n | ancestor | جد | der Vorfahr, Vorfahren | de voorouder, voorouders | förfadern, förfäder
descendant | n | descendant | سليل | der Nachkomme, Nachkommen | de nakomeling, nakomelingen | ättlingen, ättlingar
community | n | community | مجتمع محلي | die Gemeinschaft, Gemeinschaften | de gemeenschap, gemeenschappen | gemenskapen, gemenskaper
multicultural | adj | multicultural | متعدد الثقافات | multikulturell | multicultureel | mångkulturell
secular | adj | secular | علماني | säkular | seculier | sekulär
religious | adj | religious | ديني | religiös | religieus | religiös
faith | n | faith | إيمان | der Glaube | het geloof | tron
values_n | n | values | قيم | die Werte | de waarden | värderingarna
norm | n | norm | معيار اجتماعي | die Norm, Normen | de norm, normen | normen, normer
etiquette | n | etiquette | آداب التعامل | die Etikette | de etiquette | etiketten
hospitality | n | hospitality | كرم ضيافة | die Gastfreundschaft | de gastvrijheid | gästvänligheten
taboo | n | taboo | محظور اجتماعي | das Tabu, Tabus | het taboe, taboes | tabut, tabun
inclusion | n | inclusion | شمول | die Inklusion | de inclusie | inkluderingen
minority_group | n | minority | أقلية | die Minderheit, Minderheiten | de minderheid, minderheden | minoriteten, minoriteter
tradition_change | v | to modernise | يحدّث | modernisieren | modernisieren | modernisera
conservative | adj | conservative | محافظ | konservativ | conservatief | konservativ
progressive | adj | progressive | تقدمي | fortschrittlich | vooruitstrevend | progressiv
custom_adopt | v | to adopt a custom | يتبنى عادة | einen Brauch übernehmen | een gewoonte overnemen | anamma en sed
ritual_daily | n | daily routine | روتين يومي | der Tagesablauf, Tagesabläufe | de dagelijkse routine, dagelijkse routines | vardagsrutinen, vardagsrutiner
customs_official | n | customs | جمارك | der Zoll, Zölle | de douane | tullen
cultural_exchange | n | cultural exchange | تبادل ثقافي | der Kulturaustausch | de culturele uitwisseling | kulturutbytet
folk_music | n | folk music | موسيقى شعبية | die Volksmusik | de volksmuziek | folkmusiken
handicraft | n | handicraft | حرفة يدوية | das Kunsthandwerk | de handenarbeid | hantverket
wedding_custom | n | wedding custom | عادة فرح | der Hochzeitsbrauch, Hochzeitsbräuche | de trouwgewoonte, trouwgewoonten | bröllopsseden, bröllopsseder
mourning | n | mourning | حداد | die Trauer | de rouw | sorgen
pilgrimage | n | pilgrimage | حج | die Pilgerfahrt, Pilgerfahrten | de pelgrimstocht, pelgrimstochten | pilgrimsfärden, pilgrimsfärder
fasting | n | fasting | صيام | das Fasten | het vasten | fastan
harvest_festival | n | harvest festival | عيد حصاد | das Erntedankfest, Erntedankfeste | het oogstfeest, oogstfeesten | skördefesten, skördefester
national_holiday | n | national holiday | عيد قومي | der Feiertag, Feiertage | de feestdag, feestdagen | helgdagen, helgdagar
folk_dance | n | folk dance | رقصة شعبية | der Volkstanz, Volkstänze | de volksdans, volksdansen | folkdansen, folkdanser
cuisine | n | cuisine | مطبخ بلدي | die Küche, Küchen | de keuken, keukens | köket, köken
family_gathering | n | family gathering | لمّة عيلة | das Familientreffen, Familientreffen | de familiebijeenkomst, familiebijeenkomsten | familjesammankomsten, familjesammankomster
naming_ceremony | n | naming ceremony | حفل تسمية | die Namensfeier, Namensfeiern | de naamceremonie, naamceremonies | namngivningsceremonin, namngivningsceremonier
greeting_custom | n | greeting custom | عادة سلام | die Begrüßungsform, Begrüßungsformen | de begroetingsgewoonte, begroetingsgewoonten | hälsningsseden, hälsningsseder
dress_code_trad | n | traditional dress | زي تقليدي | die Tracht, Trachten | de klederdracht, klederdrachten | folkdräkten, folkdräkter
oral_history | n | oral history | تاريخ شفهي | die mündliche Überlieferung | de mondelinge overlevering | den muntliga traditionen
proverb | n | proverb | مثل شعبي | das Sprichwort, Sprichwörter | het spreekwoord, spreekwoorden | ordspråket, ordspråk
craft_skill | n | craft | حرفة | das Handwerk | de ambacht, ambachten | hantverket
local_dialect | n | local dialect | لهجة محلية | der Ortsdialekt, Ortsdialekte | het streekdialect, streekdialecten | den lokala dialekten
rite_of_passage | n | rite of passage | طقس انتقال | das Übergangsritual, Übergangsrituale | het overgangsritueel, overgangsrituelen | övergångsritualen, övergångsritualer
anniversary_tradition | n | anniversary tradition | عادة ذكرى سنوية | die Jahrestagstradition, Jahrestagstraditionen | de jubileumstraditie, jubileumstradities | jubileumstraditionen, jubileumstraditioner
clan | n | clan | عائلة كبيرة | der Clan, Clans | de clan, clans | klanen, klaner
tribal | adj | tribal | قبلي | Stammes- | tribaal | stam-
harvest_season | n | harvest season | موسم حصاد | die Erntezeit, Erntezeiten | de oogsttijd, oogsttijden | skördetiden, skördetider
folk_tale | n | folk tale | حكاية شعبية | das Volksmärchen, Volksmärchen | het volksverhaal, volksverhalen | folksagan, folksagor
ritual_birth | n | birth ritual | طقس ميلاد | das Geburtsritual, Geburtsrituale | het geboorteritueel, geboorterituelen | födelseritualen, födelseritualer
carnival | n | carnival | كرنفال | der Karneval | het carnaval | karnevalen
fireworks | n | fireworks | ألعاب نارية | das Feuerwerk, Feuerwerke | het vuurwerk | fyrverkeriet, fyrverkerier
procession | n | procession | موكب | der Umzug, Umzüge | de stoet, stoeten | processionen, processioner
grave_visit | n | grave visit | زيارة قبر | der Friedhofsbesuch, Friedhofsbesuche | het grafrezoek, grafrezoeken | gravbesöket, gravbesök
gift_exchange | n | gift exchange | تبادل هدايا | das Wichteln | het cadeautjes geven | julklappsbytet, julklappsbyten
family_album | n | family album | ألبوم عيلة | das Familienalbum, Familienalben | het familiealbum, familiealbums | familjealbumet, familjealbum
""",
        "sentences": """
Every society has its own values. | كل مجتمع ليه قيمه الخاصة. | Jede Gesellschaft hat ihre eigenen Werte. | Elke samenleving heeft haar eigen waarden. | Varje samhälle har sina egna värden.
Just look, that is an old tradition! | بص بقى، دي عادة قديمة! | Schau mal, das ist doch eine alte Tradition! | Kijk maar, dat is toch een oude traditie! | Titta, det är ju en gammal tradition!
The young generation is more tolerant. | الجيل الصغير أكتر تسامح. | Die junge Generation ist toleranter. | De jonge generatie is toleranter. | Den unga generationen är mer tolerant.
The wedding custom differs from village to village. | عادة الفرح بتختلف من قرية لقرية. | Der Hochzeitsbrauch unterscheidet sich von Dorf zu Dorf. | De trouwgewoonte verschilt van dorp tot dorp. | Bröllopsseden skiljer sig från by till by.
Fasting is part of the tradition here. | الصيام جزء من التراث هنا. | Das Fasten gehört hier zur Tradition. | Het vasten hoort hier bij de traditie. | Fastan är en del av traditionen här.
They kept the old songs and the folk dance. | حافظوا على الأغاني القديمة والرقصة الشعبية. | Sie bewahrten die alten Lieder und den Volkstanz. | Ze bewaarden de oude liedjes en de volksdans. | De bevarade de gamla sångerna och folkdansen.
The generation gap shows in the way they greet each other. | فجوة الأجيال بتبان في طريقة السلام. | Die Generationskluft zeigt sich in der Art, wie sie sich begrüßen. | De generatiekloof blijkt uit de manier waarop ze elkaar groeten. | Generationsklyftan syns i hur de hälsar på varandra.
Prejudice often hides behind a proverb. | الحكم المسبق كتير بيستخبى ورا مثل شعبي. | Ein Vorurteil versteckt sich oft hinter einem Sprichwort. | Een vooroordeel schuilt vaak achter een spreekwoord. | En fördom gömmer sig ofta bakom ett ordspråk.
They keep the ritual but no longer believe the superstition. | بيحافظوا على الطقس بس مابقوش مؤمنين بالخرافة. | Sie bewahren das Ritual, glauben aber nicht mehr an den Aberglauben. | Ze bewaren het ritueel maar geloven niet meer in het bijgeloof. | De bevarar ritualen men tror inte längre på vidskepelsen.
Equality, respect and tolerance are taught at home. | المساواة والاحترام والتسامح بيتعلموا في البيت. | Gleichberechtigung, Respekt und Toleranz lernt man zu Hause. | Gelijkheid, respect en tolerantie leer je thuis. | Jämställdhet, respekt och tolerans lär man sig hemma.
Assimilation is not the same as a multicultural society. | الذوبان في المجتمع مش زي مجتمع متعدد الثقافات. | Assimilation ist nicht dasselbe wie eine multikulturelle Gesellschaft. | Assimilatie is niet hetzelfde als een multiculturele samenleving. | Assimilation är inte samma sak som ett mångkulturellt samhälle.
Religion and justice shaped the sense of belonging of the descendants. | الدين والعدالة شكّلوا إحساس الانتماء عند الأجيال اللي بعدهم. | Religion und Gerechtigkeit prägten das Zusammengehörigkeitsgefühl der Nachkommen. | Religie en rechtvaardigheid vormden het saamhorigheidsgevoel van de nakomelingen. | Religion och rättvisa präglade ättlingarnas samhörighetskänsla.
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
        "key": "u06",
        "pos": 10, "write_en": "what our cities will look like in 2050", "write_ar": "مدننا هتبقى شكلها إيه سنة ٢٠٥٠",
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
urban | adj | urban | حضري | städtisch | stedelijk | urban
rural | adj | rural | ريفي | ländlich | landelijk | lantlig 
infrastructure_city | n | infrastructure | بنية تحتية | die Infrastruktur, Infrastrukturen | de infrastructuur | infrastrukturen
transport_network | n | transport network | شبكة مواصلات | das Verkehrsnetz, Verkehrsnetze | het vervoersnetwerk, vervoersnetwerken | transportnätet, transportnät
congestion_city | n | congestion | زحمة مرورية | der Stau, Staus | de file, files | en bilkö, bilköer 
pedestrian | n | pedestrian | ماشي | der Fußgänger, Fußgänger | de voetganger, voetgangers | fotgängaren, fotgängare
cycle_lane | n | cycle lane | حارة دراجات | der Radweg, Radwege | het fietspad, fietspaden | cykelbanan, cykelbanor
public_transport | n | public transport | مواصلات عامة | die öffentlichen Verkehrsmittel | het openbaar vervoer | kollektivtrafiken
housing_shortage | n | housing shortage | نقص مساكن | die Wohnungsnot | het woningtekort | bostadsbristen
rent | n | rent | إيجار | die Miete, Mieten | de huur | hyran, hyror
landlord | n | landlord | صاحب العقار | der Vermieter, Vermieter | de verhuurder, verhuurders | hyresvärden, hyresvärdar
tenant | n | tenant | مستأجر | der Mieter, Mieter | de huurder, huurders | hyresgästen, hyresgäster
demolish | v | to demolish | يهدم | abreißen | slopen | riva
renovate | v | to renovate | يجدّد | renovieren | renoveren | renovera
green_space | n | green space | مساحة خضراء | die Grünfläche, Grünflächen | het groen, groengebieden | grönområdet, grönområden
playground | n | playground | ملعب أطفال | der Spielplatz, Spielplätze | de speeltuin, speeltuinen | lekplatsen, lekplatser
skyline | n | skyline | أفق المدينة | die Skyline, Skylines | de skyline, skylines | stadssiluetten, stadssiluetter
suburb | n | suburb | ضاحية | der Vorort, Vororte | de buitenwijk, buitenwijken | förorten, förorter
district_city | n | district | حي | das Viertel, Viertel | de wijk, wijken | stadsdelen, stadsdelar
municipality | n | municipality | بلدية | die Gemeinde, Gemeinden | de gemeente, gemeenten | kommunen, kommuner
urban_planning | n | urban planning | تخطيط عمراني | die Stadtplanung | de stadsplanning | stadsplaneringen
accessibility | n | accessibility | سهولة الوصول | die Barrierefreiheit | de toegankelijkheid | tillgängligheten
noise_pollution | n | noise pollution | تلوث صوتي | die Lärmbelastung | de geluidsoverlast | bullerstörningen
waste_management | n | waste management | إدارة المخلفات | die Abfallwirtschaft | het afvalbeheer | avfallshanteringen
recycling_bin | n | recycling bin | سلة إعادة تدوير | der Wertstoffbehälter, Wertstoffbehälter | de recyclebak, recyclebakken | återvinningskärlet, återvinningskärl
greenhouse_gas | n | greenhouse gas | غاز دفيئة | das Treibhausgas, Treibhausgase | het broeikasgas, broeikasgassen | växthusgasen, växthusgaser
emission_limit | n | emission limit | حد الانبعاثات | der Grenzwert, Grenzwerte | de emissiegrens, emissiegrenzen | utsläppsgränsen, utsläppsgränser
district_heating | n | district heating | تدفئة مركزية | die Fernwärme | de stadsverwarming | fjärrvärmen
insulation_home | n | insulation | عزل حراري | die Dämmung, Dämmungen | de isolatie | isoleringen
smart_city | n | smart city | مدينة ذكية | die intelligente Stadt | de slimme stad | den smarta staden
car_free | adj | car-free | من غير عربيات | autofrei | autovrij | bilfri
density | n | density | كثافة سكانية | die Dichte, Dichten | de dichtheid, dichtheden | tätheten, tätheter
population_growth | n | population growth | نمو السكان | das Bevölkerungswachstum | de bevolkingsgroei | befolkningsökningen
residential | adj | residential | سكني | Wohn- | residentieel | bostads-
commercial_zone | n | commercial zone | منطقة تجارية | das Gewerbegebiet, Gewerbegebiete | het bedrijventerrein, bedrijventerreinen | handelsområdet, handelsområden
facilities | n | facilities | مرافق | die Einrichtungen | de voorzieningen | anläggningarna
maintenance | n | maintenance | صيانة | die Instandhaltung | het onderhoud | underhållet
sewage | n | sewage system | شبكة صرف | die Kanalisation | de riolering | avloppsnätet
flood_risk | n | flood risk | خطر فيضان | die Hochwassergefahr | het overstromingsrisiko | översvämningsrisken
heatwave | n | heatwave | موجة حر | die Hitzewelle, Hitzewellen | de hittegolf, hittegolven | värmeböljan, värmeböljor
bus_lane | n | bus lane | حارة أتوبيس | die Busspur, Busspuren | de busbaan, busbanen | bussfilen, bussfiler
tram_stop | n | tram stop | موقف ترام | die Haltestelle, Haltestellen | de tramhalte, tramhaltes | hållplatsen, hållplatser
car_sharing | n | car sharing | مشاركة عربيات | das Carsharing | de autodelen | bilpoolen, bilpooler
parking_garage | n | car park | جراج | das Parkhaus, Parkhäuser | de parkeergarage, parkeergarages | parkeringshuset, parkeringshus
traffic_light | n | traffic light | إشارة مرور | die Ampel, Ampeln | het verkeerslicht, verkeerslichten | trafikljuset, trafikljus
roundabout | n | roundabout | دوار | der Kreisverkehr, Kreisverkehre | de rotonde, rotondes | rondellen, rondeller
zebra_crossing | n | zebra crossing | معبر مشاة | der Zebrastreifen, Zebrastreifen | de zebrapad, zebrapaden | övergångsstället, övergångsställen
speed_limit | n | speed limit | حد السرعة | die Geschwindigkeitsbegrenzung, Geschwindigkeitsbegrenzungen | de maximumsnelheid, maximumsnelheden | hastighetsgränsen, hastighetsgränser
city_centre | n | city centre | وسط البلد | die Innenstadt, Innenstädte | het centrum, centra | centrum, centrum
town_hall | n | town hall | مبنى البلدية | das Rathaus, Rathäuser | het stadhuis, stadhuizen | stadshuset, stadshus
public_library | n | public library | مكتبة عامة | die Stadtbibliothek, Stadtbibliotheken | de openbare bibliotheek, openbare bibliotheken | stadsbiblioteket, stadsbibliotek
hospital_city | n | hospital | مستشفى | das Krankenhaus, Krankenhäuser | het ziekenhuis, ziekenhuizen | sjukhuset, sjukhus
treatment_plant | n | treatment plant | محطة معالجة | die Kläranlage, Kläranlagen | de zuiveringsinstallatie, zuiveringsinstallaties | reningsverket, reningsverk
power_plant | n | power plant | محطة كهرباء | das Kraftwerk, Kraftwerke | de elektriciteitscentrale, elektriciteitscentrales | kraftverket, kraftverk
street_market | n | street market | سوق شارع | der Wochenmarkt, Wochenmärkte | de markt, markten | torget, torg
neighbourhood | n | neighbourhood | حي سكني | die Nachbarschaft, Nachbarschaften | de buurt, buurten | grannskapet, grannskap
rent_control | n | rent control | تحديد الإيجار | die Mietpreisbremse, Mietpreisbremsen | de huurprijsregeling, huurprijsregelingen | hyresregleringen, hyresregleringar
urban_garden | n | urban garden | جنينة في المدينة | der Stadtgarten, Stadtgärten | de stadstuin, stadstuinen | stadsodlingen, stadsodlingar
construction_site | n | construction site | موقع بناء | die Baustelle, Baustellen | de bouwplaats, bouwplaatsen | byggarbetsplatsen, byggarbetsplatser
bridge_city | n | bridge | كوبري | die Brücke, Brücken | de brug, bruggen | bron, broar
bike_rack | n | bike rack | حامل دراجات | der Fahrradständer, Fahrradständer | de fietsenrek, fietsenrekken | cykelstället, cykelställ
street_light | n | street light | نور شارع | die Straßenlaterne, Straßenlaternen | de straatlantaarn, straatlantaarns | gatlyktan, gatlyktor
pavement | n | pavement | رصيف | der Bürgersteig, Bürgersteige | het trottoir, trottoirs | trottoaren, trottoarer
bench_n | n | bench | دكة | die Bank, Bänke | het bankje, bankjes | bänken, bänkar
playground_equipment | n | play equipment | ألعاب ملعب | das Spielgerät, Spielgeräte | de speeltoestellen | lekredskapen, lekredskap
rubbish_bin | n | rubbish bin | سلة زبالة | der Mülleimer, Mülleimer | de vuilnisbak, vuilnisbakken | soptunnan, soptunnor
post_office | n | post office | مكتب بريد | die Postfiliale, Postfilialen | het postkantoor, postkantoren | postkontoret, postkontor
police_station | n | police station | قسم شرطة | die Polizeiwache, Polizeiwachen | het politiebureau, politiebureaus | polisstationen, polisstationer
bus_shelter | n | bus shelter | مظلة موقف | das Wartehäuschen, Wartehäuschen | het bushokje, bushokjes | busskuren, busskurer
""",
        "sentences": """
By then we will have reduced our consumption. | ساعتها هنكون قللنا استهلاكنا. | Bis dahin werden wir unseren Verbrauch verringert haben. | Tegen die tijd zullen we ons verbruik verminderd hebben. | Till dess kommer vi att ha minskat vår förbrukning.
Solar energy is sustainable. | الطاقة الشمسية مستدامة. | Solarenergie ist nachhaltig. | Zonne-energie is duurzaam. | Solenergi är hållbar.
Nobody can predict the future exactly. | محدش يقدر يتوقع المستقبل بالظبط. | Niemand kann die Zukunft genau vorhersagen. | Niemand kan de toekomst precies voorspellen. | Ingen kan förutsäga framtiden exakt.
The city wants to cut car traffic in the centre. | المدينة عايزة تقلل العربيات في الوسط. | Die Stadt will den Autoverkehr im Zentrum verringern. | De stad wil het autoverkeer in het centrum verminderen. | Staden vill minska biltrafiken i centrum.
Rent has risen faster than income. | الإيجار زاد أسرع من الدخل. | Die Miete ist schneller gestiegen als das Einkommen. | De huur is sneller gestegen dan het inkomen. | Hyran har stigit snabbare än inkomsten.
They planted trees along the new cycle lane. | زرعوا شجر جنب حارة الدراجات الجديدة. | Sie pflanzten Bäume entlang des neuen Radwegs. | Ze plantten bomen langs het nieuwe fietspad. | De planterade träd längs den nya cykelbanan.
The building was renovated instead of demolished. | المبنى اتجدد بدل ما يتهد. | Das Gebäude wurde renoviert statt abgerissen. | Het gebouw werd gerenoveerd in plaats van gesloopt. | Byggnaden renoverades i stället för att rivas.
Heatwaves are a growing risk for old districts. | موجات الحر خطر متزايد على الأحياء القديمة. | Hitzewellen sind ein wachsendes Risiko für alte Viertel. | Hittegolven zijn een groeiend risico voor oude wijken. | Värmeböljor är en växande risk för gamla stadsdelar.
The landlord paid for the repair. | صاحب السكن دفع الإصلاح. | Der Vermieter hat die Reparatur bezahlt. | De verhuurder heeft de reparatie betaald. | Hyresvärden betalade reparationen.
The landlord and the tenant argue about the housing shortage. | صاحب السكن والمستأجر بيتخانقوا على نقص المساكن. | Der Vermieter und der Mieter streiten über die Wohnungsnot. | De verhuurder en de huurder ruziën over het woningtekort. | Hyresvärden och hyresgästen bråkar om bostadsbristen.
Urban planning and accessibility decide how the skyline looks. | تخطيط المدن وسهولة الوصول هما اللي بيحددوا شكل أفق المدينة. | Stadtplanung und Barrierefreiheit entscheiden, wie die Skyline aussieht. | Stadsplanning en toegankelijkheid bepalen hoe de skyline eruitziet. | Stadsplaneringen och tillgängligheten avgör hur stadssiluetten ser ut.
Waste management is part of the transport network in every city. | إدارة المخلفات جزء من شبكة المواصلات في كل مدينة. | Die Abfallwirtschaft gehört in jeder Stadt zum Verkehrsnetz. | Afvalbeheer hoort in elke stad bij het vervoersnetwerk. | Avfallshanteringen är en del av transportnätet i varje stad.
In rural areas they demolish the old station instead of renovating it. | في الريف بيهدوا المحطة القديمة بدل ما يجددوها. | Im ländlichen Raum reißen sie den alten Bahnhof ab, statt ihn zu sanieren. | Op het platteland slopen ze het oude station in plaats van het te renoveren. | På landsbygden river de den gamla stationen i stället för att renovera den.
The greenhouse gas emissions keep rising. District heating is spreading, but a recycling bin is still rare on this street. | انبعاثات غاز الدفيئة لسه بتزيد. التدفئة المركزية بتنتشر، لكن سلة إعادة التدوير لسه قليلة في الشارع ده. | Die Treibhausgas-Emissionen steigen weiter. Fernwärme breitet sich aus, aber ein Wertstoffbehälter ist in dieser Straße noch selten. | De broeikasgasuitstoot blijft stijgen. Stadsverwarming rukt op, maar een recyclebak is in deze straat nog zeldzaam. | Växthusgasutsläppen fortsätter att öka. Fjärrvärmen sprids, men ett återvinningskärl är fortfarande sällsynt på den här gatan.
A car-free city still needs energy for its trams and heating. And the smart city needs the countryside, not just sensors. | المدينة من غير عربيات محتاجة طاقة برضه، للترام والتدفئة. والمدينة الذكية محتاجة الريف، مش حساسات وبس. | Eine autofreie Stadt braucht trotzdem Energie, für Straßenbahnen und Heizung. Und die intelligente Stadt braucht das Land, nicht nur Sensoren. | Een autovrije stad heeft toch energie nodig, voor trams en verwarming. En de slimme stad heeft het platteland nodig, niet alleen sensoren. | En bilfri stad behöver ändå energi, till spårvagnar och uppvärmning. Och den smarta staden behöver landsbygden, inte bara sensorer.
""",
        "text": {
            "slug": "the_city_in_2050",
            "title": {"de": "Die Stadt im Jahr 2050", "nl": "De stad in 2050", "sv": "Staden år 2050"},
            "body": {
                "de": "Wer heute durch eine europäische Stadt geht, sieht drei Schichten: die alte Stadt mit engen Straßen, die Stadt der Autos mit breiten Ringstraßen, und darüber die Stadt der Daten, die niemand sieht. In den Prognosen für 2050 verschwindet die mittlere Schicht. Parkplätze werden zu Gärten, weil der Platz zu teuer ist, um ein Auto darauf zu stellen. Die Emissionen sinken nicht, weil Menschen plötzlich vernünftig werden, sondern weil Heizung und Verkehr elektrisch sind. Der schwierige Teil ist nicht die Technik. Schwierig ist, dass dieselbe Maßnahme für den einen eine Verbesserung und für den anderen eine Vertreibung bedeutet.",
                "nl": "Wie vandaag door een Europese stad loopt, ziet drie lagen: de oude stad met smalle straten, de stad van de auto's met brede ringwegen, en daarboven de stad van de data, die niemand ziet. In de voorspellingen voor 2050 verdwijnt de middelste laag. Parkeerplaatsen worden tuinen, omdat de ruimte te duur is om er een auto op te zetten. De uitstoot daalt niet omdat mensen plotseling verstandig worden, maar omdat verwarming en vervoer elektrisch zijn. Het moeilijke deel is niet de techniek. Moeilijk is dat dezelfde maatregel voor de een een verbetering en voor de ander een verdrijving betekent.",
                "sv": "Den som i dag går genom en europeisk stad ser tre lager: den gamla staden med smala gator, bilarnas stad med breda ringvägar och ovanpå det datastaden som ingen ser. I prognoserna för 2050 försvinner det mellersta lagret. Parkeringsplatser blir trädgårdar, eftersom ytan är för dyr för att ställa en bil på. Utsläppen minskar inte för att människor plötsligt blir förnuftiga, utan för att uppvärmning och transporter är elektriska. Det svåra är inte tekniken. Det svåra är att samma åtgärd betyder en förbättring för den ena och en fördrivning för den andra.",
            },
            "en": "Anyone walking through a European city today sees three layers: the old city with narrow streets, the city of cars with wide ring roads, and above them the city of data that nobody sees. In the forecasts for 2050 the middle layer disappears. Car parks become gardens, because the space is too expensive to put a car on. Emissions do not fall because people suddenly become sensible, but because heating and transport are electric. The difficult part is not the technology. What is difficult is that the same measure means an improvement for one person and a displacement for another.",
            "ar": "اللي بيمشي النهارده في مدينة أوروبية بيشوف تلات طبقات: المدينة القديمة بشوارعها الضيقة، ومدينة العربيات بالدواير الواسعة، وفوقهم مدينة البيانات اللي محدش شايفها. في توقعات ٢٠٥٠ الطبقة الوسطى بتختفي. الجراجات بتبقى جنين، لأن المساحة أغلى من إنك تحط فيها عربية. الانبعاثات مش بتنزل لأن الناس بقوا عقلاء فجأة، لكن لأن التدفئة والمواصلات بقت كهربا. الجزء الصعب مش التكنولوجيا. الصعب إن نفس الإجراء بالنسبة لواحد تحسين وبالنسبة للتاني تهجير.",
            "glossary": ["sustainable", "emissions", "consumption", "predict"],
            "questions": {
                "de": [("Welche Schicht verschwindet in den Prognosen?", ["Die alte Stadt", "Die Stadt der Autos", "Die Stadt der Daten"], 1),
                       ("Warum sinken die Emissionen?", ["Weil die Menschen vernünftiger werden", "Weil Heizung und Verkehr elektrisch sind", "Weil es weniger Autos gibt"], 1),
                       ("Was ist laut Text schwierig?", ["Die Technik", "Dass eine Maßnahme nicht für alle gleich wirkt", "Die Kosten der Straßen"], 1)],
                "nl": [("Welke laag verdwijnt in de voorspellingen?", ["De oude stad", "De stad van de auto's", "De stad van de data"], 1),
                       ("Waarom daalt de uitstoot?", ["Omdat mensen verstandiger worden", "Omdat verwarming en vervoer elektrisch zijn", "Omdat er minder auto's zijn"], 1),
                       ("Wat is volgens de tekst moeilijk?", ["De techniek", "Dat één maatregel niet voor iedereen hetzelfde werkt", "De kosten van de wegen"], 1)],
                "sv": [("Vilket lager försvinner i prognoserna?", ["Den gamla staden", "Bilarnas stad", "Datastaden"], 1),
                       ("Varför minskar utsläppen?", ["För att människor blir förnuftigare", "För att uppvärmning och transporter är elektriska", "För att det finns färre bilar"], 1),
                       ("Vad är svårt enligt texten?", ["Tekniken", "Att samma åtgärd inte betyder samma för alla", "Kostnaden för vägarna"], 1)],
            },
        },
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
        "key": "u07",
        "pos": 9, "write_en": "how you deal with stress", "write_ar": "إزاي بتتعامل مع الضغط",
        "words": """
stress | n | stress | ضغط عصبي | der Stress | de stress | stress
mind | n | mind | عقل | der Verstand | het verstand | ett förstånd
behaviour | n | behaviour | سلوك | das Verhalten | het gedrag | ett beteende, beteenden
anxiety | n | anxiety | قلق | die Angst, Ängste | de angst, angsten | ångest 
self_confidence | n | self-confidence | ثقة بالنفس | das Selbstvertrauen | het zelfvertrouwen | ett självförtroende
depressed | adj | depressed | مكتئب | deprimiert | depressief | deprimerad
cope | v | to cope (with) | يتعامل مع | bewältigen | omgaan met | hantera
relax | v | to relax | يسترخي | sich entspannen | ontspannen | koppla av
therapy | n | therapy | علاج نفسي | die Therapie, Therapien | de therapie, therapieën | en terapi, terapier
burnout | n | burnout | احتراق نفسي | das Burn-out | de burn-out | utbrändhet 
mental_health | n | mental health | صحة نفسية | die psychische Gesundheit | de geestelijke gezondheid | den psykiska hälsan
wellbeing | n | wellbeing | راحة نفسية | das Wohlbefinden | het welzijn | välbefinnandet
symptom | n | symptom | عرض مرضي | das Symptom, Symptome | het symptoom, symptomen | symtomet, symtom
insomnia | n | insomnia | أرق | die Schlaflosigkeit | de slapeloosheid | sömnlösheten
fatigue | n | fatigue | إجهاد | die Erschöpfung | de vermoeidheid | trötthet 
panic | n | panic attack | نوبة هلع | die Panikattacke, Panikattacken | de paniekaanval, paniekaanvallen | panikattacken, panikattacker
meditation | n | meditation | تأمل | die Meditation, Meditationen | de meditatie, meditaties | meditationen, meditationer
mindfulness | n | mindfulness | انتباه للحظة | die Achtsamkeit | de mindfulness | medveten närvaro
resilience | n | resilience | قدرة على التحمل | die Widerstandskraft | de veerkracht | motståndskraften
pressure_n | n | pressure | ضغط | der Druck | de druk | pressen
exhaustion | n | exhaustion | إنهاك | die Überlastung | de uitputting | utmattningen
chronic | adj | chronic | مزمن | chronisch | chronisch | kronisk
acute | adj | acute | حاد | akut | acuut | akut
prescription | n | prescription | روشتة | das Rezept, Rezepte | het recept, recepten | receptet, recept
dosage | n | dosage | جرعة | die Dosierung, Dosierungen | de dosering, doseringen | doseringen, doseringar
allergy | n | allergy | حساسية | die Allergie, Allergien | de allergie, allergieën | allergin, allergier
migraine | n | migraine | صداع نصفي | die Migräne | de migraine | migränen
trauma | n | trauma | صدمة نفسية | das Trauma, Traumata | het trauma, trauma's | traumat, trauman
counselling | n | counselling | إرشاد نفسي | die Beratung, Beratungen | de begeleiding | samtalsstödet
coping_strategy | n | coping strategy | طريقة تعامل | die Bewältigungsstrategie, Bewältigungsstrategien | de copingstrategie, copingstrategieën | hanteringsstrategin, hanteringsstrategier
support_network | n | support network | شبكة دعم | das soziale Netz, soziale Netze | het netwerk, netwerken | stödnätverket, stödnätverk
stigma | n | stigma | وصمة | das Stigma, Stigmata | het stigma, stigma's | stigmat, stigman
recovery | n | recovery | تعافي | die Genesung | het herstel | återhämtningen
relapse | n | relapse | انتكاسة | der Rückfall, Rückfälle | de terugval, terugvallen | återfallet, återfall
prevention | n | prevention | وقاية | die Vorbeugung | de preventie | förebyggandet
screening | n | screening | فحص مبدئي | die Vorsorgeuntersuchung, Vorsorgeuntersuchungen | de screening, screenings | screeningen, screeningar
waiting_list | n | waiting list | قائمة انتظار | die Warteliste, Wartelisten | de wachtlijst, wachtlijsten | väntelistan, väntelistor
referral | n | referral | تحويل لطبيب | die Überweisung, Überweisungen | de verwijzing, verwijzingen | remissen, remisser
appointment_medical | n | medical appointment | ميعاد عند الدكتور | der Arzttermin, Arzttermine | de doktersafspraak, doktersafspraken | läkartiden, läkartider
sick_note | n | sick note | شهادة مرضية | die Krankmeldung, Krankmeldungen | de ziekmelding, ziekmeldingen | sjukintyget, sjukintyg
sick_leave | n | sick leave | إجازة مرضية | der Krankenstand | het ziekteverlof | sjukskrivningen
health_insurance | n | health insurance | تأمين صحي | die Krankenversicherung, Krankenversicherungen | de ziektekostenverzekering, ziektekostenverzekeringen | sjukförsäkringen
physiotherapy | n | physiotherapy | علاج طبيعي | die Physiotherapie | de fysiotherapie | sjukgymnastiken
yoga | n | yoga | يوجا | das Yoga | de yoga | yogan
screen_time | n | screen time | وقت الشاشة | die Bildschirmzeit | de schermtijd | skärmtiden
work_life_balance | n | work-life balance | توازن بين الشغل والحياة | die Work-Life-Balance | de werk-privébalans | balansen mellan arbete och fritid
nutrition | n | nutrition | تغذية | die Ernährung | de voeding | näringen
sedentary | adj | sedentary | قليل الحركة | sitzend | zittend | stillasittande
posture | n | posture | وقفة الجسم | die Haltung, Haltungen | de houding, houdingen | hållningen, hållningar
overwhelmed | adj | overwhelmed | محاصر بالضغط | überfordert | overweldigd | överväldigad
clinic | n | clinic | عيادة | die Praxis, Praxen | de praktijk, praktijken | mottagningen, mottagningar
nurse | n | nurse | ممرض | die Krankenschwester, Krankenschwestern | de verpleegkundige, verpleegkundigen | sjuksköterskan, sjuksköterskor
hospital_ward | n | hospital ward | قسم في المستشفى | die Station, Stationen | de afdeling, afdelingen | avdelningen, avdelningar
operation_surgery | n | operation | عملية جراحية | die Operation, Operationen | de operatie, operaties | operationen, operationer
anaesthetic | n | anaesthetic | تخدير | die Narkose, Narkosen | de narcose, narcoses | narkosen, narkoser
bandage | n | bandage | رباط | der Verband, Verbände | het verband, verbanden | bandaget, bandage
crutch | n | crutch | عكاز | die Krücke, Krücken | de kruk, krukken | kryckan, kryckor
wheelchair | n | wheelchair | كرسي متحرك | der Rollstuhl, Rollstühle | de rolstoel, rolstoelen | rullstolen, rullstolar
blood_pressure | n | blood pressure | ضغط الدم | der Blutdruck | de bloeddruk | blodtrycket
heart_rate | n | heart rate | معدل ضربات القلب | die Herzfrequenz, Herzfrequenzen | de hartslag, hartslagen | pulsen, pulser
balanced_diet | n | balanced diet | أكل متوازن | die ausgewogene Ernährung | het evenwichtige dieet, evenwichtige diëten | den balanserade kosten
hydration | n | hydration | ترطيب | die Flüssigkeitszufuhr | de vochtinname | vätskeintaget
sleep_routine | n | sleep routine | روتين نوم | die Schlafroutine, Schlafroutinen | de slaaproutine, slaaproutines | sömnrutinen, sömnrutiner
stretch_v | v | to stretch | يمد جسمه | dehnen | strekken | stretcha
breathe | v | to breathe | يتنفس | atmen | ademen | andas
cope_with | v | to cope with | يتعامل مع | bewältigen | omgaan met | hantera
seek_help | v | to seek help | يطلب مساعدة | Hilfe suchen | hulp zoeken | söka hjälp
support_group | n | support group | مجموعة دعم | die Selbsthilfegruppe, Selbsthilfegruppen | de praatgroep, praatgroepen | stödgruppen, stödgrupper
medical_record | n | medical record | ملف طبي | die Patientenakte, Patientenakten | het medisch dossier, medische dossiers | patientjournalen, patientjournaler
waiting_room | n | waiting room | غرفة انتظار | das Wartezimmer, Wartezimmer | de wachtkamer, wachtkamers | väntrummet, väntrum
painkiller | n | painkiller | مسكن | das Schmerzmittel, Schmerzmittel | de pijnstiller, pijnstillers | ett smärtstillande medel, smärtstillande medel 
cough | n | cough | كحة | der Husten | de hoest | hostan
fever | n | fever | حمى | das Fieber | de koorts | febern
rash | n | rash | طفح جلدي | der Hautausschlag, Hautausschläge | de huiduitslag | hudutslaget, hudutslag
sprain | v | to sprain | يلوي مفصل | verstauchen | verstuiken | stuka
bruise | n | bruise | كدمة | der blaue Fleck, blaue Flecken | de blauwe plek, blauwe plekken | blåmärket, blåmärken
injection | n | injection | حقنة | die Spritze, Spritzen | de injectie, injecties | sprutan, sprutor
health_check | n | health check | فحص صحي | die Vorsorge, Vorsorgen | de gezondheidscheck, gezondheidschecks | hälsokontrollen, hälsokontroller
plaster | n | plaster | بلاستر | das Pflaster, Pflaster | de pleister, pleisters | plåstret, plåster
""",
        "sentences": """
He must be very stressed. | أكيد عنده ضغط جامد. | Er muss sehr gestresst sein. | Hij moet erg gestrest zijn. | Han måste vara mycket stressad.
Therapy can help with anxiety. | العلاج النفسي ممكن يساعد في القلق. | Eine Therapie kann bei Angst helfen. | Therapie kan helpen bij angst. | Terapi kan hjälpa mot ångest.
She is said to have a lot of self-confidence. | بيقولوا عندها ثقة بالنفس كبيرة. | Sie soll viel Selbstvertrauen haben. | Ze schijnt veel zelfvertrouwen te hebben. | Hon lär ha mycket självförtroende.
He could not sleep for a week and went to the doctor. | ما قدرش ينام أسبوع وراح للدكتور. | Er konnte eine Woche nicht schlafen und ging zum Arzt. | Hij kon een week niet slapen en ging naar de dokter. | Han kunde inte sova på en vecka och gick till läkaren.
The therapy helped her cope with the pressure at work. | العلاج ساعدها تتعامل مع ضغط الشغل. | Die Therapie half ihr, mit dem Druck bei der Arbeit umzugehen. | De therapie hielp haar om te gaan met de druk op het werk. | Terapin hjälpte henne att hantera pressen på jobbet.
Burnout is not laziness, it is exhaustion. | الاحتراق النفسي مش كسل، ده إنهاك. | Burnout ist keine Faulheit, sondern Erschöpfung. | Burn-out is geen luiheid, maar uitputting. | Utbrändhet är inte lathet, det är utmattning.
The waiting list for a place is six months. | قائمة الانتظار لمكان ست شهور. | Die Warteliste für einen Platz ist sechs Monate lang. | De wachtlijst voor een plek is zes maanden. | Väntelistan för en plats är sex månader.
He takes a painkiller but no prescription. | بياخد مسكن بس من غير روشتة. | Er nimmt ein Schmerzmittel, aber kein Rezept. | Hij neemt een pijnstiller, maar geen recept. | Han tar ett smärtstillande medel men inget recept.
Tiredness is a symptom, not an illness. | التعب عرض، مش مرض. | Müdigkeit ist ein Symptom, keine Krankheit. | Vermoeidheid is een symptoom, geen ziekte. | Trötthet är ett symtom, ingen sjukdom.
Insomnia and a panic attack are a symptom of too much pressure. | الأرق ونوبة الهلع عرض لضغط زيادة. | Schlaflosigkeit und eine Panikattacke sind ein Symptom von zu viel Druck. | Slapeloosheid en een paniekaanval zijn een symptoom van te veel druk. | Sömnlöshet och en panikattack är ett symtom på för mycket press.
Meditation and mindfulness help her relax after work. | التأمل والانتباه للحظة بيساعدوها ترتاح بعد الشغل. | Meditation und Achtsamkeit helfen ihr, sich nach der Arbeit zu entspannen. | Meditatie en mindfulness helpen haar om na het werk te ontspannen. | Meditation och medveten närvaro hjälper henne att koppla av efter jobbet.
Burn-out and exhaustion are hard to cope with alone. | الاحتراق النفسي والإنهاك صعب تتعامل معاهم لوحدك. | Burn-out und Überlastung sind allein schwer zu bewältigen. | Burn-out en uitputting zijn moeilijk alleen te hanteren. | Utbrändhet och utmattning är svåra att hantera ensam.
Resilience shows in the behaviour of a depressed person. | الصلابة النفسية بتبان في تصرفات الشخص المكتئب. | Die Widerstandskraft zeigt sich im Verhalten eines deprimierten Menschen. | De veerkracht blijkt uit het gedrag van een neerslachtig mens. | Motståndskraften syns i beteendet hos en deprimerad människa.
""",
        "grammar": {
            "de": G(("Subjective use of modal verbs", "الاستخدام التقديري للأفعال الناقصة"),
                    ("Modal verbs can show how sure the speaker is:\n- muss: almost certain: Er muss gestresst sein.\n- dürfte: probable: Das dürfte stimmen.\n- kann/könnte: possible: Sie könnte krank sein.\n- soll: people say: Sie soll sehr reich sein.\n- will: he claims: Er will alles allein geschafft haben.\n\nFor the past: modal + participle + haben/sein: Er muss den Bus verpasst haben.",
                     "الأفعال الناقصة ممكن توضّح المتكلم متأكد قد إيه:\n- muss: متأكد تقريبًا: Er muss gestresst sein.\n- dürfte: غالبًا: Das dürfte stimmen.\n- kann/könnte: ممكن: Sie könnte krank sein.\n- soll: الناس بتقول: Sie soll sehr reich sein.\n- will: هو بيدّعي: Er will alles allein geschafft haben.\n\nللماضي: الفعل الناقص + Partizip + haben/sein: Er muss den Bus verpasst haben."),
                    [("Er ___ sehr gestresst sein. (almost certain)", "muss", "müssen"), ("Sie ___ viel Selbstvertrauen haben. (people say)", "soll", "sollen"),
                     ("Das ___ stimmen. (probable)", "dürfte", "dürfen"), ("Er muss den Bus verpasst ___.", "haben", "haben")]),
            "nl": G(("Modal verbs for probability", "الأفعال الناقصة للاحتمال"),
                    ("Dutch modals can also show how sure you are:\n- moet: almost certain: Hij moet erg gestrest zijn.\n- zal wel: probable: Dat zal wel kloppen.\n- kan/zou kunnen: possible: Ze zou ziek kunnen zijn.\n- zou: reportedly: Ze zou erg rijk zijn.\n- schijnen te: it seems: Ze schijnt veel zelfvertrouwen te hebben.",
                     "الأفعال الناقصة في الهولندي برضه بتوضّح إنت متأكد قد إيه:\n- moet: متأكد تقريبًا: Hij moet erg gestrest zijn.\n- zal wel: غالبًا: Dat zal wel kloppen.\n- kan/zou kunnen: ممكن: Ze zou ziek kunnen zijn.\n- zou: بيقولوا: Ze zou erg rijk zijn.\n- schijnen te: باين إن: Ze schijnt veel zelfvertrouwen te hebben."),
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
        "key": "u08",
        "pos": 11, "write_en": "a historical event from the point of view of someone who lived it", "write_ar": "حدث تاريخي من وجهة نظر حد عاشه",
        "words": """
history | n | history | تاريخ | die Geschichte | de geschiedenis | en historia
century | n | century | قرن | das Jahrhundert, Jahrhunderte | de eeuw, eeuwen | ett århundrade, århundraden
war | n | war | حرب | der Krieg, Kriege | de oorlog, oorlogen | ett krig, krig
peace | n | peace | سلام | der Frieden | de vrede | en fred
empire | n | empire | إمبراطورية | das Reich, Reiche | het rijk, rijken | ett rike, riken
king | n | king | ملك | der König, Könige | de koning, koningen | en kung, kungar
revolution | n | revolution | ثورة | die Revolution, Revolutionen | de revolutie, revoluties | en revolution, revolutioner
conquer | v | to conquer | يحتل | erobern | veroveren | erövra
flee | v | to flee | يهرب | fliehen | vluchten | fly
border | n | border | حدود | die Grenze, Grenzen | de grens, grenzen | en gräns, gränser
treaty | n | treaty | معاهدة | der Vertrag, Verträge | het verdrag, verdragen | fördraget, fördrag
alliance | n | alliance | تحالف | das Bündnis, Bündnisse | het bondgenootschap, bondgenootschappen | alliansen, allianser
monarchy | n | monarchy | ملكية | die Monarchie, Monarchien | de monarchie, monarchieën | monarkin, monarkier
republic | n | republic | جمهورية | die Republik, Republiken | de republiek, republieken | republiken, republiker
dictatorship | n | dictatorship | ديكتاتورية | die Diktatur, Diktaturen | de dictatuur, dictaturen | diktaturen, diktaturer
democracy | n | democracy | ديمقراطية | die Demokratie, Demokratien | de democratie, democratieën | demokratin, demokratier
independence | n | independence | استقلال | die Unabhängigkeit | de onafhankelijkheid | självständigheten
colony | n | colony | مستعمرة | die Kolonie, Kolonien | de kolonie, koloniën | kolonin, kolonier
dynasty | n | dynasty | سلالة حاكمة | die Dynastie, Dynastien | de dynastie, dynastieën | dynastin, dynastier
uprising | n | uprising | انتفاضة | der Aufstand, Aufstände | de opstand, opstanden | upproret, uppror
civil_war | n | civil war | حرب أهلية | der Bürgerkrieg, Bürgerkriege | de burgeroorlog, burgeroorlogen | inbördeskriget, inbördeskrig
liberation | n | liberation | تحرير | die Befreiung, Befreiungen | de bevrijding, bevrijdingen | befrielsen
occupation | n | occupation | احتلال | die Besatzung | de bezetting | ockupationen
surrender | v | to surrender | يستسلم | sich ergeben | zich overgeven | ge upp
truce | n | truce | هدنة | der Waffenstillstand, Waffenstillstände | het staakt-het-vuren | vapenvilan, vapenvilor
ideology | n | ideology | أيديولوجيا | die Ideologie, Ideologien | de ideologie, ideologieën | ideologin, ideologier
reform | n | reform | إصلاح | die Reform, Reformen | de hervorming, hervormingen | reformen, reformer
constitution | n | constitution | دستور | die Verfassung, Verfassungen | de grondwet, grondwetten | grundlagen, grundlagar
suffrage | n | right to vote | حق التصويت | das Wahlrecht | het kiesrecht | rösträtten
abolition | n | abolition | إلغاء | die Abschaffung, Abschaffungen | de afschaffing, afschaffingen | avskaffandet
industrialisation | n | industrialisation | تصنيع | die Industrialisierung | de industrialisatie | industrialiseringen
exile | n | exile | منفى | das Exil | de ballingschap | exilen
memorial | n | memorial | نصب تذكاري | das Denkmal, Denkmäler | het gedenkteken, gedenktekens | minnesmärket, minnesmärken
monument | n | monument | أثر | das Monument, Monumente | het monument, monumenten | monumentet, monument
excavation | n | excavation | حفريات | die Ausgrabung, Ausgrabungen | de opgraving, opgravingen | utgrävningen, utgrävningar
artefact | n | artefact | قطعة أثرية | der Fundgegenstand, Fundgegenstände | het artefact, artefacten | artefakten, artefakter
era | n | era | عصر | die Epoche, Epochen | het tijdperk, tijdperken | epoken, epoker
decade | n | decade | عقد | das Jahrzehnt, Jahrzehnte | het decennium, decennia | decenniet, decennier
postwar | adj | post-war | بعد الحرب | Nachkriegs- | naoorlogs | efterkrigstida
legacy | n | legacy | إرث | das Vermächtnis, Vermächtnisse | de erfenis, erfenissen | arvet
anniversary | n | anniversary | ذكرى سنوية | der Jahrestag, Jahrestage | de verjaardag, verjaardagen | årsdagen, årsdagar
commemorate | v | to commemorate | يحيي ذكرى | gedenken | herdenken | högtidlighålla
treaty_sign | v | to sign a treaty | يوقّع معاهدة | einen Vertrag unterzeichnen | een verdrag ondertekenen | underteckna ett fördrag
border_dispute | n | border dispute | نزاع حدود | der Grenzstreit, Grenzstreiten | het grensgeschil, grensgeschillen | gränstvisten, gränstvister
migration_wave | n | wave of migration | موجة هجرة | die Migrationswelle, Migrationswellen | de migratiegolf, migratiegolven | migrationsvågen, migrationsvågor
refugee_camp | n | refugee camp | مخيم لاجئين | das Flüchtlingslager, Flüchtlingslager | het vluchtelingenkamp, vluchtelingenkampen | flyktinglägret, flyktingläger
wartime | n | wartime | وقت الحرب | die Kriegszeit | de oorlogstijd | krigstiden
rebellion | n | rebellion | تمرد | die Rebellion, Rebellionen | de opstand, opstanden | revolten, revolter
coup | n | coup | انقلاب | der Staatsstreich, Staatsstreiche | de staatsgreep, staatsgrepen | statskuppen, statskupper
ancient | adj | ancient | قديم جداً | antik | antiek | antik
medieval | adj | medieval | من العصور الوسطى | mittelalterlich | middeleeuws | medeltida
royal_court | n | royal court | بلاط ملكي | der Hof, Höfe | het hof, hoven | hovet, hov
noble | adj | noble | نبيل | adlig | adellijk | adlig
peasant | n | peasant | فلاح | der Bauer, Bauern | de boer, boeren | en bonde, bönder 
merchant_hist | n | merchant | تاجر | der Händler, Händler | de handelaar, handelaars | handelsmannen, handelsmän
guild | n | guild | نقابة حرفيين | die Zunft, Zünfte | het gilde, gilden | skrået, skrå
plague | n | plague | طاعون | die Pest | de pest | pesten
famine | n | famine | مجاعة | die Hungersnot, Hungersnöte | de hongersnood, hongersnoden | hungersnöden, hungersnöder
conquest | n | conquest | فتح | die Eroberung, Eroberungen | de verovering, veroveringen | erövringen, erövringar
peace_treaty | n | peace treaty | معاهدة سلام | der Friedensvertrag, Friedensverträge | het vredesverdrag, vredesverdragen | fredsavtalet, fredsavtal
chronicle | n | chronicle | سجل تاريخي | die Chronik, Chroniken | de kroniek, kronieken | krönikan, krönikor
inscription | n | inscription | نقش | die Inschrift, Inschriften | het opschrift, opschriften | inskriften, inskrifter
ruins | n | ruins | أطلال | die Ruine, Ruinen | de ruïne, ruïnes | ruinerna, ruiner
castle | n | castle | قلعة | die Burg, Burgen | het kasteel, kastelen | slottet, slott
canal_hist | n | canal | ترعة | der Kanal, Kanäle | het kanaal, kanalen | kanalen, kanaler
railway_hist | n | railway | سكة حديد | die Eisenbahn, Eisenbahnen | de spoorweg, spoorwegen | järnvägen, järnvägar
labour_movement | n | labour movement | حركة عمالية | die Arbeiterbewegung, Arbeiterbewegungen | de arbeidersbeweging, arbeidersbewegingen | arbetarrörelsen, arbetarrörelser
trench | n | trench | خندق | der Graben, Gräben | de loopgraaf, loopgraven | skyttegraven, skyttegravar
war_effort | n | war effort | مجهود حربي | die Kriegsanstrengung, Kriegsanstrengungen | de oorlogsinspanning, oorlogsinspanningen | krigsansträngningen, krigsansträngningar
excavate | v | to excavate | يحفر أثرياً | ausgraben | opgraven | gräva ut
ancient_ruins | n | ancient ruins | أطلال قديمة | die antike Ruine, antike Ruinen | de antieke ruïne, antieke ruïnes | en antik ruin, antika ruiner 
kingdom | n | kingdom | مملكة | das Königreich, Königreiche | het koninkrijk, koninkrijken | kungariket, kungariken
emperor | n | emperor | إمبراطور | der Kaiser, Kaiser | de keizer, keizers | kejsaren, kejsare
noble_family | n | noble family | عيلة أرستقراطية | das Adelsgeschlecht, Adelsgeschlechter | het adellijke geslacht, adellijke geslachten | adelsätten, adelsätter
tax_record | n | tax record | سجل ضريبي | die Steuerakte, Steuerakten | het belastingdossier, belastingdossiers | skattehandlingen, skattehandlingar
census | n | census | تعداد سكاني | die Volkszählung, Volkszählungen | de volkstelling, volkstellingen | folkräkningen, folkräkningar
border_change | n | border change | تغيير حدود | die Grenzverschiebung, Grenzverschiebungen | de grensverschuiving, grensverschuivingen | gränsförändringen, gränsförändringar
old_map | n | old map | خريطة قديمة | die alte Karte, alte Karten | de oude kaart, oude kaarten | en gammal karta, gamla kartor 
""",
        "sentences": """
In the last century there was a long war. | في القرن اللي فات كان فيه حرب طويلة. | Im letzten Jahrhundert gab es einen langen Krieg. | In de vorige eeuw was er een lange oorlog. | Under förra århundradet var det ett långt krig.
Many people fled across the border. | ناس كتير هربوا عبر الحدود. | Viele Menschen flohen über die Grenze. | Veel mensen vluchtten over de grens. | Många människor flydde över gränsen.
After the revolution the king was gone. | بعد الثورة الملك كان مشي. | Nach der Revolution war der König weg. | Na de revolutie was de koning weg. | Efter revolutionen var kungen borta.
The treaty was signed after ten years of war. | المعاهدة اتوقعت بعد عشر سنين حرب. | Der Vertrag wurde nach zehn Jahren Krieg unterzeichnet. | Het verdrag werd ondertekend na tien jaar oorlog. | Fördraget undertecknades efter tio års krig.
The exhibition shows objects from the excavation. | المعرض بيعرض قطع من الحفريات. | Die Ausstellung zeigt Funde aus der Ausgrabung. | De tentoonstelling toont vondsten uit de opgraving. | Utställningen visar föremål från utgrävningen.
Nobody commemorated the anniversary for years. | محدش كان بيحيي الذكرى لسنين. | Jahrelang gedachte niemand des Jahrestags. | Jarenlang herdacht niemand de verjaardag. | I flera år högtidlighöll ingen årsdagen.
The census of 1900 lists her family in the village. | تعداد ١٩٠٠ بيسجل عيلتها في القرية. | Die Volkszählung von 1900 führt ihre Familie im Dorf auf. | De volkstelling van 1900 vermeldt haar familie in het dorp. | Folkräkningen 1900 listar hennes familj i byn.
He wrote about the war from exile. | كتب عن الحرب من المنفى. | Er schrieb aus dem Exil über den Krieg. | Hij schreef vanuit ballingschap over de oorlog. | Han skrev om kriget från exilen.
In a democracy elections decide, not families. | في الديمقراطية الانتخابات هي اللي بتقرر، مش العيلات. | In einer Demokratie entscheiden Wahlen, nicht Familien. | In een democratie beslissen verkiezingen, niet families. | I en demokrati avgör val, inte familjer.
Dictatorship, democracy and republic are three different orders. | الديكتاتورية والديمقراطية والجمهورية تلات أنظمة مختلفة. | Diktatur, Demokratie und Republik sind drei verschiedene Ordnungen. | Dictatuur, democratie en republiek zijn drie verschillende ordes. | Diktatur, demokrati och republik är tre olika ordningar.
The monarchy and the dynasty held the empire together. | الملكية والسلالة الحاكمة حافظوا على الإمبراطورية. | Die Monarchie und die Dynastie hielten das Reich zusammen. | De monarchie en de dynastie hielden het rijk bij elkaar. | Monarkin och dynastin höll riket samman.
During the uprising many people had to flee the civil war. | وقت الانتفاضة ناس كتير اضطروا يهربوا من الحرب الأهلية. | Während des Aufstands mussten viele Menschen vor dem Bürgerkrieg fliehen. | Tijdens de opstand moesten veel mensen vluchten voor de burgeroorlog. | Under upproret måste många människor fly undan inbördeskriget.
The colony was conquered, and the alliance broke. | المستعمرة اتفتحت، والتحالف اتكسر. | Die Kolonie wurde erobert, und das Bündnis zerbrach. | De kolonie werd veroverd en het bondgenootschap brak. | Kolonin erövrades och alliansen bröt samman.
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
        "key": "u09",
        "pos": 12, "write_en": "a book, film or poem that moved you", "write_ar": "كتاب أو فيلم أو قصيدة أثرت فيك",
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
genre_lit | n | genre | نوع فني | die Gattung, Gattungen | het genre, genres | genren, genrer
symbolism | n | symbolism | رمزية | die Symbolik | de symboliek | symboliken
verse | n | verse | بيت شعر | der Vers, Verse | het vers, verzen | versen, verser
stanza | n | stanza | مقطع شعري | die Strophe, Strophen | het couplet, coupletten | strofen, strofer
rhyme | n | rhyme | قافية | der Reim, Reime | het rijm | rimmet, rim
essay | n | essay | مقال أدبي | der Essay, Essays | het essay, essays | essän, essäer
short_story | n | short story | قصة قصيرة | die Kurzgeschichte, Kurzgeschichten | het kort verhaal, korte verhalen | novellen, noveller
biography | n | biography | سيرة شخصية | die Biografie, Biografien | de biografie, biografieën | biografin, biografier
autobiography | n | autobiography | سيرة ذاتية | die Autobiografie, Autobiografien | de autobiografie, autobiografieën | självbiografin, självbiografier
fiction | n | fiction | خيال أدبي | die Belletristik | de fictie | skönlitteraturen
non_fiction | n | non-fiction | غير خيالي | das Sachbuch, Sachbücher | de non-fictie | facklitteraturen
manuscript | n | manuscript | مخطوطة | das Manuskript, Manuskripte | het manuscript, manuscripten | manuskriptet, manuskript
publisher | n | publisher | ناشر | der Verlag, Verlage | de uitgever, uitgevers | förlaget, förlag
edition | n | edition | طبعة | die Auflage, Auflagen | de druk, drukken | upplagan, upplagor
translation | n | translation | ترجمة | die Übersetzung, Übersetzungen | de vertaling, vertalingen | översättningen, översättningar
translator | n | translator | مترجم | der Übersetzer, Übersetzer | de vertaler, vertalers | översättaren, översättare
review_n | n | review | مراجعة | die Rezension, Rezensionen | de recensie, recensies | recensionen, recensioner
critic | n | critic | ناقد | der Kritiker, Kritiker | de criticus, critici | kritikern, kritiker
award_lit | n | award | جايزة | der Preis, Preise | de prijs, prijzen | priset, priser
protagonist | n | protagonist | بطل العمل | die Hauptfigur, Hauptfiguren | de hoofdpersoon, hoofdpersonen | huvudpersonen, huvudpersoner
theme_lit | n | theme | فكرة رئيسية | das Thema, Themen | het thema, thema's | temat, teman
tone_n | n | tone | نبرة | der Ton, Töne | de toon, tonen | tonen, toner
imagery | n | imagery | صور بلاغية | die Bildsprache | de beeldspraak | bildspråket
sarcasm | n | sarcasm | تهكم | der Sarkasmus | het sarcasme | sarkasmen
allusion | n | allusion | تلميح أدبي | die Anspielung, Anspielungen | de toespeling, toespelingen | anspelningen, anspelningar
foreshadow | v | to foreshadow | يمهد لحدث | vorausdeuten | vooruitwijzen | förebåda
interpret | v | to interpret | يفسّر | interpretieren | interpreteren | tolka
adapt_film | v | to adapt | يقتبس للسينما | verfilmen | verfilmen | filmatisera
screenplay | n | screenplay | سيناريو | das Drehbuch, Drehbücher | het scenario, scenario's | filmmanuset, filmmanus
performance | n | performance | عرض مسرحي | die Aufführung, Aufführungen | de voorstelling, voorstellingen | föreställningen, föreställningar
rehearsal | n | rehearsal | بروفة | die Probe, Proben | de repetitie, repetities | repetitionen, repetitioner
exhibit_n | v | to exhibit | يعرض | ausstellen | tentoonstellen | ställa ut
gallery | n | gallery | جاليري | die Galerie, Galerien | de galerie, galeries | galleriet, gallerier
sculpture | n | sculpture | تمثال | die Skulptur, Skulpturen | het beeldhouwwerk, beeldhouwwerken | skulpturen, skulpturer
portrait | n | portrait | صورة شخصية | das Porträt, Porträts | het portret, portretten | porträttet, porträtt
chapter | n | chapter | فصل | das Kapitel, Kapitel | het hoofdstuk, hoofdstukken | kapitlet, kapitel
preface | n | preface | مقدمة كتاب | das Vorwort, Vorworte | het voorwoord, voorwoorden | förordet, förord
epilogue | n | epilogue | خاتمة | der Epilog, Epiloge | de epiloog, epilogen | epilogen, epiloger
volume_book | n | volume | مجلد | der Band, Bände | de band, banden | bandet, band
hardcover | n | hardcover | غلاف مقوى | der Hardcoverband, Hardcoverbände | de hardcover, hardcovers | en inbunden bok, inbundna böcker 
audiobook | n | audiobook | كتاب صوتي | das Hörbuch, Hörbücher | het luisterboek, luisterboeken | ljudboken, ljudböcker
bookshop | n | bookshop | مكتبة بيع كتب | die Buchhandlung, Buchhandlungen | de boekhandel, boekhandels | bokhandeln, bokhandlar
librarian | n | librarian | أمين مكتبة | der Bibliothekar, Bibliothekare | de bibliothecaris, bibliothecarissen | bibliotekarien, bibliotekarier
reading_club | n | reading club | نادي قراءة | der Lesekreis, Lesekreise | de leesclub, leesclubs | läsecirkeln, läsecirklar
quotation | n | quotation | اقتباس | das Zitat, Zitate | het citaat, citaten | citatet, citat
metre_poetry | n | metre | وزن شعري | das Versmaß, Versmaße | het metrum, metra | versmåttet, versmått
prose | n | prose | نثر | die Prosa | het proza | prosan
drama_n | n | drama | دراما | das Drama, Dramen | het drama, drama's | dramat, dramer
tragedy | n | tragedy | مأساة | die Tragödie, Tragödien | de tragedie, tragedies | tragedin, tragedier
comedy | n | comedy | كوميديا | die Komödie, Komödien | de komedie, komedies | komedin, komedier
thriller | n | thriller | إثارة | der Thriller, Thriller | de thriller, thrillers | thrillern, thrillers
illustration | n | illustration | رسم توضيحي | die Illustration, Illustrationen | de illustratie, illustraties | illustrationen, illustrationer
book_cover | n | cover | غلاف | der Umschlag, Umschläge | de omslag, omslagen | omslaget, omslag
book_fair | n | book fair | معرض كتاب | die Buchmesse, Buchmessen | de boekenbeurs, boekenbeurzen | bokmässan, bokmässor
review_book | v | to review a book | يكتب مراجعة | rezensieren | recenseren | recensera
poem_recite | v | to recite | يلقي قصيدة | vortragen | voordragen | recitera
stanza_break | n | line break | كسر سطر | der Zeilenumbruch, Zeilenumbrüche | de regelafbreking, regelafbrekingen | radbrytningen, radbrytningar
index_book | n | index | فهرس | das Register, Register | het register, registers | registret, register
bookmark | n | bookmark | فاصل كتاب | das Lesezeichen, Lesezeichen | de bladwijzer, bladwijzers | bokmärket, bokmärken
paperback | n | paperback | كتاب جيب | das Taschenbuch, Taschenbücher | het paperback, paperbacks | pocketboken, pocketböcker
shelf | n | shelf | رف | das Regal, Regale | de plank, planken | hyllan, hyllor
author_sign | v | to sign copies | يوقّع نسخ | signieren | signeren | signera
reading_lamp | n | reading lamp | لمبة قراءة | die Leselampe, Leselampen | de leeslamp, leeslampen | läslampan, läslampor
""",
        "sentences": """
The author published her first novel last year. | المؤلفة نشرت أول رواية ليها السنة اللي فاتت. | Die Autorin veröffentlichte letztes Jahr ihren ersten Roman. | De auteur publiceerde vorig jaar haar eerste roman. | Författaren publicerade sin första roman förra året.
The poem describes a sad character. | القصيدة بتوصف شخصية حزينة. | Das Gedicht beschreibt eine traurige Figur. | Het gedicht beschrijft een droevig personage. | Dikten beskriver en ledsen karaktär.
This painting is a masterpiece. | اللوحة دي تحفة فنية. | Dieses Bild ist ein Meisterwerk. | Dit schilderij is een meesterwerk. | Den här målningen är ett mästerverk.
The novel has three narrators and no chapters. | الرواية فيها تلات رواة ومفيش فصول. | Der Roman hat drei Erzähler und keine Kapitel. | De roman heeft drie vertellers en geen hoofdstukken. | Romanen har tre berättare och inga kapitel.
The translator kept the rhythm of the original. | المترجم حافظ على إيقاع الأصل. | Der Übersetzer bewahrte den Rhythmus des Originals. | De vertaler behield het ritme van het origineel. | Översättaren behöll originalets rytm.
The critic praised the imagery, not the plot. | الناقد مدح الصور البلاغية مش الحبكة. | Der Kritiker lobte die Bildsprache, nicht die Handlung. | De criticus prees de beeldspraak, niet de verhaallijn. | Kritikern berömde bildspråket, inte handlingen.
She read the whole book in two evenings. | قرأت الكتاب كله في ليلتين. | Sie las das ganze Buch an zwei Abenden. | Ze las het hele boek in twee avonden. | Hon läste hela boken på två kvällar.
The theatre put on a new production of the play. | المسرح قدّم عرض جديد للمسرحية. | Das Theater brachte eine neue Aufführung des Stücks. | Het theater bracht een nieuwe voorstelling van het stuk. | Teatern satte upp en ny föreställning av pjäsen.
The short story ends with an open question. | القصة القصيرة بتخلص بسؤال مفتوح. | Die Kurzgeschichte endet mit einer offenen Frage. | Het korte verhaal eindigt met een open vraag. | Novellen slutar med en öppen fråga.
The short story has no rhyme. It is built from four stanzas, each one a single image. | القصة القصيرة مفيش فيها قافية. مبنية من أربع مقاطع، كل مقطع صورة واحدة. | Die Kurzgeschichte hat keinen Reim. Sie besteht aus vier Strophen, jede ein einziges Bild. | Het korte verhaal heeft geen rijm. Het bestaat uit vier coupletten, elk één beeld. | Novellen har ingen rim. Den består av fyra strofer, var och en en enda bild.
He describes the symbolism of every verse. | بيوصف رمزية كل بيت. | Er beschreibt die Symbolik jedes Verses. | Hij beschrijft de symboliek van elk vers. | Han beskriver symboliken i varje vers.
The autobiography reads better than the non-fiction book. The fiction on the same shelf, though, is almost unreadable. | السيرة الذاتية أحلى من كتاب المعرفة. أما الخيال اللي على نفس الرف فتقريبًا مش مقروء. | Die Autobiografie liest sich besser als das Sachbuch. Die Belletristik im selben Regal ist dagegen fast unlesbar. | De autobiografie leest beter dan het non-fictieboek. De fictie in dezelfde kast is daarentegen bijna onleesbaar. | Självbiografin läser bättre än fackboken. Skönlitteraturen i samma hylla är däremot nästan oläslig.
The exhibition is imaginative, but some captions are unreadable. | المعرض خياله واسع، بس بعض التعليقات مش مقروءة. | Die Ausstellung ist fantasievoll, aber einige Bildunterschriften sind unlesbar. | De tentoonstelling is fantasierijk, maar sommige bijschriften zijn onleesbaar. | Utställningen är fantasifull men några bildtexter är oläsliga.
The first verse sets the tone of the theme. The sarcasm in it is an allusion to the performance everyone had seen. | أول بيت بيحدد نبرة الفكرة. والتهكم اللي جواه تلميح للعرض اللي كلهم شافوه. | Der erste Vers setzt den Ton des Themas. Der Sarkasmus darin ist eine Anspielung auf die Aufführung, die alle gesehen hatten. | Het eerste vers zet de toon van het thema. Het sarcasme erin is een toespeling op de voorstelling die iedereen had gezien. | Den första versen sätter tonen för temat. Sarkasmen i den är en anspelning på föreställningen som alla hade sett.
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
        "key": "u10",
        "pos": 7, "write_en": "a problem with a landlord or a company and how you solved it", "write_ar": "مشكلة مع صاحب سكن أو شركة وحليتها إزاي",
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
contract_legal | n | contract | عقد | der Vertrag, Verträge | het contract, contracten | avtalet, avtal
clause | n | clause | بند | die Klausel, Klauseln | de clausule, clausules | klausulen, klausuler
breach | n | breach of contract | إخلال بالعقد | die Vertragsverletzung, Vertragsverletzungen | de contractbreuk | avtalsbrottet, avtalsbrott
compensation | n | compensation | تعويض | die Entschädigung, Entschädigungen | de schadevergoeding, schadevergoedingen | ersättningen, ersättningar
liability_legal | n | liability | مسؤولية قانونية | die Haftung | de aansprakelijkheid | ansvarsskyldigheten
warranty | n | warranty | ضمان | die Garantie, Garantien | de garantie, garanties | garantin, garantier
refund | n | refund | استرداد فلوس | die Rückerstattung, Rückerstattungen | de terugbetaling, terugbetalingen | återbetalningen, återbetalningar
receipt_n | n | receipt | إيصال | die Quittung, Quittungen | de bon, bonnen | kvittot, kvitton
invoice_n | n | invoice | فاتورة | die Rechnung, Rechnungen | de factuur, facturen | fakturan, fakturor
terms_conditions | n | terms and conditions | شروط وأحكام | die Geschäftsbedingungen | de algemene voorwaarden | villkoren
cancel_policy | n | cancellation policy | سياسة الإلغاء | die Stornobedingungen | het annuleringsbeleid | avbokningsvillkoren
deadline_legal | n | notice period | مدة إشعار | die Kündigungsfrist, Kündigungsfristen | de opzegtermijn, opzegtermijnen | uppsägningstiden, uppsägningstider
eviction | n | eviction | طرد من السكن | die Kündigung der Wohnung | de uitzetting, uitzettingen | vräkningen, vräkningar
deposit_rent | n | deposit | تأمين | die Kaution, Kautionen | de borg, borgen | depositionen, depositioner
utility_bill | n | utility bill | فاتورة مرافق | die Nebenkostenabrechnung, Nebenkostenabrechnungen | de energierekening, energierekeningen | elräkningen, elräkningar
insurance_policy | n | insurance policy | بوليصة تأمين | die Versicherungspolice, Versicherungspolicen | de verzekeringspolis, verzekeringspolissen | försäkringsbrevet, försäkringsbrev
claim_insurance | v | to file a claim | يقدم مطالبة | einen Anspruch geltend machen | een claim indienen | göra anspråk
consumer_ombudsman | n | ombudsman | جهة شكاوى | der Ombudsmann, Ombudsmänner | de ombudsman, ombudsmannen | ombudsmannen, ombudsmän
lawsuit | n | lawsuit | قضية | die Klage, Klagen | de rechtszaak, rechtszaken | stämningen, stämningar
settlement | n | settlement | تسوية | der Vergleich, Vergleiche | de schikking, schikkingen | förlikningen, förlikningar
witness_statement | n | witness statement | إفادة شاهد | die Zeugenaussage, Zeugenaussagen | de getuigenverklaring, getuigenverklaringen | vittnesmålet, vittnesmål
evidence_court | n | evidence in court | دليل في المحكمة | das Beweismittel, Beweismittel | het bewijsstuk, bewijsstukken | bevisningen, bevisningar
hearing | n | hearing | جلسة | die Anhörung, Anhörungen | de hoorzitting, hoorzittingen | förhandlingen, förhandlingar
appeal | n | appeal | استئناف | die Berufung, Berufungen | het hoger beroep | överklagandet, överklaganden
verdict | n | verdict | حكم | das Urteil, Urteile | de uitspraak, uitspraken | domen, domar
penalty | n | penalty | غرامة | die Strafe, Strafen | de boete, boetes | böterna, böter
liable | adj | liable | مسؤول قانونياً | haftbar | aansprakelijk | ansvarig
binding | adj | binding | ملزم | verbindlich | bindend | bindande
void | adj | void | لاغي | ungültig | ongeldig | ogiltig
notify | v | to notify | يبلّغ | benachrichtigen | inlichten | meddela
dispute | n | dispute | نزاع | der Streit, Streiten | het geschil, geschillen | tvisten, tvister
mediation | n | mediation | وساطة | die Vermittlung, Vermittlungen | de bemiddeling, bemiddelingen | medlingen, medlingar
arbitration | n | arbitration | تحكيم | das Schiedsverfahren, Schiedsverfahren | de arbitrage | skiljeförfarandet
comply | v | to comply | يلتزم | einhalten | naleven | följa
regulation_n | n | regulation | لائحة | die Verordnung, Verordnungen | de verordening, verordeningen | förordningen, förordningar
fine_payment | n | fine | غرامة مالية | das Bußgeld, Bußgelder | de geldboete, geldboetes | bötesbeloppet, bötesbelopp
deadline_response | n | response deadline | ميعاد الرد | die Antwortfrist, Antwortfristen | de reactietermijn, reactietermijnen | svarstiden, svarstider
landlord_dispute | n | tenancy dispute | نزاع مع صاحب السكن | der Mietstreit, Mietstreiten | het huurgeschil, huurgeschillen | hyrestvisten, hyrestvister
sublet | v | to sublet | يؤجّر من الباطن | untervermieten | onderverhuren | hyra ut i andra hand
inspection | n | inspection | معاينة | die Besichtigung, Besichtigungen | de inspectie, inspecties | inspektionen, inspektioner
document_legal | n | document | مستند | das Dokument, Dokumente | het document, documenten | dokumentet, dokument
signature | n | signature | توقيع | die Unterschrift, Unterschriften | de handtekening, handtekeningen | underskriften, underskrifter
notary | n | notary | موثق | der Notar, Notare | de notaris, notarissen | notarien, notarier
power_of_attorney | n | power of attorney | توكيل | die Vollmacht, Vollmachten | de volmacht, volmachten | fullmakten, fullmakter
certified_copy | n | certified copy | نسخة مصدقة | die beglaubigte Kopie, beglaubigte Kopien | de gewaarmerkte kopie, gewaarmerkte kopieën | en bestyrkt kopia, bestyrkta kopior 
residence_permit | n | residence permit | إقامة | die Aufenthaltserlaubnis, Aufenthaltserlaubnisse | de verblijfsvergunning, verblijfsvergunningen | uppehållstillståndet, uppehållstillstånd
registration | n | registration | تسجيل | die Anmeldung, Anmeldungen | de inschrijving, inschrijvingen | registreringen, registreringar
application_form_off | n | application form | استمارة | das Formular, Formulare | het formulier, formulieren | blanketten, blanketter
supporting_document | n | supporting document | مستند داعم | die Unterlage, Unterlagen | het bewijsstuk, bewijsstukken | underlaget, underlag
processing_fee | n | processing fee | رسوم إدارية | die Bearbeitungsgebühr, Bearbeitungsgebühren | de administratiekosten | expeditionsavgiften, expeditionsavgifter
deadline_application | n | application deadline | آخر ميعاد للتقديم | die Antragsfrist, Antragsfristen | de aanvraagtermijn, aanvraagtermijnen | ansökningstiden, ansökningstider
rejection | n | rejection | رفض طلب | die Ablehnung, Ablehnungen | de afwijzing, afwijzingen | avslaget, avslag
appeal_decision | v | to appeal | يستأنف | Widerspruch einlegen | bezwaar maken | överklaga
authority_office | n | authority | جهة رسمية | die Behörde, Behörden | de instantie, instanties | myndigheten, myndigheter
civil_servant | n | civil servant | موظف حكومي | der Beamte, Beamten | de ambtenaar, ambtenaren | tjänstemannen, tjänstemän
counter_office | n | service counter | شباك | der Schalter, Schalter | het loket, loketten | luckan, luckor
queue_n | n | queue | طابور | die Warteschlange, Warteschlangen | de wachtrij, wachtrijen | kön, köer
stamp_n | n | stamp | ختم | der Stempel, Stempel | de stempel, stempels | stämpeln, stämplar
deadline_extension | n | extension | تمديد | die Fristverlängerung, Fristverlängerungen | de verlenging, verlengingen | förlängningen, förlängningar
violation | n | violation | مخالفة | der Verstoß, Verstöße | de overtreding, overtredingen | överträdelsen, överträdelser
legal_aid | n | legal aid | مساعدة قانونية | die Rechtsberatung | de rechtsbijstand | rättshjälpen
settle_dispute | v | to settle | يسوي | beilegen | schikken | bilägga
contractor | n | contractor | مقاول | der Handwerker, Handwerker | de aannemer, aannemers | hantverkaren, hantverkare
repair_job | n | repair job | إصلاح | die Reparatur, Reparaturen | de reparatie, reparaties | reparationen, reparationer
estimate_n | n | cost estimate | تقدير تكلفة | der Kostenvoranschlag, Kostenvoranschläge | de prijsopgave, prijsopgaven | kostnadsförslaget, kostnadsförslag
mould | n | mould | عفن | der Schimmel | de schimmel | möglet
leak_n | n | leak | تسريب | das Leck, Lecks | het lek, lekken | läckan, läckor
heating_failure | n | heating failure | عطل تدفئة | der Heizungsausfall, Heizungsausfälle | de verwarmingsstoring, verwarmingsstoringen | värmefel, värmefel
deposit_return | n | return of deposit | رد التأمين | die Kautionsrückzahlung | de borgteruggave | depositionens återbetalning
notice_letter | n | notice letter | خطاب إخطار | das Kündigungsschreiben, Kündigungsschreiben | de opzeggingsbrief, opzeggingsbrieven | uppsägelsebrevet, uppsägelsebrev
keys_handover | n | key handover | تسليم مفاتيح | die Schlüsselübergabe, Schlüsselübergaben | de sleuteloverdracht, sleuteloverdrachten | nyckelöverlämningen
""",
        "sentences": """
Despite the rain the court case took place. | رغم المطر القضية اتعملت. | Trotz des Regens fand die Verhandlung statt. | Ondanks de regen vond de rechtszaak plaats. | Trots regnet hölls rättegången.
Due to the noise I made a complaint. | بسبب الدوشة قدمت شكوى. | Aufgrund des Lärms habe ich eine Beschwerde eingereicht. | Wegens het lawaai heb ik een klacht ingediend. | Till följd av oväsendet lämnade jag in ett klagomål.
Every tenant has rights and obligations. | كل ساكن ليه حقوق وعليه واجبات. | Jeder Mieter hat Rechte und Pflichten. | Elke huurder heeft rechten en plichten. | Varje hyresgäst har rättigheter och skyldigheter.
The landlord kept the deposit without a reason. | صاحب السكن خد التأمين من غير سبب. | Der Vermieter behielt die Kaution ohne Grund. | De verhuurder hield de borg zonder reden. | Hyresvärden behöll depositionen utan skäl.
The contract has a notice period of three months. | العقد فيه مدة إشعار تلات شهور. | Der Vertrag hat eine Kündigungsfrist von drei Monaten. | Het contract heeft een opzegtermijn van drie maanden. | Avtalet har en uppsägningstid på tre månader.
She filed a complaint and got a refund. | عملت شكوى وخدت فلوسها. | Sie reichte eine Beschwerde ein und bekam ihr Geld zurück. | Ze diende een klacht in en kreeg haar geld terug. | Hon lämnade in ett klagomål och fick pengarna tillbaka.
The terms and conditions are hard to read. | الشروط والأحكام صعب تتقري. | Die Geschäftsbedingungen sind schwer zu lesen. | De algemene voorwaarden zijn moeilijk te lezen. | Villkoren är svåra att läsa.
An ombudsman can help before you go to court. | جهة الشكاوى بتساعد قبل ما تروح المحكمة. | Ein Ombudsmann kann helfen, bevor man vor Gericht geht. | Een ombudsman kan helpen voordat je naar de rechter gaat. | En ombudsman kan hjälpa innan man går till domstol.
The offer is only binding for two weeks. | العرض ملزم أسبوعين بس. | Das Angebot ist nur zwei Wochen verbindlich. | Het aanbod is maar twee weken bindend. | Erbjudandet är bara bindande i två veckor.
One clause in the contract is binding, another is void. | بند في العقد ملزم، والتاني لاغي. | Eine Klausel im Vertrag ist verbindlich, eine andere ist ungültig. | Eén clausule in het contract is bindend, een andere is ongeldig. | En klausul i avtalet är bindande, en annan är ogiltig.
The breach led to a lawsuit, and the witness statement is the main evidence. | الإخلال بالعقد أدى لقضية، وإفادة الشاهد هي الدليل الأساسي. | Die Vertragsverletzung führte zu einer Klage, und die Zeugenaussage ist das wichtigste Beweismittel. | De contractbreuk leidde tot een rechtszaak en de getuigenverklaring is het belangrijkste bewijsstuk. | Avtalsbrottet ledde till en stämning och vittnesmålet är det viktigaste beviset.
At the hearing the lawyer said his client was not guilty. | في الجلسة المحامي قال إن موكله مش مذنب. | Bei der Anhörung sagte der Anwalt, sein Mandant sei nicht schuldig. | Tijdens de hoorzitting zei de advocaat dat zijn cliënt niet schuldig was. | Vid förhandlingen sade advokaten att hans klient inte var skyldig.
The cancellation policy is clear, but nobody notified us. | سياسة الإلغاء واضحة، بس محدش بلّغنا. | Die Stornobedingungen sind klar, aber niemand hat uns benachrichtigt. | Het annuleringsbeleid is duidelijk, maar niemand heeft ons ingelicht. | Avbokningsvillkoren är tydliga men ingen meddelade oss.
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
        "key": "u11",
        "pos": 8, "write_en": "the advantages and dangers of social media", "write_ar": "مميزات ومخاطر السوشيال ميديا",
        "words": """
data | n | data | بيانات | die Daten | de gegevens | data
privacy | n | privacy | خصوصية | die Privatsphäre | de privacy | en integritet 
password | n | password | باسورد | das Passwort, Passwörter | het wachtwoord, wachtwoorden | ett lösenord, lösenord
download | v | to download | ينزّل | herunterladen | downloaden | ladda ner
user | n | user | مستخدم | der Nutzer, Nutzer | de gebruiker, gebruikers | en användare, användare
network | n | network | شبكة | das Netzwerk, Netzwerke | het netwerk, netwerken | ett nätverk, nätverk
protect | v | to protect | يحمي | schützen | beschermen | skydda
addicted | adj | addicted | مدمن | süchtig | verslaafd | beroende
consequently | adv | consequently | وبالتالي | folglich | bijgevolg | följaktligen
nevertheless | adv | nevertheless | ومع ذلك | dennoch | desondanks | likväl
platform | n | platform | منصة | die Plattform, Plattformen | het platform, platforms | plattformen, plattformar
engagement | n | engagement | تفاعل | die Interaktion, Interaktionen | de betrokkenheid | engagemanget
follower | n | follower | متابع | der Follower, Follower | de volger, volgers | följaren, följare
influencer | n | influencer | مؤثر | der Influencer, Influencer | de influencer, influencers | influeraren, influerare
viral | adj | viral | منتشر بسرعة | viral | viraal | viral
hashtag | n | hashtag | هاشتاج | der Hashtag, Hashtags | de hashtag, hashtags | hashtaggen, hashtags
content_moderation | n | content moderation | مراجعة المحتوى | die Inhaltskontrolle | de inhoudsmoderatie | innehållsmodereringen
hate_speech | n | hate speech | خطاب كراهية | die Hassrede | de haatzaaiende taal | hatpropagandan
cyberbullying | n | cyberbullying | تنمر إلكتروني | das Cybermobbing | het cyberpesten | nätmobbningen
trolling | n | trolling | استفزاز على النت | das Trolling | het trollen | trollningen
deepfake | n | deepfake | فيديو مفبرك | der Deepfake, Deepfakes | de deepfake, deepfakes | deepfake-videon, deepfake-videor
privacy_setting | n | privacy setting | إعداد الخصوصية | die Datenschutzeinstellung, Datenschutzeinstellungen | de privacy-instelling, privacy-instellingen | sekretessinställningen, sekretessinställningar
data_breach | n | data breach | تسريب بيانات | der Datenschutzvorfall, Datenschutzvorfälle | de datalek, datalekken | dataintrånget, dataintrång
consent | n | consent | موافقة | die Einwilligung, Einwilligungen | de toestemming, toestemmingen | samtycket, samtycken
tracking | n | tracking | تتبع | die Nachverfolgung | het volgen | spårningen
cookies | n | cookies | كوكيز | die Cookies | de cookies | kakorna
targeted_ads | n | targeted advertising | إعلانات موجهة | die personalisierte Werbung | de gerichte advertenties | riktade annonser
monetisation | n | monetisation | تحقيق دخل | die Monetarisierung | de monetisering | intäktsgenereringen
streaming | n | streaming | بث | das Streaming | de streaming | streaming
podcast | n | podcast | بودكاست | der Podcast, Podcasts | de podcast, podcasts | podden, poddar
newsletter | n | newsletter | نشرة بريدية | der Newsletter, Newsletter | de nieuwsbrief, nieuwsbrieven | nyhetsbrevet, nyhetsbrev
notification | n | notification | إشعار | die Benachrichtigung, Benachrichtigungen | de melding, meldingen | aviseringen, aviseringar
doomscrolling | n | doomscrolling | تقليب الأخبار المزعجة | das Doomscrolling | het doomscrollen | doomscrollandet
echo_chamber | n | echo chamber | غرفة صدى | die Echokammer, Echokammern | de echokamer, echokamers | ekokammaren, ekokammare
anonymity | n | anonymity | إخفاء الهوية | die Anonymität | de anonimiteit | anonymiteten
digital_literacy | n | digital literacy | معرفة رقمية | die Medienkompetenz | de digitale geletterdheid | digital kompetens
verification_badge | n | verification badge | علامة توثيق | das Verifizierungsabzeichen, Verifizierungsabzeichen | het verificatiebadge, verificatiebadges | verifieringsmärket, verifieringsmärken
bot | n | bot | بوت | der Bot, Bots | de bot, bots | boten, botar
spam | n | spam | رسائل مزعجة | der Spam | de spam | skräpposten
phishing | n | phishing | تصيد احتيالي | das Phishing | de phishing | nätfisket
malware | n | malware | برمجيات خبيثة | die Schadsoftware | de malware | skadlig programvara
encryption | n | encryption | تشفير | die Verschlüsselung, Verschlüsselungen | de versleuteling, versleutelingen | krypteringen
backup | n | backup | نسخة احتياطية | die Sicherungskopie, Sicherungskopien | de back-up, back-ups | säkerhetskopian, säkerhetskopior
cloud_storage | n | cloud storage | تخزين سحابي | der Cloudspeicher | de cloudopslag | molnlagringen
open_source | adj | open source | مفتوح المصدر | quelloffen | opensource | öppen källkod
update_n | n | update | تحديث | die Aktualisierung, Aktualisierungen | de update, updates | uppdateringen, uppdateringar
glitch | n | glitch | عطل تقني | die Störung, Störungen | de storing, storingen | störningen, störningar
screen_time_limit | n | screen time limit | حد لوقت الشاشة | die Bildschirmzeitbegrenzung | de schermtijdlimiet, schermtijdlimieten | skärmtidsgränsen, skärmtidsgränser
digital_detox | n | digital detox | استراحة من النت | die digitale Auszeit | de digitale detox | den digitala avgiftningen
online_reputation | n | online reputation | سمعة على النت | der Ruf im Netz | de online reputatie | det digitala ryktet
hate_comment | n | hate comment | تعليق كراهية | der Hasskommentar, Hasskommentare | de haatreactie, haatreacties | hatkommentaren, hatkommentarer
fact_check_platform | v | to flag content | يبلّغ عن محتوى | melden | melden | rapportera
post_n | n | post | منشور | der Beitrag, Beiträge | de post, posts | inlägget, inlägg
profile_n | n | profile | حساب شخصي | das Profil, Profile | het profiel, profielen | profilen, profiler
comment_n | n | comment | تعليق | der Kommentar, Kommentare | de reactie, reacties | kommentaren, kommentarer
share_post | v | to share | يشارك | teilen | delen | dela
live_stream | n | live stream | بث مباشر | der Livestream, Livestreams | de livestream, livestreams | liveströmmen, liveströmmar
subscriber | n | subscriber | مشترك | der Abonnent, Abonnenten | de abonnee, abonnees | prenumeranten, prenumeranter
trending | adj | trending | متداول | im Trend | trending | trendande
meme | n | meme | ميم | das Meme, Memes | de meme, memes | memen, memes
emoji | n | emoji | إيموجي | das Emoji, Emojis | de emoji, emoji's | emojin, emojis
tag_someone | v | to tag | يعمل تاج | markieren | taggen | tagga
unfollow | v | to unfollow | يلغي المتابعة | entfolgen | ontvolgen | sluta följa
block_user | v | to block | يحظر | blockieren | blokkeren | blockera
report_post | v | to report | يبلّغ | melden | rapporteren | anmäla
account_setting | n | account settings | إعدادات الحساب | die Kontoeinstellungen | de accountinstellingen | kontoinställningarna
two_factor | n | two-factor authentication | تحقق بخطوتين | die Zwei-Faktor-Authentifizierung | de tweestapsverificatie | tvåfaktorsautentiseringen
username | n | username | اسم المستخدم | der Benutzername, Benutzernamen | de gebruikersnaam, gebruikersnamen | användarnamnet, användarnamn
upload_v | v | to upload | يرفع | hochladen | uploaden | ladda upp
device | n | device | جهاز | das Gerät, Geräte | het apparaat, apparaten | enheten, enheter
battery_life | n | battery life | عمر البطارية | die Akkulaufzeit, Akkulaufzeiten | de batterijduur, batterijduur | batteritiden, batteritider
screen_reader | n | screen reader | قارئ شاشة | die Bildschirmvorlesung | de schermlezer, schermlezers | skärmläsaren, skärmläsare
voice_message | n | voice message | رسالة صوتية | die Sprachnachricht, Sprachnachrichten | het spraakbericht, spraakberichten | röstmeddelandet, röstmeddelanden
group_chat | n | group chat | شات جماعي | der Gruppenchat, Gruppenchats | de groepschat, groepschats | gruppchatten, gruppchattar
mute_notifications | v | to mute | يكتم الإشعارات | stummschalten | dempen | stänga av ljudet
unsubscribe | v | to unsubscribe | يلغي الاشتراك | abbestellen | uitschrijven | avregistrera
auto_correct | n | autocorrect | تصحيح تلقائي | die Autokorrektur | de autocorrectie | autokorrigeringen
keyboard_layout | n | keyboard layout | تخطيط لوحة المفاتيح | das Tastaturlayout, Tastaturlayouts | de toetsenbordindeling, toetsenbordindelingen | tangentbordslayouten, tangentbordslayouter
storage_full | adj | out of storage | الذاكرة مليانة | voll | vol | full
phone_charger | n | charger | شاحن | das Ladegerät, Ladegeräte | de oplader, opladers | laddaren, laddare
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
        "key": "u12",
        "pos": 13, "write_en": "how people talk differently to friends and to a boss", "write_ar": "الناس بتتكلم إزاي مختلف مع صحابها ومع المدير",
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
register_n | n | register | مستوى اللغة | die Sprachebene, Sprachebenen | het taalregister, taalregisters | språkliga registret
formality | n | formality | رسمية | die Förmlichkeit | de formaliteit | formaliteten
informal | adj | informal | غير رسمي | informell | informeel | informell
colloquial | adj | colloquial | عامي | umgangssprachlich | informeel | vardaglig
slang | n | slang | كلام شوارع | der Slang | de straattaal | slang 
jargon | n | jargon | مصطلحات مهنية | der Fachjargon | het jargon | jargongen
euphemism | n | euphemism | تلطيف | der Euphemismus, Euphemismen | het eufemisme, eufemismen | eufemismen, eufemismer
small_talk | n | small talk | كلام اجتماعي خفيف | der Small Talk | de smalltalk | småpratet
honorific | n | polite form of address | صيغة تبجيل | die Höflichkeitsform, Höflichkeitsformen | de beleefdheidsvorm, beleefdheidsvormen | artighetsformen, artighetsformer
indirectness | n | indirectness | كلام غير مباشر | die Indirektheit | de indirectheid | indirektheten
tact | n | tact | لباقة | das Taktgefühl | de tact | taktkänslan
turn_taking | n | turn-taking | تبادل الأدوار في الكلام | der Sprecherwechsel | de beurtwisseling | turtagningen
active_listening | n | active listening | إنصات فعّال | das aktive Zuhören | het actief luisteren | aktivt lyssnande
assertiveness | n | assertiveness | حزم | die Durchsetzungsfähigkeit | de assertiviteit | självhävdelsen
empathy | n | empathy | تعاطف | die Empathie | de empathie | empatin
courtesy | n | courtesy | مجاملة | die Höflichkeit | de beleefdheid | artigheten
apology_n | n | apology | اعتذار | die Entschuldigung, Entschuldigungen | de verontschuldiging, verontschuldigingen | ursäkten, ursäkter
compliment | n | compliment | كلمة مدح | das Kompliment, Komplimente | het compliment, complimenten | komplimangen, komplimanger
polite_request | n | polite request | طلب بلطف | die höfliche Bitte, höfliche Bitten | het beleefde verzoek, beleefde verzoeken | en vänlig förfrågan, vänliga förfrågningar 
refusal | n | refusal | رفض | die Ablehnung, Ablehnungen | de weigering, weigeringen | avslaget, avslag
criticism | n | criticism | نقد | die Kritik | de kritiek | kritiken
praise | n | praise | مدح | das Lob | de lof | berömmet
tone_of_voice | n | tone of voice | نبرة الصوت | der Tonfall, Tonfälle | de toon, tonen | röstläget, röstlägen
non_verbal | adj | non-verbal | غير لفظي | nonverbal | non-verbaal | icke-verbal
gesture | n | gesture | إيماءة | die Geste, Gesten | het gebaar, gebaren | gesten, gester
eye_contact | n | eye contact | تواصل بصري | der Blickkontakt | het oogcontact | ögonkontakten
personal_space | n | personal space | مساحة شخصية | die Distanzzone, Distanzzonen | de persoonlijke ruimte | det personliga utrymmet
cultural_norm | n | cultural norm | عرف ثقافي | die kulturelle Norm, kulturelle Normen | de culturele norm, culturele normen | den kulturella normen
code_switching | n | code-switching | تنويع اللغة | der Sprachwechsel | de codewisseling | kodväxlingen
pronunciation | n | pronunciation | نطق | die Aussprache | de uitspraak | uttalet
intonation | n | intonation | تنغيم | die Satzmelodie, Satzmelodien | de intonatie | intonationen
address_form | n | form of address | صيغة المخاطبة | die Anrede, Anreden | de aanspreekvorm, aanspreekvormen | tilltalsordet, tilltalsord
rude_joke | n | inappropriate joke | نكتة مش مناسبة | der unpassende Scherz, unpassende Scherze | de ongepaste grap, ongepaste grappen | det opassande skämtet
feedback_polite | n | constructive feedback | ملاحظات بنّاءة | die konstruktive Rückmeldung | de opbouwende feedback | en konstruktiv återkoppling, konstruktiva återkopplingar 
negotiate_tone | v | to soften a statement | يلطّف الكلام | abschwächen | afzwakken | mildra
diplomatic | adj | diplomatic | دبلوماسي في كلامه | diplomatisch | diplomatiek | diplomatisk
blunt | adj | blunt | صريح لدرجة جارحة | direkt | bot | burdus
hint_v | v | to hint | يلمّح | andeuten | hinten | antyda
conversation_starter | n | conversation starter | بداية كلام | der Gesprächsanfang, Gesprächsanfänge | de gespreksopener, gespreksopeners | samtalsöppningen, samtalsöppningar
awkward | adj | awkward | محرج | unangenehm | ongemakkelijk | pinsam
comfortable | adj | comfortable | مرتاح | angenehm | comfortabel | bekväm
excuse_me | phr | excuse me | عن إذنك | entschuldigen Sie | pardon | ursäkta mig
thank_you_note | n | thank-you note | رسالة شكر | der Dankesbrief, Dankesbriefe | het bedankje, bedankjes | tackbrevet, tackbrev
invitation_n | n | invitation | دعوة | die Einladung, Einladungen | de uitnodiging, uitnodigingen | inbjudan, inbjudningar
decline_invite | v | to decline | يعتذر عن دعوة | absagen | afslaan | tacka nej
accept_invite | v | to accept | يقبل دعوة | zusagen | aannemen | tacka ja
congratulate | v | to congratulate | يبارك | gratulieren | feliciteren | gratulera
condolence | n | condolences | عزاء | das Beileid | de deelneming | kondoleansen
apologise | v | to apologise | يعتذر | sich entschuldigen | zich verontschuldigen | be om ursäkt
complain_polite | v | to complain | يشتكي | sich beschweren | klagen | klaga
insist | v | to insist | يصر | bestehen auf | aandringen | insistera
suggest | v | to suggest | يقترح | vorschlagen | voorstellen | föreslå
agree_politely | v | to agree | يوافق | zustimmen | instemmen | instämma
disagree_politely | v | to disagree | يختلف بأدب | widersprechen | het oneens zijn | vara av annan åsikt
interrupt_polite | v | to cut in | يدخل في الكلام | unterbrechen | in de rede vallen | avbryta
listen_actively | v | to listen carefully | ينصت | aufmerksam zuhören | aandachtig luisteren | lyssna uppmärksamt
mishear | v | to mishear | يسمع غلط | falsch verstehen | verkeerd verstaan | höra fel
clarify | v | to clarify | يوضّح | klarstellen | verduidelijken | förtydliga
greeting_card | n | greeting card | كارت معايدة | die Grußkarte, Grußkarten | de wenskaart, wenskaarten | gratulationskortet, gratulationskort
phone_call | n | phone call | مكالمة | das Telefonat, Telefonate | het telefoongesprek, telefoongesprekken | telefonsamtalet, telefonsamtal
voicemail | n | voicemail | رسالة صوتية على التليفون | die Mailbox, Mailboxen | de voicemail, voicemails | röstbrevlådan, röstbrevlådor
handshake | n | handshake | سلام بالأيد | der Händedruck, Händedrücke | de handdruk, handdrukken | handslaget, handslag
hug_n | n | hug | حضن | die Umarmung, Umarmungen | de omhelzing, omhelzingen | kramen, kramar
bow_n | n | bow | انحناءة | die Verbeugung, Verbeugungen | de buiging, buigingen | bugningen, bugningar
chat_up | v | to chat someone up | يعاكس بالكلام | ansprechen | aanspreken | prata med någon
small_gift | n | small gift | هدية صغيرة | die Aufmerksamkeit, Aufmerksamkeiten | het kleinigheidje, kleinigheidjes | en liten gåva, små gåvor 
name_badge | n | name badge | كارت اسم | das Namensschild, Namensschilder | het naambordje, naambordjes | namnskylten, namnskyltar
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
        "key": "u13",
        "pos": 2, "write_en": "an essay for or against a four-day working week", "write_ar": "مقال مع أو ضد أسبوع شغل أربع أيام",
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
thesis | n | thesis statement | فكرة رئيسية في مقال | die These, Thesen | de stelling, stellingen | tesen, teser
rebuttal | n | rebuttal | رد على الحجة | die Gegenrede, Gegenreden | de weerlegging, weerleggingen | motbevisningen, motbevisningar
premise | n | premise | مقدمة منطقية | die Prämisse, Prämissen | de premisse, premissen | premissen, premisser
fallacy | n | fallacy | مغالطة | der Fehlschluss, Fehlschlüsse | de drogreden, drogredenen | felslutningen, felslutningar
logic | n | logic | منطق | die Logik | de logica | logiken
consistency | n | consistency | اتساق | die Folgerichtigkeit | de consistentie | konsekvensen
stance | n | stance | موقف | die Haltung, Haltungen | de stellingname, stellingnames | en hållning, hållningar 
persuade | v | to persuade | يقنع | überreden | overtuigen | övertala
concede | v | to concede | يعترف بصحة نقطة | einräumen | toegeven | medge
emphasise | v | to emphasise | يؤكد | betonen | benadrukken | betona
summarise | v | to summarise | يلخص | zusammenfassen | samenvatten | sammanfatta
paraphrase | v | to paraphrase | يعيد الصياغة | umformulieren | parafraseren | parafrasera
cite | v | to cite | يستشهد بمصدر | anführen | aanhalen | hänvisa till
bibliography | n | bibliography | قائمة مصادر | das Literaturverzeichnis, Literaturverzeichnisse | de literatuurlijst, literatuurlijsten | litteraturförteckningen, litteraturförteckningar
paragraph | n | paragraph | فقرة | der Absatz, Absätze | de alinea, alinea's | stycket, stycken
topic_sentence | n | topic sentence | جملة الموضوع | der Themensatz, Themensätze | de kernzin, kernzinnen | ämnesmeningen, ämnesmeningar
cohesion | n | cohesion | ترابط النص | der Zusammenhalt | de samenhang | sammanhanget
outline_n | n | outline | مخطط | die Gliederung, Gliederungen | de opzet, opzetten | dispositionen, dispositioner
draft_n | n | draft | مسودة | der Entwurf, Entwürfe | de kladversie, kladversies | utkastet, utkast
revise | v | to revise | يراجع ويعدل | überarbeiten | herzien | revidera
proofread | v | to proofread | يصحح اللغة | Korrektur lesen | proeflezen | korrekturläsa
plagiarism | n | plagiarism | سرقة أدبية | das Plagiat, Plagiate | het plagiaat | plagiatet, plagiat
word_count | n | word count | عدد الكلمات | die Wortzahl, Wortzahlen | het woordenaantal | ordantalet
nuance_n | n | nuance | فرق دقيق | die Nuance, Nuancen | de nuance, nuances | nyansen, nyanser
qualify_statement | v | to qualify a statement | يقيّد الكلام | einschränken | nuanceren | nyansera
assert | v | to assert | يجزم | behaupten | beweren | hävda
advocate | v | to advocate | يدعو لـ | befürworten | bepleiten | förespråka
counter_example | n | counterexample | مثال معاكس | das Gegenbeispiel, Gegenbeispiele | het tegenvoorbeeld, tegenvoorbeelden | motexemplet, motexempel
assumption_arg | n | underlying assumption | افتراض ضمني | die Grundannahme, Grundannahmen | de basisaanname, basisaannames | grundantagandet, grundantaganden
argument_strength | n | strong argument | حجة قوية | das starke Argument, starke Argumente | het sterke argument, sterke argumenten | det starka argumentet
logical_connector | n | linking word | أداة ربط | das Bindewort, Bindewörter | het verbindingswoord, verbindingswoorden | konjunktionen, konjunktioner
conclusion_essay | n | conclusion | خاتمة | der Schlussteil, Schlussteile | de slotconclusie, slotconclusies | avslutningen, avslutningar
introduction_essay | n | introduction | مقدمة | die Einleitung, Einleitungen | de inleiding, inleidingen | inledningen, inledningar
structure_essay | n | structure | بنية | der Aufbau, Aufbauten | de structuur, structuren | strukturen, strukturer
formal_style | n | formal style | أسلوب رسمي | der förmliche Stil | de formele stijl | en formell stil, formella stilar 
clarity | n | clarity | وضوح | die Klarheit | de duidelijkheid | tydligheten
word_choice | n | word choice | اختيار الكلمات | die Wortwahl | de woordkeuze | ordvalet
red_thread | n | common thread | خيط رابط | der rote Faden | de rode draad | den röda tråden
controversial | adj | controversial | مثير للجدل | umstritten | omstreden | omstridd
motion_n | n | motion | مقترح | der Antrag, Anträge | de motie, moties | motionen, motioner
vote_n | n | vote | تصويت | die Abstimmung, Abstimmungen | de stemming, stemmingen | omröstningen, omröstningar
minority_opinion | n | minority | أقلية | die Minderheit, Minderheiten | de minderheid, minderheden | minoriteten, minoriteter
consensus | n | consensus | توافق | der Konsens, Konsense | de consensus | konsensus
petition_n | n | petition | عريضة | die Petition, Petitionen | de petitie, petities | namninsamlingen, namninsamlingar
protest_n | n | protest | احتجاج | der Protest, Proteste | het protest, protesten | protesten, protester
campaign_n | n | campaign | حملة | die Kampagne, Kampagnen | de campagne, campagnes | kampanjen, kampanjer
slogan | n | slogan | شعار | der Slogan, Slogans | de slogan, slogans | slagordet, slagord
public_interest | n | public interest | مصلحة عامة | das Gemeinwohl | het algemeen belang | det allmänna intresset
measure_policy | n | measure | إجراء | die Maßnahme, Maßnahmen | de maatregel, maatregelen | åtgärden, åtgärder
implement | v | to implement | ينفّذ | umsetzen | uitvoeren | genomföra
evaluate | v | to evaluate | يقيّم | bewerten | evalueren | utvärdera
side_effect_policy | n | unintended consequence | نتيجة غير مقصودة | die Nebenfolge, Nebenfolgen | het neveneffect, neveneffecten | bieffekten, bieffekter
long_term | adj | long-term | طويل المدى | langfristig | langdurig | långsiktig
short_term | adj | short-term | قصير المدى | kurzfristig | kortdurend | kortsiktig
essay_title | n | title | عنوان | der Titel, Titel | de titel, titels | rubriken, rubriker
final_draft | n | final draft | نسخة نهائية | die Endfassung, Endfassungen | de eindversie, eindversies | slutversionen, slutversioner
feedback_peer | n | peer feedback | ملاحظات زميل | die Rückmeldung von Mitlernenden | de feedback van medestudenten | kamratresponsen
rubric | n | marking scheme | معايير التصحيح | der Bewertungsbogen, Bewertungsbögen | het beoordelingsformulier, beoordelingsformulieren | bedömningsmallen, bedömningsmallar
exam_question | n | exam question | سؤال امتحان | die Prüfungsfrage, Prüfungsfragen | de examenvraag, examenvragen | tentamensfrågan, tentamensfrågor
time_limit | n | time limit | وقت محدد | die Bearbeitungszeit, Bearbeitungszeiten | de tijdslimiet, tijdslimieten | tidsgränsen, tidsgränser
underline | v | to underline | يضع خط تحت | unterstreichen | onderstrepen | stryka under
cross_out | v | to cross out | يشطب | durchstreichen | doorstrepen | stryka över
highlighter | n | highlighter | قلم تحديد | der Textmarker, Textmarker | de markeerstift, markeerstiften | överstrykningspenna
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
