"""Extra concept rows for C1, merged into c1.py's units by build_levels.py.

C1 shipped at about nine words a unit while A1, A2 and B1 carry fifty or
sixty, so the level is thin for its target of 660-700 words per language.
These blocks use the same seven-column shape as c1.py:

    concept | pos | English | Arabic | German | Dutch | Swedish

and the same five-column shape for sentences:

    English | Arabic | German | Dutch | Swedish

Words are picked for C1's own fields (academic register, argument, policy,
media, science) and avoid lemmas the earlier levels already teach, because the
builder drops a row whose word any of the three languages has taught before.
"""

TOPUP = {
    'u01': """


source | n | source | مصدر | die Quelle, Quellen | de bron, bronnen | en källa, källor
method | n | method | منهج | die Methode, Methoden | de methode, methoden | en metod, metoder
approach | n | approach | مقاربة | der Ansatz, Ansätze | de benadering, benaderingen | ett tillvägagångssätt, tillvägagångssätt
survey | n | survey | استبيان | die Umfrage, Umfragen | de enquête, enquêtes | en enkät, enkäter
sample | n | sample | عينة | die Stichprobe, Stichproben | de steekproef, steekproeven | ett urval, urval
assumption | n | assumption | افتراض | die Annahme, Annahmen | de aanname, aannames | ett antagande, antaganden
framework | n | framework | إطار | der Rahmen, Rahmen | het kader, kaders | ett ramverk, ramverk
criterion | n | criterion | معيار | das Kriterium, Kriterien | het criterium, criteria | ett kriterium, kriterier
cite | v | to cite | يستشهد بـ | anführen | aanhalen | hänvisa till
paraphrase | v | to paraphrase | يعيد الصياغة | paraphrasieren | parafraseren | parafrasera
interpret | v | to interpret | يفسّر | interpretieren | interpreteren | tolka
evaluate | v | to evaluate | يقيّم | bewerten | beoordelen | utvärdera
verify | v | to verify | يتحقق من | überprüfen | verifiëren | verifiera
refute | v | to refute | يفنّد | widerlegen | weerleggen | motbevisa
argue_point | v | to argue a point | يجادل في رأي | argumentieren | betogen | argumentera
outline_v | v | to outline | يعرض بشكل عام | skizzieren | schetsen | skissera
scope | n | scope | نطاق | der Umfang | de reikwijdte | en omfattning
abstract_n | n | abstract (of a paper) | ملخص البحث | das Abstract, Abstracts | het abstract, abstracts | en abstract, abstract
citation | n | citation | إشارة مرجعية | die Quellenangabe, Quellenangaben | de bronvermelding, bronvermeldingen | en källhänvisning, källhänvisningar
bibliography | n | bibliography | قائمة المراجع | die Bibliografie, Bibliografien | de bibliografie, bibliografieën | en bibliografi, bibliografier
journal | n | academic journal | دورية علمية | die Fachzeitschrift, Fachzeitschriften | het vaktijdschrift, vaktijdschriften | en facktidskrift, facktidskrifter
publication | n | publication | نشر | die Veröffentlichung, Veröffentlichungen | de publicatie, publicaties | en publicering, publiceringar
data_set | n | data set | مجموعة بيانات | der Datensatz, Datensätze | de dataset, datasets | en datamängd, datamängder
variable | n | variable | متغير | die Variable, Variablen | de variabele, variabelen | en variabel, variabler
correlation | n | correlation | ارتباط إحصائي | die Korrelation, Korrelationen | de correlatie, correlaties | en korrelation, korrelationer
bias | n | bias | تحيّز | die Verzerrung, Verzerrungen | de vertekening, vertekeningen | en snedvridning, snedvridningar
reliability | n | reliability | موثوقية | die Zuverlässigkeit | de betrouwbaarheid | en tillförlitlighet
validity | n | validity | صلاحية | die Gültigkeit | de geldigheid | en giltighet
thorough | adj | thorough | دقيق وشامل | gründlich | grondig | grundlig
coherent | adj | coherent | متماسك | kohärent | coherent | sammanhängande
plausible | adj | plausible | معقول | plausibel | plausibel | rimlig
ambiguous | adj | ambiguous | غامض | mehrdeutig | dubbelzinnig | tvetydig
implicit | adj | implicit | ضمني | implizit | impliciet | implicit
explicit | adj | explicit | صريح | explizit | expliciet | explicit
objective | adj | objective | موضوعي | objektiv | objectief | objektiv
subjective | adj | subjective | ذاتي | subjektiv | subjectief | subjektiv
significant | adj | significant | جوهري | signifikant | significant | signifikant
marginal | adj | marginal | هامشي | marginal | marginaal | marginell
comprehensive | adj | comprehensive | شامل | umfassend | uitgebreid | omfattande
nonetheless | adv | nonetheless | مع ذلك | nichtsdestotrotz | desalniettemin | icke desto mindre
hence | adv | hence | من ثم | daher | daarom | följaktligen
whereas | conj | whereas | بينما | wohingegen | terwijl | medan
moreover | adv | moreover | علاوة على ذلك | darüber hinaus | daarnaast | därtill
premise | n | premise | مقدمة منطقية | die Prämisse, Prämissen | de premisse, premissen | en premiss, premisser
implication | n | implication | تبعة | die Auswirkung, Auswirkungen | de implicatie, implicaties | en implikation, implikationer
plagiarism | n | plagiarism | انتحال | das Plagiat, Plagiate | het plagiaat | en plagiat, plagiat
paraphrase_n | n | paraphrase | إعادة صياغة | die Umschreibung, Umschreibungen | de parafrase, parafrases | en omskrivning, omskrivningar
literature_review | n | literature review | مراجعة الأدبيات | der Forschungsstand | het literatuuroverzicht, literatuuroverzichten | en forskningsöversikt, forskningsöversikter
footnote_ref | n | reference (in a text) | مرجع | der Verweis, Verweise | de verwijzing, verwijzingen | en hänvisning, hänvisningar
profound | adj | profound | عميق | tiefgreifend | diepgaand | djupgående
conclusive | adj | conclusive | قاطع | eindeutig | sluitend | avgörande
dissertation | n | doctoral dissertation | رسالة دكتوراه | die Dissertation, Dissertationen | de dissertatie, dissertaties | en doktorsavhandling, doktorsavhandlingar
peer_review | n | peer review | تحكيم علمي | die Begutachtung, Begutachtungen | de peerreview, peerreviews | en sakkunniggranskning, sakkunniggranskningar
examiner | n | examiner | ممتحن | der Prüfer, Prüfer | de examinator, examinatoren | en examinator, examinatorer
supervisor | n | academic supervisor | مشرف أكاديمي | der Betreuer, Betreuer | de begeleider, begeleiders | en handledare, handledare
colloquium | n | colloquium | ندوة علمية | das Kolloquium, Kolloquien | het colloquium, colloquia | ett kollokvium, kollokvier
transcript | n | academic transcript | بيان درجات | die Studienleistungen | de cijferlijst, cijferlijsten | en betygsutdrag, betygsutdrag
appendix | n | appendix | ملحق | der Anhang, Anhänge | de bijlage, bijlagen | en bilaga, bilagor
glossary | n | glossary | قائمة مصطلحات | das Glossar, Glossare | de woordenlijst, woordenlijsten | en ordlista, ordlistor
preprint | n | preprint | نسخة أولية للبحث | das Preprint, Preprints | de preprint, preprints | en preprint, preprints
monograph | n | monograph | دراسة مفصلة | die Monografie, Monografien | de monografie, monografieën | en monografi, monografier
referee_v | v | to referee a paper | يحكّم بحثًا | begutachten | beoordelen | granska
erratum | n | erratum | تصحيح خطأ في بحث | das Erratum, Errata | de errata | en errata
compendium | n | compendium | مجموعة مختصرة | das Kompendium, Kompendien | het compendium, compendia | en kompendium, kompendier
treatise | n | treatise | أطروحة مطولة | die Abhandlung, Abhandlungen | de verhandeling, verhandelingen | en avhandling, avhandlingar
""",
    'u02': """


freedom | n | freedom | حرية | die Freiheit, Freiheiten | de vrijheid, vrijheden | en frihet, friheter
security | n | security | أمان | die Sicherheit | de veiligheid | en säkerhet
right_n | n | right (entitlement) | حق | das Recht, Rechte | het recht, rechten | en rättighet, rättigheter
duty | n | duty | واجب | die Pflicht, Pflichten | de plicht, plichten | en skyldighet, skyldigheter
liberty | n | liberty | حرية شخصية | die Freiheitsrechte | de burgerlijke vrijheid | en medborgerlig frihet
surveillance | n | surveillance | مراقبة | die Überwachung | het toezicht | en övervakning
restriction | n | restriction | قيد | die Einschränkung, Einschränkungen | de beperking, beperkingen | en inskränkning, inskränkningar
authority_n | n | authority (power) | سلطة | die Befugnis, Befugnisse | de bevoegdheid, bevoegdheden | en befogenhet, befogenheter
legitimate | adj | legitimate | مشروع | rechtmäßig | rechtmatig | legitim
proportionate | adj | proportionate | متناسب | verhältnismäßig | evenredig | proportionerlig
intrusive | adj | intrusive | متطفّل | übergriffig | opdringerig | påträngande
transparent | adj | transparent | شفاف | transparent | transparant | transparent
accountable | adj | accountable | مسؤول أمام الناس | rechenschaftspflichtig | verantwoordingsplichtig | ansvarsskyldig
trade_off | n | trade-off | مقايضة | der Zielkonflikt, Zielkonflikte | de afweging, afwegingen | en avvägning, avvägningar
balance_n | n | balance | توازن | das Gleichgewicht, Gleichgewichte | het evenwicht | en balans, balanser
threat | n | threat | تهديد | die Bedrohung, Bedrohungen | de dreiging, dreigingen | ett hot, hot
protect | v | to protect | يحمي | schützen | beschermen | skydda
restrict | v | to restrict | يقيّد | einschränken | beperken | begränsa
justify | v | to justify | يبرّر | rechtfertigen | rechtvaardigen | rättfärdiga
weigh | v | to weigh (options) | يوازن | abwägen | afwegen | väga
infringe | v | to infringe | ينتهك | verletzen | schenden | kränka
consent | n | consent | موافقة | die Einwilligung, Einwilligungen | de toestemming, toestemmingen | ett samtycke, samtycken
privacy | n | privacy | خصوصية | die Privatsphäre | de privacy | en integritet
dissent | n | dissent | معارضة | der Widerspruch | de tegenspraak | en avvikande mening
censorship | n | censorship | رقابة | die Zensur | de censuur | en censur
emergency_powers | n | emergency powers | صلاحيات طارئة | die Notstandsrechte | de noodbevoegdheden | en undantagsbefogenheter
abuse | n | abuse (of power) | إساءة استخدام | der Missbrauch | het misbruik | ett missbruk
safeguard_n | n | safeguard | ضمانة | die Schutzmaßnahme, Schutzmaßnahmen | de waarborg, waarborgen | en skyddsåtgärd, skyddsåtgärder
citizen | n | citizen | مواطن | der Bürger, Bürger | de burger, burgers | en medborgare, medborgare
state_n | n | the state | الدولة | der Staat, Staaten | de staat, staten | en stat, stater
debate | n | debate | نقاش | die Debatte, Debatten | het debat, debatten | en debatt, debatter
conviction | n | conviction (belief) | قناعة | die Überzeugung, Überzeugungen | de overtuiging, overtuigingen | en övertygelse, övertygelser
tolerate | v | to tolerate | يتحمّل | dulden | tolereren | tolerera
undermine | v | to undermine | يقوّض | untergraben | ondermijnen | undergräva
uphold | v | to uphold | يصون | wahren | handhaven | upprätthålla
waive | v | to waive | يتنازل عن | verzichten auf | afzien van | avstå från
reluctant | adj | reluctant | متردد | zögerlich | terughoudend | motvillig
inevitable | adj | inevitable | محتوم | unvermeidlich | onvermijdelijk | oundviklig
controversial | adj | controversial | مثير للجدل | umstritten | omstreden | omstridd
arbitrary | adj | arbitrary | تعسّفي | willkürlich | willekeurig | godtycklig
mutual | adj | mutual | متبادل | gegenseitig | wederzijds | ömsesidig
arguably | adv | arguably | يمكن القول إن | wohl | wellicht | torde
nevertheless | adv | nevertheless | رغم ذلك | dennoch | toch | likväl
thereby | adv | thereby | وبذلك | dadurch | daarmee | därigenom
compromise_n | n | compromise | حل وسط | der Kompromiss, Kompromisse | het compromis, compromissen | en kompromiss, kompromisser
incentive | n | incentive | حافز | der Anreiz, Anreize | de prikkel, prikkels | ett incitament, incitament
enforce | v | to enforce | يفرض | durchsetzen | handhaven | verkställa
oversight | n | oversight (supervision) | رقابة إدارية | die Aufsicht | het toezicht | en tillsyn
coercion | n | coercion | إكراه | der Zwang | de dwang | en tvång
paternalism | n | paternalism | وصاية | der Paternalismus | het paternalisme | en paternalism
autonomy | n | autonomy | استقلالية | die Autonomie | de autonomie | en autonomi
solidarity | n | solidarity | تضامن | die Solidarität | de solidariteit | en solidaritet
whistleblower | n | whistleblower | مبلّغ عن فساد | der Whistleblower, Whistleblower | de klokkenluider, klokkenluiders | en visselblåsare, visselblåsare
derogation | n | derogation | استثناء من قاعدة | die Abweichung, Abweichungen | de afwijking, afwijkingen | en undantag, undantag
injunction | n | injunction | أمر قضائي | die einstweilige Verfügung | de gerechtelijk bevel | en föreläggande, förelägganden
statute | n | statute | قانون مكتوب | das Gesetz, Gesetze | de wet, wetten | en lag, lagar
jurisprudence | n | jurisprudence | فقه قضائي | die Rechtslehre | de rechtsleer | en rättsvetenskap
enfranchise | v | to enfranchise | يمنح حق التصويت | das Wahlrecht geben | kiesrecht geven | ge rösträtt
arbitrariness | n | arbitrariness | تعسّف | die Willkür | de willekeur | en godtycklighet
coercive | adj | coercive | قهري | zwangsweise | dwingend | tvingande
legitimacy | n | legitimacy | شرعية | die Legitimität | de legitimiteit | en legitimitet
discretion | n | discretion | سلطة تقديرية | das Ermessen | de beoordelingsvrijheid | en skönsmässighet
""",
    'u03': """


complaint | n | complaint | شكوى | die Beschwerde, Beschwerden | de klacht, klachten | ett klagomål, klagomål
refund | n | refund | استرداد فلوس | die Rückerstattung, Rückerstattungen | de terugbetaling, terugbetalingen | en återbetalning, återbetalningar
warranty | n | warranty | ضمان | die Garantie, Garantien | de garantie, garanties | en garanti, garantier
defect | n | defect | عيب في المنتج | der Mangel, Mängel | het gebrek, gebreken | ett fel, fel
compensation | n | compensation | تعويض | die Entschädigung, Entschädigungen | de compensatie, compensaties | en ersättning, ersättningar
escalate | v | to escalate | يصعّد الموضوع | eskalieren | escaleren | eskalera
discrepancy | n | discrepancy | تضارب في الأرقام | die Unstimmigkeit, Unstimmigkeiten | de discrepantie, discrepanties | en avvikelse, avvikelser
dispatch | v | to dispatch | يرسل الشحنة | versenden | verzenden | skicka iväg
courier | n | courier | شركة شحن | der Kurier, Kuriere | de koerier, koeriers | ett bud, bud
backlog | n | backlog | تراكم الطلبات | der Rückstand, Rückstände | de achterstand, achterstanden | en eftersläpning, eftersläpningar
liable | adj | liable | مسؤول قانونيًا | haftbar | aansprakelijk | ansvarig
clause | n | clause in a contract | بند في العقد | die Klausel, Klauseln | de clausule, clausules | en klausul, klausuler
negotiate | v | to negotiate | يتفاوض | verhandeln | onderhandelen | förhandla
concession | n | concession | تنازل | das Zugeständnis, Zugeständnisse | de concessie, concessies | en eftergift, eftergifter
assurance | n | assurance | تأكيد رسمي | die Zusicherung, Zusicherungen | de verzekering, verzekeringen | en försäkran, försäkringar
rectify | v | to rectify | يصحّح الخطأ | beheben | verhelpen | åtgärda
acknowledge | v | to acknowledge | يقرّ باستلام | bestätigen | bevestigen | bekräfta mottagandet
in_writing | phr | in writing | كتابةً | schriftlich | schriftelijk | skriftligen
penalty | n | penalty | غرامة مالية | die Vertragsstrafe, Vertragsstrafen | de boete, boetes | en straffavgift, straffavgifter
quotation | n | price quotation | عرض سعر | das Angebot, Angebote | de offerte, offertes | en offert, offerter
binding | adj | binding | ملزم | verbindlich | bindend | bindande
comply | v | to comply with | يلتزم بـ | einhalten | naleven | följa reglerna
obligation | n | obligation | التزام | die Verbindlichkeit, Verbindlichkeiten | de verplichting, verplichtingen | en förpliktelse, förpliktelser
deteriorate | v | to deteriorate | يسوء | sich verschlechtern | verslechteren | försämras
reassure | v | to reassure | يطمّن | beruhigen | geruststellen | lugna
expedite | v | to expedite | يعجّل بالأمر | beschleunigen | bespoedigen | påskynda
partial | adj | partial | جزئي | teilweise | gedeeltelijk | delvis
shortage | n | shortage | نقص في الكمية | der Engpass, Engpässe | het tekort, tekorten | en brist, brister
damaged | adj | damaged | تالف | beschädigt | beschadigd | skadad
replacement | n | replacement item | بديل | der Ersatz | de vervanging, vervangingen | en ersättningsvara, ersättningsvaror
courteous | adj | courteous | مهذّب | zuvorkommend | voorkomend | artig
unacceptable | adj | unacceptable | غير مقبول | unannehmbar | onaanvaardbaar | oacceptabel
prompt_adj | adj | prompt, quick | سريع | umgehend | onverwijld | omgående
clarify | v | to clarify | يوضّح | klären | verduidelijken | klargöra
follow_up | n | follow-up | متابعة | die Nachfrage, Nachfragen | de navraag, navragen | en uppföljning, uppföljningar
retention | n | customer retention | الحفاظ على العملاء | die Kundenbindung | de klantenbinding | en kundbehållning
account_manager | n | account manager | مسؤول الحساب | der Kundenbetreuer, Kundenbetreuer | de accountmanager, accountmanagers | en kundansvarig, kundansvariga
tender | n | tender, bid | مناقصة | die Ausschreibung, Ausschreibungen | de aanbesteding, aanbestedingen | en upphandling, upphandlingar
liability | n | liability | مسؤولية قانونية | die Haftung | de aansprakelijkheid | en ansvarsskyldighet
settlement | n | settlement | تسوية | die Einigung, Einigungen | de schikking, schikkingen | en förlikning, förlikningar
goodwill | n | goodwill gesture | لفتة كرم | die Kulanz | de coulance | en goodwillgest
deficiency | n | deficiency | قصور | die Unzulänglichkeit, Unzulänglichkeiten | de tekortkoming, tekortkomingen | en bristfällighet, bristfälligheter
shipment | n | shipment | شحنة | die Sendung, Sendungen | de zending, zendingen | en försändelse, försändelser
delay_n | n | delay | تأخير | die Verzögerung, Verzögerungen | de vertraging, vertragingen | en försening, förseningar
urgent | adj | urgent | عاجل | dringend | dringend | brådskande
reluctance | n | reluctance | تردد | die Zurückhaltung | de terughoudendheid | en motvilja
stipulate | v | to stipulate | ينص على | festlegen | bedingen | föreskriva
terminate | v | to terminate a contract | يفسخ العقد | kündigen | opzeggen | säga upp
remedy | n | remedy | حل للعيب | die Abhilfe | de oplossing, oplossingen | en åtgärd, åtgärder
waiver | n | waiver | تنازل عن حق | der Verzicht | de kwijtschelding, kwijtscheldingen | en avstående, avståenden
draft_n | n | draft | مسودة | der Entwurf, Entwürfe | de opzet, opzetten | ett utkast, utkast
indemnity | n | indemnity | تعويض عن خسارة | die Schadensersatzpflicht | de schadeloosstelling | en skadeersättning, skadeersättningar
force_majeure | n | force majeure | قوة قاهرة | die höhere Gewalt | de overmacht | en force majeure
arbitration | n | arbitration | تحكيم | das Schiedsverfahren, Schiedsverfahren | de arbitrage, arbitrages | en skiljeförfarande, skiljeförfaranden
breach | n | breach of contract | إخلال بالعقد | die Vertragsverletzung, Vertragsverletzungen | de contractbreuk, contractbreuken | en avtalsbrott, avtalsbrott
escrow | n | escrow account | حساب ضامن | das Treuhandkonto, Treuhandkonten | de derdenrekening, derdenrekeningen | en spärrat konto, spärrade konton
procurement | n | procurement | مشتريات | die Beschaffung | de inkoop | en upphandling, upphandlingar
milestone | n | milestone | مرحلة إنجاز | der Meilenstein, Meilensteine | de mijlpaal, mijlpalen | en milstolpe, milstolpar
retainer | n | retainer fee | أتعاب مقدمة | das Pauschalhonorar, Pauschalhonorare | de voorafbetaling, voorafbetalingen | en förskottsarvode, förskottsarvoden
deliverable | n | deliverable | مُخرَج متفق عليه | das Arbeitsergebnis, Arbeitsergebnisse | de oplevering, opleveringen | en leverans, leveranser
consignment | n | consignment | إرسالية | die Lieferung, Lieferungen | de zending, zendingen | en sändning, sändningar
demurrage | n | demurrage | غرامة تأخير شحن | das Standgeld | de opslagkosten | en liggavgift, liggavgifter
indemnify | v | to indemnify | يعوّض | entschädigen | schadeloosstellen | gottgöra
novation | n | novation | تجديد العقد | die Vertragsänderung, Vertragsänderungen | de novatie | en ombildning, ombildningar
recourse | n | recourse | حق الرجوع | der Rückgriff, Rückgriffe | de terugvordering | en regress, regresser
""",
    'u04': """


treaty | n | treaty | معاهدة | der Vertrag, Verträge | het verdrag, verdragen | ett fördrag, fördrag
parliament | n | parliament | برلمان | das Parlament, Parlamente | het parlement, parlementen | en parlament, parlament
legislation | n | legislation | تشريع | die Gesetzgebung | de wetgeving | en lagstiftning
amendment | n | amendment | تعديل | die Änderung, Änderungen | de wijziging, wijzigingen | en ändring, ändringar
referendum | n | referendum | استفتاء | das Referendum, Referenden | het referendum, referenda | en folkomröstning, folkomröstningar
constituency | n | constituency | دائرة انتخابية | der Wahlkreis, Wahlkreise | het kiesdistrict, kiesdistricten | en valkrets, valkretsar
coalition | n | coalition | تحالف | die Koalition, Koalitionen | de coalitie, coalities | en koalition, koalitioner
opposition | n | opposition | معارضة | die Opposition, Oppositionen | de oppositie, opposities | en opposition, oppositioner
majority | n | majority | أغلبية | die Mehrheit, Mehrheiten | de meerderheid, meerderheden | en majoritet, majoriteter
summit | n | summit meeting | قمة | der Gipfel, Gipfel | de top, toppen | ett toppmöte, toppmöten
sanction | n | sanction | عقوبة | die Sanktion, Sanktionen | de sanctie, sancties | en sanktion, sanktioner
negotiation | n | negotiation | مفاوضات | die Verhandlung, Verhandlungen | de onderhandeling, onderhandelingen | en förhandling, förhandlingar
ratify | v | to ratify | يصادق على | ratifizieren | ratificeren | ratificera
implement | v | to implement | ينفّذ | umsetzen | uitvoeren | genomföra
announce | v | to announce | يعلن | ankündigen | aankondigen | tillkännage
condemn | v | to condemn | يدين | verurteilen | veroordelen | fördöma
accuse | v | to accuse | يتهم | beschuldigen | beschuldigen | anklaga
resign | v | to resign | يستقيل | zurücktreten | aftreden | avgå
elect | v | to elect | ينتخب | wählen | kiezen | välja — collide risk (A1 wählen=choose). Use sv "rösta fram" and nl "verkiezen".
campaign_n | n | campaign | حملة | die Kampagne, Kampagnen | de campagne, campagnes | en kampanj, kampanjer
poll | n | opinion poll | استطلاع رأي | die Umfrage, Umfragen | de peiling, peilingen | en opinionsundersökning, opinionsundersökningar
policy_maker | n | policy maker | صانع القرار | der Entscheidungsträger, Entscheidungsträger | de beleidsmaker, beleidsmakers | en beslutsfattare, beslutsfattare
diplomat | n | diplomat | دبلوماسي | der Diplomat, Diplomaten | de diplomaat, diplomaten | en diplomat, diplomater
embassy | n | embassy | سفارة | die Botschaft, Botschaften | de ambassade, ambassades | en ambassad, ambassader
border_n | n | border | حدود | die Grenze, Grenzen | de grens, grenzen | en gräns, gränser
migration | n | migration | هجرة | die Migration | de migratie | en migration, migrationer
asylum | n | asylum | لجوء | das Asyl | het asiel | en asyl
tariff | n | tariff | تعريفة جمركية | der Zoll, Zölle | het tarief, tarieven | en tull, tullar
subsidy | n | subsidy | دعم حكومي | die Subvention, Subventionen | de subsidie, subsidies | en subvention, subventioner
budget_n | n | budget | موازنة | der Haushalt, Haushalte | de begroting, begrotingen | en budget, budgetar
deficit | n | deficit | عجز في الموازنة | das Defizit, Defizite | het deficit, deficits | en underskott, underskott
inflation | n | inflation | تضخم | die Inflation | de inflatie | en inflation
recession | n | recession | كساد | die Rezession, Rezessionen | de recessie, recessies | en recession, recessioner
unemployment | n | unemployment | بطالة | die Arbeitslosigkeit | de werkloosheid | en arbetslöshet
regulation | n | regulation | لائحة | die Verordnung, Verordnungen | de verordening, verordeningen | en förordning, förordningar
directive | n | directive | توجيه | die Richtlinie, Richtlinien | de richtlijn, richtlijnen | en direktiv, direktiv
jurisdiction | n | jurisdiction | اختصاص قضائي | die Zuständigkeit | de rechtsbevoegdheid | en jurisdiktion, jurisdiktioner
sovereignty | n | sovereignty | سيادة | die Souveränität | de soevereiniteit | en suveränitet
neutral | adj | neutral | محايد | neutral | neutraal | neutral
contested | adj | contested | متنازع عليه | umkämpft | betwist | omtvistad
unanimous | adj | unanimous | بالإجماع | einstimmig | unaniem | enhällig
preliminary | adj | preliminary | مبدئي | vorläufig | voorlopig | preliminär
unprecedented | adj | unprecedented | غير مسبوق | beispiellos | ongekend | aldrig skådad
far_reaching | adj | far-reaching | بعيد المدى | weitreichend | verstrekkend | långtgående
reportedly | adv | reportedly | حسب ما ذكر | angeblich | naar verluidt | enligt uppgift
allegedly | adv | allegedly | بحسب الادعاء | mutmaßlich | vermoedelijk | påstås
notably | adv | notably | لا سيما | insbesondere | met name | särskilt
accordingly | adv | accordingly | وعليه | dementsprechend | dienovereenkomstig | följaktligen — collide with u01 hence sv. Use sv "i enlighet därmed".
correspondent | n | correspondent | مراسل | der Korrespondent, Korrespondenten | de correspondent, correspondenten | en korrespondent, korrespondenter
headline_n | n | headline | عنوان خبر | die Schlagzeile, Schlagzeilen | de kop, koppen | en rubrik, rubriker
source_leak | n | leak to the press | تسريب | die undichte Stelle | de lek, lekken | en läcka, läckor
briefing | n | briefing | إحاطة | die Unterrichtung, Unterrichtungen | de briefing, briefings | en briefing, briefinger
bureaucracy | n | bureaucracy | بيروقراطية | die Bürokratie, Bürokratien | de bureaucratie, bureaucratieën | en byråkrati, byråkratier
technocrat | n | technocrat | تكنوقراطي | der Technokrat, Technokraten | de technocraat, technocraten | en teknokrat, teknokrater
electorate | n | electorate | جمهور الناخبين | die Wählerschaft | de kiezerskorps | en väljarkår, väljarkårer
mandate | n | political mandate | تفويض | das Mandat, Mandate | het mandaat, mandaten | en mandat, mandat
quorum | n | quorum | نصاب قانوني | das Quorum, Quoren | het quorum, quorum | en beslutsmässighet
communique | n | communiqué | بيان مشترك | das Kommuniqué, Kommuniqués | de mededeling, mededelingen | en kommuniké, kommunikéer
protocol_n | n | protocol | بروتوكول | das Protokoll, Protokolle | het protocol, protocollen | en protokoll, protokoll
envoy | n | envoy | مبعوث | der Gesandte, Gesandte | de gezant, gezanten | en sändebud, sändebud
bloc | n | political bloc | تكتل | der Block, Blöcke | het blok, blokken | en block, block
federalism | n | federalism | فيدرالية | der Föderalismus | het federalisme | en federalism
subsidiarity | n | subsidiarity | تفويض للسلطات الأدنى | die Subsidiarität | de subsidiariteit | en subsidiaritet
caucus | n | party caucus | كتلة حزبية | die Fraktion, Fraktionen | de fractie, fracties | en partigrupp, partigrupper
ballot | n | ballot | اقتراع | der Wahlgang, Wahlgänge | de stembusgang, stembusgangen | en omröstning, omröstningar
incumbent | n | incumbent | صاحب المنصب | der Amtsinhaber, Amtsinhaber | de zittende, zittenden | en sittande, sittande
""",
    'u05': """

study_n | n | study | دراسة | die Studie, Studien | de studie, studies | en studie, studier
participant | n | participant | مشارك | der Teilnehmer, Teilnehmer | de deelnemer, deelnemers | en deltagare, deltagare
dose | n | dose | جرعة | die Dosis, Dosen | de dosis, doses | en dos, doser
treatment | n | treatment | علاج | die Behandlung, Behandlungen | de behandeling, behandelingen | en behandling, behandlingar
symptom | n | symptom | عرض مرضي | das Symptom, Symptome | het symptoom, symptomen | ett symptom, symptom
diagnosis | n | diagnosis | تشخيص | die Diagnose, Diagnosen | de diagnose, diagnoses | en diagnos, diagnoser
therapy | n | therapy | علاج تأهيلي | die Therapie, Therapien | de therapie, therapieën | en terapi, terapier
vaccine | n | vaccine | لقاح | der Impfstoff, Impfstoffe | het vaccin, vaccins | ett vaccin, vacciner
immune | adj | immune | مناعي | immun | immuun | immun
infection | n | infection | عدوى | die Infektion, Infektionen | de infectie, infecties | en infektion, infektioner
chronic | adj | chronic | مزمن | chronisch | chronisch | kronisk
acute | adj | acute | حاد | akut | acuut | akut
cure | n | cure | شفاء | die Heilung | de genezing | en botemedel, botemedel
prescribe | v | to prescribe | يوصف دواء | verschreiben | voorschrijven | förskriva
side_effect | n | side effect | عرض جانبي | die Nebenwirkung, Nebenwirkungen | de bijwerking, bijwerkingen | en biverkning, biverkningar
placebo | n | placebo | دواء وهمي | das Placebo, Placebos | de placebo, placebo's | en placebo, placebos
control_group | n | control group | مجموعة ضابطة | die Kontrollgruppe, Kontrollgruppen | de controlegroep, controlegroepen | en kontrollgrupp, kontrollgrupper
incidence | n | incidence rate | معدل الحدوث | die Häufigkeit, Häufigkeiten | de incidentie, incidenties | en incidens, incidenser
risk_factor | n | risk factor | عامل خطر | der Risikofaktor, Risikofaktoren | de risicofactor, risicofactoren | en riskfaktor, riskfaktorer
lifestyle | n | lifestyle | نمط حياة | der Lebensstil, Lebensstile | de leefstijl, leefstijlen | en livsstil, livsstilar
nutrition | n | nutrition | تغذية | die Ernährung | de voeding | en näring
obesity | n | obesity | سمنة | die Fettleibigkeit | de obesitas | en fetma
metabolism | n | metabolism | تمثيل غذائي | der Stoffwechsel | de stofwisseling | en ämnesomsättning
genetic | adj | genetic | جيني | genetisch | genetisch | genetisk
hereditary | adj | hereditary | وراثي | erblich | erfelijk | ärftlig
exposure | n | exposure | تعرّض | die Belastung, Belastungen | de blootstelling | en exponering
screening | n | screening | فحص مبكر | die Früherkennung | de screening, screenings | en screening, screeningar
prevention | n | prevention | وقاية | die Vorbeugung | de preventie | en förebyggande
recover | v | to recover | يتعافى | sich erholen | herstellen | tillfriskna
relapse | n | relapse | انتكاسة | der Rückfall, Rückfälle | de terugval, terugvallen | ett återfall, återfall
wellbeing | n | wellbeing | رفاهية نفسية | das Wohlbefinden | het welzijn | en välbefinnande
stress_n | n | stress | إجهاد نفسي | der Stress | de stress | en stress
burnout | n | burnout | إنهاك من الشغل | die Erschöpfung | de burn-out, burn-outs | en utbrändhet
insomnia | n | insomnia | أرق | die Schlaflosigkeit | de slapeloosheid | en sömnlöshet
sedentary | adj | sedentary | قليل الحركة | sitzend | zittend | stillasittande
evidence_based | adj | evidence-based | قائم على الأدلة | evidenzbasiert | evidencebased | evidensbaserad
replicate | v | to replicate a study | يعيد التجربة | wiederholen | repliceren | replikera
mechanism | n | mechanism | آلية | der Mechanismus, Mechanismen | het mechanisme, mechanismen | en mekanism, mekanismer
breakthrough | n | breakthrough | اختراق علمي | der Durchbruch, Durchbrüche | de doorbraak, doorbraken | ett genombrott, genombrott
inconclusive | adj | inconclusive | غير حاسم | ergebnislos | onbeslist | obestämd
promising | adj | promising | واعد | vielversprechend | veelbelovend | lovande
harmful | adj | harmful | ضار | schädlich | schadelijk | skadlig
beneficial | adj | beneficial | مفيد | förderlich | bevorderlijk | fördelaktig
additive | n | additive | مادة مضافة | der Zusatzstoff, Zusatzstoffe | het additief, additieven | en tillsats, tillsatser
contagious | adj | contagious | معدٍ | ansteckend | besmettelijk | smittsam
immune_system | n | immune system | جهاز مناعي | das Immunsystem, Immunsysteme | het immuunsysteem, immuunsystemen | ett immunsystem, immunsystem
diet_n | n | diet | نظام غذائي | die Diät, Diäten | het dieet, diëten | en diet, dieter
supplement | n | food supplement | مكمل غذائي | das Nahrungsergänzungsmittel, Nahrungsergänzungsmittel | het supplement, supplementen | en kosttillskott, kosttillskott
clinical | adj | clinical | إكلينيكي | klinisch | klinisch | klinisk
dosage | n | dosage | مقدار الجرعة | die Dosierung, Dosierungen | de dosering, doseringen | en dosering, doseringar
immunisation | n | immunisation | تحصين | die Immunisierung, Immunisierungen | de immunisatie | en immunisering
pathogen | n | pathogen | مسبب مرض | der Krankheitserreger, Krankheitserreger | de ziekteverwekker, ziekteverwekkers | en patogen, patogener
prevalence | n | prevalence | انتشار المرض | die Verbreitung | de prevalentie | en förekomst, förekomster
prophylaxis | n | prophylaxis | وقاية دوائية | die Prophylaxe | de profylaxe | en profylax
triage | n | triage | فرز الحالات | die Triage | de triage | en triage
""",
    'u06': """

plot | n | plot | حبكة | die Handlung, Handlungen | de verhaallijn, verhaallijnen | en handling, handlingar
screenplay | n | screenplay | سيناريو | das Drehbuch, Drehbücher | het scenario, scenario's | ett manus, manus
director | n | director | مخرج | der Regisseur, Regisseure | de regisseur, regisseurs | en regissör, regissörer
cast | n | cast | فريق الممثلين | die Besetzung, Besetzungen | de cast, casts | en rollbesättning, rollbesättningar
scene | n | scene | مشهد | die Szene, Szenen | de scène, scènes | en scen, scener
shot | n | shot | لقطة | die Einstellung, Einstellungen | het shot, shots | en tagning, tagningar
soundtrack | n | soundtrack | موسيقى الفيلم | der Soundtrack, Soundtracks | de soundtrack, soundtracks | ett soundtrack, soundtrack
cinematography | n | cinematography | تصوير سينمائي | die Kameraarbeit | het camerawerk | en foto, foton
editing | n | editing | مونتاج | der Schnitt, Schnitte | de montage, montages | en klippning, klippningar
narration | n | narration | سرد | die Erzählstimme, Erzählstimmen | de vertelstem, vertelstemmen | en berättarröst, berättarröster
dialogue | n | dialogue | حوار | der Dialog, Dialoge | de dialoog, dialogen | en dialog, dialoger
flashback | n | flashback | استرجاع | die Rückblende, Rückblenden | de flashback, flashbacks | en tillbakablick, tillbakablickar
sequel | n | sequel | جزء تاني | die Fortsetzung, Fortsetzungen | het vervolg, vervolgen | en uppföljare, uppföljare
genre | n | genre | نوع فني | das Genre, Genres | het genre, genres | en genre, genrer
documentary | n | documentary | فيلم وثائقي | die Dokumentation, Dokumentationen | de documentaire, documentaires | en dokumentär, dokumentärer
animation | n | animation | رسوم متحركة | der Animationsfilm, Animationsfilme | de animatiefilm, animatiefilms | en animerad film, animerade filmer
subtitle | n | subtitle | ترجمة مكتوبة | der Untertitel, Untertitel | de ondertitel, ondertitels | en undertext, undertexter
dubbing | n | dubbing | دبلجة | die Synchronisation, Synchronisationen | de nasynchronisatie, nasynchronisaties | en dubbning, dubbningar
performance | n | performance, acting | أداء | die Darbietung, Darbietungen | de vertolking, vertolkingen | en tolkning, tolkningar
character | n | character | شخصية | die Figur, Figuren | het personage, personages | en gestalt, gestalter
antagonist | n | antagonist | شخصية معارضة | der Gegenspieler, Gegenspieler | de tegenspeler, tegenspelers | en motståndare, motståndare
nuance | n | nuance | فرق دقيق | die Nuance, Nuancen | de nuance, nuances | en nyans, nyanser
subtle | adj | subtle | دقيق وخفي | subtil | subtiel | subtil
gripping | adj | gripping | بيشد الانتباه | packend | meeslepend | fängslande
tedious | adj | tedious | ممل | langatmig | langdradig | långtråkig
overrated | adj | overrated | مبالغ في تقييمه | überbewertet | overschat | överskattad
cliche | n | cliché | فكرة مستهلكة | das Klischee, Klischees | het cliché, clichés | en kliché, klichéer
ironic | adj | ironic | ساخر بشكل غير مباشر | ironisch | ironisch | ironisk
satirical | adj | satirical | ساخر | satirisch | satirisch | satirisk
melodramatic | adj | melodramatic | عاطفي زيادة | melodramatisch | melodramatisch | melodramatisk
slow_paced | adj | slow-paced | بطيء الإيقاع | langsam erzählt | traag | långsam
unconventional | adj | unconventional | غير تقليدي | unkonventionell | onconventioneel | okonventionell
vivid | adj | vivid | حيوي واضح | lebendig | levendig | levande
bleak | adj | bleak | كئيب | trostlos | troosteloos | dyster
evocative | adj | evocative | بيوحي بمشاعر | stimmungsvoll | sfeervol | stämningsfull
acclaimed | adj | acclaimed | مشهود له | gefeiert | geprezen | hyllad
box_office | n | box office | إيرادات الفيلم | die Kinokasse, Kinokassen | de bioscoopopbrengst, bioscoopopbrengsten | en biljettintäkt, biljettintäkter
premiere | n | premiere | عرض أول | die Premiere, Premieren | de première, premières | en premiär, premiärer
festival | n | festival | مهرجان | das Festival, Festivals | het festival, festivals | en festival, festivaler
jury | n | jury | لجنة تحكيم | die Jury, Jurys | de jury, jury's | en jury, juryer
adaptation | n | adaptation | اقتباس | die Verfilmung, Verfilmungen | de verfilming, verfilmingen | en filmatisering, filmatiseringar
remake | n | remake | إعادة إنتاج | das Remake, Remakes | de remake, remakes | en nyinspelning, nyinspelningar
spoiler | n | spoiler | حرق الأحداث | der Spoiler, Spoiler | de spoiler, spoilers | en spoiler, spoilers
pacing | n | pacing | إيقاع الأحداث | das Tempo | het tempo | en takt, takter
montage | n | montage | تجميع مشاهد | die Montage, Montagen | de montage, montages | en montage, montage
cameo | n | cameo | ظهور قصير | der Gastauftritt, Gastauftritte | de gastrol, gastrollen | en gästroll, gästroller
scriptwriter | n | scriptwriter | كاتب السيناريو | der Drehbuchautor, Drehbuchautoren | de scenarioschrijver, scenarioschrijvers | en manusförfattare, manusförfattare
premise_story | n | premise of a story | فكرة أساسية | die Ausgangslage, Ausgangslagen | het uitgangspunt, uitgangspunten | en utgångspunkt, utgångspunkter
symbolism | n | symbolism | رمزية | die Symbolik | de symboliek | en symbolik
realism | n | realism | واقعية | der Realismus | het realisme | en realism
leitmotif | n | leitmotif | فكرة موسيقية متكررة | das Leitmotiv, Leitmotive | het leidmotief, leidmotieven | en ledmotiv, ledmotiv
mise_en_scene | n | mise en scène | إخراج المشهد | die Inszenierung, Inszenierungen | de enscenering, ensceneringen | en iscensättning, iscensättningar
episodic | adj | episodic | متقطع الأحداث | episodisch | episodisch | episodisk
neo_realism | n | neorealism | واقعية جديدة | der Neorealismus | het neorealisme | en neorealism
retrospective | n | retrospective | معرض استعادي | die Retrospektive, Retrospektiven | de retrospectieve, retrospectieven | en retrospektiv, retrospektiv
""",
    'u07': """

belonging | n | belonging | إحساس بالانتماء | die Zugehörigkeit | het gevoel erbij te horen | en tillhörighet
homeland | n | homeland | وطن | die Heimat | het thuisland, thuislanden | en hemland, hemländer
exile | n | exile | منفى | das Exil | de ballingschap | en exil, exiler
diaspora | n | diaspora | شتات | die Diaspora | de diaspora | en diaspora, diasporor
nostalgia | n | nostalgia | حنين للماضي | die Nostalgie | de nostalgie | en nostalgi
roots | n | roots | جذور | die Wurzeln | de wortels | en rötter
heritage | n | heritage | تراث | das Erbe | de erfenis | en arv
identity | n | identity | هوية | die Identität, Identitäten | de identiteit, identiteiten | en identitet, identiteter
integration | n | integration | اندماج | die Integration | de integratie | en integration
assimilate | v | to assimilate | يذوب في المجتمع | sich anpassen | assimileren | assimileras
immigrant | n | immigrant | مهاجر | der Einwanderer, Einwanderer | de immigrant, immigranten | en invandrare, invandrare
emigrate | v | to emigrate | يهاجر | auswandern | emigreren | emigrera
second_generation | n | second generation | الجيل التاني | die zweite Generation | de tweede generatie | en andra generationen
dual_citizenship | n | dual citizenship | جنسية مزدوجة | die doppelte Staatsbürgerschaft | de dubbele nationaliteit | en dubbelt medborgarskap
longing | n | longing | شوق | die Sehnsucht, Sehnsüchte | het verlangen | en längtan
displacement | n | displacement | تهجير | die Vertreibung | de ontheemding | en fördrivning
shelter | n | shelter | مأوى | die Unterkunft, Unterkünfte | de opvang | en skydd
refuge | n | refuge | ملجأ | die Zuflucht, Zufluchten | de toevlucht | en tillflykt, tillflykter
makeshift | adj | makeshift | مؤقت مرتجل | behelfsmäßig | geïmproviseerd | provisorisk
settle_down | v | to settle down | يستقر | sich niederlassen | zich vestigen | slå sig ner
transient | adj | transient | عابر | vorübergehend | tijdelijk | tillfällig
rooted | adj | rooted | متجذر | verwurzelt | geworteld | rotad
bilingual | adj | bilingual | ثنائي اللغة | zweisprachig | tweetalig | tvåspråkig
accent_n | n | accent | لكنة | der Akzent, Akzente | het accent, accenten | en brytning, brytningar
native_speaker | n | native speaker | متحدث أصلي | der Muttersprachler, Muttersprachler | de moedertaalspreker, moedertaalsprekers | en modersmålstalare, modersmålstalare
mother_tongue | n | mother tongue | اللغة الأم | die Muttersprache, Muttersprachen | de moedertaal, moedertalen | en modersmål, modersmål
switch_language | v | to switch languages | يبدّل اللغة | die Sprache wechseln | van taal wisselen | byta språk
foreign | adj | foreign | أجنبي | fremd | buitenlands | främmande
familiar | adj | familiar | مألوف | vertraut | vertrouwd | bekant
estranged | adj | estranged | بعيد عن أهله | entfremdet | vervreemd | främmande för
attachment | n | emotional attachment | تعلّق | die Bindung, Bindungen | de binding, bindingen | en anknytning, anknytningar
uprooted | adj | uprooted | مقتلع من جذوره | entwurzelt | ontworteld | uppryckt
returnee | n | returnee | عايد لبلده | der Rückkehrer, Rückkehrer | de terugkeerder, terugkeerders | en återvändare, återvändare
border_crossing | n | border crossing | معبر حدودي | der Grenzübergang, Grenzübergänge | de grensovergang, grensovergangen | en gränsövergång, gränsövergångar
permit_n | n | permit | تصريح | die Genehmigung, Genehmigungen | de vergunning, vergunningen | en tillstånd, tillstånd
citizenship | n | citizenship | جنسية | die Staatsbürgerschaft, Staatsbürgerschaften | het staatsburgerschap | en medborgarskap
naturalise | v | to naturalise | يمنح الجنسية | einbürgern | naturaliseren | naturalisera
deport | v | to deport | يطرد من البلد | abschieben | uitzetten | utvisa
discrimination | n | discrimination | تمييز | die Diskriminierung, Diskriminierungen | de discriminatie | en diskriminering
prejudice | n | prejudice | تحامل | das Vorurteil, Vorurteile | het vooroordeel, vooroordelen | en fördom, fördomar
stereotype | n | stereotype | صورة نمطية | das Stereotyp, Stereotype | het stereotype, stereotypen | en stereotyp, stereotyper
inclusion | n | inclusion | شمول | die Inklusion | de inclusie | en inkludering
coexist | v | to coexist | يتعايش | zusammenleben | samenleven | samexistera
hybrid | adj | hybrid | هجين | hybrid | hybride | hybrid
bittersweet | adj | bittersweet | حلو ومرّ | bittersüß | bitterzoet | bitterljuv
ancestor | n | ancestor | جدّ من الأجداد | der Vorfahre, Vorfahren | de voorouder, voorouders | en förfader, förfäder
tradition | n | tradition | تقليد | die Tradition, Traditionen | de traditie, tradities | en tradition, traditioner
custom_n | n | custom | عادة | die Sitte, Sitten | de gewoonte, gewoonten | en sed, seder
ethnography | n | ethnography | دراسة إثنوغرافية | die Ethnografie, Ethnografien | de etnografie | en etnografi, etnografier
hyphenated | adj | hyphenated identity | هوية مركبة | mit Bindestrich | met koppelteken | med bindestreck
assimilationist | adj | assimilationist | اندماجي | assimilationistisch | assimilationistisch | assimilationsinriktad
transnational | adj | transnational | عابر للحدود | transnational | transnationaal | transnationell
second_home | n | second home | وطن تاني | die zweite Heimat | het tweede thuisland | en andra hemland
""",
    'u08': """

humour | n | humour | حس دعابة | der Humor | de humor | en humor
sarcasm | n | sarcasm | سخرية لاذعة | der Sarkasmus | het sarcasme | en sarkasm
pun | n | pun | تلاعب لفظي | das Wortspiel, Wortspiele | de woordspeling, woordspelingen | en ordvits, ordvitsar
wit | n | wit | سرعة بديهة | der Witz, Witze | de gevatheid | en kvickhet, kvickheter
punchline | n | punchline | قفلة النكتة | die Pointe, Pointen | de clou, clous | en poäng, poänger
banter | n | banter | هزار بين الأصحاب | der Wortwitz | de geplaag | en smågnabb
mockery | n | mockery | استهزاء | der Spott | de spot | en hån
embarrassment | n | embarrassment | إحراج | die Verlegenheit, Verlegenheiten | de gêne | en pinsamhet, pinsamheter
awkward | adj | awkward | محرج | peinlich | ongemakkelijk | pinsam
blush | v | to blush | يحمرّ وشه | erröten | blozen | rodna
misunderstand | v | to misunderstand | يفهم غلط | missverstehen | verkeerd begrijpen | missförstå
mistranslate | v | to mistranslate | يترجم غلط | falsch übersetzen | verkeerd vertalen | felöversätta
literal | adj | literal | حرفي | wörtlich | letterlijk | ordagrann
figurative | adj | figurative | مجازي | übertragen | figuurlijk | bildlig
idiom | n | idiom | تعبير اصطلاحي | die Redewendung, Redewendungen | de uitdrukking, uitdrukkingen | en idiom, idiom
proverb | n | proverb | مثل | das Sprichwort, Sprichwörter | het spreekwoord, spreekwoorden | en ordspråk, ordspråk
colloquial | adj | colloquial | عامي | umgangssprachlich | informeel | vardaglig
slang | n | slang | كلام الشارع | der Slang | het slang | en slang
intonation | n | intonation | نغمة الكلام | die Satzmelodie, Satzmelodien | de intonatie | en satsmelodi, satsmelodier
ambiguity | n | ambiguity | غموض | die Mehrdeutigkeit, Mehrdeutigkeiten | de dubbelzinnigheid | en tvetydighet, tvetydigheter
wordplay | n | wordplay | لعب بالألفاظ | die Wortspielerei | het woordspel | en ordlek, ordlekar
hilarious | adj | hilarious | مضحك جدًا | urkomisch | hilarisch | urkul
ridiculous | adj | ridiculous | سخيف | lächerlich | belachelijk | löjlig
self_deprecating | adj | self-deprecating | بيهزر على نفسه | selbstironisch | zelfspot | självironisk
tease | v | to tease | يتنمّر بشكل ودي | necken | plagen | retas med
offence | n | offence | إساءة | die Kränkung, Kränkungen | de belediging, beledigingen | en kränkning, kränkningar
taboo | n | taboo | محرّم | das Tabu, Tabus | het taboe, taboes | en tabu, tabun
tactful | adj | tactful | لبق | taktvoll | tactvol | taktfull
faux_pas | n | faux pas | زلة | der Fauxpas, Fauxpas | de faux pas, faux pas | en fadäs, fadäser
anecdote | n | anecdote | طرفة | die Anekdote, Anekdoten | de anekdote, anekdotes | en anekdot, anekdoter
comical | adj | comical | مضحك | komisch | komisch | komisk
deadpan | adj | deadpan | بوش جامد | trocken | droog | torr
exaggeration | n | exaggeration | مبالغة | die Übertreibung, Übertreibungen | de overdrijving, overdrijvingen | en överdrift, överdrifter
understatement | n | understatement | تهوين | die Untertreibung, Untertreibungen | het understatement, understatements | en underdrift, underdrifter
mimic | v | to mimic | يقلّد | nachahmen | nadoen | härma
gesture | n | gesture | إيماءة | die Geste, Gesten | het gebaar, gebaren | en gest, gester
facial_expression | n | facial expression | تعبير الوش | der Gesichtsausdruck, Gesichtsausdrücke | de gezichtsuitdrukking, gezichtsuitdrukkingen | en ansiktsuttryck, ansiktsuttryck
double_meaning | n | double meaning | معنى مزدوج | die Doppelbedeutung, Doppelbedeutungen | de dubbele betekenis | en dubbelbetydelse, dubbelbetydelser
misunderstanding | n | misunderstanding | سوء فهم | das Missverständnis, Missverständnisse | het misverstand, misverstanden | ett missförstånd, missförstånd
stammer | v | to stammer | يتلعثم | stottern | stotteren | stamma
mishearing | n | mishearing | سماع غلط | das Verhören | het misverstaan | en felhörning, felhörningar
joke_n | n | joke | نكتة | der Scherz, Scherze | de grap, grappen | ett skämt, skämt
laugh_off | v | to laugh off | يهزّها ضحك | weglachen | weglachen | skratta bort
irony | n | irony | مفارقة ساخرة | die Ironie | de ironie | en ironi
awkward_silence | n | awkward silence | صمت محرج | die peinliche Stille | de ongemakkelijke stilte | en pinsam tystnad
nonsense | n | nonsense | كلام فاضي | der Unsinn | de onzin | en nonsens
wisecrack | n | wisecrack | تعليق ساخر | der Spruch, Sprüche | de kwinkslag, kwinkslagen | en spydighet, spydigheter
double_entendre | n | double entendre | تلميح بمعنيين | die Zweideutigkeit, Zweideutigkeiten | de dubbelzinnigheid, dubbelzinnigheden | en dubbeltydighet, dubbeltydigheter
farce | n | farce | مهزلة | die Farce, Farcen | de klucht, kluchten | en fars, farser
satire | n | satire | هجاء ساخر | die Satire, Satiren | de satire, satires | en satir, satirer
lampoon | n | lampoon | هجاء لاذع | die Schmähschrift, Schmähschriften | de hekeldicht | en smädeskrift, smädeskrift
levity | n | levity | خفة وعدم جدية | die Leichtfertigkeit | de lichtzinnigheid | en lättsinne
""",
    'u09': """

algorithm | n | algorithm | خوارزمية | der Algorithmus, Algorithmen | het algoritme, algoritmen | en algoritm, algoritmer
automate | v | to automate | يؤتمت | automatisieren | automatiseren | automatisera
opaque | adj | opaque | غير شفاف | undurchsichtig | ondoorzichtig | ogenomtränglig
transparency | n | transparency | شفافية | die Transparenz | de transparantie | en transparens
profiling | n | profiling | تنميط | das Profiling | de profilering | en profilering
credit_score | n | credit score | تقييم ائتماني | die Bonität, Bonitäten | de kredietscore, kredietscores | en kreditvärdighet, kreditvärdigheter
loan | n | loan | قرض | das Darlehen, Darlehen | de lening, leningen | ett lån, lån
applicant | n | applicant | متقدم للطلب | der Bewerber, Bewerber | de sollicitant, sollicitanten | en sökande, sökande
recruitment | n | recruitment | توظيف | die Personalbeschaffung | de werving | en rekrytering
shortlist | n | shortlist | قائمة مختصرة | die Vorauswahl, Vorauswahlen | de shortlist, shortlists | en slutlista, slutlistor
reject | v | to reject | يرفض | ablehnen | afwijzen | avvisa
algorithmic_bias | n | algorithmic bias | تحيّز الخوارزمية | die algorithmische Verzerrung | de algoritmische vertekening | en algoritmisk snedvridning
accountability | n | accountability | مساءلة | die Rechenschaftspflicht | de verantwoordingsplicht | en redovisningsskyldighet
audit | n | audit | تدقيق | die Prüfung, Prüfungen | de audit, audits | en revision, revisioner
regulation_ai | n | regulation | تنظيم | die Regulierung, Regulierungen | de regulering, reguleringen | en reglering, regleringar
safeguard_v | v | to safeguard | يحمي | absichern | waarborgen | trygga
discriminate | v | to discriminate | يميّز ضد | benachteiligen | benadelen | diskriminera
unintended | adj | unintended | غير مقصود | unbeabsichtigt | onbedoeld | oavsiktlig
consequence | n | consequence | نتيجة | die Folge, Folgen | het gevolg, gevolgen | en konsekvens, konsekvenser
human_oversight | n | human oversight | إشراف بشري | die menschliche Aufsicht | het menselijk toezicht | en mänsklig tillsyn
black_box | n | black box | صندوق أسود | die Blackbox, Blackboxen | de blackbox, blackboxen | en svart låda, svarta lådor
predictive | adj | predictive | تنبؤي | vorhersagend | voorspellend | förutsägande
informed_consent | n | informed consent | موافقة مستنيرة | die informierte Einwilligung | de geïnformeerde toestemming | en informerat samtycke
anonymise | v | to anonymise | يخفي الهوية | anonymisieren | anonymiseren | avidentifiera
accountability_gap | n | accountability gap | فراغ في المسؤولية | die Verantwortungslücke, Verantwortungslücken | de verantwoordelijkheidskloof, verantwoordelijkheidskloven | en ansvarslucka, ansvarsluckor
fairness_check | n | fairness check | فحص العدالة | die Fairnessprüfung, Fairnessprüfungen | de fairnesscontrole, fairnesscontroles | en rättviseprövning, rättviseprövningar
explainable | adj | explainable | قابل للتفسير | erklärbar | uitlegbaar | förklarbar
traceable | adj | traceable | قابل للتتبع | nachvollziehbar | traceerbaar | spårbar
deploy_model | v | to deploy a model | يشغّل نموذجًا | ein Modell einsetzen | een model inzetten | driftsätta en modell
scalable | adj | scalable | قابل للتوسع | skalierbar | schaalbaar | skalbar
unforeseen | adj | unforeseen | غير متوقع | unvorhergesehen | onvoorzien | oförutsedd
mitigate | v | to mitigate | يخفف الأثر | abschwächen | mitigeren | mildra
override | v | to override | يتجاوز قرار | überstimmen | overrulen | åsidosätta
opt_out | v | to opt out | ينسحب | widersprechen | zich afmelden | avanmäla sig
data_breach | n | data breach | تسريب بيانات | die Datenpanne, Datenpannen | de datalek, datalekken | en dataintrång, dataintrång
sensitive_data | n | sensitive data | بيانات حساسة | die sensiblen Daten | de gevoelige gegevens | en känsliga uppgifter
scrutiny | n | scrutiny | تدقيق دقيق | die genaue Prüfung | het nauwgezette toezicht | en granskning, granskningar
precaution | n | precaution | احتياط | die Vorsichtsmaßnahme, Vorsichtsmaßnahmen | de voorzorgsmaatregel, voorzorgsmaatregelen | en försiktighetsåtgärd, försiktighetsåtgärder
inherent | adj | inherent | متأصل | inhärent | inherent | inneboende
systemic | adj | systemic | نظامي | systemisch | systemisch | systemisk
withdraw_consent | v | to withdraw consent | يسحب الموافقة | die Einwilligung widerrufen | de toestemming intrekken | återkalla samtycke
job_application | n | job application | طلب توظيف | die Bewerbung, Bewerbungen | de sollicitatie, sollicitaties | en jobbansökan, jobbansökningar
interpretability | n | interpretability | قابلية التفسير | die Interpretierbarkeit | de interpreteerbaarheid | en tolkningsbarhet
dataset | n | dataset | مجموعة بيانات | der Datensatz, Datensätze | de dataset, datasets | en datamängd, datamängder
fine_tune | v | to fine-tune a model | يضبط النموذج بدقة | feinabstimmen | fijn afstellen | finjustera
benchmark | n | benchmark | اختبار مرجعي | der Maßstab, Maßstäbe | de maatstaf, maatstaven | en riktmärke, riktmärken
hallucination | n | hallucination | هلوسة النموذج | die Halluzination, Halluzinationen | de hallucinatie, hallucinaties | en hallucination, hallucinationer
""",
    'u10': """

region | n | region | منطقة | die Region, Regionen | de regio, regio's | en region, regioner
provincial | adj | provincial | إقليمي | provinziell | provinciaal | provinsiell
urban | adj | urban | حضري | städtisch | stedelijk | urbana
rural | adj | rural | ريفي | ländlich | landelijk | landsbygds-
outskirts | n | outskirts | ضواحي | der Stadtrand | de buitenwijken | en utkant
municipality | n | municipality | بلدية | die Gemeinde, Gemeinden | de gemeente, gemeenten | en kommun, kommuner
province | n | province | مقاطعة | die Provinz, Provinzen | de provincie, provincies | en provins, provinser
rivalry | n | rivalry | تنافس | die Rivalität, Rivalitäten | de rivaliteit, rivaliteiten | en rivalitet, rivaliteter
local_specialty | n | local speciality | أكلة بلدية | die Spezialität, Spezialitäten | de streekgerecht, streekgerechten | en lokalspecialitet, lokalspecialiteter
outsider | n | outsider | غريب عن المكان | der Außenstehende, Außenstehende | de buitenstaander, buitenstaanders | en utomstående, utomstående
insider | n | insider | ابن البلد | der Einheimische, Einheimische | de insider, insiders | en insider, insiders
community | n | community | مجتمع محلي | die Gemeinschaft, Gemeinschaften | de gemeenschap, gemeenschappen | en gemenskap, gemenskaper
neighbourhood | n | neighbourhood | حي | die Nachbarschaft, Nachbarschaften | de buurt, buurten | en grannskap, grannskap
suburb | n | suburb | ضاحية | der Vorort, Vororte | de voorstad, voorsteden | en förort, förorter
commute | v | to commute | يتنقل للشغل | pendeln | pendelen | pendla
infrastructure | n | infrastructure | بنية تحتية | die Infrastruktur, Infrastrukturen | de infrastructuur | en infrastruktur, infrastrukturer
transport_network | n | transport network | شبكة مواصلات | das Verkehrsnetz, Verkehrsnetze | het vervoersnetwerk, vervoersnetwerken | en transportnät, transportnät
motorway | n | motorway | طريق سريع | die Autobahn, Autobahnen | de snelweg, snelwegen | en motorväg, motorvägar
fare | n | fare | تذكرة مواصلات | der Fahrpreis, Fahrpreise | de ritprijs, ritprijzen | en biljettpris, biljettpriser
timetable | n | timetable | جدول مواعيد | der Fahrplan, Fahrpläne | de dienstregeling, dienstregelingen | en tidtabell, tidtabeller
punctuality | n | punctuality | الالتزام بالمواعيد | die Pünktlichkeit | de stiptheid | en punktlighet
mentality | n | mentality | عقلية | die Mentalität, Mentalitäten | de mentaliteit, mentaliteiten | en mentalitet, mentaliteter
hospitality | n | hospitality | كرم الضيافة | die Gastfreundschaft | de gastvrijheid | en gästfrihet
conservative | adj | conservative | محافظ | konservativ | conservatief | konservativ
progressive | adj | progressive | تقدمي | fortschrittlich | vooruitstrevend | progressiv
secular | adj | secular | علماني | säkular | seculier | sekulär
devout | adj | devout | متديّن | fromm | vroom | from
carnival | n | carnival | كرنفال | der Karneval | het carnaval | en karneval, karnevaler
folk | adj | folk | شعبي | volkstümlich | volks- | folklig
costume | n | costume | زيّ شعبي | die Tracht, Trachten | de klederdracht, klederdrachten | en folkdräkt, folkdräkter
craft | n | craft | حرفة | das Handwerk | het ambacht, ambachten | en hantverk, hantverk
brewery | n | brewery | مصنع بيرة | die Brauerei, Brauereien | de brouwerij, brouwerijen | en bryggeri, bryggerier
coastline | n | coastline | ساحل | die Küste, Küsten | de kustlijn, kustlijnen | en kustlinje, kustlinjer
mountain_range | n | mountain range | سلسلة جبال | das Gebirge, Gebirge | het gebergte, gebergten | en bergskedja, bergskedjor
lowland | n | lowland | سهل | das Tiefland | het laagland | en lågland, lågland
climate_zone | n | climate zone | منطقة مناخية | die Klimazone, Klimazonen | de klimaatzone, klimaatzones | en klimatzon, klimatzoner
distinct | adj | distinct | متمايز | ausgeprägt | uitgesproken | utpräglad
peculiar | adj | peculiar | غريب ومميز | eigentümlich | eigenaardig | egendomlig
prevail | v | to prevail | يسود | vorherrschen | heersen | råda
differ | v | to differ | يختلف | sich unterscheiden | verschillen | skilja sig
homogeneous | adj | homogeneous | متجانس | homogen | homogeen | homogen
diverse | adj | diverse | متنوع | vielfältig | divers | mångfaldig
clannish | adj | clannish | متعصب لأهله | cliquenhaft | kliekerig | klickig
identity_marker | n | identity marker | علامة هوية | das Identitätsmerkmal, Identitätsmerkmale | het identiteitskenmerk, identiteitskenmerken | en identitetsmarkör, identitetsmarkörer
local_dialect | n | local dialect | لهجة محلية | der Ortsdialekt, Ortsdialekte | het streekdialect, streekdialecten | en ortens dialekt, ortens dialekter
misconception | n | misconception | فكرة خاطئة | die Fehlvorstellung, Fehlvorstellungen | de misvatting, misvattingen | en missuppfattning, missuppfattningar
counterpart | n | counterpart | نظير | das Gegenüber | de tegenhanger, tegenhangers | en motsvarighet, motsvarigheter
adapt | v | to adapt | يتأقلم | sich anpassen — | zich aanpassen | anpassa sig
patois | n | patois | لهجة محلية قديمة | der Dialekt, Dialekte | het dialect, dialecten | en traktensmål
parish | n | parish | أبرشية | die Pfarrei, Pfarreien | de parochie, parochies | en församling, församlingar
market_town | n | market town | بلدة سوق | die Kleinstadt, Kleinstädte | de marktstad, marktsteden | en småstad, småstäder
upland | n | upland | مرتفعات | das Hochland | het hoogland | en högland
coastal | adj | coastal | ساحلي | an der Küste | kust- | kustnära
""",
    'u11': """

summarise | v | to summarise | يلخّص | zusammenfassen | samenvatten | sammanfatta
takeaway | n | key takeaway | الخلاصة | die Kernaussage, Kernaussagen | de kernboodschap, kernboodschappen | en huvudbudskap, huvudbudskap
key_point | n | key point | نقطة أساسية | der Kernpunkt, Kernpunkte | het kernpunt, kernpunten | en huvudpunkt, huvudpunkter
agenda | n | agenda | جدول أعمال | die Tagesordnung, Tagesordnungen | de agenda, agenda's | en dagordning, dagordningar
handout | n | handout | ورقة توزيع | das Handout, Handouts | de handout, handouts | en handout, handouts
slide | n | slide | شريحة عرض | die Folie, Folien | de dia, dia's | en bild, bilder
chart | n | chart | رسم بياني | das Diagramm, Diagramme | de grafiek, grafieken | en diagram, diagram
trend | n | trend | اتجاه | der Trend, Trends | de trend, trends | en trend, trender
forecast | n | forecast | توقع | die Prognose, Prognosen | de prognose, prognoses | en prognos, prognoser
estimate_n | n | estimate | تقدير | die Schätzung, Schätzungen | de schatting, schattingen | en uppskattning, uppskattningar
highlight | v | to highlight | يبرز | hervorheben | benadrukken | framhäva
transition | n | transition | انتقال | der Übergang, Übergänge | de overgang, overgangen | en övergång, övergångar
signpost | v | to signpost | يوجّه الكلام | gliedern | structureren | vägleda
audience | n | audience | جمهور | das Publikum | het publiek | en publik, publiker
engage | v | to engage the audience | يجذب الجمهور | einbeziehen | betrekken | engagera
closing | n | closing | ختام | der Abschluss, Abschlüsse | de afsluiting, afsluitingen | en avslutning, avslutningar
recommend | v | to recommend | يوصي | empfehlen | aanbevelen | rekommendera
recommendation | n | recommendation | توصية | die Empfehlung, Empfehlungen | de aanbeveling, aanbevelingen | en rekommendation, rekommendationer
next_step | n | next step | الخطوة الجاية | der nächste Schritt | de volgende stap | en nästa steg
call_to_action | n | call to action | دعوة للتحرك | der Handlungsaufruf, Handlungsaufrufe | de oproep tot actie | en uppmaning, uppmaningar
persuasive | adj | persuasive | مقنع | überzeugend | overtuigend | övertygande
concise | adj | concise | موجز | prägnant | bondig | koncis
articulate | adj | articulate | فصيح | ausdrucksstark | welbespraakt | vältalig
rehearse | v | to rehearse | يتدرب على العرض | proben | oefenen | repetera
timing | n | timing | توقيت | das Timing | de timing | en tajming
overrun | v | to overrun | يتجاوز الوقت | überziehen | uitlopen | dra över
eye_contact | n | eye contact | تواصل بصري | der Blickkontakt | het oogcontact | en ögonkontakt
body_language | n | body language | لغة الجسد | die Körpersprache | de lichaamstaal | en kroppsspråk
confidence | n | confidence | ثقة بالنفس | das Selbstvertrauen | het zelfvertrouwen | en självförtroende
stage_fright | n | stage fright | رهبة المنصة | das Lampenfieber | de plankenkoorts | en scenskräck
applause | n | applause | تصفيق | der Applaus | het applaus | en applåd, applåder
wrap_up | v | to wrap up | يختم | abschließen | afronden | avrunda
credible | adj | credible | موثوق | glaubwürdig | geloofwaardig | trovärdig
substantiate | v | to substantiate | يدعم بالأدلة | belegen | onderbouwen | styrka
rebut | v | to rebut | يفنّد حجة | entkräften | weerleggen — | vederlägga
counterargument | n | counterargument | حجة مضادة | das Gegenargument, Gegenargumente | het tegenargument, tegenargumenten | en motargument, motargumenter
concede | v | to concede | يعترف بصحة نقطة | einräumen | toegeven | medge
structure_n | n | structure | هيكل | die Gliederung, Gliederungen | de opbouw, opbouwen | en struktur, strukturer
relevance | n | relevance | صلة بالموضوع | die Relevanz | de relevantie | en relevans
clarity | n | clarity | وضوح | die Klarheit | de helderheid | en klarhet
conclusion_slide | n | concluding slide | شريحة الختام | die Schlussfolie, Schlussfolien | de slotdia, slotdia's | en avslutningsbild, avslutningsbilder
question_round | n | question round | مداخلات | die Fragerunde, Fragerunden | de vragenronde, vragenrondes | en frågestund, frågestunder
field_question | v | to take questions | يجاوب على الأسئلة | Fragen beantworten | vragen beantwoorden | besvara frågor
rebuttal | n | rebuttal | رد على حجة | die Widerlegung, Widerlegungen | de weerlegging, weerleggingen | en vederläggning, vederläggningar
opener_n | n | opening (of a talk) | افتتاحية | der Einstieg, Einstiege | de opening, openingen | en inledning, inledningar
rhetorical_question | n | rhetorical question | سؤال بلاغي | die rhetorische Frage, rhetorische Fragen | de retorische vraag, retorische vragen | en retorisk fråga, retoriska frågor
signposting | n | signposting | توجيه الكلام | die Gliederungssignale | de structuurwoorden | en strukturmarkörer
summation | n | summation | تلخيص ختامي | die Zusammenfassung, Zusammenfassungen | de samenvatting, samenvattingen | en sammanfattning, sammanfattningar
""",
}

SENTENCES = {
    'u01': """

The method of this study is described in the abstract. | منهج الدراسة دي موصوف في ملخص البحث. | Die Methode dieser Studie wird im Abstract beschrieben. | De methode van deze studie wordt in het abstract beschreven. | Metoden för den här studien beskrivs i abstraktet.
The source is cited in a footnote and listed in the bibliography. | المصدر مذكور في هامش وفي قائمة المراجع. | Die Quelle wird in einer Fußnote angeführt und in der Bibliografie aufgeführt. | De bron wordt in een voetnoot aangehaald en in de bibliografie vermeld. | Källan hänvisas till i en fotnot och finns med i bibliografin.
The assumption is plausible, but the findings are ambiguous. | الافتراض معقول، بس نتايج البحث غامضة. | Die Annahme ist plausibel, aber die Befunde sind mehrdeutig. | De aanname is plausibel, maar de bevindingen zijn dubbelzinnig. | Antagandet är rimligt, men fynden är tvetydiga.
A thorough evaluation of the data is therefore necessary. | لازم تقييم دقيق للبيانات من ثم. | Eine gründliche Bewertung der Daten ist daher notwendig. | Een grondige beoordeling van de gegevens is daarom nodig. | En grundlig utvärdering av data är därför nödvändig.
The dissertation went through peer review and came back with an erratum. | الرسالة عدّت على التحكيم العلمي ورجعت بتصحيح. | Die Dissertation durchlief die Begutachtung und kam mit einem Erratum zurück. | De dissertatie doorliep de peerreview en kwam terug met een errata. | Doktorsavhandlingen gick igenom sakkunniggranskningen och kom tillbaka med en errata.
The examiner and the supervisor discussed the transcript and the appendix. | الممتحن والمشرف ناقشوا بيان الدرجات والملحق. | Der Prüfer und der Betreuer besprachen die Studienleistungen und den Anhang. | De examinator en de begeleider bespraken de cijferlijst en de bijlage. | Examinatorn och handledaren diskuterade betygsutdraget och bilagan.
""",
    'u02': """

Freedom and security are in tension: every restriction must be proportionate. | الحرية والأمان في شد بينهم: كل قيد لازم يكون متناسب. | Freiheit und Sicherheit stehen in Spannung: Jede Einschränkung muss verhältnismäßig sein. | Vrijheid en veiligheid staan op gespannen voet: elke beperking moet evenredig zijn. | Frihet och säkerhet står i spänning: varje inskränkning måste vara proportionerlig.
Surveillance is intrusive unless the state can justify it. | المراقبة متطفّلة إلا لو الدولة قدرت تبرّرها. | Überwachung ist übergriffig, wenn der Staat sie nicht rechtfertigen kann. | Toezicht is opdringerig als de staat het niet kan rechtvaardigen. | Övervakning är påträngande om staten inte kan rättfärdiga den.
Citizens tolerate restrictions only while the authorities stay transparent. | المواطنين بيتحملوا القيود بس طول ما السلطات شفافة. | Bürger dulden Einschränkungen nur, solange die Behörden transparent bleiben. | Burgers tolereren beperkingen alleen zolang de autoriteiten transparant blijven. | Medborgare tolererar inskränkningar bara så länge myndigheterna är transparenta.
The debate is controversial, but the compromise is inevitable. | النقاش مثير للجدل، بس الحل الوسط محتوم. | Die Debatte ist umstritten, aber der Kompromiss ist unvermeidlich. | Het debat is omstreden, maar het compromis is onvermijdelijk. | Debatten är omstridd, men kompromissen är oundviklig.
Freedom and security are in tension: every restriction must be proportionate. | الحرية والأمان في شد بينهم: كل قيد لازم يكون متناسب. | Freiheit und Sicherheit stehen in Spannung: Jede Einschränkung muss verhältnismäßig sein. | Vrijheid en veiligheid staan op gespannen voet: elke beperking moet evenredig zijn. | Frihet och säkerhet står i spänning: varje inskränkning måste vara proportionerlig.
Surveillance is intrusive unless the state can justify it. | المراقبة متطفّلة إلا لو الدولة قدرت تبرّرها. | Überwachung ist übergriffig, wenn der Staat sie nicht rechtfertigen kann. | Toezicht is opdringerig als de staat het niet kan rechtvaardigen. | Övervakning är påträngande om staten inte kan rättfärdiga den.
Citizens tolerate restrictions only while the authorities stay transparent. | المواطنين بيتحملوا القيود بس طول ما السلطات شفافة. | Bürger dulden Einschränkungen nur, solange die Behörden transparent bleiben. | Burgers tolereren beperkingen alleen zolang de autoriteiten transparant blijven. | Medborgare tolererar inskränkningar bara så länge myndigheterna är transparenta.
The debate is controversial, but the compromise is inevitable. | النقاش مثير للجدل، بس الحل الوسط محتوم. | Die Debatte ist umstritten, aber der Kompromiss ist unvermeidlich. | Het debat is omstreden, maar het compromis is onvermijdelijk. | Debatten är omstridd, men kompromissen är oundviklig.
""",
    'u03': """

The courier dispatched the shipment late, and the delay is unacceptable. | شركة الشحن بعتت الشحنة متأخرة، والتأخير غير مقبول. | Der Kurier hat die Sendung verspätet versandt, und die Verzögerung ist unannehmbar. | De koerier heeft de zending te laat verzonden en de vertraging is onaanvaardbaar. | Budet skickade iväg försändelsen sent och förseningen är oacceptabel.
We will rectify the defect and offer a replacement as compensation. | هنصلّح العيب وهنعرض بديل كتعويض. | Wir beheben den Mangel und bieten als Entschädigung einen Ersatz an. | Wij verhelpen het gebrek en bieden als compensatie een vervanging aan. | Vi åtgärdar felet och erbjuder en ersättningsvara som kompensation.
The clause is binding, so we have to pay the penalty. | البند ملزم، فمضطرين ندفع الغرامة. | Die Klausel ist verbindlich, deshalb müssen wir die Vertragsstrafe zahlen. | De clausule is bindend, dus moeten wij de boete betalen. | Klausulen är bindande, därför måste vi betala straffavgiften.
Please clarify the discrepancy in the quotation in writing. | من فضلك وضّح التضارب اللي في عرض السعر كتابةً. | Bitte klären Sie die Unstimmigkeit im Angebot schriftlich. | Klaar alstublieft de discrepantie in de offerte schriftelijk op. | Vänligen klargör avvikelsen i offerten skriftligen.
The courier dispatched the shipment late, and the delay is unacceptable. | شركة الشحن بعتت الشحنة متأخرة، والتأخير غير مقبول. | Der Kurier hat die Sendung verspätet versandt, und die Verzögerung ist unannehmbar. | De koerier heeft de zending te laat verzonden en de vertraging is onaanvaardbaar. | Budet skickade iväg försändelsen sent och förseningen är oacceptabel.
We will rectify the defect and offer a replacement as compensation. | هنصلّح العيب وهنعرض بديل كتعويض. | Wir beheben den Mangel und bieten als Entschädigung einen Ersatz an. | Wij verhelpen het gebrek en bieden als compensatie een vervanging aan. | Vi åtgärdar felet och erbjuder en ersättningsvara som kompensation.
The clause is binding, so we have to pay the penalty. | البند ملزم، فمضطرين ندفع الغرامة. | Die Klausel ist verbindlich, deshalb müssen wir die Vertragsstrafe zahlen. | De clausule is bindend, dus moeten wij de boete betalen. | Klausulen är bindande, därför måste vi betala straffavgiften.
Please clarify the discrepancy in the quotation in writing. | من فضلك وضّح التضارب اللي في عرض السعر كتابةً. | Bitte klären Sie die Unstimmigkeit im Angebot schriftlich. | Klaar alstublieft de discrepantie in de offerte schriftelijk op. | Vänligen klargör avvikelsen i offerten skriftligen.
""",
    'u04': """

Parliament ratified the treaty after a long negotiation. | البرلمان صادق على المعاهدة بعد مفاوضات طويلة. | Das Parlament ratifizierte den Vertrag nach langen Verhandlungen. | Het parlement ratificeerde het verdrag na lange onderhandelingen. | Parlamentet ratificerade fördraget efter långa förhandlingar.
The coalition has a small majority and needs the opposition. | التحالف عنده أغلبية صغيرة ومحتاج المعارضة. | Die Koalition hat eine knappe Mehrheit und braucht die Opposition. | De coalitie heeft een krappe meerderheid en heeft de oppositie nodig. | Koalitionen har en knapp majoritet och behöver oppositionen.
The government announced subsidies, but the deficit remains. | الحكومة أعلنت دعم، بس العجز لسه موجود. | Die Regierung kündigte Subventionen an, aber das Defizit bleibt. | De regering kondigde subsidies aan, maar het deficit blijft. | Regeringen tillkännagav subventioner, men underskottet kvarstår.
The amendment was adopted unanimously and implemented quickly. | التعديل اتقبل بالإجماع واتنفّذ بسرعة. | Die Änderung wurde einstimmig angenommen und schnell umgesetzt. | De wijziging werd unaniem aangenomen en snel uitgevoerd. | Ändringen antogs enhälligt och genomfördes snabbt.
Parliament ratified the treaty after a long negotiation. | البرلمان صادق على المعاهدة بعد مفاوضات طويلة. | Das Parlament ratifizierte den Vertrag nach langen Verhandlungen. | Het parlement ratificeerde het verdrag na lange onderhandelingen. | Parlamentet ratificerade fördraget efter långa förhandlingar.
The coalition has a small majority and needs the opposition. | التحالف عنده أغلبية صغيرة ومحتاج المعارضة. | Die Koalition hat eine knappe Mehrheit und braucht die Opposition. | De coalitie heeft een krappe meerderheid en heeft de oppositie nodig. | Koalitionen har en knapp majoritet och behöver oppositionen.
The government announced subsidies, but the deficit remains. | الحكومة أعلنت دعم، بس العجز لسه موجود. | Die Regierung kündigte Subventionen an, aber das Defizit bleibt. | De regering kondigde subsidies aan, maar het deficit blijft. | Regeringen tillkännagav subventioner, men underskottet kvarstår.
The amendment was adopted unanimously and implemented quickly. | التعديل اتقبل بالإجماع واتنفّذ بسرعة. | Die Änderung wurde einstimmig angenommen und schnell umgesetzt. | De wijziging werd unaniem aangenomen en snel uitgevoerd. | Ändringen antogs enhälligt och genomfördes snabbt.
""",
    'u05': """

The clinical trial measured the dose and recorded every side effect. | التجربة الإكلينيكية قاست الجرعة وسجلت كل عرض جانبي. | Die klinische Prüfung maß die Dosis und erfasste jede Nebenwirkung. | De klinische proef mat de dosis en registreerde elke bijwerking. | Den kliniska prövningen mätte dosen och registrerade varje biverkning.
Participants with a chronic infection received a vaccine. | المشاركين اللي عندهم عدوى مزمنة خدوا لقاح. | Teilnehmer mit einer chronischen Infektion erhielten einen Impfstoff. | Deelnemers met een chronische infectie kregen een vaccin. | Deltagare med en kronisk infektion fick ett vaccin.
The results are promising but inconclusive; the study must be replicated. | النتايج واعدة بس مش حاسمة؛ لازم التجربة تتكرر. | Die Ergebnisse sind vielversprechend, aber nicht eindeutig; die Studie muss wiederholt werden. | De resultaten zijn veelbelovend maar onbeslist; de studie moet worden gerepliceerd. | Resultaten är lovande men obestämda; studien måste replikeras.
A sedentary lifestyle and poor nutrition raise the risk factor for obesity. | قلة الحركة والتغذية الوحشة بيرفعوا عامل خطر السمنة. | Ein sitzender Lebensstil und schlechte Ernährung erhöhen den Risikofaktor für Fettleibigkeit. | Een zittende leefstijl en slechte voeding verhogen de risicofactor voor obesitas. | En stillasittande livsstil och dålig näring ökar riskfaktorn för fetma.
Prevention and screening lower the incidence of the disease. | الوقاية والفحص المبكر بيقللوا معدل حدوث المرض. | Vorbeugung und Früherkennung senken die Häufigkeit der Krankheit. | Preventie en screening verlagen de incidentie van de ziekte. | Förebyggande och screening sänker incidensen av sjukdomen.
Epidemiology studies prevalence, and triage decides who is treated first. | علم الأوبئة بيدرس الانتشار، والفرز بيقرر مين يتعالج الأول. | Die Epidemiologie untersucht die Verbreitung, und die Triage entscheidet, wer zuerst behandelt wird. | De epidemiologie bestudeert de prevalentie en de triage beslist wie eerst wordt behandeld. | Epidemiologi studerar förekomsten och triage avgör vem som behandlas först.
""",
    'u06': """

The director's adaptation has a slow-paced plot but a gripping soundtrack. | اقتباس المخرج حبكته بطيئة، بس الموسيقى بتشد. | Die Verfilmung des Regisseurs hat eine langsam erzählte Handlung, aber einen packenden Soundtrack. | De verfilming van de regisseur heeft een trage verhaallijn, maar een meeslepende soundtrack. | Regissörens filmatisering har en långsam handling men ett fängslande soundtrack.
The cast gives a subtle performance; the dialogue is never melodramatic. | الممثلين أداءهم دقيق؛ الحوار مش عاطفي زيادة أبدًا. | Die Besetzung zeigt eine subtile Darbietung; der Dialog ist nie melodramatisch. | De cast geeft een subtiele vertolking; de dialoog is nooit melodramatisch. | Rollbesättningen ger en subtil tolkning; dialogen är aldrig melodramatisk.
The film won the jury prize at the festival and was acclaimed by critics. | الفيلم خد جايزة التحكيم في المهرجان واتشاد بيه النقاد. | Der Film gewann den Jurypreis beim Festival und wurde von der Kritik gefeiert. | De film won de juryprijs op het festival en werd door de critici geprezen. | Filmen vann juryns pris på festivalen och hyllades av kritikerna.
The montage and the camera work make the symbolism vivid. | المونتاج والتصوير بيخلوا الرمزية واضحة. | Die Montage und die Kameraarbeit machen die Symbolik lebendig. | De montage en het camerawerk maken de symboliek levendig. | Montaget och kameran gör symboliken levande.
The sequel is overrated and full of clichés. | الجزء التاني مبالغ في تقييمه ومليان أفكار مستهلكة. | Die Fortsetzung ist überbewertet und voller Klischees. | Het vervolg is overschat en vol clichés. | Uppföljaren är överskattad och full av klichéer.
The director's adaptation has a slow-paced plot but a gripping soundtrack. | اقتباس المخرج حبكته بطيئة، بس الموسيقى بتشد. | Die Verfilmung des Regisseurs hat eine langsam erzählte Handlung, aber einen packenden Soundtrack. | De verfilming van de regisseur heeft een trage verhaallijn, maar een meeslepende soundtrack. | Regissörens filmatisering har en långsam handling men ett fängslande soundtrack.
The cast gives a subtle performance; the dialogue is never melodramatic. | الممثلين أداءهم دقيق؛ الحوار مش عاطفي زيادة أبدًا. | Die Besetzung zeigt eine subtile Darbietung; der Dialog ist nie melodramatisch. | De cast geeft een subtiele vertolking; de dialoog is nooit melodramatisch. | Rollbesättningen ger en subtil tolkning; dialogen är aldrig melodramatisk.
The film won the jury prize at the festival and was acclaimed by critics. | الفيلم خد جايزة التحكيم في المهرجان واتشاد بيه النقاد. | Der Film gewann den Jurypreis beim Festival und wurde von der Kritik gefeiert. | De film won de juryprijs op het festival en werd door de critici geprezen. | Filmen vann juryns pris på festivalen och hyllades av kritikerna.
The montage and the camera work make the symbolism vivid. | المونتاج والتصوير بيخلوا الرمزية واضحة. | Die Montage und die Kameraarbeit machen die Symbolik lebendig. | De montage en het camerawerk maken de symboliek levendig. | Montaget och kameran gör symboliken levande.
The sequel is overrated and full of clichés. | الجزء التاني مبالغ في تقييمه ومليان أفكار مستهلكة. | Die Fortsetzung ist überbewertet und voller Klischees. | Het vervolg is overschat en vol clichés. | Uppföljaren är överskattad och full av klichéer.
""",
    'u07': """

Nostalgia for the homeland never disappears, even in exile. | الحنين للوطن عمره ما بيختفي، حتى في المنفى. | Die Sehnsucht nach der Heimat verschwindet nie, auch nicht im Exil. | Het verlangen naar het thuisland verdwijnt nooit, ook niet in ballingschap. | Längtan efter hemlandet försvinner aldrig, inte ens i exil.
Many immigrants keep their mother tongue and still feel rooted. | مهاجرين كتير بيحتفظوا بلغتهم الأم وبرضه حاسين إنهم متجذرين. | Viele Einwanderer behalten ihre Muttersprache und fühlen sich dennoch verwurzelt. | Veel immigranten behouden hun moedertaal en voelen zich toch geworteld. | Många invandrare behåller sitt modersmål och känner sig ändå rotade.
The second generation often lives between two identities. | الجيل التاني كتير بيعيش بين هويتين. | Die zweite Generation lebt oft zwischen zwei Identitäten. | De tweede generatie leeft vaak tussen twee identiteiten. | Den andra generationen lever ofta mellan två identiteter.
Prejudice and discrimination make integration harder. | التحامل والتمييز بيصعّبوا الاندماج. | Vorurteile und Diskriminierung erschweren die Integration. | Vooroordelen en discriminatie bemoeilijken de integratie. | Fördomar och diskriminering försvårar integrationen.
Heritage and tradition are part of belonging. | التراث والتقليد جزء من الإحساس بالانتماء. | Erbe und Tradition gehören zur Zugehörigkeit. | Erfenis en traditie horen bij het gevoel erbij te horen. | Arv och tradition hör till tillhörigheten.
Nostalgia for the homeland never disappears, even in exile. | الحنين للوطن عمره ما بيختفي، حتى في المنفى. | Die Sehnsucht nach der Heimat verschwindet nie, auch nicht im Exil. | Het verlangen naar het thuisland verdwijnt nooit, ook niet in ballingschap. | Längtan efter hemlandet försvinner aldrig, inte ens i exil.
Many immigrants keep their mother tongue and still feel rooted. | مهاجرين كتير بيحتفظوا بلغتهم الأم وبرضه حاسين إنهم متجذرين. | Viele Einwanderer behalten ihre Muttersprache und fühlen sich dennoch verwurzelt. | Veel immigranten behouden hun moedertaal en voelen zich toch geworteld. | Många invandrare behåller sitt modersmål och känner sig ändå rotade.
The second generation often lives between two identities. | الجيل التاني كتير بيعيش بين هويتين. | Die zweite Generation lebt oft zwischen zwei Identitäten. | De tweede generatie leeft vaak tussen twee identiteiten. | Den andra generationen lever ofta mellan två identiteter.
Prejudice and discrimination make integration harder. | التحامل والتمييز بيصعّبوا الاندماج. | Vorurteile und Diskriminierung erschweren die Integration. | Vooroordelen en discriminatie bemoeilijken de integratie. | Fördomar och diskriminering försvårar integrationen.
Heritage and tradition are part of belonging. | التراث والتقليد جزء من الإحساس بالانتماء. | Erbe und Tradition gehören zur Zugehörigkeit. | Erfenis en traditie horen bij het gevoel erbij te horen. | Arv och tradition hör till tillhörigheten.
""",
    'u08': """

His sarcasm and dry wit made the awkward silence worse. | سخريته ودمه الخفيف زوّدوا الصمت المحرج. | Sein Sarkasmus und sein trockener Witz machten die peinliche Stille noch schlimmer. | Zijn sarcasme en droge humor maakten de ongemakkelijke stilte erger. | Hans sarkasm och torra humor gjorde den pinsamma tystnaden värre.
The pun only works if you understand the double meaning. | التلاعب اللفظي بيشتغل بس لو فهمت المعنى المزدوج. | Das Wortspiel funktioniert nur, wenn man die Doppelbedeutung versteht. | De woordspeling werkt alleen als je de dubbele betekenis begrijpt. | Ordvitsen fungerar bara om du förstår dubbelbetydelsen.
He told an anecdote about a misunderstanding in a foreign language. | حكى طرفة عن سوء فهم في لغة أجنبية. | Er erzählte eine Anekdote über ein Missverständnis in einer fremden Sprache. | Hij vertelde een anekdote over een misverstand in een vreemde taal. | Han berättade en anekdot om ett missförstånd på ett främmande språk.
Self-deprecating humour is tactful; mockery is not. | الهزار على النفس لبق، إنما الاستهزاء لأ. | Selbstironischer Humor ist taktvoll, Spott nicht. | Zelfspot is tactvol, spot niet. | Självironisk humor är taktfull, hån är det inte.
She blushed at the punchline and laughed it off. | احمرّ وشها عند القفلة وهزّتها ضحك. | Sie errötete bei der Pointe und lachte darüber hinweg. | Ze bloosde bij de clou en lachte het weg. | Hon rodnade vid poängen och skrattade bort det.
His sarcasm and dry wit made the awkward silence worse. | سخريته ودمه الخفيف زوّدوا الصمت المحرج. | Sein Sarkasmus und sein trockener Witz machten die peinliche Stille noch schlimmer. | Zijn sarcasme en droge humor maakten de ongemakkelijke stilte erger. | Hans sarkasm och torra humor gjorde den pinsamma tystnaden värre.
The pun only works if you understand the double meaning. | التلاعب اللفظي بيشتغل بس لو فهمت المعنى المزدوج. | Das Wortspiel funktioniert nur, wenn man die Doppelbedeutung versteht. | De woordspeling werkt alleen als je de dubbele betekenis begrijpt. | Ordvitsen fungerar bara om du förstår dubbelbetydelsen.
He told an anecdote about a misunderstanding in a foreign language. | حكى طرفة عن سوء فهم في لغة أجنبية. | Er erzählte eine Anekdote über ein Missverständnis in einer fremden Sprache. | Hij vertelde een anekdote over een misverstand in een vreemde taal. | Han berättade en anekdot om ett missförstånd på ett främmande språk.
Self-deprecating humour is tactful; mockery is not. | الهزار على النفس لبق، إنما الاستهزاء لأ. | Selbstironischer Humor ist taktvoll, Spott nicht. | Zelfspot is tactvol, spot niet. | Självironisk humor är taktfull, hån är det inte.
She blushed at the punchline and laughed it off. | احمرّ وشها عند القفلة وهزّتها ضحك. | Sie errötete bei der Pointe und lachte darüber hinweg. | Ze bloosde bij de clou en lachte het weg. | Hon rodnade vid poängen och skrattade bort det.
""",
    'u09': """

The algorithm is opaque, so the bank must explain the decision. | الخوارزمية غير شفافة، فلازم البنك يفسر القرار. | Der Algorithmus ist undurchsichtig, deshalb muss die Bank die Entscheidung erklären. | Het algoritme is ondoorzichtig, dus moet de bank de beslissing uitleggen. | Algoritmen är ogenomtränglig, så banken måste förklara beslutet.
The applicant was rejected because of an unintended bias in the model. | المتقدم اترفض بسبب تحيّز غير مقصود في النموذج. | Der Bewerber wurde wegen einer unbeabsichtigten Verzerrung im Modell abgelehnt. | De sollicitant werd afgewezen door een onbedoelde vertekening in het model. | Den sökande avvisades på grund av en oavsiktlig snedvridning i modellen.
Automating recruitment without human oversight creates an accountability gap. | أتمتة التوظيف من غير إشراف بشري بتعمل فراغ في المسؤولية. | Die Automatisierung der Personalbeschaffung ohne menschliche Aufsicht schafft eine Verantwortungslücke. | Het automatiseren van werving zonder menselijk toezicht creëert een verantwoordelijkheidskloof. | Automatisering av rekrytering utan mänsklig tillsyn skapar en ansvarslucka.
An audit must show that the system is traceable and explainable. | التدقيق لازم يوضح إن النظام قابل للتتبع والتفسير. | Eine Prüfung muss zeigen, dass das System nachvollziehbar und erklärbar ist. | Een audit moet aantonen dat het systeem traceerbaar en uitlegbaar is. | En revision måste visa att systemet är spårbart och förklarbar.
Sensitive data needs informed consent, and the customer can withdraw it. | البيانات الحساسة محتاجة موافقة مستنيرة، والعميل يقدر يسحبها. | Sensible Daten brauchen eine informierte Einwilligung, und der Kunde kann sie widerrufen. | Gevoelige gegevens vragen geïnformeerde toestemming, en de klant kan die intrekken. | Känsliga uppgifter kräver informerat samtycke, och kunden kan återkalla det.
Interpretability and a fairness check belong in every audit of the model. | قابلية التفسير وفحص العدالة لازم يكونوا في كل تدقيق للنموذج. | Interpretierbarkeit und eine Fairnessprüfung gehören in jede Prüfung des Modells. | Interpreteerbaarheid en een fairnesscontrole horen bij elke audit van het model. | Tolkningsbarhet och en rättviseprövning hör till varje revision av modellen.
""",
    'u10': """

The rural region differs sharply from the urban neighbourhoods. | المنطقة الريفية مختلفة جدًا عن أحياء المدينة. | Die ländliche Region unterscheidet sich stark von den städtischen Nachbarschaften. | De landelijke regio verschilt sterk van de stedelijke buurten. | Den landsbygdsregionen skiljer sig kraftigt från de urbana grannskapen.
People commute from the outskirts because the transport network is poor. | الناس بتتنقل من الضواحي لأن شبكة المواصلات ضعيفة. | Die Menschen pendeln aus den Vororten, weil das Verkehrsnetz schlecht ist. | Mensen pendelen vanuit de buitenwijken omdat het vervoersnetwerk slecht is. | Folk pendlar från utkanterna eftersom transportnätet är dåligt.
Every province keeps its own dialect, costume and local speciality. | كل مقاطعة بتحتفظ بلهجتها وزّيها وأكلتها البلدية. | Jede Provinz behält ihren eigenen Dialekt, ihre Tracht und ihre Spezialität. | Elke provincie houdt haar eigen dialect, klederdracht en streekgerecht. | Varje provins behåller sin egen dialekt, folkdräkt och lokalspecialitet.
The rivalry between the two municipalities is old, but the hospitality is real. | التنافس بين البلديتين قديم، بس كرم الضيافة حقيقي. | Die Rivalität zwischen den beiden Gemeinden ist alt, aber die Gastfreundschaft ist echt. | De rivaliteit tussen de twee gemeenten is oud, maar de gastvrijheid is echt. | Rivaliteten mellan de två kommunerna är gammal, men gästfriheten är äkta.
The rural region differs sharply from the urban neighbourhoods. | المنطقة الريفية مختلفة جدًا عن أحياء المدينة. | Die ländliche Region unterscheidet sich stark von den städtischen Nachbarschaften. | De landelijke regio verschilt sterk van de stedelijke buurten. | Den landsbygdsregionen skiljer sig kraftigt från de urbana grannskapen.
People commute from the outskirts because the transport network is poor. | الناس بتتنقل من الضواحي لأن شبكة المواصلات ضعيفة. | Die Menschen pendeln aus den Vororten, weil das Verkehrsnetz schlecht ist. | Mensen pendelen vanuit de buitenwijken omdat het vervoersnetwerk slecht is. | Folk pendlar från utkanterna eftersom transportnätet är dåligt.
Every province keeps its own dialect, costume and local speciality. | كل مقاطعة بتحتفظ بلهجتها وزّيها وأكلتها البلدية. | Jede Provinz behält ihren eigenen Dialekt, ihre Tracht und ihre Spezialität. | Elke provincie houdt haar eigen dialect, klederdracht en streekgerecht. | Varje provins behåller sin egen dialekt, folkdräkt och lokalspecialitet.
The rivalry between the two municipalities is old, but the hospitality is real. | التنافس بين البلديتين قديم، بس كرم الضيافة حقيقي. | Die Rivalität zwischen den beiden Gemeinden ist alt, aber die Gastfreundschaft ist echt. | De rivaliteit tussen de twee gemeenten is oud, maar de gastvrijheid is echt. | Rivaliteten mellan de två kommunerna är gammal, men gästfriheten är äkta.
""",
    'u11': """

I will summarise the key point and then give a recommendation. | هيلخّص النقطة الأساسية وبعدها هديكم توصية. | Ich fasse den Kernpunkt zusammen und gebe dann eine Empfehlung. | Ik vat het kernpunt samen en geef dan een aanbeveling. | Jag sammanfattar huvudpunkten och ger sedan en rekommendation.
The forecast on the slide shows a clear trend. | التوقع اللي في الشريحة بيوضح اتجاه واضح. | Die Prognose auf der Folie zeigt einen klaren Trend. | De prognose op de dia toont een duidelijke trend. | Prognosen på bilden visar en tydlig trend.
Rehearse the transition so the audience stays with you. | اتدرّب على الانتقال عشان الجمهور يفضل معاك. | Übe den Übergang, damit das Publikum bei dir bleibt. | Oefen de overgang zodat het publiek bij je blijft. | Repetera övergången så att publiken hänger med.
A concise closing with a next step is more persuasive than a long summary. | ختام موجز بخطوة جاية أقنع من ملخص طويل. | Ein prägnanter Abschluss mit einem nächsten Schritt ist überzeugender als eine lange Zusammenfassung. | Een bondige afsluiting met een volgende stap is overtuigender dan een lange samenvatting. | En koncis avslutning med ett nästa steg är mer övertygande än en lång sammanfattning.
A rebuttal needs a rhetorical question, signposting and a short summation. | الرد على الحجة محتاج سؤال بلاغي وتوجيه كلام وتلخيص قصير. | Eine Widerlegung braucht eine rhetorische Frage, Gliederungssignale und eine kurze Zusammenfassung. | Een weerlegging vraagt een retorische vraag, structuurwoorden en een korte samenvatting. | En vederläggning behöver en retorisk fråga, strukturmarkörer och en kort sammanfattning.
""",
}
