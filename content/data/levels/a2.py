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
""",
        "sentences": """
I met my friend at a party. | قابلت صاحبي في حفلة. | Ich habe meinen Freund auf einer Party getroffen. | Ik heb mijn vriend op een feest ontmoet. | Jag träffade min vän på en fest.
Can you help me? | ممكن تساعدني؟ | Kannst du mir helfen? | Kun je me helpen? | Kan du hjälpa mig?
I remember our first holiday together. | فاكر أول إجازة لينا مع بعض. | Ich erinnere mich an unseren ersten Urlaub zusammen. | Ik herinner me onze eerste vakantie samen. | Jag kommer ihåg vår första semester tillsammans.
We are inviting the neighbours. | هنعزم الجيران. | Wir laden die Nachbarn ein. | We nodigen de buren uit. | Vi bjuder in grannarna.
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
""",
        "sentences": """
I am wearing a blue jacket. | لابس جاكيت أزرق. | Ich trage eine blaue Jacke. | Ik draag een blauwe jas. | Jag har på mig en blå jacka.
Can I try on the black trousers? | ممكن أقيس البنطلون الأسود؟ | Kann ich die schwarze Hose anprobieren? | Mag ik de zwarte broek passen? | Kan jag prova de svarta byxorna?
Which size do you need? | محتاج مقاس كام؟ | Welche Größe brauchen Sie? | Welke maat heeft u nodig? | Vilken storlek behöver ni?
This red dress is very nice. | الفستان الأحمر ده حلو جدًا. | Dieses rote Kleid ist sehr schön. | Deze rode jurk is heel mooi. | Den här röda klänningen är mycket fin.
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
""",
        "sentences": """
The rent is too expensive. | الإيجار غالي أوي. | Die Miete ist zu teuer. | De huur is te duur. | Hyran är för dyr.
I put the shelf against the wall. | حطيت الرف على الحيطة. | Ich stelle das Regal an die Wand. | Ik zet de plank tegen de muur. | Jag ställer hyllan mot väggen.
The picture is hanging on the wall. | الصورة متعلقة على الحيطة. | Das Bild hängt an der Wand. | Het schilderij hangt aan de muur. | Tavlan hänger på väggen.
We live in a quiet neighbourhood. | ساكنين في منطقة هادية. | Wir wohnen in einer ruhigen Gegend. | We wonen in een rustige buurt. | Vi bor i ett lugnt område.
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
""",
        "sentences": """
I like my job because it is interesting. | بحب شغلي عشان ممتع. | Ich mag meine Arbeit, weil sie interessant ist. | Ik vind mijn werk leuk, omdat het interessant is. | Jag gillar mitt jobb eftersom det är intressant.
I think that the meeting is at ten. | أعتقد إن الاجتماع الساعة عشرة. | Ich glaube, dass die Besprechung um zehn ist. | Ik denk dat de vergadering om tien uur is. | Jag tror att mötet är klockan tio.
I would like to earn more. | نفسي أكسب أكتر. | Ich würde gern mehr verdienen. | Ik zou graag meer verdienen. | Jag skulle vilja tjäna mer.
Today I am very busy. | النهاردة أنا مشغول جدًا. | Heute bin ich sehr beschäftigt. | Vandaag heb ik het heel druk. | I dag är jag mycket upptagen.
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
""",
        "sentences": """
My new phone is faster than the old one. | موبايلي الجديد أسرع من القديم. | Mein neues Handy ist schneller als das alte. | Mijn nieuwe mobiel is sneller dan de oude. | Min nya mobil är snabbare än den gamla.
If I have time, I'll send you a message. | لو عندي وقت هبعتلك رسالة. | Wenn ich Zeit habe, schicke ich dir eine Nachricht. | Als ik tijd heb, stuur ik je een bericht. | Om jag har tid skickar jag ett meddelande till dig.
I read the newspaper on the internet. | بقرا الجرنال على النت. | Ich lese die Zeitung im Internet. | Ik lees de krant op internet. | Jag läser tidningen på internet.
This is the best computer. | ده أحسن كمبيوتر. | Das ist der beste Computer. | Dit is de beste computer. | Det här är den bästa datorn.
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
""",
        "sentences": """
I run three times a week. | بجري تلات مرات في الأسبوع. | Ich laufe dreimal pro Woche. | Ik loop drie keer per week hard. | Jag springer tre gånger i veckan.
I feel tired today. | حاسس إني تعبان النهاردة. | Ich fühle mich heute müde. | Ik voel me vandaag moe. | Jag känner mig trött i dag.
You should sleep enough. | المفروض تنام كفاية. | Du solltest genug schlafen. | Je zou genoeg moeten slapen. | Du borde sova tillräckligt.
I brush my teeth every morning. | بغسل سناني كل يوم الصبح. | Ich putze mir jeden Morgen die Zähne. | Ik poets elke ochtend mijn tanden. | Jag borstar tänderna varje morgon.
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
during | prep | during | خلال | während | tijdens | under
sightseeing | n | sight, place of interest | معلم سياحي | die Sehenswürdigkeit, Sehenswürdigkeiten | de bezienswaardigheid, bezienswaardigheden | en sevärdhet, sevärdheter
""",
        "sentences": """
We booked a hotel by the sea. | حجزنا فندق على البحر. | Wir haben ein Hotel am Meer gebucht. | We hebben een hotel aan zee geboekt. | Vi bokade ett hotell vid havet.
During the holiday the weather was good. | خلال الإجازة الجو كان حلو. | Während des Urlaubs war das Wetter gut. | Tijdens de vakantie was het weer goed. | Under semestern var vädret fint.
My sister's passport is in the bag. | باسبور أختي في الشنطة. | Der Reisepass meiner Schwester ist in der Tasche. | Het paspoort van mijn zus zit in de tas. | Min systers pass ligger i väskan.
In the mountains it rained a lot. | في الجبال مطرت كتير. | In den Bergen hat es viel geregnet. | In de bergen heeft het veel geregend. | I bergen regnade det mycket.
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
    },
    {
        "key": "u09",
        "write_en": "a dish from your country and how to make it",
        "write_ar": "أكلة من بلدك وإزاي تتعمل",
        "words": """
recipe | n | recipe | وصفة | das Rezept, Rezepte | het recept, recepten | ett recept, recept
vegetables | n | vegetables | خضار | das Gemüse | de groente, groenten | grönsaker
rice | n | rice | رز | der Reis | de rijst | ris
chicken | n | chicken | فراخ | das Hähnchen, Hähnchen | de kip, kippen | en kyckling, kycklingar
salt | n | salt | ملح | das Salz | het zout | salt
spicy | adj | spicy, hot | حراق | scharf | pittig | stark
sweet | adj | sweet | مسكّر، حلو | süß | zoet | söt
taste | v | to taste | طعمه | schmecken | smaken | smaka
cut | v | to cut | يقطّع | schneiden | snijden | skära
restaurant | n | restaurant | مطعم | das Restaurant, Restaurants | het restaurant, restaurants | en restaurang, restauranger
bill | n | bill | الحساب | die Rechnung, Rechnungen | de rekening, rekeningen | en nota, notor
something | pron | something | حاجة | etwas | iets | något
""",
        "sentences": """
The soup tastes very good. | الشوربة طعمها حلو أوي. | Die Suppe schmeckt sehr gut. | De soep smaakt heel lekker. | Soppan smakar mycket gott.
I cut the fresh vegetables. | بقطّع الخضار الطازة. | Ich schneide das frische Gemüse. | Ik snijd de verse groenten. | Jag skär de färska grönsakerna.
Would you like something sweet? | تحب حاجة حلوة؟ | Möchtest du etwas Süßes? | Wil je iets zoets? | Vill du ha något sött?
The bill, please! | الحساب لو سمحت! | Die Rechnung, bitte! | De rekening, alstublieft! | Notan, tack!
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
residence_permit | n | residence permit | إقامة | die Aufenthaltserlaubnis | de verblijfsvergunning | ett uppehållstillstånd
address | n | address | عنوان | die Adresse, Adressen | het adres, adressen | en adress, adresser
documents | n | document | ورقة رسمية، مستند | das Dokument, Dokumente | het document, documenten | ett dokument, dokument
wait | v | to wait | يستنى | warten | wachten | vänta
question_ask | v | to ask | يسأل | fragen | vragen | fråga
whether | conj | whether, if | إذا كان | ob | of | om
open_adj | adj | open | مفتوح | geöffnet | open | öppen
closed | adj | closed | مقفول | geschlossen | gesloten | stängd
""",
        "sentences": """
Please fill in the form. | من فضلك املا الاستمارة. | Bitte füllen Sie das Formular aus. | Vult u alstublieft het formulier in. | Var snäll och fyll i blanketten.
Can you tell me whether the office is open? | ممكن تقولي إذا كانت المصلحة فاتحة؟ | Können Sie mir sagen, ob das Amt geöffnet ist? | Kunt u me zeggen of het gemeentehuis open is? | Kan ni säga mig om myndigheten är öppen?
The form is signed here. | الاستمارة بتتمضي هنا. | Das Formular wird hier unterschrieben. | Het formulier wordt hier ondertekend. | Blanketten skrivs under här.
I don't know where I have to wait. | مش عارف لازم أستنى فين. | Ich weiß nicht, wo ich warten muss. | Ik weet niet waar ik moet wachten. | Jag vet inte var jag måste vänta.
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
tradition | n | tradition | عادة، تقليد | die Tradition, Traditionen | de traditie, tradities | en tradition, traditioner
guest | n | guest | ضيف | der Gast, Gäste | de gast, gasten | en gäst, gäster
cake | n | cake | تورتة، كيكة | der Kuchen, Kuchen | de taart, taarten | en tårta, tårtor
date_day | n | date | تاريخ | das Datum, Daten | de datum, data | ett datum, datum
first | adj | first | أول | erste | eerste | första
when_once | conj | when (one time, past) | لما (مرة في الماضي) | als | toen | när
""",
        "sentences": """
My birthday is on the third of May. | عيد ميلادي يوم تلاتة مايو. | Mein Geburtstag ist am dritten Mai. | Mijn verjaardag is op drie mei. | Min födelsedag är den tredje maj.
When I was twenty, we celebrated a big party. | لما كان عندي عشرين سنة، عملنا حفلة كبيرة. | Als ich zwanzig war, haben wir eine große Party gefeiert. | Toen ik twintig was, hebben we een groot feest gevierd. | När jag fyllde tjugo firade vi med en stor fest.
Congratulations on your wedding! | مبروك على الفرح! | Ich gratuliere dir zur Hochzeit! | Gefeliciteerd met je bruiloft! | Grattis till bröllopet!
The guests bring presents. | الضيوف بيجيبوا هدايا. | Die Gäste bringen Geschenke mit. | De gasten nemen cadeaus mee. | Gästerna har med sig presenter.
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
