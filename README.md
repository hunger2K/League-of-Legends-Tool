# League of Legends Tool

A Python tool that retrieves League of Legends account, ranked, and match information through the Riot Games API.

## Features

- Resolve a Riot ID (game name + tagline) to a PUUID
- Retrieve ranked Solo/Duo, Flex and Ranked 5s statistics
- Fetch 20 up to 100 recent match IDs
- Retrieve detailed match data
- Format match results as a readable team summary

## Project Files

- `main.py`     - Runs the example account lookup and match-history request
- `helper.py`   - Contains functions for Riot API requests and match formatting
- `test`        - Example match data returned by the Riot Games API
- `.env`        - Contains the private API keys and variables needed

## Requirements

- Python 3.10 or newer
- A Riot Games API development key - to be placed in the .env file
- The `requests` and `python-dotenv` packages

## Installation

Clone the repository and install the required packages:

```powershell
git clone https://github.com/hunger2K/League-of-Legends-Tool.git
cd League-of-Legends-Tool
python -m pip install requests python-dotenv
```

## Configuration

Create a `.env` file in the project root:

```env
#Urls for the Riot Games API
ACCOUNT_V1 = https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/
LEAGUE_V4 = https://na1.api.riotgames.com/lol/league/v4/entries/by-puuid/
MATCH_V5 = https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/
MATCH_V5_DATA = https://americas.api.riotgames.com/lol/match/v5/matches/

#API key for Riot Games API         
***TEMP FOR 24 HOURS WILL DEPRECIATE***
API_KEY=RGAPI-your-development-api-key

#Riot Games Headers
USER_AGENT=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36
ACCEPT_LANGUAGE=en-US,en;q=0.9,fr-CA;q=0.8,fr;q=0.7
ACCEPT_CHARSET=application/x-www-form-urlencoded; charset=UTF-8
ORIGIN=https://developer.riotgames.com
```

The region URLs must match the player's platform and routing region:
We are assuming tool use is in the americas or NA1

- **Account and Match API routing regions:** Americas, Asia, or Europe
- **League API platform regions:** NA1, BR1, EUN1, EUW1, KR, LA1, LA2, ME1, OC1, PH2, RU, SG2, TH2, TR1, TW2, VN2, or JP1

Keep API keys private. The `.env` file is ignored by Git and should not be committed.

## Usage

Update the `Username` and `Tagline` values in `main.py`, then run:

```powershell
python main.py
```

The default example prints the account PUUID and the first match ID from the 20 most recent matches.

## Example

```text
Username:
hunger2000#swift

PUUID:
<account PUUID>

Match ID:
NA1_<match ID>
```

## Helper Functions

The functions in `helper.py` can also be used directly:

```python
from helper import (
    get_account_puuid,
    get_ranked_stats,
    get_match_history,
    get_match_data,
    display_match_data,
)

puuid = get_account_puuid("GameName", "Tagline")

print(get_ranked_stats(puuid))

match_history = get_match_history(puuid)
match_data = get_match_data(match_history[0])
display_match_data(match_data, puuid)
```

## Development API Limitations

Riot development API keys are temporary and have strict request limits. A key may need to be renewed, and production access requires Riot's API approval process.

## License

No license is currently specified.