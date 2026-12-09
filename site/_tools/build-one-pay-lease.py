#!/usr/bin/env python3
"""9 Dec 2026 (Kirsten): the One Pay Lease campaign landing page (CLP) for lead input -> site/one-pay-lease.html.
Lamborghini is strict on lease wording (distressed-marketing clauses). Every offer line on the page is one of the
approved strings, word for word:
  - the client's banner text:   "One Pay Lease Options for All Models, 12-24 Month Options Available"
  - Lamborghini Miami's approved email (dealer.lamborghini.us/view/66bed875): "12-24 Months Single Pay",
    "Inquire about One Pay Leases", and the LFS disclaimer.
No rates, payments, savings, urgency or other terms. The form is the model page's sales inquiry (model_v3.js),
NOT connected: AAN routes it to general sales like the site's other forms.
Shell (head, header, menu, footer, scripts) is taken from model-temerario-spyder.html, so the page stays in step.
Images: the email's teal Temerario — phone DSC_8916-Edit.jpg, desktop slide 03d.jpg (sources/02-temerario/)."""
import re
from pathlib import Path
from PIL import Image
SITE = Path(__file__).resolve().parent.parent
SRCS = SITE.parent / '___OCT changes' / 'sources' / '02-temerario'
IMG = SITE / 'assets' / 'img'

# 9 Dec 2026 (Alex): one car on both screens, in full quality — the teal Temerario of Lamborghini Miami's approved
# lease email (its email copy was a soft 960 px reduction). Phone: the original frame DSC_8916-Edit.jpg (5435x6794);
# desktop: Alex's landscape frame of the same car and place, slide 03d.jpg (1920x1080).
def out(src, name, widths):
    im = Image.open(src).convert('RGB')
    for w in widths:
        w = min(w, im.width)
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(IMG / f'{name}-{w}.jpg', quality=82, optimize=True, progressive=True)
        r.save(IMG / f'{name}-{w}.webp', quality=80, method=6)
out(SRCS / 'DSC_8916-Edit.jpg', 'lease-hero-p', (786, 1572))
out(SRCS / 'slide 03d.jpg', 'lease-hero', (1280, 1920))

BANNER = 'One Pay Lease Options for All Models, 12-24 Month Options Available'
TERM = '12-24 Months Single Pay'
DISCLAIMER = 'Financing and lease program are available on approved credit through Lamborghini Financial Services to qualified customers. Not all applications will qualify'
# Revuelto SV (1,963 units, allocated) and Temerario Spyder (just launched) are left out: nothing says One Pay Lease covers them (Alex, 9 Dec)
MODELS = ['Revuelto', 'Temerario', 'Urus SE', 'Urus SE Performante', 'Other']

base = (SITE / 'model-temerario-spyder.html').read_text(encoding='utf-8')
# the campaign page carries no promo bar: it would link to itself (add-promo-bar.py puts it on the source page)
base = re.sub(r'\n<!-- =+ PROMO BAR.*?</a>\n', '', base, flags=re.S)
base = re.sub(r' *<link rel="stylesheet" href="assets/css/promo_bar\.css[^>]*>\n', '', base)
head, rest = base.split('<main id="main">', 1)
foot = rest.split('</main>', 1)[1]
head = head.replace('<title>Lamborghini Temerario Spyder | Lamborghini Miami, North Miami Beach, FL</title>',
                    '<title>One Pay Lease | Lamborghini Miami, North Miami Beach, FL</title>')
head = head.replace('content="The Lamborghini Temerario Spyder at Lamborghini Miami, 14780 Biscayne Boulevard, North Miami Beach: inquire with our sales team or configure yours."',
                    f'content="{BANNER}. Inquire with the Lamborghini Miami sales team, 14780 Biscayne Boulevard, North Miami Beach."')
assert '<title>One Pay Lease' in head and BANNER in head

# offer cards: one real photograph per model (process-lease-cards.py), the name, the approved term, Inquire.
# A card is the first step of the lead, not a model page: it lands on the form with the model picked.
RANGE = [('revuelto', 'Revuelto', 'Green Revuelto cornering on a mountain road'),
         ('temerario', 'Temerario', 'Yellow Temerario on a race track at night'),
         ('urus-se', 'Urus SE', 'Orange Urus SE raising dust on a gravel road'),
         ('urus-se-performante', 'Urus SE Performante', 'Lime Urus SE Performante seen from above at night')]
models_row = '\n'.join(
    f'            <li><a class="lcard" href="#inquire" data-lease-model="{name}">'
    f'<span class="lcard__media"><picture><source type="image/webp" srcset="assets/img/lease-card-{slug}-800.webp 800w, assets/img/lease-card-{slug}-1280.webp 1280w" sizes="(min-width: 768px) 46vw, 92vw">'
    f'<img src="assets/img/lease-card-{slug}-800.jpg" srcset="assets/img/lease-card-{slug}-800.jpg 800w, assets/img/lease-card-{slug}-1280.jpg 1280w" sizes="(min-width: 768px) 46vw, 92vw" width="800" height="450" loading="lazy" decoding="async" alt="{alt}"></picture></span>'
    f'<span class="lcard__body"><span class="lcard__text"><span class="lcard__name">{name}</span><span class="lcard__term">{TERM}</span></span>'
    f'<span class="lcard__cta">Inquire</span></span></a></li>' for slug, name, alt in RANGE)
opts = '                                    <option value="" selected>Select a model</option>\n' + '\n'.join(f'                                    <option>{m}</option>' for m in MODELS)
main = f'''<main id="main">

<!-- ============================ ONE PAY LEASE (CLP) ============================
     9 Dec 2026 (Kirsten). One offer, one form, the disclaimer. Built by _tools/build-one-pay-lease.py;
     every offer line is approved wording (see the script) — do not add terms, rates or adjectives. -->
<section class="mbig mbig--lease" aria-labelledby="lease-title">
    <div class="mbig__media">
                <picture>
                    <source media="(max-width: 767.98px) and (orientation: portrait)" type="image/webp" srcset="assets/img/lease-hero-p-786.webp 786w, assets/img/lease-hero-p-1572.webp 1572w" sizes="100vw">
                    <source media="(max-width: 767.98px) and (orientation: portrait)" srcset="assets/img/lease-hero-p-786.jpg 786w, assets/img/lease-hero-p-1572.jpg 1572w" sizes="100vw">
                    <source type="image/webp" srcset="assets/img/lease-hero-1280.webp 1280w, assets/img/lease-hero-1920.webp 1920w" sizes="100vw">
                    <img class="mbig__img" src="assets/img/lease-hero-1920.jpg" srcset="assets/img/lease-hero-1280.jpg 1280w, assets/img/lease-hero-1920.jpg 1920w" sizes="100vw" fetchpriority="high" decoding="async" alt="A teal Lamborghini Temerario in profile on Biscayne Bay, the Miami skyline and a palm tree behind it.">
                </picture>
    </div>
    <div class="container mbig__inner">
        <p class="t-eyelet mbig__eyelet">Lease with Lamborghini</p>
        <h1 class="mbig__name" id="lease-title">One Pay Lease</h1>
        <p class="mbig__claim">{TERM}</p>
        <p class="mbig__lead">{BANNER}</p>
        <div class="mbig__actions">
            <a class="btn btn--accent" href="#inquire"><span>Inquire</span><svg class="icon btn__icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
            <a class="btn btn--secondary" href="tel:+18332905147"><span>(833) 290-5147</span></a>
        </div>
        <p class="mbig__disclaimer">{DISCLAIMER}</p>
    </div>
</section>

<!-- All models: offer cards (photo, name, the approved term, Inquire -> the form with the model picked).
     No prices, rates or availability beyond the approved wording. -->
<section class="lmodels band band--light" aria-labelledby="lmodels-title">
    <div class="container">
        <header class="section-head">
            <div>
                <p class="t-eyelet section-head__eyelet">One Pay Lease</p>
                <h2 class="t-banner" id="lmodels-title">All models</h2>
            </div>
        </header>
        <ul class="lmodels__grid">
{models_row}
        </ul>
    </div>
</section>

<section class="request band band--dark" id="inquire" aria-labelledby="inquire-title">
    <div class="container">
        <header class="section-head">
            <div>
                <p class="t-eyelet section-head__eyelet">Sales</p>
                <h2 class="t-banner" id="inquire-title"><span class="svc-line">Inquire about</span> <span class="svc-line">One Pay Leases</span></h2>
                <p class="t-lead section-head__lead">Our sales team in Miami will contact you. Or call <a class="spec__link" href="tel:+18332905147">(833) 290-5147</a>.</p>
            </div>
        </header>

        <div class="request__grid">
            <div class="request__form-wrap">
                <form class="form" id="inquire-form" action="#" method="post" novalidate data-inquire-form data-endpoint="">
                    <input type="hidden" name="campaign" value="One Pay Lease">
                    <div class="form__summary" data-no-rise role="alert" tabindex="-1" hidden data-form-summary></div>
                    <div class="form__row">
                        <div class="field">
                            <label class="field__label" for="enq-first">First name <span class="field__req">(required)</span></label>
                            <input class="field__input" id="enq-first" name="first" type="text" autocomplete="given-name" required aria-describedby="enq-first-err">
                            <p class="field__error" data-no-rise id="enq-first-err" hidden></p>
                        </div>
                        <div class="field">
                            <label class="field__label" for="enq-last">Last name <span class="field__req">(required)</span></label>
                            <input class="field__input" id="enq-last" name="last" type="text" autocomplete="family-name" required aria-describedby="enq-last-err">
                            <p class="field__error" data-no-rise id="enq-last-err" hidden></p>
                        </div>
                    </div>
                    <div class="form__row">
                        <div class="field">
                            <label class="field__label" for="enq-email">Email <span class="field__req">(required)</span></label>
                            <input class="field__input" id="enq-email" name="email" type="email" autocomplete="email" required aria-describedby="enq-email-err">
                            <p class="field__error" data-no-rise id="enq-email-err" hidden></p>
                        </div>
                        <div class="field">
                            <label class="field__label" for="enq-phone">Phone <span class="field__req">(required)</span></label>
                            <input class="field__input" id="enq-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="enq-phone-err">
                            <p class="field__error" data-no-rise id="enq-phone-err" hidden></p>
                        </div>
                    </div>
                    <fieldset class="field segmented">
                        <legend class="field__label">Preferred contact <span class="field__req">(required)</span></legend>
                        <div class="segmented__opts">
                            <label class="segmented__opt"><input type="radio" name="prefer" value="call" checked><span>Call</span></label>
                            <label class="segmented__opt"><input type="radio" name="prefer" value="text"><span>Text</span></label>
                            <label class="segmented__opt"><input type="radio" name="prefer" value="email"><span>Email</span></label>
                        </div>
                    </fieldset>
                    <div class="form__row">
                        <div class="field">
                            <label class="field__label" for="enq-zip">ZIP code <span class="field__req">(required)</span></label>
                            <input class="field__input" id="enq-zip" name="zip" type="text" autocomplete="postal-code" inputmode="numeric" maxlength="10" required aria-describedby="enq-zip-err">
                            <p class="field__error" data-no-rise id="enq-zip-err" hidden></p>
                        </div>
                        <div class="field">
                            <label class="field__label" for="enq-model">Model</label>
                            <select class="field__input field__select" id="enq-model" name="model">
{opts}
                            </select>
                        </div>
                    </div>
                    <div class="field">
                        <label class="field__label" for="enq-message">Message</label>
                        <textarea class="field__input field__textarea" id="enq-message" name="message" rows="4"></textarea>
                    </div>
                    <div class="field field--consent">
                        <label class="check check--consent">
                            <input class="check__input" type="checkbox" name="consent" value="yes" id="enq-consent" required aria-describedby="enq-consent-err">
                            <span class="check__box" aria-hidden="true"></span>
                            <span class="check__label">Please note that by completing this form, you agree to being contacted via text, phone and email. <span class="field__req">(required)</span></span>
                        </label>
                        <p class="field__error" data-no-rise id="enq-consent-err" hidden></p>
                    </div>
                    <div class="form__foot">
                        <button class="btn btn--accent form__submit" type="submit" data-form-submit>
                            <span data-submit-label>Send inquiry</span>
                            <svg class="icon btn__icon" aria-hidden="true"><use href="#i-arrow"/></svg>
                        </button>
                        <p class="form__status" data-no-rise role="status" aria-live="polite" data-form-status></p>
                    </div>
                    <p class="form__disclaimer">{DISCLAIMER}</p>
                </form>
                <div class="form-done" tabindex="-1" hidden data-form-done data-no-rise>
                    <p class="t-eyelet section-head__eyelet">Inquiry sent</p>
                    <p class="t-title form-done__title">Thank you<span data-done-name></span>.</p>
                    <p class="t-lead form-done__text">Our sales team will contact you about One Pay Leases. For anything urgent, call <a class="spec__link" href="tel:+18332905147">(833) 290-5147</a>.</p>
                    <button class="btn btn--tertiary form-done__again" type="button" data-form-again><span>Send another inquiry</span></button>
                </div>
            </div>
'''
# the aside (dealer address, hours, directions) is the model page's own, unchanged
aside = rest.split('<aside class="request__aside"', 1)[1].split('</main>', 1)[0]
aside = '            <aside class="request__aside"' + aside
import re
aside = aside.replace('''                <dl class="spec spec--hours">
                    <div class="spec__row"><dt class="spec__label">Sales</dt><dd class="spec__value"><a href="tel:+18332905147">(833) 290-5147</a></dd></div>
                </dl>''', '''                <dl class="spec spec--hours">
                    <div class="spec__row"><dt class="spec__label">Sales</dt><dd class="spec__value"><a href="tel:+18332905147">(833) 290-5147</a></dd></div>
                    <div class="spec__row"><dt class="spec__label">Email</dt><dd class="spec__value"><a href="mailto:sales@prestigeimports.com?subject=One%20Pay%20Lease%20Inquiry">sales@prestigeimports.com</a></dd></div>
                    <div class="spec__row"><dt class="spec__label">Hours</dt><dd class="spec__value">Mon–Fri 9:00 am – 7:00 pm<span class="spec__sub">Sat 10:00 am – 6:00 pm · Sun closed</span></dd></div>
                </dl>
                <a class="btn btn--tertiary request__directions" href="https://maps.google.com/maps?q=Lamborghini+Miami,+14780+Biscayne+Boulevard+North,+North+Miami+Beach,+FL+33181" rel="noopener">
                    <span>Get directions</span>
                    <svg class="icon btn__icon" aria-hidden="true"><use href="#i-external"/></svg>
                </a>''')
assert 'sales@prestigeimports.com' in aside
aside = re.sub(r'\s*<a class="btn btn--tertiary request__directions" href="https://configurator[^"]*".*?</a>', '', aside, flags=re.S)   # no configurator on a lease page
head = head.replace('href="model-temerario-spyder.html" aria-current="page"', 'href="model-temerario-spyder.html"')
page = head + main + aside + '</main>' + foot
page = page.replace('</head>', '    <style>/* CLP only (build-one-pay-lease.py) */\n'
    '    .mbig__disclaimer, .form__disclaimer { max-width: 40rem; margin-top: var(--sp-24); font-size: var(--fs-14); line-height: var(--lh-22); color: var(--grey-3); }\n'
    '    .mbig--lease .mbig__lead { order: 0; }               /* the offer line stays under the term on phones too */\n'
    '    .mbig--lease .mbig__disclaimer { order: 11; }\n'
    '    @media not ((max-width: 767.98px) and (orientation: portrait)) {\n'
    '        .mbig--lease .mbig__img { object-position: 100% 50%; }   /* the car stands at the right edge of slide 03d */\n'
    '        .mbig--lease .mbig__lead, .mbig--lease .mbig__disclaimer { max-width: 26rem; }   /* the copy stays clear of the nose */\n'
    '        /* the copy column keeps its scrim (top + left, as the model pages); the floor-up layer goes, it sank the car */\n'
    '        .mbig--lease::after { background:\n'
    '            linear-gradient(180deg, rgb(0 0 0 / 0.55) 0%, rgb(0 0 0 / 0.275) 11%, rgb(0 0 0 / 0) 22%),\n'
    '            linear-gradient(90deg, rgb(0 0 0 / 0.86) 0%, rgb(0 0 0 / 0.76) 34%, rgb(0 0 0 / 0.52) 49%, rgb(0 0 0 / 0.12) 61%, rgb(0 0 0 / 0) 70%); }\n'
    '    }\n'
    '    .lmodels__grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--sp-40); margin: 0; padding: 0; list-style: none; }\n'
    '    @media (min-width: 768px) { .lmodels__grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--sp-56) var(--grid-gap); } }\n'
    '    .lcard { display: grid; gap: var(--sp-24); color: var(--grey-10); }\n'
    '    .lcard__media { display: block; aspect-ratio: 16 / 9; overflow: hidden; background: var(--grey-2); }\n'
    '    .lcard__media img { width: 100%; height: 100%; object-fit: cover; transition: transform var(--dur-slow) var(--ease-out); }\n'
    '    .lcard:hover .lcard__media img, .lcard:focus-visible .lcard__media img { transform: scale(1.03); }\n'
    '    .lcard__body { display: flex; align-items: flex-end; justify-content: space-between; gap: var(--sp-16); }\n'
    '    .lcard__text { display: grid; gap: var(--sp-4); }\n'
    '    .lcard__name { font-size: var(--fs-24); line-height: var(--lh-32); font-weight: var(--wght-bold); font-variation-settings: "wdth" var(--wdth-cnd), "wght" var(--wght-bold); text-transform: uppercase; letter-spacing: var(--track-upper); }\n'
    '    .lcard__term { font-size: var(--fs-16); line-height: var(--lh-24); color: var(--grey-7); }\n'
    '    .lcard__cta { flex: none; min-height: 44px; display: inline-flex; align-items: center; padding: 0 var(--sp-24); border: 1px solid var(--grey-10); font-size: var(--fs-14); line-height: var(--lh-22); font-weight: var(--wght-bold); font-variation-settings: "wdth" var(--wdth-cnd), "wght" var(--wght-bold); text-transform: uppercase; letter-spacing: var(--track-upper); transition: background-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }\n'
    '    .lcard:hover .lcard__cta, .lcard:focus-visible .lcard__cta { background: var(--grey-10); color: var(--grey-0); }\n'
    '    @media (prefers-reduced-motion: reduce) { .lcard__media img { transition: none; } .lcard:hover .lcard__media img { transform: none; } }\n'
    '    .spec__value a[href^="mailto"] { text-transform: none; letter-spacing: 0; }   /* an address is read as typed, never in caps */\n'
    '    </style>\n</head>', 1)
# on this page the model is the first field: a click in the models row lands with it in view
_m = re.search(r'\n\s*<div class="field">\s*<label class="field__label" for="enq-model">.*?</select>\s*</div>', page, flags=re.S)
assert _m, 'model field not found'
page = page.replace(_m.group(0), '', 1)
_first = page.index('<div class="form__row">', page.index('id="inquire-form"'))
page = page[:_first] + _m.group(0).strip() + '\n                    ' + page[_first:]
# a model in the row is the first step of the lead: it lands on the form with that model picked
page = page.replace('</body>', '<script>document.addEventListener("click", function (e) {\n'
    '    var a = e.target.closest("[data-lease-model]"); if (!a) return;\n'
    '    var s = document.getElementById("enq-model"); if (s) { s.value = a.getAttribute("data-lease-model"); s.dispatchEvent(new Event("change", { bubbles: true })); }\n'
    '});</script>\n</body>', 1)
(SITE / 'one-pay-lease.html').write_text(page, encoding='utf-8')
print('wrote one-pay-lease.html', page.count(DISCLAIMER), 'disclaimers')
