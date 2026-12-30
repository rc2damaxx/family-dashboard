# Family Dashboard

A small home dashboard page (weather, packages, calendar, fact of the day), meant to be added to a phone or iPad home screen.

This repo only holds the page itself. All data comes from a private Google Apps Script, and the page needs a private key in its link (after `#`) to load anything. Without it, the page shows nothing.

`daily.json` holds the facts, words (English and Spanish) and quotes. Each list shows one entry a day in order, counted from its start date, so nothing repeats. Only add new entries to the end of a list, then run `python3 tools/check_daily.py`.
