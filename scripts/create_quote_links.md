# Add quote CTAs for a new Night Windows piece

There is no payment-link step. After the piece page exists:

1. Ensure `products.json` has the piece (`slug`, `title`, `asset`, categories).
2. Run `python3 scripts/migrate_quote_forms.py` (rewrites every piece quote form and `/order/`).
3. Or hand-edit the `<!-- order:start -->` … `<!-- order:end -->` block using the FormSubmit hash in `docs/QUOTE_REQUEST.md`.
4. Link cards to `./order/?piece=<slug>` with the label **Request a quote**.

Do not add `buy.stripe.com` URLs or Stripe SDK / env vars.
