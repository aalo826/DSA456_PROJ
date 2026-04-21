# Prompts log

This file logs the tool/prompts you used and the results.  A small note on whether it was successful, choices you made and what was used.

## Example (can be deleted):

|AI tool name|prompt | result | alterations |
|---|---|---|---|
|gh copilot|what do you use to read in csv files in python| csv module or pandas | rejected pandas as it is not allowed |
|gh copilot|write a function that is passed the name of a csv file and will return the data set of that file| read_csv_file(file_name) | updated to account for utf-8 formatting |

## Team-Member1-Song Nhat Nguyen


|AI tool name|prompt | result | alterations |
|---|---|---|---|
|Gemini|ROC and Rusia have any reletionship ?|ROC can be Republic of China or Russian Olympic Commmittee|   |
|Gemini|Can you help me to fix the grammar ?|Gemini return the result of ms1_prob_id.md with fixed Grammar|   |
|ChatGPT|Base on the file i have rn, any idea of how to create |The prompt return with the ide of clean data, convert data merge, and calculation function that can be useful for the project|   |
|ChatGPT|Write for me an instructions for the function with format pass and # intructions# that follow the format of this example "Taking the example from prototype.py" for github|The prompt return with the format for github follow the instructions|   |
|Gemini|i have 5 csv file paris olympic (athletes events medallists nocs teams). write python function to load them. use my read_csv_file. dont hardcode variable 5 times, use loop ok. name it load_paris_data|Provided a dictionary mapping names to filenames and a for loop to load them dynamically into a dict.|Added os.path.join for safe paths and a try-except block for FileNotFoundError so the script doesn't crash if a file is missing.|
|Gemini|python find column index in list string. but my csv header very dirty have random space and upper lower case. write function get_col_index(header, col_name). maybe use regex if exact match not work?|Provided a function using a try-except block for exact match, and a for loop with .strip().lower() for fallback. Included a basic re.sub to remove non-word characters.|Restructured the AI's logic into a strict 3-tier fallback (exact match -> stripped match -> regex match) to optimize execution speed. Changed variable names to be shorter and more readable.|
| ChatGPT | How to read a CSV file safely in Python? | Provided a basic `csv.reader` script using `with open()`. | Used in `read_csv_file`. |
| ChatGPT | How to handle UTF-8 BOM `\ufeff` when reading CSV? | Suggested using `encoding="utf-8-sig"` in the `open()` function. | Added this to both my read and write functions to keep strings clean. |
| ChatGPT | How to ignore a file if it is missing in Python without crashing? | Showed how to use a `try-except FileNotFoundError` block. | Wrapped my `csv.reader` logic in this block so missing Paris files wouldn't break the script. |
| ChatGPT | How to extract words between quotes from a string like `"['Men', 'Women']"`? | Provided a regex `re.findall(r"'(.*?)'")`. | Used in `parse_paris_array()`. |
| ChatGPT | How to handle strings that just say "nan" when parsing data? | Suggested adding a check `if string.lower() == 'nan':`. | Added this at the start of my array parser and text sanitizers to return empty strings instead. |
| ChatGPT | How to map a list of CSV headers to their index positions? | Showed a dictionary comprehension: `{col: idx for idx, col in enumerate(header)}`. | Used in `map_headers()`. I added `.strip().lower()` to the column names to prevent matching bugs. |
| ChatGPT | How to remove accents from characters in Python (e.g., `Ã¡` to `a`)? | Explained using `unicodedata.normalize('NFKD')`. | Used in `standardize_name()`. |
| ChatGPT | How to remove all special characters except letters and numbers using regex? | Provided `re.sub(r'[^a-z0-9\s-]', '', string)`. | Applied this inside my `standardize_name` function. |
| ChatGPT | How to cache function results in Python to speed up processing? | Showed how to use a global dictionary to store and look up past results. | Created `CACHE_NORM_NAME` and `CACHE_DOB` to avoid running expensive regex multiple times. |
| ChatGPT | How to extract just the first word from a full name string? | Suggested `.split()[0]`. | Used in `get_first_name()`. I added a check to return `""` if the list is empty. |
| ChatGPT | How to use `datetime.strptime` to format a date? | Provided an example of converting a string to a datetime object. | Used as the core of `format_dob()`. |
| ChatGPT | How to try multiple date formats if I don't know which one the string uses? | Showed how to loop through a list of format strings inside a `try-except ValueError` block. | Implemented this in `format_dob()` to handle the messy historical data. |
| ChatGPT | Why does datetime turn '68' into the year 2068 instead of 1968? | Explained the 50-year pivot rule in Python's `strptime`. | Created a custom `fix_century_year()` helper to manually subtract 100 years if the year parsed >= 2022. |
| ChatGPT | How to find exactly 4 digits in a string using regex? | Provided `re.search(r'\b(\d{4})\b', string)`. | Used in `format_dob()` as a fallback to extract just the year and default the date to 01-Jul. |
| ChatGPT | How to calculate age from two datetime objects? | Showed how to subtract years and adjust based on month/day comparison. | Used in `compute_age_fast()`. |
| ChatGPT | How to check if a number is between 10 and 100? | Showed `if 10 <= age <= 100:`. | Added this to `compute_age_fast()` to filter out impossible ages caused by bad historical data. |
| ChatGPT | How to split a date range string like "14 May - 28 Oct 1900"? | Suggested using `.split('-')` and adding the year to the first half. | Used in `clean_games_dates()`. |
| ChatGPT | How to append empty strings to a list until it reaches a certain length? | Showed a `while len(lst) <= max_len: lst.append("")` loop. | Added this to my row processors to pad short rows before accessing indexes. |
| ChatGPT | How to merge two lists based on a common ID, keeping the row with more data? | Proposed a dictionary keyed by ID, replacing the value if `len(new_string) > len(old_string)`. | Applied this logic in `merge_nocs()`. |
| ChatGPT | How to replace only empty strings in a list with new data? | Showed a loop checking `if not old_list[i]: old_list[i] = new_list[i]`. | Used in `merge_games()` to update legacy data without wiping out good fields. |
| ChatGPT | How to check if any word from a list exists in a string? | Showed `if any(word in string for word in word_list):`. | Used in `is_team_event()` to check for keywords like 'team', 'relay', 'doubles'. |
| ChatGPT | How to group data by multiple keys in a dictionary? | Suggested using tuples as dictionary keys. | Used `name_dob_to_id[(norm_name, dob)]` in `merge_athletes` for exact matching. |
| ChatGPT | How to group items where one key can have multiple values? | Suggested `collections.defaultdict(list)`. | Used to build `female_marriage_dict` grouping by `(dob, noc)` to handle name changes. |
| ChatGPT | How to update an item in a list using its index inside a loop? | Explained directly accessing `lst[index] = new_value`. | Used to update missing `height` and `weight` in the historical `bio_dict` during the merge. |
| ChatGPT | How to track processed items to prevent duplicates? | Suggested adding items to a `set()` and checking `if item not in my_set:`. | Used `processed.add(key)` in `merge_events()` so athletes aren't added to the same event twice. |
| ChatGPT | How to assign a shared ID to items with identical attributes? | Advised creating a mapping dictionary keyed by the shared attributes. | Built `team_res_map` in `assign_result_and_ages()` to assign the same `result_id` to teammates. |
| ChatGPT | How to count unique items inside a dictionary tally? | Suggested using a `set` inside the dictionary and checking its `len()`. | Used in `generate_medal_tally` to count unique athletes per country. |
| ChatGPT | How to ensure team medals (like basketball) only count as 1 medal per country, not 1 per player? | Suggested tracking the event + medal type in a separate set. | Added `tracked_teams.add(team_key)` in the tally generator to prevent duplicating team medal counts. |


## Team-Member2-Eric Wang


|AI tool name|prompt | result | alterations |
|---|---|---|---|
|Claude|For prototypes use the pass keyword for functions. Please do not create any working code. Use comments to create a function stub to demonstrate how the program should operate. Using the files uploaded, please create the prototypes for the 5 new output files, referenced below: Prototype Requirements:* Prototype must create all 5 output files but does not need to have any actual data processing.* These 5 files are:   * new_olympic_athlete_bio.csv - can be exactly the same as original file   * new_olympic_athlete_event_results.csv - age column needs to be added to the right (end of the row). The column can be empty but you must add the age field to header and an extra empty field to end of every line   * new_olympics_country.csv - can be exactly the same as original file   * new_olympics_games.csv - can be exactly the same as original  * new_medal_tally.csv - just needs to have the header  * header for this file must be as follows in exactly the same order given here:"edition, edition_id, Country, NOC, number_of_athletes, gold_medal_count, silver_medal_count, bronze_medal_count, total_medals"|olympic_data_prototype.py|Added file reading code to prototype. Remove main() check|

## Team-Aaron Lo

|AI tool name|prompt | result | alterations |
|---|---|---|---|
|Claude|Using my current prototype Generate Python code for a prototype that produces 5 Olympic data CSV output files: new_olympic_athlete_bio.csv - can be exactly the same as original file new_olympic_athlete_event_results.csv - age column needs to be added to the right (end of the row). The column can be empty but you must add the age field to header and an extra empty field to end of every line new_olympics_country.csv - can be exactly the same as original file new_olympics_games.csv - can be exactly the same as original new_medal_tally.csv - just needs to have the header header for this file must be as follows in exactly the same order given here: edition, edition_id, Country, NOC, number_of_athletes, gold_medal_count, silver_medal_count, bronze_medal_count, total_medals|olympic_data_prototype.py|cleaned up comments and fixed formatting|
|Claude|Write me two function stubs that could be used to help process the raw data |olympic_data_prototype.py (function stubs)| rewrote some things on how the function stubs actually work and the parameters taken|


## Team-Member4-Oshea Denniston


|AI tool name|prompt | result | alterations |
|---|---|---|---|
|ChatGPT| My merge_events function needs to process both medallists (with medal info) and athletes (without medals) from Paris 2024 data. Current logic is mixing them incorrectly. How should I structure this to Parse all athletes into structured list, process medallists with medal info and process remaining athletes without medals | Provided 3-phase structure with athlete_parsed list, separate medal loop, and separate non-medal loop  | Modified to include tv_name_lookup mapping and added proper header mapping for 'disciplines' and 'events' columns |
|ChatGPT| In my standardize_name function, I'm using ' '.join(sorted(normalized.split())) which changes word order. For example, names get re-sorted alphabetically which breaks matching. Should I remove the sorting? | Advised removing sorting to preserve original name word order for better matching accuracy | Removed the sorting line entirely and added .strip() to clean whitespace instead |
|ChatGPT| In assign_result_and_ages, I'm using 'while len(row) <= max(age_index, res_index): row.append('')' to ensure rows have enough columns. What's the better way? | Recommended calculating min_row_len once and using strict inequality for cleaner, safer code | Implemented min_row_len variable and changed condition to 'while len(row) < min_row_len' |
|ChatGPT| How to standardize Paris medal codes | Provided medal mapping logic with if/elif conditions for both string and numeric medal codes | Added pos field (1,2,3) alongside medal field (Gold, Silver, Bronze) for compatibility with output schema |
