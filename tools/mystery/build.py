#!/usr/bin/env python3
"""Builds the two mystery game pages from engine.html plus a content pack each."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..')
ENGINE = open(os.path.join(HERE, 'engine.html'), encoding='utf-8').read()

# Same trait pattern for both games: every character's three traits are a unique combination,
# so three clues always point to exactly one person, whoever is playing.
PATTERN = [[0,0,0],[1,1,1],[2,2,2],[2,0,1],[0,2,1],[1,0,2],[0,1,2],[1,2,0],[2,1,0],[0,0,1]]

def v(lab, own, wit, ct, cl, sum_, is_):
    return dict(lab=lab, own=own, wit=wit, ct=ct, cl=cl, sum=sum_, **{'is': is_})

PAV = dict(
    id='pavlova', salt=1225,
    title='The Case of the Missing Pavlova',
    tagline='Somebody ate Aunty Bev\'s famous pav during the Christmas Eve blackout. Every guest is a suspect, and one of you did it.',
    players='A family-friendly whodunit for 6 to 10 players, on phones and one host screen.',
    time='7:42 pm',
    story=[
        'It\'s Christmas Eve at Aunty Bev\'s place in Wattle Grove. The ham is glazed, the prawns are mostly peeled, and on the kitchen bench sits Bev\'s famous pavlova: a cloud of meringue piled high with cream, strawberries, passionfruit and, controversially, kiwifruit.',
        'At 7:42 pm the power went out. Uncle Rod blames a possum in the fuse box. For four minutes the house was pitch black: shrieks, a splash, and somebody yelling about the cricket.',
        'When the lights came back on, the bench was empty. Just the plate, a smear of cream and a few crumbs of meringue.',
        'Somebody in this room ate the pav. Nobody gets Christmas pudding until we find out who.'],
    gHead='You ate the pav.',
    gRule='Keep it quiet until the very end. You may lie about where you were, your shoes and your snack, but other people noticed things, so be careful. Point the finger elsewhere. You win if the group votes for someone else.',
    iHead='You didn\'t eat the pav.',
    iRule='Tell the truth about where you were, your shoes and your snack. You can dodge questions about your secret. You win if the group catches the pav thief.',
    revealBtn='Reveal the pav thief', revealLead='The pav thief is…',
    winDet='The detectives win! {n} was caught with meringue on their hands.',
    winCul='{n} got away with it, and with the pav!',
    confetti=['#e23b55','#f5b81c','#ffffff','#5cb85c','#127f8c'],
    attrs=[
        dict(name='Where you were', short='Where', ask='Where was everyone when the lights went out? Go round the room. Witnesses: does anyone\'s story clash with what you heard?', vals=[
            v('Verandah','On the back verandah, swatting mozzies.','When the lights went out, you heard {n} on the back verandah, swearing at the mozzies.','Mozzie coil ash','There\'s grey mozzie coil ash in the smear of cream. The only coils burning tonight were on the back verandah.','The pav thief came in from the back verandah.','was on the back verandah'),
            v('Pool','By the pool, feet in the water.','When the lights went out, you heard {n} by the pool yelling "Who turned the lights off?"','Wet footprints','A trail of pool water drips across the kitchen tiles, from the back door straight to the bench.','The pav thief came in from the pool.','was by the pool'),
            v('Lounge','In the lounge room, watching the cricket replay.','When the lights went out, you heard {n} in the lounge room groaning that the cricket had cut out.','Tinsel in the meringue','A strand of silver tinsel from the lounge room Christmas tree is stuck in the leftover meringue.','The pav thief came in from the lounge room.','was in the lounge room')]),
        dict(name='On your feet', short='Feet', ask='Who was wearing what on their feet? Compare what people say with what the witnesses noticed.', vals=[
            v('Thongs','Thongs.','Earlier you noticed {n} was wearing thongs.','A thong print','In the icing sugar spilt on the floor: the print of a thong, toe-post and all.','The pav thief was wearing thongs.','was wearing thongs'),
            v('Barefoot','Bare feet.','Earlier you noticed {n} was barefoot.','A bare footprint','In the spilt icing sugar: a bare footprint, five toes and all.','The pav thief was barefoot.','was barefoot'),
            v('Crocs','Bright green Crocs.','Earlier you noticed {n} was wearing bright green Crocs.','A holey tread','In the spilt icing sugar: a chunky print dotted with little round holes.','The pav thief was wearing Crocs.','was wearing Crocs')]),
        dict(name='What you were eating', short='Snack', ask='What was everyone eating before the blackout? Share what you saw. Someone\'s crumbs will give them away.', vals=[
            v('Mango','Mango cheeks, over the sink.','Before the blackout you saw {n} eating mango cheeks over the sink.','A sucked mango seed','A mango seed, sucked clean, sits on the bench right beside the empty plate.','The pav thief had been eating mango.','had been eating mango'),
            v('Prawns','Prawns, dunked in seafood sauce.','Before the blackout you saw {n} peeling prawns.','A prawn tail','A prawn tail lies on the empty pav plate, with a dab of seafood sauce.','The pav thief had been eating prawns.','had been eating prawns'),
            v('Lamington','A lamington. Maybe two.','Before the blackout you saw {n} eating a lamington.','Coconut flakes','Coconut flakes and a smudge of chocolate are stuck to the cake slice.','The pav thief had been eating lamingtons.','had been eating lamingtons')])],
    herrings=[
        'Biscuit the kelpie has cream on his nose. But he spent the whole blackout shut in the laundry, howling.',
        'Half a can of spray cream is missing from the fridge door.',
        'Someone\'s phone torch flicked on during the blackout. Nobody will admit whose.',
        'The kitchen window is open, and there\'s a possum on the roof looking very pleased with itself.',
        'The good cake slice turned up in the dishwasher, already washed.',
        'A note on the fridge says "Do NOT touch the pav". Someone has drawn a smiley face on it.',
        'The ice-cream tub in the freezer is full of frozen peas. Unrelated, but suspicious.',
        'A Santa hat has turned up in the fridge, next to the custard.'],
    chars=[
        dict(name='Aunty Bev', role='The host, and the pav\'s maker',
             intro='G\'day, I\'m Bev, and this is my house, my Christmas and my pavlova. I\'ve made that pav every Christmas Eve for thirty years and it has never, ever cracked.',
             play='Proud and flustered. Keep worrying about the ham.',
             secret='This year\'s pav base came from the supermarket. Your oven died on the 22nd and nobody can ever know.',
             goal='Get at least two people to say your pav was the best they\'ve ever had, even though it\'s gone.',
             motive='It cracked. Right down the middle, thirty years without a crack. So when the lights went out I did what any proud host would do and destroyed the evidence. With a spoon. Every last bit.'),
        dict(name='Uncle Rod', role='Bev\'s husband, in charge of the barbie',
             intro='Rod. Bev\'s husband. Chief of tongs. If it goes on the barbie, it goes through me.',
             play='Laid-back. Say "she\'ll be right" a lot.',
             secret='You burnt the first batch of prawns to charcoal and hid them in the neighbour\'s wheelie bin.',
             goal='Blame the possum at least once every round.',
             motive='Bev\'s had me on a no-sugar summer since October. Ten weeks without dessert! Then the lights went out, and I could hear that pav calling my name.'),
        dict(name='Cousin Kayla', role='The niece with a food page',
             intro='Hi! Kayla, home from uni for the summer. You might know my food page. Twelve thousand followers, thank you very much.',
             play='Bubbly. Keep checking your phone.',
             secret='You posted a photo of the pav online before dessert, which Aunty Bev strictly banned. It already has 400 likes.',
             goal='Get everyone to squeeze in for a pretend group selfie.',
             motive='I was filming a reveal for my page by phone torch. I bumped it, a corner fell off, and once you start you just can\'t stop. It was content. Delicious content.'),
        dict(name='Pop Merv', role='The grandad',
             intro='Merv. Eighty-seven years young. I\'ve watched every Boxing Day Test since 1956 and I\'m not missing tomorrow\'s.',
             play='Cheeky. Pretend to be a bit deaf when it suits you.',
             secret='You\'ve been pinching Bev\'s rum balls all night. You\'ve had eleven.',
             goal='Tell at least two people a story that starts with "Back in my day…"',
             motive='Somebody put kiwifruit on an Australian pavlova. Next they\'d be saying the pav was invented in New Zealand! I had to protect the national dessert. From the inside.'),
        dict(name='Sharon from next door', role='The neighbour who notices things',
             intro='Sharon, from number 14. Bev invited me because I\'d have heard the party anyway. I do notice things. Just a little.',
             play='Nosy and sweet. Ask lots of questions.',
             secret='You\'ve copied Bev\'s pav recipe and plan to enter it in the Ekka next August under your own name.',
             goal='Find out one other player\'s secret before the vote.',
             motive='I needed to taste it. For research! You can\'t beat the competition at the Ekka without knowing what you\'re up against. I meant to have one bite. It was very thorough research.'),
        dict(name='Dazza', role='The nephew, an electrician',
             intro='Darren, but everyone calls me Dazza. Sparky by trade, so before anyone asks: no, I did not cause the blackout.',
             play='Matey. Change the subject when you\'re nervous.',
             secret='You did cause the blackout. You plugged the inflatable Santa, the fairy lights and the beer fridge into one powerboard.',
             goal='Keep everyone away from the subject of the fuse box. If anyone mentions electricity, change the subject.',
             motive='I lost a bet on the cricket. Loser eats the whole Christmas dessert in one go, no witnesses. I\'m a man of my word.'),
        dict(name='Priya', role='Dazza\'s girlfriend, at her first family Christmas',
             intro='Hi everyone, I\'m Priya, Dazza\'s girlfriend. It\'s my first Christmas with the family, so please be nice!',
             play='Polite and observant. Ask about family history.',
             secret='You\'re a professional pastry chef and could tell from across the room the pav was underbaked. Nobody here knows what you do for a living.',
             goal='Get at least one person to share a family secret with you.',
             motive='I could see it was weeping from across the room. I just wanted to check the texture, quietly, professionally. Then I checked it again. And again. It was actually lovely.'),
        dict(name='Coach Trev', role='Rod\'s best mate and the local cricket coach',
             intro='Trev. I coach the Wattle Grove under-12s and I\'ve been Rod\'s best mate since school.',
             play='Loud and encouraging. Everything is a team effort.',
             secret='You borrowed Rod\'s good esky in October and lost the lid. You brought a different one today and hope nobody notices.',
             goal='Get everyone on their feet for a "team warm-up" stretch at least once.',
             motive='Carb loading. I\'ve got a big match on Boxing Day. Pav is basically sports food: eggs, sugar, fruit. It\'s science.'),
        dict(name='Aunty Lorraine', role='Bev\'s sister, with the trifle',
             intro='Lorraine. Bev\'s younger sister. Much younger. I brought the trifle. Homemade, obviously.',
             play='Sweet on the surface, competitive underneath.',
             secret='The trifle is from the shops. You scraped it into your own bowl in the car.',
             goal='Get at least one person to compliment your trifle.',
             motive='Forty years of "Bev\'s pav, Bev\'s pav". Just once I wanted my trifle to be the star of Christmas. No pav, no competition. Simple.'),
        dict(name='Gazza the Santa', role='The Santa from the shopping centre',
             intro='Ho ho ho! Gazza. I\'m the shopping centre Santa, booked to hand out presents at eight. Yes, it\'s very hot in this suit.',
             play='Jolly, sweaty, always in character.',
             secret='You\'ve been quietly filling your Santa sack with Bev\'s shortbread to take home.',
             goal='Say "ho ho ho" at three dramatic moments.',
             motive='All December, every house leaves Santa a treat. There was a big plate on the bench, the lights went out… I honestly thought it was for me. Then I realised. Then I finished it anyway.')])

BBQ = dict(
    id='bbq', salt=2412,
    title='Murder at the Christmas BBQ',
    tagline='Great-Uncle Reg was about to change his will. Then the lights went out at the Christmas barbie, and Reg never got up from his deckchair.',
    players='A cosy, darker whodunit for 6 to 10 players, on phones and one host screen. Murder, but no gore.',
    time='8:15 pm',
    story=[
        'It\'s Christmas Eve at Delia Pemberton\'s grand old Queenslander in Wattle Grove. The barbie is sizzling, the champagne is flowing, and Great-Uncle Reginald Pemberton, rich, rude and ninety-one, is holding court from his favourite deckchair.',
        'Over dinner, Reg tapped his glass and announced he\'d be rewriting his will first thing on Christmas morning. "Some of you," he said, looking slowly round the table, "are in for a surprise."',
        'At 8:15 pm a summer storm knocked the power out. Three minutes of darkness, thunder and one muffled cry. When the lights came back on, Reg was slumped in his deckchair, his eggnog glass empty and smelling faintly of bitter almonds.',
        'The creek is up and the road is cut, so nobody is going anywhere. One of you poisoned Uncle Reg. Find the killer before the storm clears.'],
    gHead='You poisoned Uncle Reg.',
    gRule='Keep it quiet until the very end. You may lie about where you were, what was on your head and what you were drinking, but other people noticed things, so be careful. Point the finger elsewhere. You win if the group votes for someone else.',
    iHead='You didn\'t poison Uncle Reg.',
    iRule='Tell the truth about where you were, what was on your head and what you were drinking. You can dodge questions about your secret. You win if the group catches the killer.',
    revealBtn='Reveal the killer', revealLead='The killer is…',
    winDet='Justice is served. {n} is going nowhere but the back of the police car.',
    winCul='{n} got away with murder!',
    confetti=['#ff6a3d','#e3b04b','#f6e9dc','#7fb59a','#b3264a'],
    attrs=[
        dict(name='Where you were', short='Where', ask='Where was everyone when the lights went out? Go round the room. Witnesses: whose story doesn\'t match what you heard?', vals=[
            v('Garage bar','In the garage bar, by the old pool table.','When the lights went out, you heard {n} in the garage bar, knocking over the pool cues.','Sawdust','Fresh sawdust from the workbench in the garage is sprinkled over Reg\'s deckchair.','The killer came from the garage bar.','was in the garage bar'),
            v('Pool deck','On the pool deck, under the fairy lights.','When the lights went out, you heard {n} on the pool deck, slipping on the wet tiles.','Wet footprints','Wet footprints lead from the pool deck straight to Reg\'s deckchair, and back again.','The killer came from the pool deck.','was on the pool deck'),
            v('Front verandah','On the front verandah, watching the storm roll in.','When the lights went out, you heard {n} on the front verandah, jumping at the thunder.','Jasmine petals','White jasmine petals from the vine on the front verandah are stuck to Reg\'s eggnog glass.','The killer came from the front verandah.','was on the front verandah')]),
        dict(name='On your head', short='Head', ask='Who had what on their head tonight? Hats, antlers and crowns come off easily. Did anyone lose theirs?', vals=[
            v('Santa hat','A Santa hat.','Earlier you noticed {n} was wearing a Santa hat.','White fluff','A tuft of white pom-pom fluff is caught on Reg\'s collar.','The killer was wearing a Santa hat.','was wearing a Santa hat'),
            v('Antlers','Light-up reindeer antlers.','Earlier you noticed {n} was wearing light-up reindeer antlers.','A broken antler tip','A snapped plastic antler tip, still blinking, lies under the deckchair.','The killer was wearing reindeer antlers.','was wearing reindeer antlers'),
            v('Tinsel crown','A gold tinsel crown.','Earlier you noticed {n} was wearing a gold tinsel crown.','Gold tinsel','A strand of gold tinsel is floating in the last drops of the eggnog.','The killer was wearing a tinsel crown.','was wearing a tinsel crown')]),
        dict(name='What you were drinking', short='Drink', ask='What was everyone drinking? Share what you saw. Glasses tell tales.', vals=[
            v('Rum and cola','Rum and cola.','Before the blackout you saw {n} pouring a rum and cola.','A sticky ring','A sticky ring on the arm of the deckchair smells of rum and cola.','The killer was drinking rum and cola.','was drinking rum and cola'),
            v('Champagne','Champagne.','Before the blackout you saw {n} holding a glass of champagne.','A champagne cork','A champagne cork is jammed under the leg of the deckchair.','The killer was drinking champagne.','was drinking champagne'),
            v('Beer','A cold beer.','Before the blackout you saw {n} opening a beer.','A bottle cap','A beer bottle cap is pressed into the grass beside the chair.','The killer was drinking beer.','was drinking beer')])],
    herrings=[
        'Reg\'s reading glasses were found in the esky. He always said someone was hiding them.',
        'Someone tore the last page out of the guest book on the hall table.',
        'Muddy dog prints cross the deck. The Pembertons don\'t own a dog.',
        'Reg\'s phone shows a missed call at 8:14 pm from a contact saved as "DO NOT ANSWER".',
        'The bottle of almond essence in the pantry is completely full. So where did the poison come from?',
        'A draft of the new will was found half burnt in the barbie.',
        'Someone moved Reg\'s deckchair closer to the barbie earlier in the evening.',
        'A smashed snow globe lies at the bottom of the pool.'],
    chars=[
        dict(name='Delia Pemberton', role='The host, Reg\'s niece',
             intro='I\'m Delia, Reg\'s niece, and this is my house. I\'ve cooked for twenty people and kept Uncle Reg in eggnog all night. Frankly, I deserve a medal.',
             play='Gracious, stressed, and a little too keen to look after everyone.',
             secret='The house is mortgaged to the rafters. You\'ll lose it in March unless money turns up.',
             goal='Get at least two people to thank you for hosting.',
             motive='Thirty years I ran around after that man. Cooked, cleaned, smiled. And tomorrow he\'d cut me out for a "surprise"? I just helped his eggnog along a little. And I\'d still have the house.'),
        dict(name='Barry Pemberton', role='Delia\'s husband, on the barbie',
             intro='Barry. Delia\'s husband. Tongs in one hand, beer in the other. Uncle Reg called my snags "a crime against meat", which, rude.',
             play='Easygoing. Crack jokes when you\'re nervous.',
             secret='You\'ve been selling Reg\'s vintage wine collection online, one bottle at a time.',
             goal='Get someone to pretend to try one of your famous snags.',
             motive='He lent me money for the prawn burger van at forty per cent interest, then laughed when it went under. Every Christmas he\'d remind me. Not this Christmas, Reg.'),
        dict(name='Jasmine Cole', role='Reg\'s personal assistant',
             intro='Jasmine. Personal assistant to Mr Pemberton for six years. I know where everything is, and where everybody has been.',
             play='Brisk and precise. Always holding a notebook.',
             secret='You\'ve been writing Reg\'s furious letters to the council yourself, and enjoying it far too much.',
             goal='Correct at least two people on a small detail.',
             motive='He was going to fire me tomorrow. By text. After six years. And the "surprise" in the new will was leaving everything to his cat. Something in me just went click.'),
        dict(name='Dr Nigel Fairweather', role='Reg\'s golf partner and "the family doctor"',
             intro='Nigel Fairweather. Reg\'s golf partner and, I suppose, the family doctor. Terrible business. Terrible.',
             play='Pompous. Use long words.',
             secret='Your doctorate is in eighteenth-century poetry. You have never been a medical doctor. Everyone just assumed.',
             goal='Say "indubitably" three times.',
             motive='Reg found out I\'d been fiddling my golf handicap for twenty years, and he was going to announce it at the club dinner. My reputation! I couldn\'t allow it. Not over a few strokes.'),
        dict(name='Mrs Maureen Higgs', role='The housekeeper',
             intro='Mrs Higgs. I\'ve kept this house for thirty-one years. I know which stairs creak and which cupboards hold secrets.',
             play='Sharp-eyed and unimpressed by everyone.',
             secret='You read everyone\'s post before handing it over, and you steamed open Reg\'s new will last week.',
             goal='Find out one other player\'s secret before the vote.',
             motive='He promised me the beach shack. Promised! Tonight, over the trifle, he laughed and said he\'d been joking for thirty years. I\'d had enough of his jokes.'),
        dict(name='Shano Pemberton', role='Reg\'s grandson, who runs the surf shop',
             intro='Shano. Reg\'s grandson. I run the family surf shop down the coast. Grandpa says I\'m a waste of a good haircut.',
             play='Laid-back. Call everyone "legend".',
             secret='You crashed Reg\'s jet ski in November and told him the wind did it.',
             goal='Call at least three people "legend".',
             motive='He was selling the surf shop to a car park developer. My shop! Twenty years of my life. I didn\'t plan it, I swear. The almond stuff was just… there.'),
        dict(name='The Contessa', role='Reg\'s fiancée of three weeks',
             intro='Contessa Valentina Rossi. Reginald and I became engaged three weeks ago. A whirlwind! He is, was, a passionate man.',
             play='Glamorous and dramatic, with a mysterious accent.',
             secret='You are not a contessa. You\'re Val Ross from Toowoomba, and the accent comes and goes.',
             goal='Faint dramatically once, and hope somebody catches you.',
             motive='At dinner I saw his notes for the new will: "Leave the so-called Contessa nothing." After everything I did, three whole weeks of it! A girl has to look after herself, darling.'),
        dict(name='Gordon Pike', role='Reg\'s lawyer',
             intro='Gordon Pike, of Pike and Pike Lawyers. I\'m here to witness Mr Pemberton\'s new will in the morning. Nothing more, nothing less.',
             play='Careful. Never answer a question directly.',
             secret='You hate seafood but have eaten nine prawns tonight to be polite.',
             goal='Answer three questions with "I couldn\'t possibly comment."',
             motive='I\'d been borrowing from Reg\'s trust fund. Borrowing! A new will meant an audit, and an audit meant prison. It was him or me, and I\'ve always been rather fond of me.'),
        dict(name='Chef Antoine', role='The caterer',
             intro='Chef Antoine. I cater only the finest events. Tonight, for my sins, a barbecue.',
             play='Proud, French-ish, horrified by tomato sauce.',
             secret='The "hand-caught Moreton Bay bugs" on your menu came frozen from the supermarket.',
             goal='Get someone to admit they put tomato sauce on something tonight.',
             motive='Twelve years ago that man wrote a one-star review that closed my restaurant. Tonight he didn\'t even recognise me. He sent back my eggnog. So I sent it back to him, with a little something extra.'),
        dict(name='Ruby Pemberton', role='Reg\'s estranged daughter',
             intro='Ruby. Reg\'s daughter. Yes, that one. I haven\'t been invited to Christmas in fifteen years, so this year I invited myself.',
             play='Blunt and dry. Enjoy making people squirm.',
             secret='You\'re writing a tell-all book about the family and you\'ve been taking notes all night.',
             goal='Get someone to tell you an embarrassing family story.',
             motive='Fifteen years of silence, and tonight he told me I\'d get "one dollar, so you can\'t contest it." One dollar. So I made him a drink. A very special one.')])

PAV_HERO = '''<svg viewBox="0 0 420 300" role="img" aria-label="An empty cake plate with a chalk outline where the pavlova was, behind crime scene tape">
<ellipse cx="210" cy="230" rx="185" ry="48" fill="#fff" opacity=".18"/>
<ellipse cx="210" cy="218" rx="170" ry="44" fill="#fff"/><ellipse cx="210" cy="214" rx="140" ry="34" fill="#f3e6d6"/>
<path d="M110 205c0-48 18-70 40-74 8-22 32-30 52-20 18-14 46-10 58 8 26-2 44 18 44 44 14 8 18 24 6 42" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="12 9" stroke-linecap="round"/>
<g fill="#fff"><circle cx="150" cy="222" r="5"/><circle cx="166" cy="230" r="3"/><circle cx="260" cy="226" r="4"/><circle cx="282" cy="214" r="3"/><circle cx="230" cy="232" r="3.5"/></g>
<path d="M190 218q20-12 44 0" stroke="#ffd9e0" stroke-width="7" fill="none" stroke-linecap="round"/>
<circle cx="300" cy="236" r="9" fill="#e23b55"/><path d="M300 227l-4-7m4 7l5-6" stroke="#2e7d32" stroke-width="3"/>
<g transform="rotate(-12 210 90)"><rect x="-20" y="72" width="460" height="34" fill="#f5b81c"/><text x="210" y="96" text-anchor="middle" font-family="Figtree,sans-serif" font-weight="800" font-size="19" fill="#1a1a1a">PAV MISSING · DO NOT CROSS · PAV MISSING</text></g>
<text x="352" y="170" font-family="Shrikhand,serif" font-size="70" fill="#f5b81c">?</text>
</svg>'''

BBQ_HERO = '''<svg viewBox="0 0 420 300" role="img" aria-label="An empty deckchair beside a barbecue, a tipped eggnog glass, and crime scene tape">
<path d="M0 250h420" stroke="#e3b04b" stroke-width="2" opacity=".4"/>
<g stroke="#f6e9dc" stroke-width="6" stroke-linecap="round" fill="none"><path d="M130 250l50-95M175 250l-40-60M120 190l90 0"/></g>
<path d="M140 160l40-5 30 40-45 6z" fill="#b3264a"/><path d="M146 168l34-4M152 178l34-4M158 188l34-4" stroke="#f6e9dc" stroke-width="3"/>
<rect x="250" y="170" width="110" height="34" rx="8" fill="#3a1f26"/><path d="M262 170q43-40 86 0" fill="#3a1f26"/>
<g stroke="#ff6a3d" stroke-width="3" fill="none"><path d="M272 160q6-14 0-26M300 156q6-16 0-30M328 160q6-14 0-26"/></g>
<path d="M265 204l-12 46M345 204l12 46" stroke="#f6e9dc" stroke-width="5"/>
<g transform="rotate(70 215 238)"><path d="M205 225h22l-4 26h-14z" fill="#f6e9dc" opacity=".85"/></g>
<path d="M226 244q20 4 40 2" stroke="#f6e9dc" stroke-width="5" stroke-linecap="round" opacity=".7"/>
<g transform="rotate(-10 210 70)"><rect x="-20" y="52" width="460" height="34" fill="#e3b04b"/><text x="210" y="76" text-anchor="middle" font-family="Figtree,sans-serif" font-weight="800" font-size="19" fill="#1a0c10">CRIME SCENE · DO NOT CROSS · CRIME SCENE</text></g>
<path d="M60 120l14-28-8 0 12-26" stroke="#e3b04b" stroke-width="4" fill="none" stroke-linejoin="round"/>
</svg>'''

THEMES = {
 'pavlova': dict(
   fonts='family=Shrikhand',
   theme=(':root{color-scheme:light dark;--bg:light-dark(#fff3e2,#1e1418);--card:light-dark(#ffffff,#2b1d22);--ink:light-dark(#2a1418,#fdf0e2);'
          '--soft:light-dark(#7b5560,#d9bfc5);--line:light-dark(#f1d9c4,#4a3239);--acc:light-dark(#d42a46,#ff5a73);--onacc:#fff;'
          '--sup:light-dark(#0f6f7a,#1aa3b3);--onsup:#fff;--hi:#f5b81c;--heroBg:#d42a46;--heroInk:#fff;'
          '--evBg:#127f8c;--evInk:#fff;--tape:#f5b81c;--disp:Shrikhand,Georgia,serif}'
          ':root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}'
          # older phones (iOS before 17.5) don't know light-dark(): give them the light colours
          '@supports not (color:light-dark(#000,#fff)){:root{--bg:#fff3e2;--card:#ffffff;--ink:#2a1418;--soft:#7b5560;--line:#f1d9c4;'
          '--acc:#d42a46;--sup:#0f6f7a}}'),
   search='A family-friendly Aussie Christmas whodunit party game for 6 to 10 players. One host screen tells the story, shows three rounds of evidence with a timer and runs the vote and dramatic reveal, while each guest sees a secret character card and detective notebook on their phone. Strawberry red, pool teal and passionfruit yellow, like a murder mystery party kit or a game of Cluedo.'),
 'bbq': dict(
   fonts='family=Abril+Fatface',
   theme=(':root{color-scheme:dark;--bg:#1a0c10;--card:#2a141a;--ink:#f6e9dc;--soft:#cdb3a8;--line:#4a2a31;--acc:#ff6a3d;--onacc:#1a0c10;'
          '--sup:#e3b04b;--onsup:#1a0c10;--hi:#e3b04b;--heroBg:#2a141a;--heroInk:#f6e9dc;--evBg:#b3264a;--evInk:#fff;--tape:#e3b04b;'
          '--disp:"Abril Fatface",Georgia,serif}'),
   search='A cosy murder mystery party game set at an Australian Christmas Eve barbecue, for 6 to 10 players. One host screen tells the story, shows three rounds of evidence with a timer and runs the vote and dramatic reveal, while each guest sees a secret suspect card and detective notebook on their phone. Deep wine red with ember orange and brass, like a murder mystery dinner party kit.'),
}

def page(name, c, hero):
    for ch, a in zip(c['chars'], PATTERN):
        ch['a'] = a
    # sanity: all trait combinations unique
    assert len({tuple(x['a']) for x in c['chars']}) == len(c['chars'])
    t = THEMES[c['id']]
    qr = open(os.path.join(HERE, '..', 'qr', 'codes', name + '.html'), encoding='utf-8').read().strip()
    data = json.dumps(c, ensure_ascii=False).replace('</', '<\\/')
    return (ENGINE.replace('__TITLE__', c['title']).replace('__SEARCH__', t['search'])
            .replace('__FONTS__', t['fonts']).replace('__THEME__', t['theme'])
            .replace('__HERO__', hero).replace('__QR__', qr).replace('__CONTENT__', data))

os.makedirs(OUT, exist_ok=True)
for name, c, hero in [('missing-pavlova', PAV, PAV_HERO), ('christmas-bbq-murder', BBQ, BBQ_HERO)]:
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(name, c, hero))
    print('wrote', d)
