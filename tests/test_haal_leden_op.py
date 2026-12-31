import sys
import types

# haal_leden_op importeert Selenium-pakketten die alleen in CI nodig zijn.
for naam in ["undetected_chromedriver", "selenium", "selenium.webdriver",
             "selenium.webdriver.common", "selenium.webdriver.common.by",
             "selenium.webdriver.support", "selenium.webdriver.support.ui",
             "selenium.common", "selenium.common.exceptions"]:
    try:
        __import__(naam)
    except ImportError:
        from unittest.mock import MagicMock
        sys.modules[naam] = MagicMock()

from haal_leden_op import publiceerbare_leden


def test_alleen_namen_gesorteerd_dubbele_namen_blijven():
    leden = [
        {"naam": "B", "bondsnummer": "2"},
        {"naam": "A", "bondsnummer": "1", "sterkte_padel": "7"},
        {"naam": "A", "bondsnummer": "3"},
    ]
    assert publiceerbare_leden(leden) == [{"naam": "A"}, {"naam": "A"}, {"naam": "B"}]
