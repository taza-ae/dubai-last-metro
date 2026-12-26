# When does the last direct Dubai Metro train leave?

Enumerate every ordered pair of stations on the same train in the Red and Green Line schedules. Compare the final scheduled departure with cutoffs before station closing on four service days.

### Main table · 6,080 rows

Field | Type | Definition
---|---|---
| `day` | string | Service day in Dubai |
| `origin` | string | Boarding station |
| `destination` | string | Later station on the same train |
| `trains` | integer | Direct scheduled trains per service day |
| `first` | string | First scheduled departure in GTFS local time |
| `last` | string | Last scheduled departure in GTFS local time |
| `final_arrival` | string | Arrival of the final direct departure in GTFS local time |
| `median_ride_min` | number | Median time aboard in minutes |
| `median_gap_min` | number | Median interval between direct departures in minutes |
| `longest_gap_min` | number | Longest interval between direct departures in minutes |
| `after_2300` | integer | Direct departures at or after 23:00 |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
