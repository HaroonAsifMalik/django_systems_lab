[asdsad]()# 🧩 Django Project Initial Setup

---

## **Phase 1: Initial Setup**

✅ *Goal: Prepare environment, project structure, and configuration.*

* 🔹  Basic Setup

* [ ] Create and activate virtual environment
* [ ] Install Django
* [ ] Run:
```markdown
  [Django config Start project command ](./commands.md#Basic)
```

asd

---

### 🔹 Settings Structure

* [ ] Inside `config/`, create `settings/` folder

* Add `base.py`, `local.py`, `prod.py`

* [ ] Update `manage.py` & `wsgi.py` to use desired settings file

```
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.local')
```

---

### 🔹 Environment Files

* [ ] Create `config/envs/` folder
  * Add `common.env`, `local-config.env`, `prod-config.env`
* [ ] Create `.env.example` for reference

---

### 🔹 Requirements

* [ ] Create `requirements/` folder

  * Add `base.txt`, `local.txt`, `prod.txt`
* [ ] Install dependencies:

  ```bash
  pip install -r requirements/local.txt
  ```

---

### 🔹 Development Tools

* [ ] Add `setup.cfg` or `pyproject.toml` for `black`, `isort`, `flake8`
* [ ] Add `django-debug-toolbar` to local settings
* [ ] Configure basic logging in `base.py`

---
