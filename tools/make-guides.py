"""Writes the guide pages (each into its own folder as index.html).

Run from the repository folder:  python tools/make-guides.py
The output is plain static HTML, so the site still has no build step:
edit the text below, run this once, and commit the pages it writes.
"""
import html, json, pathlib

SITE = 'https://2027-in-lights.vercel.app'
UPDATED = '2026-12-23'
ROOT = pathlib.Path(__file__).resolve().parent.parent
e = html.escape

# category colours, the same as the fireworks in the app
C = {'money': '#D9970F', 'work': '#E0672F', 'health': '#2E9E6E', 'travel': '#3E86D0',
     'love': '#D9467C', 'learn': '#8461D2', 'life': '#E06A5A', 'buy': '#1F9C99'}


def ideas(groups):
    """groups: [(colour key, heading, [items])] -> a two-column list of ideas"""
    out = ['<div class="cats">']
    for key, head, items in groups:
        out.append(f'<div style="--c:{C[key]}"><h3 class="dot">{e(head)}</h3><ul>'
                   + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul></div>')
    return '\n'.join(out + ['</div>'])


def table(head, rows):
    th = ''.join(f'<th>{e(h)}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


PAGES = []

# ---------------------------------------------------------------- the main guide
PAGES.append(dict(
    slug='vision-board-2027',
    published='2026-12-22',
    nav='How to make a vision board for 2027',
    title='How to Make a Vision Board for 2027: Ideas, Steps and a Free Maker',
    desc='How to make a 2027 vision board: what to put on it, ideas for money, career, health and travel, and a free online vision board maker for your phone.',
    h1='How to make a vision board for 2027',
    lead='A vision board is a picture of the year you want. Here is what to put on yours, ideas for every part of life, and a free way to make one in a few minutes.',
    body=f'''
<h2>What is a vision board?</h2>
<p>A vision board is a collection of your goals, shown as pictures and short words, kept somewhere you will see it often. Some people cut photos from magazines and pin them to a corkboard. Others make one online and set it as their phone wallpaper.</p>
<p>It works because it keeps your goals in front of you. A goal you see every morning is much harder to forget in March than one written once in a notebook on New Year's Day.</p>

<h2>How to make a 2027 vision board in five steps</h2>
<ol>
  <li><strong>Write your wishes for 2027.</strong> Start with whatever comes first. "Run my first 10K", "Visit Kyoto in autumn", "Save an emergency fund". Short and specific is best.</li>
  <li><strong>Cover every part of life.</strong> Look at money, career, health, travel, relationships, learning and the things you want to buy. A board that is all work, or all travel, tends to feel unbalanced by summer.</li>
  <li><strong>Give each goal a picture.</strong> A photo of the place, the finish line or the thing you are saving for makes a goal feel real. Pinterest is a good place to find one.</li>
  <li><strong>Pick a month and a first small step.</strong> "Visit Kyoto" becomes "October: open a travel savings account this week". This is the step most vision boards skip, and the one that makes the difference.</li>
  <li><strong>Put it where you will see it.</strong> Your phone's lock screen is the place you look most. Check in once a month and tick off what you have done.</li>
</ol>
<p><a href="../">2027 in lights</a> does all five. Each goal goes up as a firework in its own colour, and you can add a photo, a month and small steps to it, then save the whole sky as a wallpaper.</p>

<h2>2027 vision board ideas</h2>
<p>Stuck on a blank board? Borrow from these and change the details to fit your life. There are many more in <a href="../vision-board-ideas-2027/">100 vision board ideas for 2027</a>.</p>
{ideas([
    ('money', 'Money', ['Build a six-month emergency fund', 'Start a monthly investment and never skip it', 'Pay off a credit card or a loan']),
    ('work', 'Career', ['Lead a project I am proud of', 'Ask for the promotion or the raise', 'Start the side business I keep talking about']),
    ('health', 'Health and fitness', ['Run my first 10K or half marathon', 'Sleep eight hours on most nights', 'Strength train twice a week']),
    ('travel', 'Travel', ['See the northern lights', 'Take one trip on my own', 'Visit a new country']),
    ('love', 'Relationships', ['Sunday dinner with family every month', 'Call an old friend each week', 'Plan one real date night a month']),
    ('learn', 'Learning', ['Read 24 books', 'Reach conversational level in a new language', 'Finish an online course']),
    ('life', 'Life and habits', ['Wake up early and journal', 'Make my home feel calm', 'Spend less time on my phone']),
    ('buy', 'Things to buy', ['A new laptop for my work', 'A good camera', 'My first car']),
])}

<h2>Paper or digital vision board?</h2>
{table(['', 'Paper board', 'Digital board'], [
    ['Where you see it', 'On one wall at home', 'On your phone, every time you unlock it'],
    ['Changing it', 'Cut, glue, start again', 'Edit a goal in seconds'],
    ['Tracking progress', 'By hand', 'Steps you tick off, with monthly check-ins'],
    ['Best for', 'An afternoon of making something', 'Keeping goals in front of you all year'],
])}
<p>Many people do both: an afternoon making a paper board with friends, then a <a href="../digital-vision-board/">digital vision board</a> on their phone for the rest of the year.</p>

<h2>How to stick with your vision board all year</h2>
<ul>
  <li><strong>Keep it small.</strong> Five to twelve goals is plenty.</li>
  <li><strong>Make the first step tiny.</strong> "Put on running shoes" beats "Run 5K" on a cold Monday.</li>
  <li><strong>Check in monthly.</strong> Pick a day, such as the first Sunday of each month, to look at your board and adjust it.</li>
  <li><strong>Celebrate what comes true.</strong> Marking a goal as done is the best reason to keep going.</li>
  <li><strong>Write to your future self.</strong> A letter to open on 31 December 2027 is a lovely way to end the year.</li>
</ul>
<p>For a month-by-month way to plan the year, read <a href="../2027-goals/">2027 goals: how to set them and keep them</a>.</p>
''',
    faq=[
        ('Is 2027 in lights free?', 'Yes. Every feature is free, and there is no account to create.'),
        ('Can I make a vision board on my phone?', 'Yes. It works in the browser on a phone, tablet or laptop, and you can add it to your home screen to use it like an app, even offline.'),
        ('Where are my goals stored?', 'In your own browser on your own device. They are not uploaded. Use Save, then Back up, to keep a copy or move them to another device.'),
        ('Can I turn my vision board into a wallpaper?', 'Yes. Save it as a wallpaper sized for a phone, a tablet or a laptop, so you see your goals every day.'),
        ('When should I make my 2027 vision board?', "Any time. Many people make one in the last weeks of December or on New Year's Day, but a vision board made in March works just as well."),
        ('How many goals should a vision board have?', 'Most people do well with five to twelve. Enough to cover the parts of life that matter to you, few enough that you remember them all.'),
    ]))

# ---------------------------------------------------------------- ideas
PAGES.append(dict(
    slug='vision-board-ideas-2027',
    nav='100 vision board ideas for 2027',
    title='100 Vision Board Ideas for 2027, Sorted by Category',
    desc='100 vision board ideas for 2027 for money, career, health, travel, love, learning and home, plus picture ideas and words to put on your board.',
    h1='100 vision board ideas for 2027',
    lead='A long list to borrow from, sorted by the parts of life most people care about. Pick the ones that make you a little excited, change the details, and leave the rest.',
    body=f'''
<p>A good vision board idea is specific enough that you would know when it has happened. "Be healthier" is hard to picture. "Run a 10K in October" gives you a finish line, a month and a photo to look for. Use the ideas below as starting points and make each one yours.</p>

<h2>Money and savings</h2>
{ideas([('money', 'Saving', ['Build an emergency fund that covers six months', 'Save for a home deposit', 'Put a fixed amount aside on payday, every payday', 'Open a savings account for a dream trip', 'Have a no-spend month']),
        ('money', 'Growing and clearing', ['Start a monthly investment and keep it going all year', 'Pay off a credit card in full', 'Clear a student or car loan', 'Track every expense for one month', 'Earn money from a skill or a hobby'])])}

<h2>Career and work</h2>
{ideas([('work', 'Growing at work', ['Lead a project I am proud of', 'Ask for the promotion or the raise', 'Get a certification in my field', 'Find a mentor, or become one', 'Speak at a meetup or a conference']),
        ('work', 'Building something', ['Launch the side business', 'Win my first freelance client', 'Build a portfolio website', 'Start a newsletter or a blog and post monthly', 'Move into the job I actually want'])])}

<h2>Health and fitness</h2>
{ideas([('health', 'Moving', ['Run my first 5K, 10K or half marathon', 'Strength train twice a week', 'Walk 8,000 steps most days', 'Learn to swim properly', 'Try a yoga or a dance class']),
        ('health', 'Feeling good', ['Sleep eight hours on most nights', 'Cook at home five nights a week', 'Drink more water than coffee', 'Book the health check-ups I keep putting off', 'Take one full rest day every week'])])}

<h2>Travel and adventure</h2>
{ideas([('travel', 'Places', ['See the northern lights', 'Visit Japan in cherry blossom or autumn season', 'Take a road trip with no fixed plan', 'Go somewhere I have never been, even nearby', 'Visit family who live far away']),
        ('travel', 'Experiences', ['Take one trip on my own', 'Hike to a summit at sunrise', 'Sleep under the stars', 'Learn to say thank you in five languages', 'Get my passport renewed and ready'])])}

<h2>Love, family and friends</h2>
{ideas([('love', 'Family and partner', ['Sunday dinner with family every month', 'A real date night once a month', 'Plan a trip with my parents', 'Start a family tradition', 'Write letters to the people I love']),
        ('love', 'Friends and community', ['Call one old friend each week', 'Host a dinner for friends', 'Join a club or a group', 'Say yes to more invitations', 'Make one new close friend'])])}

<h2>Learning and creativity</h2>
{ideas([('learn', 'Learning', ['Read 24 books', 'Reach conversational level in a new language', 'Finish an online course', 'Learn to code a small project', 'Learn to cook five dishes really well']),
        ('learn', 'Making things', ['Learn guitar, piano or another instrument', 'Fill a sketchbook', 'Write a short story or the first chapter', 'Take a photo every day for a month', 'Make something by hand and give it away'])])}

<h2>Home, habits and mindset</h2>
{ideas([('life', 'Habits', ['Wake up at the same time every day', 'Journal for five minutes each morning', 'Spend less time on my phone', 'Meditate for ten minutes a day', 'Go to bed before midnight']),
        ('life', 'Home and self', ['Make my home feel calm and tidy', 'Grow plants or a small garden', 'Say no more often', 'Spend a full day offline each month', 'Be kinder to myself'])])}

<h2>Things to buy and save up for</h2>
{ideas([('buy', 'Big things', ['My first car', 'A new laptop for my work', 'A bicycle for weekends', 'Furniture that makes home feel finished', 'A good camera']),
        ('buy', 'Small joys', ['Running shoes I love', 'A proper desk chair', 'A watch to mark a milestone', 'Concert tickets for a favourite artist', 'A course or a class instead of a thing'])])}

<h2>Fun, play and giving back</h2>
{ideas([('life', 'Fun and play', ['Go to a music festival', 'Try one new food every month', 'Have a weekend with no plans at all', 'Learn a party trick or a card game', 'Plan a themed birthday I will remember']),
        ('love', 'Giving back', ['Volunteer with a cause I care about', 'Give blood', 'Mentor someone just starting out', 'Donate clothes and things I no longer use', 'Do one kind thing for a stranger each week'])])}

<h2>Milestones and firsts</h2>
{ideas([('work', 'Milestones', ['Move into my own place', 'Move to a new city', 'Celebrate a big anniversary properly', 'Graduate or finish a qualification', 'Get my driving licence']),
        ('travel', 'Firsts', ['My first time on a plane', 'Hang my own painting on the wall', 'Cook a full dinner for ten people', 'Plant a tree', 'Learn to surf or to ride a horse'])])}

<h2>Picture ideas for your board</h2>
<p>The picture matters as much as the words. Choose one that shows the moment the goal comes true, not just the topic.</p>
<ul>
  <li>For a race: a finish line, a medal, or shoes on a trail at sunrise.</li>
  <li>For saving: the place, the car or the home you are saving for, not a pile of coins.</li>
  <li>For travel: the exact view you want to stand in front of.</li>
  <li>For a career goal: a desk, a stage or a book cover that matches the role you want.</li>
  <li>For family: a table full of people, or an old photo of the people you mean.</li>
</ul>
<p>In <a href="../">2027 in lights</a>, open a firework and choose "Find one on Pinterest" to search for a picture of that exact wish.</p>

<h2>Words to put on your vision board</h2>
<p>A few words can set the tone for the whole year. Pick one word or one short line and put it in the middle.</p>
<ul>
  <li>One word for the year: calm, brave, steady, bloom, finish, begin, enough.</li>
  <li>"Small steps, every month."</li>
  <li>"This is the year I do it."</li>
  <li>"Slow progress is still progress."</li>
  <li>"Make room for what matters."</li>
</ul>

<h2>How to choose from 100 ideas</h2>
<ol>
  <li>Read the list once and note every idea that makes you feel something.</li>
  <li>Cross out anything you picked because you think you should.</li>
  <li>Keep five to twelve, with at least one from three different categories.</li>
  <li>Rewrite each one with a number or a month in it.</li>
</ol>
<p>Then <a href="../vision-board-2027/">make your 2027 vision board</a> and set it as your <a href="../vision-board-wallpaper/">phone wallpaper</a>.</p>
''',
    faq=[
        ('What should I put on my 2027 vision board?', 'Five to twelve specific goals from different parts of your life, each with a picture that shows the moment it comes true, and one word or line for the year.'),
        ('How many ideas should go on a vision board?', 'Five to twelve works for most people. More than that and it becomes hard to remember them or to make progress on all of them.'),
        ('Where can I find pictures for my vision board?', 'Pinterest, your own photos, or free photo sites. In 2027 in lights you can search Pinterest for a picture of each wish with one tap.'),
        ('Can I change my vision board during the year?', 'Yes, and you should. Goals change. A monthly check-in is a good time to add, remove or reword a goal.'),
    ]))

# ---------------------------------------------------------------- wallpaper
PAGES.append(dict(
    slug='vision-board-wallpaper',
    nav='Vision board wallpaper for your phone',
    title='Vision Board Wallpaper for Your Phone: Make One Free for 2027',
    desc='Make a 2027 vision board wallpaper for your phone, tablet or laptop for free, then set it as your lock screen on iPhone or Android. Step by step.',
    h1='How to make a vision board wallpaper for your phone',
    lead='The best place for a vision board is the screen you look at a hundred times a day. Here is how to make one for free and set it on an iPhone, an Android phone or a laptop.',
    body=f'''
<h2>Why a vision board wallpaper works</h2>
<p>A paper board on a wall is easy to stop seeing after a few weeks. Your phone is different. You unlock it many times a day, so a wallpaper of your goals is a small reminder every time, without any effort.</p>

<h2>Make your wallpaper in 2027 in lights</h2>
<ol>
  <li>Open <a href="../">2027 in lights</a> and type your first goal. Press Launch and it goes up as a firework.</li>
  <li>Add a few more. Open a firework to give it a photo, a month or a short caption.</li>
  <li>Press <strong>Save</strong> at the top right.</li>
  <li>Choose <strong>Phone</strong>, <strong>Tablet</strong> or <strong>Laptop</strong>, and a sky colour: blush, peach, mint, lilac or baby blue.</li>
  <li>Press <strong>Save wallpaper</strong>. On a phone you can save it straight to your photos.</li>
</ol>
<p>It is free and needs no account. The wallpaper is made on your own device, so your goals are not uploaded anywhere.</p>

<h2>Wallpaper sizes</h2>
{table(['Screen', 'Size in pixels', 'Fits'], [
    ['Phone', '1179 × 2556', 'Modern iPhones and most Android phones'],
    ['Tablet', '2048 × 2732', 'iPad and Android tablets'],
    ['Laptop', '2880 × 1800', 'MacBook, Windows laptops and desktop screens'],
])}
<p>Your phone crops and scales the picture to fit, so the same file works on screens of slightly different sizes.</p>

<h2>Set it as your wallpaper on iPhone</h2>
<ol>
  <li>Open the picture in the Photos app.</li>
  <li>Tap the Share button, then <strong>Use as Wallpaper</strong>.</li>
  <li>Pinch to position it, then tap <strong>Add</strong>.</li>
  <li>Choose <strong>Set as Wallpaper Pair</strong> to use it on both the lock screen and the home screen.</li>
</ol>
<p>You can also go to Settings, then Wallpaper, then Add New Wallpaper, and pick it from Photos.</p>

<h2>Set it as your wallpaper on Android</h2>
<ol>
  <li>Open the picture in Google Photos or your Gallery app.</li>
  <li>Tap the menu (three dots), then <strong>Use as</strong> or <strong>Set as wallpaper</strong>.</li>
  <li>Choose the lock screen, the home screen, or both.</li>
</ol>
<p>The names differ a little between Samsung, Pixel and other phones, but the option is always in the picture's menu.</p>

<h2>Set it on a laptop</h2>
<ul>
  <li><strong>Windows:</strong> right-click the picture and choose <strong>Set as desktop background</strong>.</li>
  <li><strong>Mac:</strong> open System Settings, then Wallpaper, then <strong>Add Photo</strong>, and choose the picture.</li>
</ul>

<h2>Tips for a wallpaper you will not get tired of</h2>
<ul>
  <li><strong>Lock screen first.</strong> It is the screen you see most, and it is not covered by app icons.</li>
  <li><strong>Fewer goals look better.</strong> Five to eight fireworks are easy to read at a glance.</li>
  <li><strong>Use short captions.</strong> "10K in October" reads better on a small screen than a full sentence.</li>
  <li><strong>Refresh it monthly.</strong> Mark what came true, add the next step, and save a new one. A fresh picture gets noticed again.</li>
  <li><strong>Match the season.</strong> Try a different sky colour each quarter.</li>
</ul>
<p>Need goals to put on it? Start with <a href="../vision-board-ideas-2027/">100 vision board ideas for 2027</a>.</p>
''',
    faq=[
        ('How do I make a vision board wallpaper for free?', 'Open 2027 in lights, add your goals, press Save, choose Phone, Tablet or Laptop, and press Save wallpaper. It is free and needs no account.'),
        ('What size is a phone wallpaper?', 'The phone wallpaper is 1179 by 2556 pixels, which fits modern iPhones and most Android phones. Your phone scales it to fit.'),
        ('Should I put my vision board on my lock screen or home screen?', 'The lock screen, if you choose one. You see it every time you pick up your phone, and app icons do not cover it.'),
        ('Can I make a vision board wallpaper for my laptop?', 'Yes. Choose Laptop before saving to get a 2880 by 1800 picture, which fits most laptop and desktop screens.'),
    ]))

# ---------------------------------------------------------------- digital board
PAGES.append(dict(
    slug='digital-vision-board',
    nav='Free digital vision board app',
    title='Free Digital Vision Board App: Make One Online, No Sign-up',
    desc='A free digital vision board app that works in your browser and on your phone. Add goals and photos, plan by month, track steps. No account, nothing uploaded.',
    h1='A free digital vision board app',
    lead='Make a vision board online in a few minutes, keep it on your phone, and come back to it all year. No account, no download, and your goals never leave your device.',
    body=f'''
<h2>What is a digital vision board?</h2>
<p>A digital vision board is a vision board you make on a phone or a computer instead of on paper. Instead of cutting and gluing pictures, you add them from your camera roll or the web. The big difference is that it can live where you already look all day: your phone.</p>

<h2>Why go digital</h2>
<ul>
  <li><strong>It is always with you.</strong> Set it as your wallpaper and you see it every time you unlock your phone.</li>
  <li><strong>It changes with you.</strong> Edit a goal, swap a photo or add a new wish in seconds.</li>
  <li><strong>It tracks progress.</strong> Break goals into small steps and tick them off.</li>
  <li><strong>It costs nothing.</strong> No magazines, no glue, no printing.</li>
</ul>

<h2>What 2027 in lights can do</h2>
<p><a href="../">2027 in lights</a> is a vision board made of fireworks. Every goal you type goes up into the sky in the colour of its part of life.</p>
{table(['Feature', 'What it does'], [
    ['Goals by category', 'Money, career, life, health and fitness, travel, things to buy, relationships, learning, or a category of your own'],
    ['Photos', 'Upload, paste or drag in a picture for each goal, or search Pinterest for one'],
    ['Months', 'Give each goal a month and slide through the year to see your plan'],
    ['Small steps', 'Up to six steps per goal, with a ring that fills as you tick them off'],
    ['Progress', 'Shows what to do next and offers a monthly check-in'],
    ['Letter to December', 'Write to yourself now and open it on 31 December 2027'],
    ['Wallpapers', 'Save your board for a phone, a tablet or a laptop'],
    ['Video', 'Your goals launching as fireworks, sized for stories'],
    ['Calendar', 'A reminder in each goal’s month, as a calendar file'],
    ['Voice', 'Say a goal instead of typing it, in browsers that support it'],
])}

<h2>Use it like an app</h2>
<p>You do not need an app store. Open the site, then add it to your home screen:</p>
<ul>
  <li><strong>Android, Chrome and Edge:</strong> choose Save, then Get the app, then Install.</li>
  <li><strong>iPhone and iPad:</strong> in Safari, tap Share, then Add to Home Screen.</li>
</ul>
<p>Once it is on your home screen it opens full screen, works without a connection, and your browser is far less likely to clear your goals.</p>

<h2>Private by design</h2>
<p>There is no account and no server storing your goals. Everything you write, every photo and your letter stay in your own browser on your own device. That also means your board does not follow you to another phone automatically. To move it, choose Save, then Back up, and restore the file on the other device.</p>

<h2>Paper, collage apps or a vision board app?</h2>
{table(['', 'Paper board', 'Collage templates', '2027 in lights'], [
    ['Cost', 'Supplies', 'Often free, extras paid', 'Free'],
    ['Account needed', 'No', 'Usually', 'No'],
    ['Plans goals by month', 'No', 'No', 'Yes'],
    ['Tracks steps', 'By hand', 'No', 'Yes'],
    ['Phone wallpaper', 'Take a photo of it', 'Yes', 'Yes'],
    ['Works offline', 'Yes', 'Rarely', 'Yes, once installed'],
])}
<p>New to vision boards? Read <a href="../vision-board-2027/">how to make a vision board for 2027</a> first.</p>
''',
    faq=[
        ('Is there a free vision board app?', 'Yes. 2027 in lights is free, works in your browser on any phone or computer, and can be added to your home screen like an app.'),
        ('Do I need to create an account?', 'No. There is no sign-up. Your goals are stored in your own browser.'),
        ('Can I use my digital vision board offline?', 'Yes. After your first visit, and especially once it is added to your home screen, it opens without a connection.'),
        ('Can I use it on more than one device?', 'Your board stays on the device where you made it. Use Save, then Back up, and restore that file on another device to move it.'),
    ]))

# ---------------------------------------------------------------- goals
PAGES.append(dict(
    slug='2027-goals',
    nav='2027 goals and New Year resolutions',
    title="2027 Goals: How to Set New Year's Resolutions You Will Keep",
    desc="Set 2027 goals you will actually keep: turn vague New Year's resolutions into specific goals, plan them month by month, and track small steps.",
    h1="2027 goals: how to set resolutions you will actually keep",
    lead="Most New Year's resolutions are forgotten by February. Not because people lack willpower, but because the goal was too vague to act on. Here is a simple way to fix that for 2027.",
    body=f'''
<h2>Why most resolutions fade</h2>
<ul>
  <li><strong>They are vague.</strong> "Get fit" does not tell you what to do on a Tuesday.</li>
  <li><strong>There is no first step.</strong> Big goals with no small starting point feel heavy.</li>
  <li><strong>They are out of sight.</strong> A list written on 1 January is rarely read again.</li>
  <li><strong>There are too many.</strong> Twenty resolutions compete for the same evenings.</li>
</ul>

<h2>Turn a resolution into a goal</h2>
<p>Add three things to every resolution: a number, a month and a first step you could do this week.</p>
{table(['Resolution', '2027 goal', 'First step this week'], [
    ['Get fit', 'Run a 10K in October', 'Walk-run for 20 minutes on Saturday'],
    ['Save money', 'Save a three-month emergency fund by July', 'Set up an automatic transfer on payday'],
    ['Read more', 'Read 24 books, two a month', 'Pick the first book and leave it by the bed'],
    ['Travel', 'Visit Kyoto in November', 'Open a travel savings account'],
    ['Be less stressed', 'Ten minutes of quiet every morning', 'Put the phone in another room before bed'],
    ['Learn a language', 'Hold a 10-minute conversation in Spanish by December', 'Do one lesson a day for a week'],
    ['Grow my career', 'Lead one project end to end by June', 'Tell my manager I want to'],
])}

<h2>Plan 2027 month by month</h2>
<p>Spreading goals across the year stops everything landing on January. A simple shape for 2027:</p>
{table(['Months', 'Focus'], [
    ['January and February', 'Habits: the small daily things that support every other goal'],
    ['March and April', 'Learning: start the course, the language or the instrument'],
    ['May and June', 'Health: training for a summer or autumn event'],
    ['July and August', 'Travel and rest'],
    ['September and October', 'Career: the big project, the application, the launch'],
    ['November and December', 'Money and wrapping up: savings targets, gifts, reflection'],
])}
<p>In <a href="../">2027 in lights</a> you give each goal a month, then slide through the year to see what is coming. Press Play to watch the whole year launch in order.</p>

<h2>Keep going all year</h2>
<ol>
  <li><strong>Pick five to twelve goals.</strong> Fewer goals get more of your attention.</li>
  <li><strong>Put them in front of you.</strong> A <a href="../vision-board-wallpaper/">vision board wallpaper</a> keeps them on your lock screen.</li>
  <li><strong>Check in once a month.</strong> Ask what you did, what got in the way, and what the next small step is.</li>
  <li><strong>Adjust without guilt.</strong> Changing a goal is planning, not failing.</li>
  <li><strong>Mark what comes true.</strong> Seeing a finished goal is what makes the next one feel possible.</li>
</ol>

<h2>Need ideas?</h2>
<p>Browse <a href="../vision-board-ideas-2027/">100 vision board ideas for 2027</a>, sorted by money, career, health, travel, relationships and more.</p>
''',
    faq=[
        ('How many goals should I set for 2027?', 'Five to twelve. Enough to cover the parts of life that matter to you, few enough to give each one real attention.'),
        ("What is the difference between a resolution and a goal?", 'A resolution is a wish, like "get fit". A goal adds a number, a deadline and a first step, like "run a 10K in October, starting with a 20-minute walk-run on Saturday".'),
        ('When should I start working on my 2027 goals?', 'This week, with one small first step. Big goals become manageable when the first action is tiny.'),
        ('What if I fall behind on a goal?', 'Change the month or make the next step smaller. A monthly check-in is the right moment to adjust.'),
    ]))

# ---------------------------------------------------------------- students
PAGES.append(dict(
    slug='vision-board-for-students',
    nav='Vision board for students',
    title='Vision Board for Students: 2027 Ideas for School and College',
    desc='A vision board for students: 2027 goal ideas for grades, exams, skills, internships, money and wellbeing, with a free online maker for your phone.',
    h1='A vision board for students',
    lead='School and college years move fast. A vision board helps you decide what this year is for, from exams and skills to friends, money and sleep.',
    body=f'''
<h2>Why students make vision boards</h2>
<p>A student year has a clear shape: terms, exams, breaks and deadlines. That makes it a good fit for a vision board planned by month. It also helps you balance the things that compete for your time, such as studying, a part-time job, friends and rest.</p>

<h2>Vision board ideas for students</h2>
{ideas([
    ('learn', 'Grades and exams', ['Get the grade I need in my hardest subject', 'Finish revision two weeks before exams', 'Study in focused 25-minute blocks', 'Ask a question in every class for a month']),
    ('work', 'Skills and career', ['Land an internship or a summer job', 'Build one project for my portfolio', 'Learn a tool employers ask for', 'Write a CV I am proud of']),
    ('money', 'Money', ['Stick to a weekly budget', 'Save for a laptop or a trip', 'Earn money from tutoring or a skill', 'Avoid buying anything on impulse for a month']),
    ('health', 'Wellbeing', ['Sleep before midnight on school nights', 'Exercise three times a week', 'Cook simple meals instead of ordering', 'Take one evening a week fully off']),
    ('love', 'Friends and family', ['Join a club or a team', 'Call home every Sunday', 'Make one new close friend', 'Plan a trip with friends after exams']),
    ('travel', 'Experiences', ['Study abroad or apply to', 'Go to a festival or a concert', 'Visit a city I have never seen', 'Try something completely new each term']),
])}

<h2>Plan it around your academic year</h2>
<ol>
  <li><strong>Mark exam months first.</strong> Put lighter goals in those months and bigger ones in the breaks.</li>
  <li><strong>Give every goal a month.</strong> "Internship" becomes "Apply to five internships in February".</li>
  <li><strong>Add one small step.</strong> "Open the application page" is a fine first step.</li>
  <li><strong>Check in at the end of each term,</strong> or each month if you like.</li>
</ol>

<h2>Free and private</h2>
<p><a href="../">2027 in lights</a> is free, needs no account and works on the phone you already carry. Nothing you write is uploaded, so it is fine for goals you would rather keep to yourself. Save your board as a <a href="../vision-board-wallpaper/">phone wallpaper</a> so you see it between classes.</p>

<h2>Make it a group activity</h2>
<p>A vision board evening works well for a study group, a dorm floor or a class. Everyone makes their own board on their phone, shares one goal out loud, and checks in with each other at the end of term.</p>
<p>For more ideas, see <a href="../vision-board-ideas-2027/">100 vision board ideas for 2027</a>.</p>
''',
    faq=[
        ('What should a student put on a vision board?', 'A mix of academic goals, skills, money, health and friendships, each with a month. For example: get the grade you need, land an internship, stick to a budget, and sleep before midnight.'),
        ('Is the vision board app free for students?', 'Yes. 2027 in lights is free for everyone and needs no account or email.'),
        ('Can I make a vision board on my phone for school?', 'Yes. It works in the browser on any phone, and you can save it as your lock screen wallpaper.'),
    ]))

# ---------------------------------------------------------------- couples
PAGES.append(dict(
    slug='vision-board-for-couples',
    nav='Vision board for couples',
    title='Couples Vision Board: Shared Goals and Ideas for 2027',
    desc='Make a couples vision board for 2027: shared goal ideas for travel, money, home and time together, questions to ask each other, and a free maker.',
    h1='A vision board for couples',
    lead='A shared vision board is a chance to talk about the year you want together: where you will go, what you are saving for, and the small things that make a week feel good.',
    body=f'''
<h2>Why make a vision board together</h2>
<p>Couples often know their own goals but not each other's. Making a board together turns that into a conversation. You find the goals you share, notice the ones that need a compromise, and end up with a plan you both want.</p>

<h2>Questions to ask each other first</h2>
<ul>
  <li>What was the best moment of this year for you?</li>
  <li>Where do you want to be, or live, by the end of 2027?</li>
  <li>What is one thing you want to do together that we have never done?</li>
  <li>What are we saving for, and by when?</li>
  <li>What would make an ordinary week better?</li>
  <li>What do you need from me to reach your own goal this year?</li>
</ul>

<h2>Shared vision board ideas</h2>
{ideas([
    ('travel', 'Travel', ['A trip just for the two of us', 'One weekend away every season', 'Visit the place where one of us grew up', 'Plan a bucket-list trip for 2028']),
    ('money', 'Money and home', ['Save for a home deposit', 'Build a joint emergency fund', 'Pay off a shared debt', 'Make our home feel finished, room by room']),
    ('love', 'Time together', ['A real date night once a month', 'Phones away at dinner', 'A new tradition for Sundays', 'Write each other a letter at the end of the year']),
    ('health', 'Health', ['Train for a race together', 'Cook together three nights a week', 'Walk together after dinner', 'Go to bed at the same time']),
    ('learn', 'Learning', ['Take a class together: dance, cooking or pottery', 'Learn the language of a place we want to visit', 'Read the same book each month']),
    ('life', 'Family and friends', ['Host friends once a month', 'Plan time with both families', 'Volunteer together', 'Get a pet, or decide not to yet']),
])}

<h2>How to make it as a date night</h2>
<ol>
  <li>Set aside an evening, with food and no other plans.</li>
  <li>Each write your own wishes for 2027 first, separately, for ten minutes.</li>
  <li>Share them and circle the ones you have in common.</li>
  <li>Choose five to eight shared goals and give each one a month.</li>
  <li>Add a photo to each, and a first small step for one of you to take this week.</li>
  <li>Save it as a wallpaper on both phones.</li>
</ol>

<h2>Sharing one board between two phones</h2>
<p>In <a href="../">2027 in lights</a> your board is stored privately on the device where you make it. To share it, make the board on one phone, then choose Save, then Back up, and send the file to your partner. They open the site and choose Restore. You can both also save the same <a href="../vision-board-wallpaper/">wallpaper</a>.</p>
<p>Want more ideas? See <a href="../vision-board-ideas-2027/">100 vision board ideas for 2027</a>.</p>
''',
    faq=[
        ('What should a couple put on a vision board?', 'Shared goals for travel, money, home and time together, plus one or two personal goals each that the other wants to support.'),
        ('How do couples make a vision board together?', 'Write your own wishes separately, share them, pick five to eight you have in common, give each a month and a first step, and save it as a wallpaper on both phones.'),
        ('Can two people use the same digital vision board?', 'Yes. Make it on one device, choose Save then Back up, send the file, and restore it on the other device.'),
    ]))


# ---------------------------------------------------------------- page shell
def page(p):
    url = f'{SITE}/{p["slug"]}/'
    graph = [
        {'@type': 'Article', 'headline': p['h1'], 'description': p['desc'], 'image': f'{SITE}/preview.jpg',
         'datePublished': p.get('published', UPDATED), 'dateModified': UPDATED, 'inLanguage': 'en', 'mainEntityOfPage': url,
         'publisher': {'@type': 'Organization', 'name': '2027 in lights', 'url': f'{SITE}/'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '2027 in lights', 'item': f'{SITE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': p['nav'], 'item': url}]},
    ]
    if p.get('faq'):
        graph.append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]})
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/')
    faq = ''
    if p.get('faq'):
        faq = '<h2>Questions people ask</h2>\n' + '\n'.join(
            f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(p['faq']))
    others = [o for o in PAGES if o is not p]
    more = '<div class="more"><h2>Keep reading</h2><ul>' + ''.join(
        f'<li><a href="../{o["slug"]}/">{e(o["nav"])}</a></li>' for o in others) + '</ul></div>'
    foot = ''.join(f'<li><a href="../{o["slug"]}/">{e(o["nav"])}</a></li>' for o in PAGES)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#F2B5C8">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="icon" href="../favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="manifest" href="../manifest.webmanifest">
<meta property="og:type" content="article">
<meta property="og:site_name" content="2027 in lights">
<meta property="og:title" content="{e(p["h1"][0].upper() + p["h1"][1:])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/preview.jpg?v=wish">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};
if(location.protocol==='https:'&&!/github\\.io$/.test(location.hostname)){{const a=document.createElement('script');a.defer=true;a.src='/_vercel/insights/script.js';document.head.append(a)}}
if('serviceWorker'in navigator&&/^https?:$/.test(location.protocol))navigator.serviceWorker.register('../sw.js',{{scope:'../'}}).catch(()=>{{}});</script>
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600&family=Unbounded:wght@300;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../guides.css">
</head>
<body>
<header><a class="brand" href="../">2027 in lights</a><a href="../">Open the vision board</a></header>
<nav class="crumbs" aria-label="Breadcrumb"><a href="../">2027 in lights</a> › {e(p["nav"])}</nav>

<section class="hero">
  <h1>{e(p["h1"])}</h1>
  <p class="lead">{e(p["lead"])}</p>
  <a class="go" href="../">Make your 2027 vision board</a>
  <p class="small">Free, no sign-up, works on your phone</p>
</section>

<main>
{p["body"].strip()}

{faq}

<div class="end">
  <a class="go" href="../">Make your 2027 vision board</a>
  <p class="small">Type a wish and watch it light up the sky</p>
</div>
{more}
</main>

<footer><nav aria-label="Guides"><h2>Guides</h2><ul>{foot}</ul></nav>
<a href="../">2027 in lights</a>, a free vision board for 2027. Your goals stay on your device.</footer>
</body>
</html>
'''


for p in PAGES:
    d = ROOT / p['slug']
    d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(page(p), encoding='utf-8', newline='\n')

urls = [f'{SITE}/'] + [f'{SITE}/{p["slug"]}/' for p in PAGES]
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{UPDATED}</lastmod>\n  </url>\n' for u in urls) + '</urlset>\n', encoding='utf-8', newline='\n')
print('\n'.join(urls))
