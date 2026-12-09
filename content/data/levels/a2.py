"""A2: units 1-11 (unit 12 is the review and mock exam).

words:     concept | pos | English | Arabic | German | Dutch | Swedish
sentences: English | Arabic | German | Dutch | Swedish
"""

CAN_DO = [
    {"en": "Talk about your past, your plans and your daily life", "ar": "تحكي عن ماضيك وخططك وحياتك اليومية"},
    {"en": "Handle shops, travel, doctors and offices", "ar": "تتعامل في المحلات والسفر والدكتور والمصالح"},
    {"en": "Write short messages and personal emails", "ar": "تكتب رسايل قصيرة وإيميلات شخصية"},
]


def G(title, text, exercises, table=None):
    g = {"title": title, "text": text, "exercises": exercises}
    if table:
        g["table"] = table
    return g


UNITS = [
    {
        "key": "u01",
        "write_en": "where you were born, where you grew up and what you did",
        "write_ar": "اتولدت فين واتربيت فين وعملت إيه",
        "words": """
be_born | v | to be born | يتولد | geboren werden | geboren worden | födas
childhood | n | childhood | الطفولة | die Kindheit | de jeugd | en barndom
grow_up | v | to grow up | يكبر، يتربى | aufwachsen | opgroeien | växa upp
year | n | year | سنة | das Jahr, Jahre | het jaar, jaren | ett år, år
past | n | past | الماضي | die Vergangenheit | het verleden | ett förflutet
move_house | v | to move (house) | يعزّل | umziehen | verhuizen | flytta
marry | v | to get married | يتجوز | heiraten | trouwen | gifta sig
study | v | to study (at university) | يدرس في الجامعة | studieren | studeren | studera
go | v | to go | يروح | gehen | gaan | gå
come_back | v | to come back | يرجع | zurückkommen | terugkomen | komma tillbaka
ago | adv | ago | من (زمان) | vor | geleden | för ... sedan
when_past | conj | when (once, in the past) | لما (في الماضي) | als | toen | då
birth | n | birth | الميلاد | die Geburt, Geburten | de geboorte, geboorten | en födsel, födslar
baby | n | baby | بيبي | das Baby, Babys | de baby, baby's | en bebis, bebisar
teenager | n | teenager | مراهق | der Jugendliche, Jugendlichen | de tiener, tieners | en tonåring, tonåringar
adult | n | adult | بالغ | der Erwachsene, Erwachsenen | de volwassene, volwassenen | en vuxen, vuxna
age | n | age | العمر | das Alter | de leeftijd, leeftijden | en ålder, åldrar
pension | n | pension, retirement | المعاش | die Rente, Renten | het pensioen, pensioenen | en pension, pensioner
kindergarten | n | kindergarten | الحضانة | der Kindergarten, Kindergärten | de kleuterschool, kleuterscholen | en förskola, förskolor
diploma | n | diploma, certificate | شهادة | das Zeugnis, Zeugnisse | het diploma, diploma's | ett diplom, diplom
notebook | n | notebook, exercise book | كشكول | das Heft, Hefte | het schrift, schriften | ett häfte, häften
homework | n | homework | الواجب | die Hausaufgabe, Hausaufgaben | het huiswerk | en läxa, läxor
grade | n | grade, mark | الدرجة | die Note, Noten | het cijfer, cijfers | ett betyg, betyg
scholarship | n | scholarship | منحة دراسية | das Stipendium, Stipendien | de beurs, beurzen | ett stipendium, stipendier
professor | n | professor | أستاذ جامعي | der Professor, Professoren | de professor, professoren | en professor, professorer
employee | n | employee | موظف | der Angestellte, Angestellten | de werknemer, werknemers | en anställd, anställda
challenge | n | challenge | التحدي | die Herausforderung, Herausforderungen | de uitdaging, uitdagingen | en utmaning, utmaningar
shift | n | work shift | وردية | die Schicht, Schichten | de dienst, diensten | ett skift, skift
engagement | n | engagement (to marry) | الخطوبة | die Verlobung, Verlobungen | de verloving, verlovingen | en förlovning, förlovningar
divorce | n | divorce | الطلاق | die Scheidung, Scheidungen | de scheiding, scheidingen | en skilsmässa, skilsmässor
relative | n | relative | قريب | der Verwandte, Verwandten | het familielid, familieleden | en släkting, släktingar
invitation | n | invitation | الدعوة | die Einladung, Einladungen | de uitnodiging, uitnodigingen | en inbjudan, inbjudningar
funeral | n | funeral | الجنازة | das Begräbnis, Begräbnisse | de begrafenis, begrafenissen | en begravning, begravningar
pregnant | adj | pregnant | حامل | schwanger | zwanger | gravid
raise_children | v | to raise (children) | يربي | erziehen | opvoeden | uppfostra
village | n | village | القرية | das Dorf, Dörfer | het dorp, dorpen | en by, byar
memory | n | memory | ذكرى | die Erinnerung, Erinnerungen | de herinnering, herinneringen | ett minne, minnen
moment | n | moment | لحظة | der Moment, Momente | het moment, momenten | ett ögonblick, ögonblick
proud | adj | proud | فخور | stolz | trots | stolt
nervous | adj | nervous | متوتر | nervös | nerveus | nervös
mistake | n | mistake | الغلطة | der Fehler, Fehler | de fout, fouten | ett misstag, misstag
lonely | adj | lonely | وحيد | einsam | eenzaam | ensam
hope | v | to hope | يأمل | hoffen | hopen | hoppas
regret | v | to regret | يندم | bereuen | betreuren | ångra
ancestor | n | ancestor | الجد | der Vorfahre, Vorfahren | de voorouder, voorouders | en förfader, förfäder
forget | v | to forget | ينسى | vergessen | vergeten | glömma
signature | n | signature | التوقيع | die Unterschrift, Unterschriften | de handtekening, handtekeningen | en underskrift, underskrifter
insurance | n | insurance | التأمين | die Versicherung, Versicherungen | de verzekering, verzekeringen | en försäkring, försäkringar
savings | n | savings | المدخرات | die Ersparnis, Ersparnisse | het spaargeld | en besparing, besparingar
loan | n | loan | قرض | der Kredit, Kredite | de lening, leningen | ett lån, lån
income | n | income | الدخل | das Einkommen, Einkommen | het inkomen, inkomens | en inkomst, inkomster
letter | n | letter (mail) | خطاب | der Brief, Briefe | de brief, brieven | ett brev, brev
diary | n | diary | يوميات | das Tagebuch, Tagebücher | het dagboek, dagboeken | en dagbok, dagböcker
photo_album | n | photo album | ألبوم صور | das Fotoalbum, Fotoalben | het fotoalbum, fotoalbums | ett fotoalbum, fotoalbum
witness | n | witness | شاهد | der Zeuge, Zeugen | de getuige, getuigen | ett vittne, vittnen
milestone | n | milestone | محطة مهمة | der Meilenstein, Meilensteine | de mijlpaal, mijlpalen | en milstolpe, milstolpar
turning_point | n | turning point | نقطة تحول | der Wendepunkt, Wendepunkte | het keerpunt, keerpunten | en vändpunkt, vändpunkter
origin | n | origin | الأصل | die Herkunft | de afkomst | en härkomst
inherit | v | to inherit | يورث | erben | erven | ärva
inheritance | n | inheritance | الميراث | das Erbe | de erfenis, erfenissen | ett arv, arv
will_testament | n | will (testament) | الوصية | das Testament, Testamente | het testament, testamenten | ett testamente, testamenten
widow | n | widow | أرملة | die Witwe, Witwen | de weduwe, weduwen | en änka, änkor
twins | n | twins | توأم | die Zwillinge | de tweeling, tweelingen | en tvilling, tvillingar
grandchild | n | grandchild | حفيد | das Enkelkind, Enkelkinder | het kleinkind, kleinkinderen | ett barnbarn, barnbarn
classmate | n | classmate | زميل دراسة | der Mitschüler, Mitschüler | de klasgenoot, klasgenoten | en klasskamrat, klasskamrater
pupil | n | pupil | تلميذ | der Schüler, Schüler | de leerling, leerlingen | en elev, elever
hometown | n | hometown | بلد الميلاد | die Heimatstadt, Heimatstädte | de geboortestad, geboortesteden | en hemstad, hemstäder
change | n | change | التغيير | die Veränderung, Veränderungen | de verandering, veranderingen | en förändring, förändringar
beginning | n | beginning | البداية | der Anfang, Anfänge | het begin | en början
end | n | end | النهاية | das Ende, Enden | het einde, einden | ett slut, slut
return | n | return | الرجوع | die Rückkehr | de terugkeer | en återkomst
stay | v | to stay | يقعد | bleiben | blijven | stanna
wish | n | wish | أمنية | der Wunsch, Wünsche | de wens, wensen | en önskan, önskningar
dream | n | dream | حلم | der Traum, Träume | de droom, dromen | en dröm, drömmar
opportunity | n | opportunity | فرصة | die Gelegenheit, Gelegenheiten | de kans, kansen | en möjlighet, möjligheter
decide | v | to decide | يقرر | entscheiden | beslissen | bestämma
retire | v | to retire | يتقاعد | in Rente gehen | met pensioen gaan | gå i pension
grow_old | v | to grow old | يكبر في السن | altern | oud worden | åldras
settle_down | v | to settle down | يستقر | sich niederlassen | zich vestigen | slå sig ner
semester | n | semester | ترم دراسي | das Semester, Semester | het semester, semesters | en termin, terminer
library | n | library | مكتبة | die Bibliothek, Bibliotheken | de bibliotheek, bibliotheken | ett bibliotek, bibliotek
primary_school | n | primary school | ابتدائي | die Grundschule, Grundschulen | de basisschool, basisscholen | grundskolan, grundskolorna
secondary_school | n | secondary school | ثانوي | die Realschule, Realschulen | de middelbare school, middelbare scholen | högstadiet, högstadierna
playground | n | playground | ملعب أطفال | der Spielplatz, Spielplätze | de speeltuin, speeltuinen | lekplatsen, lekplatserna
toy | n | toy | لعبة | das Spielzeug, Spielzeuge | het speelgoed, speelgoederen | leksaken, leksakerna
youth | n | youth | شباب | die Jugend | de jeugd | ungdomen
relatives | n | relatives | الأقارب | die Verwandtschaft | de verwanten | släktingarna
grandparents | n | grandparents | الجدود | die Großeltern | de grootouders | morföräldrarna
country_life | n | life in the countryside | حياة الريف | das Landleben | het platteland | livet på landet
city_life | n | city life | حياة المدينة | das Stadtleben | het stadsleven | livet i staden
strict | adj | strict | صارم | streng | streng | sträng
patient | adj | patient | صبور | geduldig | geduldig | tålmodig
brave | adj | brave | شجاع | mutig | moedig | modig
outgoing | adj | outgoing | اجتماعي | kontaktfreudig | extravert | utåtriktad
stubborn | adj | stubborn | عنيد | stur | koppig | envis
generous | adj | generous | كريم | großzügig | vrijgevig | generös
loyal | adj | loyal | مخلص | treu | loyaal | lojal
sense_of_humour | n | sense of humour | دمه خفيف | der Humor | het gevoel voor humor | humor
calm_down | v | to calm down | يهدى | sich beruhigen | kalmeren | lugna sig
shame | n | shame | كسوف | die Scham | de schaamte | skammen
courage | n | courage | شجاعة | der Mut | de moed | modet
kindness | n | kindness | طيبة | die Freundlichkeit | de vriendelijkheid | vänligheten
attitude | n | attitude | موقف | die Haltung, Haltungen | de houding, houdingen | inställningen
character | n | character | طبع | der Charakter, Charaktere | het karakter, karakters | karaktären
habit | n | habit | عادة شخصية | die Gewohnheit, Gewohnheiten | de gewoonte, gewoonten | vanan, vanorna
""",
        "sentences": """
I was born in Cairo in 1998. | اتولدت في القاهرة سنة 1998. | Ich bin 1998 in Kairo geboren. | Ik ben in 1998 in Caïro geboren. | Jag föddes i Kairo 1998.
When I was a child, we moved to Alexandria. | لما كنت صغير، عزّلنا إسكندرية. | Als ich ein Kind war, sind wir nach Alexandria umgezogen. | Toen ik een kind was, zijn we naar Alexandrië verhuisd. | När jag var barn flyttade vi till Alexandria.
Two years ago I went to Germany. | من سنتين رحت ألمانيا. | Vor zwei Jahren bin ich nach Deutschland gegangen. | Twee jaar geleden ben ik naar Duitsland gegaan. | För två år sedan åkte jag till Tyskland.
My parents got married in 1990. | أهلي اتجوزوا سنة 1990. | Meine Eltern haben 1990 geheiratet. | Mijn ouders zijn in 1990 getrouwd. | Mina föräldrar gifte sig 1990.
I was born in a small village in Upper Egypt. | اتولدت في قرية صغيرة في الصعيد. | Ich bin in einem kleinen Dorf in Oberägypten geboren. | Ik ben in een klein dorp in Opper-Egypte geboren. | Jag föddes i en liten by i Övre Egypten.
I remember my first day at kindergarten. | فاكر أول يوم ليا في الحضانة. | Ich erinnere mich an meinen ersten Tag im Kindergarten. | Ik herinner me mijn eerste dag op de kleuterschool. | Jag minns min första dag på förskolan.
As a pupil I always got good grades. | وأنا تلميذ كنت دايمًا بجيب درجات حلوة. | Als Schüler hatte ich immer gute Noten. | Als leerling haalde ik altijd goede cijfers. | Som elev fick jag alltid bra betyg.
I often forgot my homework at home. | كنت كتير بنسى الواجب في البيت. | Ich habe meine Hausaufgaben oft zu Hause vergessen. | Ik vergat mijn huiswerk vaak thuis. | Jag glömde ofta mina läxor hemma.
On my first day at school I was very nervous. | أول يوم في المدرسة كنت متوتر جدًا. | Am ersten Schultag war ich sehr nervös. | Op mijn eerste schooldag was ik erg nerveus. | Min första skoldag var jag mycket nervös.
A professor helped me get a scholarship. | أستاذ جامعي ساعدني آخد منحة دراسية. | Ein Professor hat mir geholfen, ein Stipendium zu bekommen. | Een professor heeft me geholpen om een beurs te krijgen. | En professor hjälpte mig att få ett stipendium.
In my second semester I studied every day in the library. | في الترم التاني كنت بذاكر كل يوم في المكتبة. | In meinem zweiten Semester habe ich jeden Tag in der Bibliothek gelernt. | In mijn tweede semester studeerde ik elke dag in de bibliotheek. | Under min andra termin studerade jag varje dag på biblioteket.
One of my classmates became my best friend. | واحد من زمايلي في الدراسة بقى أعز أصحابي. | Einer meiner Mitschüler wurde mein bester Freund. | Een van mijn klasgenoten werd mijn beste vriend. | En av mina klasskamrater blev min bästa vän.
My parents were proud when I got my diploma. | أهلي كانوا فخورين لما أخدت الشهادة. | Meine Eltern waren stolz, als ich mein Zeugnis bekommen habe. | Mijn ouders waren trots toen ik mijn diploma haalde. | Mina föräldrar var stolta när jag fick mitt diplom.
I worked as an employee in a factory, and my shift started at six. | اشتغلت موظف في مصنع، والوردية بتبدأ الساعة ستة. | Ich habe als Angestellter in einer Fabrik gearbeitet, und meine Schicht begann um sechs. | Ik werkte als werknemer in een fabriek, en mijn dienst begon om zes uur. | Jag arbetade som anställd på en fabrik, och mitt skift började klockan sex.
After the factory closed, finding work was a real challenge. | بعد ما المصنع قفل، إني ألاقي شغل كان تحدي حقيقي. | Nachdem die Fabrik geschlossen hatte, war es eine echte Herausforderung, Arbeit zu finden. | Nadat de fabriek sloot, was werk vinden een echte uitdaging. | Efter att fabriken stängde var det en riktig utmaning att hitta arbete.
I hoped for a new opportunity, and my dream came true. | كنت بأمل في فرصة جديدة، وحلمي اتحقق. | Ich habe auf eine neue Gelegenheit gehofft, und mein Traum ist wahr geworden. | Ik hoopte op een nieuwe kans, en mijn droom kwam uit. | Jag hoppades på en ny möjlighet, och min dröm gick i uppfyllelse.
Then I decided to change my life. | وقتها قررت أغيّر حياتي. | Dann habe ich entschieden, mein Leben zu verändern. | Toen besloot ik mijn leven te veranderen. | Då bestämde jag mig för att förändra mitt liv.
Two of my friends were witnesses at our wedding. | اتنين من أصحابي كانوا شهود في فرحي. | Zwei meiner Freunde waren Zeugen bei unserer Hochzeit. | Twee van mijn vrienden waren getuigen bij onze bruiloft. | Två av mina vänner var vittnen på vårt bröllop.
My ancestors come from a village in the south. | أجدادي من قرية في الجنوب. | Meine Vorfahren kommen aus einem Dorf im Süden. | Mijn voorouders komen uit een dorp in het zuiden. | Mina förfäder kommer från en by i söder.
Later I settled down in a small town near my hometown. | بعدين استقريت في مدينة صغيرة قريبة من بلد الميلاد. | Später habe ich mich in einer kleinen Stadt in der Nähe meiner Heimatstadt niedergelassen. | Later vestigde ik me in een klein stadje bij mijn geboortestad. | Senare slog jag mig ner i en liten stad nära min hemstad.
Our engagement party was small, and we sent an invitation to every relative. | حفلة الخطوبة كانت صغيرة، وبعتنا دعوة لكل قريب. | Unsere Verlobungsfeier war klein, und wir haben jedem Verwandten eine Einladung geschickt. | Ons verlovingsfeest was klein, en we stuurden een uitnodiging naar elk familielid. | Vår förlovningsfest var liten, och vi skickade en inbjudan till varje släkting.
My aunt went through a divorce last year. | خالتي اتطلقت السنة اللي فاتت. | Meine Tante hat sich letztes Jahr scheiden lassen. | Mijn tante is vorig jaar gescheiden. | Min faster skilde sig förra året.
She was pregnant with twins. | كانت حامل في توأم. | Sie war mit Zwillingen schwanger. | Ze was zwanger van een tweeling. | Hon var gravid med tvillingar.
It is not easy to raise children and work at the same time. | مش سهل تربّي عيال وتشتغل في نفس الوقت. | Es ist nicht leicht, Kinder zu erziehen und gleichzeitig zu arbeiten. | Het is niet makkelijk om kinderen op te voeden en tegelijk te werken. | Det är inte lätt att uppfostra barn och arbeta samtidigt.
My grandmother is a widow, and she lives for her grandchildren. | جدتي أرملة، وعايشة لحفيدها. | Meine Großmutter ist Witwe, und sie lebt für ihre Enkelkinder. | Mijn grootmoeder is weduwe, en ze leeft voor haar kleinkinderen. | Min mormor är änka, och hon lever för sina barnbarn.
My grandfather's funeral was in the village. | جنازة جدي كانت في القرية. | Das Begräbnis meines Großvaters war im Dorf. | De begrafenis van mijn grootvader was in het dorp. | Min morfars begravning var i byn.
My father wrote a will, and I inherited the house. | أبويا كتب وصية، وأنا ورثت البيت. | Mein Vater hat ein Testament geschrieben, und ich habe das Haus geerbt. | Mijn vader schreef een testament, en ik erfde het huis. | Min pappa skrev ett testamente, och jag ärvde huset.
The inheritance was small but important. | الميراث كان صغير بس مهم. | Das Erbe war klein, aber wichtig. | De erfenis was klein, maar belangrijk. | Arvet var litet men viktigt.
Moving to another country was a turning point, a real milestone in my life. | السفر لبلد تاني كان نقطة تحول، محطة مهمة في حياتي. | In ein anderes Land zu ziehen war ein Wendepunkt, ein echter Meilenstein in meinem Leben. | Naar een ander land verhuizen was een keerpunt, een echte mijlpaal in mijn leven. | Att flytta till ett annat land var en vändpunkt, en riktig milstolpe i mitt liv.
People often ask about my origin. | الناس كتير بتسأل عن أصلي. | Die Leute fragen oft nach meiner Herkunft. | Mensen vragen vaak naar mijn afkomst. | Folk frågar ofta om min härkomst.
That summer is my best memory. | الصيف ده أحلى ذكرى عندي. | Dieser Sommer ist meine schönste Erinnerung. | Die zomer is mijn mooiste herinnering. | Den sommaren är mitt bästa minne.
I will never forget that moment. | عمري ما هنسى اللحظة دي. | Ich werde diesen Moment nie vergessen. | Ik zal dat moment nooit vergeten. | Jag kommer aldrig att glömma det ögonblicket.
I learned from every mistake. | اتعلمت من كل غلطة. | Ich habe aus jedem Fehler gelernt. | Ik heb van elke fout geleerd. | Jag lärde mig av varje misstag.
The first months were lonely. | أول شهور كنت وحيد. | Die ersten Monate waren einsam. | De eerste maanden waren eenzaam. | De första månaderna var ensamma.
I regret nothing. | مش نادم على حاجة. | Ich bereue nichts. | Ik betreur niets. | Jag ångrar ingenting.
At the beginning I wanted to stay, but at the end I wanted to return. | في الأول كنت عايز أقعد، وفي الآخر عايز أرجع. | Am Anfang wollte ich bleiben, aber am Ende wollte ich zurückkehren. | In het begin wilde ik blijven, maar op het einde wilde ik terugkeren. | I början ville jag stanna, men till slut ville jag återvända.
I signed the letter with my signature and sent it to the insurance. | وقّعت الخطاب بتوقيعي وبعته للتأمين. | Ich habe den Brief mit meiner Unterschrift unterschrieben und an die Versicherung geschickt. | Ik ondertekende de brief met mijn handtekening en stuurde hem naar de verzekering. | Jag undertecknade brevet med min underskrift och skickade det till försäkringen.
I took a loan to pay my taxes, and now I pay it back from my income. | أخدت قرض عشان أدفع الضرايب، ودلوقتي بسدده من دخلي. | Ich habe einen Kredit aufgenommen, um meine Steuern zu bezahlen, und jetzt zahle ich ihn von meinem Einkommen zurück. | Ik nam een lening om mijn belastingen te betalen, en nu betaal ik die terug van mijn inkomen. | Jag tog ett lån för att betala mina skatter, och nu betalar jag tillbaka det från min inkomst.
I keep old photos in a photo album and write about them in my diary. | بحط الصور القديمة في ألبوم صور وبكتب عنها في يومياتي. | Ich bewahre alte Fotos in einem Fotoalbum auf und schreibe darüber in meinem Tagebuch. | Ik bewaar oude foto's in een fotoalbum en schrijf erover in mijn dagboek. | Jag förvarar gamla foton i ett fotoalbum och skriver om dem i min dagbok.
My savings are small, but they are enough for a quiet life. | مدخراتي صغيرة، بس كفاية لحياة هادية. | Meine Ersparnisse sind klein, aber sie reichen für ein ruhiges Leben. | Mijn spaargeld is klein, maar het is genoeg voor een rustig leven. | Mina besparingar är små, men de räcker till ett lugnt liv.
As a teenager I could not wait to be an adult. | وأنا مراهق كنت مستني أبقى بالغ. | Als Jugendlicher konnte ich es kaum erwarten, Erwachsener zu sein. | Als tiener kon ik niet wachten om volwassene te zijn. | Som tonåring kunde jag inte vänta på att bli vuxen.
My father will retire next year, and then he will live on his pension. | أبويا هيتقاعد السنة الجاية، وبعدها هيعيش على المعاش. | Mein Vater geht nächstes Jahr in Rente, und dann lebt er von seiner Rente. | Mijn vader gaat volgend jaar met pensioen, en dan leeft hij van zijn pensioen. | Min pappa går i pension nästa år, och då lever han på sin pension.
We all grow old, and my age does not worry me. | كلنا بنكبر في السن، وسني مش مقلقني. | Wir alle altern, und mein Alter macht mir keine Sorgen. | We worden allemaal oud, en mijn leeftijd maakt me geen zorgen. | Vi åldras alla, och min ålder oroar mig inte.
When my son was a baby, I did not sleep much. | لما ابني كان بيبي، مكنتش بنام كتير. | Als mein Sohn ein Baby war, habe ich wenig geschlafen. | Toen mijn zoon een baby was, sliep ik weinig. | När min son var en bebis sov jag lite.
My wish is a quiet life near my family. | أمنيتي حياة هادية قريبة من عيلتي. | Mein Wunsch ist ein ruhiges Leben in der Nähe meiner Familie. | Mijn wens is een rustig leven dicht bij mijn familie. | Min önskan är ett lugnt liv nära min familj.
""",
        "grammar": {
            "de": G(("Perfect with sein; war and hatte", "الـ Perfekt مع sein؛ war وhatte"),
                    ("Verbs of movement or change of state form the perfect with sein: gehen → ich bin gegangen, umziehen → wir sind umgezogen, kommen → er ist gekommen, werden → ich bin geworden.\n\nFor sein and haben, Germans prefer the simple past: ich war, du warst, er war, wir waren; ich hatte, du hattest, er hatte, wir hatten.\n\nvor + dative = ago: vor zwei Jahren.",
                     "الأفعال اللي فيها حركة أو تغيّر حالة بتعمل الـ Perfekt بـ sein: gehen ← ich bin gegangen، umziehen ← wir sind umgezogen، kommen ← er ist gekommen، werden ← ich bin geworden.\n\nمع sein وhaben الألمان بيفضلوا الماضي البسيط: ich war, du warst, er war, wir waren؛ ich hatte, du hattest, er hatte, wir hatten.\n\nvor + داتيف = من (مدة): vor zwei Jahren = من سنتين."),
                    [("Wir ___ nach Alexandria umgezogen.", "sind", "sein"), ("Ich ___ ein Kind. (past)", "war", "sein"),
                     ("Er ___ viel Arbeit. (past)", "hatte", "haben"), ("___ zwei Jahren bin ich gekommen.", "Vor", "vor")]),
            "nl": G(("Perfect with zijn; was and had", "الماضي التام مع zijn؛ was وhad"),
                    ("Like German, verbs of movement and change use zijn: gaan → ik ben gegaan, verhuizen → we zijn verhuisd, komen → hij is gekomen, trouwen → ze zijn getrouwd.\n\nSimple past of zijn and hebben: ik was, wij waren; ik had, wij hadden.\n\nAgo = ... geleden after the time: twee jaar geleden. When (once, in the past) = toen: Toen ik een kind was ...",
                     "زي الألماني، أفعال الحركة والتغيّر بتاخد zijn: gaan ← ik ben gegaan، verhuizen ← we zijn verhuisd، komen ← hij is gekomen، trouwen ← ze zijn getrouwd.\n\nالماضي البسيط لـ zijn وhebben: ik was, wij waren؛ ik had, wij hadden.\n\nمن (مدة) = ... geleden بعد المدة: twee jaar geleden. ولما (في الماضي) = toen: Toen ik een kind was ..."),
                    [("We ___ naar Alexandrië verhuisd.", "zijn", "zijn"), ("Ik ___ een kind. (past)", "was", "zijn"),
                     ("Twee jaar ___ ben ik gekomen.", "geleden", "geleden"), ("___ ik klein was, woonde ik in Caïro.", "Toen", "toen")]),
            "sv": {"title": ("The past tense and för ... sedan", "الماضي وför ... sedan"),
 "text": ("The Swedish past has one form for every person. Group 1 (-a verbs) adds -ade: flytta → flyttade. Group 2 adds -de or -te: gifta sig → gifte sig, åka → åkte. Strong verbs change vowel: vara → var, gå → gick, födas → föddes.\n\nAgo = för ... sedan around the time: för två år sedan.\n\nWhen in the past = när: När jag var barn flyttade vi till Alexandria.",
          "الماضي السويدي ليه شكل واحد لكل الأشخاص. المجموعة 1 (أفعال ‎-a) بتزود ‎-ade: flytta ← flyttade. المجموعة 2 بتزود ‎-de أو ‎-te: gifta sig ← gifte sig، åka ← åkte. والأفعال القوية بيتغير حرفها: vara ← var، gå ← gick، födas ← föddes (اتولد).\n\n«من (مدة)» = för ... sedan حوالين المدة: för två år sedan (من سنتين).\n\n«لما» في الماضي = när: När jag var barn flyttade vi till Alexandria (لما كنت صغير عزّلنا إسكندرية)."),
 "exercises": [("När jag ___ barn flyttade vi. (vara)", "var", "vara"), ("För två år ___ åkte jag till Tyskland.", "sedan", "för ... sedan"),
               ("Mina föräldrar ___ sig 1990. (gifta)", "gifte", "gifta sig"), ("Jag ___ i Kairo. (födas)", "föddes", "födas")],
 "table": [["group", "infinitive", "past"], ["1", "flytta", "flyttade"], ["2", "åka", "åkte"], ["2", "gifta sig", "gifte sig"], ["strong", "vara", "var"], ["strong", "gå", "gick"]]},
        },
        "text": {
            "slug": "biography",
            "title": {
                "de": "Mein Leben in einem Dorf und einer Stadt",
                "nl": "Mijn leven in een dorp en een stad",
                "sv": "Mitt liv i en by och en stad",
            },
            "body": {
                "de": "Ich bin in einem kleinen Dorf in Oberägypten geboren. Als Kind habe ich bei meinen Großeltern gewohnt; meine Eltern hatten dort ein kleines Geschäft. Mit achtzehn bin ich in die Stadt gezogen und habe Pharmazie studiert. Das Studium war schwer: viele Prüfungen, wenig Geld und wenig Schlaf. Nach dem Studium habe ich in einem Krankenhaus gearbeitet. Vor fünf Jahren habe ich geheiratet, und heute habe ich zwei Kinder. Wenn ich zurückblicke, ist das Dorf noch immer meine Heimat.",
                "nl": "Ik ben in een klein dorp in Opper-Egypte geboren. Als kind woonde ik bij mijn grootouders; mijn ouders hadden daar een kleine winkel. Toen ik achttien was, ben ik naar de stad verhuisd en heb ik farmacie gestudeerd. De studie was zwaar: veel examens, weinig geld en weinig slaap. Na mijn studie heb ik in een ziekenhuis gewerkt. Vijf jaar geleden ben ik getrouwd, en vandaag heb ik twee kinderen. Als ik terugkijk, is het dorp nog steeds mijn thuis.",
                "sv": "Jag föddes i en liten by i Övre Egypten. Som barn bodde jag hos mina morföräldrar; mina föräldrar hade en liten affär där. När jag var arton flyttade jag till staden och studerade farmaci. Studierna var tunga: många examina, lite pengar och lite sömn. Efter studierna arbetade jag på ett sjukhus. För fem år sedan gifte jag mig, och i dag har jag två barn. När jag ser tillbaka är byn fortfarande mitt hem.",
            },
            "en": "I was born in a small village in Upper Egypt. As a child I lived with my grandparents; my parents had a small shop there. When I was eighteen I moved to the city and studied pharmacy. The studies were hard: many exams, little money and little sleep. After my studies I worked in a hospital. Five years ago I got married, and today I have two children. When I look back, the village is still my home.",
            "ar": "اتولدت في قرية صغيرة في الصعيد. وأنا صغير كنت عايش عند جدي وجدتي؛ وأهلي كان عندهم محل صغير هناك. لما بقيت 18 سنة عزّلت المدينة ودرست صيدلة. الدراسة كانت صعبة: امتحانات كتير، وفلوس قليلة، ونوم قليل. بعد الدراسة اشتغلت في مستشفى. من خمس سنين اتجوزت، والنهاردة عندي طفلين. ولما أبصّ ورا، القرية لسه بيتي.",
            "glossary": ["village", "be_born", "study", "marry", "childhood"],
            "questions": {
                "de": [
                    ("Wo ist der Erzähler geboren?", ["In Kairo", "In einem Dorf", "In Deutschland"], 1),
                    ("Was hat er studiert?", ["Medizin", "Jura", "Pharmazie"], 2),
                    ("Wie viele Kinder hat er heute?", ["Ein Kind", "Zwei Kinder", "Drei Kinder"], 1),
                ],
                "nl": [
                    ("Waar is de verteller geboren?", ["In Caïro", "In een dorp", "In Duitsland"], 1),
                    ("Wat heeft hij gestudeerd?", ["Geneeskunde", "Rechten", "Farmacie"], 2),
                    ("Hoeveel kinderen heeft hij nu?", ["Een kind", "Twee kinderen", "Drie kinderen"], 1),
                ],
                "sv": [
                    ("Var föddes berättaren?", ["I Kairo", "I en by", "I Tyskland"], 1),
                    ("Vad studerade han?", ["Medicin", "Juridik", "Farmaci"], 2),
                    ("Hur många barn har han i dag?", ["Ett barn", "Två barn", "Tre barn"], 1),
                ],
            },
        },
    },
    {
        "key": "u02",
        "write_en": "your best friend and how you met",
        "write_ar": "أقرب صاحب ليك وإزاي اتعرفتوا",
        "words": """
meet | v | to meet | يقابل | treffen | ontmoeten | träffa
love_v | v | to love | يحب | lieben | houden van | älska
help | v | to help | يساعد | helfen | helpen | hjälpa
like_person | v | to like (someone) | يستلطف، يحب | mögen | aardig vinden | tycka om
party | n | party | حفلة | die Party, Partys | het feest, feesten | en fest, fester
relationship | n | relationship | علاقة | die Beziehung, Beziehungen | de relatie, relaties | ett förhållande, förhållanden
neighbour | n | neighbour | جار | der Nachbar, Nachbarn | de buurman, buren | en granne, grannar
girlfriend | n | girlfriend; female friend | صاحبة، حبيبة | die Freundin, Freundinnen | de vriendin, vriendinnen | en flickvän, flickvänner
together | adv | together | مع بعض | zusammen | samen | tillsammans
argue | v | to argue | يتخانق | sich streiten | ruzie maken | bråka
remember | v | to remember | يفتكر | sich erinnern | zich herinneren | komma ihåg
invite | v | to invite | يعزم | einladen | uitnodigen | bjuda in
friend_male | n | (male) friend | صاحب | der Freund, Freunde | de vriend, vrienden | en vän, vänner
friendship | n | friendship | صداقة | die Freundschaft, Freundschaften | de vriendschap, vriendschappen | en vänskap, vänskaper
best_friend | n | best friend | أعز صاحب | der beste Freund, besten Freunde | de beste vriend, beste vrienden | en bästa vän, bästa vänner
colleague | n | colleague | زميل شغل | der Kollege, Kollegen | de collega, collega's | en kollega, kollegor
classmate | n | classmate | زميل دراسة | der Mitschüler, Mitschüler | de klasgenoot, klasgenoten | en klasskamrat, klasskamrater
acquaintance | n | acquaintance | معرفة | der Bekannte, Bekannten | de kennis, kennissen | en bekant, bekanta
guest | n | guest | ضيف | der Gast, Gäste | de gast, gasten | en gäst, gäster
host | n | host | المضيف | der Gastgeber, Gastgeber | de gastheer, gastheren | en värd, värdar
couple | n | couple | اتنين مع بعض | das Paar, Paare | het stel, stellen | ett par, par
partner | n | partner | شريك | der Partner, Partner | de partner, partners | en partner, partner
husband | n | husband | جوز | der Ehemann, Ehemänner | de echtgenoot, echtgenoten | en make, makar
wife | n | wife | مرات | die Ehefrau, Ehefrauen | de echtgenote, echtgenotes | en fru, fruar
boyfriend | n | boyfriend | حبيب | der Freund, Freunde | de vriend, vrienden | en pojkvän, pojkvänner
miss_person | v | to miss (someone) | يوحشك حد | vermissen | missen | sakna
visit | v | to visit | يزور | besuchen | bezoeken | besöka
stay_overnight | v | to stay overnight | يبات | übernachten | blijven slapen | övernatta
laugh | v | to laugh | يضحك | lachen | lachen | skratta
talk_v | v | to talk | يتكلم | reden | praten | prata
call_v | v | to call (by phone) | يتصل | anrufen | bellen | ringa
text_v | v | to text | يبعت رسالة | simsen | sms'en | messa
promise | v | to promise | يوعد | versprechen | beloven | lova
forgive | v | to forgive | يسامح | verzeihen | vergeven | förlåta
secret | n | secret | سر | das Geheimnis, Geheimnisse | het geheim, geheimen | en hemlighet, hemligheter
joke | n | joke | نكتة | der Witz, Witze | de grap, grappen | ett skämt, skämt
funny | adj | funny | مسلي | lustig | grappig | rolig
honest | adj | honest | صادق | ehrlich | eerlijk | ärlig
nice_person | adj | kind, nice | طيب | nett | aardig | snäll
shy | adj | shy | خجول | schüchtern | verlegen | blyg
upset | adj | upset | متضايق | verärgert | verdrietig | ledsen
lonely | adj | lonely | لوحده | einsam | eenzaam | ensam
close_adj | adj | close (of a relationship) | قريب | eng | hecht | nära
contact | n | contact | تواصل | der Kontakt, Kontakte | het contact, contacten | en kontakt, kontakter
message | n | message | رسالة | die Nachricht, Nachrichten | het bericht, berichten | ett meddelande, meddelanden
phone_call | n | phone call | مكالمة | der Anruf, Anrufe | het telefoontje, telefoontjes | ett telefonsamtal, telefonsamtal
date_n | n | date (romantic) | موعد | die Verabredung, Verabredungen | het afspraakje, afspraakjes | en dejt, dejter
quarrel | n | quarrel | خناقة | der Streit, Streite | de ruzie, ruzies | ett gräl, gräl
advice | n | advice | نصيحة | der Rat, Ratschläge | het advies, adviezen | ett råd, råd
support | v | to support | يدعم | unterstützen | steunen | stötta
borrow | v | to borrow | يستلف | leihen | lenen | låna
lend | v | to lend | يسلف | verleihen | uitlenen | låna ut
gift | n | gift | هدية | das Geschenk, Geschenke | het cadeau, cadeaus | en present, presenter
surprise | n | surprise | مفاجأة | die Überraschung, Überraschungen | de verrassing, verrassingen | en överraskning, överraskningar
celebrate | v | to celebrate | يحتفل | feiern | vieren | fira
meet_up | v | to meet up | يتجمعوا | sich treffen | afspreken | träffas
make_up | v | to make up | يتصالح | sich versöhnen | het goedmaken | försonas
get_along | v | to get along | يتفاهم | sich verstehen | het goed kunnen vinden | komma överens
fall_in_love | v | to fall in love | يحب | sich verlieben | verliefd worden | bli kär
break_up | v | to break up | ينفصل | sich trennen | uit elkaar gaan | göra slut
keep_in_touch | v | to keep in touch | يفضل على تواصل | in Kontakt bleiben | contact houden | hålla kontakt
lonely | adj | lonely | لوحده | einsam | eenzaam | ensam
introduce_v | v | to introduce | يعرّف | vorstellen | voorstellen | presentera
circle_of_friends | n | circle of friends | شلة | die Clique, Cliquen | het vriendengroepje, vriendengroepjes | kompisgänget, kompisgängen
distance_n | n | distance | مسافة | die Entfernung, Entfernungen | de afstand, afstanden | avståndet, avstånden
gift_for | n | favour | خدمة | der Gefallen, Gefallen | de gunst, gunsten | tjänsten, tjänsterna
care_v | v | to care about someone | يهتم | sich kümmern | om iemand geven | bry sig om
miss_someone | v | to miss someone | يوحشك حد | vermissen | missen | sakna
neighbourly | adj | friendly with the neighbours | على وفاق مع الجيران | nachbarschaftlich | bevriend met de buren | vän med grannarna
""",
        "sentences": """
I met my friend at a party. | قابلت صاحبي في حفلة. | Ich habe meinen Freund auf einer Party getroffen. | Ik heb mijn vriend op een feest ontmoet. | Jag träffade min vän på en fest.
Can you help me? | ممكن تساعدني؟ | Kannst du mir helfen? | Kun je me helpen? | Kan du hjälpa mig?
I remember our first holiday together. | فاكر أول إجازة لينا مع بعض. | Ich erinnere mich an unseren ersten Urlaub zusammen. | Ik herinner me onze eerste vakantie samen. | Jag kommer ihåg vår första semester tillsammans.
We are inviting the neighbours. | هنعزم الجيران. | Wir laden die Nachbarn ein. | We nodigen de buren uit. | Vi bjuder in grannarna.
My best friend and I met at school. | أنا وأعز صاحبي اتعرفنا في المدرسة. | Mein bester Freund und ich haben uns in der Schule kennengelernt. | Mijn beste vriend en ik hebben elkaar op school leren kennen. | Min bästa vän och jag lärde känna varandra i skolan.
I trust her completely, she never tells my secrets. | بثق فيها تمامًا، عمرها ما تقول أسراري. | Ich vertraue ihr völlig, sie erzählt meine Geheimnisse nie. | Ik vertrouw haar volledig, ze vertelt mijn geheimen nooit. | Jag litar helt på henne, hon berättar aldrig mina hemligheter.
My colleague and my flatmate are coming to the party. | زميلي في الشغل وشريكي في الشقة جايين الحفلة. | Mein Kollege und mein Mitbewohner kommen zur Party. | Mijn collega en mijn huisgenoot komen naar het feest. | Min kollega och min rumskamrat kommer på festen.
The couple invited the guests and the host thanked them. | الاتنين عزو الضيوف، والمضيف شكرهم. | Das Paar hat die Gäste eingeladen, und der Gastgeber hat ihnen gedankt. | Het stel nodigde de gasten uit en de gastheer bedankte hen. | Paret bjöd in gästerna och värden tackade dem.
My wife is angry because I forgot our date. | مراتي زعلانة عشان نسيت ميعادنا. | Meine Frau ist wütend, weil ich unsere Verabredung vergessen habe. | Mijn vrouw is boos omdat ik ons afspraakje vergeten ben. | Min fru är arg för att jag glömde vår dejt.
He is shy, but he laughs at every joke. | هو خجول، بس بيضحك على كل نكتة. | Er ist schüchtern, aber er lacht über jeden Witz. | Hij is verlegen, maar hij lacht om elke grap. | Han är blyg men skrattar åt varje skämt.
We argued, then I apologised and he forgave me. | اتخانقنا، وبعدين اعتذرت وهو سامحني. | Wir haben uns gestritten, dann habe ich mich entschuldigt und er hat mir verziehen. | We hebben ruzie gehad, toen heb ik mijn excuses aangeboden en hij heeft me vergeven. | Vi grälade, sedan bad jag om ursäkt och han förlät mig.
I miss my old classmates, so I call them and we talk for hours. | وحشوني زمايلي القدام، فبتصل بيهم ونتكلم ساعات. | Ich vermisse meine alten Mitschüler, deshalb rufe ich sie an und wir reden stundenlang. | Ik mis mijn oude klasgenoten, dus ik bel ze en we praten uren. | Jag saknar mina gamla klasskamrater, så jag ringer dem och vi pratar i timmar.
Can you lend me your car? I will bring it back tomorrow, I promise. | ممكن تسلفني عربيتك؟ هرجّعها بكرة، بوعدك. | Kannst du mir dein Auto leihen? Ich bringe es morgen zurück, verspreche ich. | Kun je me je auto lenen? Ik breng hem morgen terug, beloof ik. | Kan du låna mig din bil? Jag lämnar tillbaka den i morgon, jag lovar.
She is honest and nice, and her opinion matters to me. | هي صادقة وطيبة، ورأيها مهم عندي. | Sie ist ehrlich und nett, und ihre Meinung ist mir wichtig. | Ze is eerlijk en aardig, en haar mening is belangrijk voor mij. | Hon är ärlig och snäll och hennes åsikt betyder mycket för mig.
We disagree about the gift, so we share the cost. | إحنا مختلفين على الهدية، فبنتقاسم التكلفة. | Wir sind uns über das Geschenk nicht einig, also teilen wir die Kosten. | We zijn het oneens over het cadeau, dus we delen de kosten. | Vi är inte överens om presenten, så vi delar på kostnaden.
The surprise party is on Saturday; we celebrate at my flat. | حفلة المفاجأة يوم السبت، وهنحتفل في شقتي. | Die Überraschungsparty ist am Samstag; wir feiern in meiner Wohnung. | Het verrassingsfeest is zaterdag; we vieren het in mijn appartement. | Överraskningsfesten är på lördag, vi firar i min lägenhet.
My neighbour is only an acquaintance, but we meet up every week. | جاري مجرد معرفة، بس بنتقابل كل أسبوع. | Mein Nachbar ist nur ein Bekannter, aber wir treffen uns jede Woche. | Mijn buurman is alleen een kennis, maar we spreken elke week af. | Min granne är bara en bekant, men vi träffas varje vecka.
She stays overnight when she visits me, and we talk until midnight. | بتنام عندي لما تزورني، ونتكلم لحد نص الليل. | Sie übernachtet bei mir, wenn sie mich besucht, und wir reden bis Mitternacht. | Ze blijft slapen als ze me bezoekt, en we praten tot middernacht. | Hon övernattar när hon besöker mig och vi pratar till midnatt.
He is lonely and upset, so I support him and send him a message. | هو لوحده ومتضايق، فبدعمه وببعته رسالة. | Er ist einsam und verärgert, deshalb unterstütze ich ihn und schicke ihm eine Nachricht. | Hij is eenzaam en verdrietig, dus ik steun hem en stuur hem een bericht. | Han är ensam och ledsen, så jag stöttar honom och skickar ett meddelande.
We are a close couple; my partner is also my best friend. | إحنا اتنين قريبين من بعض؛ شريكي كمان أعز صاحبي. | Wir sind ein enges Paar; mein Partner ist auch mein bester Freund. | Wij zijn een hecht stel; mijn partner is ook mijn beste vriend. | Vi är ett nära par, min partner är också min bästa vän.
I need your advice about my boyfriend. | محتاج نصيحتك بخصوص حبيبي. | Ich brauche deinen Rat wegen meines Freundes. | Ik heb je advies nodig over mijn vriend. | Jag behöver ditt råd om min pojkvän.
The phone call was short; she promised to text me later. | المكالمة كانت قصيرة؛ وعدت إنها تبعتيلي رسالة بعدين. | Der Anruf war kurz; sie hat versprochen, mir später zu schreiben. | Het telefoontje was kort; ze beloofde me later te sms'en. | Telefonsamtalet var kort, hon lovade att messa mig senare.
""",
        "grammar": {
            "de": G(("Dative verbs and reflexive verbs", "أفعال الداتيف والأفعال الانعكاسية"),
                    ("Some verbs take a dative object: helfen, danken, gefallen, gehören, antworten. Kannst du mir helfen? Das Buch gehört ihm.\n\nDative pronouns: mir, dir, ihm, ihr, uns, euch, ihnen/Ihnen.\n\nReflexive verbs use a pronoun for the same person: ich erinnere mich, du erinnerst dich, er erinnert sich, wir erinnern uns. sich streiten = to argue.",
                     "فيه أفعال مفعولها بيبقى داتيف: helfen, danken, gefallen, gehören, antworten. Kannst du mir helfen? Das Buch gehört ihm.\n\nضماير الداتيف: mir, dir, ihm, ihr, uns, euch, ihnen/Ihnen.\n\nالأفعال الانعكاسية بتستخدم ضمير لنفس الشخص: ich erinnere mich, du erinnerst dich, er erinnert sich, wir erinnern uns. وsich streiten = يتخانق."),
                    [("Kannst du ___ helfen? (ich)", "mir", "ich"), ("Ich erinnere ___ an den Urlaub.", "mich", "sich"),
                     ("Das Buch gehört ___. (er)", "ihm", "er"), ("Wir streiten ___ nie.", "uns", "sich")],
                    [["", "ich", "du", "er", "sie", "wir", "ihr", "sie/Sie"], ["dative", "mir", "dir", "ihm", "ihr", "uns", "euch", "ihnen/Ihnen"], ["reflexive (acc.)", "mich", "dich", "sich", "sich", "uns", "euch", "sich"]]),
            "nl": G(("Reflexive verbs and separable invite", "الأفعال الانعكاسية والفعل المنفصل uitnodigen"),
                    ("Reflexive pronouns: me, je, zich, ons, je, zich: Ik herinner me, jij herinnert je, hij herinnert zich, wij herinneren ons.\n\nDutch has no dative case: Kun je me helpen? Ik geef hem het boek.\n\nuitnodigen splits: We nodigen de buren uit. houden van = to love: Ik hou van jou.",
                     "ضماير الانعكاس: me, je, zich, ons, je, zich: Ik herinner me, jij herinnert je, hij herinnert zich, wij herinneren ons.\n\nالهولندي مفيهوش داتيف: Kun je me helpen? Ik geef hem het boek.\n\nuitnodigen بينفصل: We nodigen de buren uit. وhouden van = يحب: Ik hou van jou."),
                    [("Ik herinner ___ de vakantie.", "me", "zich"), ("We nodigen de buren ___.", "uit", "uitnodigen"),
                     ("Ik hou ___ jou.", "van", "houden van"), ("Hij herinnert ___ niets.", "zich", "zich")]),
            "sv": {"title": ("Object pronouns and particle verbs", "ضماير المفعول والأفعال اللي ليها جزء"),
 "text": ("Object pronouns come after the verb: Kan du hjälpa mig? Jag träffade honom på en fest.\n\nMany verbs have a stressed particle: bjuda in (invite), komma ihåg (remember), tycka om (like). The particle comes straight after the verb: Vi bjuder in grannarna. Vi bjuder in dem.\n\ntycka om = like a person or thing: Jag tycker om henne.",
          "ضماير المفعول بتيجي بعد الفعل: Kan du hjälpa mig? (ممكن تساعدني؟) Jag träffade honom på en fest.\n\nأفعال كتير ليها جزء صغير عليه الضغط: bjuda in (يعزم)، komma ihåg (يفتكر)، tycka om (يحب/يعجبه). والجزء ده بييجي على طول بعد الفعل: Vi bjuder in grannarna. Vi bjuder in dem.\n\ntycka om = يحب شخص أو حاجة: Jag tycker om henne (بحبها/هي عاجباني)."),
 "exercises": [("Kan du hjälpa ___? (me)", "mig", "jag"), ("Vi bjuder ___ grannarna.", "in", "bjuda in"),
               ("Jag kommer ___ vår första semester.", "ihåg", "komma ihåg"), ("Jag tycker ___ henne.", "om", "tycka om")]},
        },
        "text": {
            "slug": 'my_best_friend',
            "title": {
                'de': 'Mein bester Freund',
                'nl': 'Mijn beste vriend',
                'sv': 'Min bästa vän',
            },
            "body": {
                'de': 'Mein bester Freund heißt Karim. Wir kennen uns seit der Schule, und wir haben uns damals im Bus kennengelernt. Karim ist ruhig, aber er hat einen guten Humor. Wir streiten uns manchmal, meistens über Fußball, aber wir versöhnen uns am nächsten Tag wieder. Als er zwei Jahre in Deutschland gearbeitet hat, haben wir jeden Sonntag telefoniert, damit wir in Kontakt bleiben. Er ist der einzige Mensch, dem ich alles erzähle. Wenn ich ein Problem habe, ruft er mich abends an und fragt: Hast du Zeit? Dann sitzen wir in einem Café und reden bis Mitternacht.',
                'nl': "Mijn beste vriend heet Karim. We kennen elkaar sinds school en we hebben elkaar toen in de bus leren kennen. Karim is rustig, maar hij heeft een goed gevoel voor humor. Soms maken we ruzie, meestal over voetbal, maar de volgende dag maken we het weer goed. Toen hij twee jaar in Duitsland werkte, belden we elke zondag, zodat we contact hielden. Hij is de enige mens aan wie ik alles vertel. Als ik een probleem heb, belt hij me 's avonds op en vraagt: Heb je tijd? Dan zitten we in een café en praten tot middernacht.",
                'sv': 'Min bästa vän heter Karim. Vi har känt varandra sedan skolan och vi lärde känna varandra på bussen då. Karim är lugn men han har en bra humor. Ibland grälar vi, oftast om fotboll, men nästa dag försonas vi igen. När han arbetade två år i Tyskland ringde vi varje söndag så att vi höll kontakt. Han är den enda människa som jag berättar allt för. När jag har ett problem ringer han mig på kvällen och frågar: Har du tid? Då sitter vi på ett café och pratar till midnatt.',
            },
            "en": 'My best friend is called Karim. We have known each other since school, and we met on the bus back then. Karim is quiet, but he has a good sense of humour. We argue sometimes, mostly about football, but the next day we make up again. When he worked in Germany for two years, we phoned every Sunday so that we kept in touch. He is the only person I tell everything to. When I have a problem, he calls me in the evening and asks: Do you have time? Then we sit in a café and talk until midnight.',
            "ar": 'أقرب صاحبي اسمه كريم. إحنا نعرف بعض من أيام المدرسة، واتعرفنا وقتها في الأتوبيس. كريم هادي، بس دمه خفيف. ساعات بنتخانق، أغلب الوقت على الكورة، بس تاني يوم بنتصالح. لما اشتغل سنتين في ألمانيا كنا بنتكلم كل يوم حد، عشان نفضل على تواصل. هو الإنسان الوحيد اللي بحكيله كل حاجة. لما يكون عندي مشكلة بيکلمني بالليل ويسألني: عندك وقت؟ وقتها بنقعد في كافيه ونتكلم لحد نص الليل.',
            "glossary": [],
            "questions": {
                'de': [
                    ('Wo haben sich die beiden kennengelernt?', ['In der Schule', 'Im Bus', 'In Deutschland'], 1),
                    ('Worüber streiten sie meistens?', ['Über Geld', 'Über Fußball', 'Über die Arbeit'], 1),
                    ('Wie oft haben sie telefoniert, als Karim in Deutschland war?', ['Jeden Tag', 'Jeden Sonntag', 'Nie'], 1),
                ],
                'nl': [
                    ('Waar hebben ze elkaar leren kennen?', ['Op school', 'In de bus', 'In Duitsland'], 1),
                    ('Waar maken ze meestal ruzie over?', ['Over geld', 'Over voetbal', 'Over werk'], 1),
                    ('Hoe vaak belden ze toen Karim in Duitsland was?', ['Elke dag', 'Elke zondag', 'Nooit'], 1),
                ],
                'sv': [
                    ('Var lärde de känna varandra?', ['I skolan', 'På bussen', 'I Tyskland'], 1),
                    ('Vad grälar de oftast om?', ['Om pengar', 'Om fotboll', 'Om jobbet'], 1),
                    ('Hur ofta ringde de när Karim var i Tyskland?', ['Varje dag', 'Varje söndag', 'Aldrig'], 1),
                ],
            },
        },
    },
    {
        "key": "u03",
        "write_en": "what you are wearing today and your favourite clothes",
        "write_ar": "لابس إيه النهاردة وإيه هدومك المفضلة",
        "words": """
clothes | n | clothes | هدوم | die Kleidung | de kleding | kläder
trousers | n | trousers | بنطلون | die Hose, Hosen | de broek, broeken | ett par byxor
dress | n | dress | فستان | das Kleid, Kleider | de jurk, jurken | en klänning, klänningar
shoe | n | shoe | جزمة | der Schuh, Schuhe | de schoen, schoenen | en sko, skor
jacket | n | jacket | جاكيت | die Jacke, Jacken | de jas, jassen | en jacka, jackor
wear | v | to wear | يلبس | tragen | dragen | ha på sig
try_on | v | to try on | يقيس | anprobieren | passen | prova
colour | n | colour | لون | die Farbe, Farben | de kleur, kleuren | en färg, färger
red | adj | red | أحمر | rot | rood | röd
blue | adj | blue | أزرق | blau | blauw | blå
black | adj | black | أسود | schwarz | zwart | svart
size | n | size | مقاس | die Größe, Größen | de maat, maten | en storlek, storlekar
blouse | n | blouse | بلوزة | die Bluse, Blusen | de blouse, blouses | en blus, blusar
sweater | n | sweater | بلوفر | der Pullover, Pullover | de trui, truien | en tröja, tröjor
jacket | n | jacket | جاكيت | die Jacke, Jacken | het jasje, jasjes | en jacka, jackor
coat | n | coat | بالطو | der Mantel, Mäntel | de jas, jassen | en rock, rockar
trousers | n | trousers | بنطلون | die Hose, Hosen | de broek, broeken | en byxa, byxor
jeans | n | jeans | جينز | die Jeans, Jeans | de spijkerbroek, spijkerbroeken | en jeans, jeans
skirt | n | skirt | جيبة | der Rock, Röcke | de rok, rokken | en kjol, kjolar
dress | n | dress | فستان | das Kleid, Kleider | de jurk, jurken | en klänning, klänningar
suit | n | suit | بدلة | der Anzug, Anzüge | het pak, pakken | en kostym, kostymer
tie | n | tie | كرافة | die Krawatte, Krawatten | de stropdas, stropdassen | en slips, slipsar
scarf | n | scarf | سكارف | der Schal, Schals | de sjaal, sjaals | en halsduk, halsdukar
gloves | n | gloves | جوانتي | die Handschuhe | de handschoenen | en handskar, handskar
hat | n | hat | قبعة | der Hut, Hüte | de hoed, hoeden | en hatt, hattar
cap | n | cap | كاب | die Mütze, Mützen | de pet, petten | en keps, kepsar
boots | n | boots | بوت | die Stiefel | de laarzen | en stövlar, stövlar
shoes | n | shoes | جزمة | die Schuhe | de schoenen | en skor, skor
socks | n | socks | شراب | die Socken | de sokken | en strumpor, strumpor
belt | n | belt | حزام | der Gürtel, Gürtel | de riem, riemen | en bälte, bälten
bag | n | bag | شنطة | die Tasche, Taschen | de tas, tassen | en väska, väskor
wallet | n | wallet | محفظة | die Geldbörse, Geldbörsen | de portemonnee, portemonnees | en plånbok, plånböcker
watch | n | watch | ساعة يد | die Armbanduhr, Armbanduhren | het horloge, horloges | en klocka, klockor
ring | n | ring | خاتم | der Ring, Ringe | de ring, ringen | en ring, ringar
earring | n | earring | حلق | der Ohrring, Ohrringe | de oorbel, oorbellen | en örhänge, örhängen
necklace | n | necklace | عقد | die Halskette, Halsketten | de ketting, kettingen | en halsband, halsband
glasses | n | glasses | نضارة | die Brille, Brillen | de bril, brillen | en glasögon, glasögon
sunglasses | n | sunglasses | نضارة شمس | die Sonnenbrille, Sonnenbrillen | de zonnebril, zonnebrillen | en solglasögon, solglasögon
size | n | size | مقاس | die Größe, Größen | de maat, maten | en storlek, storlekar
fitting_room | n | fitting room | غرفة القياس | die Umkleidekabine, Umkleidekabinen | de paskamer, paskamers | en provhytt, provhytter
try_on | v | to try on | يقيس | anprobieren | passen | prova
wear | v | to wear | يلبس | tragen | dragen | ha på sig
put_on | v | to put on | يلبس (حاجة) | anziehen | aantrekken | ta på sig
take_off | v | to take off | يقلع | ausziehen | uittrekken | ta av sig
fit_v | v | to fit | على مقاسه | passen | passen | passa
match_v | v | to match | يمشي مع | passen zu | bijpassen | passa ihop
fashion | n | fashion | موضة | die Mode | de mode | mode, mode
style | n | style | ستايل | der Stil, Stile | de stijl, stijlen | en stil, stilar
trendy | adj | trendy | مودرن | modisch | modieus | modern
old_fashioned | adj | old-fashioned | قديم | altmodisch | ouderwets | gammaldags
pattern | n | pattern | نقشة | das Muster, Muster | het patroon, patronen | ett mönster, mönster
striped | adj | striped | مقلّم | gestreift | gestreept | randig
plain | adj | plain (no pattern) | سادة | einfarbig | effen | enfärgad
tight | adj | tight | ضيق | eng | strak | trång
loose | adj | loose | واسع | weit | los | vid
comfortable | adj | comfortable | مريح | bequem | comfortabel | bekväm
cotton | n | cotton | قطن | die Baumwolle | het katoen | bomull, bomull
wool | n | wool | صوف | die Wolle | de wol | ull, ull
leather | n | leather | جلد | das Leder | het leer | läder, läder
second_hand | adj | second-hand | مستعمل | gebraucht | tweedehands | begagnad
sale | n | sale | تخفيضات | der Schlussverkauf, Schlussverkäufe | de uitverkoop, uitverkopen | en rea, reor
discount | n | discount | خصم | der Rabatt, Rabatte | de korting, kortingen | en rabatt, rabatter
refund | n | refund | استرجاع فلوس | die Rückerstattung, Rückerstattungen | de terugbetaling, terugbetalingen | en återbetalning, återbetalningar
shop_assistant | n | shop assistant | البياع | der Verkäufer, Verkäufer | de verkoper, verkopers | en expedit, expediter
wardrobe | n | wardrobe | دولاب هدوم | der Kleiderschrank, Kleiderschränke | de kledingkast, kledingkasten | en garderob, garderober
mirror | n | mirror | مراية | der Spiegel, Spiegel | de spiegel, spiegels | en spegel, speglar
haircut | n | haircut | قصة شعر | der Haarschnitt, Haarschnitte | het kapsel, kapsels | en frisyr, frisyrer
beard | n | beard | دقن | der Bart, Bärte | de baard, baarden | ett skägg, skägg
curly | adj | curly | مجعد | lockig | krullend | lockig
bald | adj | bald | أصلع | kahl | kaal | flintskallig
slim | adj | slim | رفيع | schlank | slank | smal
""",
        "sentences": """
I am wearing a blue jacket. | لابس جاكيت أزرق. | Ich trage eine blaue Jacke. | Ik draag een blauwe jas. | Jag har på mig en blå jacka.
Can I try on the black trousers? | ممكن أقيس البنطلون الأسود؟ | Kann ich die schwarze Hose anprobieren? | Mag ik de zwarte broek passen? | Kan jag prova de svarta byxorna?
Which size do you need? | محتاج مقاس كام؟ | Welche Größe brauchen Sie? | Welke maat heeft u nodig? | Vilken storlek behöver ni?
This red dress is very nice. | الفستان الأحمر ده حلو جدًا. | Dieses rote Kleid ist sehr schön. | Deze rode jurk is heel mooi. | Den här röda klänningen är mycket fin.
I am trying on the blue jacket in the fitting room. | بجرب الجاكيت الأزرق في غرفة القياس. | Ich probiere die blaue Jacke in der Umkleidekabine an. | Ik pas het blauwe jasje in de paskamer. | Jag provar den blå jackan i provhytten.
The trousers are too tight; do you have them in a bigger size? | البنطلون ضيق أوي؛ عندكم مقاس أكبر؟ | Die Hose ist zu eng; haben Sie sie in einer größeren Größe? | De broek is te strak; hebt u hem in een grotere maat? | Byxorna är för trånga, har ni dem i en större storlek?
This sweater is comfortable and it matches my shoes. | البلوفر ده مريح ويمشي مع جزمتي. | Dieser Pullover ist bequem und passt zu meinen Schuhen. | Deze trui is comfortabel en past bij mijn schoenen. | Den här tröjan är bekväm och passar ihop med mina skor.
She wears a scarf, gloves and a hat in winter. | بتلبس سكارف وجوانتي وقبعة في الشتا. | Sie trägt im Winter einen Schal, Handschuhe und eine Mütze. | Ze draagt in de winter een sjaal, handschoenen en een pet. | Hon har halsduk, handskar och en keps på vintern.
I would like to exchange this shirt, here is the receipt. | عايز أستبدل القميص ده، ودي الفاتورة. | Ich möchte dieses Hemd umtauschen, hier ist der Kassenzettel. | Ik wil dit overhemd omruilen, hier is de bon. | Jag vill byta den här skjortan, här är kvittot.
The wool coat is in the sale with a big discount. | البالطو الصوف في التخفيضات بخصم كبير. | Der Wollmantel ist im Schlussverkauf mit großem Rabatt. | De wollen jas is in de uitverkoop met veel korting. | Yllekappan är på rea med stor rabatt.
He is bald and has a beard, so he looks older. | هو أصلع وعنده دقن، فشكله أكبر. | Er ist kahl und hat einen Bart, deshalb sieht er älter aus. | Hij is kaal en heeft een baard, dus hij ziet er ouder uit. | Han är flintskallig och har skägg, så han ser äldre ut.
I like plain clothes, but my sister likes striped patterns. | أنا بحب الهدوم السادة، بس أختي بتحب النقشات المقلّمة. | Ich mag einfarbige Kleidung, aber meine Schwester mag gestreifte Muster. | Ik houd van effen kleding, maar mijn zus houdt van gestreepte patronen. | Jag gillar enfärgade kläder men min syster gillar randiga mönster.
Second-hand clothes are cheaper, but they do not always fit. | الهدوم المستعملة أرخص، بس مش دايمًا على المقاس. | Gebrauchte Kleidung ist billiger, aber sie passt nicht immer. | Tweedehandskleding is goedkoper, maar het past niet altijd. | Begagnade kläder är billigare men de passar inte alltid.
The shop assistant showed me a leather bag and a necklace. | البياع وراني شنطة جلد وعقد. | Der Verkäufer hat mir eine Ledertasche und eine Halskette gezeigt. | De verkoper liet me een leren tas en een ketting zien. | Expediten visade mig en läderväska och ett halsband.
My wardrobe is full, so I put the old shoes in a bag. | الدولاب مليان، فبحط الجزم القديمة في شنطة. | Mein Kleiderschrank ist voll, deshalb lege ich die alten Schuhe in eine Tasche. | Mijn kledingkast is vol, dus ik doe de oude schoenen in een tas. | Min garderob är full, så jag lägger de gamla skorna i en väska.
She looked in the mirror and took off her sunglasses. | بصّت في المراية وقلعت النضارة الشمس. | Sie hat in den Spiegel geschaut und die Sonnenbrille abgenommen. | Ze keek in de spiegel en zette haar zonnebril af. | Hon tittade i spegeln och tog av sig solglasögonen.
That suit is old-fashioned, but the style suits you. | البدلة دي قديمة، بس الستايل جايب معاك. | Der Anzug ist altmodisch, aber der Stil steht dir. | Dat pak is ouderwets, maar de stijl staat je goed. | Den kostymen är gammaldags men stilen passar dig.
""",
        "grammar": {
            "de": G(("Adjective endings and welch-, dies-", "نهايات الصفات وwelch- وdies-"),
                    ("Before a noun, an adjective takes an ending. After der/die/das (and dies-, welch-): -e in the nominative singular, -en almost everywhere else: der rote Schuh, die blaue Jacke, das rote Kleid, den roten Schuh.\n\nAfter ein/kein/mein the adjective shows the gender itself: ein roter Schuh, eine blaue Jacke, ein rotes Kleid, einen roten Schuh.\n\ndieser/diese/dieses = this; welcher/welche/welches = which.",
                     "الصفة قبل الاسم بتاخد نهاية. بعد der/die/das (وdies- وwelch-): ‎-e في الفاعل المفرد، و‎-en تقريبًا في أي حتة تانية: der rote Schuh، die blaue Jacke، das rote Kleid، den roten Schuh.\n\nبعد ein/kein/mein الصفة هي اللي بتوضح الجنس: ein roter Schuh، eine blaue Jacke، ein rotes Kleid، einen roten Schuh.\n\ndieser/diese/dieses = ده/دي؛ welcher/welche/welches = أنهي."),
                    [("Ich trage eine ___ Jacke. (blau)", "blaue", "blau"), ("Das ist ein ___ Kleid. (rot)", "rotes", "rot"),
                     ("Ich kaufe den ___ Schuh. (schwarz)", "schwarzen", "schwarz"), ("___ Größe brauchen Sie?", "Welche", "welch-")],
                    [["", "masc.", "fem.", "neut."], ["der + adj (nom.)", "der rote", "die rote", "das rote"], ["ein + adj (nom.)", "ein roter", "eine rote", "ein rotes"], ["accusative", "den/einen roten", "die/eine rote", "das rote / ein rotes"]]),
            "nl": G(("Adjective -e and deze, die, welke", "الـ ‎-e في الصفات وdeze وdie وwelke"),
                    ("Dutch adjective rule is short: add -e before a noun, except with a singular het-word after een, geen or no article: een blauwe jas, de zwarte broek, but een rood kostuum, een mooi huis.\n\nSpelling: rood → rode, blauw → blauwe, zwart → zwarte.\n\nthis/these: deze (de-words and plurals), dit (het-words). that: die / dat. which: welke (welk with a het-word).",
                     "قاعدة الصفة في الهولندي قصيرة: زوّد ‎-e قبل الاسم، إلا مع كلمة het مفرد بعد een أو geen أو من غير أداة: een blauwe jas، de zwarte broek، بس een rood kostuum، een mooi huis.\n\nالإملا: rood ← rode، blauw ← blauwe، zwart ← zwarte.\n\nده/دول: deze (لكلمات de والجمع)، dit (لكلمات het). داك: die / dat. أنهي: welke (welk مع كلمة het)."),
                    [("Ik draag een ___ jas. (blauw)", "blauwe", "blauw"), ("___ jurk is heel mooi. (this)", "Deze", "deze / dit"),
                     ("Een ___ huis. (mooi)", "mooi", "mooi"), ("___ maat heeft u nodig?", "Welke", "welk / welke")]),
            "sv": {"title": ("Adjective agreement and den här", "مطابقة الصفة وden här"),
 "text": ("Adjectives agree with the noun: en röd jacka (en word), ett rött hus (ett word adds -t), röda skor (plural adds -a).\n\nWith the definite form you use den / det / de + adjective in -a + noun with ending: den röda klänningen, det röda huset, de svarta byxorna. This is called double definiteness.\n\nden här / det här / de här = this, these: den här jackan, det här huset.",
          "الصفة بتمشي مع الاسم: en röd jacka (كلمة en)، ett rött hus (كلمة ett بتزود ‎-t)، röda skor (الجمع بيزود ‎-a).\n\nمع التعريف بنستخدم den / det / de + الصفة بـ ‎-a + الاسم بنهاية التعريف: den röda klänningen، det röda huset، de svarta byxorna. ده اسمه التعريف المزدوج.\n\nden här / det här / de här = ده، دي، دول: den här jackan، det här huset."),
 "exercises": [("Jag har på mig en ___ jacka. (blå)", "blå", "blå"), ("Kan jag prova de ___ byxorna? (svart)", "svarta", "svart"),
               ("___ här klänningen är fin. (en klänning)", "Den", "den / det"), ("Det är ett ___ hus. (röd)", "rött", "röd")],
 "table": [["", "en word", "ett word", "plural / definite"], ["röd", "röd", "rött", "röda"], ["stor", "stor", "stort", "stora"], ["blå", "blå", "blått", "blå(a)"]]},
        },
    },
    {
        "key": "u04",
        "write_en": "your dream flat and where you would put the furniture",
        "write_ar": "شقة أحلامك وهتحط العفش فين",
        "words": """
rent | n | rent | إيجار | die Miete, Mieten | de huur | en hyra, hyror
rent_v | v | to rent | يأجّر | mieten | huren | hyra
furniture | n | furniture | عفش، أثاث | die Möbel | de meubels | möbler
wall | n | wall | حيطة | die Wand, Wände | de muur, muren | en vägg, väggar
floor | n | floor | أرضية | der Boden, Böden | de vloer, vloeren | ett golv, golv
shelf | n | shelf | رف | das Regal, Regale | de plank, planken | en hylla, hyllor
picture | n | picture | صورة، لوحة | das Bild, Bilder | het schilderij, schilderijen | en tavla, tavlor
put_stand | v | to put (upright) | يحط (واقف) | stellen | zetten | ställa
put_lay | v | to put (lying) | يحط (نايم) | legen | leggen | lägga
hang | v | to hang | يعلّق | hängen | hangen | hänga
landlord | n | landlord | صاحب البيت | der Vermieter, Vermieter | de verhuurder, verhuurders | en hyresvärd, hyresvärdar
neighbourhood | n | neighbourhood | حي، منطقة | die Gegend, Gegenden | de buurt, buurten | ett område, områden
flat | n | flat, apartment | شقة | die Wohnung, Wohnungen | het appartement, appartementen | en lägenhet, lägenheter
landlord | n | landlord | صاحب الشقة | der Vermieter, Vermieter | de verhuurder, verhuurders | en hyresvärd, hyresvärdar
tenant | n | tenant | المستأجر | der Mieter, Mieter | de huurder, huurders | en hyresgäst, hyresgäster
lease | n | lease, tenancy agreement | عقد الإيجار | der Mietvertrag, Mietverträge | het huurcontract, huurcontracten | ett hyreskontrakt, hyreskontrakt
deposit | n | deposit | تأمين | die Kaution, Kautionen | de borg, borgen | en deposition, depositioner
rent_v | v | to rent | يأجر | mieten | huren | hyra
utilities | n | utilities | فواتير المرافق | die Nebenkosten | de energiekosten | el, vatten och värme
electricity | n | electricity | كهربا | der Strom | de stroom | el, el
gas_bill | n | gas bill | فاتورة الغاز | die Gasrechnung, Gasrechnungen | de gasrekening, gasrekeningen | en gasräkning, gasräkningar
water_bill | n | water bill | فاتورة المياه | die Wasserrechnung, Wasserrechnungen | de waterrekening, waterrekeningen | en vattenräkning, vattenräkningar
furnished | adj | furnished | مفروش | möbliert | gemeubileerd | möblerad
unfurnished | adj | unfurnished | من غير فرش | unmöbliert | gemeubileerd? | omöblerad
move_in | v | to move in | يسكن | einziehen | intrekken | flytta in
move_out | v | to move out | يطلع من الشقة | ausziehen | uittrekken | flytta ut
notice_period | n | notice period | مدة الإخطار | die Kündigungsfrist, Kündigungsfristen | de opzegtermijn, opzegtermijnen | en uppsägningstid, uppsägningstider
suburb | n | suburb | ضاحية | der Vorort, Vororte | de buitenwijk, buitenwijken | en förort, förorter
city_centre | n | city centre | وسط البلد | die Innenstadt | het centrum | centrum, centrum
outskirts | n | outskirts | أطراف المدينة | der Stadtrand | de rand van de stad | utkanten, utkanterna
countryside | n | countryside | الريف | das Land | het platteland | landsbygden, landsbygden
block_of_flats | n | block of flats | عمارة | das Mehrfamilienhaus, Mehrfamilienhäuser | het flatgebouw, flatgebouwen | ett hyreshus, hyreshus
ground_floor | n | ground floor | الدور الأرضي | das Erdgeschoss | de begane grond | bottenvåningen, bottenvåningen
top_floor | n | top floor | الدور الأخير | das Obergeschoss | de bovenste verdieping | översta våningen
lift | n | lift | أسانسير | der Aufzug, Aufzüge | de lift, liften | en hiss, hissar
stairs | n | stairs | سلم | die Treppe, Treppen | de trap, trappen | en trappa, trappor
attic | n | attic | علّية | der Dachboden, Dachböden | de zolder, zolders | en vind, vindar
storage_room | n | storage room | مخزن | der Abstellraum, Abstellräume | de berging, bergingen | ett förråd, förråd
parking_space | n | parking space | مكان ركنة | der Parkplatz, Parkplätze | de parkeerplaats, parkeerplaatsen | en parkeringsplats, parkeringsplatser
fence | n | fence | سور | der Zaun, Zäune | het hek, hekken | ett staket, staket
hedge | n | hedge | سور شجر | die Hecke, Hecken | de heg, heggen | en häck, häckar
lawn | n | lawn | نجيلة | der Rasen | het gazon, gazons | en gräsmatta, gräsmattor
repair | v | to repair | يصلّح | reparieren | repareren | reparera
plumber | n | plumber | سباك | der Klempner, Klempner | de loodgieter, loodgieters | en rörmokare, rörmokare
electrician | n | electrician | كهربائي | der Elektriker, Elektriker | de elektricien, elektriciens | en elektriker, elektriker
handyman | n | handyman | صنايعي | der Handwerker, Handwerker | de klusjesman, klusjesmannen | en hantverkare, hantverkare
leak | n | leak | تسريب | das Leck, Lecks | de lekkage, lekkages | ett läckage, läckage
mould | n | mould | عفن | der Schimmel | de schimmel | mögel, mögel
damp | adj | damp | رطب | feucht | vochtig | fuktig
paint_v | v | to paint | يدهن | streichen | schilderen | måla
wallpaper | n | wallpaper | ورق حيطة | die Tapete, Tapeten | het behang | en tapet, tapeter
renovate | v | to renovate | يجدد | renovieren | renoveren | renovera
furniture | n | furniture | عفش | die Möbel | de meubels | möbler, möbler
delivery | n | delivery | توصيل | die Lieferung, Lieferungen | de bezorging, bezorgingen | en leverans, leveranser
assemble | v | to assemble | يركّب | aufbauen | in elkaar zetten | montera
bin | n | bin | زبالة (سلة) | der Mülleimer, Mülleimer | de vuilnisbak, vuilnisbakken | en soptunna, soptunnor
recycling | n | recycling | إعادة تدوير | das Recycling | het recyclen | återvinning, återvinning
sign_v | v | to sign | يوقّع | unterschreiben | ondertekenen | skriva under
quiet_area | n | quiet area | منطقة هادية | die ruhige Gegend | de rustige buurt | ett lugnt område
noisy_street | n | noisy street | شارع فيه دوشة | die laute Straße | de lawaaiige straat | en bullrig gata
move_boxes | n | moving boxes | كراتين النقل | die Umzugskartons | de verhuisdozen | flyttlådor, flyttlådor
storage | n | storage | تخزين | der Stauraum | de opslag | förvaring, förvaring
space | n | space, room | مساحة | der Platz | de ruimte | plats, plats
view | n | view | منظر | die Aussicht, Aussichten | het uitzicht, uitzichten | en utsikt, utsikter
floor | n | floor (storey) | دور | die Etage, Etagen | de verdieping, verdiepingen | en våning, våningar
roof | n | roof | سطح | das Dach, Dächer | het dak, daken | ett tak, tak
garage | n | garage | جراج | die Garage, Garagen | de garage, garages | ett garage, garage
""",
        "sentences": """
The rent is too expensive. | الإيجار غالي أوي. | Die Miete ist zu teuer. | De huur is te duur. | Hyran är för dyr.
I put the shelf against the wall. | حطيت الرف على الحيطة. | Ich stelle das Regal an die Wand. | Ik zet de plank tegen de muur. | Jag ställer hyllan mot väggen.
The picture is hanging on the wall. | الصورة متعلقة على الحيطة. | Das Bild hängt an der Wand. | Het schilderij hangt aan de muur. | Tavlan hänger på väggen.
We live in a quiet neighbourhood. | ساكنين في منطقة هادية. | Wir wohnen in einer ruhigen Gegend. | We wonen in een rustige buurt. | Vi bor i ett lugnt område.
We are renting a furnished flat on the top floor. | بنأجر شقة مفروشة في الدور الأخير. | Wir mieten eine möblierte Wohnung im Obergeschoss. | We huren een gemeubileerd appartement op de bovenste verdieping. | Vi hyr en möblerad lägenhet på översta våningen.
The landlord wants a deposit and a one-year lease. | صاحب الشقة عايز تأمين وعقد إيجار لسنة. | Der Vermieter will eine Kaution und einen Mietvertrag für ein Jahr. | De verhuurder wil een borg en een huurcontract voor een jaar. | Hyresvärden vill ha en deposition och ett hyreskontrakt på ett år.
Rent, electricity and the gas bill are expensive this winter. | الإيجار والكهربا وفاتورة الغاز غاليين الشتا دي. | Miete, Strom und die Gasrechnung sind diesen Winter teuer. | Huur, stroom en de gasrekening zijn deze winter duur. | Hyran, elen och gasräkningen är dyra i vinter.
We moved in on the first of May and the tenant before us moved out in April. | سكنا أول مايو، والمستأجر اللي قبلنا طلع في أبريل. | Wir sind am ersten Mai eingezogen, und der Mieter vor uns ist im April ausgezogen. | We zijn op één mei ingetrokken en de huurder voor ons is in april uitgetrokken. | Vi flyttade in den första maj och hyresgästen före oss flyttade ut i april.
The flat is in a quiet area on the outskirts, not in the city centre. | الشقة في منطقة هادية على أطراف المدينة، مش وسط البلد. | Die Wohnung liegt in einer ruhigen Gegend am Stadtrand, nicht in der Innenstadt. | Het appartement ligt in een rustige buurt aan de rand van de stad, niet in het centrum. | Lägenheten ligger i ett lugnt område i utkanten, inte i centrum.
There is a lift in the block of flats, but the stairs are faster. | فيه أسانسير في العمارة، بس السلم أسرع. | Im Mehrfamilienhaus gibt es einen Aufzug, aber die Treppe ist schneller. | Er is een lift in het flatgebouw, maar de trap is sneller. | Det finns en hiss i hyreshuset men trappan är snabbare.
We use the attic and the storage room for moving boxes. | بنستخدم العلّية والمخزن لكراتين النقل. | Wir nutzen den Dachboden und den Abstellraum für Umzugskartons. | We gebruiken de zolder en de berging voor verhuisdozen. | Vi använder vinden och förrådet för flyttlådor.
The fence and the hedge around the lawn need repair. | السور والشجر حوالين النجيلة محتاجين تصليح. | Der Zaun und die Hecke um den Rasen brauchen eine Reparatur. | Het hek en de heg om het gazon moeten gerepareerd worden. | Staketet och häcken runt gräsmattan behöver repareras.
The plumber came because of a leak, and the electrician checked the electricity. | السباك جه عشان تسريب، والكهربائي كشف على الكهربا. | Der Klempner kam wegen eines Lecks, und der Elektriker hat den Strom geprüft. | De loodgieter kwam voor een lekkage en de elektricien controleerde de stroom. | Rörmokaren kom för ett läckage och elektrikern kontrollerade elen.
There is mould on the wall and the room feels damp. | فيه عفن على الحيطة، والأوضة حاسة إنها رطبة. | An der Wand ist Schimmel und das Zimmer fühlt sich feucht an. | Er zit schimmel op de muur en de kamer voelt vochtig aan. | Det finns mögel på väggen och rummet känns fuktigt.
We want to paint the walls and put up new wallpaper. | عايزين ندهن الحيطة ونحط ورق حيطة جديد. | Wir wollen die Wände streichen und neue Tapeten anbringen. | We willen de muren schilderen en nieuw behang aanbrengen. | Vi vill måla väggarna och sätta upp ny tapet.
The furniture delivery comes on Monday, then we assemble the shelves. | توصيل العفش يوم الاثنين، وبعدين نركّب الرفوف. | Die Möbellieferung kommt am Montag, dann bauen wir die Regale auf. | De meubelbezorging komt maandag, dan zetten we de rekken in elkaar. | Möbelleveransen kommer på måndag, sedan monterar vi hyllorna.
We put the old things in the bin and the recycling is in the garage. | بنحط الحاجات القديمة في الزبالة، وإعادة التدوير في الجراج. | Wir tun die alten Sachen in den Mülleimer, und das Recycling steht in der Garage. | We doen de oude spullen in de vuilnisbak en het recyclen staat in de garage. | Vi lägger de gamla sakerna i soptunnan och återvinningen står i garaget.
Before you sign the contract, read the notice period. | قبل ما توقّع العقد، اقرا مدة الإخطار. | Bevor du den Vertrag unterschreibst, lies die Kündigungsfrist. | Voordat je het contract ondertekent, lees de opzegtermijn. | Innan du skriver under kontraktet, läs uppsägningstiden.
The view from the top floor is beautiful, and there is a parking space. | المنظر من الدور الأخير حلو، وفيه مكان ركنة. | Die Aussicht aus dem Obergeschoss ist schön, und es gibt einen Parkplatz. | Het uitzicht vanaf de bovenste verdieping is mooi en er is een parkeerplaats. | Utsikten från översta våningen är vacker och det finns en parkeringsplats.
""",
        "grammar": {
            "de": G(("Two-way prepositions: wohin? and wo?", "حروف الجر ذات الوجهين: wohin؟ وwo؟"),
                    ("in, an, auf, über, unter, vor, hinter, neben, zwischen take the accusative for movement (wohin?) and the dative for position (wo?).\n\nIch stelle das Regal an die Wand (wohin? → acc.). Das Regal steht an der Wand (wo? → dat.).\n\nVerb pairs: stellen → stehen, legen → liegen, hängen → hängen. The first of each pair is an action, the second a position.",
                     "in وan وauf وüber وunter وvor وhinter وneben وzwischen بتاخد أكوزاتيف مع الحركة (wohin؟ على فين) وداتيف مع المكان (wo؟ فين).\n\nIch stelle das Regal an die Wand (على فين ← أكوزاتيف). Das Regal steht an der Wand (فين ← داتيف).\n\nأزواج الأفعال: stellen ← stehen، legen ← liegen، hängen ← hängen. الأول فعل حركة والتاني مكان."),
                    [("Ich stelle das Regal an ___ Wand.", "die", "die Wand"), ("Das Bild hängt an ___ Wand.", "der", "die Wand"),
                     ("Das Buch ___ auf dem Tisch. (position)", "liegt", "liegen / legen"), ("Ich ___ das Buch auf den Tisch. (action)", "lege", "liegen / legen")]),
            "nl": G(("zetten, leggen, hangen and staan, liggen", "zetten وleggen وhangen وstaan وliggen"),
                    ("Dutch also pairs action and position: zetten (put upright) → staan, leggen (lay) → liggen, hangen → hangen.\n\nIk zet de plank tegen de muur. De plank staat tegen de muur. Ik leg het boek op de tafel. Het boek ligt op de tafel.\n\nNo case changes: op de tafel stays op de tafel. Dutch even uses staan for things in print: Het staat in de krant.",
                     "الهولندي برضه بيقابل الحركة بالمكان: zetten (يحط واقف) ← staan، leggen (يحط نايم) ← liggen، hangen ← hangen.\n\nIk zet de plank tegen de muur. De plank staat tegen de muur. Ik leg het boek op de tafel. Het boek ligt op de tafel.\n\nمفيش تغيير في الأداة: op de tafel زي ما هي. والهولندي بيستخدم staan للمكتوب كمان: Het staat in de krant (مكتوب في الجرنال)."),
                    [("Ik ___ de plank tegen de muur. (action)", "zet", "zetten / staan"), ("Het boek ___ op de tafel. (position)", "ligt", "liggen / leggen"),
                     ("Het schilderij ___ aan de muur.", "hangt", "hangen"), ("De huur is ___ duur. (too)", "te", "te")]),
            "sv": {"title": ("Putting and being: ställa/stå, lägga/ligga", "الحط والوجود: ställa/stå وlägga/ligga"),
 "text": ("Swedish, like German and Dutch, pairs an action verb with a position verb: ställa (put upright) → stå (stand), lägga (lay) → ligga (lie), hänga (hang) → hänga.\n\nJag ställer hyllan mot väggen. Hyllan står mot väggen. Jag lägger boken på bordet. Boken ligger på bordet.\n\nPlace words: på (on), i (in), under (under), bakom (behind), framför (in front of), mellan (between), bredvid (next to). No case changes.",
          "السويدي، زي الألماني والهولندي، بيجوّز فعل الحركة مع فعل الوضع: ställa (يحط واقف) ← stå (واقف)، lägga (يحط نايم) ← ligga (نايم)، hänga (يعلّق) ← hänga (متعلق).\n\nJag ställer hyllan mot väggen. Hyllan står mot väggen. Jag lägger boken på bordet. Boken ligger på bordet.\n\nكلمات المكان: på (على)، i (في)، under (تحت)، bakom (ورا)، framför (قدام)، mellan (بين)، bredvid (جنب). ومفيش حالات إعراب."),
 "exercises": [("Jag ___ hyllan mot väggen. (put upright)", "ställer", "ställa"), ("Tavlan ___ på väggen.", "hänger", "hänga"),
               ("Boken ___ på bordet. (lies)", "ligger", "ligga"), ("Hyllan ___ mot väggen. (stands)", "står", "stå")]},
        },
    },
    {
        "key": "u05",
        "write_en": "your job or the job you would like, and why",
        "write_ar": "شغلك أو الشغل اللي نفسك فيه وليه",
        "words": """
meeting | n | meeting | اجتماع | die Besprechung, Besprechungen | de vergadering, vergaderingen | ett möte, möten
company | n | company | شركة | die Firma, Firmen | het bedrijf, bedrijven | ett företag, företag
salary | n | salary | مرتب | das Gehalt, Gehälter | het salaris, salarissen | en lön, löner
appointment | n | appointment | ميعاد | der Termin, Termine | de afspraak, afspraken | en tid, tider
task | n | task | مهمة | die Aufgabe, Aufgaben | de taak, taken | en uppgift, uppgifter
computer | n | computer | كمبيوتر | der Computer, Computer | de computer, computers | en dator, datorer
email | n | email | إيميل | die E-Mail, E-Mails | de e-mail, e-mails | ett mejl, mejl
earn | v | to earn | يكسب | verdienen | verdienen | tjäna
because | conj | because | عشان | weil | omdat | eftersom
that_conj | conj | that | إن | dass | dat | att
busy | adj | busy | مشغول | beschäftigt | druk | upptagen
interesting | adj | interesting | ممتع، مثير للاهتمام | interessant | interessant | intressant
boss | n | boss | المدير | der Chef, Chefs | de baas, bazen | en chef, chefer
manager | n | manager | مدير الإدارة | der Manager, Manager | de manager, managers | en chef, chefer
department | n | department | قسم | die Abteilung, Abteilungen | de afdeling, afdelingen | en avdelning, avdelningar
salary | n | salary | راتب | das Gehalt, Gehälter | het salaris, salarissen | en lön, löner
wage | n | hourly wage | أجر بالساعة | der Lohn, Löhne | het uurloon, uurloonen | en timlön, timlöner
bonus | n | bonus | بونص | der Bonus, Boni | de bonus, bonussen | en bonus, bonusar
overtime | n | overtime | عمل إضافي | die Überstunden | de overuren | övertid, övertid
part_time | adj | part-time | دوام جزئي | in Teilzeit | in deeltijd | deltid, deltid
full_time | adj | full-time | دوام كامل | in Vollzeit | fulltime | heltid, heltid
temporary | adj | temporary | مؤقت | befristet | tijdelijk | tillfällig
permanent | adj | permanent | دائم | unbefristet | vast | fast
probation | n | probation period | فترة تجربة | die Probezeit, Probezeiten | de proeftijd, proeftijden | en provanställning, provanställningar
hire | v | to hire | يوظّف | einstellen | aannemen | anställa
fire | v | to fire, to dismiss | يفصل من الشغل | kündigen | ontslaan | säga upp
resign | v | to resign | يستقيل | kündigen | ontslag nemen | säga upp sig
unemployment | n | unemployment | بطالة | die Arbeitslosigkeit | de werkloosheid | arbetslöshet, arbetslöshet
union | n | trade union | نقابة | die Gewerkschaft, Gewerkschaften | de vakbond, vakbonden | ett fackförbund, fackförbund
meeting | n | meeting | اجتماع | die Besprechung, Besprechungen | de vergadering, vergaderingen | ett möte, möten
deadline | n | deadline | آخر موعد | die Frist, Fristen | de deadline, deadlines | en deadline, deadlines
project | n | project | مشروع | das Projekt, Projekte | het project, projecten | ett projekt, projekt
task | n | task | مهمة | die Aufgabe, Aufgaben | de taak, taken | en uppgift, uppgifter
report | n | report | تقرير | der Bericht, Berichte | het verslag, verslagen | en rapport, rapporter
presentation | n | presentation | عرض تقديمي | der Vortrag, Vorträge | de presentatie, presentaties | en presentation, presentationer
printer | n | printer | طابعة | der Drucker, Drucker | de printer, printers | en skrivare, skrivare
photocopy | v | to photocopy | يصوّر | kopieren | kopiëren | kopiera
stationery | n | stationery | أدوات مكتبية | die Schreibwaren | de kantoorartikelen | kontorsmaterial, kontorsmaterial
office | n | office | مكتب | das Büro, Büros | het kantoor, kantoren | ett kontor, kontor
factory | n | factory | مصنع | die Fabrik, Fabriken | de fabriek, fabrieken | en fabrik, fabriker
warehouse | n | warehouse | مخزن بضائع | das Lager, Lager | het magazijn, magazijnen | ett lager, lager
driver | n | driver | سواق | der Fahrer, Fahrer | de chauffeur, chauffeurs | en chaufför, chaufförer
engineer | n | engineer | مهندس | der Ingenieur, Ingenieure | de ingenieur, ingenieurs | en ingenjör, ingenjörer
accountant | n | accountant | محاسب | der Buchhalter, Buchhalter | de accountant, accountants | en revisor, revisorer
chef | n | chef | شيف | der Koch, Köche | de kok, koks | en kock, kockar
mechanic | n | mechanic | ميكانيكي | der Mechaniker, Mechaniker | de monteur, monteurs | en mekaniker, mekaniker
farmer | n | farmer | فلاح | der Bauer, Bauern | de boer, boeren | en bonde, bönder
raise | n | pay rise | زيادة | die Gehaltserhöhung, Gehaltserhöhungen | de loonsverhoging, loonsverhogingen | en löneförhöjning, löneförhöjningar
skills | n | skills | مهارات | die Fähigkeiten | de vaardigheden | färdigheter, färdigheter
certificate | n | certificate | شهادة معتمدة | das Zertifikat, Zertifikate | het certificaat, certificaten | ett certifikat, certifikat
internship | n | internship | تدريب عملي | das Praktikum, Praktika | de stage, stages | en praktik, praktiker
volunteer | v | to volunteer | يتطوع | sich ehrenamtlich engagieren | vrijwilligerswerk doen | volontärarbeta
teamwork | n | teamwork | عمل جماعي | die Teamarbeit | het teamwork | teamwork, teamwork
pressure | n | pressure | ضغط | der Druck | de druk | press, press
stress | n | stress | توتر | der Stress | de stress | stress, stress
remote_work | n | remote work | شغل من البيت | die Heimarbeit | het thuiswerken | distansarbete, distansarbete
commute | v | to commute | يروح وييجي للشغل | pendeln | pendelen | pendla
lunch_break | n | lunch break | بريك الغدا | die Mittagspause, Mittagspausen | de lunchpauze, lunchpauzes | en lunchrast, lunchraster
sick_leave | n | sick leave | أجازة مرضية | die Krankmeldung, Krankmeldungen | het ziekmelden | en sjukskrivning, sjukskrivningar
holiday_days | n | holidays, annual leave | أيام الأجازة | der Urlaub | de vakantiedagen | semesterdagar, semesterdagar
""",
        "sentences": """
I like my job because it is interesting. | بحب شغلي عشان ممتع. | Ich mag meine Arbeit, weil sie interessant ist. | Ik vind mijn werk leuk, omdat het interessant is. | Jag gillar mitt jobb eftersom det är intressant.
I think that the meeting is at ten. | أعتقد إن الاجتماع الساعة عشرة. | Ich glaube, dass die Besprechung um zehn ist. | Ik denk dat de vergadering om tien uur is. | Jag tror att mötet är klockan tio.
I would like to earn more. | نفسي أكسب أكتر. | Ich würde gern mehr verdienen. | Ik zou graag meer verdienen. | Jag skulle vilja tjäna mer.
Today I am very busy. | النهاردة أنا مشغول جدًا. | Heute bin ich sehr beschäftigt. | Vandaag heb ik het heel druk. | I dag är jag mycket upptagen.
My employer gave me a permanent contract after the probation period. | صاحب العمل أداني عقد دائم بعد فترة التجربة. | Mein Arbeitgeber hat mir nach der Probezeit einen unbefristeten Vertrag gegeben. | Mijn werkgever gaf me na de proeftijd een vast contract. | Min arbetsgivare gav mig ett fast kontrakt efter provanställningen.
I applied for a job in another department and got an interview. | قدمت على شغل في قسم تاني وجالي مقابلة. | Ich habe mich in einer anderen Abteilung beworben und hatte ein Vorstellungsgespräch. | Ik heb op een baan in een andere afdeling gesolliciteerd en had een sollicitatiegesprek. | Jag sökte jobb på en annan avdelning och fick en intervju.
The salary is good, but the overtime is not paid. | الراتب حلو، بس العمل الإضافي مش مدفوع. | Das Gehalt ist gut, aber die Überstunden werden nicht bezahlt. | Het salaris is goed, maar de overuren worden niet betaald. | Lönen är bra men övertiden betalas inte.
She works part-time because she has two children. | بتشتغل دوام جزئي عشان عندها طفلين. | Sie arbeitet in Teilzeit, weil sie zwei Kinder hat. | Ze werkt in deeltijd omdat ze twee kinderen heeft. | Hon arbetar deltid eftersom hon har två barn.
The manager called a meeting because the deadline is on Friday. | المدير عمل اجتماع عشان آخر موعد يوم الجمعة. | Der Manager hat eine Besprechung einberufen, weil die Frist am Freitag ist. | De manager riep een vergadering bijeen omdat de deadline vrijdag is. | Chefen kallade till möte eftersom deadlinen är på fredag.
Our team finished the project and wrote the report. | فريقنا خلّص المشروع وكتب التقرير. | Unser Team hat das Projekt beendet und den Bericht geschrieben. | Ons team heeft het project afgerond en het verslag geschreven. | Vårt team avslutade projektet och skrev rapporten.
I have to photocopy these documents; the printer is broken. | لازم أصوّر الورق ده؛ الطابعة خربانة. | Ich muss diese Dokumente kopieren; der Drucker ist kaputt. | Ik moet deze documenten kopiëren; de printer is kapot. | Jag måste kopiera de här dokumenten, skrivaren är trasig.
He works in a factory, she works in a warehouse as a driver. | هو بيشتغل في مصنع، وهي بتشتغل في مخزن بضائع كسواقة. | Er arbeitet in einer Fabrik, sie arbeitet in einem Lager als Fahrerin. | Hij werkt in een fabriek, zij werkt in een magazijn als chauffeur. | Han arbetar på en fabrik, hon arbetar på ett lager som chaufför.
My sister is a nurse, my brother is an engineer and my uncle is a lawyer. | أختي ممرضة، وأخويا مهندس، وعمي محامي. | Meine Schwester ist Krankenschwester, mein Bruder ist Ingenieur und mein Onkel ist Anwalt. | Mijn zus is verpleegkundige, mijn broer is ingenieur en mijn oom is advocaat. | Min syster är sjuksköterska, min bror är ingenjör och min farbror är advokat.
The chef and the mechanic work in the same street as the accountant. | الشيف والميكانيكي بيشتغلوا في نفس الشارع بتاع المحاسب. | Der Koch und der Mechaniker arbeiten in derselben Straße wie der Buchhalter. | De kok en de monteur werken in dezelfde straat als de accountant. | Kocken och mekanikern arbetar på samma gata som revisorn.
I asked for a pay rise, but I got a promotion instead. | طلبت زيادة، بس جالي ترقية بدالها. | Ich habe um eine Gehaltserhöhung gebeten, aber ich habe eine Beförderung bekommen. | Ik vroeg om een loonsverhoging, maar ik kreeg een promotie. | Jag bad om löneförhöjning men fick en befordran i stället.
For this career you need experience, skills and a certificate. | للمسار المهني ده محتاج خبرة ومهارات وشهادة. | Für diese Karriere brauchst du Erfahrung, Fähigkeiten und ein Zertifikat. | Voor deze carrière heb je ervaring, vaardigheden en een certificaat nodig. | För den här karriären behöver du erfarenhet, färdigheter och ett certifikat.
I did an internship and a course, and now I do volunteer work. | عملت تدريب عملي وكورس، ودلوقتي بتطوع. | Ich habe ein Praktikum und einen Kurs gemacht, und jetzt mache ich ehrenamtliche Arbeit. | Ik heb stage gelopen en een cursus gedaan, en nu doe ik vrijwilligerswerk. | Jag gjorde praktik och en kurs, och nu volontärarbetar jag.
Teamwork means responsibility, and there is a lot of pressure and stress. | العمل الجماعي معناه مسؤولية، وفيه ضغط وتوتر كتير. | Teamarbeit bedeutet Verantwortung, und es gibt viel Druck und Stress. | Teamwork betekent verantwoordelijkheid, en er is veel druk en stress. | Teamwork innebär ansvar och det finns mycket press och stress.
I do remote work twice a week, so I do not commute every day. | بشتغل من البيت مرتين في الأسبوع، فمش بروح وييجي كل يوم. | Ich arbeite zweimal pro Woche von zu Hause, deshalb pendle ich nicht jeden Tag. | Ik werk twee keer per week thuis, dus ik pendel niet elke dag. | Jag distansarbetar två gånger i veckan, så jag pendlar inte varje dag.
During the lunch break we talk about holiday days and sick leave. | في بريك الغدا بنتكلم عن أيام الأجازة والأجازة المرضية. | In der Mittagspause sprechen wir über Urlaub und Krankmeldungen. | Tijdens de lunchpauze praten we over vakantiedagen en ziekmelden. | Under lunchrasten pratar vi om semesterdagar och sjukskrivningar.
The staff voted for the union, and two people resigned. | الموظفين صوّتوا للنقابة، واتنين استقالوا. | Die Belegschaft hat für die Gewerkschaft gestimmt, und zwei Leute haben gekündigt. | Het personeel stemde voor de vakbond en twee mensen namen ontslag. | Personalen röstade för fackförbundet och två personer sade upp sig.
Unemployment is high, so the boss does not hire new staff. | البطالة عالية، فالمدير مش بيوظّف ناس جديدة. | Die Arbeitslosigkeit ist hoch, deshalb stellt der Chef kein neues Personal ein. | De werkloosheid is hoog, dus de baas neemt geen nieuw personeel aan. | Arbetslösheten är hög, så chefen anställer ingen ny personal.
""",
        "grammar": {
            "de": G(("weil, dass and Konjunktiv II (würde, hätte, wäre)", "weil وdass والـ Konjunktiv II"),
                    ("weil (because) and dass (that) start a subordinate clause: the verb goes to the end. Ich mag meine Arbeit, weil sie interessant ist. Ich glaube, dass die Besprechung um zehn ist.\n\nPolite wishes: würde + infinitive (Ich würde gern mehr verdienen), hätte (Ich hätte gern einen Kaffee), wäre (Das wäre toll).",
                     "weil (عشان) وdass (إن) بيبدأوا جملة فرعية: الفعل بيروح للآخر. Ich mag meine Arbeit, weil sie interessant ist. Ich glaube, dass die Besprechung um zehn ist.\n\nالأمنيات المؤدبة: würde + مصدر (Ich würde gern mehr verdienen)، hätte (Ich hätte gern einen Kaffee)، wäre (Das wäre toll)."),
                    [("Ich bleibe zu Hause, weil ich krank ___.", "bin", "sein"), ("Ich glaube, ___ er kommt.", "dass", "dass"),
                     ("Ich ___ gern mehr verdienen.", "würde", "werden"), ("Ich ___ gern einen Kaffee.", "hätte", "haben")]),
            "nl": G(("omdat, dat and zou graag", "omdat وdat وzou graag"),
                    ("omdat (because) and dat (that) send the verb to the end, like German: ..., omdat het interessant is. Ik denk dat de vergadering om tien uur is.\n\nBut want (also because) keeps normal word order: ..., want het is interessant.\n\nPolite wish: zou + graag + infinitive: Ik zou graag meer verdienen. Busy: Ik heb het druk.",
                     "omdat (عشان) وdat (إن) بيبعتوا الفعل للآخر زي الألماني: ..., omdat het interessant is. Ik denk dat de vergadering om tien uur is.\n\nبس want (برضه عشان) بتسيب ترتيب الكلام عادي: ..., want het is interessant.\n\nالأمنية المؤدبة: zou + graag + مصدر: Ik zou graag meer verdienen. ومشغول: Ik heb het druk."),
                    [("..., omdat het interessant ___.", "is", "zijn"), ("Ik denk ___ hij komt.", "dat", "dat"),
                     ("Ik ___ graag meer verdienen.", "zou", "zullen"), ("..., want het ___ interessant.", "is", "zijn")]),
            "sv": {"title": ("att, eftersom and skulle vilja", "att وeftersom وskulle vilja"),
 "text": ("att (that) and eftersom (because) start a subordinate clause. The word order stays subject + verb, but inte and other short adverbs come BEFORE the verb: Jag tror att mötet inte är i dag. Jag gillar jobbet eftersom det är intressant.\n\nPolite wishes: skulle vilja + infinitive: Jag skulle vilja tjäna mer. Jag skulle vilja ha en kaffe.",
          "att (إن) وeftersom (عشان) بيبدأوا جملة تابعة. الترتيب بيفضل فاعل + فعل، بس inte والظروف القصيرة بتيجي قبل الفعل: Jag tror att mötet inte är i dag (أظن إن الاجتماع مش النهارده). Jag gillar jobbet eftersom det är intressant.\n\nالطلب المؤدب: skulle vilja + مصدر: Jag skulle vilja tjäna mer (كان نفسي أكسب أكتر). Jag skulle vilja ha en kaffe."),
 "exercises": [("Jag tror ___ mötet är klockan tio. (that)", "att", "att"), ("Jag gillar jobbet ___ det är intressant. (because)", "eftersom", "eftersom"),
               ("Jag ___ vilja tjäna mer.", "skulle", "skulle"), ("Han säger att han ___ kommer. (not)", "inte", "inte")]},
        },
    },
    {
        "key": "u06",
        "write_en": "how you use your phone and the internet",
        "write_ar": "بتستخدم الموبايل والإنترنت إزاي",
        "words": """
phone | n | mobile phone | موبايل | das Handy, Handys | de mobiel, mobielen | en mobil, mobiler
internet | n | internet | إنترنت | das Internet | het internet | internet
message | n | message | رسالة | die Nachricht, Nachrichten | het bericht, berichten | ett meddelande, meddelanden
send | v | to send | يبعت | schicken | sturen | skicka
download | v | to download | ينزّل، يحمّل | herunterladen | downloaden | ladda ner
screen | n | screen | شاشة | der Bildschirm, Bildschirme | het scherm, schermen | en skärm, skärmar
password | n | password | باسورد | das Passwort, Passwörter | het wachtwoord, wachtwoorden | ett lösenord, lösenord
newspaper | n | newspaper | جرنال | die Zeitung, Zeitungen | de krant, kranten | en tidning, tidningar
fast | adj | fast | سريع | schnell | snel | snabb
better | adj | better | أحسن | besser | beter | bättre
if_cond | conj | if, whenever | لو، لما | wenn | als | om
than | conj | than | من (للمقارنة) | als | dan | än
smartphone | n | smartphone | موبايل | das Smartphone, Smartphones | de smartphone, smartphones | en smartphone, smartphonar
laptop | n | laptop | لابتوب | der Laptop, Laptops | de laptop, laptops | en laptop, laptopar
tablet | n | tablet | تابلت | das Tablet, Tablets | de tablet, tablets | en surfplatta, surfplattor
screen | n | screen | شاشة | der Bildschirm, Bildschirme | het scherm, schermen | en skärm, skärmar
keyboard | n | keyboard | كيبورد | die Tastatur, Tastaturen | het toetsenbord, toetsenborden | ett tangentbord, tangentbord
charger | n | charger | شاحن | das Ladegerät, Ladegeräte | de oplader, opladers | en laddare, laddare
battery | n | battery | بطارية | der Akku, Akkus | de batterij, batterijen | ett batteri, batterier
wifi | n | wifi | واي فاي | das WLAN | de wifi | wifi, wifi
password | n | password | باسورد | das Passwort, Passwörter | het wachtwoord, wachtwoorden | ett lösenord, lösenord
app | n | app | تطبيق | die App, Apps | de app, apps | en app, appar
download | v | to download | ينزّل | herunterladen | downloaden | ladda ner
upload | v | to upload | يرفع | hochladen | uploaden | ladda upp
install | v | to install | يثبّت | installieren | installeren | installera
update | v | to update | يحدّث | aktualisieren | bijwerken | uppdatera
save | v | to save (a file) | يحفظ | speichern | opslaan | spara
delete | v | to delete | يمسح | löschen | verwijderen | radera
file | n | file | ملف | die Datei, Dateien | het bestand, bestanden | en fil, filer
folder | n | folder | فولدر | der Ordner, Ordner | de map, mappen | en mapp, mappar
cloud | n | cloud storage | تخزين سحابي | die Cloud | de cloud | molnet, molnet
backup | n | backup | نسخة احتياطية | die Sicherung, Sicherungen | de back-up, back-ups | en säkerhetskopia, säkerhetskopior
virus | n | virus | فيروس | der Virus, Viren | het virus, virussen | ett virus, virus
spam | n | spam | سبام | der Spam | de spam | skräppost, skräppost
notification | n | notification | إشعار | die Benachrichtigung, Benachrichtigungen | de melding, meldingen | en avisering, aviseringar
email_address | n | email address | إيميل | die E-Mail-Adresse, E-Mail-Adressen | het e-mailadres, e-mailadressen | en e-postadress, e-postadresser
social_media | n | social media | سوشيال ميديا | die sozialen Medien | de sociale media | sociala medier
post_n | n | post | بوست | der Beitrag, Beiträge | de post, posts | ett inlägg, inlägg
comment | n | comment | كومنت | der Kommentar, Kommentare | de reactie, reacties | en kommentar, kommentarer
like_v | v | to like (online) | يعمل لايك | liken | liken | gilla
follower | n | follower | متابع | der Follower, Follower | de volger, volgers | en följare, följare
influencer | n | influencer | مؤثر | der Influencer, Influencer | de influencer, influencers | en influerare, influerare
stream | v | to stream | يشغّل أونلاين | streamen | streamen | streama
series | n | series | مسلسل | die Serie, Serien | de serie, series | en serie, serier
episode | n | episode | حلقة | die Folge, Folgen | de aflevering, afleveringen | ett avsnitt, avsnitt
documentary | n | documentary | فيلم وثائقي | die Dokumentation, Dokumentationen | de documentaire, documentaires | en dokumentär, dokumentärer
newspaper | n | newspaper | جريدة | die Zeitung, Zeitungen | de krant, kranten | en tidning, tidningar
magazine | n | magazine | مجلة | die Zeitschrift, Zeitschriften | het tijdschrift, tijdschriften | en tidskrift, tidskrifter
advertisement | n | advertisement | إعلان | die Werbung, Werbungen | de advertentie, advertenties | en annons, annonser
subscription | n | subscription | اشتراك | das Abo, Abos | het abonnement, abonnementen | en prenumeration, prenumerationer
channel | n | channel | قناة | der Kanal, Kanäle | het kanaal, kanalen | en kanal, kanaler
podcast | n | podcast | بودكاست | der Podcast, Podcasts | de podcast, podcasts | en podd, poddar
headphones | n | headphones | هيدفون | die Kopfhörer | de koptelefoon, koptelefoons | hörlurar, hörlurar
speaker | n | speaker | سماعة | der Lautsprecher, Lautsprecher | de luidspreker, luidsprekers | en högtalare, högtalare
camera | n | camera | كاميرا | die Kamera, Kameras | de camera, camera's | en kamera, kameror
console | n | games console | جهاز ألعاب | die Konsole, Konsolen | de console, consoles | en konsol, konsoler
privacy | n | privacy | خصوصية | der Datenschutz | de privacy | integritet, integritet
settings | n | settings | إعدادات | die Einstellungen | de instellingen | inställningar, inställningar
log_in | v | to log in | يدخل على الحساب | sich anmelden | inloggen | logga in
log_out | v | to log out | يطلع من الحساب | sich abmelden | uitloggen | logga ut
search_v | v | to search | يدوّر | suchen | zoeken | söka
screen_time | n | screen time | وقت الشاشة | die Bildschirmzeit | de schermtijd | skärmtid, skärmtid
smart_home | n | smart home | بيت ذكي | das Smart Home | het slimme huis | smarta hem, smarta hem
cable | n | cable | كابل | das Kabel, Kabel | de kabel, kabels | en kabel, kablar
plug | n | plug | فيشة | der Stecker, Stecker | de stekker, stekkers | en kontakt, kontakter
""",
        "sentences": """
My new phone is faster than the old one. | موبايلي الجديد أسرع من القديم. | Mein neues Handy ist schneller als das alte. | Mijn nieuwe mobiel is sneller dan de oude. | Min nya mobil är snabbare än den gamla.
If I have time, I'll send you a message. | لو عندي وقت هبعتلك رسالة. | Wenn ich Zeit habe, schicke ich dir eine Nachricht. | Als ik tijd heb, stuur ik je een bericht. | Om jag har tid skickar jag ett meddelande till dig.
I read the newspaper on the internet. | بقرا الجرنال على النت. | Ich lese die Zeitung im Internet. | Ik lees de krant op internet. | Jag läser tidningen på internet.
This is the best computer. | ده أحسن كمبيوتر. | Das ist der beste Computer. | Dit is de beste computer. | Det här är den bästa datorn.
My smartphone, my laptop and my tablet are all on the same account. | الموبايل واللابتوب والتابلت كلهم على نفس الحساب. | Mein Smartphone, mein Laptop und mein Tablet sind alle im selben Konto. | Mijn smartphone, mijn laptop en mijn tablet zitten allemaal op hetzelfde account. | Min smartphone, min laptop och min surfplatta är alla på samma konto.
The battery is empty, where is the charger and the cable? | البطارية فاضية، فين الشاحن والكابل؟ | Der Akku ist leer, wo sind das Ladegerät und das Kabel? | De batterij is leeg, waar zijn de oplader en de kabel? | Batteriet är tomt, var är laddaren och kabeln?
I forgot my password, so I cannot log in to the app. | نسيت الباسورد، فمش قادر أدخل على التطبيق. | Ich habe mein Passwort vergessen, deshalb kann ich mich nicht in der App anmelden. | Ik ben mijn wachtwoord vergeten, dus ik kan niet inloggen in de app. | Jag har glömt mitt lösenord, så jag kan inte logga in i appen.
Download the file, save it in a folder and make a backup in the cloud. | نزّل الملف، احفظه في فولدر، واعمل نسخة احتياطية في السحابة. | Lade die Datei herunter, speichere sie in einem Ordner und mache eine Sicherung in der Cloud. | Download het bestand, sla het op in een map en maak een back-up in de cloud. | Ladda ner filen, spara den i en mapp och gör en säkerhetskopia i molnet.
Do not open that email; it has a virus and a lot of spam. | متفتحش الإيميل ده؛ فيه فيروس وسبام كتير. | Öffne diese E-Mail nicht; sie hat einen Virus und viel Spam. | Open die e-mail niet; er zit een virus en veel spam in. | Öppna inte det mejlet, det har ett virus och mycket skräppost.
Turn off the notifications and check the settings of your email address. | اقفل الإشعارات وكشف على إعدادات الإيميل بتاعك. | Schalte die Benachrichtigungen aus und prüfe die Einstellungen deiner E-Mail-Adresse. | Zet de meldingen uit en controleer de instellingen van je e-mailadres. | Stäng av aviseringarna och kontrollera inställningarna för din e-postadress.
On social media she posts a photo every day and reads every comment. | على السوشيال ميديا بتنزل صورة كل يوم وتقرا كل كومنت. | In den sozialen Medien postet sie jeden Tag ein Foto und liest jeden Kommentar. | Op sociale media plaatst ze elke dag een foto en leest ze elke reactie. | På sociala medier lägger hon upp ett foto varje dag och läser varje kommentar.
I like her post; she has a lot of followers and she is an influencer. | عملت لايك للبوست بتاعها؛ عندها متابعين كتير وهي مؤثرة. | Ich like ihren Beitrag; sie hat viele Follower und ist Influencerin. | Ik like haar post; ze heeft veel volgers en ze is influencer. | Jag gillar hennes inlägg, hon har många följare och hon är influerare.
We stream a series every evening, one episode at a time. | بنشغّل مسلسل كل ليلة، حلقة كل مرة. | Wir streamen jeden Abend eine Serie, Folge für Folge. | We streamen elke avond een serie, aflevering voor aflevering. | Vi streamar en serie varje kväll, ett avsnitt i taget.
The documentary is on channel two after the news. | الفيلم الوثائقي على القناة التانية بعد الأخبار. | Die Dokumentation läuft auf Kanal zwei nach den Nachrichten. | De documentaire is op kanaal twee na het nieuws. | Dokumentären är på kanal två efter nyheterna.
The journalist wrote an article with a strong headline in the newspaper. | الصحفي كتب مقال بعنوان قوي في الجريدة. | Der Journalist hat einen Artikel mit einer starken Schlagzeile in der Zeitung geschrieben. | De journalist schreef een artikel met een sterke kop in de krant. | Journalisten skrev en artikel med en stark rubrik i tidningen.
I read a magazine on my tablet, and I listen to a podcast with headphones. | بقرا مجلة على التابلت، وبسمع بودكاست بالهيدفون. | Ich lese eine Zeitschrift auf dem Tablet und höre einen Podcast mit Kopfhörern. | Ik lees een tijdschrift op mijn tablet en ik luister naar een podcast met een koptelefoon. | Jag läser en tidskrift på surfplattan och lyssnar på en podd med hörlurar.
The advertisement offers a cheap subscription for the speaker and the camera. | الإعلان بيعرض اشتراك رخيص للسماعة والكاميرا. | Die Werbung bietet ein günstiges Abo für den Lautsprecher und die Kamera. | De advertentie biedt een goedkoop abonnement voor de luidspreker en de camera. | Annonsen erbjuder en billig prenumeration för högtalaren och kameran.
My screen time is too high because I play on the console every night. | وقت الشاشة عندي عالي أوي عشان بلعب على جهاز الألعاب كل ليلة. | Meine Bildschirmzeit ist zu hoch, weil ich jeden Abend an der Konsole spiele. | Mijn schermtijd is te hoog omdat ik elke avond op de console speel. | Min skärmtid är för hög eftersom jag spelar på konsolen varje kväll.
Privacy matters: use a long password and log out on shared screens. | الخصوصية مهمة: استخدم باسورد طويل واطلع من الحساب على الشاشات المشتركة. | Datenschutz ist wichtig: Benutze ein langes Passwort und melde dich an geteilten Bildschirmen ab. | Privacy is belangrijk: gebruik een lang wachtwoord en log uit op gedeelde schermen. | Integritet är viktigt: använd ett långt lösenord och logga ut på delade skärmar.
I search for the file, plug in the keyboard and update the smart home app. | بدوّر على الملف، بوصل الكيبورد، وبحدّث تطبيق البيت الذكي. | Ich suche die Datei, stecke die Tastatur ein und aktualisiere die Smart-Home-App. | Ik zoek het bestand, sluit het toetsenbord aan en werk de slimme-huis-app bij. | Jag söker filen, kopplar in tangentbordet och uppdaterar appen för smarta hem.
""",
        "grammar": {
            "de": G(("Comparative, superlative and wenn", "المقارنة والتفضيل وwenn"),
                    ("Comparative: adjective + -er + als: schneller als. Superlative: am + -sten (am schnellsten) or der/die/das + -ste (der schnellste). Short words often add an umlaut: alt → älter, groß → größer. Irregular: gut → besser → am besten, viel → mehr → am meisten.\n\nwenn (if, whenever) sends the verb to the end; the main clause then starts with its verb: Wenn ich Zeit habe, schicke ich dir eine Nachricht.",
                     "المقارنة: الصفة + ‎-er + als: schneller als. والتفضيل: am + ‎-sten (am schnellsten) أو der/die/das + ‎-ste (der schnellste). الكلمات القصيرة غالبًا بتاخد أوملاوت: alt ← älter، groß ← größer. والشاذ: gut ← besser ← am besten، viel ← mehr ← am meisten.\n\nwenn (لو/لما) بتبعت الفعل للآخر، والجملة الأساسية تبدأ بفعلها: Wenn ich Zeit habe, schicke ich dir eine Nachricht."),
                    [("Mein Handy ist ___ als das alte. (schnell)", "schneller", "schnell"), ("Das ist der ___ Computer. (gut)", "beste", "gut"),
                     ("Wenn ich Zeit ___, schreibe ich dir.", "habe", "haben"), ("Er ist ___ als ich. (alt)", "älter", "alt")]),
            "nl": G(("Comparative with dan, and als (if)", "المقارنة بـ dan، وals (لو)"),
                    ("Comparative: adjective + -er + dan: sneller dan. Superlative: -st: het snelst, de snelste. After r add -der: duur → duurder. Irregular: goed → beter → best, veel → meer → meest.\n\nCareful: German als (than) = Dutch dan; Dutch als = if/when: Als ik tijd heb, stuur ik je een bericht. The main clause after it starts with the verb.",
                     "المقارنة: الصفة + ‎-er + dan: sneller dan. والتفضيل: ‎-st: het snelst، de snelste. بعد r زوّد ‎-der: duur ← duurder. والشاذ: goed ← beter ← best، veel ← meer ← meest.\n\nخلي بالك: als الألمانية (من، للمقارنة) = dan بالهولندي؛ وals الهولندية = لو/لما: Als ik tijd heb, stuur ik je een bericht. والجملة الأساسية بعدها تبدأ بالفعل."),
                    [("Mijn mobiel is sneller ___ de oude.", "dan", "dan"), ("Dit is de ___ computer. (goed)", "beste", "goed"),
                     ("___ ik tijd heb, stuur ik je een bericht.", "Als", "als"), ("Hij is ___ dan ik. (oud)", "ouder", "oud")]),
            "sv": {"title": ("Comparative, superlative and om", "المقارنة والتفضيل وom"),
 "text": ("Comparative: adjective + -are: snabb → snabbare. Superlative: + -ast: snabbast. Irregular: bra → bättre → bäst, stor → större → störst, gammal → äldre → äldst.\n\nthan = än: Min nya mobil är snabbare än den gamla.\n\nom = if: Om jag har tid skickar jag ett meddelande. The main clause after the om-clause starts with the verb.",
          "المقارنة: صفة + ‎-are: snabb ← snabbare (أسرع). التفضيل: + ‎-ast: snabbast (الأسرع). الشاذ: bra ← bättre ← bäst، stor ← större ← störst، gammal ← äldre ← äldst.\n\n«من» في المقارنة = än: Min nya mobil är snabbare än den gamla.\n\nom = لو: Om jag har tid skickar jag ett meddelande. والجملة الرئيسية بعد جملة om بتبدأ بالفعل."),
 "exercises": [("Mobilen är ___ än den gamla. (snabb)", "snabbare", "snabb"), ("Det här är den ___ datorn. (bra)", "bästa", "bra"),
               ("___ jag har tid skickar jag ett meddelande. (if)", "Om", "om"), ("Min mobil är bättre ___ din.", "än", "än")],
 "table": [["", "comparative", "superlative"], ["snabb", "snabbare", "snabbast"], ["bra", "bättre", "bäst"], ["stor", "större", "störst"], ["gammal", "äldre", "äldst"]]},
        },
    },
    {
        "key": "u07",
        "write_en": "what you do to stay healthy",
        "write_ar": "بتعمل إيه عشان تفضل صحتك كويسة",
        "words": """
sport | n | sport | رياضة | der Sport | de sport | en sport, sporter
run | v | to run | يجري | laufen | lopen | springa
gym | n | gym | جيم | das Fitnessstudio, Fitnessstudios | de sportschool, sportscholen | ett gym, gym
tired | adj | tired | تعبان | müde | moe | trött
feel | v | to feel | يحس | sich fühlen | zich voelen | må
rest | v | to rest | يرتاح | sich ausruhen | uitrusten | vila
wash | v | to wash | يغسل | waschen | wassen | tvätta
teeth | n | tooth | سنة (ضرس) | der Zahn, Zähne | de tand, tanden | en tand, tänder
diet | n | diet (food habits) | نظام أكل | die Ernährung | de voeding | en kost
weight | n | weight | وزن | das Gewicht | het gewicht | en vikt
stress | n | stress | ضغط، توتر | der Stress | de stress | stress
enough | adv | enough | كفاية | genug | genoeg | tillräckligt
health | n | health | صحة | die Gesundheit | de gezondheid | hälsa, hälsa
healthy | adj | healthy | صحي | gesund | gezond | hälsosam
illness | n | illness | مرض | die Krankheit, Krankheiten | de ziekte, ziektes | en sjukdom, sjukdomar
symptom | n | symptom | عَرَض | das Symptom, Symptome | het symptoom, symptomen | ett symptom, symptom
pain | n | pain | وجع | der Schmerz, Schmerzen | de pijn | en värk, värkar
headache | n | headache | صداع | die Kopfschmerzen | de hoofdpijn | huvudvärk, huvudvärk
toothache | n | toothache | وجع سنان | die Zahnschmerzen | de tandpijn | tandvärk, tandvärk
stomach_ache | n | stomach ache | وجع بطن | die Bauchschmerzen | de buikpijn | magont, magont
sore_throat | n | sore throat | التهاب زور | die Halsschmerzen | de keelpijn | halsont, halsont
fever | n | fever | سخونية | das Fieber | de koorts | feber, feber
cough | n | cough | كحة | der Husten | de hoest | hosta, hosta
cold_n | n | cold | برد | die Erkältung, Erkältungen | de verkoudheid, verkoudheden | en förkylning, förkylningar
flu | n | flu | أنفلونزا | die Grippe | de griep | influensa, influensa
sneeze | v | to sneeze | يعطس | niesen | niezen | nysa
medicine | n | medicine | دوا | das Medikament, Medikamente | het medicijn, medicijnen | en medicin, mediciner
pill | n | pill | حباية | die Tablette, Tabletten | de pil, pillen | en tablett, tabletter
clinic | n | clinic | عيادة | die Praxis, Praxen | de praktijk, praktijken | en vårdcentral, vårdcentraler
ambulance | n | ambulance | إسعاف | der Krankenwagen, Krankenwagen | de ambulance, ambulances | en ambulans, ambulanser
operation | n | operation | عملية | die Operation, Operationen | de operatie, operaties | en operation, operationer
injection | n | injection | حقنة | die Spritze, Spritzen | de injectie, injecties | en spruta, sprutor
blood_test | n | blood test | تحليل دم | die Blutuntersuchung, Blutuntersuchungen | het bloedonderzoek, bloedonderzoeken | ett blodprov, blodprov
x_ray | n | x-ray | أشعة | das Röntgenbild, Röntgenbilder | de röntgenfoto, röntgenfoto's | en röntgenbild, röntgenbilder
allergy | n | allergy | حساسية | die Allergie, Allergien | de allergie, allergieën | en allergi, allergier
diet | n | diet | نظام أكل | die Ernährung | het dieet, diëten | en diet, dieter
nutrition | n | nutrition | تغذية | die Nährstoffe | de voeding | näring, näring
calorie | n | calorie | كالوري | die Kalorie, Kalorien | de calorie, calorieën | en kalori, kalorier
vitamin | n | vitamin | فيتامين | das Vitamin, Vitamine | de vitamine, vitaminen | ett vitamin, vitaminer
protein | n | protein | بروتين | das Protein, Proteine | de proteïne, proteïnen | protein, proteiner
fat_n | n | fat | دهون | das Fett, Fette | het vet | fett, fetter
exercise | n | exercise | تمرين | die Bewegung | de beweging | motion, motioner
gym | n | gym | جيم | das Fitnessstudio, Fitnessstudios | de sportschool, sportscholen | ett gym, gym
trainer | n | trainer | مدرب | der Trainer, Trainer | de trainer, trainers | en tränare, tränare
muscle | n | muscle | عضلة | der Muskel, Muskeln | de spier, spieren | en muskel, muskler
stretch | v | to stretch | يمد | dehnen | strekken | stretcha
run_v | v | to run | يجري | laufen | rennen | springa
cycle_v | v | to cycle | يسوق عجلة | Rad fahren | fietsen | cykla
yoga | n | yoga | يوجا | das Yoga | de yoga | yoga, yoga
weight | n | weight | وزن | das Gewicht, Gewichte | het gewicht, gewichten | en vikt, vikter
lose_weight | v | to lose weight | يخس | abnehmen | afvallen | gå ner i vikt
gain_weight | v | to gain weight | يزيد وزنه | zunehmen | aankomen | gå upp i vikt
fit_adj | adj | fit | ليّق | fit | fit | i form
injury | n | injury | إصابة | die Verletzung, Verletzungen | de blessure, blessures | en skada, skador
bandage | n | bandage | رباط | der Verband, Verbände | het verband, verbanden | ett bandage, bandage
wound | n | wound | جرح | die Wunde, Wunden | de wond, wonder | ett sår, sår
recover | v | to recover | يتعافى | sich erholen | herstellen | återhämta sig
prevention | n | prevention | وقاية | die Vorbeugung | de preventie | förebyggande, förebyggande
mental_health | n | mental health | صحة نفسية | die psychische Gesundheit | de geestelijke gezondheid | psykisk hälsa, psykisk hälsa
quit_smoking | v | to quit smoking | يبطل سجاير | mit dem Rauchen aufhören | stoppen met roken | sluta röka
alcohol | n | alcohol | كحول | der Alkohol | de alcohol | alkohol, alkohol
sleep_well | v | to sleep well | ينام كويس | gut schlafen | goed slapen | sova gott
check_up | n | check-up | كشف دوري | die Vorsorgeuntersuchung, Vorsorgeuntersuchungen | de controle, controles | en hälsokontroll, hälsokontroller
""",
        "sentences": """
I run three times a week. | بجري تلات مرات في الأسبوع. | Ich laufe dreimal pro Woche. | Ik loop drie keer per week hard. | Jag springer tre gånger i veckan.
I feel tired today. | حاسس إني تعبان النهاردة. | Ich fühle mich heute müde. | Ik voel me vandaag moe. | Jag känner mig trött i dag.
You should sleep enough. | المفروض تنام كفاية. | Du solltest genug schlafen. | Je zou genoeg moeten slapen. | Du borde sova tillräckligt.
I brush my teeth every morning. | بغسل سناني كل يوم الصبح. | Ich putze mir jeden Morgen die Zähne. | Ik poets elke ochtend mijn tanden. | Jag borstar tänderna varje morgon.
Health is more important than weight, and a healthy diet is not a diet. | الصحة أهم من الوزن، والأكل الصحي مش رجيم. | Gesundheit ist wichtiger als das Gewicht, und gesunde Ernährung ist keine Diät. | Gezondheid is belangrijker dan gewicht, en gezonde voeding is geen dieet. | Hälsa är viktigare än vikt, och hälsosam kost är ingen diet.
I have a headache, a sore throat and a slight fever. | عندي صداع والتهاب زور وسخونية خفيفة. | Ich habe Kopfschmerzen, Halsschmerzen und leichtes Fieber. | Ik heb hoofdpijn, keelpijn en lichte koorts. | Jag har huvudvärk, halsont och lätt feber.
A cold comes with a cough and a sneeze, the flu is worse. | البرد بيجي معاه كحة وعطس، والأنفلونزا أوحش. | Eine Erkältung kommt mit Husten und Niesen, die Grippe ist schlimmer. | Een verkoudheid komt met hoesten en niezen, de griep is erger. | En förkylning kommer med hosta och nysningar, influensan är värre.
The doctor wrote a prescription, so I can get the medicine and the pills. | الدكتور كتب روشتة، فأقدر أجيب الدوا والحبايات. | Der Arzt hat ein Rezept geschrieben, also bekomme ich das Medikament und die Tabletten. | De arts schreef een recept, dus ik kan het medicijn en de pillen halen. | Läkaren skrev ett recept, så jag kan hämta medicinen och tabletterna.
Take the ambulance to the hospital; this is an emergency. | خد الإسعاف للمستشفى؛ دي حالة طوارئ. | Nimm den Krankenwagen ins Krankenhaus; das ist ein Notfall. | Neem de ambulance naar het ziekenhuis; dit is een noodgeval. | Ta ambulansen till sjukhuset, det här är ett nödläge.
She needs a blood test and an x-ray before the operation. | محتاجة تحليل دم وأشعة قبل العملية. | Sie braucht eine Blutuntersuchung und ein Röntgenbild vor der Operation. | Ze heeft een bloedonderzoek en een röntgenfoto nodig voor de operatie. | Hon behöver ett blodprov och en röntgenbild före operationen.
The injection helped, and the allergy is not serious. | الحقنة ساعدت، والحساسية مش خطيرة. | Die Spritze hat geholfen, und die Allergie ist nicht schlimm. | De injectie hielp, en de allergie is niet erg. | Sprutan hjälpte och allergin är inte allvarlig.
Nutrition means vitamins and protein, not only calories and fat. | التغذية معناها فيتامينات وبروتين، مش كالوري ودهون بس. | Ernährung heißt Vitamine und Protein, nicht nur Kalorien und Fett. | Voeding betekent vitaminen en proteïne, niet alleen calorieën en vet. | Näring betyder vitaminer och protein, inte bara kalorier och fett.
I go to the gym twice a week and my trainer says I should stretch more. | بروح الجيم مرتين في الأسبوع، والمدرب بيقولي لازم أمد أكتر. | Ich gehe zweimal pro Woche ins Fitnessstudio und mein Trainer sagt, ich soll mehr dehnen. | Ik ga twee keer per week naar de sportschool en mijn trainer zegt dat ik meer moet strekken. | Jag går till gymmet två gånger i veckan och min tränare säger att jag borde stretcha mer.
My muscles hurt because I ran and cycled for two hours. | عضلاتي بتوجعني عشان جريت وسقت عجلة ساعتين. | Meine Muskeln tun weh, weil ich zwei Stunden gelaufen und Rad gefahren bin. | Mijn spieren doen pijn omdat ik twee uur heb gerend en gefietst. | Mina muskler värker för att jag sprang och cyklade i två timmar.
Yoga helps me relax, and I sleep well after it. | اليوجا بتساعدني أسترخي، وبنام كويس بعدها. | Yoga hilft mir zu entspannen, und danach schlafe ich gut. | Yoga helpt me ontspannen en daarna slaap ik goed. | Yoga hjälper mig att koppla av och efteråt sover jag gott.
I want to lose weight, not gain weight; I want to be fit. | عايز أخس مش أزيد، وعايز أبقى ليّق. | Ich will abnehmen, nicht zunehmen; ich will fit sein. | Ik wil afvallen, niet aankomen; ik wil fit zijn. | Jag vill gå ner i vikt, inte upp, jag vill vara i form.
The injury is small: a wound with a bandage, and it will recover. | الإصابة صغيرة: جرح برباط، وهيتعافى. | Die Verletzung ist klein: eine Wunde mit einem Verband, und sie heilt. | De blessure is klein: een wond met een verband, en het herstelt. | Skadan är liten, ett sår med ett bandage, och det läker.
Prevention and mental health matter: relax, quit smoking, less alcohol, and a check-up once a year. | الوقاية والصحة النفسية مهمين: استرخي، بطّل سجاير، كحول أقل، وكشف مرة في السنة. | Vorbeugung und psychische Gesundheit sind wichtig: entspannen, mit dem Rauchen aufhören, weniger Alkohol und einmal im Jahr eine Vorsorgeuntersuchung. | Preventie en geestelijke gezondheid zijn belangrijk: ontspannen, stoppen met roken, minder alcohol en één keer per jaar een controle. | Förebyggande och psykisk hälsa är viktigt: koppla av, sluta röka, mindre alkohol och en hälsokontroll om året.
My stomach ache and toothache are gone, but I still have pain in my back. | وجع بطني ووجع سناني راحوا، بس لسه عندي وجع في ضهري. | Meine Bauchschmerzen und Zahnschmerzen sind weg, aber ich habe noch Schmerzen im Rücken. | Mijn buikpijn en tandpijn zijn weg, maar ik heb nog pijn in mijn rug. | Mitt magont och min tandvärk är borta men jag har fortfarande ont i ryggen.
""",
        "grammar": {
            "de": G(("Reflexive verbs with dative and sollte", "أفعال انعكاسية مع الداتيف وsollte"),
                    ("When a reflexive verb also has a direct object, the reflexive pronoun is dative: Ich wasche mich (acc.), but Ich wasche mir die Hände (dat.). Only ich and du change: mir, dir.\n\nGerman uses the article for body parts: Ich putze mir die Zähne (not meine Zähne).\n\nAdvice: sollte (Konjunktiv II of sollen): Du solltest genug schlafen.",
                     "لو الفعل الانعكاسي ليه مفعول تاني، ضمير الانعكاس بيبقى داتيف: Ich wasche mich (أكوزاتيف)، بس Ich wasche mir die Hände (داتيف). ich وdu بس اللي بيتغيروا: mir، dir.\n\nالألماني بيستخدم الأداة مع أعضاء الجسم: Ich putze mir die Zähne (مش meine Zähne).\n\nالنصيحة: sollte: Du solltest genug schlafen."),
                    [("Ich wasche ___ die Hände.", "mir", "ich"), ("Ich fühle ___ müde.", "mich", "ich"),
                     ("Du ___ genug schlafen.", "solltest", "sollen"), ("Ich putze mir ___ Zähne.", "die", "die")]),
            "nl": G(("Reflexive verbs and zou moeten", "الأفعال الانعكاسية وzou moeten"),
                    ("Ik voel me, jij voelt je, hij voelt zich, wij voelen ons. Dutch has no dative: Ik was mijn handen.\n\nDutch uses the possessive with body parts: Ik poets mijn tanden.\n\nAdvice: zou ... moeten: Je zou genoeg moeten slapen. Running for sport = hardlopen: Ik loop hard; lopen alone usually means walking.",
                     "Ik voel me, jij voelt je, hij voelt zich, wij voelen ons. الهولندي مفيهوش داتيف: Ik was mijn handen.\n\nالهولندي بيستخدم الملكية مع أعضاء الجسم: Ik poets mijn tanden.\n\nالنصيحة: zou ... moeten: Je zou genoeg moeten slapen. والجري كرياضة = hardlopen: Ik loop hard؛ وlopen لوحدها غالبًا يعني المشي."),
                    [("Ik voel ___ moe.", "me", "zich"), ("Ik poets ___ tanden.", "mijn", "mijn"),
                     ("Je ___ genoeg moeten slapen.", "zou", "zullen"), ("Hij voelt ___ goed.", "zich", "zich")]),
            "sv": {"title": ("Reflexive verbs and body parts", "الأفعال الانعكاسية وأعضاء الجسم"),
 "text": ("Reflexive verbs use sig for han, hon, de: känna sig (feel), tvätta sig: jag känner mig, du känner dig, hon känner sig, vi känner oss, ni känner er, de känner sig.\n\nWith body parts Swedish uses the definite form, not my: Jag borstar tänderna (I brush my teeth). Jag har ont i ryggen.\n\nAdvice: du borde + infinitive: Du borde sova tillräckligt.",
          "الأفعال الانعكاسية بتاخد sig مع han وhon وde: känna sig (يحس)، tvätta sig (يغسل نفسه): jag känner mig، du känner dig، hon känner sig، vi känner oss، ni känner er، de känner sig.\n\nمع أعضاء الجسم السويدي بيستخدم التعريف مش «بتاعي»: Jag borstar tänderna (بغسل سناني). Jag har ont i ryggen.\n\nالنصيحة: du borde + مصدر: Du borde sova tillräckligt (المفروض تنام كفاية)."),
 "exercises": [("Jag känner ___ trött i dag.", "mig", "sig"), ("Hon känner ___ trött.", "sig", "sig"),
               ("Jag borstar ___ varje morgon. (the teeth)", "tänderna", "en tand"), ("Du ___ sova tillräckligt. (should)", "borde", "borde")],
 "table": [["", "känna sig"], ["jag", "känner mig"], ["du", "känner dig"], ["han / hon", "känner sig"], ["vi", "känner oss"], ["ni", "känner er"], ["de", "känner sig"]]},
        },
    },
    {
        "key": "u08",
        "write_en": "your last holiday: where you stayed and what you saw",
        "write_ar": "آخر إجازة: نزلت فين وشفت إيه",
        "words": """
hotel | n | hotel | فندق | das Hotel, Hotels | het hotel, hotels | ett hotell, hotell
room_book | v | to book | يحجز | buchen | boeken | boka
beach | n | beach | شط | der Strand, Strände | het strand, stranden | en strand, stränder
sea | n | sea | بحر | das Meer, Meere | de zee, zeeën | ett hav, hav
mountain | n | mountain | جبل | der Berg, Berge | de berg, bergen | ett berg, berg
weather | n | weather | الجو | das Wetter | het weer | ett väder
sun | n | sun | شمس | die Sonne | de zon | en sol
rain | n | rain | مطر | der Regen | de regen | ett regn
passport | n | passport | باسبور | der Reisepass, Reisepässe | het paspoort, paspoorten | ett pass, pass
abroad | adv | abroad | برة البلد | im Ausland | in het buitenland | utomlands
sightseeing | n | sight, place of interest | معلم سياحي | die Sehenswürdigkeit, Sehenswürdigkeiten | de bezienswaardigheid, bezienswaardigheden | en sevärdhet, sevärdheter
booking | n | booking | حجز | die Buchung, Buchungen | de boeking, boekingen | en bokning, bokningar
confirmation | n | booking confirmation | تأكيد الحجز | die Buchungsbestätigung, Buchungsbestätigungen | de boekingsbevestiging, boekingsbevestigingen | en bokningsbekräftelse, bokningsbekräftelser
reserve_v | v | to reserve | يحجز مسبقًا | reservieren | reserveren | reservera
ticket_n | n | ticket | تذكرة | der Fahrschein, Fahrscheine | het kaartje, kaartjes | en biljett, biljetter
outbound | n | outward journey | رحلة الذهاب | die Hinfahrt, Hinfahrten | de heenreis, heenreizen | en ditresa, ditresor
station_hall | n | station hall | صالة المحطة | die Bahnhofshalle, Bahnhofshallen | de stationshal, stationshallen | en stationshall, stationshallar
takeoff | n | take-off | إقلاع | der Abflug, Abflüge | het vertrek, vertrekken | en avgång, avgångar
landing | n | landing | هبوط | die Landung, Landungen | de landing, landingen | en landning, landningar
waiting_time | n | waiting time | وقت الانتظار | die Wartezeit, Wartezeiten | de wachttijd, wachttijden | en väntetid, väntetider
rebooking | n | rebooking | تغيير الحجز | die Umbuchung, Umbuchungen | de omboeking, omboekingen | en ombokning, ombokningar
ticket_counter | n | ticket counter | شباك التذاكر | der Fahrkartenschalter, Fahrkartenschalter | het loket, loketten | en biljettlucka, biljettluckor
hand_luggage | n | hand luggage | شنطة اليد | das Handgepäck | de handbagage | handbagage, handbagage
travel_bag | n | travel bag | شنطة سفر كبيرة | die Reisetasche, Reisetaschen | de reistas, reistassen | en resväska, resväskor
backpack | n | backpack | شنطة ظهر | der Rucksack, Rucksäcke | de rugzak, rugzakken | en ryggsäck, ryggsäckar
passport | n | passport | جواز سفر | der Reisepass, Reisepässe | het paspoort, paspoorten | ett pass, pass
customs_check | n | customs check | تفتيش جمركي | die Zollkontrolle, Zollkontrollen | de douanecontrole, douanecontroles | en tullkontroll, tullkontroller
souvenir | n | souvenir | تذكار | das Souvenir, Souvenirs | het souvenir, souvenirs | en souvenir, souvenirer
travel_catalogue | n | travel catalogue | كتالوج رحلات | der Reisekatalog, Reisekataloge | de reisgids, reisgidsen | en resekatalog, resekataloger
directions | n | directions | وصف الطريق | die Wegbeschreibung, Wegbeschreibungen | de routebeschrijving, routebeschrijvingen | en vägbeskrivning, vägbeskrivningar
sightseeing | n | sightseeing | زيارة المعالم | die Besichtigung, Besichtigungen | het sightseeing | sightseeing, sightseeing
round_trip_n | n | round trip | جولة بالباص | die Rundfahrt, Rundfahrten | de rondrit, rondritten | en rundtur, rundturer
guide_person | n | (tour) guide | مرشد | der Reiseleiter, Reiseleiter | de gids, gidsen | en guide, guider
tourist | n | tourist | سائح | der Tourist, Touristen | de toerist, toeristen | en turist, turister
hostel | n | hostel | هوستل | die Jugendherberge, Jugendherbergen | de jeugdherberg, jeugdherbergen | ett vandrarhem, vandrarhem
campsite | n | campsite | مكان تخييم | der Campingplatz, Campingplätze | de camping, campings | en campingplats, campingplatser
tent | n | tent | خيمة | das Zelt, Zelte | de tent, tenten | ett tält, tält
coastal_town | n | coastal town | بلدة على البحر | der Küstenort, Küstenorte | de kustplaats, kustplaatsen | en kuststad, kuststäder
promenade | n | promenade | كورنيش | die Strandpromenade, Strandpromenaden | de boulevard, boulevards | en strandpromenad, strandpromenader
mountain_railway | n | mountain railway | قطار جبلي | die Bergbahn, Bergbahnen | de bergspoorlijn, bergspoorlijnen | en bergbana, bergbanor
mountain_lake | n | mountain lake | بحيرة جبلية | der Bergsee, Bergseen | het bergmeer, bergmeren | en bergssjö, bergssjöar
holiday_island | n | holiday island | جزيرة سياحية | die Ferieninsel, Ferieninseln | het vakantie-eiland, vakantie-eilanden | en semesterö, semesteröar
trip_abroad | n | trip abroad | رحلة للخارج | die Auslandsreise, Auslandsreisen | de buitenlandse reis, buitenlandse reizen | en utlandsresa, utlandsresor
destination | n | destination | الوجهة | das Reiseziel, Reiseziele | de bestemming, bestemmingen | en destination, destinationer
route | n | route | الطريق | die Strecke, Strecken | de route, routes | en rutt, rutter
ferry | n | ferry | معدية | die Fähre, Fähren | de veerboot, veerboten | en färja, färjor
cruise | n | cruise | رحلة بحرية | die Kreuzfahrt, Kreuzfahrten | de cruise, cruises | en kryssning, kryssningar
row_of_seats | n | row of seats | صف كراسي | die Sitzreihe, Sitzreihen | de stoelrij, stoelrijen | en sätesrad, sätesrader
check_in | v | to check in | يعمل شيك إن | einchecken | inchecken | checka in
security_check | n | security check | إجراءات أمنية | die Sicherheitskontrolle, Sicherheitskontrollen | de veiligheidscontrole, veiligheidscontroles | en säkerhetskontroll, säkerhetskontroller
gate | n | gate | بوابة | das Gate, Gates | de gate, gates | en gate, gater
aisle_seat | n | aisle seat | كرسي على الممر | der Gangplatz, Gangplätze | de gangplaats, gangplaatsen | en gångplats, gångplatser
window_seat | n | window seat | كرسي جنب الشباك | der Fensterplatz, Fensterplätze | de raamplaats, raamplaatsen | en fönsterplats, fönsterplatser
travel_insurance | n | travel insurance | تأمين سفر | die Reiseversicherung, Reiseversicherungen | de reisverzekering, reisverzekeringen | en reseförsäkring, reseförsäkringar
currency_exchange | n | currency exchange | صرافة | die Wechselstube, Wechselstuben | het wisselkantoor, wisselkantoren | en växlingskontor, växlingskontor
cash_machine | n | cash machine | ماكينة فلوس | der Geldautomat, Geldautomaten | de geldautomaat, geldautomaten | en bankomat, bankomater
postcard | n | postcard | كارت بوستال | die Postkarte, Postkarten | de ansichtkaart, ansichtkaarten | ett vykort, vykort
excursion | n | day trip | رحلة يوم | der Ausflug, Ausflüge | het uitstapje, uitstapjes | en utflykt, utflykter
crowded | adj | crowded | زحمة | überfüllt | druk | trångt
sunburn | n | sunburn | ضربة شمس | der Sonnenbrand | de zonnebrand | solbränna, solbränna
sunscreen | n | sunscreen | كريم شمس | die Sonnencreme, Sonnencremes | de zonnebrandcrème, zonnebrandcrèmes | solkräm, solkrämer
swimsuit | n | swimsuit | مايوه | der Badeanzug, Badeanzüge | het badpak, badpakken | en baddräkt, baddräkter
bathrobe | n | bathrobe | روب حمام | der Bademantel, Bademäntel | de badjas, badjassen | en badrock, badrockar
itinerary | n | itinerary | برنامج الرحلة | das Reiseprogramm, Reiseprogramme | het reisprogramma, reisprogramma's | ett reseprogram, reseprogram
tourist_office | n | tourist office | مكتب سياحة | die Touristeninformation, Touristeninformationen | de toeristeninfo | en turistbyrå, turistbyråer
missing_luggage | n | missing luggage | شنطة ضايعة | das verlorene Gepäck | de vermiste bagage | försvunnet bagage
miss_flight | v | to miss a flight | يفوتك الطيارة | den Flug verpassen | het vliegtuig missen | missa flyget
doorbell | n | doorbell | جرس الباب | die Türklingel, Türklingeln | de deurbel, deurbellen | dörrklockan, dörrklockorna
postcode | n | postcode | الرمز البريدي | die Postleitzahl, Postleitzahlen | de postcode, postcodes | postnumret, postnumren
waiting_list | n | waiting list | قائمة انتظار | die Warteliste, Wartelisten | de wachtlijst, wachtlijsten | väntelistan, väntelistorna
stamp_n | n | stamp (post) | طابع بريد | die Briefmarke, Briefmarken | de postzegel, postzegels | frimärket, frimärkena
envelope | n | envelope | ظرف | der Briefumschlag, Briefumschläge | de envelop, enveloppen | kuvertet, kuverten
parcel | n | parcel | طرد | das Paket, Pakete | het pakket, pakketten | paketet, paketen
mouse_pc | n | computer mouse | ماوس | die Maus, Mäuse | de muis, muizen | musen, mössen
plug | n | plug | فيشة | der Stecker, Stecker | de stekker, stekkers | kontakten, kontakterna
remote_control | n | remote control | ريموت | die Fernbedienung, Fernbedienungen | de afstandsbediening, afstandsbedieningen | fjärrkontrollen, fjärrkontrollerna
iron_n | n | iron | مكواة | das Bügeleisen, Bügeleisen | het strijkijzer, strijkijzers | strykjärnet, strykjärnen
kettle | n | kettle | كاتيل | der Wasserkocher, Wasserkocher | de waterkoker, waterkokers | vattenkokaren, vattenkokarna
toaster | n | toaster | توستر | der Toaster, Toaster | de broodrooster, broodroosters | brödrosten, brödrostarna
freezer | n | freezer | فريزر | der Gefrierschrank, Gefrierschränke | de vriezer, vriezers | frysen, frysarna
dishwasher | n | dishwasher | غسالة أطباق | der Geschirrspüler, Geschirrspüler | de vaatwasser, vaatwassers | diskmaskinen, diskmaskinerna
tap_n | n | tap | حنفية | der Wasserhahn, Wasserhähne | de kraan, kranen | kranen, kranarna
sink | n | sink | حوض | das Spülbecken, Spülbecken | de gootsteen, gootstenen | diskhon, diskhona
hanger | n | hanger | علاقة هدوم | der Bügel, Bügel | de kleerhanger, kleerhangers | galgen, galgarna
drawer | n | drawer | درج | die Schublade, Schubladen | de la, laden | lådan, lådorna
broom | n | broom | مقشة | der Besen, Besen | de bezem, bezems | kvasten, kvastarna
bucket | n | bucket | سطل | der Eimer, Eimer | de emmer, emmers | hinken, hinkarna
ladder | n | ladder | سلم | die Leiter, Leitern | de ladder, ladders | stegen, stegarna
nail | n | nail (metal) | مسمار | der Nagel, Nägel | de spijker, spijkers | spiken, spikarna
hammer | n | hammer | شاكوش | der Hammer, Hämmer | de hamer, hamers | hammaren, hammarna
screwdriver | n | screwdriver | مفك | der Schraubenzieher, Schraubenzieher | de schroevendraaier, schroevendraaiers | skruvmejseln, skruvmejslarna
toolbox | n | toolbox | شنطة عِدد | der Werkzeugkasten, Werkzeugkästen | de gereedschapskist, gereedschapskisten | verktygslådan, verktygslådorna
tape_n | n | tape | شريط لاصق | das Klebeband, Klebebänder | het plakband, plakbanden | tejpen, tejperna
glue | n | glue | صمغ | der Kleber, Kleber | de lijm, lijmen | limmet, limmen
rope | n | rope | حبل | das Seil, Seile | het touw, touwen | repet, repen
door_handle | n | door handle | أكرة الباب | die Türklinke, Türklinken | de deurklink, deurklinken | dörrhandtaget, dörrhandtagen
attic | n | attic | سطح | der Dachboden, Dachböden | de zolder, zolders | vinden, vindarna
balcony_rail | n | balcony rail | سور البلكونة | das Geländer, Geländer | de balustrade, balustrades | räcket, räcken
doormat | n | doormat | دواسة | die Fußmatte, Fußmatten | de deurmat, deurmatten | dörrmattan, dörrmattorna
""",
        "sentences": """
We booked a hotel by the sea. | حجزنا فندق على البحر. | Wir haben ein Hotel am Meer gebucht. | We hebben een hotel aan zee geboekt. | Vi bokade ett hotell vid havet.
During the holiday the weather was good. | خلال الإجازة الجو كان حلو. | Während des Urlaubs war das Wetter gut. | Tijdens de vakantie was het weer goed. | Under semestern var vädret fint.
My sister's passport is in the bag. | باسبور أختي في الشنطة. | Der Reisepass meiner Schwester ist in der Tasche. | Het paspoort van mijn zus zit in de tas. | Min systers pass ligger i väskan.
In the mountains it rained a lot. | في الجبال مطرت كتير. | In den Bergen hat es viel geregnet. | In de bergen heeft het veel geregend. | I bergen regnade det mycket.
I made a booking online, but the confirmation has not arrived. | عملت حجز أونلاين، بس تأكيد الحجز مجاش. | Ich habe online eine Buchung gemacht, aber die Buchungsbestätigung ist nicht gekommen. | Ik heb online een boeking gedaan, maar de boekingsbevestiging is niet aangekomen. | Jag gjorde en bokning online men bokningsbekräftelsen har inte kommit.
Can I reserve two seats in the same row? | ينفع أحجز كرسيين في نفس الصف؟ | Kann ich zwei Plätze in derselben Sitzreihe reservieren? | Kan ik twee plaatsen in dezelfde stoelrij reserveren? | Kan jag reservera två platser i samma sätesrad?
The ticket counter is in the station hall, next to the ticket machine. | شباك التذاكر في صالة المحطة، جنب ماكينة التذاكر. | Der Fahrkartenschalter ist in der Bahnhofshalle, neben dem Fahrkartenautomaten. | Het loket is in de stationshal, naast de kaartautomaat. | Biljettluckan ligger i stationshallen, bredvid biljettautomaten.
The take-off was on time, but the landing was late. | الإقلاع كان في الميعاد، بس الهبوط كان متأخر. | Der Abflug war pünktlich, aber die Landung war verspätet. | Het vertrek was op tijd, maar de landing was laat. | Avgången var i tid men landningen var sen.
The waiting time was long, so I asked for a rebooking. | وقت الانتظار كان طويل، فطلبت تغيير الحجز. | Die Wartezeit war lang, deshalb habe ich eine Umbuchung verlangt. | De wachttijd was lang, dus ik vroeg om een omboeking. | Väntetiden var lång, så jag bad om en ombokning.
My hand luggage is small, but my travel bag is heavy. | شنطة اليد صغيرة، بس شنطة السفر تقيلة. | Mein Handgepäck ist klein, aber meine Reisetasche ist schwer. | Mijn handbagage is klein, maar mijn reistas is zwaar. | Mitt handbagage är litet men min resväska är tung.
At the customs check they asked for my passport and the travel insurance. | في التفتيش الجمركي طلبوا جواز سفري وتأمين السفر. | Bei der Zollkontrolle haben sie meinen Reisepass und die Reiseversicherung verlangt. | Bij de douanecontrole vroegen ze naar mijn paspoort en de reisverzekering. | Vid tullkontrollen frågade de efter mitt pass och reseförsäkringen.
I bought a postcard, a souvenir and a travel catalogue in the shop. | اشتريت كارت بوستال وتذكار وكتالوج رحلات من المحل. | Ich habe eine Postkarte, ein Souvenir und einen Reisekatalog im Laden gekauft. | Ik kocht een ansichtkaart, een souvenir en een resekatalog in de winkel. | Jag köpte ett vykort, en souvenir och en resekatalog i butiken.
We went on a round trip with a guide and did some sightseeing. | عملنا جولة بالباص مع مرشد وعملنا زيارة معالم. | Wir haben eine Rundfahrt mit einem Reiseleiter gemacht und etwas besichtigt. | We maakten een rondrit met een gids en deden aan sightseeing. | Vi gjorde en rundtur med en guide och lite sightseeing.
The tourist office gave us directions and a city map is in the app. | مكتب السياحة أدانا وصف الطريق، والخريطة في التطبيق. | Die Touristeninformation hat uns eine Wegbeschreibung gegeben, und die Karte ist in der App. | De toeristeninfo gaf ons een routebeschrijving en de plattegrond staat in de app. | Turistbyrån gav oss en vägbeskrivning och kartan finns i appen.
The hostel is near the promenade, not far from the coastal town. | الهوستل جنب الكورنيش، مش بعيد عن البلدة اللي على البحر. | Die Jugendherberge ist nahe der Strandpromenade, nicht weit vom Küstenort. | De jeugdherberg is bij de boulevard, niet ver van de kustplaats. | Vandrarhemmet ligger nära strandpromenaden, inte långt från kuststaden.
We put up the tent at the campsite near the mountain lake. | نصبنا الخيمة في مكان التخييم جنب البحيرة الجبلية. | Wir haben das Zelt auf dem Campingplatz am Bergsee aufgestellt. | We zetten de tent op de camping bij het bergmeer. | Vi satte upp tältet på campingplatsen vid bergssjön.
From the holiday island we took the ferry to the mainland. | من الجزيرة السياحية أخدنا المعدية للبر الرئيسي. | Von der Ferieninsel sind wir mit der Fähre zum Festland gefahren. | Vanaf het vakantie-eiland namen we de veerboot naar het vasteland. | Från semesterön tog vi färjan till fastlandet.
A cruise, a mountain railway and a day trip are all in the itinerary. | رحلة بحرية وقطار جبلي ورحلة يوم كلهم في برنامج الرحلة. | Eine Kreuzfahrt, eine Bergbahn und ein Ausflug stehen alle im Reiseprogramm. | Een cruise, een bergspoorlijn en een uitstapje staan allemaal in het reisprogramma. | En kryssning, en bergbana och en utflykt står alla i reseprogrammet.
The airport was crowded, and I nearly missed the flight. | المطار كان زحمة، وكدت أفوت الطيارة. | Der Flughafen war überfüllt, und ich hätte fast den Flug verpasst. | De luchthaven was druk en ik had bijna het vliegtuig gemist. | Flygplatsen var trång och jag missade nästan flyget.
Take sunscreen, a swimsuit and a bathrobe to the beach, or you will get sunburn. | خد كريم شمس ومايوه وروب حمام للشاطئ، وإلا هتضرب شمس. | Nimm Sonnencreme, einen Badeanzug und einen Bademantel mit an den Strand, sonst bekommst du einen Sonnenbrand. | Neem zonnebrandcrème, een badpak en een badjas mee naar het strand, anders verbrand je. | Ta med solkräm, baddräkt och badrock till stranden, annars får du solbränna.
My missing luggage is still at the airport, and the trip abroad starts tomorrow. | شنطتي الضايعة لسه في المطار، ورحلة الخارج بتبدأ بكرة. | Mein verlorenes Gepäck ist noch am Flughafen, und die Auslandsreise beginnt morgen. | Mijn vermiste bagage is nog op de luchthaven en de buitenlandse reis begint morgen. | Mitt försvunna bagage är fortfarande på flygplatsen och utlandsresan börjar i morgon.
""",
        "grammar": {
            "de": G(("Genitive basics and während", "أساسيات الجينيتيف وwährend"),
                    ("The genitive shows belonging: der Pass meiner Schwester, das Auto des Vaters. Articles: des (masc./neut., + -s on the noun), der (fem./plural).\n\nIn speech von + dative is common: der Pass von meiner Schwester. With names: Annas Pass.\n\nwährend (during) takes the genitive: während des Urlaubs.",
                     "الجينيتيف بيوضح الملكية: der Pass meiner Schwester، das Auto des Vaters. الأدوات: des (مذكر/محايد + ‎-s في الاسم)، der (مؤنث/جمع).\n\nفي الكلام von + داتيف منتشرة: der Pass von meiner Schwester. ومع الأسماء: Annas Pass.\n\nwährend (خلال) بتاخد جينيتيف: während des Urlaubs."),
                    [("Der Pass ___ Schwester. (my)", "meiner", "meine"), ("Das Auto ___ Vaters.", "des", "der"),
                     ("Während ___ Urlaubs war es warm.", "des", "der Urlaub"), ("Es hat viel ___. (regnen, perfect)", "geregnet", "regnen")]),
            "nl": G(("van for belonging and tijdens", "van للملكية وtijdens"),
                    ("Dutch has no genitive in everyday speech: use van: het paspoort van mijn zus, de auto van mijn vader. With names: Anna's paspoort, Peters auto.\n\nDuring = tijdens: tijdens de vakantie.\n\nWeather uses het: het regent, het heeft geregend; Het weer is goed. Note zee: aan zee = by the sea.",
                     "الهولندي مفيهوش جينيتيف في الكلام العادي: استخدم van: het paspoort van mijn zus، de auto van mijn vader. ومع الأسماء: Anna's paspoort، Peters auto.\n\nخلال = tijdens: tijdens de vakantie.\n\nالجو بـ het: het regent، het heeft geregend؛ Het weer is goed. وaan zee = على البحر."),
                    [("Het paspoort ___ mijn zus.", "van", "van"), ("___ de vakantie was het weer goed.", "Tijdens", "tijdens"),
                     ("Het heeft veel ___. (regenen)", "geregend", "regenen"), ("We hebben een hotel aan ___ geboekt.", "zee", "de zee")]),
            "sv": {"title": ("The genitive -s, under and the weather", "الملكية بـ ‎-s وunder والجو"),
 "text": ("Possession: add -s to the owner, with no apostrophe: min systers pass (my sister's passport), Sveriges huvudstad. The owned noun has no article: Annas väska.\n\nunder = during: under semestern. It also means 'under' for place.\n\nWeather uses det: Det regnar. Det är soligt. Det snöar. Vädret var fint.",
          "الملكية: زوّد ‎-s للمالك من غير فاصلة: min systers pass (باسبور أختي)، Sveriges huvudstad (عاصمة السويد). والحاجة المملوكة من غير أداة: Annas väska.\n\nunder = خلال: under semestern (خلال الإجازة). وبتعني كمان «تحت» للمكان.\n\nالجو بـ det: Det regnar (بتمطر). Det är soligt. Det snöar (بتتلج). Vädret var fint."),
 "exercises": [("Min ___ pass ligger i väskan. (syster)", "systers", "syster"), ("___ semestern var vädret fint. (during)", "Under", "under"),
               ("I bergen ___ det mycket. (regna, past)", "regnade", "regna"), ("___ regnar i dag.", "Det", "det")]},
        },
        "text": {
            "slug": 'my_flat',
            "title": {
                'de': 'Meine Wohnung und das Wetter',
                'nl': 'Mijn woning en het weer',
                'sv': 'Min lägenhet och vädret',
            },
            "body": {
                'de': 'Ich wohne seit drei Jahren in einer kleinen Wohnung im dritten Stock. Die Wohnung hat zwei Zimmer, eine Küche und einen Balkon. Im Winter ist es hier kalt, und die Heizung funktioniert nicht immer. Letzte Woche war ein Handwerker da: Das Wasser lief aus dem Wasserhahn, und der Abfluss war voll. Jetzt ist alles wieder in Ordnung. Im Sommer ist es sehr heiß, und wir schlafen oft auf dem Balkon. Das Wetter ändert sich schnell: Am Morgen scheint die Sonne, und am Abend gibt es ein Gewitter. Deshalb habe ich immer einen Regenschirm neben der Tür.',
                'nl': "Ik woon sinds drie jaar in een klein appartement op de derde verdieping. Het appartement heeft twee kamers, een keuken en een balkon. In de winter is het hier koud en de verwarming werkt niet altijd. Vorige week kwam er een monteur: het water liep uit de kraan en de afvoer zat vol. Nu is alles weer in orde. In de zomer is het heel heet en we slapen vaak op het balkon. Het weer verandert snel: 's ochtends schijnt de zon en 's avonds is er onweer. Daarom heb ik altijd een paraplu naast de deur.",
                'sv': 'Jag har bott i en liten lägenhet på tredje våningen i tre år. Lägenheten har två rum, ett kök och en balkong. På vintern är det kallt här och värmen fungerar inte alltid. Förra veckan kom en hantverkare: vattnet rann ur kranen och avloppet var fullt. Nu är allt i ordning igen. På sommaren är det mycket varmt och vi sover ofta på balkongen. Vädret ändras snabbt: på morgonen skiner solen och på kvällen blir det åska. Därför har jag alltid ett paraply vid dörren.',
            },
            "en": 'I have lived in a small flat on the third floor for three years. The flat has two rooms, a kitchen and a balcony. In winter it is cold here, and the heating does not always work. Last week a repairman came: water was running from the tap and the drain was full. Now everything is in order again. In summer it is very hot, and we often sleep on the balcony. The weather changes quickly: in the morning the sun shines, and in the evening there is a thunderstorm. That is why I always keep an umbrella next to the door.',
            "ar": 'ساكن من تلات سنين في شقة صغيرة في الدور التالت. الشقة فيها أوضتين ومطبخ وبلكونة. في الشتا الدنيا برد، والتدفئة مش شغالة على طول. الأسبوع اللي فات جه سباك: المية كانت بتنقط من الحنفية، والحوض كان مسدود. دلوقتي كل حاجة اتظبطت. في الصيف الحر شديد، وساعات بننام على البلكونة. الجو بيتغير بسرعة: الصبح الشمس طالعة، وبالليل بتبقى في عاصفة رعدية. عشان كده دايمًا عندي شمسية جنب الباب.',
            "glossary": [],
            "questions": {
                'de': [
                    ('In welchem Stock wohnt der Erzähler?', ['Im ersten', 'Im dritten', 'Im fünften'], 1),
                    ('Was war letzte Woche kaputt?', ['Die Heizung und die Tür', 'Der Wasserhahn und der Abfluss', 'Das Fenster'], 1),
                    ('Warum hat er immer einen Regenschirm?', ['Weil es oft regnet', 'Weil das Wetter schnell wechselt', 'Weil er ihn verloren hat'], 1),
                ],
                'nl': [
                    ('Op welke verdieping woont de verteller?', ['Op de eerste', 'Op de derde', 'Op de vijfde'], 1),
                    ('Wat was er vorige week kapot?', ['De verwarming en de deur', 'De kraan en de afvoer', 'Het raam'], 1),
                    ('Waarom heeft hij altijd een paraplu?', ['Omdat het vaak regent', 'Omdat het weer snel verandert', 'Omdat hij hem kwijt was'], 1),
                ],
                'sv': [
                    ('På vilken våning bor berättaren?', ['På första', 'På tredje', 'På femte'], 1),
                    ('Vad var trasigt förra veckan?', ['Värmen och dörren', 'Kranen och avloppet', 'Fönstret'], 1),
                    ('Varför har han alltid ett paraply?', ['För att det regnar ofta', 'För att vädret ändras snabbt', 'För att han tappade det'], 1),
                ],
            },
        },
    },
    {
        "key": "u09",
        "write_en": "a dish from your country and how to make it",
        "write_ar": "أكلة من بلدك وإزاي تتعمل",
        "words": """
vegetables | n | vegetables | خضار | das Gemüse | de groente, groenten | grönsaker
rice | n | rice | رز | der Reis | de rijst | ris
chicken | n | chicken | فراخ | das Hähnchen, Hähnchen | de kip, kippen | en kyckling, kycklingar
salt | n | salt | ملح | das Salz | het zout | salt
spicy | adj | spicy, hot | حراق | scharf | pittig | stark
sweet | adj | sweet | مسكّر، حلو | süß | zoet | söt
taste | v | to taste | طعمه | schmecken | smaken | smaka
cut | v | to cut | يقطّع | schneiden | snijden | skära
restaurant | n | restaurant | مطعم | das Restaurant, Restaurants | het restaurant, restaurants | en restaurang, restauranger
something | pron | something | حاجة | etwas | iets | något
daily_special | n | daily special | الطبق اليومي | das Tagesgericht, Tagesgerichte | het dagmenu, dagmenu's | dagens rätt, dagens rätter
side_dish | n | side dish | طبق جانبي | die Beilage, Beilagen | het bijgerecht, bijgerechten | tillbehöret, tillbehören
main_course | n | main course | الطبق الرئيسي | das Hauptgericht, Hauptgerichte | het hoofdgerecht, hoofdgerechten | huvudrätten, huvudrätterna
starter_dish | n | starter | مقبلات | die Vorspeise, Vorspeisen | het voorgerecht, voorgerechten | förrätten, förrätterna
dessert | n | dessert | حلو | die Nachspeise, Nachspeisen | het nagerecht, nagerechten | efterrätten, efterrätterna
ingredient | n | ingredient | مكوّن | die Zutat, Zutaten | het ingrediënt, ingrediënten | ingrediensen, ingredienserna
spice | n | spice | توابل | das Gewürz, Gewürze | het specerij, specerijen | kryddan, kryddorna
flour | n | flour | دقيق | das Mehl | de bloem | mjölet
dough | n | dough | عجين | der Teig, Teige | het deeg | degen
oven | n | oven | فرن | der Backofen, Backöfen | de oven, ovens | ugnen, ugnarna
cooking_pot | n | pot | حلة | der Kochtopf, Kochtöpfe | de kookpot, kookpotten | grytan, grytorna
frying_pan | n | pan | طاسة | die Pfanne, Pfannen | de koekenpan, koekenpannen | stekpannan, stekpannorna
fry | v | to fry | يقلي | braten | bakken | steka
taste | n | taste | طعم | der Geschmack, Geschmäcke | de smaak | smaken
salty | adj | salty | مالح | salzig | zout | salt
sour | adj | sour | حامض | sauer | zuur | sur
bitter | adj | bitter | مُر | bitter | bitter | besk
hot_spicy | adj | hot and spicy | حرّاق | scharf | pittig | stark
ripe | adj | ripe | مستوي | reif | rijp | mogen
raw | adj | raw | نيء | roh | rauw | rå
roast | n | roast | مشوي | der Braten, Braten | het braadstuk, braadstukken | steken, stekarna
stew | n | stew | يخنة | der Eintopf, Eintöpfe | de eenpansmaaltijd, eenpansmaaltijden | långkoket, långkoken
grill | v | to grill | يشوي على الفحم | grillen | grillen | grilla
bakery | n | bakery | مخبز | die Bäckerei, Bäckereien | de bakkerij, bakkerijen | bageriet, bagerierna
butcher_shop | n | butcher's shop | جزارة | die Metzgerei, Metzgereien | de slagerij, slagerijen | slakteriet, slakterierna
market_stall | n | market stall | كشك سوق | der Marktstand, Marktstände | de marktkraam, marktkramen | marknadsståndet, marknadsstånden
grocery_shop | n | grocery shop | بقال | der Lebensmittelladen, Lebensmittelläden | de levensmiddelenwinkel, levensmiddelenwinkels | livsmedelsbutiken, livsmedelsbutikerna
kilo_price | n | price per kilo | سعر الكيلو | der Kilopreis, Kilopreise | de kiloprijs, kiloprijzen | kilopriset, kilopriserna
portion | n | portion | حصة | die Portion, Portionen | de portie, porties | portionen, portionerna
leftovers | n | leftovers | بواقي | die Reste | de restjes | resterna
tip_money | n | tip | بقشيش | das Trinkgeld, Trinkgelder | de fooi, fooien | dricksen
guest | n | guest | ضيف | der Gast, Gäste | de gast, gasten | gästen, gästerna
host | n | host | مضيف | der Gastgeber, Gastgeber | de gastheer, gastheren | värden, värdarna
invitation | n | invitation | عزومة | die Einladung, Einladungen | de uitnodiging, uitnodigingen | inbjudan, inbjudningarna
feast_meal | n | celebration meal | وليمة | das Festessen, Festessen | het feestmaal, feestmalen | festmåltiden, festmåltiderna
hospitality | n | hospitality | كرم الضيافة | die Gastfreundschaft | de gastvrijheid | gästfriheten
custom | n | custom | عادة | der Brauch, Bräuche | het gebruik, gebruiken | seden, sederna
fasting | n | fasting | صيام | das Fasten | het vasten | fastan
festival | n | festival | عيد | das Fest, Feste | het feest, feesten | högtiden, högtiderna
wrapping_paper | n | wrapping paper | ورق هدايا | das Geschenkpapier | het cadeaupapier | presentpapperet
candle | n | candle | شمعة | die Kerze, Kerzen | de kaars, kaarsen | ljuset, ljusen
pastry | n | pastry | معجنات | das Gebäck | het gebak | bakverket, bakverken
jam | n | jam | مربى | die Marmelade, Marmeladen | de jam | sylten, sylterna
honey | n | honey | عسل | der Honig | de honing | honungen
olive_oil | n | olive oil | زيت زيتون | das Olivenöl | de olijfolie | olivoljan
garlic | n | garlic | توم | der Knoblauch | de knoflook | vitlöken
spring_onion | n | spring onion | بصل أخضر | die Frühlingszwiebel, Frühlingszwiebeln | de lente-ui, lente-uien | salladslöken, salladslökarna
chickpeas | n | chickpeas | حمص | die Kichererbsen | de kikkererwten | kikärterna
lentils | n | lentils | عدس | die Linsen | de linzen | linserna
vegetable_dish | n | vegetable dish | طبق خضار | das Gemüsegericht, Gemüsegerichte | het groentegerecht, groentegerechten | grönsaksrätten, grönsaksrätterna
stuffed | adj | stuffed | محشي | gefüllt | gevuld | fylld
grilled_meat | n | grilled meat | لحمة مشوية | das Grillfleisch | het grillvlees | grillköttet
flatbread | n | flatbread | عيش بلدي | das Fladenbrot, Fladenbrote | het platbrood, platbroden | tunnbrödet, tunnbröden
yoghurt | n | yoghurt | زبادي | der Joghurt | de yoghurt | yoghurten
sweet_dish | n | sweet dish | حلويات | die Süßspeise, Süßspeisen | het zoet gerecht, zoete gerechten | sötsaken, sötsakerna
appetite | n | appetite | نفس للأكل | der Appetit | de eetlust | aptiten
delicious | adj | delicious | لذيذ | lecker | lekker | god
vegetarian | adj | vegetarian | نباتي | vegetarisch | vegetarisch | vegetarisk
organic | adj | organic | أورجانيك | bio | biologisch | ekologisk
home_made | adj | home-made | بيتي | selbstgemacht | zelfgemaakt | hemgjord
cook_n | n | cook | طباخ | der Koch, Köche | de kok, koks | kocken, kockarna
cutlery | n | cutlery | شوك وسكاكين | das Besteck | het bestek | besticket
napkin | n | napkin | منديل | die Serviette, Servietten | de servet, servetten | servetten, servetterna
taste_v | v | to taste | يتذوق | probieren | proeven | smaka
stir | v | to stir | يقلب | umrühren | roeren | röra
chop | v | to chop | يقطع | hacken | hakken | hacka
peel | v | to peel | يقشر | schälen | schillen | skala
weight | n | weight | وزن | das Gewicht, Gewichte | het gewicht, gewichten | vikten
gram | n | gram | جرام | das Gramm, Gramm | de gram, grammen | grammet
litre | n | litre | لتر | der Liter, Liter | de liter, liters | litern
packet | n | packet | كيس | die Packung, Packungen | het pakje, pakjes | paketet, paketen
barbecue | n | barbecue | شوي | das Grillfest, Grillfeste | de barbecue, barbecues | grillfesten, grillfesterna
picnic | n | picnic | فسحة أكل | das Picknick, Picknicks | de picknick, picknicks | picknicken, picknickarna
buffet | n | buffet | بوفيه | das Büfett, Büfetts | het buffet, buffetten | buffén, bufféerna
table_reservation | n | table reservation | حجز طرابيزة | die Tischreservierung, Tischreservierungen | de tafelreservering, tafelreserveringen | bordsbokningen, bordsbokningarna
takeaway | n | takeaway | تيك أواي | das Essen zum Mitnehmen | het afhaaleten | maten att ta med
delivery_service | n | delivery service | خدمة توصيل | der Lieferservice, Lieferservices | de bezorgdienst, bezorgdiensten | leveranstjänsten
snack | n | snack | سناكس | der Imbiss, Imbisse | de snack, snacks | mellanmålet, mellanmålen
canteen | n | canteen | كافيتيريا | die Kantine, Kantinen | de kantine, kantines | kantinen, kaninerna
tap_water | n | tap water | مية حنفية | das Leitungswasser | het kraanwater | kranvattnet
soft_drink | n | soft drink | مشروب غازي | das Erfrischungsgetränk, Erfrischungsgetränke | de frisdrank, frisdranken | läskedrycken
herbs | n | herbs | أعشاب | die Kräuter | de kruiden | örterna
mix | v | to mix | يخلط | mischen | mengen | blanda
pour | v | to pour | يصب | gießen | schenken | hälla
weigh | v | to weigh | يوزن | wiegen | wegen | väga
season_v | v | to season | يتبل | würzen | kruiden | krydda
sieve | n | sieve | مصفاة | das Sieb, Siebe | de zeef, zeven | silet, silen
whisk | n | whisk | مضرب بيض | der Schneebesen, Schneebesen | de garde, gardes | vispen, visparna
ladle | n | ladle | مغرفة | die Kelle, Kellen | de pollepel, pollepels | slev, slevar
frying_pan_lid | n | lid | غطا | der Deckel, Deckel | het deksel, deksels | locket, locken
flavour | n | flavour | طعم ونكهة | der Geschmack | de smaak | smaken
aroma | n | smell of food | ريحة | der Geruch, Gerüche | de geur, geuren | doften, dofterna
meal_together | n | shared meal | أكل مع بعض | das gemeinsame Essen | de gezamenlijke maaltijd | den gemensamma måltiden
food_waste | n | food waste | أكل مهدور | die Lebensmittelverschwendung | de voedselverspilling | matsvinnet
market_day | n | market day | يوم السوق | der Markttag, Markttage | de marktdag, marktdagen | marknadsdagen, marknadsdagarna
fresh_bread | n | fresh bread | عيش طازة | das frische Brot | het verse brood | det färska brödet
""",
        "sentences": """
The soup tastes very good. | الشوربة طعمها حلو أوي. | Die Suppe schmeckt sehr gut. | De soep smaakt heel lekker. | Soppan smakar mycket gott.
I cut the fresh vegetables. | بقطّع الخضار الطازة. | Ich schneide das frische Gemüse. | Ik snijd de verse groenten. | Jag skär de färska grönsakerna.
Would you like something sweet? | تحب حاجة حلوة؟ | Möchtest du etwas Süßes? | Wil je iets zoets? | Vill du ha något sött?
The bill, please! | الحساب لو سمحت! | Die Rechnung, bitte! | De rekening, alstublieft! | Notan, tack!
The daily special comes with a side dish and a dessert. | الطبق اليومي بييجي مع طبق جانبي وحلو. | Das Tagesgericht kommt mit einer Beilage und einer Nachspeise. | Het dagmenu komt met een bijgerecht en een nagerecht. | Dagens rätt kommer med ett tillbehör och en efterrätt.
I followed the recipe, but one ingredient was missing. | مشيت على الوصفة، بس مكوّن واحد كان ناقص. | Ich habe das Rezept befolgt, aber eine Zutat hat gefehlt. | Ik volgde het recept, maar één ingrediënt ontbrak. | Jag följde receptet men en ingrediens saknades.
The dough needs more flour before it goes into the oven. | العجين محتاج دقيق أكتر قبل ما يدخل الفرن. | Der Teig braucht mehr Mehl, bevor er in den Backofen kommt. | Het deeg heeft meer bloem nodig voordat het de oven in gaat. | Degen behöver mer mjöl innan den går in i ugnen.
Fry the onions in the pan and stir them well. | اقلي البصل في الطاسة وقلبه كويس. | Brat die Zwiebeln in der Pfanne und rühr sie gut um. | Bak de uien in de koekenpan en roer ze goed. | Stek löken i stekpannan och rör om ordentligt.
The soup is too salty and a little sour. | الشوربة مالحّة أكتر من اللازم وحامضة شوية. | Die Suppe ist zu salzig und ein bisschen sauer. | De soep is te zout en een beetje zuur. | Soppan är för salt och lite sur.
This spice is bitter, but the roasted meat is delicious. | التوابل دي مُرّة، بس اللحمة المشوية لذيذة. | Dieses Gewürz ist bitter, aber der Braten ist lecker. | Dit specerij is bitter, maar het braadstuk is lekker. | Den här kryddan är besk men steken är god.
At the market stall I asked for the price per kilo. | في كشك السوق سألت عن سعر الكيلو. | Am Marktstand habe ich nach dem Kilopreis gefragt. | Bij de marktkraam vroeg ik naar de kiloprijs. | Vid marknadsståndet frågade jag efter kilopriset.
The portion was big, so I took the leftovers home. | الحصة كانت كبيرة، فأخدت البواقي معايا البيت. | Die Portion war groß, deshalb habe ich die Reste mitgenommen. | De portie was groot, dus ik nam de restjes mee naar huis. | Portionen var stor så jag tog med resterna hem.
The guest gave the host a tip and thanked him for the hospitality. | الضيف أدى المضيف بقشيش وشكره على كرم الضيافة. | Der Gast gab dem Gastgeber ein Trinkgeld und dankte ihm für die Gastfreundschaft. | De gast gaf de gastheer een fooi en bedankte hem voor de gastvrijheid. | Gästen gav värden dricks och tackade för gästfriheten.
The invitation arrived, and the celebration meal is on Friday. | العزومة وصلت، والوليمة يوم الجمعة. | Die Einladung ist gekommen, und das Festessen ist am Freitag. | De uitnodiging is er en het feestmaal is op vrijdag. | Inbjudan har kommit och festmåltiden är på fredag.
At the festival the custom is to light a candle and eat sweet pastry. | في العيد العادة إننا نولّع شمعة ونأكل حلويات. | Beim Fest ist es Brauch, eine Kerze anzuzünden und Gebäck zu essen. | Op het feest is het gebruik een kaars aan te steken en gebak te eten. | På högtiden är seden att tända ett ljus och äta bakverk.
For the stew I need chickpeas, lentils, garlic and olive oil. | لليخنة محتاج حمص وعدس وتوم وزيت زيتون. | Für den Eintopf brauche ich Kichererbsen, Linsen, Knoblauch und Olivenöl. | Voor de eenpansmaaltijd heb ik kikkererwten, linzen, knoflook en olijfolie nodig. | Till långkoket behöver jag kikärter, linser, vitlök och olivolja.
The stuffed vegetables are home-made and the bread is fresh flatbread. | الخضار المحشي بيتي والعيش عيش بلدي طازة. | Das gefüllte Gemüse ist selbstgemacht, und das Brot ist frisches Fladenbrot. | De gevulde groenten zijn zelfgemaakt en het brood is vers platbrood. | Den fyllda grönsaken är hemgjord och brödet är färskt tunnbröd.
My appetite is small today, so a yoghurt and a sweet dish are enough. | نفسي للأكل قليلة النهاردة، فزبادي وطبق حلو كفاية. | Mein Appetit ist heute klein, deshalb reichen ein Joghurt und eine Süßspeise. | Mijn eetlust is vandaag klein, dus een yoghurt en een zoet gerecht zijn genoeg. | Min aptit är liten i dag så en yoghurt och en sötsak räcker.
The cook put the cutlery and a napkin next to the plate. | الطباخ حط الشوك والسكاكين والمنديل جنب الطبق. | Der Koch hat das Besteck und eine Serviette neben den Teller gelegt. | De kok legde het bestek en een servet naast het bord. | Kocken la besticket och en servett bredvid tallriken.
Peel the potatoes, chop the onion and weigh two hundred grams. | قشر البطاطس وقطع البصل وزن ميتين جرام. | Schäl die Kartoffeln, hack die Zwiebel und wieg zweihundert Gramm ab. | Schil de aardappelen, hak de ui en weeg tweehonderd gram af. | Skala potatisen, hacka löken och väg tvåhundra gram.
I bought a packet of lentils, a litre of milk and some organic vegetables. | اشتريت كيس عدس ولتر لبن وخضار أورجانيك. | Ich habe eine Packung Linsen, einen Liter Milch und etwas Bio-Gemüse gekauft. | Ik kocht een pakje linzen, een liter melk en wat biologische groenten. | Jag köpte ett paket linser, en liter mjölk och lite ekologiska grönsaker.
""",
        "grammar": {
            "de": G(("Adjective endings in the dative; etwas, nichts", "نهايات الصفة في الداتيف؛ etwas وnichts"),
                    ("In the dative, adjectives after der/ein end in -en: mit dem frischen Gemüse, in einem kleinen Restaurant, mit der scharfen Soße.\n\nWithout an article, the adjective takes the article ending: mit frischem Gemüse, mit scharfer Soße.\n\nIndefinite pronouns: etwas (something), nichts (nothing), alles (everything), jemand (someone), niemand (no one). etwas Süßes = something sweet (capital, -es).",
                     "في الداتيف، الصفة بعد der/ein بتخلص بـ ‎-en: mit dem frischen Gemüse، in einem kleinen Restaurant، mit der scharfen Soße.\n\nمن غير أداة، الصفة بتاخد نهاية الأداة: mit frischem Gemüse، mit scharfer Soße.\n\nضماير غير محددة: etwas (حاجة)، nichts (ولا حاجة)، alles (كل حاجة)، jemand (حد)، niemand (ولا حد). وetwas Süßes = حاجة حلوة (حرف كبير و‎-es)."),
                    [("mit dem ___ Gemüse (frisch)", "frischen", "frisch"), ("in einem ___ Restaurant (klein)", "kleinen", "klein"),
                     ("Möchtest du etwas ___? (süß)", "Süßes", "süß"), ("Ich habe ___ gegessen. (nothing)", "nichts", "nichts")]),
            "nl": G(("iets + -s, niets, smaken", "iets + ‎-s، وniets، وsmaken"),
                    ("After iets (something), niets (nothing), veel, weinig an adjective gets -s: iets zoets, niets bijzonders.\n\nsmaken = to taste: Het smaakt lekker. Hoe smaakt het?\n\nDutch lekker is everywhere: tasty food, a nice bed, lovely weather. Remember the de-/het-rule with adjectives: de verse groenten, het verse brood, vers brood.",
                     "بعد iets (حاجة) وniets (ولا حاجة) وveel وweinig الصفة بتاخد ‎-s: iets zoets، niets bijzonders.\n\nsmaken = طعمه: Het smaakt lekker. Hoe smaakt het?\n\nlekker الهولندية في كل حتة: الأكل اللذيذ، السرير المريح، الجو الحلو. وافتكر قاعدة de/het مع الصفة: de verse groenten، het verse brood، vers brood."),
                    [("Wil je iets ___? (zoet)", "zoets", "zoet"), ("De soep ___ lekker.", "smaakt", "smaken"),
                     ("Ik snijd de ___ groenten. (vers)", "verse", "vers"), ("Er is ___ bijzonders. (nothing)", "niets", "niets")]),
            "sv": {"title": ("smaka, något and ingenting", "smaka وnågot وingenting"),
 "text": ("smaka = to taste: Soppan smakar gott. Hur smakar det? Note gott (ett form of god), because the subject is unspecific.\n\nnågot = something, ingenting / inget = nothing, någon = someone, ingen = no one: Jag vill inte ha något. Det finns ingen här.\n\nAn adjective after något takes the -t form: något sött, något gott.",
          "smaka = طعمه: Soppan smakar gott (الشوربة طعمها حلو). Hur smakar det? لاحظ gott (شكل ett من god).\n\nnågot = حاجة، ingenting / inget = ولا حاجة، någon = حد، ingen = ولا حد: Jag vill inte ha något. Det finns ingen här (مفيش حد هنا).\n\nالصفة بعد något بتاخد ‎-t: något sött (حاجة حلوة)، något gott."),
 "exercises": [("Soppan ___ mycket gott.", "smakar", "smaka"), ("Vill du ha något ___? (söt)", "sött", "söt"),
               ("Jag skär de ___ grönsakerna. (färsk)", "färska", "färsk"), ("Det finns ___ här. (no one)", "ingen", "ingen")]},
        },
        "text": {
            "slug": 'cooking_at_home',
            "title": {
                'de': 'Kochen für die Familie',
                'nl': 'Koken voor de familie',
                'sv': 'Att laga mat åt familjen',
            },
            "body": {
                'de': 'Am Freitag koche ich für die ganze Familie. Ich kaufe auf dem Markt frische Zutaten: Tomaten, Zwiebeln, Knoblauch und ein Kilo Lammfleisch. Zu Hause wasche ich das Gemüse, schneide es klein und stelle den Topf auf den Herd. Das Fleisch muss zwei Stunden kochen, damit es weich wird. Meine Mutter sagt immer: Zu viel Salz verdirbt das Essen. Also würze ich vorsichtig und probiere oft. Zum Schluss kommt Reis dazu, und auf den Tisch stelle ich auch Joghurt und Fladenbrot. Alle essen viel, und mein kleiner Bruder nimmt die Reste mit nach Hause.',
                'nl': 'Op vrijdag kook ik voor de hele familie. Ik koop verse ingrediënten op de markt: tomaten, uien, knoflook en een kilo lamsvlees. Thuis was ik de groenten, snijd ze klein en zet de pan op het vuur. Het vlees moet twee uur koken zodat het zacht wordt. Mijn moeder zegt altijd: te veel zout bederft het eten. Dus kruid ik voorzichtig en ik proef vaak. Op het einde komt er rijst bij, en op tafel zet ik ook yoghurt en platbrood. Iedereen eet veel, en mijn kleine broer neemt de restjes mee naar huis.',
                'sv': 'På fredagen lagar jag mat åt hela familjen. Jag köper färska ingredienser på marknaden: tomater, lök, vitlök och ett kilo lammkött. Hemma tvättar jag grönsakerna, hackar dem och sätter grytan på spisen. Köttet måste koka i två timmar för att bli mört. Min mamma säger alltid: för mycket salt förstör maten. Så jag kryddar försiktigt och smakar ofta. Till slut kommer riset till, och på bordet ställer jag också yoghurt och tunnbröd. Alla äter mycket, och min lillebror tar med resterna hem.',
            },
            "en": 'On Friday I cook for the whole family. I buy fresh ingredients at the market: tomatoes, onions, garlic and a kilo of lamb. At home I wash the vegetables, chop them small and put the pot on the stove. The meat has to cook for two hours so that it gets soft. My mother always says: too much salt spoils the food. So I season carefully and taste often. At the end the rice goes in, and I also put yoghurt and flatbread on the table. Everyone eats a lot, and my little brother takes the leftovers home.',
            "ar": 'يوم الجمعة بطبخ للعيلة كلها. بشتري مكوّنات طازة من السوق: طماطم وبصل وتوم وكيلو لحمة ضاني. في البيت بغسل الخضار وأقطعه صغير وبحط الحلة على البوتاجاز. اللحمة محتاجة تتسلق ساعتين عشان تبقى طرية. أمي دايمًا بتقول: الملح الزيادة بيخرب الأكل. فبتبّل بحرص وبَدُوق كتير. في الآخر بيضاف الرز، وبحط كمان زبادي وعيش بلدي على السفرة. كلهم بياكلوا كتير، وأخويا الصغير بياخد البواقي معاه البيت.',
            "glossary": [],
            "questions": {
                'de': [
                    ('Wann kocht der Erzähler?', ['Am Montag', 'Am Freitag', 'Am Sonntag'], 1),
                    ('Wie lange muss das Fleisch kochen?', ['Eine halbe Stunde', 'Zwei Stunden', 'Fünf Stunden'], 1),
                    ('Was sagt die Mutter über Salz?', ['Es macht das Essen besser', 'Zu viel Salz verdirbt das Essen', 'Salz ist teuer'], 1),
                ],
                'nl': [
                    ('Wanneer kookt de verteller?', ['Op maandag', 'Op vrijdag', 'Op zondag'], 1),
                    ('Hoe lang moet het vlees koken?', ['Een half uur', 'Twee uur', 'Vijf uur'], 1),
                    ('Wat zegt de moeder over zout?', ['Het maakt het eten beter', 'Te veel zout bederft het eten', 'Zout is duur'], 1),
                ],
                'sv': [
                    ('När lagar berättaren mat?', ['På måndagen', 'På fredagen', 'På söndagen'], 1),
                    ('Hur länge måste köttet koka?', ['En halvtimme', 'Två timmar', 'Fem timmar'], 1),
                    ('Vad säger mamman om salt?', ['Det gör maten bättre', 'För mycket salt förstör maten', 'Salt är dyrt'], 1),
                ],
            },
        },
    },
    {
        "key": "u10",
        "write_en": "a visit to an office: what you needed and what happened",
        "write_ar": "زيارة لمصلحة: كنت محتاج إيه وإيه اللي حصل",
        "words": """
form | n | form | استمارة | das Formular, Formulare | het formulier, formulieren | en blankett, blanketter
fill_in | v | to fill in | يملا | ausfüllen | invullen | fylla i
sign | v | to sign | يمضي | unterschreiben | ondertekenen | skriva under
office_authority | n | public office, authority | مصلحة حكومية | das Amt, Ämter | het gemeentehuis, gemeentehuizen | en myndighet, myndigheter
address | n | address | عنوان | die Adresse, Adressen | het adres, adressen | en adress, adresser
documents | n | document | ورقة رسمية، مستند | das Dokument, Dokumente | het document, documenten | ett dokument, dokument
wait | v | to wait | يستنى | warten | wachten | vänta
question_ask | v | to ask | يسأل | fragen | vragen | fråga
whether | conj | whether, if | إذا كان | ob | of | om
open_adj | adj | open | مفتوح | geöffnet | open | öppen
closed | adj | closed | مقفول | geschlossen | gesloten | stängd
authority_office | n | public authority | مصلحة حكومية | die Behörde, Behörden | de overheidsdienst, overheidsdiensten | myndigheten, myndigheterna
service_desk | n | service desk | شباك الخدمة | der Schalter, Schalter | het loket, loketten | disken, diskarna
application_form | n | application form | استمارة طلب | das Antragsformular, Antragsformulare | het aanvraagformulier, aanvraagformulieren | ansökningsblanketten, ansökningsblanketterna
signature | n | signature | توقيع | die Unterschrift, Unterschriften | de handtekening, handtekeningen | underskriften, underskrifterna
photocopy | n | photocopy | صورة طبق الأصل | die Kopie, Kopien | de kopie, kopieën | kopian, kopiorna
certificate | n | certificate | شهادة | die Bescheinigung, Bescheinigungen | de verklaring, verklaringen | intyget, intygen
id_card | n | identity card | بطاقة هوية | der Personalausweis, Personalausweise | de identiteitskaart, identiteitskaarten | id-kortet, id-korten
residence_permit | n | residence permit | إقامة | die Aufenthaltsgenehmigung, Aufenthaltsgenehmigungen | de verblijfsvergunning, verblijfsvergunningen | uppehållstillståndet, uppehållstillstånden
waiting_number | n | waiting number | رقم الانتظار | die Wartenummer, Wartenummern | het wachtnummer, wachtnummers | könumer, könumren
queue | n | queue | طابور | die Warteschlange, Warteschlangen | de wachtrij, wachtrijen | kön, köerna
waiting_room | n | waiting room | قاعة انتظار | das Wartezimmer, Wartezimmer | de wachtkamer, wachtkamers | väntrummet, väntrummen
fee | n | fee | رسوم | die Gebühr, Gebühren | de administratiekosten | avgiften, avgifterna
extension | n | extension | تمديد | die Verlängerung, Verlängerungen | de verlenging, verlengingen | förlängningen, förlängningarna
rejection | n | rejection | رفض | die Ablehnung, Ablehnungen | de afwijzing, afwijzingen | avslaget, avslagen
decision_letter | n | official decision | قرار رسمي | der Bescheid, Bescheide | de beschikking, beschikkingen | beslutet, besluten
objection | n | objection | اعتراض | der Widerspruch, Widersprüche | het bezwaar, bezwaren | överklagandet, överklagandena
penalty_fine | n | fine | غرامة | das Bußgeld, Bußgelder | de boete, boetes | böterna, böterna
police_station | n | police station | قسم شرطة | die Polizeiwache, Polizeiwachen | het politiebureau, politiebureaus | polisstationen, polisstationerna
official_n | n | official | موظف حكومي | der Beamte, Beamten | de ambtenaar, ambtenaren | tjänstemannen, tjänstemännen
report_crime | v | to report a crime | يبلّغ عن جريمة | anzeigen | aangeven | anmäla
witness | n | witness | شاهد | der Zeuge, Zeugen | de getuige, getuigen | vittnet, vittnena
theft | n | theft | سرقة | der Diebstahl, Diebstähle | de diefstal, diefstallen | stölden, stölderna
lost_property | n | lost property office | مكتب المفقودات | das Fundbüro, Fundbüros | de balie gevonden voorwerpen | hittegodset
insurance | n | insurance | تأمين | die Versicherung, Versicherungen | de verzekering, verzekeringen | försäkringen, försäkringarna
tax_office | n | tax office | مصلحة الضرائب | das Finanzamt, Finanzämter | de belastingdienst | skatteverket
tax_return | n | tax return | إقرار ضريبي | die Steuererklärung, Steuererklärungen | de belastingaangifte, belastingaangiften | deklarationen, deklarationerna
town_hall | n | town hall | مبنى المحافظة | das Rathaus, Rathäuser | het stadhuis, stadhuizen | stadshuset, stadshusen
civil_registry | n | civil registry | السجل المدني | das Standesamt, Standesämter | de burgerlijke stand | folkbokföringen
border_control | n | border control | نقطة الحدود | die Grenzkontrolle, Grenzkontrollen | de grenscontrole, grenscontroles | gränskontrollen, gränskontrollerna
customs_declaration | n | customs declaration | إقرار جمركي | die Zollerklärung, Zollerklärungen | de douaneaangifte, douaneaangiften | tulldeklarationen, tulldeklarationerna
driving_licence | n | driving licence | رخصة سواقة | der Führerschein, Führerscheine | het rijbewijs, rijbewijzen | körkortet, körkorten
vehicle_papers | n | vehicle registration | رخصة عربية | der Fahrzeugschein, Fahrzeugscheine | het kentekenbewijs, kentekenbewijzen | registreringsbeviset, registreringsbevisen
parking_ticket | n | parking ticket | مخالفة انتظار | der Strafzettel, Strafzettel | de parkeerbon, parkeerbonnen | parkeringsboten, parkeringsboterna
speeding | n | speeding | سرعة زيادة | die Geschwindigkeitsüberschreitung, Geschwindigkeitsüberschreitungen | de snelheidsovertreding, snelheidsovertredingen | fortkörningen, fortkörningarna
accident | n | accident | حادثة | der Unfall, Unfälle | het ongeval, ongevallen | olyckan, olyckorna
emergency_number | n | emergency number | رقم الطوارئ | der Notruf, Notrufe | het alarmnummer, alarmnummers | nödnumret, nödnumren
ambulance | n | ambulance | إسعاف | der Krankenwagen, Krankenwagen | de ambulance, ambulances | ambulansen, ambulanserna
fire_brigade | n | fire brigade | مطافي | die Feuerwehr | de brandweer | brandkåren
permission | n | permission | تصريح | die Genehmigung, Genehmigungen | de toestemming, toestemmingen | tillståndet, tillstånden
ban | n | ban | حظر | das Verbot, Verbote | het verbod, verboden | förbudet, förbuden
regulation | n | regulation | لائحة | die Vorschrift, Vorschriften | het voorschrift, voorschriften | föreskriften, föreskrifterna
small_print | n | small print | الشروط الصغيرة | das Kleingedruckte | de kleine lettertjes | det finstilta
certified_translation | n | certified translation | ترجمة معتمدة | die beglaubigte Übersetzung | de beëdigde vertaling | den bestyrkta översättningen
certify | v | to certify | يصادق على | beglaubigen | legaliseren | bestyrka
submit | v | to submit | يقدّم | einreichen | indienen | lämna in
fill_in | v | to fill in | يملا | ausfüllen | invullen | fylla i
enclose | v | to enclose | يرفق | beilegen | bijvoegen | bifoga
receipt_confirmation | n | acknowledgement of receipt | إيصال استلام | die Eingangsbestätigung, Eingangsbestätigungen | de ontvangstbevestiging, ontvangstbevestigingen | mottagningsbeviset, mottagningsbevisen
reminder_letter | n | reminder letter | خطاب تنبيه | die Mahnung, Mahnungen | de aanmaning, aanmaningen | påminnelsen, påminnelserna
overdue | adj | overdue | متأخر عن الميعاد | überfällig | achterstallig | försenad
residence | n | place of residence | محل الإقامة | der Wohnsitz, Wohnsitze | de woonplaats, woonplaatsen | hemvisten, hemvisterna
neighbour_dispute | n | neighbour dispute | خلاف مع الجيران | der Nachbarschaftsstreit, Nachbarschaftsstreite | het burenconflict, burenconflicten | grannbråket, grannbråken
appointment_slot | n | appointment slot | ميعاد في المصلحة | der Termin beim Amt | de afspraak bij de instantie | tiden hos myndigheten
form_field | n | form field | خانة في الاستمارة | das Formularfeld, Formularfelder | het formulierveld, formuliervelden | formulärfältet, formulärfälten
record | n | record | سجل | die Akte, Akten | het dossier, dossiers | akten, akterna
stamp | n | stamp | ختم | der Stempel, Stempel | de stempel, stempels | stämpeln, stämplarna
resident | n | resident | مقيم | der Einwohner, Einwohner | de inwoner, inwoners | invånaren, invånarna
subsidy | n | subsidy | دعم | die Beihilfe, Beihilfen | de toeslag, toeslagen | bidraget, bidragen
unemployment | n | unemployment | بطالة | die Arbeitslosigkeit | de werkloosheid | arbetslösheten
employment_office | n | employment office | مكتب العمل | das Arbeitsamt, Arbeitsämter | het arbeidsbureau, arbeidsbureaus | arbetsförmedlingen
benefit | n | benefit | إعانة | die Sozialhilfe | de bijstand | socialbidraget
pension | n | pension | معاش | die Rente, Renten | het pensioen, pensioenen | pensionen, pensionerna
family_allowance | n | child benefit | إعانة أطفال | das Kindergeld | de kinderbijslag | barnbidraget
application_status | n | application status | حالة الطلب | der Bearbeitungsstand | de status van de aanvraag | handläggningsstatus
processing_time | n | processing time | مدة المعالجة | die Bearbeitungszeit, Bearbeitungszeiten | de verwerkingstijd, verwerkingstijden | handläggningstiden
authority_letter | n | official letter | خطاب رسمي | das Behördenschreiben, Behördenschreiben | de overheidsbrief, overheidsbrieven | myndighetsbrevet, myndighetsbreven
signed_copy | n | signed copy | نسخة موقعة | die unterzeichnete Kopie | de ondertekende kopie | den signerade kopian
temporary | adj | temporary | مؤقت | vorläufig | voorlopig | tillfällig
valid | adj | valid | ساري | gültig | geldig | giltig
expired | adj | expired | منتهي | abgelaufen | verlopen | utgången
urgent | adj | urgent | مستعجل | dringend | dringend | brådskande
responsibility | n | responsibility | مسؤولية | die Zuständigkeit, Zuständigkeiten | de bevoegdheid, bevoegdheden | ansvarsområdet
ombudsman | n | ombudsman | جهة تظلم | die Ombudsstelle, Ombudsstellen | de ombudsdienst | ombudsmannen
registration_number | n | registration number | رقم قيد | die Aktenzeichen, Aktenzeichen | het dossiernummer, dossiernummers | diarienumret, diarienumren
opening_hours_office | n | office hours | مواعيد العمل | die Öffnungszeiten der Behörde | de openingstijden van de instantie | myndighetens öppettider
identity_check | n | identity check | تحقيق شخصية | die Identitätsprüfung, Identitätsprüfungen | de identiteitscontrole, identiteitscontroles | identitetskontrollen
power_of_attorney | n | power of attorney | توكيل | die Vollmacht, Vollmachten | de volmacht, volmachten | fullmakten, fullmakterna
inheritance | n | inheritance | ميراث | das Erbe | de erfenis, erfenissen | arvet
notary | n | notary | موثق | der Notar, Notare | de notaris, notarissen | notarien, notarierna
community | n | community | مجتمع محلي | die Gemeinde, Gemeinden | de gemeenschap, gemeenschappen | samfundet, samfunden
rights | n | rights | حقوق | die Rechte | de rechten | rättigheterna
charity | n | charity | جمعية خيرية | die Wohltätigkeit | het goede doel | välgörenheten
volunteer | n | volunteer | متطوع | der Freiwillige, Freiwilligen | de vrijwilliger, vrijwilligers | frivilliga, frivilliga
public | adj | public | عام | öffentlich | openbaar | offentlig
private | adj | private | خاص | privat | privé | privat
security | n | security | أمن | die Sicherheit | de veiligheid | säkerheten
safety | n | safety | سلامة | die Sicherheit am Arbeitsplatz | de veiligheid op het werk | säkerheten på jobbet
plastic | n | plastic | بلاستيك | der Kunststoff, Kunststoffe | het plastic | plasten
waste_n | n | waste | هدر | der Abfall | het afval | avfallet
website | n | website | موقع | die Webseite, Webseiten | de website, websites | webbplatsen, webbplatserna
link_n | n | link | لينك | der Link, Links | de link, links | länken, länkarna
online | adj | online | أونلاين | online | online | online
foreign | adj | foreign | أجنبي | ausländisch | buitenlands | utländsk
currency | n | currency | عملة | die Währung, Währungen | de munteenheid, munteenheden | valutan, valutorna
exchange_rate | n | exchange rate | سعر الصرف | der Wechselkurs, Wechselkurse | de wisselkoers, wisselkoersen | växelkursen, växelkurserna
tour_guide | n | tour guide | مرشد سياحي | der Reiseleiter, Reiseleiter | de gids, gidsen | reseledaren, reseledarna
""",
        "sentences": """
Please fill in the form. | من فضلك املا الاستمارة. | Bitte füllen Sie das Formular aus. | Vult u alstublieft het formulier in. | Var snäll och fyll i blanketten.
Can you tell me whether the office is open? | ممكن تقولي إذا كانت المصلحة فاتحة؟ | Können Sie mir sagen, ob das Amt geöffnet ist? | Kunt u me zeggen of het gemeentehuis open is? | Kan ni säga mig om myndigheten är öppen?
The form is signed here. | الاستمارة بتتمضي هنا. | Das Formular wird hier unterschrieben. | Het formulier wordt hier ondertekend. | Blanketten skrivs under här.
I don't know where I have to wait. | مش عارف لازم أستنى فين. | Ich weiß nicht, wo ich warten muss. | Ik weet niet waar ik moet wachten. | Jag vet inte var jag måste vänta.
I went to the public authority, took a waiting number and waited in the queue. | رحت المصلحة الحكومية وخدت رقم انتظار واستنيت في الطابور. | Ich bin zur Behörde gegangen, habe eine Wartenummer gezogen und in der Warteschlange gewartet. | Ik ging naar de overheidsdienst, nam een wachtnummer en wachtte in de wachtrij. | Jag gick till myndigheten, tog en könumer och väntade i kön.
Fill in the application form and sign it at the service desk. | املا استمارة الطلب ووقعها عند شباك الخدمة. | Füll das Antragsformular aus und unterschreib es am Schalter. | Vul het aanvraagformulier in en onderteken het bij het loket. | Fyll i ansökningsblanketten och skriv under vid disken.
You must enclose a photocopy of your identity card as proof. | لازم ترفق صورة من بطاقة الهوية كإثبات. | Du musst eine Kopie deines Personalausweises als Nachweis beilegen. | Je moet een kopie van je identiteitskaart als bewijs bijvoegen. | Du måste bifoga en kopia av ditt id-kort som bevis.
My residence permit is valid until March, and the extension costs a fee. | إقامتي سارية لحد مارس، والتمديد بفلوس. | Meine Aufenthaltsgenehmigung ist bis März gültig, und die Verlängerung kostet eine Gebühr. | Mijn verblijfsvergunning is geldig tot maart en de verlenging kost administratiekosten. | Mitt uppehållstillstånd är giltigt till mars och förlängningen kostar en avgift.
The deadline is Friday, and the processing time is six weeks. | آخر ميعاد الجمعة، ومدة المعالجة ست أسابيع. | Die Frist ist am Freitag, und die Bearbeitungszeit beträgt sechs Wochen. | De termijn is vrijdag en de verwerkingstijd is zes weken. | Tidsfristen är på fredag och handläggningstiden är sex veckor.
The rejection came with a decision letter, so I filed an objection. | الرفض جه مع قرار رسمي، فقدمت اعتراض. | Die Ablehnung kam mit einem Bescheid, deshalb habe ich Widerspruch eingelegt. | De afwijzing kwam met een beschikking, dus ik diende bezwaar in. | Avslaget kom med ett beslut, så jag överklagade.
At the police station I reported the theft and gave the officer my details. | في قسم الشرطة بلغت عن السرقة وديّت بياناتي للظابط. | Auf der Polizeiwache habe ich den Diebstahl angezeigt und dem Beamten meine Daten gegeben. | Op het politiebureau gaf ik de diefstal aan en gaf de ambtenaar mijn gegevens. | På polisstationen anmälde jag stölden och gav tjänstemannen mina uppgifter.
The witness described the accident, and the ambulance came in five minutes. | الشاهد وصف الحادثة والإسعاف جه في خمس دقايق. | Der Zeuge hat den Unfall beschrieben, und der Krankenwagen kam in fünf Minuten. | De getuige beschreef het ongeval en de ambulance kwam binnen vijf minuten. | Vittnet beskrev olyckan och ambulansen kom inom fem minuter.
I left my bag on the tram, so I asked at the lost property office. | سيبت شنطتي في الترام، فسألت في مكتب المفقودات. | Ich habe meine Tasche in der Straßenbahn liegen lassen, deshalb habe ich beim Fundbüro gefragt. | Ik liet mijn tas in de tram liggen, dus ik vroeg bij de balie gevonden voorwerpen. | Jag lämnade min väska på spårvagnen, så jag frågade på hittegodset.
The tax office sent a reminder letter because the tax return is overdue. | مصلحة الضرائب بعتت خطاب تنبيه لأن الإقرار الضريبي متأخر. | Das Finanzamt hat eine Mahnung geschickt, weil die Steuererklärung überfällig ist. | De belastingdienst stuurde een aanmaning omdat de belastingaangifte achterstallig is. | Skatteverket skickade en påminnelse eftersom deklarationen är försenad.
The town hall and the civil registry are in the same building. | مبنى المحافظة والسجل المدني في نفس العمارة. | Das Rathaus und das Standesamt sind im selben Gebäude. | Het stadhuis en de burgerlijke stand zijn in hetzelfde gebouw. | Stadshuset och folkbokföringen ligger i samma byggnad.
At border control they asked for my visa and the customs declaration. | في نقطة الحدود طلبوا الفيزا والإقرار الجمركي. | Bei der Grenzkontrolle haben sie mein Visum und die Zollerklärung verlangt. | Bij de grenscontrole vroegen ze naar mijn visum en de douaneaangifte. | Vid gränskontrollen frågade de efter mitt visum och tulldeklarationen.
I got a parking ticket, and my driving licence was in the vehicle papers. | خدت مخالفة انتظار، ورخصة السواقة كانت مع رخصة العربية. | Ich habe einen Strafzettel bekommen, und mein Führerschein lag bei den Fahrzeugscheinen. | Ik kreeg een parkeerbon en mijn rijbewijs lag bij de kentekenbewijzen. | Jag fick en parkeringsbot och mitt körkort låg bland registreringsbevisen.
Speeding is a ban in some streets, and the regulation is strict. | السرعة الزيادة ممنوعة في شوارع معينة، واللائحة صارمة. | Geschwindigkeitsüberschreitung ist in manchen Straßen verboten, und die Vorschrift ist streng. | Snelheidsovertreding is in sommige straten verboden en het voorschrift is streng. | Fortkörning är förbjudet på vissa gator och föreskriften är sträng.
The lawyer read the small print in the contract and asked for a certified translation. | المحامي قرا الشروط الصغيرة في العقد وطلب ترجمة معتمدة. | Der Anwalt hat das Kleingedruckte im Vertrag gelesen und eine beglaubigte Übersetzung verlangt. | De advocaat las de kleine lettertjes in het contract en vroeg een beëdigde vertaling. | Advokaten läste det finstilta i kontraktet och bad om en bestyrkt översättning.
You must submit the documents before the deadline and keep the acknowledgement of receipt. | لازم تقدم المستندات قبل آخر ميعاد وتحتفظ بإيصال الاستلام. | Du musst die Unterlagen vor der Frist einreichen und die Eingangsbestätigung aufbewahren. | Je moet de documenten voor de termijn indienen en de ontvangstbevestiging bewaren. | Du måste lämna in handlingarna före tidsfristen och spara mottagningsbeviset.
""",
        "grammar": {
            "de": G(("Indirect questions with ob, wo; passive (intro)", "الأسئلة غير المباشرة بـ ob وwo؛ المبني للمجهول"),
                    ("A yes/no question inside a sentence starts with ob, and the verb goes to the end: Können Sie mir sagen, ob das Amt geöffnet ist? With a question word: Ich weiß nicht, wo ich warten muss.\n\nPresent passive = werden + participle: Das Formular wird hier unterschrieben. Die Formulare werden geprüft.",
                     "سؤال الإجابة عليه أيوه/لأ لما يبقى جوه جملة بيبدأ بـ ob والفعل بيروح للآخر: Können Sie mir sagen, ob das Amt geöffnet ist? ومع أداة سؤال: Ich weiß nicht, wo ich warten muss.\n\nالمبني للمجهول في المضارع = werden + اسم المفعول: Das Formular wird hier unterschrieben. Die Formulare werden geprüft."),
                    [("Wissen Sie, ___ das Amt offen ist?", "ob", "ob"), ("Ich weiß nicht, wo ich warten ___.", "muss", "müssen"),
                     ("Das Formular ___ hier unterschrieben.", "wird", "werden"), ("Bitte füllen Sie das Formular ___.", "aus", "ausfüllen")]),
            "nl": G(("of in indirect questions; passive with worden", "of في الأسئلة غير المباشرة؛ المجهول بـ worden"),
                    ("Indirect yes/no questions use of (not als!): Kunt u me zeggen of het gemeentehuis open is? The verb goes to the end: Ik weet niet waar ik moet wachten.\n\nPresent passive: worden + participle: Het formulier wordt hier ondertekend. De documenten worden gecontroleerd.\n\ninvullen splits: Vult u het formulier in.",
                     "الأسئلة غير المباشرة أيوه/لأ بـ of (مش als!): Kunt u me zeggen of het gemeentehuis open is? والفعل بيروح للآخر: Ik weet niet waar ik moet wachten.\n\nالمجهول في المضارع: worden + اسم المفعول: Het formulier wordt hier ondertekend. De documenten worden gecontroleerd.\n\ninvullen بينفصل: Vult u het formulier in."),
                    [("Weet u ___ het open is?", "of", "of"), ("Het formulier ___ hier ondertekend.", "wordt", "worden"),
                     ("Vult u het formulier ___.", "in", "invullen"), ("Ik weet niet waar ik ___ wachten.", "moet", "moeten")]),
            "sv": {"title": ("Indirect questions and the -s passive", "السؤال غير المباشر والمبني للمجهول بـ ‎-s"),
 "text": ("Indirect yes/no questions use om: Kan ni säga mig om myndigheten är öppen? With question words keep the word: Jag vet inte var jag måste vänta. inte goes before the verb: Jag vet inte om han inte kommer.\n\nPassive: add -s to the verb: Blanketten skrivs under här (is signed). Det talas svenska här.\n\nPolite request: Var snäll och fyll i blanketten.",
          "السؤال غير المباشر أيوه/لأ بـ om: Kan ni säga mig om myndigheten är öppen? (ممكن تقولي لو المصلحة فاتحة؟) ومع أدوات السؤال خليها: Jag vet inte var jag måste vänta. وinte بتيجي قبل الفعل.\n\nالمبني للمجهول: زوّد ‎-s للفعل: Blanketten skrivs under här (الاستمارة بتتمضي هنا). Det talas svenska här (هنا بيتكلموا سويدي).\n\nالطلب المؤدب: Var snäll och fyll i blanketten (لو سمحت املا الاستمارة)."),
 "exercises": [("Kan ni säga mig ___ kontoret är öppet? (whether)", "om", "om"), ("Blanketten ___ under här. (skriva, passive)", "skrivs", "skriva"),
               ("Jag vet inte ___ jag måste vänta. (where)", "var", "var"), ("Var snäll och ___ i blanketten. (fylla)", "fyll", "fylla")]},
        },
        "text": {
            "slug": 'at_the_office',
            "title": {
                'de': 'Ein Tag beim Amt',
                'nl': 'Een dag bij de instantie',
                'sv': 'En dag hos myndigheten',
            },
            "body": {
                'de': 'Am Montag bin ich früh zum Amt gegangen, weil ich einen neuen Ausweis brauchte. Vor der Tür stand eine lange Schlange. Ich habe eine Wartenummer gezogen und im Wartezimmer eine halbe Stunde gewartet. Die Beamtin war freundlich, aber sie hat gesagt: Sie brauchen noch eine Kopie und ein Foto. Zum Glück hatte ich alles dabei. Ich habe das Formular ausgefüllt, unterschrieben und die Gebühr bezahlt. Die Bearbeitung dauert zwei Wochen. Wenn der Bescheid kommt, muss ich ihn abholen und gut aufbewahren, denn ohne diesen Nachweis kann ich nichts anderes beantragen.',
                'nl': 'Op maandag ben ik vroeg naar de instantie gegaan omdat ik een nieuwe identiteitskaart nodig had. Voor de deur stond een lange rij. Ik nam een wachtnummer en wachtte een half uur in de wachtkamer. De ambtenaar was vriendelijk, maar ze zei: u hebt nog een kopie en een foto nodig. Gelukkig had ik alles bij me. Ik heb het formulier ingevuld, ondertekend en de administratiekosten betaald. De verwerking duurt twee weken. Als de beschikking komt, moet ik die ophalen en goed bewaren, want zonder dat bewijs kan ik niets anders aanvragen.',
                'sv': 'På måndagen gick jag tidigt till myndigheten eftersom jag behövde ett nytt id-kort. Framför dörren stod en lång kö. Jag tog en könumer och väntade en halvtimme i väntrummet. Tjänstemannen var vänlig men hon sa: du behöver en kopia och ett foto till. Lyckligtvis hade jag allt med mig. Jag fyllde i blanketten, skrev under och betalade avgiften. Handläggningen tar två veckor. När beslutet kommer måste jag hämta det och förvara det väl, för utan det beviset kan jag inte ansöka om något annat.',
            },
            "en": 'On Monday I went to the authority early because I needed a new identity card. There was a long queue in front of the door. I took a waiting number and waited half an hour in the waiting room. The official was friendly, but she said: you still need a copy and a photo. Luckily I had everything with me. I filled in the form, signed it and paid the fee. Processing takes two weeks. When the decision comes, I have to collect it and keep it safe, because without that proof I cannot apply for anything else.',
            "ar": 'يوم الاتنين رحت المصلحة بدري عشان كنت محتاج بطاقة هوية جديدة. كان في طابور طويل قدام الباب. خدت رقم انتظار واستنيت نص ساعة في قاعة الانتظار. الموظفة كانت لطيفة، بس قالت لي: لسه محتاج صورة ونسخة. لحسن الحظ كان معايا كل حاجة. ملايت الاستمارة ووقّعتها ودفعت الرسوم. المعالجة بتاخد أسبوعين. لما القرار يجي لازم أستلمه وأحفظه كويس، لأن من غير الإثبات ده مش هقدر أقدم على أي حاجة تانية.',
            "glossary": [],
            "questions": {
                'de': [
                    ('Warum ist der Erzähler zum Amt gegangen?', ['Für einen neuen Ausweis', 'Für einen Termin beim Arzt', 'Für eine Wohnung'], 0),
                    ('Wie lange hat er gewartet?', ['Zehn Minuten', 'Eine halbe Stunde', 'Zwei Stunden'], 1),
                    ('Wie lange dauert die Bearbeitung?', ['Zwei Tage', 'Zwei Wochen', 'Zwei Monate'], 1),
                ],
                'nl': [
                    ('Waarom ging de verteller naar de instantie?', ['Voor een nieuwe identiteitskaart', 'Voor een doktersafspraak', 'Voor een woning'], 0),
                    ('Hoe lang heeft hij gewacht?', ['Tien minuten', 'Een half uur', 'Twee uur'], 1),
                    ('Hoe lang duurt de verwerking?', ['Twee dagen', 'Twee weken', 'Twee maanden'], 1),
                ],
                'sv': [
                    ('Varför gick berättaren till myndigheten?', ['För ett nytt id-kort', 'För en läkartid', 'För en bostad'], 0),
                    ('Hur länge väntade han?', ['Tio minuter', 'En halvtimme', 'Två timmar'], 1),
                    ('Hur länge tar handläggningen?', ['Två dagar', 'Två veckor', 'Två månader'], 1),
                ],
            },
        },
    },
    {
        "key": "u11",
        "write_en": "your favourite celebration and how you celebrate it",
        "write_ar": "أحب مناسبة ليك وبتحتفل بيها إزاي",
        "words": """
birthday | n | birthday | عيد ميلاد | der Geburtstag, Geburtstage | de verjaardag, verjaardagen | en födelsedag, födelsedagar
celebrate | v | to celebrate | يحتفل | feiern | vieren | fira
present | n | present, gift | هدية | das Geschenk, Geschenke | het cadeau, cadeaus | en present, presenter
congratulate | v | to congratulate | يهنّي | gratulieren | feliciteren | gratulera
wedding | n | wedding | فرح | die Hochzeit, Hochzeiten | de bruiloft, bruiloften | ett bröllop, bröllop
holiday_feast | n | festival, (religious) holiday | عيد | das Fest, Feste | het feest, feesten | en fest, fester
guest | n | guest | ضيف | der Gast, Gäste | de gast, gasten | en gäst, gäster
cake | n | cake | تورتة، كيكة | der Kuchen, Kuchen | de taart, taarten | en tårta, tårtor
date_day | n | date | تاريخ | das Datum, Daten | de datum, data | ett datum, datum
first | adj | first | أول | erste | eerste | första
when_once | conj | when (one time, past) | لما (مرة في الماضي) | als | toen | när
wedding | n | wedding | فرح | die Hochzeit, Hochzeiten | de bruiloft, bruiloften | bröllopet, bröllopen
bride | n | bride | عروسة | die Braut, Bräute | de bruid, bruiden | bruden, bruderna
groom | n | groom | عريس | der Bräutigam, Bräutigame | de bruidegom, bruidegoms | brudgummen, brudgummarna
engagement | n | engagement | خطوبة | die Verlobung, Verlobungen | de verloving, verlovingen | förlovningen, förlovningarna
anniversary | n | anniversary | عيد جواز | der Jahrestag, Jahrestage | de huwelijksdag? de jubileumdag | årsdagen, årsdagarna
guest_list | n | guest list | قائمة المعازيم | die Gästeliste, Gästelisten | de gastenlijst, gastenlijsten | gästlistan, gästlistorna
invitation_card | n | invitation card | كارت عزومة | die Einladungskarte, Einladungskarten | de uitnodigingskaart, uitnodigingskaarten | inbjudningskortet, inbjudningskorten
ceremony | n | ceremony | حفل | die Zeremonie, Zeremonien | de ceremonie, ceremonies | ceremonin, ceremonierna
vows | n | wedding vows | عهود الجواز | das Eheversprechen, Eheversprechen | de huwelijksbelofte, huwelijksbeloften | äktenskapslöftet, äktenskapslöftena
honeymoon | n | honeymoon | شهر عسل | die Flitterwochen | de huwelijksreis, huwelijksreizen | smekmånaden, smekmånaderna
reception_party | n | reception | حفل استقبال | der Empfang, Empfänge | de receptie, recepties | mottagningen, mottagningarna
banquet | n | banquet | مأدبة | das Bankett, Bankette | het banket, banketten | banketten, banketterna
dance_v | v | to dance | يرقص | tanzen | dansen | dansa
band_music | n | band | فرقة موسيقى | die Kapelle, Kapellen | de muziekband, muziekbands | bandet, banden
decoration | n | decoration | زينة | die Dekoration, Dekorationen | de versiering, versieringen | dekorationen, dekorationerna
balloon | n | balloon | بالونة | der Luftballon, Luftballons | de ballon, ballonnen | ballongen, ballongerna
garland | n | garland | زينة ورق | die Girlande, Girlanden | de slinger, slingers | girlangen, girlangerna
gift | n | gift | هدية | das Geschenk, Geschenke | het cadeau, cadeaus | presenten, presenterna
thank_you_card | n | thank-you card | كارت شكر | die Dankeskarte, Dankeskarten | de bedankkaart, bedankkaarten | tackkortet, tackkorten
toast_n | n | toast | نخب | der Trinkspruch, Trinksprüche | de heildronk, heildronken | skålen, skålarna
champagne | n | champagne | شامبانيا | der Sekt, Sekte | de champagne | champagnen
confetti | n | confetti | قصاصات ملونة | das Konfetti | het confetti | konfettin
carnival | n | carnival | كرنفال | der Karneval | het carnaval | karnevalen
costume | n | costume | زى تنكري | das Kostüm, Kostüme | het kostuum, kostuums | kostymen, kostymerna
mask | n | mask | قناع | die Maske, Masken | het masker, maskers | masken, maskerna
new_year | n | new year | رأس السنة | das Neujahr | het nieuwe jaar | nyåret
new_years_eve | n | New Year's Eve | ليلة رأس السنة | der Silvesterabend, Silvesterabende | de oudejaarsavond, oudejaarsavonden | nyårsafton, nyårsaftnar
countdown | n | countdown | عد تنازلي | der Countdown, Countdowns | het aftellen | nedräkningen, nedräkningarna
midnight | n | midnight | نص الليل | die Mitternacht | de middernacht | midnatt
resolution | n | resolution | قرار السنة الجديدة | der Vorsatz, Vorsätze | het voornemen, voornemens | nyårslöftet, nyårslöftena
public_holiday | n | public holiday | عطلة رسمية | der Feiertag, Feiertage | de feestdag, feestdagen | helgdagen, helgdagarna
religious | adj | religious | ديني | religiös | religieus | religiös
mosque | n | mosque | جامع | die Moschee, Moscheen | de moskee, moskeeën | moskén, moskéerna
church | n | church | كنيسة | die Kirche, Kirchen | de kerk, kerken | kyrkan, kyrkorna
prayer | n | prayer | صلاة | das Gebet, Gebete | het gebed, gebeden | bönen, bönerna
greeting_card | n | greeting card | كارت معايدة | die Grußkarte, Grußkarten | de wenskaart, wenskaarten | gratulationskortet, gratulationskorten
congratulate | v | to congratulate | يبارك | gratulieren | feliciteren | gratulera
celebrate | v | to celebrate | يحتفل | feiern | vieren | fira
cheers | interj | cheers | في صحتك | prost | proost | skål
honour | v | to honour | يكرم | ehren | eren | hedra
memorial | n | memorial | نصب تذكاري | die Gedenkstätte, Gedenkstätten | het gedenkteken, gedenktekens | minnesmärket, minnesmärkena
funeral | n | funeral | جنازة | die Beerdigung, Beerdigungen | de begrafenis, begrafenissen | begravningen, begravningarna
condolence | n | condolence | تعزية | das Beileid | de deelneming, deelnemingen | kondoleansen, kondoleanserna
mourning | n | mourning | حداد | die Trauer | de rouw | sorgen
remembrance | n | remembrance | ذكرى | das Gedenken | de herdenking, herdenkingen | minnet, minnena
national_day | n | national day | العيد القومي | der Nationalfeiertag, Nationalfeiertage | de nationale feestdag | nationaldagen, nationaldagarna
independence | n | independence | استقلال | die Unabhängigkeit | de onafhankelijkheid | självständigheten
flag | n | flag | علم | die Flagge, Flaggen | de vlag, vlaggen | flaggan, flaggorna
anthem | n | national anthem | نشيد وطني | die Hymne, Hymnen | het volkslied, volksliederen | nationalsången, nationalsångerna
ribbon | n | ribbon | شريط | das Band, Bänder | het lint, linten | bandet, banden
opening_ceremony | n | opening ceremony | حفل افتتاح | die Eröffnungsfeier, Eröffnungsfeiern | de openingsplechtigheid | öppningsceremonin
silver_wedding | n | silver wedding | يوبيل فضي | die Silberhochzeit, Silberhochzeiten | het zilveren huwelijk | silverbröllopet
family_gathering | n | family gathering | لمّة عيلة | das Familientreffen, Familientreffen | de familiebijeenkomst? de familiereünie | familjesammankomsten
reunion | n | reunion | لقاء بعد غياب | das Wiedersehen, Wiedersehen | de reünie, reünies | återföreningen, återföreningarna
photo_album | n | photo album | ألبوم صور | das Fotoalbum, Fotoalben | het fotoalbum, fotoalbums | fotoalbumet, fotoalbumen
keepsake | n | keepsake | تذكار | das Andenken, Andenken | het aandenken, aandenkens | minnessaken, minnessakerna
fireworks_show | n | fireworks show | عرض ألعاب نارية | das Feuerwerk am Fest | de vuurwerkshow, vuurwerkshows | fyrverkerishowen
parade | n | parade | استعراض | der Festzug, Festzüge | de stoet, stoeten | paraden, paraderna
street_festival | n | street festival | مهرجان في الشارع | das Straßenfest, Straßenfeste | het straatfeest, straatfeesten | gatufesten, gatufesterna
ticket_invite | n | entrance ticket | تذكرة دخول | die Eintrittskarte, Eintrittskarten | het toegangsbewijs, toegangsbewijzen | inträdesbiljetten
speech_short | n | short speech | كلمة قصيرة | die Ansprache, Ansprachen | het korte toespraakje | talet, talen
applause | n | applause | تصفيق | der Applaus | het applaus | applåderna
surprise | n | surprise | مفاجأة | die Überraschung, Überraschungen | de verrassing, verrassingen | överraskningen, överraskningarna
candle_light | n | candlelight | نور شمعة | das Kerzenlicht | het kaarslicht | levande ljus
festive | adj | festive | احتفالي | festlich | feestelijk | festlig
joyful | adj | joyful | مبسوط | fröhlich | vrolijk | glädjefylld
gathering | n | gathering | تجمع | die Zusammenkunft, Zusammenkünfte | de bijeenkomst, bijeenkomsten | sammankomsten, sammankomsterna
host_v | v | to host | يستضيف | ausrichten | organiseren | stå värd för
attend | v | to attend | يحضر | teilnehmen | bijwonen | delta
celebrate_mass | n | festive service | قداس العيد | der Festgottesdienst, Festgottesdienste | de feestdienst, feestdiensten | högtidsgudstjänsten
sweets_plate | n | plate of sweets | طبق حلويات | die Süßigkeitenschale, Süßigkeitenschalen | de schaal met snoep | fatet med godsaker
tea_glass | n | glass of tea | كباية شاي | das Teeglas, Teegläser | het theeglas, theeglazen | teglaset, teglasen
visit_relatives | v | to visit relatives | يزور الأهل | die Verwandten besuchen | de familie bezoeken | hälsa på släktingarna
blessing | n | blessing | بركة | der Segen | de zegen | välsignelsen
good_wish | n | good wish | أمنية حلوة | der Glückwunsch, Glückwünsche | de gelukwens, gelukwensen | lyckönskningen
office_desk | n | desk | مكتب | der Schreibtisch, Schreibtische | het bureau, bureaus | skrivbordet, skrivborden
meeting_room | n | meeting room | قاعة اجتماعات | der Besprechungsraum, Besprechungsräume | de vergaderruimte, vergaderruimtes | mötesrummet, mötesrummen
shift_work | n | shift | وردية | die Schicht, Schichten | de dienst, diensten | skiftet, skiften
overtime | n | overtime | ساعات إضافية | die Überstunden | het overwerk | övertiden
salary | n | salary | مرتب | das Gehalt, Gehälter | het salaris, salarissen | lönen, lönerna
employee | n | employee | موظف | der Arbeitnehmer, Arbeitnehmer | de werknemer, werknemers | den anställde, de anställda
training_course | n | training course | كورس تدريبي | die Schulung, Schulungen | de training, trainingen | utbildningen, utbildningarna
dismissal | n | dismissal | فصل من العمل | die Kündigung, Kündigungen | het ontslag, ontslagen | uppsägningen, uppsägningarna
resign | v | to resign | يستقيل | kündigen | ontslag nemen | säga upp sig
retire | v | to retire | يتقاعد | in Rente gehen | met pensioen gaan | gå i pension
internship | n | internship | تدريب في شركة | das Praktikum, Praktika | de stage, stages | praktiken, praktikerna
order_number | n | order number | رقم الطلب | die Bestellnummer, Bestellnummern | het bestelnummer, bestelnummers | ordernumret, ordernumren
delivery_time | n | delivery time | ميعاد التوصيل | die Lieferzeit, Lieferzeiten | de levertijd, levertijden | leveranstiden
return_item | v | to return an item | يرجّع حاجة | zurückgeben | terugbrengen | lämna tillbaka
refund | n | refund | استرداد فلوس | die Rückerstattung, Rückerstattungen | de terugbetaling, terugbetalingen | återbetalningen
guarantee | n | guarantee | ضمان | die Garantie, Garantien | de garantie, garanties | garantin, garantierna
warranty_card | n | warranty card | كارت ضمان | der Garantieschein, Garantiescheine | het garantiebewijs, garantiebewijzen | garantibeviset
complaint_letter | n | written complaint | شكوى مكتوبة | die Reklamation, Reklamationen | de reclamatie, reclamaties | reklamationen
appointment_doctor | n | doctor's appointment | ميعاد عند الدكتور | der Arzttermin, Arzttermine | de doktersafspraak, doktersafspraken | läkartiden, läkartiderna
symptom | n | symptom | عرض مرضي | das Symptom, Symptome | het symptoom, symptomen | symtomet, symtomen
fever | n | fever | حرارة | das Fieber | de koorts | febern
cough | n | cough | كحة | der Husten | de hoest | hostan
headache | n | headache | صداع | die Kopfschmerzen | de hoofdpijn | huvudvärken
painkiller | n | painkiller | مسكن | das Schmerzmittel, Schmerzmittel | het pijnstillend middel | smärtstillande
pharmacy | n | pharmacy | صيدلية | die Apotheke, Apotheken | de apotheek, apotheken | apoteket, apoteken
recovery | n | recovery | شفا | die Genesung | het herstel | tillfrisknandet
injury | n | injury | إصابة | die Verletzung, Verletzungen | de verwonding, verwondingen | skadan, skadorna
allergy | n | allergy | حساسية | die Allergie, Allergien | de allergie, allergieën | allergin, allergierna
diet | n | diet | نظام أكل | die Ernährung | het dieet, diëten | kosten, kosterna
fitness | n | fitness | لياقة | die Fitness | de conditie | konditionen
mood | n | mood | مزاج | die Stimmung, Stimmungen | het humeur | humöret
worry_v | v | to worry | يقلق | sich sorgen | zich zorgen maken | oroa sig
advice | n | advice | نصيحة | der Rat | het advies, adviezen | rådet, råden
chance | n | chance | فرصة | die Chance, Chancen | de kans, kansen | chansen, chanserna
mistake | n | mistake | غلطة | der Fehler, Fehler | de fout, fouten | misstaget, misstagen
success | n | success | نجاح | der Erfolg, Erfolge | het succes, successen | framgången, framgångarna
failure | n | failure | فشل | der Misserfolg, Misserfolge | de mislukking, mislukkingen | misslyckandet
goal | n | goal | هدف | das Ziel, Ziele | het doel, doelen | målet, målen
practise | v | to practise | يتمرن | üben | oefenen | öva
suggest | v | to suggest | يقترح | vorschlagen | voorstellen | föreslå
promise_v | v | to promise | يوعد | versprechen | beloven | lova
apologise | v | to apologise | يعتذر | sich entschuldigen | zich verontschuldigen | be om ursäkt
thank_v | v | to thank | يشكر | danken | bedanken | tacka
invite_v | v | to invite | يعزم | einladen | uitnodigen | bjuda in
remind | v | to remind | يفكّر | erinnern | herinneren | påminna
news_item | n | news item | خبر | die Nachricht, Nachrichten | het nieuwsbericht, nieuwsberichten | nyheten, nyheterna
newspaper_article | n | newspaper article | مقال في الجورنال | der Zeitungsartikel, Zeitungsartikel | het krantenartikel, krantenartikelen | tidningsartikeln
advertisement | n | advertisement | إعلان | die Werbung, Werbungen | de advertentie, advertenties | annonsen, annonserna
subscription | n | subscription | اشتراك | das Abonnement, Abonnements | het abonnement, abonnementen | prenumerationen
screen | n | screen | شاشة | der Bildschirm, Bildschirme | het scherm, schermen | skärmen, skärmarna
charger | n | charger | شاحن | das Ladegerät, Ladegeräte | de oplader, opladers | laddaren, laddarna
battery | n | battery | بطارية | der Akku, Akkus | de batterij, batterijen | batteriet, batterierna
update_v | v | to update | يحدّث | aktualisieren | bijwerken | uppdatera
upload_v | v | to upload | يرفع | hochladen | uploaden | ladda upp
attachment_file | n | attachment | مرفق | der Anhang, Anhänge | de bijlage, bijlagen | bilagan, bilagorna
folder | n | folder | فولدر | der Ordner, Ordner | de map, mappen | mappen, mapparna
printer | n | printer | طابعة | der Drucker, Drucker | de printer, printers | skrivaren, skrivarna
wifi_network | n | wifi network | شبكة واي فاي | das WLAN | het wifinetwerk | wifinätverket
weather_forecast | n | weather forecast | توقعات الجو | die Wettervorhersage, Wettervorhersagen | de weersverwachting, weersverwachtingen | väderprognosen
temperature | n | temperature | درجة الحرارة | die Temperatur, Temperaturen | de temperatuur, temperaturen | temperaturen, temperaturerna
storm | n | storm | عاصفة | der Sturm, Stürme | de storm, stormen | stormen, stormarna
flood | n | flood | سيل | die Überschwemmung, Überschwemmungen | de overstroming, overstromingen | översvämningen
drought | n | drought | جفاف | die Dürre, Dürren | de droogte | torkan
recycling | n | recycling | إعادة تدوير | das Recycling | de recycling | återvinningen
electricity | n | electricity | كهرباء | der Strom | de elektriciteit | elen
heating | n | heating | تدفئة | die Heizung, Heizungen | de verwarming, verwarmingen | värmen
repair_v | v | to repair | يصلّح | reparieren | repareren | reparera
plumber | n | plumber | سباك | der Klempner, Klempner | de loodgieter, loodgieters | rörmokaren, rörmokarna
leak | n | leak | تسريب | das Leck, Lecks | de lekkage, lekkages | läckan, läckorna
furniture | n | furniture | أثاث | die Möbel | het meubilair | möblerna
shelf | n | shelf | رف | das Regal, Regale | de plank, planken | hyllan, hyllorna
curtain | n | curtain | ستارة | der Vorhang, Vorhänge | het gordijn, gordijnen | gardinen, gardinerna
carpet | n | carpet | سجادة | der Teppich, Teppiche | het tapijt, tapijten | mattan, mattorna
rent | n | rent | إيجار | die Miete, Mieten | de huur | hyran, hyrorna
landlord | n | landlord | صاحب البيت | der Vermieter, Vermieter | de verhuurder, verhuurders | hyresvärden, hyresvärdarna
tenant | n | tenant | مستأجر | der Mieter, Mieter | de huurder, huurders | hyresgästen, hyresgästerna
move_house | v | to move house | ينقل سكنه | umziehen | verhuizen | flytta
neighbour | n | neighbour | جار | der Nachbar, Nachbarn | de buur, buren | grannen, grannarna
district | n | district | حي | der Stadtteil, Stadtteile | de wijk, wijken | stadsdelen, stadsdelarna
suburb | n | suburb | ضاحية | der Vorort, Vororte | de buitenwijk, buitenwijken | förorten, förorterna
pavement | n | pavement | رصيف | der Bürgersteig, Bürgersteige | het trottoir, trottoirs | trottoaren, trottoarerna
crossroads | n | crossroads | تقاطع | die Kreuzung, Kreuzungen | de kruising, kruisingen | korsningen, korsningarna
traffic_light | n | traffic light | إشارة مرور | die Ampel, Ampeln | het verkeerslicht, verkeerslichten | trafikljuset, trafikljusen
rush_hour | n | rush hour | وقت الزحمة | die Hauptverkehrszeit, Hauptverkehrszeiten | de spits, spitsen | rusningstiden
detour | n | detour | تحويلة | die Umleitung, Umleitungen | de omleiding, omleidingen | omledningen, omledningarna
fare | n | fare | تذكرة مواصلات | der Fahrpreis, Fahrpreise | de ritprijs, ritprijzen | biljettpriset, biljettpriserna
platform_train | n | platform | رصيف القطر | der Bahnsteig, Bahnsteige | het perron, perrons | perrongen, perrongerna
timetable | n | timetable | جدول مواعيد | der Fahrplan, Fahrpläne | de dienstregeling, dienstregelingen | tidtabellen, tidtabellerna
compensation | n | compensation | تعويض | die Entschädigung, Entschädigungen | de compensatie, compensaties | ersättningen, ersättningarna
believe | v | to believe | يعتقد | glauben | geloven | tro
doubt | n | doubt | شك | der Zweifel, Zweifel | de twijfel, twijfels | tvivlet, tvivlen
wish_v | v | to wish | يتمنى | sich wünschen | wensen | önska
prefer | v | to prefer | يفضّل | bevorzugen | verkiezen | föredra
seem | v | to seem | يبان | scheinen | lijken | verka
possible | adj | possible | ممكن | möglich | mogelijk | möjlig
impossible | adj | impossible | مستحيل | unmöglich | onmogelijk | omöjlig
necessary | adj | necessary | ضروري | nötig | nodig | nödvändig
useful | adj | useful | مفيد | nützlich | nuttig | användbar
useless | adj | useless | مش مفيد | nutzlos | nutteloos | onyttig
strange | adj | strange | غريب | seltsam | vreemd | konstig
unusual | adj | unusual | مش عادي | ungewöhnlich | ongewoon | ovanlig
obvious | adj | obvious | واضح | offensichtlich | duidelijk | uppenbar
complicated | adj | complicated | معقد | kompliziert | ingewikkeld | komplicerad
suddenly | adv | suddenly | فجأة | plötzlich | plotseling | plötsligt
finally | adv | finally | في الآخر | endlich | eindelijk | äntligen
meanwhile | adv | meanwhile | في نفس الوقت | inzwischen | ondertussen | under tiden
luckily | adv | luckily | لحسن الحظ | zum Glück | gelukkig | lyckligtvis
unfortunately | adv | unfortunately | للأسف | leider | helaas | tyvärr
instead | adv | instead | بدل كده | stattdessen | in plaats daarvan | i stället
actually | adv | actually | في الحقيقة | eigentlich | eigenlijk | egentligen
especially | adv | especially | خصوصا | besonders | vooral | särskilt
however | adv | however | بس | jedoch | echter | dock
therefore | adv | therefore | عشان كده | deshalb | daarom | därför
excited | adj | excited | متحمس | aufgeregt | opgewonden | upphetsad
disappointed | adj | disappointed | مخذول | enttäuscht | teleurgesteld | besviken
surprised | adj | surprised | متفاجئ | überrascht | verrast | förvånad
worried | adj | worried | قلقان | besorgt | bezorgd | orolig
relieved | adj | relieved | مرتاح | erleichtert | opgelucht | lättad
confused | adj | confused | مشوش | verwirrt | in de war | förvirrad
annoyed | adj | annoyed | متضايق | verärgert | geïrriteerd | irriterad
proud_of | adj | proud of | فخور بـ | stolz auf | trots op | stolt över
reason | n | reason | سبب | der Grund, Gründe | de reden, redenen | orsaken, orsakerna
cause | n | cause | سبب رئيسي | die Ursache, Ursachen | de oorzaak, oorzaken | orsaken
effect | n | effect | تأثير | die Wirkung, Wirkungen | het effect, effecten | effekten, effekterna
difference | n | difference | فرق | der Unterschied, Unterschiede | het verschil, verschillen | skillnaden, skillnaderna
similarity | n | similarity | شبه | die Ähnlichkeit, Ähnlichkeiten | de gelijkenis, gelijkenissen | likheten, likheterna
solution | n | solution | حل | die Lösung, Lösungen | de oplossing, oplossingen | lösningen, lösningarna
problem_solve | v | to solve | يحل | lösen | oplossen | lösa
compare | v | to compare | يقارن | vergleichen | vergelijken | jämföra
accept | v | to accept | يقبل | annehmen | accepteren | acceptera
allow | v | to allow | يسمح | erlauben | toestaan | tillåta
forbid | v | to forbid | يمنع | verbieten | verbieden | förbjuda
demand_v | v | to demand | يطالب | verlangen | eisen | kräva
insist | v | to insist | يصر | bestehen auf | erop staan | insistera
admit | v | to admit | يعترف | zugeben | toegeven | erkänna
deny | v | to deny | ينكر | leugnen | ontkennen | förneka
warn | v | to warn | يحذر | warnen | waarschuwen | varna
encourage | v | to encourage | يشجع | ermutigen | aanmoedigen | uppmuntra
praise | v | to praise | يمدح | loben | prijzen | berömma
blame | v | to blame | يلوم | beschuldigen | de schuld geven | skylla på
""",
        "sentences": """
My birthday is on the third of May. | عيد ميلادي يوم تلاتة مايو. | Mein Geburtstag ist am dritten Mai. | Mijn verjaardag is op drie mei. | Min födelsedag är den tredje maj.
When I was twenty, we celebrated a big party. | لما كان عندي عشرين سنة، عملنا حفلة كبيرة. | Als ich zwanzig war, haben wir eine große Party gefeiert. | Toen ik twintig was, hebben we een groot feest gevierd. | När jag fyllde tjugo firade vi med en stor fest.
Congratulations on your wedding! | مبروك على الفرح! | Ich gratuliere dir zur Hochzeit! | Gefeliciteerd met je bruiloft! | Grattis till bröllopet!
The guests bring presents. | الضيوف بيجيبوا هدايا. | Die Gäste bringen Geschenke mit. | De gasten nemen cadeaus mee. | Gästerna har med sig presenter.
My desk is in the meeting room, and the shift starts at eight. | مكتبي في قاعة الاجتماعات، والوردية بتبدأ الساعة تمانية. | Mein Schreibtisch ist im Besprechungsraum, und die Schicht beginnt um acht. | Mijn bureau staat in de vergaderruimte en de dienst begint om acht. | Mitt skrivbord står i mötesrummet och skiftet börjar klockan åtta.
The salary is good, but the overtime is a lot. | المرتب كويس، بس الساعات الإضافية كتير. | Das Gehalt ist gut, aber die Überstunden sind viel. | Het salaris is goed, maar het overwerk is veel. | Lönen är bra men övertiden är mycket.
The employer asked for my CV and invited me to a job interview. | صاحب العمل طلب السيرة الذاتية وعزمني لمقابلة عمل. | Der Arbeitgeber hat meinen Lebenslauf verlangt und mich zum Vorstellungsgespräch eingeladen. | De werkgever vroeg mijn cv en nodigde me uit voor een sollicitatiegesprek. | Arbetsgivaren bad om mitt cv och bjöd in mig till en anställningsintervju.
After the training course I got a promotion and a new contract. | بعد الكورس التدريبي أخدت ترقية وعقد جديد. | Nach der Schulung habe ich eine Beförderung und einen neuen Vertrag bekommen. | Na de training kreeg ik promotie en een nieuw contract. | Efter utbildningen fick jag befordran och ett nytt kontrakt.
I returned the item and asked for a refund, but the guarantee had expired. | رجّعت الحاجة وطلبت استرداد الفلوس، بس الضمان كان خلص. | Ich habe den Artikel zurückgegeben und eine Rückerstattung verlangt, aber die Garantie war abgelaufen. | Ik bracht het artikel terug en vroeg een terugbetaling, maar de garantie was verlopen. | Jag lämnade tillbaka varan och bad om återbetalning men garantin hade gått ut.
I have a doctor's appointment because of fever, a cough and a headache. | عندي ميعاد عند الدكتور بسبب حرارة وكحة وصداع. | Ich habe einen Arzttermin wegen Fieber, Husten und Kopfschmerzen. | Ik heb een doktersafspraak vanwege koorts, hoest en hoofdpijn. | Jag har en läkartid på grund av feber, hosta och huvudvärk.
The prescription is at the pharmacy, and the treatment takes a week. | الروشتة في الصيدلية، والعلاج بياخد أسبوع. | Das Arzneimittelrezept liegt in der Apotheke, und die Behandlung dauert eine Woche. | Het doktersrecept ligt bij de apotheek en de behandeling duurt een week. | Läkemedelsreceptet finns på apoteket och behandlingen tar en vecka.
My allergy is a problem, so I changed my diet and started a fitness course. | الحساسية عندي مشكلة، فغيرت نظام أكلي وبدأت كورس لياقة. | Meine Allergie ist ein Problem, deshalb habe ich meine Ernährung geändert und einen Fitnesskurs angefangen. | Mijn allergie is een probleem, dus ik veranderde mijn dieet en begon een conditiecursus. | Min allergi är ett problem så jag ändrade min kost och började en konditionskurs.
Stress puts me in a bad mood, so I try to relax every evening. | الضغط النفسي بيخلي مزاجي وحش، فبحاول أسترخي كل يوم بالليل. | Stress bringt mich in schlechte Stimmung, deshalb versuche ich, mich jeden Abend zu entspannen. | Stress bezorgt me een slecht humeur, dus ik probeer elke avond te ontspannen. | Stress ger mig dåligt humör så jag försöker koppla av varje kväll.
My advice is to think before you make a decision, because a mistake costs time. | نصيحتي إنك تفكر قبل ما تاخد قرار، لأن الغلطة بتكلف وقت. | Mein Rat ist, vor einer Entscheidung zu überlegen, weil ein Fehler Zeit kostet. | Mijn advies is om na te denken voor je een beslissing neemt, want een fout kost tijd. | Mitt råd är att tänka innan du tar ett beslut, för ett misstag kostar tid.
Experience is a skill, and success comes after failure. | الخبرة مهارة، والنجاح بييجي بعد الفشل. | Erfahrung ist eine Fertigkeit, und der Erfolg kommt nach dem Misserfolg. | Ervaring is een vaardigheid en succes komt na een mislukking. | Erfarenhet är en färdighet och framgång kommer efter misslyckande.
I plan to improve my German, so I practise every day and ask the teacher to explain again. | بخطط أحسّن ألماني، فبتمرن كل يوم وبطلب من المدرس يشرح تاني. | Ich plane, mein Deutsch zu verbessern, deshalb übe ich jeden Tag und bitte den Lehrer, es noch einmal zu erklären. | Ik ben van plan mijn Duits te verbeteren, dus ik oefen elke dag en vraag de leraar het nog eens uit te leggen. | Jag planerar att förbättra min tyska så jag övar varje dag och ber läraren förklara igen.
We disagree about the plan, but I agree with one suggestion. | إحنا مختلفين على الخطة، بس أنا موافق على اقتراح واحد. | Wir sind uns über den Plan nicht einig, aber einem Vorschlag stimme ich zu. | We zijn het oneens over het plan, maar ik ben het met één voorstel eens. | Vi är oeniga om planen men jag håller med om ett förslag.
He promised to come, then apologised and thanked me for waiting. | وعد إنه يجي، وبعدين اعتذر وشكرني إني استنيت. | Er hat versprochen zu kommen, sich dann entschuldigt und mir fürs Warten gedankt. | Hij beloofde te komen, verontschuldigde zich daarna en bedankte me voor het wachten. | Han lovade att komma, bad sedan om ursäkt och tackade för att jag väntade.
The news item about the storm is in the newspaper article and in an advertisement. | خبر العاصفة في مقال الجورنال وفي إعلان. | Die Nachricht über den Sturm steht im Zeitungsartikel und in einer Werbung. | Het nieuwsbericht over de storm staat in het krantenartikel en in een advertentie. | Nyheten om stormen finns i tidningsartikeln och i en annons.
My subscription is active, but I forgot my password and the screen is broken. | اشتراكي شغال، بس نسيت كلمة السر والشاشة باظت. | Mein Abonnement ist aktiv, aber ich habe mein Passwort vergessen und der Bildschirm ist kaputt. | Mijn abonnement is actief, maar ik vergat mijn wachtwoord en het scherm is kapot. | Min prenumeration är aktiv men jag glömde lösenordet och skärmen är trasig.
The charger and the battery are in the folder next to the printer. | الشاحن والبطارية في الفولدر جنب الطابعة. | Das Ladegerät und der Akku sind im Ordner neben dem Drucker. | De oplader en de batterij zitten in de map naast de printer. | Laddaren och batteriet ligger i mappen bredvid skrivaren.
Please update the app, download the attachment and share the file on the wifi network. | حدّث التطبيق ونزّل المرفق وشارك الملف على شبكة الواي فاي. | Bitte aktualisiere die App, lade den Anhang herunter und teile die Datei im WLAN. | Werk de app bij, download de bijlage en deel het bestand op het wifinetwerk. | Uppdatera appen, ladda ner bilagan och dela filen på wifinätverket.
The forecast warns of a storm and a flood, and the temperature will drop. | التوقعات بتحذر من عاصفة وسيل، والحرارة هتقل. | Die Vorhersage warnt vor einem Sturm und einer Überschwemmung, und die Temperatur sinkt. | De verwachting waarschuwt voor een storm en een overstroming en de temperatuur daalt. | Prognosen varnar för storm och översvämning och temperaturen sjunker.
Recycling, saving energy and the electricity bill matter in a drought. | إعادة التدوير وتوفير الطاقة وفاتورة الكهرباء مهمين في الجفاف. | Recycling, Energie sparen und die Stromrechnung sind bei einer Dürre wichtig. | Recycling, energie besparen en de elektriciteitsrekening zijn belangrijk bij droogte. | Återvinning, att spara energi och elräkningen spelar roll vid torka.
The plumber repaired the leak, and now the heating works again. | السباك صلّح التسريب، والتدفئة رجعت تشتغل. | Der Klempner hat das Leck repariert, und jetzt funktioniert die Heizung wieder. | De loodgieter repareerde de lekkage en nu werkt de verwarming weer. | Rörmokaren reparerade läckan och nu fungerar värmen igen.
The landlord raised the rent, so the tenant wants to move house. | صاحب البيت غلّى الإيجار، فالمستأجر عايز ينقل سكنه. | Der Vermieter hat die Miete erhöht, deshalb will der Mieter umziehen. | De verhuurder verhoogde de huur, dus de huurder wil verhuizen. | Hyresvärden höjde hyran så hyresgästen vill flytta.
The furniture, the shelf, the curtain and the carpet are new. | الأثاث والرف والستارة والسجادة جداد. | Die Möbel, das Regal, der Vorhang und der Teppich sind neu. | Het meubilair, de plank, het gordijn en het tapijt zijn nieuw. | Möblerna, hyllan, gardinen och mattan är nya.
My neighbour lives in a quiet district in the suburb near the crossroads. | جاري ساكن في حي هادي في الضاحية جنب التقاطع. | Mein Nachbar wohnt in einem ruhigen Stadtteil im Vorort nahe der Kreuzung. | Mijn buur woont in een rustige wijk in de buitenwijk bij de kruising. | Min granne bor i en lugn stadsdel i förorten nära korsningen.
At rush hour there was a detour, so I waited at the traffic light on the pavement. | وقت الزحمة كان في تحويلة، فاستنيت عند إشارة المرور على الرصيف. | Zur Hauptverkehrszeit gab es eine Umleitung, deshalb habe ich an der Ampel auf dem Bürgersteig gewartet. | In de spits was er een omleiding, dus ik wachtte bij het verkeerslicht op het trottoir. | Under rusningstiden var det en omledning så jag väntade vid trafikljuset på trottoaren.
The train delay was long, so I checked the timetable and asked for compensation. | تأخير القطر كان طويل، فشفت جدول المواعيد وطلبت تعويض. | Die Verspätung war lang, deshalb habe ich den Fahrplan geprüft und eine Entschädigung verlangt. | De vertraging was lang, dus ik bekeek de dienstregeling en vroeg compensatie. | Förseningen var lång så jag kollade tidtabellen och bad om ersättning.
""",
        "grammar": {
            "de": G(("Dates, ordinal numbers, als vs. wenn", "التواريخ والأعداد الترتيبية، als ولا wenn"),
                    ("Ordinals: 1-19 add -te (der zweite, der vierte; irregular: erste, dritte, siebte), from 20 add -ste (der zwanzigste). Dates: am dritten Mai, Heute ist der dritte Mai.\n\nals = one event or period in the past: Als ich zwanzig war, ... wenn = whenever (repeated) or any present/future condition: Wenn ich Geburtstag habe, backe ich einen Kuchen.",
                     "الأعداد الترتيبية: من 1 لـ 19 زوّد ‎-te (der zweite، der vierte؛ والشاذ: erste، dritte، siebte)، ومن 20 زوّد ‎-ste (der zwanzigste). التواريخ: am dritten Mai، Heute ist der dritte Mai.\n\nals = حدث واحد أو فترة في الماضي: Als ich zwanzig war, ... وwenn = كل ما (متكرر) أو أي شرط في الحاضر/المستقبل: Wenn ich Geburtstag habe, backe ich einen Kuchen."),
                    [("Mein Geburtstag ist am ___ Mai. (3.)", "dritten", "drei"), ("___ ich zwanzig war, ...", "Als", "als / wenn"),
                     ("___ ich Geburtstag habe, feiere ich.", "Wenn", "als / wenn"), ("Heute ist der ___ Juni. (1.)", "erste", "eins")]),
            "nl": G(("Dates, ordinals, toen vs. als", "التواريخ والأعداد الترتيبية، toen ولا als"),
                    ("Dates use plain numbers: op drie mei, het is vandaag drie mei. Ordinals: eerste, tweede, derde, vierde, ... twintigste.\n\ntoen = when for one event in the past (German als): Toen ik twintig was, ... als = when/whenever/if in the present or future (German wenn): Als ik jarig ben, bak ik een taart.\n\nIk ben jarig = it's my birthday.",
                     "التواريخ بالأرقام العادية: op drie mei، het is vandaag drie mei. والترتيبية: eerste، tweede، derde، vierde، ... twintigste.\n\ntoen = لما لحدث واحد في الماضي (als الألمانية): Toen ik twintig was, ... وals = لما/كل ما/لو في الحاضر أو المستقبل (wenn الألمانية): Als ik jarig ben, bak ik een taart.\n\nIk ben jarig = النهاردة عيد ميلادي."),
                    [("___ ik twintig was, ...", "Toen", "toen / als"), ("___ ik jarig ben, bak ik een taart.", "Als", "toen / als"),
                     ("Dit is mijn ___ bruiloft. (1st)", "eerste", "een"), ("We hebben een groot feest ___. (vieren)", "gevierd", "vieren")]),
            "sv": {"title": ("Dates, ordinals and när", "التواريخ والأعداد الترتيبية وnär"),
 "text": ("Dates: den + ordinal + month: den tredje maj (3 May), den första januari. Months have no capital letter.\n\nOrdinals: första, andra, tredje, fjärde, femte ... tjugonde.\n\nAge: fylla år = have a birthday: Jag fyller tjugo i dag. When in the past = när: När jag fyllde tjugo firade vi.",
          "التواريخ: den + العدد الترتيبي + الشهر: den tredje maj (3 مايو)، den första januari. والشهور بتتكتب بحرف صغير.\n\nالأعداد الترتيبية: första (أول)، andra، tredje، fjärde، femte ... tjugonde.\n\nالسن: fylla år = عيد ميلاده: Jag fyller tjugo i dag (النهارده بكمل عشرين). و«لما» في الماضي = när: När jag fyllde tjugo firade vi."),
 "exercises": [("Min födelsedag är den ___ maj. (3rd)", "tredje", "tre"), ("___ jag fyllde tjugo firade vi. (when)", "När", "när"),
               ("Grattis ___ bröllopet!", "till", "till"), ("Gästerna har ___ sig presenter.", "med", "ha med sig")]},
        },
    },
]
