"""Hand-picked list of independent bookshops for the Wall. Writes data/bookshops.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or street level. Event months are the usual month; `when` is only set where a dated
announcement was checked. Chains are left out on purpose: this wall is for independent shops, street markets and book towns.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

OPEN = E('Open to browsers', 'open')
READ = E('Readings and book launches', 'talk')
SUNDAY = E('Every Sunday', 'open')

A = [
 # South Asia
 ('blossom', 'Blossom Book House', 'secondhand', 'Bengaluru', 'India', SA, 12.9750, 77.6040, 2002, 'https://blossombookhouse.com',
  'Three floors of new and second-hand books on Church Street, stacked to the ceiling and priced to be carried home.', [OPEN]),
 ('bookworm-blr', 'Bookworm', 'secondhand', 'Bengaluru', 'India', SA, 12.9752, 77.6046, None, None,
  'A narrow Church Street shop of new and used books, run by Krishna Gowda, who knows where every title sits.', [OPEN]),
 ('select-blr', 'Select Bookshop', 'secondhand', 'Bengaluru', 'India', SA, 12.9718, 77.6075, 1945, None,
  'One of Bengaluru’s oldest bookshops, known for rare, out-of-print and antiquarian books.', [OPEN]),
 ('champaca', 'Champaca Bookstore, Library and Café', 'cafe', 'Bengaluru', 'India', SA, 12.9830, 77.5990, 2018, 'https://champaca.in',
  'A feminist bookshop with a lending library and a café in an old bungalow, with a strong shelf of Indian writing and children’s books.', [OPEN, READ]),
 ('ankita', 'Ankita Pustaka', 'language', 'Bengaluru', 'India', SA, 12.9450, 77.5730, None, None,
  'A Kannada publisher’s bookshop in Gandhi Bazaar, Basavanagudi, for Kannada fiction, poetry and essays.', [OPEN]),
 ('bahrisons', 'Bahrisons Booksellers', 'independent', 'Delhi', 'India', SA, 28.6003, 77.2270, 1953, 'https://www.booksbybahrisons.com',
  'A family bookshop in Khan Market, opened by a refugee from Partition, Balraj Bahri Malhotra.', [OPEN, READ]),
 ('faqirchand', 'Faqir Chand & Sons', 'independent', 'Delhi', 'India', SA, 28.6000, 77.2272, None, None,
  'A small, crowded family bookshop in Khan Market, where the books climb the walls.', [OPEN]),
 ('daryaganj', 'Daryaganj Sunday Book Market', 'street', 'Delhi', 'India', SA, 28.6400, 77.2410, None, None,
  'Delhi’s weekly second-hand book market, sold by the kilo and the armful; moved from the Daryaganj pavements to Mahila Haat in 2019.', [SUNDAY]),
 ('collegest', 'College Street (Boi Para)', 'street', 'Kolkata', 'India', SA, 22.5745, 88.3630, None, None,
  'A mile of book stalls around Presidency University and Calcutta University, the largest second-hand book market in India.', [OPEN, E('Kolkata International Book Fair nearby', 'fair', 1)]),
 ('dasgupta', 'Dasgupta & Co', 'independent', 'Kolkata', 'India', SA, 22.5750, 88.3633, 1886, None,
  'A College Street bookseller from the 19th century, for academic books in English and Bengali.', [OPEN]),
 ('abids', 'Abids Sunday Book Market', 'street', 'Hyderabad', 'India', SA, 17.3920, 78.4740, None, None,
  'Every Sunday the pavements of Abids fill with second-hand books, from engineering texts to old Telugu novels.', [SUNDAY]),
 ('kitabkhana', 'Kitab Khana', 'independent', 'Mumbai', 'India', SA, 18.9330, 72.8325, None, 'https://kitabkhana.in',
  'A bookshop and café in a restored heritage building at Flora Fountain.', [OPEN, READ]),
 ('pilgrims', 'Pilgrims Book House', 'specialist', 'Kathmandu', 'Nepal', SA, 27.7150, 85.3110, None, None,
  'A Thamel bookshop for Himalayan travel, Buddhism and maps, long a stop for trekkers.', [OPEN]),
 ('nilkhet', 'Nilkhet Book Market', 'street', 'Dhaka', 'Bangladesh', SA, 23.7330, 90.3860, None, None,
  'Hundreds of small bookshops next to Dhaka University, new, used and photocopied.', [OPEN]),
 ('barefoot', 'Barefoot Bookshop', 'independent', 'Colombo', 'Sri Lanka', SA, 6.8930, 79.8560, None, 'https://www.barefootceylon.com',
  'The bookshop inside Barefoot, Barbara Sansoni’s handloom house on Galle Road, strong on Sri Lankan writing.', [OPEN]),
 # East and Southeast Asia
 ('avantgarde', 'Librairie Avant-Garde', 'independent', 'Nanjing', 'China', EA, 32.0560, 118.7780, 1996, None,
  'A huge bookshop in a former underground car park and air-raid shelter, with a cross at the end of its main aisle.', [OPEN]),
 ('jimbocho', 'Jimbōchō Book Town', 'street', 'Tokyo', 'Japan', EA, 35.6960, 139.7580, None, None,
  'More than a hundred second-hand and specialist bookshops in a few streets, many over a century old.', [OPEN, E('Kanda Used Book Festival', 'fair', 10)]),
 ('morioka', 'Morioka Shoten', 'specialist', 'Tokyo', 'Japan', EA, 35.6720, 139.7680, 2015, None,
  'A one-room shop in Ginza that sells a single book each week, with an exhibition built around it.', [OPEN]),
 ('solidaridad', 'Solidaridad Bookshop', 'independent', 'Manila', 'Philippines', EA, 14.5770, 120.9870, 1965, None,
  'Founded in Ermita by the novelist F. Sionil José, a meeting place for Filipino writers.', [OPEN]),
 # Europe
 ('shakespeare', 'Shakespeare and Company', 'independent', 'Paris', 'France', EU, 48.8526, 2.3471, 1951, 'https://shakespeareandcompany.com',
  'George Whitman’s English-language bookshop across the Seine from Notre-Dame, named after Sylvia Beach’s shop of the 1920s.', [OPEN, READ]),
 ('galignani', 'Galignani', 'independent', 'Paris', 'France', EU, 48.8650, 2.3290, 1801, None,
  'A bookshop on the rue de Rivoli since the 1850s, run by the same family for generations.', [OPEN]),
 ('bertrand', 'Livraria Bertrand, Chiado', 'bookshop', 'Lisbon', 'Portugal', EU, 38.7106, -9.1418, 1732, None,
  'Recognised as the oldest bookshop still trading; the Chiado shop is the first of what is now a Portuguese chain.', [OPEN]),
 ('lello', 'Livraria Lello', 'independent', 'Porto', 'Portugal', EU, 41.1469, -8.6149, 1906, 'https://www.livrarialello.pt',
  'A neo-Gothic shop with a red forked staircase and a stained-glass ceiling; entry is by ticket, credited against a book.', [OPEN]),
 ('acquaalta', 'Libreria Acqua Alta', 'secondhand', 'Venice', 'Italy', EU, 45.4378, 12.3430, None, None,
  'Books in bathtubs, boats and a gondola, raised off the floor against the high tides, and a staircase made of old books.', [OPEN]),
 ('daunt', 'Daunt Books, Marylebone', 'specialist', 'London', 'United Kingdom', EU, 51.5205, -0.1520, 1990, 'https://dauntbooks.co.uk',
  'An Edwardian bookshop with a long oak gallery, books arranged by country: travel, novels and history side by side.', [OPEN, READ]),
 ('gaysword', 'Gay’s the Word', 'specialist', 'London', 'United Kingdom', EU, 51.5260, -0.1240, 1979, 'https://gaystheword.co.uk',
  'The UK’s oldest LGBTQ+ bookshop, in Bloomsbury, raided by customs in 1984 and kept open by its readers.', [OPEN, READ]),
 ('newbeacon', 'New Beacon Books', 'specialist', 'London', 'United Kingdom', EU, 51.5640, -0.1090, 1966, 'https://www.newbeaconbooks.com',
  'Britain’s first Black publisher and bookshop, started by John La Rose, now in Finsbury Park.', [OPEN, READ]),
 ('housmans', 'Housmans', 'specialist', 'London', 'United Kingdom', EU, 51.5310, -0.1200, 1945, 'https://housmans.com',
  'A radical bookshop near King’s Cross, for peace, politics and zines.', [OPEN, READ]),
 ('barter', 'Barter Books', 'secondhand', 'Alnwick', 'United Kingdom', EU, 55.4110, -1.7000, 1991, 'https://www.barterbooks.co.uk',
  'One of Britain’s largest second-hand bookshops, in a Victorian railway station, with a model train running over the shelves.', [OPEN]),
 ('hay', 'Hay-on-Wye, town of books', 'street', 'Hay-on-Wye', 'United Kingdom', EU, 52.0740, -3.1260, None, None,
  'A small Welsh border town turned into a town of second-hand bookshops by Richard Booth from the 1960s.', [OPEN, E('Hay Festival', 'festival', 5, None, 'https://www.hayfestival.com')]),
 ('leakeys', 'Leakey’s Bookshop', 'secondhand', 'Inverness', 'United Kingdom', EU, 57.4790, -4.2280, 1979, None,
  'One of Scotland’s largest second-hand bookshops, in an old Gaelic church with a wood stove in the middle.', [OPEN]),
 ('dominicanen', 'Boekhandel Dominicanen', 'independent', 'Maastricht', 'Netherlands', EU, 50.8530, 5.6890, 2006, 'https://www.libris.nl/dominicanen',
  'A bookshop built into a 13th-century Dominican church, with the shelves rising in a steel structure under painted vaults.', [OPEN]),
 # North America
 ('citylights', 'City Lights Booksellers', 'independent', 'San Francisco', 'United States', NA, 37.7976, -122.4065, 1953, 'https://citylights.com',
  'Lawrence Ferlinghetti’s bookshop and press, which published Allen Ginsberg’s Howl and won the obscenity trial that followed.', [OPEN, READ]),
 ('powells', 'Powell’s City of Books', 'independent', 'Portland', 'United States', NA, 45.5231, -122.6813, 1971, 'https://www.powells.com',
  'Taking up a whole city block, new and used books shelved together in colour-coded rooms.', [OPEN, READ]),
 ('strand', 'Strand Book Store', 'secondhand', 'New York', 'United States', NA, 40.7332, -73.9907, 1927, 'https://www.strandbooks.com',
  'The last survivor of Manhattan’s Book Row, famous for its “18 miles of books”.', [OPEN, READ]),
 ('elliott', 'Elliott Bay Book Company', 'independent', 'Seattle', 'United States', NA, 47.6145, -122.3195, 1973, 'https://www.elliottbaybook.com',
  'A large independent with cedar shelves and a busy readings programme, now on Capitol Hill.', [OPEN, READ]),
 ('grolier', 'Grolier Poetry Book Shop', 'specialist', 'Cambridge', 'United States', NA, 42.3720, -71.1160, 1927, 'https://grolierpoetrybookshop.org',
  'A tiny shop near Harvard Yard that sells only poetry, one of the oldest of its kind.', [OPEN, READ]),
 ('wcf', 'Women & Children First', 'specialist', 'Chicago', 'United States', NA, 41.9770, -87.6680, 1979, 'https://www.womenandchildrenfirst.com',
  'A feminist bookshop in Andersonville, with a deep children’s section.', [OPEN, READ]),
 ('square', 'Square Books', 'independent', 'Oxford', 'United States', NA, 34.3660, -89.5190, 1979, 'https://www.squarebooks.com',
  'A three-shop independent on the town square of William Faulkner’s Oxford, Mississippi.', [OPEN, READ]),
 ('munros', 'Munro’s Books', 'independent', 'Victoria', 'Canada', NA, 48.4270, -123.3680, 1963, 'https://www.munrobooks.com',
  'Opened by Jim and Alice Munro; since 1984 in a neoclassical former bank on Government Street.', [OPEN]),
 ('dq', 'Librairie Drawn & Quarterly', 'comics', 'Montreal', 'Canada', NA, 45.5230, -73.6000, 2007, 'https://mtl.drawnandquarterly.com',
  'The Mile End shop of the comics publisher, with graphic novels beside literary fiction, and a children’s shop nearby.', [OPEN, READ]),
 # Latin America
 ('grandsplendid', 'El Ateneo Grand Splendid', 'bookshop', 'Buenos Aires', 'Argentina', LA, -34.5960, -58.3940, 2000, None,
  'A 1919 theatre turned bookshop: boxes for reading rooms and a café on the old stage.', [OPEN]),
 ('pendulo', 'Cafebrería El Péndulo', 'cafe', 'Mexico City', 'Mexico', LA, 19.4120, -99.1720, None, 'https://pendulo.com',
  'A bookshop and café with trees growing among the shelves, in Condesa and other neighbourhoods.', [OPEN]),
 # Africa and the Middle East
 ('clarkes', 'Clarke’s Bookshop', 'secondhand', 'Cape Town', 'South Africa', AF, -33.9240, 18.4180, 1956, 'https://www.clarkesbooks.co.za',
  'Long Street’s bookshop for books on southern Africa, new, second-hand and rare.', [OPEN]),
 ('diwan', 'Diwan Bookstore', 'cafe', 'Cairo', 'Egypt', AF, 30.0600, 31.2200, 2002, 'https://diwanegypt.com',
  'A Zamalek bookshop and café, with books in Arabic, English and French.', [OPEN, READ]),
 ('jazzhole', 'Jazzhole', 'cafe', 'Lagos', 'Nigeria', AF, 6.4510, 3.4250, None, None,
  'A record and book shop on Awolowo Road in Ikoyi, with a café and live music.', [OPEN, E('Live music', 'talk')]),
 # Oceania
 ('gleebooks', 'Gleebooks', 'independent', 'Sydney', 'Australia', OC, -33.8790, 151.1860, 1975, 'https://www.gleebooks.com.au',
  'An independent on Glebe Point Road with an events programme of several talks a week.', [OPEN, READ]),
 ('readings', 'Readings, Carlton', 'independent', 'Melbourne', 'Australia', OC, -37.7980, 144.9670, 1969, 'https://www.readings.com.au',
  'Melbourne’s best-known independent, on Lygon Street, which gives a share of its profits to a literary foundation.', [OPEN, READ]),
 ('unity', 'Unity Books', 'independent', 'Wellington', 'New Zealand', OC, -41.2870, 174.7760, 1967, 'https://unitybooks.nz',
  'A Willis Street independent that champions New Zealand writing.', [OPEN, READ]),
]

GOV = set()  # bookshops are private businesses or cooperatives; street markets are run by their sellers

# Days kept by bookshops everywhere.
DAYS = [
 E('Kolkata International Book Fair', 'fair', 1),
 E('Chennai Book Fair', 'fair', 1),
 E('New Delhi World Book Fair', 'fair', 2),
 E('Independent Bookshop Week and Independent Bookstore Day (UK and US)', 'day', 4),
 E('World Book Day and Sant Jordi in Barcelona: books and roses (23 April)', 'day', 4, None, 'https://www.unesco.org/en/days/world-book-and-copyright'),
 E('Frankfurt Book Fair', 'fair', 10, None, 'https://www.buchmesse.de'),
 E('Bookshop Day (United Kingdom)', 'day', 10),
 E('Small Business Saturday: buy a book locally', 'day', 11),
]

# One thing each bookshop keeps that a visitor would not expect: shown on the Treasures deck, Bookshop of the day and the back of each card.
TREASURE = {
    'shakespeare': 'Beds among the shelves: tens of thousands of young writers, the “Tumbleweeds”, have slept there in return for a few hours’ work.',
    'barter': 'The original “Keep Calm and Carry On” poster, found in a box of books in 2000.',
    'citylights': 'The court ruling of 1957 that cleared Howl, which made the shop a landmark of free speech.',
    'acquaalta': 'A fire escape onto the canal, made from a gondola.',
    'strand': 'Books sold by the foot, to fill a film set or a hotel library.',
    'lello': 'A forked red staircase often said to have inspired Hogwarts, which J. K. Rowling denies.',
    'morioka': 'One title at a time, so the shop changes completely every week.',
    'hay': 'A declaration of independence: on 1 April 1977 Richard Booth crowned himself King of Hay.',
    'grandsplendid': 'The stage curtain and painted ceiling of the 1919 theatre, still in place.',
    'collegest': 'Coffee House, the Indian Coffee House on Bankim Chatterjee Street, where generations of writers argued over books.',
    'gaysword': 'The 1984 trial, when customs seized its imports and readers raised the money to fight the case.',
}

APPROX = {}

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    for r in rows:
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'bookshops': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'bookshops', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/bookshops.json')
