"""Writes every page of apprim.net. Edit the text here, then run: python3 build.py"""
import os
MAIL = '<a href="mailto:support@apprim.net">support@apprim.net</a>'
NAV = [('/qr-app/', 'QR app'), ('/party-game/', 'Party game'), ('/about/', 'About'), ('/support/', 'Support')]

def page(path, title, desc, body):
    nav = ''.join(f'<a href="{u}"{" aria-current=\"page\"" if "/" + path.replace("index.html", "") == u else ""}>{n}</a>' for u, n in NAV)
    robots = '<meta name="robots" content="noindex">\n' if path == '404.html' else f'<link rel="canonical" href="https://apprim.net/{path.replace("index.html", "")}">\n'
    html = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css?v=2">
</head>
<body>
<header><div class="wrap"><a class="logo" href="/"><img src="/favicon.svg" alt="" width="32" height="32">Apprim</a><nav aria-label="Main">{nav}</nav></div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<p>Apprim Limited. Registered in England and Wales, company number 17648348. Registered office: 9 Edge Hill, London, England, SW19 4LR.</p>
<p><a href="/support/">Support</a> &nbsp; <a href="/privacy.html">Privacy</a> &nbsp; <a href="/terms/">Terms</a> &nbsp; {MAIL}</p>
</div></footer>
</body>
</html>
'''
    if os.path.dirname(path): os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(html)

def shot(n, alt, eager=False):
    return f'<img class="shot" src="/img/{n}.webp" width="600" height="1304" alt="{alt}"{"" if eager else " loading=\"lazy\""}>'

VS = '<div class="vs"><div class="a">Fight 500 ostriches</div><span>or</span><div class="b">Fight one T. rex</div></div>'

page('index.html', 'Apprim | Mobile apps and games', 'Apprim Limited develops and publishes its own mobile apps and games for iPhone, iPad and Android.', f'''
<div class="wrap hero"><h1>Mobile apps and games, made in London.</h1>
<p class="lead">Apprim develops and publishes its own apps for iPhone, iPad and Android. Two are on the way.</p></div>
<section class="band qr"><div class="wrap split"><div>
<p class="tag">In development</p><h2>A QR and barcode app that keeps your codes handy</h2>
<p>Scan a code and check the link before you open it. Make your own codes one at a time, or hundreds from a spreadsheet file.</p>
<p><a href="/qr-app/">See the QR app</a></p></div>
<div class="shots pair">{shot('qr-card', 'A gold business card with a QR code, shown in the QR app', True)}{shot('qr-history', 'The history screen listing scanned and created codes', True)}</div></div></section>
<section class="band game"><div class="wrap split"><div>
<p class="tag">In development</p><h2>A party game of impossible choices</h2>
<p>Two options, one answer. Play on your own, or start a room and find out which friend always disagrees.</p>
<p><a href="/party-game/">See the party game</a></p></div>
<div class="shots">{VS}</div></div></section>
<section class="plain"><div class="wrap"><h2>Get in touch</h2>
<p>For help, privacy requests or business enquiries, email {MAIL}. You can read more about the company on the <a href="/about/">About page</a>.</p></div></section>''')

page('qr-app/index.html', 'QR and barcode app | Apprim', 'Scan QR codes and barcodes, check links before opening them, and create codes one at a time or in batches.', f'''
<div class="wrap doc"><h1>The QR and barcode app</h1>
<p class="lead">Scan codes, make your own, and keep the ones you use most one tap away. In development for iPhone, iPad and Android.</p>
<section class="row"><div><h2>Check a link before you open it</h2><p>The app shows the full web address and looks for common tricks used in fake links. Nothing opens until you tap.</p></div>{shot('qr-check', 'A scan result saying the web address looks safe, with an Open link button', True)}</section>
<section class="row"><div><h2>Show your own codes</h2><p>Keep your guest Wi-Fi, phone number, business card and payment link together. Show the code on your screen or share it as an image.</p></div>{shot('qr-card', 'A digital business card with a QR code')}</section>
<section class="row"><div><h2>Make a whole batch</h2><p>Choose a CSV or text file, pick a column and turn up to 500 rows into codes. Export them as a PDF, print them, or save an Excel file with a picture of each code.</p></div>{shot('qr-batch', 'The batch screen creating ten codes from a CSV file')}</section>
<section class="row"><div><h2>Find any code again</h2><p>Scanned and created codes are saved on your phone, with search and filters.</p></div>{shot('qr-history', 'The history screen with search and filters')}</section>
<h2>What you can create</h2>
<ul class="list"><li>QR codes for links, text, Wi-Fi, contacts, email, phone, SMS, locations and events</li><li>Other 2D codes, including Aztec, Data Matrix and PDF417</li><li>Barcodes, including EAN, UPC, Code 128, Code 39 and ITF-14</li></ul>
<h2>Price and availability</h2><p>The app isn’t in the stores yet. We plan to make it free to download, with an optional paid upgrade for features such as larger batches.</p>
<p><a href="/qr-app/privacy/">Read the app’s privacy policy</a></p></div>''')

page('party-game/index.html', 'Party game | Apprim', 'A would you rather party game to play alone or with friends, in development for iPhone, iPad and Android.', f'''
<div class="wrap doc"><h1>The party game</h1>
<p class="lead">A “would you rather” game, from silly to seriously difficult. In development for iPhone, iPad and Android.</p>
<section class="row"><div><h2>Two options, no way out</h2><p>Each question gives you two choices. Pick a side, then see how other players voted.</p></div>{VS}</section>
<section class="row"><div><h2>One new question every day</h2><p>The question of the day is waiting on the home screen, and there’s a widget for your phone too.</p></div>{shot('game-home', 'The game’s home screen with the question of the day')}</section>
<section class="row"><div><h2>Play in a room with friends</h2><p>One person starts a room and everyone joins on their own phone. At the end, the report shows who answered fastest and who disagreed with everybody.</p></div>{shot('game-report', 'The end-of-game report naming the quickest player and the odd one out')}</section>
<h2>Your own questions</h2><p>You can write questions for your group. Players can report a player or a question from inside the game.</p>
<h2>Availability</h2><p>The game isn’t in the stores yet. We’ll publish its privacy policy here before release.</p></div>''')

page('about/index.html', 'About | Apprim', 'Company details for Apprim Limited, a mobile app and game developer registered in England and Wales.', f'''
<div class="wrap doc"><h1>About Apprim</h1>
<p>Apprim Limited is a software company based in London. We design, develop and publish our own mobile apps and games.</p>
<p>We’re a new company, registered in December 2026, and are preparing our first two releases: a <a href="/qr-app/">QR and barcode app</a> and a <a href="/party-game/">party game</a>.</p>
<h2>How we work</h2>
<ul class="list"><li>We ask for access to things like your camera only when a feature needs it.</li><li>We explain what each app does with your data in plain English.</li><li>We say clearly what’s free and what’s paid.</li></ul>
<h2>Company details</h2><dl>
<dt>Company name</dt><dd>Apprim Limited</dd><dt>Company number</dt><dd>17648348</dd><dt>Registered in</dt><dd>England and Wales</dd>
<dt>Registered office</dt><dd>9 Edge Hill, London, England, SW19 4LR</dd><dt>Email</dt><dd>{MAIL}</dd></dl>
<p style="margin-top:1rem"><a href="https://find-and-update.company-information.service.gov.uk/company/17648348">See our Companies House record</a></p></div>''')

page('support/index.html', 'Support | Apprim', 'Get help with an Apprim app or contact Apprim Limited.', f'''
<div class="wrap doc"><h1>Support</h1>
<p class="lead">Email {MAIL} and we’ll help.</p>
<h2>What to include</h2><ul class="list"><li>which app you’re using</li><li>your phone model, and its iOS or Android version</li><li>what you did and what happened instead</li><li>a screenshot, if it helps, with any private details covered</li></ul>
<p>Please don’t send passwords or card details. We’ll never ask for them.</p>
<h2>Purchases and refunds</h2><p>Once our apps are released, Apple and Google will handle payments, subscriptions and refunds.</p>
<ul class="list"><li><a href="https://support.apple.com/118223">Request a refund from Apple</a></li><li><a href="https://support.google.com/googleplay/answer/2479637">Request a refund from Google Play</a></li></ul>
<h2>Privacy requests</h2><p>To ask about your personal data, email the same address. See our <a href="/privacy.html">website privacy policy</a> and the <a href="/qr-app/privacy/">QR app privacy policy</a>.</p></div>''')

page('qr-app/privacy/index.html', 'QR app privacy policy | Apprim', 'How the Apprim QR and barcode app handles your data.', f'''
<div class="wrap doc"><h1>QR app privacy policy</h1><p>Last updated 31 December 2026</p>
<p>This policy covers the QR and barcode app by Apprim Limited, which is in development. We’ll update it if anything changes before release.</p>
<h2>In short</h2><ul class="list"><li>You don’t need an account.</li><li>Your codes and history are stored on your phone. We don’t receive them.</li><li>The app has no adverts and no usage analytics.</li></ul>
<h2>What stays on your phone</h2><p>Codes you scan or create, your saved codes and your settings are stored on your phone. Your phone’s own backup service may include them. You can delete your history in the app, and removing the app deletes its data from the phone.</p>
<h2>Permissions</h2><ul class="list"><li><strong>Camera:</strong> to scan codes.</li><li><strong>Photos:</strong> to read codes from pictures, add a picture to a code or card, and save codes as images.</li><li><strong>Contacts:</strong> to turn a contact into a code and build your team list.</li><li><strong>Location:</strong> only to read the name of the Wi-Fi network you’re using. We don’t store or receive your location.</li></ul><p>You can refuse any of these and still use the rest of the app.</p>
<h2>When data leaves your phone</h2><ul class="list"><li><strong>Purchases:</strong> Apple or Google takes the payment. RevenueCat, our purchase provider, receives a random user ID, purchase details and basic device information so the app can unlock what you bought. We don’t see your card details.</li><li><strong>Online link checks:</strong> off unless you add your own keys. If you turn them on, the web address you scanned is sent to Google Safe Browsing and VirusTotal.</li><li><strong>Google Sheets:</strong> if you connect your own sheet, the app sends your scans to it.</li><li><strong>Opening, sharing or exporting:</strong> the website or app you choose receives what you send it.</li><li><strong>Problem reports:</strong> these open in your email app, so you can see what you’re sending us.</li></ul>
<h2>Why we’re allowed to use it</h2><p>We use purchase data to provide what you bought, and support emails because we have a legitimate interest in answering you. We keep support emails only as long as needed for your request or to meet legal duties. RevenueCat and our email providers may process data outside the UK, using legally recognised safeguards.</p>
<h2>Children</h2><p>The app isn’t aimed at children, and we don’t knowingly collect their personal data.</p>
<h2>Your rights</h2><p>You can ask for a copy of your personal data, or ask us to correct it, delete it or stop using it. Email {MAIL}. You can also complain to the <a href="https://ico.org.uk/make-a-complaint/">Information Commissioner’s Office</a>.</p></div>''')

page('privacy.html', 'Website privacy policy | Apprim', 'How Apprim Limited handles personal data on apprim.net.', f'''
<div class="wrap doc"><h1>Website privacy policy</h1><p>Last updated 31 December 2026</p>
<p>This policy covers the website apprim.net. Each app has its own policy, including the <a href="/qr-app/privacy/">QR app</a>.</p>
<h2>Who we are</h2><p>Apprim Limited is responsible for personal data handled through this website. Our company details are at the bottom of this page.</p>
<h2>What this website collects</h2><p>We don’t use cookies, analytics or advertising on this website, and it has no forms or accounts.</p>
<p>The website is hosted on GitHub Pages. GitHub may record visitors’ IP addresses for security. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>.</p>
<h2>If you email us</h2><p>We receive your email address and whatever you write, and use them to reply and to deal with your request. Our legal basis is our legitimate interest in answering the people who contact us. Our email providers process messages on our behalf. We keep messages only as long as we need them for your request or to meet legal duties.</p>
<h2>Your rights</h2><p>You can ask for a copy of your personal data, or ask us to correct it, delete it or stop using it. Email {MAIL}. You can also complain to the <a href="https://ico.org.uk/make-a-complaint/">Information Commissioner’s Office</a>.</p></div>''')

page('terms/index.html', 'Website terms | Apprim', 'Terms for using the apprim.net website.', f'''
<div class="wrap doc"><h1>Website terms</h1><p>Last updated 31 December 2026</p>
<p>These terms cover the website apprim.net, run by Apprim Limited. Apps you download are covered by the terms shown in the app or its store listing.</p>
<h2>Using this website</h2><p>You’re welcome to read, link to and share these pages. Please don’t copy our text, images or logo for commercial use without asking us.</p>
<h2>Information about our apps</h2><p>Our first apps are still in development, so features, prices and release dates may change.</p>
<h2>Links to other websites</h2><p>We link to other websites where they’re useful, but we don’t control what they publish.</p>
<h2>Our responsibility to you</h2><p>We try to keep this website accurate and available, but can’t promise it always will be. Nothing in these terms limits rights or liability that can’t be limited by law.</p>
<h2>Law</h2><p>The law of England and Wales applies. If you’re a consumer, you keep any protections given by the law where you live.</p>
<h2>Contact</h2><p>Email {MAIL}.</p></div>''')

page('404.html', 'Page not found | Apprim', 'This page does not exist.', '<div class="wrap doc"><h1>Page not found</h1><p>This page doesn’t exist or has moved. <a href="/">Go to the Apprim home page</a>.</p></div>')
