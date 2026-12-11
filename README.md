# Wall of Bookshops

[![Wall of Bookshops: a world map of the bookshops in the guide](assets/og.png)](https://servantsofknowledge.github.io/wall-of-bookshops/)

**The world’s independent bookshops on one wall and one map: second-hand and antiquarian shops, book streets and markets, specialist shops and book cafés. Free, works offline.**

A sister of [Wall of Libraries](https://servantsofknowledge.github.io/wall-of-libraries/), [Wall of Archives](https://servantsofknowledge.github.io/wall-of-archives/), [Wall of Museums](https://servantsofknowledge.github.io/wall-of-museums/) and [Wall of Galleries](https://servantsofknowledge.github.io/wall-of-galleries/), all gathered on the [Grand Wall of GLAM](https://servantsofknowledge.github.io/grand-wall-of-glam/). A free project of [Servants of Knowledge](https://servantsofknowledge.in/). One static site, no account, no ads, works offline after the first visit.

## Three layers

- **The wall** (`data/bookshops.json`, built by `tools/bookshops.py`): a hand-picked list, each with what makes it special and how to visit or take part.
- **Wikidata** (`data/world-bookshops.json`, built by `tools/world.py bookshops`): every item on Wikidata of this kind with a location, refreshed weekly.
- **OpenStreetMap** (`data/osm-bookshops.json`, built by `tools/osm.py bookshops`): places mapped on OpenStreetMap that Wikidata lacks, scouted weekly.

All data work runs in GitHub Actions (`.github/workflows/`): the weekly world refresh (Wikidata, OpenStreetMap, cities and states, photos, logos), a daily news feed and a weekly photo copy. Nothing needs to be run by hand.

## Add one

Add a row to `A` (or an event to `DAYS`) in `tools/bookshops.py`, run `python3 tools/bookshops.py`, and open a pull request. Places added on Wikidata or OpenStreetMap reach the map at the next weekly refresh.

## Licence

Code: MIT. Data: see [LICENSE-DATA.md](LICENSE-DATA.md).
