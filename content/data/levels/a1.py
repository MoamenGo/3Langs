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
baker | n | bakery | فرن | die Bäckerei, Bäckereien | de bakkerij, bakkerijen | ett bageri, bagerier
butcher | n | butcher's | جزارة | die Metzgerei, Metzgereien | de slagerij, slagerijen | ett slakteri, slakterier
pharmacy | n | pharmacy | صيدلية | die Apotheke, Apotheken | de apotheek, apotheken | ett apotek, apotek
market | n | market | سوق | der Markt, Märkte | de markt, markten | en marknad, marknader
kiosk | n | kiosk | كشك | der Kiosk, Kioske | de kiosk, kiosken | en kiosk, kiosker
bookshop | n | bookshop | مكتبة (محل كتب) | die Buchhandlung, Buchhandlungen | de boekhandel, boekhandels | en bokhandel, bokhandlar
department_store | n | department store | مول، محل كبير | das Kaufhaus, Kaufhäuser | het warenhuis, warenhuizen | ett varuhus, varuhus
bread | n | bread | عيش | das Brot, Brote | het brood, broden | ett bröd, bröd
milk | n | milk | لبن | die Milch | de melk | mjölk
cheese | n | cheese | جبنة | der Käse, Käse | de kaas, kazen | en ost, ostar
butter | n | butter | زبدة | die Butter | de boter | smör
egg | n | egg | بيضة | das Ei, Eier | het ei, eieren | ett ägg, ägg
meat | n | meat | لحمة | das Fleisch | het vlees | kött
chicken | n | chicken | فراخ | das Hähnchen, Hähnchen | de kip, kippen | en kyckling, kycklingar
fish | n | fish | سمك | der Fisch, Fische | de vis, vissen | en fisk, fiskar
rice | n | rice | رز | der Reis | de rijst | ris
pasta | n | pasta | مكرونة | die Nudeln | de pasta | pasta
sugar | n | sugar | سكر | der Zucker | de suiker | socker
salt | n | salt | ملح | das Salz | het zout | salt
oil | n | oil | زيت | das Öl, Öle | de olie, oliën | olja
coffee | n | coffee | قهوة | der Kaffee | de koffie | kaffe
tea | n | tea | شاي | der Tee | de thee | te
water | n | water | مية | das Wasser | het water | vatten
juice | n | juice | عصير | der Saft, Säfte | het sap, sappen | juice
apple | n | apple | تفاحة | der Apfel, Äpfel | de appel, appels | ett äpple, äpplen
banana | n | banana | موزة | die Banane, Bananen | de banaan, bananen | en banan, bananer
tomato | n | tomato | طماطم | die Tomate, Tomaten | de tomaat, tomaten | en tomat, tomater
potato | n | potato | بطاطس | die Kartoffel, Kartoffeln | de aardappel, aardappelen | en potatis, potatisar
onion | n | onion | بصل | die Zwiebel, Zwiebeln | de ui, uien | en lök, lökar
salad | n | salad | سلطة | der Salat, Salate | de salade, salades | en sallad, sallader
cake | n | cake | كيكة | der Kuchen, Kuchen | de taart, taarten | en kaka, kakor
chocolate | n | chocolate | شوكولاتة | die Schokolade | de chocolade | choklad
kilo | n | kilo | كيلو | das Kilo, Kilos | de kilo, kilo's | ett kilo, kilo
litre | n | litre | لتر | der Liter, Liter | de liter, liters | en liter, liter
bottle | n | bottle | إزازة | die Flasche, Flaschen | de fles, flessen | en flaska, flaskor
packet | n | packet | كيس، علبة | die Packung, Packungen | het pakje, pakjes | ett paket, paket
piece | n | piece | قطعة | das Stück, Stücke | het stuk, stukken | en bit, bitar
half_a1 | adj | half | نص | halb | half | halv
cash | n | cash | كاش | das Bargeld | contant geld | kontanter
card | n | card | كارت | die Karte, Karten | de kaart, kaarten | ett kort, kort
change_money | n | change | فكة | das Kleingeld | het wisselgeld | växel
receipt | n | receipt | فاتورة | die Rechnung, Rechnungen | de bon, bonnen | ett kvitto, kvitton
discount | n | discount | خصم | der Rabatt, Rabatte | de korting, kortingen | en rabatt, rabatter
expensive | adj | expensive | غالي | teuer | duur | dyr
free_a1 | adj | free of charge | مجاني | kostenlos | gratis | gratis
open_a1 | adj | open | فاتح | geöffnet | open | öppen
closed_a1 | adj | closed | مقفول | geschlossen | gesloten | stängd
sell | v | to sell | يبيع | verkaufen | verkopen | sälja
take | v | to take | ياخد | nehmen | nemen | ta
need | v | to need | يحتاج | brauchen | nodig hebben | behöva
open_v | v | to open | يفتح | öffnen | openen | öppna
close_v | v | to close | يقفل | schließen | sluiten | stänga
shoes | n | shoes | جزمة | die Schuhe | de schoenen | skor
jacket | n | jacket | جاكيت | die Jacke, Jacken | het jasje, jasjes | en jacka, jackor
trousers | n | trousers | بنطلون | die Hose, Hosen | de broek, broeken | byxor
size | n | size | مقاس | die Größe, Größen | de maat, maten | en storlek, storlekar
""",
        "sentences": """
How much does the bread cost? | العيش بكام؟ | Wie viel kostet das Brot? | Hoeveel kost het brood? | Hur mycket kostar brödet?
The shirt costs twenty euros. | القميص بعشرين يورو. | Das Hemd kostet zwanzig Euro. | Het overhemd kost twintig euro. | Skjortan kostar tjugo euro.
I don't have any money. | معييش فلوس. | Ich habe kein Geld. | Ik heb geen geld. | Jag har inga pengar.
Can I pay by card? | ينفع أدفع بالكارت؟ | Kann ich mit Karte bezahlen? | Kan ik met de kaart betalen? | Kan jag betala med kort?
I need bread and milk. | محتاج عيش ولبن. | Ich brauche Brot und Milch. | Ik heb brood en melk nodig. | Jag behöver bröd och mjölk.
The pharmacy is open until eight. | الصيدلية فاتحة لحد تمانية. | Die Apotheke ist bis acht geöffnet. | De apotheek is open tot acht uur. | Apoteket är öppet till åtta.
Is the market closed today? | السوق مقفول النهارده؟ | Ist der Markt heute geschlossen? | Is de markt vandaag gesloten? | Är marknaden stängd i dag?
A kilo of tomatoes, please. | كيلو طماطم لو سمحت. | Ein Kilo Tomaten, bitte. | Een kilo tomaten, alstublieft. | Ett kilo tomater, tack.
This cheese is too expensive. | الجبنة دي غالية أوي. | Dieser Käse ist zu teuer. | Deze kaas is te duur. | Den här osten är för dyr.
The coffee is free today. | القهوة مجانية النهارده. | Der Kaffee ist heute kostenlos. | De koffie is vandaag gratis. | Kaffet är gratis i dag.
I take two bottles of water. | هاخد إزازتين مية. | Ich nehme zwei Flaschen Wasser. | Ik neem twee flessen water. | Jag tar två flaskor vatten.
Where is the receipt? | الفاتورة فين؟ | Wo ist die Rechnung? | Waar is de bon? | Var är kvittot?
Do you have this jacket in my size? | عندك الجاكيت ده بمقاسي؟ | Haben Sie diese Jacke in meiner Größe? | Heeft u dit jasje in mijn maat? | Har ni den här jackan i min storlek?
The shoes cost forty euros. | الجزمة بأربعين يورو. | Die Schuhe kosten vierzig Euro. | De schoenen kosten veertig euro. | Skorna kostar fyrtio euro.
There is a discount on the cake. | في خصم على الكيكة. | Es gibt einen Rabatt auf den Kuchen. | Er is korting op de taart. | Det är rabatt på kakan.
I sell eggs at the market. | أنا ببيع بيض في السوق. | Ich verkaufe Eier auf dem Markt. | Ik verkoop eieren op de markt. | Jag säljer ägg på marknaden.
Give me half a kilo of butter. | هاتلي نص كيلو زبدة. | Geben Sie mir ein halbes Kilo Butter. | Geef me een halve kilo boter. | Ge mig ett halvt kilo smör.
The baker opens at six. | الفرن بيفتح الساعة ستة. | Die Bäckerei öffnet um sechs. | De bakkerij opent om zes uur. | Bageriet öppnar klockan sex.
""",
        "text": {
                "slug": "markt",
                "title": {
                        "de": "Am Samstag auf dem Markt",
                        "nl": "Op zaterdag op de markt",
                        "sv": "På lördag på marknaden"
                },
                "body": {
                        "de": "Am Samstag geht Anna auf den Markt. Sie braucht Brot, Käse und Tomaten. Der Markt ist groß und die Preise sind gut. Ein Kilo Tomaten kostet zwei Euro fünfzig. Anna kauft auch Blumen für ihre Mutter. Die Bäckerei ist heute geschlossen, deshalb kauft sie das Brot auf dem Markt. Sie will mit Karte bezahlen, aber der Verkäufer sagt: nur Bargeld. Anna hat Glück: sie hat noch zwanzig Euro im Portemonnaie. Sie nimmt die Tasche und geht nach Hause. Am Abend macht sie einen Salat mit Tomaten und Käse.",
                        "nl": "Op zaterdag gaat Anna naar de markt. Ze heeft brood, kaas en tomaten nodig. De markt is groot en de prijzen zijn goed. Een kilo tomaten kost twee euro vijftig. Anna koopt ook bloemen voor haar moeder. De bakkerij is vandaag gesloten, daarom koopt ze het brood op de markt. Ze wil met de kaart betalen, maar de verkoper zegt: alleen contant geld. Anna heeft geluk: ze heeft nog twintig euro in haar portemonnee. Ze neemt de tas en gaat naar huis. 's Avonds maakt ze een salade met tomaten en kaas.",
                        "sv": "På lördag går Anna till marknaden. Hon behöver bröd, ost och tomater. Marknaden är stor och priserna är bra. Ett kilo tomater kostar två euro femtio. Anna köper också blommor till sin mamma. Bageriet är stängt i dag, därför köper hon brödet på marknaden. Hon vill betala med kort, men säljaren säger: bara kontanter. Anna har tur: hon har fortfarande tjugo euro i plånboken. Hon tar väskan och går hem. På kvällen gör hon en sallad med tomater och ost."
                },
                "en": "On Saturday Anna goes to the market. She needs bread, cheese and tomatoes. The market is big and the prices are good. A kilo of tomatoes costs two euros fifty. Anna also buys flowers for her mother. The bakery is closed today, so she buys the bread at the market. She wants to pay by card, but the seller says: cash only. Anna is lucky: she still has twenty euros in her purse. She takes the bag and goes home. In the evening she makes a salad with tomatoes and cheese.",
                "ar": "يوم السبت آنا بتروح السوق. محتاجة عيش وجبنة وطماطم. السوق كبير والأسعار كويسة. كيلو الطماطم بتمنين يورو ونص. آنا كمان بتشتري ورد لمامتها. الفرن مقفول النهاردة، فبتشتري العيش من السوق. عايزة تدفع بالكارت، بس البياع بيقول: كاش بس. آنا محظوظة: لسه معاها عشرين يورو في المحفظة. بتاخد الشنطة وبتروح البيت. بالليل بتعمل سلطة بالطماطم والجبنة.",
                "glossary": [
                        "market",
                        "bread",
                        "cheese",
                        "tomato",
                        "kilo",
                        "bakery",
                        "cash",
                        "salad",
                        "shop"
                ],
                "questions": {
                        "de": [
                                [
                                        "Wo kauft Anna das Brot?",
                                        [
                                                "In der Bäckerei",
                                                "Auf dem Markt",
                                                "Im Supermarkt"
                                        ],
                                        "Auf dem Markt"
                                ],
                                [
                                        "Wie viel kostet ein Kilo Tomaten?",
                                        [
                                                "Zwei Euro fünfzig",
                                                "Zwanzig Euro",
                                                "Fünf Euro"
                                        ],
                                        "Zwei Euro fünfzig"
                                ],
                                [
                                        "Wie bezahlt Anna?",
                                        [
                                                "Mit Karte",
                                                "Mit Bargeld",
                                                "Mit dem Handy"
                                        ],
                                        "Mit Bargeld"
                                ],
                                [
                                        "Was macht Anna am Abend?",
                                        [
                                                "Sie kocht Suppe",
                                                "Sie macht einen Salat",
                                                "Sie geht ins Kino"
                                        ],
                                        "Sie macht einen Salat"
                                ]
                        ],
                        "nl": [
                                [
                                        "Waar koopt Anna het brood?",
                                        [
                                                "Bij de bakker",
                                                "Op de markt",
                                                "In de supermarkt"
                                        ],
                                        "Op de markt"
                                ],
                                [
                                        "Hoeveel kost een kilo tomaten?",
                                        [
                                                "Twee euro vijftig",
                                                "Twintig euro",
                                                "Vijf euro"
                                        ],
                                        "Twee euro vijftig"
                                ],
                                [
                                        "Hoe betaalt Anna?",
                                        [
                                                "Met de kaart",
                                                "Contant",
                                                "Met haar telefoon"
                                        ],
                                        "Contant"
                                ],
                                [
                                        "Wat doet Anna 's avonds?",
                                        [
                                                "Ze kookt soep",
                                                "Ze maakt een salade",
                                                "Ze gaat naar de bioscoop"
                                        ],
                                        "Ze maakt een salade"
                                ]
                        ],
                        "sv": [
                                [
                                        "Var köper Anna brödet?",
                                        [
                                                "På bageriet",
                                                "På marknaden",
                                                "I stormarknaden"
                                        ],
                                        "På marknaden"
                                ],
                                [
                                        "Vad kostar ett kilo tomater?",
                                        [
                                                "Två euro femtio",
                                                "Tjugo euro",
                                                "Fem euro"
                                        ],
                                        "Två euro femtio"
                                ],
                                [
                                        "Hur betalar Anna?",
                                        [
                                                "Med kort",
                                                "Med kontanter",
                                                "Med mobilen"
                                        ],
                                        "Med kontanter"
                                ],
                                [
                                        "Vad gör Anna på kvällen?",
                                        [
                                                "Hon lagar soppa",
                                                "Hon gör en sallad",
                                                "Hon går på bio"
                                        ],
                                        "Hon gör en sallad"
                                ]
                        ]
                }
        },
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
wake_up | v | to wake up | يصحى | aufwachen | wakker worden | vakna
have_breakfast | v | to have breakfast | يفطر | frühstücken | ontbijten | äta frukost
shower | v | to shower | يستحمى | duschen | douchen | duscha
get_dressed | v | to get dressed | يلبس هدومه | anziehen | aankleden | klä på sig
begin | v | to begin | يبدأ | anfangen | beginnen | börja
stop | v | to stop | يبطّل | aufhören | ophouden | sluta
last | v | to take (time) | ياخد وقت | dauern | duren | vara
wait | v | to wait | يستنى | warten | wachten | vänta
help | v | to help | يساعد | helfen | helpen | hjälpa
call | v | to call | يتصل | anrufen | bellen | ringa
send | v | to send | يبعت | schicken | sturen | skicka
answer | v | to answer | يرد | antworten | antwoorden | svara
ask | v | to ask | يسأل | fragen | vragen | fråga
say | v | to say | يقول | sagen | zeggen | säga
hear | v | to hear | يسمع | hören | horen | höra
see | v | to see | يشوف | sehen | zien | se
give | v | to give | يدّي | geben | geven | ge
clean | v | to clean | ينضّف | putzen | schoonmaken | städa
wash | v | to wash | يغسل | waschen | wassen | tvätta
shop_v | v | to shop | يتسوّق | einkaufen | boodschappen doen | handla
rest | v | to rest | يرتاح | ausruhen | uitrusten | vila
watch_tv | v | to watch TV | يتفرّج تلفزيون | fernsehen | televisie kijken | titta på tv
stroll | v | to stroll | يتمشى | spazieren | wandelen | promenera
meet | v | to meet | يقابل | treffen | ontmoeten | träffa
visit | v | to visit | يزور | besuchen | bezoeken | besöka
stay | v | to stay | يفضل | bleiben | blijven | stanna
go | v | to go | يروح | gehen | gaan | gå
run | v | to run | يجري | laufen | lopen | springa
sit | v | to sit | يقعد | sitzen | zitten | sitta
stand | v | to stand | يقف | stehen | staan | stå
lie | v | to lie down | يستلقي | liegen | liggen | ligga
wear | v | to wear | يلبس (لابس) | tragen | dragen | bära
look_for | v | to look for | يدوّر على | suchen | zoeken | leta efter
find | v | to find | يلاقي | finden | vinden | hitta
forget | v | to forget | ينسى | vergessen | vergeten | glömma
understand | v | to understand | يفهم | verstehen | begrijpen | förstå
repeat | v | to repeat | يكرّر | wiederholen | herhalen | upprepa
practise | v | to practise | يتمرّن | üben | oefenen | öva
explain | v | to explain | يشرح | erklären | uitleggen | förklara
minute | n | minute | دقيقة | die Minute, Minuten | de minuut, minuten | en minut, minuter
noon | n | noon | الضهر | der Mittag | de middag | en middag, middagar
night | n | night | الليل | die Nacht, Nächte | de nacht, nachten | en natt, nätter
afternoon | n | afternoon | بعد الضهر | der Nachmittag, Nachmittage | de namiddag, namiddagen | en eftermiddag, eftermiddagar
break | n | break | بريك | die Pause, Pausen | de pauze, pauzes | en paus, pauser
appointment | n | appointment | ميعاد | der Termin, Termine | de afspraak, afspraken | en tid, tider
alarm_clock | n | alarm clock | منبّه | der Wecker, Wecker | de wekker, wekkers | en väckarklocka, väckarklockor
calendar | n | calendar | كالندر | der Kalender, Kalender | de kalender, kalenders | en kalender, kalendrar
plan | n | plan | خطة | der Plan, Pläne | het plan, plannen | en plan, planer
mobile | n | mobile phone | موبايل | das Handy, Handys | de mobiel, mobiels | en mobil, mobiler
computer | n | computer | كمبيوتر | der Computer, Computer | de computer, computers | en dator, datorer
internet | n | internet | إنترنت | das Internet | het internet | internet
message | n | message | رسالة | die Nachricht, Nachrichten | het bericht, berichten | ett meddelande, meddelanden
letter | n | letter | جواب | der Brief, Briefe | de brief, brieven | ett brev, brev
key | n | key | مفتاح | der Schlüssel, Schlüssel | de sleutel, sleutels | en nyckel, nycklar
bank | n | bank | بنك | die Bank, Banken | de bank, banken | en bank, banker
hairdresser | n | hairdresser | حلاق | der Friseur, Friseure | de kapper, kappers | en frisör, frisörer
dentist | n | dentist | دكتور أسنان | der Zahnarzt, Zahnärzte | de tandarts, tandartsen | en tandläkare, tandläkare
tired | adj | tired | تعبان | müde | moe | trött
awake | adj | awake | صاحي | wach | wakker | vaken
finished | adj | finished | خلص | fertig | klaar | klar
free_time | adj | free (not busy) | فاضي | frei | vrij | ledig
busy | adj | busy | مشغول | beschäftigt | bezig | upptagen
quiet | adj | quiet | هادي | leise | zacht | tyst
loud | adj | loud | عالي | laut | hard | högt
fast | adj | fast | بسرعة | schnell | snel | snabb
early | adj | early | بدري | früh | vroeg | tidig
on_time | adj | on time | في الميعاد | pünktlich | op tijd | i tid
""",
        "sentences": """
I get up at seven o'clock. | بصحى الساعة سبعة. | Ich stehe um sieben Uhr auf. | Ik sta om zeven uur op. | Jag stiger upp klockan sju.
What time is it? | الساعة كام؟ | Wie spät ist es? | Hoe laat is het? | Vad är klockan?
Today I work until five. | النهاردة هشتغل لحد خمسة. | Heute arbeite ich bis fünf. | Vandaag werk ik tot vijf uur. | I dag arbetar jag till fem.
In the evening I often sleep late. | بالليل غالبًا بنام متأخر. | Am Abend schlafe ich oft spät. | 's Avonds slaap ik vaak laat. | På kvällen sover jag ofta sent.
I wake up at six. | بصحى الساعة ستة. | Ich wache um sechs auf. | Ik word om zes uur wakker. | Jag vaknar klockan sex.
I have breakfast and go to work. | بفطر وبعدين بروح الشغل. | Ich frühstücke und gehe zur Arbeit. | Ik ontbijt en ga naar mijn werk. | Jag äter frukost och går till jobbet.
The train leaves in ten minutes. | القطر بيقوم بعد عشر دقايق. | Der Zug fährt in zehn Minuten. | De trein vertrekt over tien minuten. | Tåget går om tio minuter.
Please wait a moment. | استنى لحظة لو سمحت. | Warten Sie bitte einen Moment. | Wacht u even alstublieft. | Vänta ett ögonblick, tack.
Can you help me? | تقدر تساعدني؟ | Können Sie mir helfen? | Kunt u mij helpen? | Kan du hjälpa mig?
I call my mother every evening. | بتصل بمامتي كل مسا. | Ich rufe jeden Abend meine Mutter an. | Ik bel elke avond mijn moeder. | Jag ringer min mamma varje kväll.
I am tired and I want to rest. | أنا تعبان وعايز أرتاح. | Ich bin müde und möchte mich ausruhen. | Ik ben moe en wil uitrusten. | Jag är trött och vill vila.
The appointment is on Tuesday at nine. | الميعاد يوم التلات الساعة تسعة. | Der Termin ist am Dienstag um neun. | De afspraak is dinsdag om negen uur. | Mötet är på tisdag klockan nio.
I often forget the key. | بنسى المفتاح كتير. | Ich vergesse den Schlüssel oft. | Ik vergeet de sleutel vaak. | Jag glömmer nyckeln ofta.
Do you understand the question? | فاهم السؤال؟ | Verstehen Sie die Frage? | Begrijpt u de vraag? | Förstår du frågan?
I am busy today, sorry. | أنا مشغول النهاردة، آسف. | Ich bin heute beschäftigt, entschuldigen Sie. | Ik ben vandaag bezig, sorry. | Jag är upptagen i dag, förlåt.
The children are still awake. | العيال لسه صاحيين. | Die Kinder sind noch wach. | De kinderen zijn nog wakker. | Barnen är fortfarande vakna.
I send a message to my friend. | ببعت رسالة لصاحبي. | Ich schicke meinem Freund eine Nachricht. | Ik stuur mijn vriend een bericht. | Jag skickar ett meddelande till min vän.
""",
        "text": {
                "slug": "tagesablauf",
                "title": {
                        "de": "Ein Tag im Leben von Tom",
                        "nl": "Een dag uit het leven van Tom",
                        "sv": "En dag i Toms liv"
                },
                "body": {
                        "de": "Tom steht um sechs Uhr auf. Zuerst duscht er, dann frühstückt er mit seiner Familie. Um sieben Uhr fährt er mit dem Fahrrad zur Arbeit. Die Arbeit fängt um acht Uhr an und dauert acht Stunden. Um zwölf Uhr macht er eine Pause: er isst ein Sandwich und trinkt einen Kaffee. Am Nachmittag hat er einen Termin mit seinem Chef. Um sechs Uhr ist er fertig und geht nach Hause. Am Abend ist er oft müde. Er ruht sich aus, sieht ein bisschen fern und geht um elf Uhr ins Bett. Am Wochenende schläft er länger.",
                        "nl": "Tom staat om zes uur op. Eerst doucht hij, dan ontbijt hij met zijn familie. Om zeven uur fietst hij naar zijn werk. Het werk begint om acht uur en duurt acht uur. Om twaalf uur neemt hij pauze: hij eet een broodje en drinkt een koffie. In de namiddag heeft hij een afspraak met zijn baas. Om zes uur is hij klaar en gaat hij naar huis. 's Avonds is hij vaak moe. Hij rust uit, kijkt een beetje televisie en gaat om elf uur naar bed. In het weekend slaapt hij langer.",
                        "sv": "Tom stiger upp klockan sex. Först duschar han, sedan äter han frukost med sin familj. Klockan sju cyklar han till jobbet. Arbetet börjar klockan åtta och varar åtta timmar. Klockan tolv tar han en paus: han äter en smörgås och dricker kaffe. På eftermiddagen har han ett möte med sin chef. Klockan sex är han klar och går hem. På kvällen är han ofta trött. Han vilar, tittar lite på tv och går och lägger sig klockan elva. På helgen sover han längre."
                },
                "en": "Tom gets up at six o'clock. First he showers, then he has breakfast with his family. At seven he cycles to work. Work starts at eight and lasts eight hours. At twelve he takes a break: he eats a sandwich and drinks a coffee. In the afternoon he has an appointment with his boss. At six he is finished and goes home. In the evening he is often tired. He rests, watches a little television and goes to bed at eleven. At the weekend he sleeps longer.",
                "ar": "توم بيصحى الساعة ستة. الأول بيستحمى، وبعدين بيفطر مع أهله. الساعة سبعة بيركب العجلة ويروح الشغل. الشغل بيبدأ الساعة تمانية وبياخد تمان ساعات. الساعة اتناشر بياخد بريك: بياكل ساندوتش وبيشرب قهوة. بعد الضهر عنده ميعاد مع مديره. الساعة ستة بيخلص وبيروح البيت. بالليل بيكون تعبان كتير. بيرتاح، بيتفرج شوية تلفزيون، وبي nam الساعة حداشر. في الويك إند بينام أكتر.",
                "glossary": [
                        "wake_up",
                        "shower",
                        "have_breakfast",
                        "work",
                        "break",
                        "appointment",
                        "finished",
                        "tired",
                        "rest",
                        "watch_tv"
                ],
                "questions": {
                        "de": [
                                [
                                        "Wann steht Tom auf?",
                                        [
                                                "Um sechs Uhr",
                                                "Um sieben Uhr",
                                                "Um acht Uhr"
                                        ],
                                        "Um sechs Uhr"
                                ],
                                [
                                        "Wie fährt Tom zur Arbeit?",
                                        [
                                                "Mit dem Bus",
                                                "Mit dem Fahrrad",
                                                "Mit dem Zug"
                                        ],
                                        "Mit dem Fahrrad"
                                ],
                                [
                                        "Was isst Tom in der Pause?",
                                        [
                                                "Ein Sandwich",
                                                "Eine Suppe",
                                                "Einen Kuchen"
                                        ],
                                        "Ein Sandwich"
                                ],
                                [
                                        "Wann geht Tom ins Bett?",
                                        [
                                                "Um neun Uhr",
                                                "Um zehn Uhr",
                                                "Um elf Uhr"
                                        ],
                                        "Um elf Uhr"
                                ]
                        ],
                        "nl": [
                                [
                                        "Hoe laat staat Tom op?",
                                        [
                                                "Om zes uur",
                                                "Om zeven uur",
                                                "Om acht uur"
                                        ],
                                        "Om zes uur"
                                ],
                                [
                                        "Hoe gaat Tom naar zijn werk?",
                                        [
                                                "Met de bus",
                                                "Met de fiets",
                                                "Met de trein"
                                        ],
                                        "Met de fiets"
                                ],
                                [
                                        "Wat eet Tom in de pauze?",
                                        [
                                                "Een broodje",
                                                "Soep",
                                                "Een taart"
                                        ],
                                        "Een broodje"
                                ],
                                [
                                        "Hoe laat gaat Tom naar bed?",
                                        [
                                                "Om negen uur",
                                                "Om tien uur",
                                                "Om elf uur"
                                        ],
                                        "Om elf uur"
                                ]
                        ],
                        "sv": [
                                [
                                        "När stiger Tom upp?",
                                        [
                                                "Klockan sex",
                                                "Klockan sju",
                                                "Klockan åtta"
                                        ],
                                        "Klockan sex"
                                ],
                                [
                                        "Hur tar Tom sig till jobbet?",
                                        [
                                                "Med buss",
                                                "Med cykel",
                                                "Med tåg"
                                        ],
                                        "Med cykel"
                                ],
                                [
                                        "Vad äter Tom på rasten?",
                                        [
                                                "En smörgås",
                                                "Soppa",
                                                "En kaka"
                                        ],
                                        "En smörgås"
                                ],
                                [
                                        "När går Tom och lägger sig?",
                                        [
                                                "Klockan nio",
                                                "Klockan tio",
                                                "Klockan elva"
                                        ],
                                        "Klockan elva"
                                ]
                        ]
                }
        },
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
concert | n | concert | حفلة | das Konzert, Konzerte | het concert, concerten | en konsert, konserter
guitar | n | guitar | جيتار | die Gitarre, Gitarren | de gitaar, gitaren | en gitarr, gitarrer
sing | v | to sing | يغني | singen | zingen | sjunga
dance | v | to dance | يرقص | tanzen | dansen | dansa
paint | v | to paint | يرسم بالألوان | malen | schilderen | måla
draw | v | to draw | يرسم | zeichnen | tekenen | rita
photograph | v | to photograph | يصوّر | fotografieren | fotograferen | fotografera
cycle | v | to cycle | يركب عجلة | Rad fahren | fietsen | cykla
jog | v | to jog | يجري رياضة | joggen | joggen | jogga
sport | n | sport | رياضة | der Sport | de sport | sport
club | n | club | نادي | der Verein, Vereine | de club, clubs | en förening, föreningar
team | n | team | فريق | die Mannschaft, Mannschaften | het team, teams | ett lag, lag
game | n | game | لعبة | das Spiel, Spiele | het spel, spellen | ett spel, spel
win | v | to win | يكسب | gewinnen | winnen | vinna
lose | v | to lose | يخسر | verlieren | verliezen | förlora
ticket | n | ticket | تذكرة | die Eintrittskarte, Eintrittskarten | het kaartje, kaartjes | en biljett, biljetter
cinema | n | cinema | سينما | das Kino, Kinos | de bioscoop, bioscopen | en biograf, biografer
theatre | n | theatre | مسرح | das Theater, Theater | het theater, theaters | en teater, teatrar
hobby | n | hobby | هواية | das Hobby, Hobbys | de hobby, hobby's | en hobby, hobbies
chess | n | chess | شطرنج | das Schach | het schaken | schack
sea | n | sea | بحر | das Meer, Meere | de zee, zeeën | ett hav, hav
beach | n | beach | شط | der Strand, Strände | het strand, stranden | en strand, stränder
lake | n | lake | بحيرة | der See, Seen | het meer, meren | en sjö, sjöar
forest | n | forest | غابة | der Wald, Wälder | het bos, bossen | en skog, skogar
mountain | n | mountain | جبل | der Berg, Berge | de berg, bergen | ett berg, berg
animal | n | animal | حيوان | das Tier, Tiere | het dier, dieren | ett djur, djur
dog | n | dog | كلب | der Hund, Hunde | de hond, honden | en hund, hundar
cat | n | cat | قطة | die Katze, Katzen | de kat, katten | en katt, katter
bird | n | bird | عصفورة | der Vogel, Vögel | de vogel, vogels | en fågel, fåglar
bicycle | n | bicycle | عجلة | das Fahrrad, Fahrräder | de fiets, fietsen | en cykel, cyklar
ball | n | ball | كورة | der Ball, Bälle | de bal, ballen | en boll, bollar
novel | n | novel | رواية | der Roman, Romane | de roman, romans | en roman, romaner
newspaper | n | newspaper | جرنان | die Zeitung, Zeitungen | de krant, kranten | en tidning, tidningar
magazine | n | magazine | مجلة | die Zeitschrift, Zeitschriften | het tijdschrift, tijdschriften | en tidskrift, tidskrifter
song | n | song | أغنية | das Lied, Lieder | het lied, liedjes | en låt, låtar
free_time_n | n | free time | وقت الفراغ | die Freizeit | de vrije tijd | fritid
festival | n | festival, party | حفلة | das Fest, Feste | het feest, feesten | en fest, fester
invitation | n | invitation | دعوة | die Einladung, Einladungen | de uitnodiging, uitnodigingen | en inbjudan, inbjudningar
invite | v | to invite | يعزم | einladen | uitnodigen | bjuda in
celebrate | v | to celebrate | يحتفل | feiern | vieren | fira
give_gift | v | to give as a gift | يهدي | schenken | cadeau doen | ge bort
present | n | present, gift | هدية | das Geschenk, Geschenke | het cadeau, cadeaus | en present, presenter
bring_along | v | to bring along | يجيب معاه | mitbringen | meenemen | ta med
together | adv | together | مع بعض | zusammen | samen | tillsammans
alone | adj | alone | لوحده | allein | alleen | ensam
funny | adj | funny | مضحك | lustig | grappig | rolig
boring | adj | boring | ممل | langweilig | saai | tråkig
interesting | adj | interesting | مشوّق | interessant | interessant | intressant
great | adj | great | جامد | toll | geweldig | toppen
happy | adj | happy | مبسوط | froh | blij | glad
sad | adj | sad | زعلان | traurig | verdrietig | ledsen
rather | adv | rather | بالأحرى | lieber | liever | hellre
mostly | adv | mostly | غالبًا | meistens | meestal | oftast
sometimes | adv | sometimes | ساعات | manchmal | soms | ibland
never | adv | never | أبدًا | nie | nooit | aldrig
already | adv | already | خلاص | schon | al | redan
still | adv | still, yet | لسه | noch | nog | fortfarande
back | adv | back | راجع | zurück | terug | tillbaka
first | adv | first | الأول | zuerst | eerst | först
afterwards | adv | afterwards | بعدين | danach | daarna | sedan
""",
        "sentences": """
I like to read books. | بحب أقرا كتب. | Ich lese gern Bücher. | Ik lees graag boeken. | Jag läser gärna böcker.
Can you swim? | تعرف تعوم؟ | Kannst du schwimmen? | Kun jij zwemmen? | Kan du simma?
At the weekend I play football with friends. | في الويك إند بلعب كورة مع أصحابي. | Am Wochenende spiele ich mit Freunden Fußball. | In het weekend speel ik voetbal met vrienden. | På helgen spelar jag fotboll med vänner.
We want to see a film. | عايزين نشوف فيلم. | Wir wollen einen Film sehen. | We willen een film zien. | Vi vill se en film.
I like to play football with my team. | بحب ألعب كورة مع فريقي. | Ich spiele gern Fußball mit meiner Mannschaft. | Ik speel graag voetbal met mijn team. | Jag spelar gärna fotboll med mitt lag.
We win the game today. | هنكسب الماتش النهاردة. | Wir gewinnen heute das Spiel. | We winnen vandaag de wedstrijd. | Vi vinner matchen i dag.
Sometimes I go to the cinema. | ساعات بروح السينما. | Manchmal gehe ich ins Kino. | Soms ga ik naar de bioscoop. | Ibland går jag på bio.
Would you like to come to the concert? | تحب تيجي الحفلة؟ | Möchtest du zum Konzert kommen? | Wil je naar het concert komen? | Vill du komma till konserten?
I invite my friends to the party. | بعزم صحابي على الحفلة. | Ich lade meine Freunde zum Fest ein. | Ik nodig mijn vrienden uit voor het feest. | Jag bjuder in mina vänner till festen.
She sings very well. | هي بتغني حلو أوي. | Sie singt sehr gut. | Ze zingt heel goed. | Hon sjunger väldigt bra.
I never ride a bike in the city. | عمري ما بركب عجلة في المدينة. | Ich fahre nie Fahrrad in der Stadt. | Ik fiets nooit in de stad. | Jag cyklar aldrig i staden.
The book is boring, the film is better. | الكتاب ممل، الفيلم أحسن. | Das Buch ist langweilig, der Film ist besser. | Het boek is saai, de film is beter. | Boken är tråkig, filmen är bättre.
We celebrate together at the weekend. | بنحتفل مع بعض في الويك إند. | Wir feiern zusammen am Wochenende. | We vieren samen in het weekend. | Vi firar tillsammans på helgen.
He is alone today and he is sad. | هو لوحده النهاردة وزعلان. | Er ist heute allein und traurig. | Hij is vandaag alleen en verdrietig. | Han är ensam i dag och ledsen.
First I read, afterwards I rest. | الأول بقرا وبعدين أرتاح. | Zuerst lese ich, danach ruhe ich mich aus. | Eerst lees ik, daarna rust ik uit. | Först läser jag, sedan vilar jag.
I bring a present for the child. | هجيب هدية للطفل. | Ich bringe ein Geschenk für das Kind mit. | Ik neem een cadeau mee voor het kind. | Jag tar med en present till barnet.
""",
        "text": {
                "slug": "wochenende",
                "title": {
                        "de": "Das Wochenende von Lena",
                        "nl": "Het weekend van Lena",
                        "sv": "Lenas helg"
                },
                "body": {
                        "de": "Am Wochenende hat Lena Freizeit. Am Samstagmorgen geht sie mit dem Hund in den Park. Danach trifft sie ihre Freundin im Café. Die beiden trinken Kaffee und sprechen über das Konzert am Abend. Lena spielt Gitarre, und ihre Freundin singt gern. Am Abend gehen sie zusammen ins Konzert. Die Karten kosten zwanzig Euro. Die Musik ist laut, aber toll. Am Sonntag ist Lena allein zu Hause. Sie liest einen Roman und hört Musik. Manchmal ist das Wochenende zu kurz.",
                        "nl": "In het weekend heeft Lena vrije tijd. Op zaterdagochtend gaat ze met de hond naar het park. Daarna ontmoet ze haar vriendin in het café. Ze drinken koffie en praten over het concert vanavond. Lena speelt gitaar en haar vriendin zingt graag. 's Avonds gaan ze samen naar het concert. De kaartjes kosten twintig euro. De muziek is hard, maar geweldig. Op zondag is Lena alleen thuis. Ze leest een roman en luistert naar muziek. Soms is het weekend te kort.",
                        "sv": "På helgen har Lena fritid. På lördagsmorgonen går hon med hunden till parken. Sedan träffar hon sin vän på caféet. De dricker kaffe och pratar om konserten på kvällen. Lena spelar gitarr och hennes vän sjunger gärna. På kvällen går de tillsammans på konserten. Biljetterna kostar tjugo euro. Musiken är hög men toppen. På söndagen är Lena ensam hemma. Hon läser en roman och lyssnar på musik. Ibland är helgen för kort."
                },
                "en": "At the weekend Lena has free time. On Saturday morning she goes to the park with the dog. Afterwards she meets her friend in the café. The two drink coffee and talk about the concert in the evening. Lena plays the guitar and her friend likes to sing. In the evening they go to the concert together. The tickets cost twenty euros. The music is loud, but great. On Sunday Lena is alone at home. She reads a novel and listens to music. Sometimes the weekend is too short.",
                "ar": "في الويك إند لينا عندها وقت فراغ. صباح السبت بتروح الحديقة مع الكلب. بعدين بتقابل صاحبتها في القهوة. الاتنين بيشربوا قهوة وبيتكلموا عن الحفلة بالليل. لينا بتعزف جيتار وصاحبتها بتحب تغني. بالليل بيروحوا الحفلة مع بعض. التذاكر بعشرين يورو. الموسيقى عالية بس جامدة. يوم الحد لينا لوحدها في البيت. بتقرا رواية وبتسمع موسيقى. ساعات الويك إند بيكون قصير أوي.",
                "glossary": [
                        "free_time_n",
                        "dog",
                        "park",
                        "meet",
                        "concert",
                        "guitar",
                        "sing",
                        "ticket",
                        "loud",
                        "novel",
                        "alone"
                ],
                "questions": {
                        "de": [
                                [
                                        "Was macht Lena am Samstagmorgen?",
                                        [
                                                "Sie geht mit dem Hund in den Park",
                                                "Sie liest ein Buch",
                                                "Sie kocht"
                                        ],
                                        "Sie geht mit dem Hund in den Park"
                                ],
                                [
                                        "Wie viel kosten die Karten?",
                                        [
                                                "Zehn Euro",
                                                "Zwanzig Euro",
                                                "Fünfzig Euro"
                                        ],
                                        "Zwanzig Euro"
                                ],
                                [
                                        "Was macht Lena am Sonntag?",
                                        [
                                                "Sie liest einen Roman",
                                                "Sie geht ins Kino",
                                                "Sie arbeitet"
                                        ],
                                        "Sie liest einen Roman"
                                ],
                                [
                                        "Wie ist das Wochenende?",
                                        [
                                                "Sehr lang",
                                                "Manchmal zu kurz",
                                                "Immer langweilig"
                                        ],
                                        "Manchmal zu kurz"
                                ]
                        ],
                        "nl": [
                                [
                                        "Wat doet Lena op zaterdagochtend?",
                                        [
                                                "Ze gaat met de hond naar het park",
                                                "Ze leest een boek",
                                                "Ze kookt"
                                        ],
                                        "Ze gaat met de hond naar het park"
                                ],
                                [
                                        "Hoeveel kosten de kaartjes?",
                                        [
                                                "Tien euro",
                                                "Twintig euro",
                                                "Vijftig euro"
                                        ],
                                        "Twintig euro"
                                ],
                                [
                                        "Wat doet Lena op zondag?",
                                        [
                                                "Ze leest een roman",
                                                "Ze gaat naar de bioscoop",
                                                "Ze werkt"
                                        ],
                                        "Ze leest een roman"
                                ],
                                [
                                        "Hoe is het weekend?",
                                        [
                                                "Heel lang",
                                                "Soms te kort",
                                                "Altijd saai"
                                        ],
                                        "Soms te kort"
                                ]
                        ],
                        "sv": [
                                [
                                        "Vad gör Lena på lördagsmorgonen?",
                                        [
                                                "Hon går med hunden till parken",
                                                "Hon läser en bok",
                                                "Hon lagar mat"
                                        ],
                                        "Hon går med hunden till parken"
                                ],
                                [
                                        "Vad kostar biljetterna?",
                                        [
                                                "Tio euro",
                                                "Tjugo euro",
                                                "Femtio euro"
                                        ],
                                        "Tjugo euro"
                                ],
                                [
                                        "Vad gör Lena på söndagen?",
                                        [
                                                "Hon läser en roman",
                                                "Hon går på bio",
                                                "Hon arbetar"
                                        ],
                                        "Hon läser en roman"
                                ],
                                [
                                        "Hur är helgen?",
                                        [
                                                "Väldigt lång",
                                                "Ibland för kort",
                                                "Alltid tråkig"
                                        ],
                                        "Ibland för kort"
                                ]
                        ]
                }
        },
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
town_hall | n | town hall | محافظة | das Rathaus, Rathäuser | het stadhuis, stadhuizen | ett rådhus, rådhus
church | n | church | كنيسة | die Kirche, Kirchen | de kerk, kerken | en kyrka, kyrkor
mosque | n | mosque | جامع | die Moschee, Moscheen | de moskee, moskeeën | en moské, moskéer
hospital | n | hospital | مستشفى | das Krankenhaus, Krankenhäuser | het ziekenhuis, ziekenhuizen | ett sjukhus, sjukhus
university | n | university | جامعة | die Universität, Universitäten | de universiteit, universiteiten | ett universitet, universitet
library | n | library | مكتبة عامة | die Bibliothek, Bibliotheken | de bibliotheek, bibliotheken | ett bibliotek, bibliotek
restaurant | n | restaurant | مطعم | das Restaurant, Restaurants | het restaurant, restaurants | en restaurang, restauranger
cafe | n | café | قهوة (مكان) | das Café, Cafés | het café, cafés | ett café, caféer
post_office | n | post office | البوسطه | die Post | de post | posten
police | n | police | بوليس | die Polizei | de politie | polisen
square | n | square, place | ميدان | der Platz, Plätze | het plein, pleinen | ett torg, torg
bridge | n | bridge | كوبري | die Brücke, Brücken | de brug, bruggen | en bro, broar
corner | n | corner | ناصية | die Ecke, Ecken | de hoek, hoeken | ett hörn, hörn
building | n | building | عمارة | das Gebäude, Gebäude | het gebouw, gebouwen | en byggnad, byggnader
entrance | n | entrance | مدخل | der Eingang, Eingänge | de ingang, ingangen | en ingång, ingångar
exit | n | exit | مخرج | der Ausgang, Ausgänge | de uitgang, uitgangen | en utgång, utgångar
storey | n | floor, storey | دور | das Stockwerk, Stockwerke | de verdieping, verdiepingen | en våning, våningar
lift | n | lift | أسانسير | der Aufzug, Aufzüge | de lift, liften | en hiss, hissar
stairs | n | stairs | سلم | die Treppe, Treppen | de trap, trappen | en trappa, trappor
parking | n | car park | باركينج | der Parkplatz, Parkplätze | de parkeerplaats, parkeerplaatsen | en parkeringsplats, parkeringsplatser
traffic_light | n | traffic light | إشارة | die Ampel, Ampeln | het verkeerslicht, verkeerslichten | ett trafikljus, trafikljus
crossing | n | zebra crossing | ممر مشاه | der Zebrastreifen, Zebrastreifen | de oversteekplaats, oversteekplaatsen | ett övergångsställe, övergångsställen
centre | n | centre | وسط البلد | das Zentrum, Zentren | het centrum, centra | ett centrum, centrum
suburb | n | suburb | ضاحية | der Vorort, Vororte | de buitenwijk, buitenwijken | en förort, förorter
map | n | map of the city | خريطة | der Stadtplan, Stadtpläne | de plattegrond, plattegronden | en stadskarta, stadskartor
address | n | address | عنوان | die Adresse, Adressen | het adres, adressen | en adress, adresser
house_number | n | house number | رقم العمارة | die Hausnummer, Hausnummern | het huisnummer, huisnummers | ett husnummer, husnummer
way | n | way, route | طريق | der Weg, Wege | de weg, wegen | en väg, vägar
direction | n | direction | اتجاه | die Richtung, Richtungen | de richting, richtingen | en riktning, riktningar
bus_stop | n | bus stop | موقف | die Haltestelle, Haltestellen | de halte, haltes | en hållplats, hållplatser
underground | n | underground, metro | مترو | die U-Bahn, U-Bahnen | de metro, metro's | en tunnelbana, tunnelbanor
tram | n | tram | ترام | die Straßenbahn, Straßenbahnen | de tram, trams | en spårvagn, spårvagnar
turn | v | to turn | تلف | abbiegen | afslaan | svänga
cross | v | to cross | تعدي | überqueren | oversteken | korsa
follow | v | to follow | تتبع | folgen | volgen | följa
rent | v | to rent | يأجر | mieten | huren | hyra
move_house | v | to move house | تنقل | umziehen | verhuizen | flytta
build | v | to build | يبني | bauen | bouwen | bygga
show | v | to show | يورّي | zeigen | tonen | visa
fetch | v | to fetch | يجيب | holen | halen | hämta
nearby | adv | nearby | قريب | in der Nähe | in de buurt | i närheten
up | adv | up, above | فوق | oben | boven | uppe
down | adv | down, below | تحت | unten | beneden | nere
inside | adv | inside | جوه | drinnen | binnen | inne
outside | adv | outside | بره | draußen | buiten | ute
between | prep | between | بين | zwischen | tussen | mellan
next_to | prep | next to | جانب | neben | naast | bredvid
in_front_of | prep | in front of | قدام | vor | voor | framför
behind | prep | behind | ورا | hinter | achter | bakom
opposite | prep | opposite | قبالة | gegenüber | tegenover | mittemot
clean_adj | adj | clean | نضيف | sauber | schoon | ren
dirty | adj | dirty | وسخ | schmutzig | vies | smutsig
safe | adj | safe | آمن | sicher | veilig | säker
dangerous | adj | dangerous | خطر | gefährlich | gevaarlijk | farlig
famous | adj | famous | مشهور | berühmt | beroemd | berömd
modern | adj | modern | مودرن | modern | modern | modern
calm | adj | calm | هادي | ruhig | rustig | lugn
full | adj | full | مليان | voll | vol | full
empty | adj | empty | فاضي | leer | leeg | tom
historic | adj | historic | تاريخي | historisch | historisch | historisk
nice | adj | nice | لطيف | nett | aardig | trevlig
important | adj | important | مهم | wichtig | belangrijk | viktig
""",
        "sentences": """
Excuse me, where is the station? | لو سمحت، المحطة فين؟ | Entschuldigung, wo ist der Bahnhof? | Pardon, waar is het station? | Ursäkta, var ligger stationen?
Go straight on and then left. | امشي على طول وبعدين شمال. | Gehen Sie geradeaus und dann links. | Ga rechtdoor en dan links. | Gå rakt fram och sedan till vänster.
The pharmacy is next to the bank. | الصيدلية جنب البنك. | Die Apotheke ist neben der Bank. | De apotheek is naast de bank. | Apoteket ligger bredvid banken.
Is the museum far? No, it is near. | المتحف بعيد؟ لأ، قريب. | Ist das Museum weit? Nein, es ist nah. | Is het museum ver? Nee, het is dichtbij. | Ligger museet långt bort? Nej, det ligger nära.
Where is the town hall, please? | المحافظة فين لو سمحت؟ | Wo ist bitte das Rathaus? | Waar is het stadhuis, alstublieft? | Var ligger rådhuset, tack?
The hospital is near the station. | المستشفى قريب من المحطة. | Das Krankenhaus ist in der Nähe vom Bahnhof. | Het ziekenhuis is dicht bij het station. | Sjukhuset ligger nära stationen.
Turn left at the traffic light. | خد شمال عند الإشارة. | Biegen Sie an der Ampel links ab. | Sla linksaf bij het verkeerslicht. | Sväng vänster vid trafikljuset.
The library is on the second floor. | المكتبة في الدور التاني. | Die Bibliothek ist im zweiten Stockwerk. | De bibliotheek is op de tweede verdieping. | Biblioteket ligger på andra våningen.
Is there a lift in the building? | في أسانسير في العمارة؟ | Gibt es einen Aufzug im Gebäude? | Is er een lift in het gebouw? | Finns det en hiss i byggnaden?
The cafe is opposite the church. | القهوة قبالة الكنيسة. | Das Café ist gegenüber der Kirche. | Het café is tegenover de kerk. | Caféet ligger mittemot kyrkan.
The street is dirty and dangerous. | الشارع وسخ وخطر. | Die Straße ist schmutzig und gefährlich. | De straat is vies en gevaarlijk. | Gatan är smutsig och farlig.
This quarter is very calm. | المنطقة دي هادية أوي. | Dieses Viertel ist sehr ruhig. | Deze wijk is heel rustig. | Det här området är väldigt lugnt.
The metro is full in the morning. | المترو مليان الصبح. | Die U-Bahn ist morgens voll. | De metro is vol in de ochtend. | Tunnelbanan är full på morgonen.
My address is Green Street 12. | عنواني شارع الأخضر 12. | Meine Adresse ist Grüne Straße zwölf. | Mijn adres is Groene Straat twaalf. | Min adress är Gröna gatan tolv.
The museum is famous and historic. | المتحف مشهور وتاريخي. | Das Museum ist berühmt und historisch. | Het museum is beroemd en historisch. | Museet är berömt och historiskt.
The post office is behind the square. | البوسطه ورا الميدان. | Die Post ist hinter dem Platz. | De post is achter het plein. | Posten ligger bakom torget.
""",
        "text": {
                "slug": "meine_stadt",
                "title": {
                        "de": "Meine Stadt",
                        "nl": "Mijn stad",
                        "sv": "Min stad"
                },
                "body": {
                        "de": "Ich wohne in einer kleinen Stadt. Das Zentrum ist nicht groß, aber es ist schön. Es gibt eine Kirche, ein Rathaus und einen Marktplatz. Meine Wohnung ist im dritten Stockwerk, und es gibt keinen Aufzug. Das ist nicht so gut. Neben dem Rathaus ist die Bibliothek. Gegenüber ist ein Café, dort trinke ich oft Kaffee. Hinter dem Bahnhof ist ein Park. Am Abend ist die Straße ruhig und sauber. Die Polizei ist in der Nähe, die Stadt ist sicher. Nur die Brücke ist alt und ein bisschen gefährlich.",
                        "nl": "Ik woon in een kleine stad. Het centrum is niet groot, maar het is mooi. Er is een kerk, een stadhuis en een marktplein. Mijn woning is op de derde verdieping en er is geen lift. Dat is niet zo goed. Naast het stadhuis is de bibliotheek. Tegenover is een café, daar drink ik vaak koffie. Achter het station is een park. 's Avonds is de straat rustig en schoon. De politie is in de buurt, de stad is veilig. Alleen de brug is oud en een beetje gevaarlijk.",
                        "sv": "Jag bor i en liten stad. Centrum är inte stort, men det är vackert. Det finns en kyrka, ett rådhus och ett torg. Min lägenhet ligger på tredje våningen och det finns ingen hiss. Det är inte så bra. Bredvid rådhuset ligger biblioteket. Mittemot finns ett café, där dricker jag ofta kaffe. Bakom stationen finns en park. På kvällen är gatan lugn och ren. Polisen är i närheten, staden är säker. Bara bron är gammal och lite farlig."
                },
                "en": "I live in a small town. The centre is not big, but it is pretty. There is a church, a town hall and a market square. My flat is on the third floor and there is no lift. That is not so good. Next to the town hall is the library. Opposite is a café where I often drink coffee. Behind the station there is a park. In the evening the street is quiet and clean. The police are nearby, the town is safe. Only the bridge is old and a little dangerous.",
                "ar": "أنا ساكن في مدينة صغيرة. وسط البلد مش كبير بس حلو. فيه كنيسة ومحافظة وميدان. شقتي في الدور التالت ومفيش أسانسير. ده مش أحسن حاجة. جانب المحافظة فيه المكتبة. قبالة المكان ده قهوة، بشرب فيها كتير. ورا المحطة فيه حديقة. بالليل الشارع هادي ونضيف. البوليس قريب، المدينة آمنة. بس الكوبري قديم وشوية خطر.",
                "glossary": [
                        "centre",
                        "church",
                        "town_hall",
                        "square",
                        "storey",
                        "lift",
                        "library",
                        "opposite",
                        "behind",
                        "clean",
                        "safe",
                        "bridge"
                ],
                "questions": {
                        "de": [
                                [
                                        "Auf welchem Stockwerk ist die Wohnung?",
                                        [
                                                "Im ersten",
                                                "Im dritten",
                                                "Im fünften"
                                        ],
                                        "Im dritten"
                                ],
                                [
                                        "Gibt es einen Aufzug?",
                                        [
                                                "Ja",
                                                "Nein",
                                                "Nur am Tag"
                                        ],
                                        "Nein"
                                ],
                                [
                                        "Wo ist die Bibliothek?",
                                        [
                                                "Neben dem Rathaus",
                                                "Hinter dem Bahnhof",
                                                "Gegenüber dem Café"
                                        ],
                                        "Neben dem Rathaus"
                                ],
                                [
                                        "Wie ist die Brücke?",
                                        [
                                                "Neu und sicher",
                                                "Alt und ein bisschen gefährlich",
                                                "Sehr breit"
                                        ],
                                        "Alt und ein bisschen gefährlich"
                                ]
                        ],
                        "nl": [
                                [
                                        "Op welke verdieping is de woning?",
                                        [
                                                "Op de eerste",
                                                "Op de derde",
                                                "Op de vijfde"
                                        ],
                                        "Op de derde"
                                ],
                                [
                                        "Is er een lift?",
                                        [
                                                "Ja",
                                                "Nee",
                                                "Alleen overdag"
                                        ],
                                        "Nee"
                                ],
                                [
                                        "Waar is de bibliotheek?",
                                        [
                                                "Naast het stadhuis",
                                                "Achter het station",
                                                "Tegenover het café"
                                        ],
                                        "Naast het stadhuis"
                                ],
                                [
                                        "Hoe is de brug?",
                                        [
                                                "Nieuw en veilig",
                                                "Oud en een beetje gevaarlijk",
                                                "Heel breed"
                                        ],
                                        "Oud en een beetje gevaarlijk"
                                ]
                        ],
                        "sv": [
                                [
                                        "Vilken våning ligger lägenheten på?",
                                        [
                                                "Första",
                                                "Tredje",
                                                "Femte"
                                        ],
                                        "Tredje"
                                ],
                                [
                                        "Finns det en hiss?",
                                        [
                                                "Ja",
                                                "Nej",
                                                "Bara på dagen"
                                        ],
                                        "Nej"
                                ],
                                [
                                        "Var ligger biblioteket?",
                                        [
                                                "Bredvid rådhuset",
                                                "Bakom stationen",
                                                "Mittemot caféet"
                                        ],
                                        "Bredvid rådhuset"
                                ],
                                [
                                        "Hur är bron?",
                                        [
                                                "Ny och säker",
                                                "Gammal och lite farlig",
                                                "Väldigt bred"
                                        ],
                                        "Gammal och lite farlig"
                                ]
                        ]
                }
        },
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
airport | n | airport | مطار | der Flughafen, Flughäfen | de luchthaven, luchthavens | en flygplats, flygplatser
platform | n | platform | رصيف | der Bahnsteig, Bahnsteige | het perron, perrons | en perrong, perronger
track | n | track | قضبان | das Gleis, Gleise | het spoor, sporen | ett spår, spår
timetable | n | timetable | جدول المواعيد | der Fahrplan, Fahrpläne | de dienstregeling, dienstregelingen | en tidtabell, tidtabeller
delay | n | delay | تأخير | die Verspätung, Verspätungen | de vertraging, vertragingen | en försening, förseningar
arrival | n | arrival | وصول | die Ankunft, Ankünfte | de aankomst, aankomsten | en ankomst, ankomster
connection | n | connection | توصيلة | der Anschluss, Anschlüsse | de aansluiting, aansluitingen | en anslutning, anslutningar
return_ticket | n | return ticket | تذكرة رايح جاي | die Rückfahrkarte, Rückfahrkarten | het retourtje, retourtjes | en returbiljett, returbiljetter
seat | n | seat | كرسي | der Sitzplatz, Sitzplätze | de zitplaats, zitplaatsen | en sittplats, sittplatser
luggage | n | luggage | شنط السفر | das Gepäck | de bagage | bagage
passport | n | passport | باسبور | der Pass, Pässe | het paspoort, paspoorten | ett pass, pass
id_card | n | identity card | بطاقة | der Ausweis, Ausweise | de identiteitskaart, identiteitskaarten | ett ID-kort, ID-kort
visa | n | visa | تأشيرة | das Visum, Visa | het visum, visa | ett visum, visum
border | n | border | حدود | die Grenze, Grenzen | de grens, grenzen | en gräns, gränser
customs | n | customs | الجمرك | der Zoll | de douane | tullen
flight | n | flight | رحلة طيران | der Flug, Flüge | de vlucht, vluchten | ett flyg, flyg
boarding_pass | n | boarding pass | بطاقة الصعود | die Bordkarte, Bordkarten | de instapkaart, instapkaarten | ett boardingkort, boardingkort
pilot | n | pilot | طيار | der Pilot, Piloten | de piloot, piloten | en pilot, piloter
passenger | n | passenger | مسافر | der Fahrgast, Fahrgäste | de passagier, passagiers | en passagerare, passagerare
driver | n | driver | سواق | der Fahrer, Fahrer | de bestuurder, bestuurders | en förare, förare
reservation | n | reservation | حجز | die Reservierung, Reservierungen | de reservering, reserveringen | en bokning, bokningar
book_v | v | to book | يحجز | buchen | boeken | boka
cancel | v | to cancel | يلغي | stornieren | annuleren | avboka
miss_train | v | to miss (a train) | يفوته | verpassen | missen | missa
arrive | v | to arrive | يوصل | ankommen | aankomen | anlända
leave_v | v | to depart | يقوم | abfahren | vertrekken | avgå
travel_agency | n | travel agency | مكتب سفر | das Reisebüro, Reisebüros | het reisbureau, reisbureaus | en resebyrå, resebyråer
holidays | n | school holidays | أجازة | die Ferien | de vakantie, vakanties | ett lov, lov
trip | n | trip | رحلة | die Reise, Reisen | de reis, reizen | en resa, resor
tour | n | tour | جولة | die Tour, Touren | de toer, toeren | en tur, turer
sight | n | sight, landmark | مكان سياحي | die Sehenswürdigkeit, Sehenswürdigkeiten | de bezienswaardigheid, bezienswaardigheden | en sevärdhet, sevärdheter
guide | n | guide | مرشد | der Reiseführer, Reiseführer | de gids, gidsen | en guide, guider
group | n | group | مجموعة | die Gruppe, Gruppen | de groep, groepen | en gruppe, grupper
abroad | adv | abroad | بره البلد | im Ausland | in het buitenland | utomlands
village | n | village | قرية | das Dorf, Dörfer | het dorp, dorpen | en by, byar
capital | n | capital city | عاصمة | die Hauptstadt, Hauptstädte | de hoofdstad, hoofdsteden | en huvudstad, huvudstäder
island | n | island | جزيرة | die Insel, Inseln | het eiland, eilanden | en ö, öar
coast | n | coast | ساحل | die Küste, Küsten | de kust, kusten | en kust, kuster
north | n | north | شمال | der Norden | het noorden | norr
south | n | south | جنوب | der Süden | het zuiden | söder
east | n | east | شرق | der Osten | het oosten | öster
west | n | west | غرب | der Westen | het westen | väster
rain | n | rain | مطر | der Regen | de regen | regn
sun | n | sun | شمس | die Sonne, Sonnen | de zon, zonnen | en sol, solar
wind | n | wind | ريح | der Wind, Winde | de wind, winden | en vind, vindar
snow | n | snow | تلج | der Schnee | de sneeuw | snö
weather | n | weather | جو | das Wetter | het weer | väder
warm | adj | warm | دافي | warm | warm | varm
cold | adj | cold | بارد | kalt | koud | kall
degree | n | degree | درجة | das Grad, Grad | de graad, graden | en grad, grader
forecast | n | forecast | توقعات الجو | die Vorhersage, Vorhersagen | de voorspelling, voorspellingen | en prognos, prognoser
umbrella | n | umbrella | شمسية | der Regenschirm, Regenschirme | de paraplu, paraplu's | ett paraply, paraplyer
""",
        "sentences": """
I go to work by train. | بروح الشغل بالقطر. | Ich fahre mit dem Zug zur Arbeit. | Ik ga met de trein naar mijn werk. | Jag åker tåg till jobbet.
We have to buy a ticket. | لازم نشتري تذكرة. | Wir müssen eine Fahrkarte kaufen. | We moeten een kaartje kopen. | Vi måste köpa en biljett.
When does the bus leave? | الأتوبيس بيقوم إمتى؟ | Wann fährt der Bus ab? | Wanneer vertrekt de bus? | När går bussen?
In the holidays we fly to Sweden. | في الإجازة هنسافر السويد بالطيارة. | Im Urlaub fliegen wir nach Schweden. | In de vakantie vliegen we naar Zweden. | På semestern flyger vi till Sverige.
The flight to Berlin is delayed. | الطيارة لبرلين متأخرة. | Der Flug nach Berlin hat Verspätung. | De vlucht naar Berlijn heeft vertraging. | Flyget till Berlin är försenat.
I book a return ticket to Stockholm. | بحجز تذكرة رايح جاي لستوكهولم. | Ich buche eine Rückfahrkarte nach Stockholm. | Ik boek een retourtje naar Stockholm. | Jag bokar en returbiljett till Stockholm.
Where is the platform for the train? | رصيف القطر فين؟ | Wo ist der Bahnsteig für den Zug? | Waar is het perron voor de trein? | Var är perrongen för tåget?
I have two suitcases and one bag. | معايا شنطتين وشنطة. | Ich habe zwei Koffer und eine Tasche. | Ik heb twee koffers en een tas. | Jag har två resväskor och en väska.
Show me your passport, please. | باسبورك لو سمحت. | Ihren Pass, bitte. | Uw paspoort, alstublieft. | Ditt pass, tack.
The weather is cold and it rains. | الجو بارد وبيشتّي. | Das Wetter ist kalt und es regnet. | Het weer is koud en het regt. | Vädret är kallt och det regnar.
Take an umbrella, it will rain. | خد شمسية، هتمطر. | Nimm einen Regenschirm, es wird regnen. | Neem een paraplu, het gaat regenen. | Ta ett paraply, det ska regna.
Today it is twenty degrees. | النهاردة عشرين درجة. | Heute sind es zwanzig Grad. | Vandaag is het twintig graden. | I dag är det tjugo grader.
The island is in the south. | الجزيرة في الجنوب. | Die Insel liegt im Süden. | Het eiland ligt in het zuiden. | Ön ligger i söder.
I cancel the reservation today. | بلغي الحجز النهاردة. | Ich storniere die Reservierung heute. | Ik annuleer de reservering vandaag. | Jag avbokar bokningen i dag.
The village is on the coast. | القرية على الساحل. | Das Dorf liegt an der Küste. | Het dorp ligt aan de kust. | Byn ligger vid kusten.
We arrive at nine in the morning. | بنوصل تسعة الصبح. | Wir kommen um neun Uhr morgens an. | We komen om negen uur 's ochtends aan. | Vi anländer klockan nio på morgonen.
""",
        "text": {
                "slug": "hamburg",
                "title": {
                        "de": "Eine Reise nach Hamburg",
                        "nl": "Een reis naar Hamburg",
                        "sv": "En resa till Hamburg"
                },
                "body": {
                        "de": "Familie Weber macht Urlaub in Hamburg. Sie fahren mit dem Zug, die Fahrt dauert vier Stunden. Der Zug hat zwanzig Minuten Verspätung. Am Bahnhof nehmen sie ein Taxi zum Hotel. Das Wetter ist kalt und es regnet. Am ersten Tag besuchen sie den Hafen und essen Fisch. Am zweiten Tag regnet es nicht, und sie machen eine Tour durch die Stadt. Die Sehenswürdigkeiten sind berühmt. Am Abend kaufen sie ein Souvenir und eine Fahrkarte für die Rückfahrt. Sie haben keinen Koffer verloren, alles ist gut.",
                        "nl": "Familie Weber gaat op vakantie naar Hamburg. Ze gaan met de trein, de rit duurt vier uur. De trein heeft twintig minuten vertraging. Op het station nemen ze een taxi naar het hotel. Het weer is koud en het regent. Op de eerste dag bezoeken ze de haven en eten ze vis. Op de tweede dag regent het niet en maken ze een toer door de stad. De bezienswaardigheden zijn beroemd. 's Avonds kopen ze een souvenirtje en een kaartje voor de terugreis. Ze zijn geen koffer kwijt, alles is goed.",
                        "sv": "Familjen Weber åker på semester till Hamburg. De tar tåget, resan tar fyra timmar. Tåget är tjugo minuter försenat. På stationen tar de en taxi till hotellet. Vädret är kallt och det regnar. Första dagen besöker de hamnen och äter fisk. Andra dagen regnar det inte och de gör en tur genom staden. Sevärdheterna är berömda. På kvällen köper de en souvenir och en biljett för hemresan. De har inte tappat någon resväska, allt är bra."
                },
                "en": "The Weber family is on holiday in Hamburg. They go by train, the journey takes four hours. The train is twenty minutes late. At the station they take a taxi to the hotel. The weather is cold and it rains. On the first day they visit the harbour and eat fish. On the second day it does not rain and they do a tour of the city. The sights are famous. In the evening they buy a souvenir and a ticket for the journey back. They have not lost a suitcase, everything is fine.",
                "ar": "عيلة ڤيبر في أجازة في هامبورج. بيروحوا بالقطر، الرحلة بتاخد أربع ساعات. القطر متأخر عشرين دقيقة. في المحطة بياخدوا تاكسي للفندق. الجو بارد وبيشتّي. أول يوم بيزوروا الميناء وبيأكلوا سمك. تاني يوم مفيش مطر وبيروحوا جولة في المدينة. الأماكن السياحية مشهورة. بالليل بيشتروا تذكار وتذكرة للرجوع. مغلطوش ولا شنطة، كله تمام.",
                "glossary": [
                        "travel",
                        "train",
                        "delay",
                        "trip",
                        "sight",
                        "weather",
                        "rain",
                        "cold",
                        "tour",
                        "ticket",
                        "luggage"
                ],
                "questions": {
                        "de": [
                                [
                                        "Wie fahren sie nach Hamburg?",
                                        [
                                                "Mit dem Auto",
                                                "Mit dem Zug",
                                                "Mit dem Flugzeug"
                                        ],
                                        "Mit dem Zug"
                                ],
                                [
                                        "Wie lange dauert die Fahrt?",
                                        [
                                                "Zwei Stunden",
                                                "Vier Stunden",
                                                "Sechs Stunden"
                                        ],
                                        "Vier Stunden"
                                ],
                                [
                                        "Was machen sie am ersten Tag?",
                                        [
                                                "Sie gehen ins Museum",
                                                "Sie besuchen den Hafen",
                                                "Sie kaufen Kleidung"
                                        ],
                                        "Sie besuchen den Hafen"
                                ],
                                [
                                        "Wie ist das Wetter am zweiten Tag?",
                                        [
                                                "Es regnet",
                                                "Es schneit",
                                                "Es regnet nicht"
                                        ],
                                        "Es regnet nicht"
                                ]
                        ],
                        "nl": [
                                [
                                        "Hoe gaan ze naar Hamburg?",
                                        [
                                                "Met de auto",
                                                "Met de trein",
                                                "Met het vliegtuig"
                                        ],
                                        "Met de trein"
                                ],
                                [
                                        "Hoe lang duurt de rit?",
                                        [
                                                "Twee uur",
                                                "Vier uur",
                                                "Zes uur"
                                        ],
                                        "Vier uur"
                                ],
                                [
                                        "Wat doen ze op de eerste dag?",
                                        [
                                                "Ze gaan naar het museum",
                                                "Ze bezoeken de haven",
                                                "Ze kopen kleding"
                                        ],
                                        "Ze bezoeken de haven"
                                ],
                                [
                                        "Hoe is het weer op de tweede dag?",
                                        [
                                                "Het regent",
                                                "Het sneeuwt",
                                                "Het regent niet"
                                        ],
                                        "Het regent niet"
                                ]
                        ],
                        "sv": [
                                [
                                        "Hur åker de till Hamburg?",
                                        [
                                                "Med bil",
                                                "Med tåg",
                                                "Med flyg"
                                        ],
                                        "Med tåg"
                                ],
                                [
                                        "Hur lång tid tar resan?",
                                        [
                                                "Två timmar",
                                                "Fyra timmar",
                                                "Sex timmar"
                                        ],
                                        "Fyra timmar"
                                ],
                                [
                                        "Vad gör de första dagen?",
                                        [
                                                "De går på museum",
                                                "De besöker hamnen",
                                                "De köper kläder"
                                        ],
                                        "De besöker hamnen"
                                ],
                                [
                                        "Hur är vädret andra dagen?",
                                        [
                                                "Det regnar",
                                                "Det snöar",
                                                "Det regnar inte"
                                        ],
                                        "Det regnar inte"
                                ]
                        ]
                }
        },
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
hand | n | hand | إيد | die Hand, Hände | de hand, handen | en hand, händer
finger | n | finger | صباع | der Finger, Finger | de vinger, vingers | ett finger, fingrar
eye | n | eye | عين | das Auge, Augen | het oog, ogen | ett öga, ögon
ear | n | ear | ودن | das Ohr, Ohren | het oor, oren | ett öra, öron
nose | n | nose | مناخير | die Nase, Nasen | de neus, neuzen | en näsa, näsor
mouth | n | mouth | بق | der Mund, Münder | de mond, monden | en mun, munnar
tooth | n | tooth | سن | der Zahn, Zähne | de tand, tanden | en tand, tänder
back_body | n | back | ضهر | der Rücken, Rücken | de rug, ruggen | en rygg, ryggar
neck | n | neck | رقبة | der Hals, Hälse | de nek, nekken | en hals, halsar
heart | n | heart | قلب | das Herz, Herzen | het hart, harten | ett hjärta, hjärtan
hair | n | hair | شعر | das Haar, Haare | het haar, haren | ett hår, hår
foot | n | foot | رجل | der Fuß, Füße | de voet, voeten | en fot, fötter
knee | n | knee | ركبة | das Knie, Knie | de knie, knieën | ett knä, knän
shoulder | n | shoulder | كتف | die Schulter, Schultern | de schouder, schouders | en axel, axlar
skin | n | skin | جلد | die Haut, Häute | de huid, huiden | en hud, hudar
blood | n | blood | دم | das Blut | het bloed | blod
cough | v | to cough | يكح | husten | hoesten | hosta
sneeze | v | to sneeze | يعطس | niesen | niezen | nysa
cold_illness | n | a cold | زكام | die Erkältung, Erkältungen | de verkoudheid, verkoudheden | en förkylning, förkylningar
flu | n | flu | أنفلونزا | die Grippe | de griep | influensan
allergy | n | allergy | حساسية | die Allergie, Allergien | de allergie, allergieën | en allergi, allergier
wound | n | wound | جرح | die Wunde, Wunden | de wond, wonden | ett sår, sår
accident | n | accident | حادثة | der Unfall, Unfälle | het ongeluk, ongelukken | en olycka, olyckor
prescription | n | prescription | روشتة | das Rezept, Rezepte | het recept, recepten | ett recept, recept
tablet | n | tablet, pill | قرص | die Tablette, Tabletten | de tablet, tabletten | en tablett, tabletter
plaster | n | plaster | بلاستر | das Pflaster, Pflaster | de pleister, pleisters | ett plåster, plåster
injection | n | injection | حقنة | die Spritze, Spritzen | de injectie, injecties | en spruta, sprutor
emergency | n | emergency room | طوارئ | die Notaufnahme, Notaufnahmen | de eerste hulp | en akutmottagning, akutmottagningar
examination | n | examination | كشف | die Untersuchung, Untersuchungen | het onderzoek, onderzoeken | en undersökning, undersökningar
treatment | n | treatment | علاج | die Behandlung, Behandlungen | de behandeling, behandelingen | en behandling, behandlingar
health_insurance | n | health insurance | تأمين صحي | die Krankenkasse, Krankenkassen | de zorgverzekering, zorgverzekeringen | en försäkring, försäkringar
weak | adj | weak | ضعيف | schwach | zwak | svag
strong | adj | strong | قوي | stark | sterk | stark
better | adj | better | أحسن | besser | beter | bättre
worse | adj | worse | أوحش | schlechter | slechter | sämre
painful | adj | painful | مؤلم | schmerzhaft | pijnlijk | smärtsam
healthy | adj | healthy | صحي | gesund_life | gezond | nyttig
headache | n | headache | صداع | die Kopfschmerzen | de hoofdpijn | huvudvärk
sore_throat | n | sore throat | التهاب زور | die Halsschmerzen | de keelpijn | halsont
stomach_ache | n | stomach ache | مغص | die Bauchschmerzen | de buikpijn | magont
toothache | n | toothache | وجع سنان | die Zahnschmerzen | de tandpijn | tandvärk
fever_temp | n | temperature | حرارة | das Fieber | de koorts | feber
rest_v | v | to rest, to lie down | يستريح | sich ausruhen | uitrusten | vila
breathe | v | to breathe | يتنفس | atmen | ademen | andas
feel | v | to feel | يحس | sich fühlen | zich voelen | känna sig
hurt_self | v | to injure oneself | يتأذى | sich verletzen | zich bezeren | skada sig
sleep_v | v | to sleep enough | ينام كفاية | ausschlafen | uitslapen | sova ut
""",
        "sentences": """
My head hurts. | راسي بتوجعني. | Mein Kopf tut weh. | Mijn hoofd doet pijn. | Jag har ont i huvudet.
I am ill and have a fever. | أنا عيان وعندي سخونية. | Ich bin krank und habe Fieber. | Ik ben ziek en heb koorts. | Jag är sjuk och har feber.
You should go to the doctor. | المفروض تروح للدكتور. | Du sollst zum Arzt gehen. | Je moet naar de dokter gaan. | Du borde gå till läkaren.
Take this medicine three times a day. | خد الدوا ده تلات مرات في اليوم. | Nehmen Sie das Medikament dreimal am Tag. | Neem dit medicijn drie keer per dag. | Ta det här läkemedlet tre gånger om dagen.
My head hurts and I have a fever. | دماغي بتوجعني وعندي حرارة. | Mein Kopf tut weh und ich habe Fieber. | Mijn hoofd doet pijn en ik heb koorts. | Jag har ont i huvudet och feber.
I have a sore throat and I cough. | عندي التهاب في زوري وبكح. | Ich habe Halsschmerzen und huste. | Ik heb keelpijn en ik hoest. | Jag har ont i halsen och hostar.
Do I need a prescription? | محتاج روشتة؟ | Brauche ich ein Rezept? | Heb ik een recept nodig? | Behöver jag ett recept?
Take one tablet in the morning. | خد قرص الصبح. | Nehmen Sie morgens eine Tablette. | Neem 's ochtends een tablet. | Ta en tablett på morgonen.
The doctor examines my back. | الدكتور بيكشف على ضهري. | Der Arzt untersucht meinen Rücken. | De dokter onderzoekt mijn rug. | Läkaren undersöker min rygg.
I am allergic to this medicine. | عندي حساسية من الدوا ده. | Ich bin allergisch gegen dieses Medikament. | Ik ben allergisch voor dit medicijn. | Jag är allergisk mot det här läkemedlet.
My knee hurts after the accident. | ركبتي بتوجعني بعد الحادثة. | Mein Knie tut nach dem Unfall weh. | Mijn knie doet pijn na het ongeluk. | Mitt knä gör ont efter olyckan.
You must rest for two days. | لازم ترتاح يومين. | Sie müssen sich zwei Tage ausruhen. | U moet twee dagen uitrusten. | Du måste vila i två dagar.
I feel better today, thank you. | حاسس إني أحسن النهاردة، شكرًا. | Ich fühle mich heute besser, danke. | Ik voel me vandaag beter, bedankt. | Jag känner mig bättre i dag, tack.
The child is ill, we go to the doctor. | الطفل عيان، هنروح للدكتور. | Das Kind ist krank, wir gehen zum Arzt. | Het kind is ziek, we gaan naar de dokter. | Barnet är sjukt, vi går till läkaren.
I have toothache since yesterday. | عندي وجع سنان من إمبارح. | Ich habe seit gestern Zahnschmerzen. | Ik heb sinds gisteren tandpijn. | Jag har tandvärk sedan i går.
My insurance covers the treatment. | تأميني بيغطي العلاج. | Meine Krankenkasse zahlt die Behandlung. | Mijn zorgverzekering dekt de behandeling. | Min försäkring täcker behandlingen.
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
job | n | job | وظيفة | die Stelle, Stellen | de baan, banen | en tjänst, tjänster
profession | n | profession | مهنة | der Beruf, Berufe | het beroep, beroepen | ett yrke, yrken
company | n | company | شركة | die Firma, Firmen | het bedrijf, bedrijven | ett företag, företag
meeting | n | meeting | اجتماع | die Besprechung, Besprechungen | de vergadering, vergaderingen | ett möte, möten
salary | n | salary | مرتب | das Gehalt, Gehälter | het salaris, salarissen | en lön, löner
contract | n | contract | عقد | der Vertrag, Verträge | het contract, contracten | ett kontrakt, kontrakt
working_hours | n | working hours | ساعات الشغل | die Arbeitszeit, Arbeitszeiten | de werktijd, werktijden | en arbetstid, arbetstider
overtime | n | overtime | ساعات إضافية | die Überstunden | het overwerk | övertid
part_time | n | part time | دوام جزئي | die Teilzeit | de deeltijd | deltid
full_time | n | full time | دوام كامل | die Vollzeit | de voltijd | heltid
training | n | training, education | تدريب | die Ausbildung, Ausbildungen | de opleiding, opleidingen | en utbildning, utbildningar
experience | n | experience | خبرة | die Erfahrung, Erfahrungen | de ervaring, ervaringen | en erfarenhet, erfarenheter
application | n | application | تقديم لوظيفة | die Bewerbung, Bewerbungen | de sollicitatie, sollicitaties | en ansökan, ansökningar
apply | v | to apply | يقدم على وظيفة | sich bewerben | solliciteren | söka
interview | n | job interview | مقابلة عمل | das Vorstellungsgespräch, Vorstellungsgespräche | het sollicitatiegespräch, sollicitatiegespräche | en intervju, intervjuer
cv | n | CV | سيرة ذاتية | der Lebenslauf, Lebensläufe | het cv, cv's | ett cv, cv
employer | n | employer | صاحب العمل | der Arbeitgeber, Arbeitgeber | de werkgever, werkgevers | en arbetsgivare, arbetsgivare
employee | n | employee | موظف | der Arbeitnehmer, Arbeitnehmer | de werknemer, werknemers | en anställd, anställda
task | n | task | مهمة | die Aufgabe, Aufgaben | de taak, taken | en uppgift, uppgifter
project | n | project | مشروع | das Projekt, Projekte | het project, projecten | ett projekt, projekt
deadline | n | deadline | ميعاد التسليم | die Frist, Fristen | de deadline, deadlines | en deadline, deadlines
report | n | report | تقرير | der Bericht, Berichte | het rapport, rapporten | en rapport, rapporter
email | n | email | إيميل | die E-Mail, E-Mails | de e-mail, e-mails | ett mejl, mejl
call_n | n | phone call | مكالمة | das Telefonat, Telefonate | het telefoongesprek, telefoongesprekken | ett telefonsamtal, telefonsamtal
customer | n | customer | عميل | der Kunde, Kunden | de klant, klanten | en kund, kunder
order_n | n | order | طلب | die Bestellung, Bestellungen | de bestelling, bestellingen | en beställning, beställningar
staff | n | staff | فريق العمل | das Personal | het personeel | personal
department | n | department | قسم | die Abteilung, Abteilungen | de afdeling, afdelingen | en avdelning, avdelningar
earn | v | to earn | يكسب | verdienen | verdienen | tjäna
hire | v | to hire | يوظّف | einstellen | aannemen | anställa
dismiss | v | to dismiss | يفصل | entlassen | ontslaan | avskeda
resign | v | to resign | يستقيل | kündigen | ontslag nemen | säga upp sig
retire | v | to retire | يتقاعد | in Rente gehen | met pensioen gaan | gå i pension
organise | v | to organise | ينظّم | organisieren | organiseren | organisera
plan_v | v | to plan | يخطط | planen | plannen | planera
decide | v | to decide | يقرر | entscheiden | beslissen | bestämma
discuss | v | to discuss | يناقش | diskutieren | discussiëren | diskutera
agree | v | to agree | يوافق | zustimmen | instemmen | hålla med
translate | v | to translate | يترجم | übersetzen | vertalen | översätta
print | v | to print | يطبع | drucken | printen | skriva ut
copy | v | to copy | ينسخ | kopieren | kopiëren | kopiera
study | v | to study | يدرس | studieren | studeren | studera
teach | v | to teach | يدرّس | unterrichten | lesgeven | undervisa
exam | n | exam | امتحان | die Prüfung, Prüfungen | het examen, examens | en tenta, tentor
grade | n | grade | درجة | die Note, Noten | het cijfer, cijfers | ett betyg, betyg
homework | n | homework | واجب | die Hausaufgabe, Hausaufgaben | het huiswerk | en läxa, läxor
course | n | course | كورس | der Kurs, Kurse | de cursus, cursussen | en kurs, kurser
subject | n | school subject | مادة | das Fach, Fächer | het vak, vakken | ett ämne, ämnen
notebook | n | notebook | كشكول | das Heft, Hefte | het schrift, schriften | ett häfte, häften
pen | n | pen | قلم | der Stift, Stifte | de pen, pennen | en penna, pennor
paper | n | paper | ورق | das Papier, Papiere | het papier | ett papper, papper
dictionary | n | dictionary | قاموس | das Wörterbuch, Wörterbücher | het woordenboek, woordenboeken | en ordbok, ordböcker
word | n | word | كلمة | das Wort, Wörter | het woord, woorden | ett ord, ord
sentence | n | sentence | جملة | der Satz, Sätze | de zin, zinnen | en mening, meningar
question | n | question | سؤال | die Frage, Fragen | de vraag, vragen | en fråga, frågor
mistake | n | mistake | غلطة | der Fehler, Fehler | de fout, fouten | ett misstag, misstag
answer_n | n | answer | إجابة | die Antwort, Antworten | het antwoord, antwoorden | ett svar, svar
result | n | result | نتيجة | das Ergebnis, Ergebnisse | het resultaat, resultaten | ett resultat, resultat
success | n | success | نجاح | der Erfolg, Erfolge | het succes, successen | en framgång, framgångar
difficult | adj | difficult | صعب | schwierig | moeilijk | svår
easy | adj | easy | سهل | einfach | makkelijk | lätt
correct | adj | correct | صح | richtig | juist | rätt
clear | adj | clear | واضح | klar | duidelijk | tydlig
""",
        "sentences": """
Yesterday I worked a lot. | امبارح اشتغلت كتير. | Gestern habe ich viel gearbeitet. | Gisteren heb ik veel gewerkt. | I går arbetade jag mycket.
My colleague has written an email. | زميلي كتب إيميل. | Mein Kollege hat eine E-Mail geschrieben. | Mijn collega heeft een e-mail geschreven. | Min kollega har skrivit ett mejl.
Why are you learning Swedish? | بتتعلم سويدي ليه؟ | Warum lernst du Schwedisch? | Waarom leer je Zweeds? | Varför lär du dig svenska?
What did you do at school? | عملت إيه في المدرسة؟ | Was hast du in der Schule gemacht? | Wat heb je op school gedaan? | Vad har du gjort i skolan?
I work in a company with forty employees. | بشتغل في شركة فيها أربعين موظف. | Ich arbeite in einer Firma mit vierzig Arbeitnehmern. | Ik werk in een bedrijf met veertig werknemers. | Jag arbetar i ett företag med fyrtio anställda.
My salary is good and the working hours are long. | مرتبي كويس وساعات الشغل طويلة. | Mein Gehalt ist gut und die Arbeitszeiten sind lang. | Mijn salaris is goed en de werktijden zijn lang. | Min lön är bra och arbetstiderna är långa.
The meeting is at ten in the project room. | الاجتماع الساعة عشرة في أوضة المشروع. | Die Besprechung ist um zehn im Projektraum. | De vergadering is om tien uur in de projectruimte. | Mötet är klockan tio i projektrummet.
I apply for a new job today. | بقدم على وظيفة جديدة النهاردة. | Ich bewerbe mich heute um eine neue Stelle. | Ik solliciteer vandaag naar een nieuwe baan. | Jag söker ett nytt jobb i dag.
The deadline is on Friday, I need the report. | ميعاد التسليم يوم الجمعة، محتاج التقرير. | Die Frist ist am Freitag, ich brauche den Bericht. | De deadline is vrijdag, ik heb het rapport nodig. | Deadlinen är på fredag, jag behöver rapporten.
She writes an email to the customer. | هي بتكتب إيميل للعميل. | Sie schreibt dem Kunden eine E-Mail. | Ze schrijft de klant een e-mail. | Hon skriver ett mejl till kunden.
We discuss the order in the department. | بنناقش الطلب في القسم. | Wir diskutieren die Bestellung in der Abteilung. | We bespreken de bestelling in de afdeling. | Vi diskuterar beställningen på avdelningen.
I study German and I have an exam. | بدرس ألماني وعندي امتحان. | Ich studiere Deutsch und habe eine Prüfung. | Ik studeer Duits en ik heb een examen. | Jag studerar tyska och har en tenta.
The exam was difficult but the result is good. | الامتحان كان صعب بس النتيجة كويسة. | Die Prüfung war schwierig, aber das Ergebnis ist gut. | Het examen was moeilijk, maar het resultaat is goed. | Tentan var svår men resultatet är bra.
Write the sentence in the notebook, please. | اكتب الجملة في الكشكول لو سمحت. | Schreiben Sie den Satz bitte ins Heft. | Schrijf de zin alstublieft in het schrift. | Skriv meningen i häftet, tack.
I make a mistake and the teacher corrects it. | بغلط والمدرس بيصحح. | Ich mache einen Fehler und der Lehrer korrigiert ihn. | Ik maak een fout en de leraar corrigeert het. | Jag gör ett misstag och läraren rättar det.
The dictionary is clear and easy. | القاموس واضح وسهل. | Das Wörterbuch ist klar und einfach. | Het woordenboek is duidelijk en makkelijk. | Ordboken är tydlig och lätt.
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
