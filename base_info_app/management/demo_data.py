"""Demo content for the live demo, used by the seed_demo_data command."""

# username: (first name, last name, type, location, description, hours)
USERS = {
    "kevin": (
        "Kevin", "Kovacs", "business", "Zürich",
        "Webentwickler für Angular-Frontends und Django-Backends.",
        "Mo-Fr 8-17",
    ),
    "andrey": ("Andrey", "Petrov", "customer", "", "", ""),
    "sara_design": (
        "Sara", "Meier", "business", "Bern",
        "UI/UX-Designerin mit Fokus auf klare, barrierearme Oberflächen.",
        "Mo-Do 9-16",
    ),
    "lukas_dev": (
        "Lukas", "Brunner", "business", "St. Gallen",
        "Backend und Server: Python, PostgreSQL, Docker und Linux.",
        "Mo-Fr 7-15",
    ),
    "nina_k": ("Nina", "Keller", "customer", "", "", ""),
    "marco_r": ("Marco", "Rossi", "customer", "", "", ""),
}

# (owner, title, description, [basic, standard, premium])
# Each detail: (title, revisions, delivery days, price, features)
OFFERS = [
    ("kevin", "Website mit Angular",
     "Moderne, responsive Website mit Angular, sauber strukturiert.",
     [("Landingpage", 1, 5, 450, ["Eine Seite", "Responsive Design"]),
      ("Firmenwebsite", 2, 10, 1200,
       ["Bis 5 Seiten", "Kontaktformular", "SEO-Grundlagen"]),
      ("Webapp", 3, 21, 3200,
       ["Login und Benutzerkonten", "Anbindung an eine API",
        "Hosting-Setup"])]),
    ("kevin", "REST-API mit Django",
     "Backend mit Django REST Framework, inklusive Tests und Doku.",
     [("Einfache API", 1, 5, 600, ["Bis 3 Endpunkte", "Token-Login"]),
      ("Standard-API", 2, 10, 1500,
       ["Bis 10 Endpunkte", "Berechtigungen", "Tests"]),
      ("API mit Docker", 3, 20, 2900,
       ["Docker-Setup", "PostgreSQL", "CI mit GitHub Actions"])]),
    ("sara_design", "Logo und Corporate Design",
     "Logo, Farben und Schriften, die zu deiner Marke passen.",
     [("Logo", 2, 4, 350, ["2 Entwürfe", "Dateien als SVG und PNG"]),
      ("Logo und Farben", 3, 7, 750,
       ["3 Entwürfe", "Farbpalette", "Schriftwahl"]),
      ("Komplettes Design", 5, 14, 1800,
       ["Styleguide", "Visitenkarte", "Social-Media-Vorlagen"])]),
    ("lukas_dev", "Server einrichten und absichern",
     "Linux-Server mit Docker, HTTPS, Firewall und automatischen Updates.",
     [("Basis-Setup", 1, 2, 300, ["Ubuntu-Server", "SSH mit Schlüssel"]),
      ("Docker-Server", 2, 4, 700,
       ["Docker", "Reverse Proxy mit HTTPS", "Firewall"]),
      ("Betrieb", 3, 7, 1400,
       ["Backups", "Monitoring", "Fail2ban und Updates"])]),
]

# (customer, business, index in OFFERS, offer type, status)
ORDERS = [
    ("andrey", "kevin", 0, "standard", "completed"),
    ("nina_k", "sara_design", 2, "standard", "completed"),
    ("marco_r", "lukas_dev", 3, "premium", "in_progress"),
    ("andrey", "sara_design", 2, "basic", "in_progress"),
]

# (reviewer, business, rating, text)
REVIEWS = [
    ("andrey", "kevin", 5,
     "Schnelle Umsetzung und gute Erklärungen zu jedem Schritt."),
    ("nina_k", "kevin", 4,
     "Saubere Arbeit, die Website läuft stabil. Gerne wieder."),
    ("marco_r", "sara_design", 5,
     "Das Logo trifft genau den Stil, den wir wollten."),
    ("nina_k", "sara_design", 5, "Sehr kreativ und offen für Feedback."),
    ("andrey", "lukas_dev", 4,
     "Server läuft sicher, die Dokumentation war hilfreich."),
]
