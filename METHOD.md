# Reading the Dubai Metro timetable

**Snapshot dated 20 November 2026.** For a journey use [RTA’s current timetable and special notices](https://rta.ae/wps/portal/rta/ae/public-transport/timetable?lang=en). The file alone cannot establish when a particular gate allows entry.

## Source and audit

Dubai’s Roads and Transport Authority publishes [the GTFS feed on Dubai Data](https://data.dubai/en/l/464468) under the Dubai Open Data Licence. The source archive is `Full_GTFS_20-Nov-2026.zip`, SHA-256 `1ef659367ac74a0ff2426d6bb3f7843b93a99c2965d0688a910efb1c7bac276d`. The portal may now serve a different edition. The [regular rail timetable PDF](https://www.rta.ae/links/rail/rta-metro-tram-timings.pdf#page=3) independently shows the departure minutes from Airport Terminal 3 used in the article. It can also change.

From the repository root run `python3 build.py --check` with Python 3.9 or later. This uses the bundled extract and needs no network. With a copy of the exact archive, add `--gtfs /path/to/Full_GTFS_20-Nov-2026.zip` to verify the source digest and the extract. Omit `--check` to regenerate the derived files.

The extractor keeps route type 1 from routes.txt and joins trips.txt, stop_times.txt and stops.txt on published identifiers. It orders events by stop sequence, strips platform suffixes and standardises spacing, EXPO and the two Union labels. A station can have multiple platforms. A transfer is never inferred. All retained boarding and alighting codes are zero. Calendar flags define T5 Monday through Thursday, T6 Friday, T2 Saturday and T3 Sunday. This comparison uses the standard service patterns only.

[inputs/metro.csv](inputs/metro.csv) stores one service pattern trip per row. The line is the route short name. Stops separated by vertical bars align with space-separated departures and arrivals in seconds from the service day’s midnight. These are scheduled times, including any values beyond 24 hours. There are 3,937 train records and 100,014 stop events across four service patterns. Summing the patterns once each does not give a week.

## Measures

[The main table](data.csv) and [JSON](records.json) hold one row per `day`, `origin` and `destination`. For each train take every pair of stop positions i and j where j follows i. Pool all trains for each ordered pair, including both lines if applicable, and sort by departure. A train serving several stations contributes to several pairs. Station pairs and train counts answer different questions.

- `trains` counts eligible direct trains. `first` and `last` are their departure extremes. `final_arrival` belongs to the last departure. Times are Dubai local HH:MM:SS, with 24 and 25 indicating the next calendar day. The article and interface show the minute containing the time. The interface uses +1 after midnight.
- `median_ride_min` uses arrival at destination minus departure at origin. `median_gap_min` and `longest_gap_min` use consecutive direct departures within the service day. We exclude the overnight gap. These fields show minutes to two decimal places. `after_2300` includes departures at 23:00:00.
- [days.csv](days.csv) counts direct pairs, trains and pairs whose first or last train meets each stated condition. The two columns referencing closing use at least the stated lead. Posted station closing is 01:00 on the night following Friday and midnight on the other service days.
- [coverage.csv](coverage.csv) tests the final departure against ten thresholds relative to closing, including a departure exactly on the threshold. `coverage_pct` weights pairs equally. `equal_origin_pct` averages the share still served at each origin with equal weight for all 53. `origins_with_service` counts origins retaining at least one destination and `origins_full` those retaining every direct destination.
- [branches.csv](branches.csv) groups trains from Terminal 3 serving Business Bay by their ultimate destination. Morning and evening counts include the start and exclude the end of the two-hour window.
- [interactive.json](interactive.json) stores ordered station names, arrays of station indices for route patterns and trains. Each train has a day, pattern index, departure seconds and arrival seconds. An empty arrival vector means arrivals equal departures. The explorer uses the start of the minute selected, with no allowance for access time.

A direct pair is a timetable possibility. The data contain no riders, measured waits, access gates, walking times or connection guarantees.
