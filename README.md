# falah-data

Prayer timetables, duas and guides for Falah.

The app checks `index.json` once a week, or when Check now is tapped in Settings. It downloads only what changed, checks it, and then replaces the old file.

| File | What it holds |
|---|---|
| `acju.json` | Prayer times for the 13 zones of Sri Lanka, for every day of the year |
| `qatar.json` | Prayer times for Qatar, by date |
| `duas.json` | Which duas the app shows, with their group, title, source and count |
| `guides.json` | Umrah, janazah, wudu and prayer steps |
| `index.json` | The version of each file |

## Changing something

1. Change the file on a new branch.
2. Run `python3 index.py "Qatar timetable 2028 added"`. The text is what the app shows after the update.
3. Merge into `main`.

Times are minutes after midnight.

## Sources

- Sri Lanka: All Ceylon Jamiyyathul Ulama (ACJU)
- Qatar: Ministry of Awqaf and Islamic Affairs
- Dua texts are not kept here. The app reads them from Sakina (asksakina.com).
