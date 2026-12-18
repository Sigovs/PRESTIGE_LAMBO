# One Pay Lease: assets for the live site

Mockup (reference for everything below):
- Home page: https://sigovs.github.io/PRESTIGE_LAMBO/site/index_v5.html (slide 01)
- Campaign page: https://sigovs.github.io/PRESTIGE_LAMBO/site/one-pay-lease.html

Wording is Lamborghini-approved. Use it verbatim: no rates, prices, terms or deadlines.

---

## 01 Home slider, slide 01 (first slide)

The same image as the campaign page hero. It is the FIRST slide of the home slider (Kirsten, 18 Dec).

| Use | File |
|---|---|
| Desktop and tablet landscape | `lease-hero-1920.jpg` / `.webp` (1920×1080), `lease-hero-1280.*` |
| Phone portrait | `lease-hero-p-1572.jpg` / `.webp` (1572×1965, 4:5), `lease-hero-p-786.*` |

- Desktop: the car is on the right, the copy sits on the left over the skyline. Focal point: center.
- Phone: use the portrait file, not a crop of the landscape one.
- Alt: `A teal Lamborghini Temerario in profile on Biscayne Bay, the Miami skyline and a palm tree behind it.`

Copy:
- Eyebrow: `Lamborghini Financial Services`
- Title: `One Pay Lease`
- Subline: `12-24 Months Single Pay`
- Primary button: `Get your lease quote` → the One Pay Lease page
- Secondary button: `Call sales` → `tel:+18332905147`

See `preview-desktop-1440.png` and `preview-phone-390.png`.

## 02 One Pay Lease page

- Hero: the same `lease-hero-*` files as slide 01.
- Model cards (`cards/`): Revuelto, Temerario, Urus SE, Urus SE Performante. Each is 800 and 1280 px wide, in jpg and webp.

Copy, top to bottom:
- Eyebrow: `Lease with Lamborghini`
- Title: `One Pay Lease`
- Subline: `12-24 Months Single Pay`
- Lead: `One Pay Lease Options for All Models, 12-24 Month Options Available`
- Buttons: `Inquire` → form, `(833) 290-5147` → `tel:+18332905147`
- Disclaimer: `Financing and lease program are available on approved credit through Lamborghini Financial Services to qualified customers. Not all applications will qualify`
- Cards section: `One Pay Lease` / `All models`
- Each card: model name, `12-24 Months Single Pay`, `Inquire`. `Inquire` opens the form with that model preselected.
- Form heading: `Inquire about One Pay Leases`
- Under the form heading: `Our sales team in Miami will contact you. Or call (833) 290-5147.`
- Form fields: Model (Revuelto, Temerario, Urus SE, Urus SE Performante, Other), First name, Last name, Email, Phone, Preferred contact (Call / Text / Email), ZIP code, Message, and the consent line `Please note that by completing this form, you agree to being contacted via text, phone and email.`
- Submit button: `Send inquiry`
- After sending: `Thank you. Our sales team will contact you about One Pay Leases. For anything urgent, call (833) 290-5147.`

On the live site:
- the form posts to your CRM;
- remove `noindex` from the page.

## 03 Top banner (every page except the campaign page)

- Text: `One Pay Lease Options for All Models, 12-24 Month Options Available`
- Link: `Learn more →`, shown on desktop only. The whole bar links to the One Pay Lease page.
- Background: `#FFC000` (brand yellow). Text: black, 16 px, line-height 24 px.
- Height: 48 px on desktop (one line), 64 px on phones (two lines).
- On hover and keyboard focus the text is underlined.
- The bar scrolls away with the page; the header stays visible under it.

`promo_bar.css` is the mockup's stylesheet, for reference.
