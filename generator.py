# utils/generator.py

```python id="h4gax9"
# ---------------------------------------------------
# NLP DOCUMENT GENERATION FUNCTIONS
# ---------------------------------------------------

def generate_leave_letter(name, reason, days):

    return f"""
LEAVE APPLICATION

Dear Sir/Madam,

I am writing to request leave for {days} day(s)
due to {reason}.

Kindly grant me leave for the mentioned period.

Thank You.

Yours Faithfully,
{name}
"""


def generate_resume(name, skills, education):

    return f"""
RESUME

NAME:
{name}

EDUCATION:
{education}

SKILLS:
{skills}

CAREER OBJECTIVE:
To obtain a challenging position where I can apply
my skills and grow professionally.
"""


def generate_report(title, content):

    return f"""
REPORT

TITLE:
{title}

INTRODUCTION:
{content}

CONCLUSION:
This report was automatically generated using the
AI Document Generator System.
"""
```

# UPDATE app.py IMPORTS

Add this in app.py:

```python id="8n6d4v"
from utils.generator import (
    generate_leave_letter,
    generate_resume,
    generate_report
)
```
