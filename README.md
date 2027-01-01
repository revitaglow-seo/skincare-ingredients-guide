# Skincare Ingredients Guide

Sourced notes on 16 skincare ingredients, as reusable data and as five readable guides. Written in Pakistan, useful anywhere.

**Use the searchable version:** https://revitaglow-seo.github.io/skincare-ingredients-guide/

## The data

[`data/ingredients.json`](data/ingredients.json) has one record per ingredient:

| Field | Meaning |
|---|---|
| `name`, `also` | Common name, and other names seen on labels |
| `type` | Purpose, such as Hydration or Exfoliant |
| `when` | Morning or night |
| `sun` | `true` if the source warns about sun sensitivity |
| `what`, `care` | What it does, and cautions |
| `source`, `url` | Where the information comes from |

Covered so far: niacinamide, retinol, vitamin C, hyaluronic acid, salicylic acid, glycolic acid, lactic acid, azelaic acid, alpha arbutin, kojic acid, ceramides, glycerin, centella asiatica, snail mucin, dimethicone and zinc oxide.

## Guides

- [How to layer serums, actives and sunscreen](guides/layering-routine.md)
- [How to read a skincare label](guides/read-a-label.md)
- [Sunscreen in Pakistan: SPF, PA and UV index](guides/sunscreen-pakistan.md)
- [Shampoo and hair product ingredients](guides/hair-product-ingredients.md)
- [Korean skincare terms in plain English](guides/korean-skincare-glossary.md)

## Suggest an ingredient

Open an issue with the ingredient name and one reliable source: a dermatology body, a hospital site or a published study. Brand pages are not enough.

To rebuild the website after an edit: `pip install markdown && python build.py`. It writes to `docs/`.

## Who maintains this

[RevitaGlow.pk](https://revitaglow.pk/), an online skincare store based in Lahore. We sell products that contain many of these ingredients. Entries are based on the linked sources, not on brand claims.

General information only. For a skin condition, or in pregnancy, ask a doctor.
