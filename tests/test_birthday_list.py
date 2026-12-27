import datetime as dt
from unittest.mock import patch

import pytest
from PyQt6.QtCore import QSettings

from qbirthday.birthday_list import BirthdayList


@pytest.mark.parametrize(
    ("year", "leap_day_offset"),
    [(2023, 0), (2024, -1), (2100, 0)],
)
def test_february_29_birthdays(tmp_path, year, leap_day_offset):
    settings = QSettings(str(tmp_path / "test.ini"), QSettings.Format.IniFormat)
    settings.setValue("firstday", -2)
    settings.setValue("lastday", 1)
    birthdays = BirthdayList(None, settings)
    feb28 = (dt.date(1990, 2, 28), "Alex")
    feb29 = (dt.date(1992, 2, 29), "Sam")
    mar1 = (dt.date(1990, 3, 1), "Kim")
    for birthdate, name in (feb28, feb29, mar1):
        birthdays.add(name, birthdate)

    with patch("qbirthday.birthday_list.dt", wraps=dt) as clock:
        clock.date.today.return_value = dt.date(year, 3, 1)
        days = {i: birthdays.check_day(i) for i in range(-2, 2)}

    assert days[leap_day_offset - 1] == [feb28]
    assert feb29 in days[leap_day_offset]
    assert mar1 in days[0]
    assert sum(map(len, days.values())) == 3
