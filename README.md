<div align="center">

# DuikEnterprises

**Corporate website for an industrial, IT and logistics consulting firm in Nicosia, with a production-grade enquiry pipeline built on Django REST Framework.**

[![React](https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-CSS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)](https://tailwindcss.com/)
[![Django](https://img.shields.io/badge/Django-REST%20Framework-092E20?style=flat-square&logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![Netlify](https://img.shields.io/badge/deploy-Netlify-00C7B7?style=flat-square&logo=netlify&logoColor=white)](https://www.netlify.com/)
[![Tests](https://img.shields.io/badge/tests-4%20passing-2EA44F?style=flat-square)](#testing)
[![License](https://img.shields.io/badge/license-MIT-0A66C2?style=flat-square)](LICENSE)

[Overview](#overview) · [Site map](#site-map) · [Enquiry pipeline](#enquiry-pipeline) · [Architecture](#architecture) · [Quick start](#quick-start) · [Testing](#testing)

<img src="docs/home.jpg" alt="DuikEnterprises home page" width="820">

</div>

---

## Overview

A consulting firm's website is its first sales channel, and the contact form is where that channel converts. This
project pairs a modern React marketing site with a Django API that validates, classifies, stores and routes every
enquiry, protects against spam and gives the team an administration panel to follow up.

## Site map

| Page | Content |
|---|---|
| Home | Hero, the three divisions (industrial consulting, IT consulting, logistics and warehousing), value proposition |
| About | Company story, values and expert teams |
| Services | Detail of each consulting service |
| Logistics | Warehousing, cross-docking, assembly and distribution |
| Contact | Enquiry form, contact details and direct department contacts |

## Enquiry pipeline

<p align="center"><img src="docs/contact.jpg" alt="Contact form" width="720"></p>

```mermaid
flowchart TB
    F[Contact form] -->|POST /api/contacts/| T{Rate limit<br/>5 per hour}
    T -- exceeded --> E1[429 with a readable message]
    T -- ok --> H{Honeypot<br/>field filled?}
    H -- yes --> X[Success returned,<br/>nothing stored]
    H -- no --> V{Validation}
    V -- invalid --> E2[400 with one readable sentence]
    V -- valid --> C[Classification by division<br/>industrial, IT, logistics, general]
    C --> S[(ContactMessage saved)]
    S --> N[E-mail notification to the team]
    S --> A[Admin panel<br/>status, division, internal notes]
```

| Stage | Behaviour |
|---|---|
| Rate limiting | Scoped throttle, 5 enquiries per visitor per hour by default |
| Spam protection | Hidden honeypot field: bots receive a success response but nothing is stored |
| Validation | Errors returned as a single sentence the form displays as is, for example `{"detail": "Email: Enter a valid email address."}` |
| Classification | Each enquiry is assigned a division from the selected department |
| Persistence first | The enquiry is saved even if the e-mail notification fails |
| Notification | Console back end in development, SMTP in production |
| Follow-up | Admin search, filters by status and division, answered and spam states, internal notes |

## Architecture

| Part | Stack |
|---|---|
| `bridge-logic/` | React 18, TypeScript, Vite, Tailwind CSS, shadcn/ui, hash routing for static hosting |
| `backend/contacts/` | `ContactMessage` model, serializer, view, admin and tests |
| `backend/duik/` | Settings, with every secret read from environment variables |
| Hosting | Static site on Netlify; API deployable to any Python host |

## Quick start

### API (http://127.0.0.1:8000)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # access to /admin/
python manage.py runserver
```

### Website (http://localhost:8080)

```bash
cd bridge-logic
npm install
npm run dev
```

Set `VITE_API_URL` when the API is hosted elsewhere. Production settings (secret key, allowed hosts, CORS origins,
SMTP) are documented in [`backend/.env.example`](backend/.env.example).

## Testing

```bash
cd backend
python manage.py test
```

| Test | Verified behaviour |
|---|---|
| Submission | Enquiries are saved and classified by division |
| Validation | Errors are returned as readable messages |
| Honeypot | Automated submissions are discarded |
| Rate limit | Excess submissions are throttled |

## Project structure

```
frontendindustrial/
├── bridge-logic/          React website
│   └── src/
│       ├── pages/         Home, About, Services, Logistics, Contact
│       └── components/    Layout and UI components
├── backend/
│   ├── contacts/          Enquiry model, API, admin, tests
│   └── duik/              Project settings
└── docs/                  Screenshots
```

## License

Released under the [MIT License](LICENSE).

## Author

**Christian Malonga** — AI Engineer · [GitHub](https://github.com/christian1-malonga)
