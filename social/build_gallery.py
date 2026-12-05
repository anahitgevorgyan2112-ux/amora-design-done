"""Builds social/gallery: JPG copies of every rendered PNG and index.html with schedule + captions."""
import glob, html, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'gallery')
os.makedirs(OUT, exist_ok=True)
for f in sorted(glob.glob(os.path.join(HERE, '*.png'))):
    Image.open(f).convert('RGB').save(os.path.join(OUT, os.path.basename(f)[:-4] + '.jpg'), quality=88, optimize=True, progressive=True)

TAGS = '#AmoraDesign #GlendaleCA #LAEvents #WeddingPlannerLA'
POSTS = {
 'post-01-intro': ('1 · Ծանոթություն', ['post-01-intro'],
  'Ժամանակից վեր տոնակատարություններ՝ գեղեցիկ պլանավորված ✨\nAmora Design-ը պլանավորում և ձևավորում է հարսանիքներ, ամուսնության առաջարկներ, կնունքներ և ընտանեկան տոներ ամբողջ Լոս Անջելեսում՝ առաջին գաղափարից մինչև վերջին մոմը։\n📍 Գլենդել, Կալիֆորնիա\n\nTimeless celebrations, beautifully planned ✨\nAmora Design plans and styles weddings, proposals, baptisms and family celebrations across Los Angeles, from the first idea to the final candle.\n\n#AmoraDesign #LAWeddingPlanner #GlendaleEvents #WeddingPlanner #EventDesign #ArmenianWedding'),
 'post-02-proposals': ('2 · Ամուսնության առաջարկ', ['post-02-proposals'],
  'Այն պահը, երբ նա ասում է «այո» 💍\nՎարդի թերթիկներ, լապտերներ և մայրամուտի տեսարան։ Մենք ստեղծում ենք միջավայրը, դուք տալիս եք հարցը։ Գրեք մեզ direct-ով։\n\nThe moment they say yes 💍\nRose petals, lanterns and a sunset view. We design the setting, you ask the question. DM us to plan yours.\n\n#ProposalIdeas #MarryMe #ProposalSetup #LAProposal #AmoraDesign'),
 'post-03-services': ('3 · Ծառայություններ', ['post-03-services'],
  'Մենք պլանավորում և ձևավորում ենք 🌸\nՀարսանիքներ · Առաջարկներ · Կնունքներ · Ատամհատիկ · Baby shower · Ծննդյան տոներ · Նշանադրություններ · Մասնավոր ընթրիքներ\n\nWe plan & style 🌸\nWeddings · Proposals · Baptisms · First tooth celebrations · Baby showers · Birthdays · Engagements · Private dinners\n\n#EventPlanner #Baptism #Atamhatik #BabyShower #Tablescape #AmoraDesign'),
 'post-04-details': ('4 · Մանրամասներ', ['post-04-details'],
  'Սերը մանրամասների մեջ է 🤍\nԱռաջին էսքիզից մինչև վերջին մոմը՝ մեր ստեղծած յուրաքանչյուր տոն արվում է մեկ պատմության համար՝ ձերը։\n\nLove lives in the details 🤍\nFrom the first sketch to the last candle, every celebration we create is made for one story: yours.\n\n#FloralDesign #WeddingFlowers #WeddingDetails #AmoraDesign'),
 'post-05-process': ('5 · Ինչպես ենք աշխատում', ['post-05-process'],
  'Գաղափարից մինչև ձեր օրը՝ 4 քայլով ✨\n01 Խորհրդատվություն · 02 Դիզայն · 03 Պլանավորում · 04 Ձեր օրը՝ մենք կառավարում ենք ամեն ինչ, իսկ դուք պարզապես տոնում եք։\n\nFrom idea to your day, in 4 steps ✨\n01 Consultation · 02 Design · 03 Planning · 04 Your day\n\n#WeddingPlanning #EventPlanning #AmoraDesign'),
 'post-06-contact': ('6 · Կապ', ['post-06-contact'],
  'Եկեք պլանավորենք միասին 🤍\nՊատմեք մեզ ձեր օրվա մասին, և մենք այն կդարձնենք անմոռանալի։\n📞 747-361-2631\n✉️ info.amoradesign@gmail.com\n📍 450 N Brand Blvd, Unit 600, Glendale, CA 91203\n\nLet\'s plan together 🤍\nTell us about your day, and we will make it unforgettable.\n\n' + TAGS),
 'post-07-holiday-dinner': ('7 · Տոնական ընթրիքներ (նոր)', ['post-07-holiday-dinner'],
  'Տոնական ընթրիքներ՝ մոմերի լույսի ներքո 🕯️\nԹավիշ, ոսկի և հարյուրավոր մոմեր։ Այս տոներին հավաքեք ձեր սիրելիներին գեղեցիկ սեղանի շուրջ։ Մասնավոր ընթրիքի համար գրեք մեզ direct-ով։\n\nHoliday dinners, by candlelight 🕯️\nVelvet, gold and a hundred candles. Gather the people you love this season. DM us to plan your private dinner.\n\n#HolidayDinner #ChristmasTable #PrivateDinner #Tablescape #AmoraDesign'),
 'post-08-marry-me': ('8 · Դեկտեմբերը «այո»-ի ամիսն է (նոր)', ['post-08-marry-me'],
  'Դեկտեմբերը «այո»-ի ամիսն է 💍\nԿարմիր վարդեր, մոմեր և անմոռանալի տեսարան։ Պատրաստվո՞ւմ եք առաջարկ անել այս տոներին։ Գրեք մեզ, և մենք կստեղծենք կատարյալ պահը։\n\nDecember is for yes 💍\nRed roses, candles and a view to remember. Planning to propose this holiday season? DM us to plan yours.\n\n#ChristmasProposal #MarryMe #ProposalIdeas #LAProposal #AmoraDesign'),
 'post-09-baptism': ('9 · Կնունք (նոր)', ['post-09-baptism'],
  'Կնունք՝ սպիտակով և ոսկեգույնով 🤍\nՆուրբ ծաղիկներ, հիշվող տորթ և ամեն մանրուք պատրաստ ձեր փոքրիկի օրվա համար։\n\nBaptism in white & gold 🤍\nSoft florals, a cake to remember and every detail ready for your little one\'s day.\n\n#Baptism #Christening #ArmenianBaptism #Knunk #AmoraDesign'),
 'post-10-first-tooth': ('10 · Ատամհատիկ (նոր)', ['post-10-first-tooth'],
  'Փոքրիկ ատամ, մեծ տոն 🦷✨\nԱտամհատիկ՝ նուրբ կանաչ սփռոցով, քաղցրավենիքով և ձեր ընտանիքի սիրելի ավանդույթով։\n\nA little tooth, a big celebration 🦷✨\nSage linen, sweets and the tradition your family loves, styled with care.\n\n#Atamhatik #FirstTooth #ArmenianTradition #KidsParty #AmoraDesign'),
 'post-11-carousel': ('11 · Սեղաններ, carousel (նոր)', ['post-11-carousel-1', 'post-11-carousel-2', 'post-11-carousel-3', 'post-11-carousel-4'],
  'Սեղաններ, որոնք մենք սիրում ենք 🌸\nԹերթեք → և գրեք մեկնաբանություններում՝ ո՞րն է ձեր սեղանը՝ 1, 2, 3 թե 4։\n\nTables we love 🌸\nSwipe → and tell us in the comments: which table is yours, 1, 2, 3 or 4?\n\n#Tablescape #TableDecor #WeddingReception #EventDecor #AmoraDesign'),
 'post-12-ceremonies': ('12 · Այգու արարողություններ (նոր)', ['post-12-ceremonies'],
  '«Այո» ասեք ծառերի տակ 🌿\nՁիթենու պուրակներ, այգու վարդեր և ձեր քայլերի համար ստեղծված ճանապարհ։\n\nSay "I do" under the trees 🌿\nOlive groves, garden roses and an aisle made for your walk.\n\n#GardenWedding #WeddingCeremony #WeddingArch #LAWedding #AmoraDesign'),
 'post-13-questions': ('13 · 5 հարց պլանավորողին (նոր)', ['post-13-questions'],
  '5 հարց, որ պետք է տալ ձեր միջոցառման պլանավորողին ✨\nՊահպանեք այս պոստը 📌 և ուղարկեք նրան, ով հիմա պլանավորում է իր հարսանիքը։ Իսկ մենք պատրաստ ենք պատասխանել բոլոր 5-ին։\n\n5 questions to ask your planner ✨\nSave this post 📌 and send it to someone planning their big day. We are happy to answer all five.\n\n#WeddingTips #WeddingPlanning #EventPlanner #BrideToBe #AmoraDesign'),
 'post-14-proposal-checklist': ('14 · Առաջարկի ստուգացուցակ (նոր)', ['post-14-proposal-checklist'],
  'Նախքան «Կամուսնանա՞ս ինձ հետ» հարցնելը 💍\nՍտուգացուցակ նրանց համար, ովքեր պատրաստվում են առաջարկ անել։ Իսկ եթե ուզում եք, որ ամեն ինչ մենք կազմակերպենք, գրեք մեզ direct-ով։\n\nBefore you ask 💍\nA checklist for anyone planning to propose. Or let us handle all of it: DM us.\n\n#ProposalIdeas #ProposalPlanning #MarryMe #LAProposal #AmoraDesign'),
 'post-15-winter-palette': ('15 · Ձմեռային գունապնակ (նոր)', ['post-15-winter-palette'],
  'Ձմեռային գունապնակ, որը մենք սիրում ենք ❄️\nԲորդո, փղոսկր, ոսկեգույն և մուգ կանաչ. թավիշ, մոմեր և մուգ վարդեր ջերմ ձմեռային տոնի համար։ Ո՞ր գույնն եք ընտրում։\n\nA winter palette we love ❄️\nBurgundy, ivory, gold and forest green for a celebration that feels warm in winter. Which colour is yours?\n\n#WinterWedding #WeddingPalette #ColorInspiration #EventDesign #AmoraDesign'),
 'post-16-baptism': ('16 · Կնունքի նախապատրաստում (նոր)', ['post-16-baptism'],
  'Ինչ պատրաստել կնունքի համար 🤍\nՓոքր ստուգացուցակ ծնողների համար։ Պահպանեք 📌, իսկ ձևավորումը թողեք մեզ։\n\nBaptism: what to prepare 🤍\nA little checklist for parents. Save it 📌 and leave the styling to us.\n\n#Baptism #Knunk #ArmenianBaptism #Christening #AmoraDesign'),
 'post-17-atamhatik': ('17 · Ատամհատիկի ավանդույթը (նոր)', ['post-17-atamhatik'],
  'Ատամհատիկ՝ մեր սիրելի ավանդույթը 🦷✨\nԸնտանիքը հավաքվում է, փոքրիկի գլխին հատիկ են ցանում, իսկ հետո գալիս է ամենահետաքրքիր պահը. ի՞նչ կընտրի փոքրիկը՝ գիրք, մկրատ, փող, թե՞ վրձին։ Գրեք մեկնաբանություններում, թե ձեր երեխան ինչ է ընտրել 👇\n\nAtamhatik, the Armenian first tooth celebration 🦷✨\nWhat did your little one choose? Tell us in the comments 👇\n\n#Atamhatik #ArmenianTradition #FirstTooth #ArmenianFamily #AmoraDesign'),
 'post-18-timeline': ('18 · Հարսանիքի տարին (նոր)', ['post-18-timeline'],
  'Ձեր տարին մինչև «այո»-ն 💍\nՀարսանիքի պլանավորման պարզ ժամանակացույց՝ 12 ամսից մինչև մեծ օրը։ Պահպանեք 📌 և կիսվեք ձեր զույգի հետ։\n\nYour year before "I do" 💍\nA simple wedding planning timeline, from 12 months out to the big day. Save it 📌 and share it with your partner.\n\n#WeddingTimeline #WeddingChecklist #Engaged #BrideToBe #AmoraDesign'),
 'post-19-baby-shower': ('19 · Baby shower թեմաներ (նոր)', ['post-19-baby-shower'],
  'Baby shower-ի 3 թեմա, որոնք մենք սիրում ենք 🎈\nՆուրբ կանաչ, վարդագույն ու ոսկեգույն, թե՞ փափուկ արջուկներ։ Գրեք 1, 2 կամ 3 👇\n\n3 baby shower themes we adore 🎈\nSage & cream, blush & gold, or little bear? Comment 1, 2 or 3 👇\n\n#BabyShower #BabyShowerIdeas #BabyShowerDecor #MomToBe #AmoraDesign'),
 'post-20-this-or-that': ('20 · Մոմեր, թե՞ լույսեր (նոր)', ['post-20-this-or-that'],
  'Սա՞, թե՞ սա 🕯️✨\nՄոմեր, թե՞ լույսերի շղթաներ. ի՞նչ եք ընտրում ձեր տոնի համար։ Գրեք մեկնաբանություններում 👇\n\nThis or that? 🕯️✨\nCandles or fairy lights for your celebration? Tell us in the comments 👇\n\n#ThisOrThat #WeddingDecor #EventDecor #Candlelight #AmoraDesign'),
 'post-21-christmas': ('21 · Շնորհավոր Սուրբ Ծնունդ (նոր)', ['post-21-christmas'],
  'Շնորհավոր տոներ 🎄✨\nAmora Design-ի ամբողջ թիմը մաղթում է ձեզ ջերմ սեղաններ, մոմերի լույս և սիրելիների ներկայություն։\n\nMerry Christmas from all of us at Amora Design 🎄✨\nWishing you warm tables, candlelight and the people you love close by.\n\n#MerryChristmas #HappyHolidays #AmoraDesign'),
 'post-22-new-year': ('22 · Շնորհավոր Նոր տարի (նոր)', ['post-22-new-year'],
  'Շնորհավոր Նոր տարի 🥂✨\nՇնորհակալ ենք, որ թույլ տվեցիք լինել ձեր պատմությունների մի մասը։ Անհամբեր սպասում ենք նոր տոներին ձեզ հետ։\n\nHappy New Year 🥂✨\nThank you for letting us be part of your stories. We can\'t wait to celebrate with you this year.\n\n#HappyNewYear #Shnorhavor #NewYear2027 #AmoraDesign'),
 'post-23-first-birthday': ('23 · Առաջին տարեդարձ 🧸', ['post-23-first-birthday'],
  'Առաջին տարեդարձ՝ նուրբ կանաչ, կրեմ և արջուկներ 🧸\nՓափուկ փուչիկներ, երիցուկներ և փոքրիկ արջուկ առաջին մոմի համար։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nFirst birthday in sage, cream & teddy bears 🧸\nSoft balloons, daisies and a little bear for the very first candle.\n\n💡 An idea we can create for you. DM us.\n\n#FirstBirthday #TeddyBearParty #KidsParty #BalloonArch #AmoraDesign'),
 'post-24-garden-table': ('24 · Ընթրիք այգում', ['post-24-garden-table'],
  'Վարդագույն սեղաններ ծառերի տակ 🌸\nՎարդագույն սփռոցներ, վայրի վարդեր և մոմեր երկար ամառային երեկոյի համար։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nBlush tables under the trees 🌸\nPink linen, wild roses and candlelight for a long summer evening.\n\n💡 An idea we can create for you. DM us.\n\n#GardenParty #Tablescape #OutdoorDinner #AmoraDesign'),
 'post-25-modern-ceremony': ('25 · Ժամանակակից արարողություն', ['post-25-modern-ceremony'],
  'Նուրբ, ժամանակակից և ռոմանտիկ 🤍\nԾածկոցներով պատեր, կախովի ծաղիկներ և սպիտակ ճանապարհ։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nSoft, modern & romantic 🤍\nDraped walls, floating florals and an aisle in white.\n\n💡 An idea we can create for you. DM us.\n\n#WeddingCeremony #ModernWedding #WeddingDecor #AmoraDesign'),
 'post-26-baptism': ('26 · Կնունք, «Our little angel»', ['post-26-baptism'],
  'Մեր փոքրիկ հրեշտակը 👼\nՓղոսկր, ոսկեգույն և մոմերի լույս օրհնված օրվա համար։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nOur little angel 👼\nIvory, gold and candlelight for a blessed day.\n\n💡 An idea we can create for you. DM us.\n\n#Baptism #Knunk #Christening #AmoraDesign'),
 'post-27-oh-baby': ('27 · Oh baby in blue', ['post-27-oh-baby'],
  'Oh baby՝ կապույտով 💙\nԱմպիկ-փուչիկներ, կապույտ վարդեր և սեղան լողավազանի մոտ։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nOh baby, in blue 💙\nCloud balloons, blue roses and a table by the pool.\n\n💡 An idea we can create for you. DM us.\n\n#BabyShower #ItsABoy #BabyShowerDecor #AmoraDesign'),
 'post-28-red-dinner': ('28 · Կարմիր ընթրիք', ['post-28-red-dinner'],
  'Կարմիր վարդեր և մոմեր ❤️\nԸնթրիք երկուսի կամ քսանի համար. կատարյալ է տարեդարձի կամ Վալենտինի օրվա համար։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nRed roses & candlelight ❤️\nA dinner for two, or for twenty. Perfect for your anniversary or Valentine’s Day.\n\n💡 An idea we can create for you. DM us.\n\n#ValentinesDinner #RomanticDinner #PrivateDinner #AmoraDesign'),
 'post-29-marry-me-garden': ('29 · Առաջարկ այգում', ['post-29-marry-me-garden'],
  'Կամուսնանա՞ս ինձ հետ 💍\nԼույսերի շղթաներ, սպիտակ վարդեր և մոմերի ճանապարհ։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nWill you marry me? 💍\nTwinkle lights, white roses and a path of candles.\n\n💡 An idea we can create for you. DM us.\n\n#ProposalIdeas #MarryMe #GardenProposal #AmoraDesign'),
 'post-30-birthday': ('30 · Մանկական տոներ, carousel', ['post-30-birthday-1', 'post-30-birthday-2', 'post-30-birthday-3', 'post-30-birthday-4'],
  'Մանկական տարեդարձի գաղափարներ 🎀\nԹերթեք → և գրեք, թե որ թիվն է ձեր սիրելին՝ 1, 2, 3 թե 4։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nBirthday ideas 🎀\nSwipe → and tell us your favourite: 1, 2, 3 or 4?\n\n💡 An idea we can create for you. DM us.\n\n#KidsBirthday #BirthdayDecor #BalloonArch #PartyIdeas #AmoraDesign'),
 'post-31-pink-or-blue': ('31 · Վարդագույն, թե՞ կապույտ', ['post-31-pink-or-blue'],
  'Վարդագույն, թե՞ կապույտ 🎈\nԱրջուկներ, փուչիկներ և նուրբ ծաղիկներ։ Ո՞րն եք ընտրում։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nPink or blue? 🎈\nTeddy bears, balloons and soft florals. Which one is yours?\n\n💡 An idea we can create for you. DM us.\n\n#GenderReveal #BabyShower #TeddyBear #AmoraDesign'),
 'post-32-white-aisle': ('32 · Սպիտակ ճանապարհ', ['post-32-white-aisle'],
  'Սպիտակ ճանապարհ դեպի «այո» 🤍\nՀազարավոր սպիտակ վարդեր, լճի տեսարան և անմոռանալի քայլեր։\n\n💡 Գաղափար, որը կարող ենք ստեղծել ձեզ համար։ Գրեք մեզ direct-ով։\n\nAn aisle in white 🤍\nA thousand white roses, a lake view and a walk to remember.\n\n💡 An idea we can create for you. DM us.\n\n#WeddingAisle #WhiteWedding #LakeWedding #AmoraDesign'),
}
STORIES = {
 'story-01-intro': ('S1 · Ներածություն', 'Ավելացրեք Link sticker կայքի հղումով։'),
 'story-02-proposals': ('S2 · Առաջարկ', 'Ավելացրեք DM sticker։'),
 'story-03-contact': ('S3 · Կապ', 'Ավելացրեք Call կամ Location sticker։'),
 'story-04-holiday-dinner': ('S4 · Տոնական ընթրիք (նոր)', 'Ավելացրեք DM sticker։'),
 'story-05-this-or-that': ('S5 · Սա՞, թե՞ սա (նոր)', 'Նկարների տակի դատարկ տեղում դրեք Poll sticker. «Crystal pink» / «Gold & blush»։'),
 'story-06-marry-me': ('S6 · December is for yes (նոր)', 'Ավելացրեք DM sticker կամ Question sticker։'),
 'story-07-family': ('S7 · Կնունք և ատամհատիկ (նոր)', 'Ավելացրեք Link sticker կայքի հղումով։'),
 'story-08-ask-us': ('S8 · Հարցրեք մեզ (նոր)', 'Ներքևի դատարկ տեղում դրեք Questions sticker («Ask us anything»)։'),
 'story-09-dream-blue': ('S9 · Dream in blue', 'Ավելացրեք DM sticker։'),
 'story-10-candles': ('S10 · Մոմերի լույսով առաջարկ', 'Ավելացրեք DM sticker։'),
 'story-11-beach': ('S11 · Առաջարկ լողափին', 'Ավելացրեք Question sticker. «Որտե՞ղ կանեիք առաջարկ»։'),
 'story-12-evening-glow': ('S12 · Երեկոյան ընթրիք', 'Ավելացրեք Link sticker կայքի հղումով։'),
 'story-13-pastel': ('S13 · Պաստելային տարեդարձ', 'Ավելացրեք Emoji slider 🎀։'),
 'story-14-red': ('S14 · Կարմիր ընթրիք', 'Ավելացրեք DM sticker։'),
 'story-15-garden': ('S15 · Ընթրիք այգում', 'Ավելացրեք Poll. «Այգի՞, թե՞ սրահ»։'),
 'story-16-first-birthday': ('S16 · Առաջին տարեդարձ', 'Ավելացրեք Link sticker կայքի հղումով։'),
}
# day, date, list of (time, kind, ref, note)
SCHEDULE = [
 ('Շաբաթ', 'Դեկտ. 5', [('11:00', 'post', 'post-01-intro', ''), ('11:15', 'story', 'story-01-intro', ''), ('19:00', 'share', 'post-01-intro', 'Կիսվեք պոստով story-ում')]),
 ('Կիրակի', 'Դեկտ. 6', [('18:00', 'post', 'post-08-marry-me', ''), ('18:15', 'story', 'story-06-marry-me', ''), ('20:30', 'story', 'story-02-proposals', '')]),
 ('Երկուշաբթի', 'Դեկտ. 7', [('12:00', 'post', 'post-11-carousel', '4 նկարը միասին մեկ պոստում'), ('12:15', 'share', 'post-11-carousel', 'Կիսվեք պոստով story-ում'), ('19:00', 'story', 'story-05-this-or-that', 'Poll sticker')]),
 ('Երեքշաբթի', 'Դեկտ. 8', [('12:00', 'story', 'story-08-ask-us', 'Questions sticker, պատասխանները՝ չորեքշաբթի'), ('19:00', 'post', 'post-07-holiday-dinner', ''), ('19:15', 'story', 'story-04-holiday-dinner', '')]),
 ('Չորեքշաբթի', 'Դեկտ. 9', [('12:00', 'post', 'post-09-baptism', ''), ('12:15', 'story', 'story-07-family', ''), ('19:00', 'note', '', 'Story-ներում պատասխանեք երեքշաբթի օրվա հարցերին (2–3 պատասխան)')]),
 ('Հինգշաբթի', 'Դեկտ. 10', [('19:00', 'post', 'post-06-contact', ''), ('19:15', 'story', 'story-03-contact', ''), ('20:00', 'note', '', 'Story. ցույց տվեք երկուշաբթի օրվա poll-ի արդյունքը')]),
]
SCHEDULE2 = [
 ('Ուրբաթ', 'Դեկտ. 11', [('12:00', 'post', 'post-13-questions', ''), ('12:15', 'share', 'post-13-questions', 'Կիսվեք պոստով story-ում')]),
 ('Շաբաթ', 'Դեկտ. 12', [('11:00', 'post', 'post-02-proposals', ''), ('11:15', 'share', 'post-02-proposals', 'Կիսվեք պոստով story-ում')]),
 ('Կիրակի', 'Դեկտ. 13', [('18:00', 'post', 'post-14-proposal-checklist', ''), ('18:15', 'share', 'post-14-proposal-checklist', 'Կիսվեք պոստով story-ում')]),
 ('Երկուշաբթի', 'Դեկտ. 14', [('12:00', 'post', 'post-03-services', ''), ('12:15', 'share', 'post-03-services', 'Կիսվեք պոստով story-ում')]),
 ('Երեքշաբթի', 'Դեկտ. 15', [('19:00', 'post', 'post-15-winter-palette', ''), ('19:15', 'share', 'post-15-winter-palette', 'Կիսվեք պոստով story-ում')]),
 ('Չորեքշաբթի', 'Դեկտ. 16', [('12:00', 'post', 'post-12-ceremonies', ''), ('12:15', 'share', 'post-12-ceremonies', 'Կիսվեք պոստով story-ում')]),
 ('Հինգշաբթի', 'Դեկտ. 17', [('12:00', 'post', 'post-18-timeline', ''), ('12:15', 'share', 'post-18-timeline', 'Կիսվեք պոստով story-ում')]),
 ('Ուրբաթ', 'Դեկտ. 18', [('12:00', 'post', 'post-10-first-tooth', ''), ('12:15', 'share', 'post-10-first-tooth', 'Կիսվեք պոստով story-ում')]),
 ('Շաբաթ', 'Դեկտ. 19', [('11:00', 'post', 'post-17-atamhatik', ''), ('11:15', 'share', 'post-17-atamhatik', 'Կիսվեք պոստով story-ում')]),
 ('Կիրակի', 'Դեկտ. 20', [('18:00', 'post', 'post-20-this-or-that', ''), ('18:15', 'share', 'post-20-this-or-that', 'Կիսվեք պոստով story-ում')]),
 ('Երկուշաբթի', 'Դեկտ. 21', [('12:00', 'post', 'post-04-details', ''), ('12:15', 'share', 'post-04-details', 'Կիսվեք պոստով story-ում')]),
 ('Երեքշաբթի', 'Դեկտ. 22', [('12:00', 'post', 'post-16-baptism', ''), ('12:15', 'share', 'post-16-baptism', 'Կիսվեք պոստով story-ում')]),
 ('Չորեքշաբթի', 'Դեկտ. 23', [('12:00', 'post', 'post-19-baby-shower', ''), ('12:15', 'share', 'post-19-baby-shower', 'Կիսվեք պոստով story-ում')]),
 ('Հինգշաբթի', 'Դեկտ. 24', [('10:00', 'post', 'post-21-christmas', ''), ('10:15', 'share', 'post-21-christmas', 'Կիսվեք պոստով story-ում')]),
 ('Շաբաթ', 'Դեկտ. 26', [('11:00', 'post', 'post-05-process', ''), ('11:15', 'share', 'post-05-process', 'Կիսվեք պոստով story-ում')]),
 ('Հինգշաբթի', 'Դեկտ. 31', [('12:00', 'post', 'post-22-new-year', ''), ('12:15', 'share', 'post-22-new-year', 'Կիսվեք պոստով story-ում')]),
]

e = html.escape
def thumb(ref):
    f = POSTS[ref][1][0] if ref in POSTS else ref
    return f'<a href="#{ref}"><img src="{f}.jpg" alt="" class="{"st" if ref.startswith("story") else ""}"></a>'
def label(ref):
    return POSTS[ref][0] if ref in POSTS else STORIES[ref][0]

KIND = {'post': 'Պոստ', 'story': 'Story', 'share': 'Story', 'note': 'Story'}
def render(sched):
  days = ''
  for day, date, items in sched:
    rows = ''
    for t, k, ref, note in items:
        th = thumb(ref) if ref else '<span class="ph"></span>'
        what = e(label(ref)) if ref and k != 'share' else ''
        if k == 'share': what = e(note)
        elif note: what = (what + ' · ' if what else '') + e(note)
        rows += f'<li>{th}<span class="tm">{t}</span><span><b class="k k-{k}">{KIND[k]}</b> {what}</span></li>'
    days += f'<article class="day"><h3>{day}<small>{date}</small></h3><ul>{rows}</ul></article>'
  return days
days = render(SCHEDULE)
days2 = render(SCHEDULE2)


cards = ''
for ref, (t, files, cap) in POSTS.items():
    imgs = ''.join(f'<img src="{f}.jpg" alt="" loading="lazy">' for f in files)
    cards += f'<article class="c" id="{ref}"><div class="{"car" if len(files) > 1 else ""}">{imgs}</div><div class="t"><h3>{e(t)}</h3><pre>{e(cap)}</pre><button type="button">Պատճենել տեքստը</button></div></article>'
scards = ''.join(f'<article class="c s" id="{r}"><img src="{r}.jpg" alt="" loading="lazy"><div class="t"><h3>{e(t)}</h3><p>{e(n)}</p></div></article>' for r, (t, n) in STORIES.items())

page = f'''<!DOCTYPE html><html lang="hy"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Amora Design posts</title>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@0,500;1,400&family=Noto+Sans+Armenian:wght@300;500&family=Noto+Serif+Armenian:wght@500&family=Montserrat:wght@300;500&display=swap" rel="stylesheet">
<style>
/* VOICE tender, elegant brand content plan
 IDEA a printed proof sheet and week planner for the studio
 PICTURE the week as six day cards with post thumbnails, then the posts large
 COLOUR blush #f2dfdb ground, card #fbf2f0, gold #b8955e; night #2b1f22
 TYPE Bodoni Moda / Noto Serif Armenian + Montserrat / Noto Sans Armenian
 LAYOUT schedule grid first, then posts, stories; one column on phones */
:root{{color-scheme:light dark;--bg:light-dark(#f2dfdb,#2b1f22);--card:light-dark(#fbf2f0,#3a2a2e);--ink:light-dark(#33252a,#f6e9e6);--soft:light-dark(#6c585b,#cdb8b4);--gold:#b8955e;--gi:light-dark(#8a6a3a,#d8bd88);--line:light-dark(#dfc4bb,#55403f)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Montserrat,"Noto Sans Armenian",sans-serif;font-weight:300;overflow-x:clip}}
html{{scroll-padding-top:20px;scroll-behavior:smooth}}
.band{{padding:clamp(28px,4vw,56px) max(5vw,16px);max-width:1240px;margin:0 auto}}
h1,h2,h3{{font-family:"Bodoni Moda","Noto Serif Armenian",serif;font-weight:500;margin:0;line-height:1.1}}
h1{{font-size:clamp(32px,5vw,48px)}}h2{{font-size:32px;margin:48px 0 18px}}h3{{font-size:21px;margin-bottom:8px}}
.lead{{color:var(--soft);max-width:68ch;margin:12px 0 0}}
nav{{display:flex;flex-wrap:wrap;gap:8px 20px;margin-top:18px}}nav a{{color:var(--gi);font-weight:500}}
.wk{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,360px),1fr));gap:20px}}
.day{{background:var(--card);border-radius:8px;padding:20px}}
.day h3{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:6px}}
.day small{{font:500 15px Montserrat,"Noto Sans Armenian",sans-serif;color:var(--gi)}}
.day ul,.res{{list-style:none;margin:0;padding:0}}
.day li{{display:grid;grid-template-columns:52px 54px 1fr;gap:12px;align-items:center;padding:8px 0;font-size:14px;line-height:1.4}}
.day li+li{{border-top:1px dashed var(--line)}}
.day img,.ph{{width:52px;height:65px;object-fit:cover;border-radius:4px;display:block;background:var(--line)}}.day img.st{{height:65px;object-position:top}}
.tm{{font:500 17px Montserrat;white-space:nowrap;color:var(--gi)}}
.k{{display:inline-block;font-weight:500;font-size:12px;padding:1px 8px;border-radius:999px;background:var(--gold);color:#fff;margin-right:4px}}.k-story,.k-share,.k-note{{background:transparent;color:var(--gi);border:1px solid var(--gold)}}
.res{{display:flex;flex-wrap:wrap;gap:14px}}.res li{{display:flex;gap:10px;align-items:center;background:var(--card);border-radius:8px;padding:8px 14px 8px 8px;font-size:14px}}.res img{{width:44px;height:55px;object-fit:cover;border-radius:4px}}
.tips{{background:var(--card);border-radius:8px;padding:18px 22px;margin-top:20px;color:var(--soft);font-size:15px}}.tips ul{{margin:6px 0 0;padding-left:20px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:24px}}
.c{{background:var(--card);border-radius:8px;overflow:hidden;display:flex;flex-direction:column}}
.c img{{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}}.c.s img{{aspect-ratio:9/16}}
.car{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory}}.car img{{flex:0 0 100%;scroll-snap-align:start}}
.car::after{{content:"";}}
.t{{padding:18px 20px 22px;display:flex;flex-direction:column;gap:10px;flex:1}}.t p{{margin:0;color:var(--soft);font-size:14px}}
pre{{font:inherit;font-size:14px;white-space:pre-wrap;color:var(--soft);margin:0;max-height:220px;overflow:auto}}
button{{margin-top:auto;min-height:44px;border-radius:999px;border:1px solid var(--gold);background:var(--gold);color:#fff;font:500 15px Montserrat,"Noto Sans Armenian",sans-serif;cursor:pointer}}
button:focus-visible,a:focus-visible{{outline:2px solid var(--gold);outline-offset:3px}}
</style></head><body><main class="band">
<h1>Amora Design · <i style="font-weight:400">դեկտեմբերի պլան</i></h1>
<p class="lead">Ժամանակացույց դեկտեմբերի 5-ից 31-ը, ժամերը՝ Լոս Անջելեսի ժամով։ Առաջին շաբաթը՝ օրական 1 պոստ և 2–3 story։ Պոստերը դրեք Instagram-ում, և դրանք ավտոմատ կհայտնվեն նաև Facebook-ում (կամ ընտրեք երկուսն էլ Meta Business Suite-ում)։ Նկարը պահելու համար սեղմեք և պահեք նկարի վրա։</p>
<nav><a href="#plan">Դեկտ. 5–10</a><a href="#plan2">Դեկտ. 11–31</a><a href="#posts">Պոստեր և տեքստեր</a><a href="#stories">Stories</a></nav>
<h2 id="plan">Դեկտեմբերի 5–10</h2>
<div class="wk">{days}</div>
<div class="tips"><b>Խորհուրդներ</b><ul>
<li>Պոստը դնելուց հետո առաջին 1 ժամում պատասխանեք բոլոր մեկնաբանություններին և DM-ներին։</li>
<li>«Կիսվեք պոստով story-ում». պոստի տակ սեղմեք ✈️, հետո «Add to story»։</li>
<li>Մեկ շաբաթ անց նայեք Instagram Insights-ը և ժամերը հարմարեցրեք, թե երբ է ձեր լսարանն ավելի ակտիվ։</li></ul></div>
<h2 id="plan2">Դեկտեմբերի 11–31</h2>
<p class="lead" style="margin:-6px 0 16px">16 պոստ, ամեն պոստից 15 րոպե հետո կիսվեք դրանով story-ում։ Դեկտեմբերի 25-ին և 27–30-ին պոստ չկա. տոներ են, կարող եք դնել միայն story-ներ (կադրեր աշխատանքից, շնորհավորանքներ)։</p>
<div class="wk">{days2}</div>
<h2 id="posts">Պոստեր և տեքստեր</h2><div class="g">{cards}</div>
<h2 id="stories">Stories</h2><div class="g">{scards}</div>
</main>
<script>{{
for(const b of document.querySelectorAll('.c button'))b.addEventListener('click',async()=>{{const p=b.previousElementSibling;try{{await navigator.clipboard.writeText(p.textContent);b.textContent='Պատճենված է ✓'}}catch(e){{const r=document.createRange();r.selectNodeContents(p);const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Ընտրված է, պատճենեք'}}setTimeout(()=>b.textContent='Պատճենել տեքստը',2500)}})
}}</script></body></html>'''
open(os.path.join(OUT, 'index.html'), 'w').write(page)
print('ok', len(glob.glob(os.path.join(OUT, '*.jpg'))))
