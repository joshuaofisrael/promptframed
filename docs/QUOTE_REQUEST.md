# Quote requests on GitHub Pages

**No on-site payments.** Moonlit Windows takes quote requests through FormSubmit.
The owner replies by email with a quoted price and handles payment manually by invoice.

## Form

- Action: `https://formsubmit.co/4497ee41a1200e746e967998473d21da`
- `_subject`: `Moonlit Windows quote request`
- `_template`: `table`
- `_honey`: honeypot field
- `_captcha`: default (do not set `_captcha=false`)
- `_next`: `https://moonlitwindows.com/thank-you/`
- Fields: `name`, `email` (required), `what_they_want` (pre-filled from a piece when linked), `details`, required checkbox `quote_ack`

Pages: `/order/` (canonical live path), `/quote/` (alias), every `pieces/*.html` buy/order block, thank-you at `/thank-you/`.

## Guide prices (not checkout)

Visible guide only: **from $35** poster · **from $69** framed (12×18) · **from $149** mural (4×6 ft). Always “quoted on request” — never a buy-now fixed-price promise.

## Regenerating piece forms

```bash
python3 scripts/migrate_quote_forms.py
```

`scripts/apply_quote_links.py --check` verifies every piece page has a FormSubmit quote block and no `buy.stripe.com` links.

## Historical note

Stripe Payment Links were removed 1 Jan 2027. Older docs and SEO logs may still mention checkout for history; the public site does not.
