"""Central configuration and test data constants."""

import os

URL = "https://www.guvi.in"
LOGIN_URL = "https://www.guvi.in/sign-in/"
REGISTER_URL = "https://www.guvi.in/register/"

EXPECTED_TITLE = "HCL GUVI | Learn Coding in Your Native Language Online"

VALID_EMAIL = os.getenv("GUVI_EMAIL", "gokulsrini231295@gmail.com")
VALID_PASSWORD = os.getenv("GUVI_PASSWORD", "")

INVALID_EMAIL = "wrong@gmail.com"
INVALID_PASSWORD = "12345"

DEFAULT_BROWSER = "chrome"
HEADLESS = False
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 20
PAGE_LOAD_TIMEOUT = 60
