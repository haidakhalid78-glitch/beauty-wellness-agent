# Aura Beauty Magazine — Static editorial site

This repository contains a French-language beauty and wellness magazine landing page and a small Python script that copies the reviewed template into `index.html`.

## Build

```bash
python agent_beauty.py
```

No external packages, SMTP credentials, or API keys are required.

## Content scope

The site contains general educational content about skincare routines and travel essentials. It avoids guaranteed outcomes and directs readers to product labels and qualified health professionals for personal concerns.

## Publishing

The GitHub Actions workflow is manual-only. It runs the static template copier and commits the generated page if changed. It does not deploy the site to a hosting provider.

Before public launch, confirm the editorial content, add a privacy/contact page, and choose a host whose terms permit the intended use.

## Monetization

Possible routes after audience validation:
- Ad placements, subject to publisher approval and platform policies.
- Clearly disclosed affiliate links after approval by an affiliate program.
- Sponsored articles with clear labeling.
- A paid downloadable skincare/travel planner.

No ad account, affiliate account, payment link, or sale is configured in this repository. Do not add product links or claim sponsorship until the relationship exists.
