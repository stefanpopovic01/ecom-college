# College project: tech shop

## What this is

A copy of my real e-commerce project (Odsjaj, a skincare shop for a client), turned into a web shop for gadgets and tech for a college web application course. The professor knows it's based on my own existing project and agreed to an e-commerce theme.

The stack is the same as the original: Django + DRF backend, Next.js storefront, Vite + React staff panel ("panel"), Playwright browser tests.

## Why a copy

The original in `~/Files/ecom` is a real production project. It stays exactly as it is. All college work happens here, in its own repository, database and accounts:

- Git: `origin` is `ecom-college` on GitHub. `ecom` points at the original folder, fetch only (push is disabled). A shop fix can be brought over with `git fetch ecom` and `git cherry-pick <sha>`. Nothing goes the other way.
- Its own `SECRET_KEY`, database (`ecom_college`), Cloudinary account and Google OAuth client. Never use the client's.

## What we will do here

1. Rebrand: a new name, look and copy for a tech shop. Remove skincare content (seed data, ingredient pages, texts) and the demo company in `frontend/storefront/src/config/shop.ts`.
2. Fit the catalog to gadgets: variants such as color and storage, technical specs on products, maybe filtering by specs.
4. New seed data with gadget products, so the shop isn't empty for the demo.
5. Deploy it for the exam, then archive it (and drop the `ecom_college` database, delete the OAuth client and Cloudinary account).

## How I work

- One step at a time: explain the plan and the why first, wait for my OK, then change code.
- Small, reviewable changes; tell me which files changed. I commit myself; suggest a short commit message, with no Co-Authored-By line.
- Run the tests after each change. Plain, direct English; keep code simple and readable.

## Running it

```bash
cd backend && env/bin/python manage.py runserver        # API, :8000 (admin at /admin/)
cd frontend/storefront && npm run dev                   # shop, :3000
cd frontend/dashboard && npm run dev                    # panel, :5173
cd backend && env/bin/pytest                            # backend tests
```

Settings live in `backend/.env` and each frontend's `.env.local` (all git-ignored).
