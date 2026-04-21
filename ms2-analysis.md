# Milestone 2 Analysis

---

## 🔍 Assumptions and Data Reconciliation Decisions

- **Schema Compatibility**: We assumed that the Paris CSVs were structurally compatible but required careful parsing. Arrays formatted as strings (e.g., `['Men']`) needed regex extraction to be usable.
- **Handling Missing Data & NaNs**: We assumed missing fields might be represented as empty strings `""`, `—`, or literal string `'nan'`. These were all standardized to empty strings to prevent processing errors.
- **Marriage Name Change Policy**: For female athletes, we assumed last names might change between historical events and 2024. We reconciled them by checking for an exact match on `Date of Birth`, `NOC`, and a `First Name` longer than 2 characters.
- **Missing DOB Resolution**: If an historical athlete lacked a birth date but matched a Paris athlete by name, we assumed they were the same person and updated the historical record with the newly found DOB.
- **Result ID Grouping**: We assumed that athletes competing in team events should share the same `result_id`. We assigned these IDs by mapping athletes to their `team_code` from `teams.csv`, while individual competitors received unique, incremented IDs.

---

## 📊 Data Structures Used

### List of Lists (Primary)
- All CSV files are read into memory as lists of lists.
- Example: `[['athlete_id', 'name', 'sex', ...], ['123', 'John Doe', 'Male', ...], ...]`
- **Benefits**:
  - Retains row order exactly as read from the CSV.
  - Allows in-place mutation of rows (e.g., appending an age column or modifying a formatted date).
  - Integrates natively with Python's `csv.reader` and `csv.writer`.

### Dictionaries (`dict` and `defaultdict`)
- Used extensively for cross-referencing and caching (`CACHE_DOB`, `name_dob_to_id`).
- `defaultdict` was utilized for aggregating medal tallies without needing repetitive existence checks.
- **Benefits**: Provides O(1) average time complexity for lookups, which is essential when checking thousands of Paris athletes against historical records.

### Sets (`set`)
- Used to track processed composite keys like `(normalized_name, event)` to prevent duplicating an athlete's participation record in the same event.
- **Benefits**: Ensures fast O(1) membership checks.

---

## 🔁 General Pipeline and Data Processing

Our logic is unified into a single application flow (`project.py`) executed sequentially:

### 1. Parsing & Cleaning Phase
- Reads all raw original and Paris `.csv` files into lists.
- Formats all historical dates of birth into `dd-Mmm-yyyy` and cleans special characters from names.
- Fixes malformed or missing start/end dates in historical games.

### 2. Merging Athletes
- Builds O(1) lookup dictionaries mapping historical `(name, dob)` to `athlete_id`.
- Iterates over Paris `athletes` and `medallists`.
- Checks for duplicates (exact match, marriage match, or empty-DOB match).
- Assigns existing `athlete_id` to duplicates or generates new IDs for first-time Olympians, updating missing heights/weights if found.

### 3. Merging Events & Ages
- Iterates over Paris datasets to build new event rows using the mapped `athlete_id`s.
- Calculates the `age` dynamically using the games' start/end dates and the athlete's parsed DOB.
- Assigns `result_id` by grouping team sports based on extracted `team_code`s.

### 4. Medal Generation & Export
- Reads the merged event results and uses a `defaultdict` to count unique athletes, gold, silver, and bronze medals by NOC.
- Writes all finalized lists back to `new_*.csv` files.

---

## ⚙️ Runtime Analysis

Let:
- `n` = records in `olympic_athlete_event_results.csv`
- `a` = records in `olympic_athlete_bio.csv`
- `p` = records in `paris/athletes.csv`
- `e` = records in `paris/events.csv`
- `m` = records in `paris/medallists.csv`

### Cleaning Complexity
| Operation | Complexity |
|-----------|------------|
| Standardize Bio DOBs | O(a) |
| Clean Games Dates | O(games) — Constant relative time |

### Merging Complexity
| Merge Type | Complexity |
|------------|------------|
| Athletes | O(a + p + m) — Fast dict lookups for deduplication & marriage checks |
| Events | O(p + m) — Set filtering prevents duplicates |
| NOC/Games | O(noc) — Minimal logic due to small size |
| Result IDs & Ages | O(n + p + m) — Linear pass through merged dataset |

### Medal Tally Generation
- One linear pass over the merged event results: O(n + p + m)
- Dictionary used for O(1) aggregation.

Overall runtime remains linear with respect to data size. The script completes execution well within the Level 4 Timing Rubric threshold.

---

## 🛡️ Defensive Programming

To prevent crashes or data corruption, we incorporated several defensive strategies:

- **Dynamic Row Padding**: When processing lists, we use `while len(row) <= max_index: row.append("")` to ensure rows are long enough before assigning indices, preventing `IndexError`.
- **String Sanitization**: Built-in replacements handle corrupt encoding (e.g., `â€“` to `-`) and strip Unicode accents before name matching.
- **NaN Handling**: Literal string `'nan'` or blank fields are caught and converted to empty strings explicitly to avoid type errors during string manipulation or age calculation.
- **Cache Memos**: Dates and normalized names are cached in dictionaries to avoid running expensive regex or string operations on identical values multiple times.

---

## ✅ Testing and Verification

### Manual Tests
- Cleaned and merged `.csv` files were manually inspected to verify:
  - Correct number of columns and headers.
  - Success of the Marriage Check logic (female athletes correctly linking to old IDs).
  - Accuracy of dynamic age calculation based on exact parsed dates.

### Runtime Validation
- The code consistently passes within the **<= 9 seconds** budget on the automated runner, earning **Timing Level 4**.
- Reverted problematic team-grouping attempts to ensure Paris Score accuracy is maximized.

### Sanity Checks
- Verified USA medal tally mathematically matched real-world expectations (126 total medals grouped correctly by team events).
- CSV outputs were checked to confirm proper utf-8-sig encoding and no trailing commas.

---

## 📦 Summary

| Component | Status |
|----------|--------|
| Code documentation | ✅ All functions have standardized inputs/outputs logic |
| Correctness & completeness | ✅ Output matches schema expectations and resolves data merging |
| Runtime performance | ✅ Level 4 Timing compliance (Linear O(N) complexity) |
| Defensive design | ✅ Resilient to missing fields, short rows, and 'nan' strings |
| Analysis | ✅ Includes all rubric components with detailed explanation |
