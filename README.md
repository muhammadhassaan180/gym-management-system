# Iron Pulse Gym — Flask Lab 07

A basic Gym Management System built for AICT (SE-112L) Lab 07 using
**Flask**, **Jinja2 templates**, **HTML** and **CSS**.

## Pages

| Route | Page | Content |
| --- | --- | --- |
| `/` | Home | Welcome message, gym highlights, statistics and call-to-action |
| `/about` | About Us | Mission, team members and facilities |
| `/membership` | Membership | Plans (Basic / Standard / Premium) and included services |

## Project structure

```
AICT_Lab07_Gym_Project/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   └── membership.html
└── static/
    ├── style.css
    └── favicon.svg
```

## How to run

```bash
cd AICT_Lab07_Gym_Project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open <http://127.0.0.1:5000> in a browser.

## Lab concepts demonstrated

- Flask application object and `@app.route()` route management
- `render_template()` with dynamic data (plans, highlights, team, facilities)
- Jinja2 variables `{{ ... }}`, loops `{% for %}` and conditionals `{% if %}`
- Template inheritance using `{% extends %}` and `{% block %}`
- `url_for()` for routes and static files
- `templates/` and `static/` folder structure
- Responsive layout with CSS
