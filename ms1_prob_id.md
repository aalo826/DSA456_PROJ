# Milestone 1 Problem Identification


## What unknown wrong data is there?

### olympic_athlete_bio.csv

Incorrect data entered in the field.

Date formatting issues: Inconsistent formatting:

- Only year of birth recorded. (No month/day)

- Year recorded, but century unclear (e.g., 1800s to 2000s).

- Month or name recorded incompletely.

- Incorrect information.

- Missing data.

Height/Weight issues:
- Missing data.
- Data is not an integer.

Futher issue with formatting:
- Unnecessary spaces before or after the name.
- Data recorded as ROC for both country code and name. Additionally, in country.csv, ROC is recorded as both ROC and Russian Olympic Committee.

### olympic_athlete_event.csv

Various formats used causing error:

- Rank or code must be included in the data.

- If there is a Qualifying Round or Group, the round is always included in the data.

- There are data entries starting with the symbol ‘=’.

### olympics_country.csv

ROC is registered under both names ROC and the Russian Olympic Committee.

## How will wrong/unknown data be handled?

- For date of birth data, all formats need to be standardized. (Example: 1-Jan-2025)
- If the player's year of birth is unclear, refer to existing game data.
- If the date only contains the month and year, analyze and set the date to 01 Jan.
- If there are unnecessary spaces before or after the name, they need to be removed.

## How will Paris data organized? How does this relate to the original data file? how will you determine the duplicate athlete entries?

Within the `Paris` folder, there are data files separated for ease of use, including athletes, medalists, events, NOC codes, and teams, each with relationships to the others and identifiable by primary keys.

The original file is designed in a flat format, where all information is aggregated into a single table. This means that combining the Paris files actually provides us with more data to identify or search, rather than one large file summarized in a general and easy-to-use way. It help to optimize the storage and run time for the program. This technique is also using in SQL via JOIN as well.

For duplicate athletes, we will track their name, NOC code, and the year the event took place. It's fairly common for two people to have the same name, but it's certainly less likely for several people to share the same name, come from the same country, and compete in the same year.

## How will you be able to tell if your application was working? Are there specfic records that you can check?

The best records to check out is the most famous athlete and have long career in the data we have. Cause for athlete that have both of that condition meaning the less error can be occur if the data is cleaned and the opposite. Especially who is having a lot of medals, and also mean they attend to a lot of events for checking.  
