<div align="center">

# 🏭 DuikEnterprises — Industrial, IT & Logistics Consulting

**Company website for a consulting and logistics firm in Nicosia, with a working contact form backed by a Django API: enquiries are validated, sorted by division, e-mailed to the team and managed from an admin panel.**

![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?logo=typescript&logoColor=white)
![Tailwind](https://img.shields.io/badge/Tailwind-CSS-06B6D4?logo=tailwindcss&logoColor=white)
![Django](https://img.shields.io/badge/Django-REST-092E20?logo=django&logoColor=white)
![Netlify](https://img.shields.io/badge/deploy-Netlify-00C7B7?logo=netlify&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-blue)

<img src="docs/home.jpg" alt="Home page" width="820">

</div>

---

## Pages

| Page | Content |
|---|---|
| **Home** | Hero, the three core divisions (industrial consulting, IT consulting, logistics & warehousing), why choose us |
| **About** | Story, values, expert teams |
| **Services** | Detail of every consulting service |
| **Logistics** | Warehousing, cross-docking, assembly and distribution |
| **Contact** | Enquiry form, contact details and direct department contacts |

## Contact form → API

<p align="center"><img src="docs/contact.jpg" alt="Contact form" width="720"></p>

`POST /api/contacts/` (Django REST Framework):

- **Validates** name, e-mail and message, and returns one readable sentence the form shows as is (`{"detail": "Email: Enter a valid email address."}`).
- **Sorts** each enquiry into a division (industrial / IT / logistics / general) from the chosen department.
- **Notifies** the team by e-mail (printed to the console in development, SMTP in production) — the enquiry is saved even if e-mail fails.
- **Protects** against spam with a hidden honeypot field and a per-visitor rate limit (5 per hour by default).
- **Admin panel** (`/admin/`): search, filter by status and division, mark as answered or spam, internal notes.

## Project structure

```
bridge-logic/   React + TypeScript + Vite + Tailwind + shadcn/ui (hash routing, Netlify-ready)
backend/        Django + Django REST Framework
  contacts/     ContactMessage model, serializer, view, admin, tests
  duik/         settings (all secrets from environment variables)
```

## Getting started

```bash
# 1. API — http://127.0.0.1:8000
cd backend
python -m venv .venv && .venv/Scripts/activate      # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser                    # to open /admin/
python manage.py runserver

# 2. Website — http://localhost:8080
cd bridge-logic
npm install
npm run dev
```

Set `VITE_API_URL` when the API is hosted elsewhere. Production settings (secret key, hosts, CORS, SMTP) are listed
in [`backend/.env.example`](backend/.env.example).

## Tests

```bash
cd backend && python manage.py test     # 4 tests: saving & sorting, validation messages, honeypot, rate limit
```

## Author

**Christian Malonga** — [@christian1-malonga](https://github.com/christian1-malonga) · [MIT License](LICENSE)
