# The Great Coffee Rating App

A Flask + SQLite voting app. Each coffee has a "+" button — click it and the
vote count updates instantly (via a small JS fetch call) and is saved to a
real database, so the counts persist even after you restart the server.

## Files

```
coffee-rating-app/
├── app.py                # Flask backend + database logic
├── requirements.txt      # Python dependencies
├── templates/
│   └── index.html        # Page markup + voting JS
└── static/
    └── style.css          # Styling (matches the reference design)
```

`coffee.db` (the SQLite database) is created automatically the first time
you run the app — you don't need to create it yourself.

## Setup steps (Windows / PowerShell)

1. **Unzip / copy the project folder** somewhere convenient, e.g. `F:\Sahasra\coffee-rating-app`.

2. **Open PowerShell in that folder:**
   ```powershell
   cd F:\Sahasra\coffee-rating-app
   ```

3. **(Recommended) create a virtual environment:**
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks the activation script, run this once:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

4. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Run the app:**
   ```powershell
   python app.py
   ```

6. **Open your browser** to `http://127.0.0.1:5000/` — you'll see the coffee
   list. Click any blue `+` button and watch the vote count go up.

## How the voting logic works

- `coffees` table in SQLite has columns: `id`, `name`, `description`, `icon`, `votes`.
- The homepage (`GET /`) reads all rows and renders them into the template.
- Clicking `+` calls `fetch('/vote/<id>', { method: 'POST' })` from JavaScript
  — no page reload.
- The Flask route `/vote/<int:coffee_id>` runs:
  ```sql
  UPDATE coffees SET votes = votes + 1 WHERE id = ?
  ```
  then returns the new count as JSON, which the JS uses to update the number
  on screen immediately.
- Because the update happens in SQLite, the vote totals survive server
  restarts (they're only reset if you delete `coffee.db`).

## Customizing

- **Add/remove coffees:** edit the `seed_data` list in `app.py` inside
  `init_db()`. Delete `coffee.db` afterward so it reseeds (this will reset
  votes).
- **Change styling:** edit `static/style.css` — colors are set near the top
  of each rule (teal header `#26454c`, blue vote button `#2f8fd6`, cream
  cards `#fbf3e6`).
- **Icons:** each coffee has an `icon` field (`bean`, `cold`, `latte`, or
  anything else defaults to a cup emoji) — set in the seed data.

## Pushing to GitHub (matches your usual workflow)

```powershell
cd F:\Sahasra\coffee-rating-app
git init
git add .
git commit -m "Coffee rating app with Flask + SQLite voting"
git branch -M main
git remote add origin https://github.com/Sahasra-02/coffee-rating-app.git
git push -u origin main
```

If you hit a credential error pushing (old account cached), open **Windows
Credential Manager → Windows Credentials**, find the `git:https://github.com`
entry, remove it, then push again and sign in as `Sahasra-02` when prompted.
