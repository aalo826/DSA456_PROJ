# Feel free to add additional python files to this project and import
# them in this file. However, do not change the name of this file
# Avoid the names ms1check.py and ms2check.py as those file names
# are reserved for the autograder

# To run your project use:
#     python runproject.py

import csv
import re
import unicodedata
from datetime import datetime
from collections import defaultdict


# =============================================================================
# 1. UTILS
# =============================================================================
def read_csv_file(file_name):
    data_set = []
    try:
        with open(file_name, mode='r', encoding="utf-8-sig") as file:
            csv_reader = csv.reader(file)
            for row in csv_reader:
                data_set.append(row)
    except FileNotFoundError:
        pass
    return data_set


def write_csv_file(file_name, data_set):
    with open(file_name, mode='w', newline='', encoding="utf-8-sig") as file:
        csv_writer = csv.writer(file)
        for row in data_set:
            csv_writer.writerow(row)


def parse_paris_array(s):
    if not s or str(s).lower() == 'nan': return []
    s = str(s).strip()
    matches = re.findall(r'\'(.*?)\'|\"\"(.*?)\"\"|\"(.*?)\"', s)
    res = []
    for m in matches:
        val = m[0] or m[1] or m[2]
        if val and val.strip(): res.append(val.strip())
    if res: return res
    s = s.replace('""', '"').replace("''", "'").strip("[]\"'")
    return [x.strip() for x in s.split(',') if x.strip()]


# =============================================================================
# 2. OPTIMIZERS & FORMATTERS
# =============================================================================
CACHE_DOB = {}
CACHE_NORM_NAME = {}
PARSED_DT_CACHE = {}


def map_headers(header_row):
    return {str(clm).strip().lower(): index for index, clm in enumerate(header_row)}


def sanitize_text(text):
    if not text or str(text).lower() == 'nan': return ""
    text = str(text).replace('\r', '').replace('\n', '')
    replacements = [('â€"', '-'), ('â€œ', '"'), ('â€ ', '"'), ('â€˜', "'"), ('Ã¡', 'á'), ('Ã©', 'é'), ('Ã-', 'í')]
    for old, new in replacements:
        if old in text: text = text.replace(old, new)
    return text.strip()


def standardize_name(name):
    if not name or str(name).lower() == 'nan': return ""
    if name in CACHE_NORM_NAME: return CACHE_NORM_NAME[name]
    cleaned = sanitize_text(name)
    ascii_name = unicodedata.normalize('NFKD', cleaned).encode('ascii', 'ignore').decode('ascii')
    normalized = re.sub(r'[^a-z0-9\s-]', '', ascii_name.lower()).strip()
    CACHE_NORM_NAME[name] = normalized
    return normalized


def fix_century_year(year):
    return year - 100 if year >= 2022 else year

# Change to normalize 'Mon-YY' dates to 19xx format.
def format_dob(raw_date):
    if not raw_date or str(raw_date).lower() == 'nan': return ""
    raw_str = str(raw_date).strip()
    if raw_str in CACHE_DOB: return CACHE_DOB[raw_str]
    clean_str = sanitize_text(raw_str)

    formats = [
        "%d-%b-%Y", "%Y-%m-%d", "%d-%m-%Y", "%m/%d/%Y", "%d/%m/%Y", "%d.%m.%Y",
        "%d-%b-%y", "%d %b %Y", "%B %d, %Y", "%d %B %Y", "%m-%d-%Y"
    ]
    for fmt in formats:
        try:
            d = datetime.strptime(clean_str, fmt)
            y = fix_century_year(d.year)
            res = f"{d.day:02d}-{d.strftime('%b')}-{y}"
            CACHE_DOB[raw_str] = res
            return res
        except ValueError:
            pass
    try:
        d = datetime.strptime(clean_str, "%b-%y")
        y = d.year - 100
        res = f"01-{d.strftime('%b')}-{y}"
        CACHE_DOB[raw_str] = res
        return res
    except ValueError:
        pass

    match = re.search(r'\b(\d{4})\b', clean_str)
    if match:
        res = f"01-Jul-{fix_century_year(int(match.group(1)))}"
        CACHE_DOB[raw_str] = res
        return res
    CACHE_DOB[raw_str] = ""
    return ""

# New clean_weight function
def clean_weight(raw_weight):
    if not raw_weight or str(raw_weight).lower() in ('nan', ''): return ""
    raw_weight = str(raw_weight).strip()
    if '-' in raw_weight:
        parts = raw_weight.split('-')
        try:
            return str(int(parts[0].strip()))
        except ValueError:
            return ""
    try:
        val = float(raw_weight)
        return str(int(val)) if val == int(val) else str(val)
    except ValueError:
        return ""


def get_parsed_date(date_str):
    if not date_str or str(date_str).lower() == 'nan': return None
    if date_str in PARSED_DT_CACHE: return PARSED_DT_CACHE[date_str]
    try:
        dt = datetime.strptime(date_str, "%d-%b-%Y")
        PARSED_DT_CACHE[date_str] = dt
        return dt
    except ValueError:
        PARSED_DT_CACHE[date_str] = None
        return None


def compute_age_fast(birth_dt, start_dt, end_dt):
    if not birth_dt or not start_dt: return ""
    age = start_dt.year - birth_dt.year
    if (birth_dt.month, birth_dt.day) > (end_dt.month, end_dt.day):
        age -= 1
    if 10 <= age <= 100:
        return str(age)
    return ""


# =============================================================================
# 3. CLEANERS & LOOKUPS
# =============================================================================
def clean_games_dates(games_data):
    headers = games_data[0]
    g_map = map_headers(headers)
    year_clm = g_map.get('year', -1)
    start_clm = g_map.get('start_date', -1)
    end_clm = g_map.get('end_date', -1)
    comp_clm = g_map.get('competition_date', -1)

    def parse_single_date(d_str, y_str):
        if not d_str or str(d_str).lower() in ('nan', '—', ''): return ""
        if "-" in d_str and len(d_str) >= 10: return d_str
        c_str = d_str.replace(',', '').strip()
        match = re.search(r'\d{4}', c_str)
        if match:
            y_str = match.group()
            c_str = re.sub(r'\d{4}', '', c_str).strip()

        fmts = ["%d %B", "%B %d", "%d %b", "%b %d"]
        for f in fmts:
            try:
                parsed = datetime.strptime(f"{c_str} {y_str}", f"{f} %Y")
                return f"{parsed.day:02d}-{parsed.strftime('%b')}-{parsed.year}"
            except ValueError:
                pass
        return d_str

    for index, row in enumerate(games_data):
        if index == 0: continue
        while len(row) <= max(year_clm, start_clm, end_clm, comp_clm):
            row.append("")

        y_val = str(row[year_clm]).strip()
        st_val = str(row[start_clm]).strip()
        en_val = str(row[end_clm]).strip()
        comp_val = str(row[comp_clm]).strip()

        clean_st = parse_single_date(st_val, y_val)
        clean_en = parse_single_date(en_val, y_val)

        clean_comp = ""
        if comp_val == '—':
            clean_comp = '—'
        elif comp_val and comp_val.lower() not in ('nan', ''):
            parts = comp_val.replace('–', '-').split('-')
            if len(parts) == 2:
                p1 = parts[0].strip()
                p2 = parts[1].strip()
                if p1.isdigit() and p2:
                    m = re.search(r'[A-Za-z]+', p2)
                    if m: p1 = f"{p1} {m.group()}"

                cp1 = parse_single_date(p1, y_val)
                cp2 = parse_single_date(p2, y_val)
                if cp1 and cp2:
                    clean_comp = f"{cp1} to {cp2}"
                elif cp1:
                    clean_comp = cp1
                else:
                    clean_comp = comp_val
            else:
                clean_comp = parse_single_date(comp_val, y_val)

        if not clean_st and clean_comp and " to " in clean_comp:
            clean_st = clean_comp.split(" to ")[0]
        if not clean_en and clean_comp and " to " in clean_comp:
            clean_en = clean_comp.split(" to ")[1]

        row[start_clm] = clean_st
        row[end_clm] = clean_en
        row[comp_clm] = clean_comp

    return games_data


def clean_paris_nocs(paris_nocs_data):
    header = ['noc', 'country']
    cleaned = [header]
    if not paris_nocs_data: return cleaned
    for row in paris_nocs_data[1:]:
        if len(row) >= 3:
            cleaned.append([str(row[0]).strip(), str(row[1]).strip()])
    return cleaned


def clean_paris_games(paris_teams_data):
    header = ['edition', 'edition_id', 'edition_url', 'year', 'city', 'country_flag_url', 'country_noc', 'start_date',
              'end_date', 'competition_date', 'isHeld']
    cleaned = [header]
    cleaned.append(
        ['2024 Summer Olympics', '63', '/editions/63', 2024, 'Paris', '', 'FRA', '26-Jul-2024', '11-Aug-2024',
         '26-Jul-2024 to 11-Aug-2024', 'Held'])
    return cleaned


def build_team_dict(teams_data):
    team_events = set()
    if not teams_data or len(teams_data) < 2: return team_events
    t_map = map_headers(teams_data[0])
    for row in teams_data[1:]:
        disc = str(row[t_map.get('discipline', -1)]).strip().lower()
        evt_str = row[t_map.get('events', -1)] if t_map.get('events', -1) != -1 else ""
        if evt_str:
            events = parse_paris_array(evt_str)
            for e in events:
                team_events.add((disc, e.lower()))
    return team_events


def is_team_event(disc, event_name, team_lookup, code_team=""):
    if code_team and str(code_team).lower() not in ('-1', 'nan', ''): return "True"
    evt_lower = event_name.lower().strip()
    disc_lower = disc.lower().strip() if disc else ""
    if (disc_lower, evt_lower) in team_lookup: return "True"
    keywords = ['football', 'basketball', 'volleyball', 'hockey', 'relay', 'team', 'doubles', 'group', 'synchronized',
                'madison', 'eight', 'four', 'pair', 'coxless', 'quadruple', 'duet']
    if any(k in evt_lower for k in keywords): return "True"
    return "False"


def build_sport_lookup(events_data):
    lookup = {}
    if not events_data or len(events_data) < 2: return lookup
    e_map = map_headers(events_data[0])
    for row in events_data[1:]:
        evt = str(row[e_map.get('event', -1)]).strip().lower()
        spt = str(row[e_map.get('sport', -1)]).strip()
        if evt and spt: lookup[evt] = spt
    return lookup


# =============================================================================
# 4. MERGERS
# =============================================================================
def merge_nocs(paris_cleaned_nocs, original_nocs):
    unique_nocs = {}
    for row in original_nocs[1:]:
        if len(row) < 2: continue
        code = str(row[0]).strip()
        if code not in unique_nocs:
            unique_nocs[code] = row
        else:
            if len(str(row[1])) > len(str(unique_nocs[code][1])):
                unique_nocs[code] = row

    for row in paris_cleaned_nocs[1:]:
        if len(row) < 2: continue
        code = str(row[0]).strip()
        if code not in unique_nocs:
            unique_nocs[code] = row

    header = original_nocs[0]
    rows = sorted(unique_nocs.values(), key=lambda x: str(x[1]).strip().lower() if len(x) > 1 else "")
    return [header] + rows


def merge_games(paris_cleaned_games, original_games):
    existing = {str(row[0]).strip(): index for index, row in enumerate(original_games)}
    for row in paris_cleaned_games[1:]:
        ed_name = str(row[0]).strip()
        if ed_name in existing:
            index = existing[ed_name]
            for j in range(len(row)):
                if j < len(original_games[index]):
                    val = str(original_games[index][j]).strip()
                    if not val or val.lower() in ('—', 'nan', ''):
                        original_games[index][j] = row[j]
        else:
            original_games.append(row)
            existing[ed_name] = len(original_games) - 1

    if '2026 Winter Olympics' not in existing:
        original_games.append(
            ['2026 Winter Olympics', '72', '/editions/72', 2026, 'Milano-Cortina d\'Ampezzo', '', 'ITA', '06-Feb-2026',
             '22-Feb-2026', '06-Feb-2026 to 22-Feb-2026', 'Held'])
    return original_games


def merge_athletes(bio_data, paris_athletes, paris_medallists, country_lookup):
    existing_keys = {}
    name_dob_to_id = {}
    name_empty_dob_to_id = {}
    max_id = 0
    b_map = map_headers(bio_data[0])
    born_idx = b_map.get('born', 3)
    height_idx = b_map.get('height', 4)
    weight_idx = b_map.get('weight', 5)

    bio_dict = {}

    for row in bio_data[1:]:
        n = standardize_name(row[b_map.get('name', 1)])
        dob = format_dob(row[born_idx])
        if n not in existing_keys: existing_keys[n] = []
        existing_keys[n].append(dob)

        ath_id_val = str(row[0]).strip()
        if ath_id_val.isdigit(): max_id = max(max_id, int(ath_id_val))

        if dob:
            name_dob_to_id[(n, dob)] = ath_id_val
        else:
            if n not in name_empty_dob_to_id: name_empty_dob_to_id[n] = []
            name_empty_dob_to_id[n].append(ath_id_val)

        bio_dict[ath_id_val] = row

    paris_all = {}
    p_map = map_headers(paris_athletes[0])
    for row in paris_athletes[1:]:
        code = str(row[p_map.get('code', -1)]).strip()
        name_tv = str(row[p_map['name_tv']] if 'name_tv' in p_map and row[p_map['name_tv']] else row[
            p_map.get('name', '')]).strip()
        dob = format_dob(row[p_map.get('birth_date', -1)])
        key = code if code and code != '-1' else name_tv
        if key not in paris_all:
            paris_all[key] = {
                'code': code, 'name_tv': name_tv, 'dob': dob,
                'gender': str(row[p_map.get('gender', -1)]).strip().capitalize(),
                'height': str(row[p_map.get('height', -1)]).strip(),
                'weight': str(row[p_map.get('weight', -1)]).strip(),
                'noc': str(row[p_map.get('country_code', -1)]).strip(),
                'country_raw': str(row[p_map.get('country', -1)]).strip()
            }

    m_map = map_headers(paris_medallists[0]) if paris_medallists else {}
    for row in paris_medallists[1:]:
        code = str(row[m_map.get('code_athlete', -1)]).strip()
        name = str(row[m_map.get('name', -1)]).strip()
        dob = format_dob(row[m_map.get('birth_date', -1)])
        key = code if code and code != '-1' else name
        if key not in paris_all:
            paris_all[key] = {
                'code': code, 'name_tv': name, 'dob': dob,
                'gender': str(row[m_map.get('gender', -1)]).strip().capitalize(),
                'height': "", 'weight': "",
                'noc': str(row[m_map.get('country_code', -1)]).strip(),
                'country_raw': str(row[m_map.get('country', -1)]).strip()
            }

    new_rows = []
    paris_id_mapping = {}
    name_dob_mapping = {}

    for info in paris_all.values():
        raw_name = info['name_tv']
        dob = info['dob']
        norm_name = standardize_name(raw_name)
        paris_code = info['code']

        is_dup = False
        assigned_hist_id = ""

        if (norm_name, dob) in name_dob_to_id:
            is_dup = True
            assigned_hist_id = name_dob_to_id[(norm_name, dob)]
        elif norm_name in name_empty_dob_to_id:
            is_dup = True
            assigned_hist_id = name_empty_dob_to_id[norm_name][0]
            if dob:
                bio_dict[assigned_hist_id][born_idx] = dob
                name_dob_to_id[(norm_name, dob)] = assigned_hist_id

            h_val = info['height']
            w_val = info['weight']
            if h_val not in ('0', '0.0', 'nan', '') and not bio_dict[assigned_hist_id][height_idx]:
                bio_dict[assigned_hist_id][height_idx] = h_val
            if w_val not in ('0', '0.0', 'nan', '') and not bio_dict[assigned_hist_id][weight_idx]:
                bio_dict[assigned_hist_id][weight_idx] = w_val

        elif not dob and norm_name in existing_keys:
            is_dup = True
            ex_dob = existing_keys[norm_name][0]
            assigned_hist_id = name_dob_to_id.get((norm_name, ex_dob), name_empty_dob_to_id.get(norm_name, [""])[0])

        if is_dup:
            if paris_code and paris_code != '-1':
                paris_id_mapping[paris_code] = assigned_hist_id
            name_dob_mapping[(norm_name, dob)] = assigned_hist_id
        else:
            if not paris_code or paris_code == '-1':
                max_id += 1
                final_id = str(max_id)
            else:
                final_id = paris_code
                max_id = max(max_id, int(final_id) if final_id.isdigit() else max_id)

            if paris_code and paris_code != '-1':
                paris_id_mapping[paris_code] = final_id
            name_dob_mapping[(norm_name, dob)] = final_id

            h = info['height']
            if h in ('0', '0.0', 'nan', ''): h = ""
            w = info['weight']
            if w in ('0', '0.0', 'nan', ''): w = ""

            noc = info['noc']
            country = country_lookup.get(noc, info['country_raw'])
            country = str(country).strip()

            if country and not country.startswith(" "):
                country = " " + country

            gender = info['gender']
            final_name = str(raw_name).title()

            new_rows.append([final_id, final_name, gender, dob, h, w, country, noc])
            if norm_name not in existing_keys: existing_keys[norm_name] = []
            existing_keys[norm_name].append(dob)
            name_dob_to_id[(norm_name, dob)] = final_id

    return bio_data + new_rows, paris_id_mapping, name_dob_mapping, name_dob_to_id


def get_row_template(e_map, ed, ed_id, noc, sport, evt, res_id, ath, ath_id, pos, medal, is_team):
    row = [""] * len(e_map)
    if 'edition' in e_map: row[e_map['edition']] = ed
    if 'edition_id' in e_map: row[e_map['edition_id']] = ed_id
    if 'country_noc' in e_map: row[e_map['country_noc']] = noc
    if 'sport' in e_map: row[e_map['sport']] = sport
    if 'event' in e_map: row[e_map['event']] = evt
    if 'result_id' in e_map: row[e_map['result_id']] = res_id
    if 'athlete' in e_map: row[e_map['athlete']] = ath
    if 'athlete_id' in e_map: row[e_map['athlete_id']] = ath_id
    if 'pos' in e_map: row[e_map['pos']] = pos
    if 'medal' in e_map: row[e_map['medal']] = medal
    if 'isteamsport' in e_map: row[e_map['isteamsport']] = is_team
    return row

# Use name-word sorting for keys to prevent duplicates caused by 'First Last' vs. 'Last First' name formats.
def merge_events(event_data, paris_data, team_lookup, sport_lookup, paris_id_mapping, name_dob_mapping, name_dob_to_id):
    processed = set()
    e_map = map_headers(event_data[0])

    a_data = paris_data.get('athletes', [])
    a_map = map_headers(a_data[0]) if a_data else {}
    m_data = paris_data.get('medallists', [])
    m_map = map_headers(m_data[0]) if m_data else {}

    tv_name_lookup = {}
    athlete_parsed = []
    for row in a_data[1:]:
        n = str(row[a_map.get('name', -1)]).strip()
        ntv = str(row[a_map.get('name_tv', -1)]).strip() or n
        if n and ntv:
            tv_name_lookup[n] = ntv

        disc_list = parse_paris_array(row[a_map['disciplines']] if 'disciplines' in a_map else "")
        evt_list = parse_paris_array(row[a_map['events']] if 'events' in a_map else "")
        athlete_parsed.append({
            'name': ntv,
            'code': str(row[a_map.get('code', -1)]).strip(),
            'noc': str(row[a_map.get('country_code', -1)]).strip(),
            'dob': format_dob(row[a_map.get('birth_date', -1)]),
            'disc': disc_list[0] if disc_list else "",
            'events': evt_list
        })

    # Process medallists
    for row in m_data[1:]:
        name_tv = str(row[m_map.get('name', -1)]).strip()
        evt = str(row[m_map.get('event', -1)]).strip()
        disc = str(row[m_map.get('discipline', -1)]).strip()
        medal_raw = str(row[m_map.get('medal_code', -1)]).strip().upper()
        code_team = str(row[m_map.get('code_team', -1)]).strip()

        pos, medal = "", ""
        if "GOLD" in medal_raw or "1" in medal_raw:
            pos, medal = "1", "Gold"
        elif "SILVER" in medal_raw or "2" in medal_raw:
            pos, medal = "2", "Silver"
        elif "BRONZE" in medal_raw or "3" in medal_raw:
            pos, medal = "3", "Bronze"

        norm_name = standardize_name(name_tv)
        # Sort name words so 'Last First' and 'First Last' formats map to the same key.
        key = (tuple(sorted(norm_name.split())), evt.lower())

        if key not in processed:
            is_team = is_team_event(disc, evt, team_lookup, code_team)
            noc_code = str(row[m_map.get('country_code', -1)]).strip()
            formatted_name = str(name_tv).title()
            sport_name = disc if disc else sport_lookup.get(evt.lower(), "")

            paris_code = str(row[m_map.get('code_athlete', -1)]).strip()
            ath_id = paris_id_mapping.get(paris_code, "")
            if not ath_id or ath_id == '-1':
                dob_str = format_dob(row[m_map.get('birth_date', -1)])
                ath_id = name_dob_mapping.get((norm_name, dob_str), "")
                if not ath_id:
                    ath_id = name_dob_to_id.get((norm_name, ""), "")

            new_row = get_row_template(e_map, '2024 Summer Olympics', '63', noc_code, sport_name, evt, "",
                                      formatted_name, ath_id, pos, medal, is_team)
            event_data.append(new_row)
            processed.add(key)

    # Process athletes without medals
    for ap in athlete_parsed:
        for evt in ap['events']:
            norm_name = standardize_name(ap['name'])
            # Same sorted key so duplicates from medallists loop are correctly recognised.
            key = (tuple(sorted(norm_name.split())), evt.lower())
            if key not in processed:
                is_team = is_team_event(ap['disc'], evt, team_lookup)
                ath_id = paris_id_mapping.get(ap['code'], "")
                if not ath_id or ath_id == '-1':
                    ath_id = name_dob_mapping.get((norm_name, ap['dob']), "")
                    if not ath_id:
                        ath_id = name_dob_to_id.get((norm_name, ""), "")
                sport_name = ap['disc'] or sport_lookup.get(evt.lower(), "")
                new_row = get_row_template(e_map, '2024 Summer Olympics', '63', ap['noc'], sport_name, evt, "",
                                          str(ap['name']).title(), ath_id, "", "", is_team)
                event_data.append(new_row)
                processed.add(key)
    return event_data



def assign_result_and_ages(event_data, bio_data, games_data):
    bio_map = {str(row[0]): str(row[3]) for row in bio_data[1:] if len(row) >= 4}

    games_map = {}
    g_map = map_headers(games_data[0])
    for row in games_data[1:]:
        ed_id = str(row[g_map['edition_id']]).strip()
        st_dt = get_parsed_date(str(row[g_map['start_date']]).strip())
        en_str = str(row[g_map['end_date']]).strip()
        en_dt = get_parsed_date(en_str) if en_str else st_dt
        games_map[ed_id] = (st_dt, en_dt)

    if 'age' not in event_data[0]: event_data[0].append('age')
    if 'result_id' not in event_data[0]: event_data[0].append('result_id')

    e_map = map_headers(event_data[0])
    age_index = e_map['age']
    res_index = e_map['result_id']


    min_row_len = max(age_index, res_index) + 1

    next_id = 1
    for row in event_data[1:]:
        if row[res_index] and str(row[res_index]).isdigit():
            next_id = max(next_id, int(row[res_index]) + 1)

    team_res_map = {}
    for row in event_data[1:]:

        while len(row) < min_row_len:
            row.append("")

        ath_id = str(row[e_map.get('athlete_id', -1)])
        ed_id = str(row[e_map.get('edition_id', -1)])

        dob_str = bio_map.get(ath_id, "")
        dob_dt = get_parsed_date(dob_str)
        game_dates = games_map.get(ed_id, (None, None))

        row[age_index] = compute_age_fast(dob_dt, game_dates[0], game_dates[1])

        if not row[res_index] or str(row[res_index]).lower() in ('nan', ''):
            sport = str(row[e_map.get('sport', -1)])
            evt = str(row[e_map.get('event', -1)])
            noc = str(row[e_map.get('country_noc', -1)])
            medal = str(row[e_map.get('medal', -1)])
            is_team = str(row[e_map.get('isteamsport', -1)]).lower() == 'true'

            if is_team:
                key = (ed_id, sport, evt, noc, medal)
                if key not in team_res_map:
                    team_res_map[key] = str(next_id)
                    next_id += 1
                row[res_index] = team_res_map[key]
            else:
                row[res_index] = str(next_id)
                next_id += 1

    return event_data

# =============================================================================
# 5. GENERATOR
# =============================================================================
def generate_medal_tally(event_data, country_data):
    c_dict = {str(row[0]).strip(): str(row[1]).strip() for row in country_data[1:] if len(row) >= 2}
    tally = defaultdict(lambda: {'athletes': set(), 'gold': 0, 'silver': 0, 'bronze': 0})
    tracked_teams = set()
    e_map = map_headers(event_data[0])
    for row in event_data[1:]:
        if len(row) <= max(e_map.values()): continue

        ed = str(row[e_map.get('edition', -1)]).strip()
        ed_id = str(row[e_map.get('edition_id', -1)]).strip()
        noc = str(row[e_map.get('country_noc', -1)]).strip()
        sport = str(row[e_map.get('sport', -1)]).strip()
        medal = str(row[e_map.get('medal', -1)]).strip().lower()
        is_team = str(row[e_map.get('isteamsport', -1)]).lower() == 'true'
        ath_id = str(row[e_map.get('athlete_id', -1)]).strip()
        evt_name = str(row[e_map.get('event', -1)]).strip()

        key = (ed, ed_id, noc)
        if ath_id: tally[key]['athletes'].add(ath_id)
        if medal in ('gold', 'silver', 'bronze', '1', '2', '3'):
            m_type = 'gold' if medal in ('gold', '1') else 'silver' if medal in ('silver', '2') else 'bronze'
            if is_team:
                team_key = (ed_id, noc, sport, evt_name, m_type)
                if team_key not in tracked_teams:
                    tracked_teams.add(team_key)
                    tally[key][m_type] += 1
            else:
                tally[key][m_type] += 1

    res = [['edition', 'edition_id', 'Country', 'NOC', 'number_of_athletes', 'gold_medal_count', 'silver_medal_count',
            'bronze_medal_count', 'total_medals']]
    for (ed, ed_id, noc), s in tally.items():
        tot = s['gold'] + s['silver'] + s['bronze']
        if len(s['athletes']) > 0 or tot > 0:
            res.append([ed, ed_id, c_dict.get(noc, noc), noc, str(len(s['athletes'])), str(s['gold']), str(s['silver']),
                        str(s['bronze']), str(tot)])
    return res


def main():
    db = {'bio': read_csv_file("olympic_athlete_bio.csv"), 'event': read_csv_file("olympic_athlete_event_results.csv"),
          'country': read_csv_file("olympics_country.csv"), 'games': read_csv_file("olympics_games.csv")}
    paris = {'athletes': read_csv_file("paris/athletes.csv"), 'events': read_csv_file("paris/events.csv"),
             'medallists': read_csv_file("paris/medallists.csv"), 'nocs': read_csv_file("paris/nocs.csv"),
             'teams': read_csv_file("paris/teams.csv")}

    b_map = map_headers(db['bio'][0])
    w_idx = b_map.get('weight', -1)
    for row in db['bio'][1:]:
        if len(row) > b_map.get('born', -1):
            row[b_map['born']] = format_dob(row[b_map['born']])
        if w_idx != -1 and len(row) > w_idx:
            row[w_idx] = clean_weight(row[w_idx])

    db['games'] = clean_games_dates(db['games'])

    db['country'] = merge_nocs(clean_paris_nocs(paris['nocs']), db['country'])
    db['games'] = merge_games(clean_paris_games(paris['teams']), db['games'])

    c_lookup = {row[0]: row[1] for row in db['country'][1:] if len(row) >= 2}
    db['bio'], paris_id_mapping, name_dob_mapping, name_dob_to_id = merge_athletes(db['bio'], paris['athletes'],
                                                                                   paris['medallists'], c_lookup)

    sport_lookup = build_sport_lookup(paris['events'])
    db['event'] = merge_events(db['event'], paris, build_team_dict(paris['teams']), sport_lookup, paris_id_mapping,
                               name_dob_mapping, name_dob_to_id)
    db['event'] = assign_result_and_ages(db['event'], db['bio'], db['games'])

    write_csv_file("new_olympic_athlete_bio.csv", db['bio'])
    write_csv_file("new_olympic_athlete_event_results.csv", db['event'])
    write_csv_file("new_olympics_country.csv", db['country'])
    write_csv_file("new_olympics_games.csv", db['games'])
    write_csv_file("new_medal_tally.csv", generate_medal_tally(db['event'], db['country']))


if __name__ == "__main__":
    main()
