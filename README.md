<p align="center"><a href="https://taza.ae/research/studies/dubai-last-metro/?utm_source=github&utm_medium=referral&utm_campaign=dubai-last-metro&utm_content=cover"><img src="cover.jpg" alt="At 23:30 on the Monday–Thursday schedule, only 532 of Dubai Metro’s 1,520 direct station pairs still had a departure left. That is 35% of the pairs in the RTA timetable dated 20 November 2026." width="100%"></a></p>

# When does the last direct Dubai Metro train leave?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669645.svg)](https://doi.org/10.5281/zenodo.25669645) &nbsp; **RTA timetable snapshot · 20 November 2026** · [Read the study on Taza](https://taza.ae/research/studies/dubai-last-metro/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza-ae-dubai-data-desk.static.hf.space/dubai-last-metro/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-last-metro) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

At 23:30 on a Monday, you could still catch a direct Dubai Metro train from Business Bay to Airport Terminal 3 in the timetable we studied. The last direct train to EXPO 2020 had gone nine minutes earlier. The one to Life Pharmacy had gone five minutes earlier.

**Half an hour before midnight, just 532 of Dubai Metro’s 1,520 direct station pairs still had a train left.** That is 35%. A traveller looking only at the station closing time would miss a detail that changes the answer even on the same platform. Where are you going?

> **Timetable snapshot dated 20 November 2026.** All times here come from Dubai’s Roads and Transport Authority regular schedule for that edition. Check [RTA’s current timetable](https://rta.ae/wps/portal/rta/ae/public-transport/timetable?lang=en) and station notices before travel. Allow time for station entry and reaching the platform. Special dates, disruptions and changes since the snapshot can affect service.

[First and last trains for every direct pair](data.csv) · [Compare times before closing](coverage.csv) · [Airport branches](branches.csv) · [How we counted](METHOD.md)

## What disappears in the last hour?

Take every journey you can normally make without changing trains. Count Business Bay to Union separately from Union to Business Bay. At 22:30 on the Monday–Thursday timetable every one of those journeys is still available. An hour later nearly two thirds have lost their last departure. By 23:45 just **168** remain.

![Of 1,520 direct station pairs, 100% have a train left at 22:30 on Monday through Thursday. The share falls to 74.5% at 23:00, 35% at 23:30 and 11.1% at 23:45.](chart.svg)

That decline is easy to miss if you count stations. At 23:30, **48 of the 53 stations** still have a scheduled departure to somewhere. Only **12** still offer every destination that can be reached directly earlier in the day.

| Dubai time, Monday–Thursday | Direct pairs still served | Share | Origins with any train left | Origins with all destinations left |
|---|---:|---:|---:|---:|
| 22:30 | 1,520 | 100% | 53 | 53 |
| 22:45 | 1,490 | 98.0% | 52 | 52 |
| 23:00 | 1,132 | 74.5% | 50 | 38 |
| 23:15 | 829 | 54.5% | 50 | 26 |
| 23:30 | 532 | 35.0% | 48 | 12 |
| 23:40 | 274 | 18.0% | 40 | 3 |
| 23:45 | 168 | 11.1% | 35 | 0 |
| 23:55 | 37 | 2.4% | 16 | 0 |

Between 23:00 and 23:15 the number of stations with at least one train left holds at 50. Over those same fifteen minutes, **303 direct journeys** lose their last departure. A green light next to the station name would tell a passenger very little about whether they could still get home.

A pair counts once whether the trains on it are empty or full. These percentages cannot tell us the share of passengers affected. A traveller who misses the last direct train may still have a route with a change. We count only trips completed on the same train.

## The two directions at Terminal 3

For passengers at Dubai International, the last train passing through the station and the last train heading into town are more than an hour apart in this snapshot.

On the Monday–Thursday schedule, the last train from Airport Terminal 3 to EXPO 2020 leaves at **22:52**. A train to Life Pharmacy follows at **22:56**. Both run through BurJuman, Business Bay and DMCC. A passenger going to Al Furjan needs the EXPO branch. The later train cannot take them there directly.

The final train to centrepoint in the opposite direction appears at **00:02** the following day. It serves Emirates and centrepoint. It offers no ride back towards central Dubai. RTA’s [regular timetable for the Red Line](https://www.rta.ae/links/rail/rta-metro-tram-timings.pdf#page=3) lists the airport departure minutes by branch.

| From Terminal 3 | Monday–Thursday | Friday | Saturday | Sunday |
|---|---:|---:|---:|---:|
| Last direct to EXPO 2020 | 22:52 | 23:56 | 22:52 | 22:55 |
| Last direct to Life Pharmacy | 22:56 | 23:52 | 22:56 | 22:51 |
| Last direct to Business Bay | 22:56 | 23:56 | 22:56 | 22:55 |

The order flips on Friday and Sunday. A passenger who remembers that the last train follows the Life Pharmacy branch on a Monday would pick the wrong branch on those days.

**What about a journey to the airport?** The last direct departure from EXPO 2020 is at 22:44 on Monday–Thursday. At Union, a train to the same airport station leaves at 23:51. That is a difference of 67 minutes across departure stations.

![The last direct departure to Terminal 3 on Monday through Thursday is at 22:44 from EXPO 2020, 23:09 from DMCC, 23:32 from Business Bay and 23:51 from Union.](airport.svg)

| Origin for Terminal 3 | Last departure, Mon–Thu | Scheduled arrival | Last departure, Friday |
|---|---:|---:|---:|
| EXPO 2020 | 22:44 | 23:58 | 23:48 |
| Life Pharmacy | 22:52 | 00:02 next day | 23:48 |
| DMCC | 23:09 | 00:02 next day | 00:09 next day |
| Mall of the Emirates | 23:21 | 00:02 next day | 00:21 next day |
| Business Bay | 23:32 | 00:02 next day | 00:32 next day |
| Burj Khalifa/Dubai Mall | 23:35 | 00:02 next day | 00:35 next day |
| BurJuman | 23:48 | 00:02 next day | 00:48 next day |
| Union | 23:51 | 00:02 next day | 00:51 next day |

The repeated arrival time is a useful clue. Several of these departures are stops along the same final train. Missing it upstream gives little scope for catching a later direct service. Arrival means arrival at the Metro platform. A flight departure requires its own allowance for the journey through the airport.

## Why 357 trains can mean 134 choices

During a full Monday–Thursday service day, **357 trains** pass from Terminal 3 towards Business Bay. Of those, 88 finish at Al Fardan Exchange, 135 at Life Pharmacy and 134 at EXPO 2020. The station one needs determines how much of that service is useful.

![There are 357 trains from Terminal 3 to Business Bay, 269 to DMCC and 134 to EXPO 2020 on a Monday–Thursday service day.](branches.svg)

The 88 shorter runs are easy to overlook when thinking of the Red Line as a choice of two branches. They disappear from the Saturday pattern. From Terminal 3 to Business Bay the total falls from 357 to 269. For someone going to DMCC it **stays at 269**. For someone going to EXPO it stays at 134.

| Final destination of train from Terminal 3 towards Business Bay | Mon–Thu | Friday | Saturday | Sunday |
|---|---:|---:|---:|---:|
| Al Fardan Exchange | 88 | 88 | 0 | 0 |
| Life Pharmacy | 135 | 142 | 135 | 112 |
| EXPO 2020 | 134 | 142 | 134 | 112 |
| **Total** | **357** | **372** | **269** | **224** |

Between 17:00 and 19:00 on Monday–Thursday, 27 of 57 departures in that direction terminate at Al Fardan Exchange. Another 15 go to each branch. Someone scanning the departure board for EXPO 2020 can use just over a quarter of the trains in that two-hour period.

## Does Friday’s extra hour change the picture?

Compare at the same time on the clock and Friday looks different. At 23:30 on Friday every direct pair in the file still has a scheduled train. Compare half an hour before the published station closing time and the difference nearly disappears.

| Service day | Published close | Half an hour before | Pairs left | Share |
|---|---:|---:|---:|---:|
| Monday–Thursday | Midnight | 23:30 | 532 | 35.0% |
| Friday | 01:00 next day | 00:30 next day | 518 | 34.1% |
| Saturday | Midnight | 23:30 | 516 | 33.9% |
| Sunday | Midnight | 23:30 | 484 | 31.8% |

The Friday pattern carries on into Saturday morning. In the explorer choose **Friday and hour 24** for a trip shortly after that midnight. Hour 25 denotes 01:00 the following day. A few trains in the source still pass through stations at or beyond the posted closing time. These rows describe train movements. They cannot establish that the gates will admit a new passenger then.

## Does the result depend on the way stations are counted?

Interchanges have more direct destinations than most stations and therefore carry extra weight in the 1,520 pairs. We repeated the test by calculating the share still served at each origin and giving every origin equal weight. At 23:30 on Monday–Thursday, the answer rises from **35.0% to 39.0%**. At 23:45 it changes from 11.1% to 11.9%. Both counts put the largest loss of choice well before midnight.

## Method

We used [RTA’s Dubai Data GTFS](https://data.dubai/en/l/464468) dated 20 November 2026. There are 3,937 scheduled train records across the four regular service patterns. We grouped platforms into 53 stations and followed every train in stop order. Each boarding station and each later destination on the same train form a directional pair. We counted a pair as available when its last departure was at or after the stated time. The [method and dictionary](METHOD.md) explain second-level timing and how to check the source.

The table shows the minute in which a train is scheduled. It provides no buffer for walking, security, payment or platform access. Use the [RTA journey information](https://rta.ae/wps/portal/rta/ae/public-transport/timetable?lang=en) for a current trip.

## بالعربية

<p dir="rtl" lang="ar">وفق جدول هيئة الطرق والمواصلات في دبي المؤرخ في ٢٠ نوفمبر ٢٠٢٦، بقي عند الساعة ١١ والنصف ليلاً من الاثنين إلى الخميس قطار مباشر واحد على الأقل بين ٥٣٢ زوجاً من المحطات من أصل ١٥٢٠، أي ٣٥٪. وحُسب كل اتجاه على حدة. وفي ذلك الوقت كانت هناك قطارات تغادر ٤٨ محطة، لكن ١٢ محطة فقط ظلّت تتيح الوصول إلى جميع وجهاتها المباشرة.</p>

<p dir="rtl" lang="ar">في الجدول نفسه يغادر آخر قطار مباشر من محطة المطار مبنى رقم ٣ إلى إكسبو ٢٠٢٠ الساعة ١٠:٥٢ مساءً، وإلى محطة صيدلية لايف الساعة ١٠:٥٦ مساءً. هذه قراءة لجدول سابق، وقد تختلف مواعيد القطارات عن ساعات فتح المحطات. يُرجى مراجعة الجدول الحالي للهيئة وإعلانات المحطات قبل السفر.</p>

## What is in this release

Which direct trains were still scheduled at your departure time? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-last-metro/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-last-metro/dubai-last-metro.zip) includes an offline copy in `explore.html`.

**Main table · 6,080 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [branches.csv](branches.csv) · 10 rows
- [coverage.csv](coverage.csv) · 40 rows
- [days.csv](days.csv) · 4 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Airport](airport.svg) · [Branches](branches.svg) · [Chart](chart.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="When does the last direct Dubai Metro train leave?" src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-last-metro/embed.html" width="100%" height="720" loading="lazy" style="border:0"></iframe>
```

> Taza (https://taza.ae/), “When does the last direct Dubai Metro train leave?” v1.0.0. Data from Roads and Transport Authority, Dubai · GTFS dated 20 November 2026. https://doi.org/10.5281/zenodo.25669645

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [Which UK airports sent flights to Dubai on time?](https://github.com/taza-ae/uk-to-dubai-flight-delays)
- [How much of Dubai’s peak toll did free trips offset?](https://github.com/taza-ae/dubai-salik-peak-and-free)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
