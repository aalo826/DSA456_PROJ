"""
Olympic Data Processor Prototype
This prototype demonstrates the structure for processing Olympic data files
and generating 5 output files with required modifications.
"""

import csv

def convert_paris_name(raw_name):
    """
    Convert Paris name format to standard format.
    Example: "KAHRAMAN Osman" -> "Osman Kahraman"
    """
    pass
    # Check if raw_name is empty
    # Split name into parts
    # Detect uppercase last name
    # Reorder name if needed
    # Return formatted name

def parse_list_field(field_str):
    """
    Parse string like "['event1', 'event2']" into a Python list.
    """
    pass
    # Check if field_str is empty
    # Remove brackets []
    # Split by comma
    # Clean quotes and whitespace
    # Return list of items

def is_team_event(sport_name, event_name):
    """
    Determine whether an event is a team sport.
    """
    pass
    # Check if sport_name exists
    # Normalize sport and event names
    # Check against predefined team sports list
    # Check for team-related keywords in event name
    # Return True or False

def append_paris_individual_events(paris_athletes, checked_results):
    """
    Add individual (non-team) Paris 2024 events from athletes.csv.
    """
    pass
    # Loop through paris athletes
    # Extract athlete info
    # Parse events and disciplines
    # Determine sport
    # Skip duplicates using checked_results
    # Append individual event results
    # Return results list

def clean_paris_data(paris_data_files, bio_keys):
    """
    Merge and clean Paris data to match original data format.
    """
    pass
    # Initialize bio and results lists
    # Process athletes.csv for bio data
    # Remove duplicate athletes
    # Process medallists.csv for results
    # Process teams.csv for team results
    # Append individual events
    # Return cleaned bio and results

def build_athlete_olympic_year(results):
    """
    Build mapping of athlete_id -> earliest Olympic year.
    """
    pass
    # Initialize mapping dictionary
    # Loop through results
    # Extract edition year
    # Store earliest year per athlete
    # Return mapping

def process_athlete_data(original_bio, original_results, paris_data, games_data):
    """
    Merge all data, clean birth dates, calculate ages, fill edition_id.
    """
    pass
    # Build edition to ID mapping
    # Merge original and Paris bio data
    # Build athlete to earliest Olympic year mapping
    # Normalize athlete data
    # Merge results
    # Fill missing edition_id
    # Calculate athlete age per result
    # Return combined bio and results

def calculate_medal_tally(combined_results, country_data):
    """
    Calculate medal counts per country per edition.
    Team sports count once per event.
    """
    pass
    # Build NOC to country mapping
    # Initialize tally structure
    # Loop through results
    # Count medals without duplication
    # Count unique athletes
    # Build final tally list
    # Return medal tally

def merge_paris_countries(country_data, paris_nocs):
    """
    Add new NOCs from Paris to country data.
    """
    pass
    # Extract existing NOCs
    # Loop through Paris NOCs
    # Add missing countries
    # Return updated country data

def copy_olympic_athlete_bio():
    """
    Create new_olympic_athlete_bio.csv - exact copy of original file
    """
    pass
    # Open input file: /mnt/project/olympic_athlete_bio.csv
    # Open output file: new_olympic_athlete_bio.csv
    # Copy all rows exactly as they are
    # Close both files

def add_age_column_to_event_results():
    """
    Create new_olympic_athlete_event_results.csv with age column added
    Header: edition,edition_id,country_noc,sport,event,result_id,athlete,athlete_id,pos,medal,isTeamSport,age
    """
    pass
    # Open input file: /mnt/project/olympic_athlete_event_results.csv
    # Open output file: new_olympic_athlete_event_results.csv
    # Read header and append 'age' to the end
    # Write new header to output
    # For each data row:
    #   - Read the row
    #   - Calculate age based on athlete's birth year and competition year (if needed)
    #   - For prototype: just append empty field
    #   - Write row to output with age field at the end
    # Close both files

def copy_olympics_country():
    """
    Create new_olympics_country.csv - exact copy of original file
    """
    pass
    # Open input file: /mnt/project/olympics_country.csv
    # Open output file: new_olympics_country.csv
    # Copy all rows exactly as they are
    # Close both files

def copy_olympics_games():
    """
    Create new_olympics_games.csv - exact copy of original file
    """
    pass
    # Open input file: /mnt/project/olympics_games.csv
    # Open output file: new_olympics_games.csv
    # Copy all rows exactly as they are
    # Close both files

def create_medal_tally():
    """
    Create new_medal_tally.csv with header only
    Header: edition,edition_id,Country,NOC,number_of_athletes,gold_medal_count,silver_medal_count,bronze_medal_count,total_medals
    """
    pass
    # Open output file: new_medal_tally.csv
    # Write header: "edition,edition_id,Country,NOC,number_of_athletes,gold_medal_count,silver_medal_count,bronze_medal_count,total_medals"
    # 
    # For actual implementation (not in prototype):
    #   - Load olympic_athlete_event_results.csv
    #   - Load olympics_country.csv to get Country names from NOC codes
    #   - Group results by (edition, edition_id, NOC)
    #   - Count unique athletes per group
    #   - Count gold, silver, bronze medals per group
    #   - Calculate total medals
    #   - Write each row with all fields
    # Close file

# =========================
# Additional Function Stubs
# =========================

def cleanParisData(mydata):
    """
    Cleans and normalizes Paris Olympics data to match the format of original Olympic datasets.

    Parameters:
        mydata (list/dict): Raw data from Paris CSV files (athletes, events, medallists, etc.)

    Returns:
        cleaned_data (list/dict): Cleaned and normalized Paris data ready to merge.
    """
    pass

def calculateAge(birth_date, event_year):
    """
    Calculates the athlete's age at the time of the event.

    Parameters:
        birth_date (str/date): Athlete's birth date
        event_year (int): Year of the Olympic event

    Returns:
        age (int): Age of athlete at the event
    """
    pass

def mergeDuplicateAthletes(original_athletes, paris_athletes):
    """
    Identifies and handles duplicate athletes between the original and Paris datasets.

    Parameters:
        original_athletes (list/dict): Existing athlete data
        paris_athletes (list/dict): Paris athlete data

    Returns:
        merged_athletes (list/dict): Combined data with duplicates resolved
    """
    pass


def main():
    """
    Main function to execute all file generation steps
    """
    print("Starting Olympic Data Processing Prototype...")

    # Step 1: Copy olympic_athlete_bio.csv
    print("1. Creating new_olympic_athlete_bio.csv...")
    copy_olympic_athlete_bio()

    # Step 2: Add age column to event results
    print("2. Creating new_olympic_athlete_event_results.csv with age column...")
    add_age_column_to_event_results()

    # Step 3: Copy olympics_country.csv
    print("3. Creating new_olympics_country.csv...")
    copy_olympics_country()

    # Step 4: Copy olympics_games.csv
    print("4. Creating new_olympics_games.csv...")
    copy_olympics_games()

    # Step 5: Create medal tally with header
    print("5. Creating new_medal_tally.csv with header...")
    create_medal_tally()

    print("\nPrototype complete! All 5 output files generated.")


if __name__ == "__main__":
    main()
