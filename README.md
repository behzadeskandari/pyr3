
# MySite Pyramid Project

This is a simple Pyramid web application using the modular approach with Jinja2 templating.

---

## Project Structure

```
pyr3/
├── env/               # Python virtual environment
├── mysite/            # Python package containing the Pyramid app
│   ├── __init__.py
│   ├── templates/
│   │   └── home.jinja2
│   └── ...
├── development.ini    # Pyramid configuration file
└── setup.py           # Python package setup file
```

---

## Prerequisites

- Python 3.x installed
- Virtualenv or virtual environment support

---

## Setup Instructions

### 1. Create and activate virtual environment

```bash
python -m virtualenv env
# On Windows
env\Scripts\activate

# On macOS/Linux
source env/bin/activate
```

### 2. Install dependencies

```bash
pip install -e .
pip install pyramid pyramid_jinja2 waitress
```

### 3. Project Configuration

- **development.ini** — Pyramid configuration file. Typical content:

```ini
[app:main]
use = egg:mysite
reload_templates = true
debug_authorization = false
debug_notfound = false
debug_routematch = false
debug_templates = true
default_locale_name = en

[server:main]
use = egg:waitress#main
listen = 0.0.0.0:6543
```

- **setup.py** — Python package setup:

```python
from setuptools import setup, find_packages

setup(
    name='mysite',
    version='0.1',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'pyramid',
        'pyramid_jinja2',
        'waitress',
    ],
    entry_points={
        'paste.app_factory': [
            'main = mysite:main',
        ],
    },
)
```

### 4. Create your `mysite/__init__.py` with the Pyramid app factory

Example:

```python
from pyramid.config import Configurator

def main(global_config, **settings):
    config = Configurator(settings=settings)
    config.include('pyramid_jinja2')
    config.add_jinja2_renderer('.jinja2')

    config.add_route('home_page', '/')
    config.add_view(
        lambda request: {'site_name': 'MySite'},
        route_name='home_page',
        renderer='templates/home.jinja2',
    )

    return config.make_wsgi_app()
```

### 5. Add your Jinja2 template file `mysite/templates/home.jinja2`

Example:

```jinja2
<html>
  <body>
    <h1>Welcome to {{ site_name }}</h1>
  </body>
</html>
```

### 6. Run your Pyramid application

```bash
pserve development.ini --reload
```

Your site should be running on [http://localhost:6543](http://localhost:6543)

---

## Notes

- Templates are loaded relative to the `mysite` package folder.
- Use `pserve` with `--reload` to auto-reload changes during development.
- You can add more routes and views inside `mysite/__init__.py` or split into modules.

---

## Troubleshooting

- If you see template not found errors, ensure your templates are inside the `mysite/templates` folder.
- Activate your virtual environment before running any commands.
- If `pserve` is not found, install Pyramid via pip inside your environment.

---

Happy coding! 🚀
