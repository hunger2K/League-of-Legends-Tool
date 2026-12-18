import requests
import os

#https://developer.riotgames.com/


#GET ACCOUNT V1 option 3
def get_account_puuid(gameName: str, tagLine: str) -> str:
    """
    Fetches the account PUUID from the Riot Games API.

    eg: https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/hunger2000/swift

    Args:
        api_key (str): The API key for authentication.
        gameName (str): The name of the user in the game.
        tagLine (str): The # tagline of the account."""
    
    URL = os.getenv("ACCOUNT_V1") + gameName + '/' + tagLine
    headers={
        "User-Agent": os.getenv("USER_AGENT"),
        "Accept-Language": os.getenv("ACCEPT_LANGUAGE"),
        "Accept-Charset": os.getenv("ACCEPT_CHARSET"),
        "Origin": os.getenv("ORIGIN"),
        "X-Riot-Token": os.getenv("API_KEY")
    }

    try:
        response = requests.get(
            URL, 
            headers= headers
            )
    except requests.RequestException as e:
        raise RuntimeError(f"Error fetching trip updates: {e}")

    return response.json().get("puuid")

#GET LEAGUE V4 option 2
def get_ranked_stats(puuid: str) -> str:
    """ Fetches the ranked stats for a given PUUID from the Riot Games API.
    Args:
        puuid (str): The PUUID of the account.
    Returns:
        dict: A dictionary containing the ranked stats of the account.  
    
    """
    URL = os.getenv("LEAGUE_V4") + puuid
    headers={
        "User-Agent": os.getenv("USER_AGENT"),
        "Accept-Language": os.getenv("ACCEPT_LANGUAGE"),
        "Accept-Charset": os.getenv("ACCEPT_CHARSET"),
        "Origin": os.getenv("ORIGIN"),
        "X-Riot-Token": os.getenv("API_KEY")
    }
    try:
        response = requests.get(
            URL,
            headers=headers
        )
    except requests.RequestException as e:
        raise RuntimeError(f"Error fetching ranked stats: {e}")

    ranked_data = response.json()
    result = ""

    for entry in ranked_data:
        queue = entry["queueType"]
        tier = entry["tier"]
        rank = entry["rank"]
        lp = entry["leaguePoints"]
        wins = entry["wins"]
        losses = entry["losses"]

        total_games = wins + losses
        win_rate = (wins / total_games) * 100 if total_games > 0 else 0

        # Make queue names more readable
        if queue == "RANKED_SOLO_5x5":
            queue = "Solo Duo"
        elif queue == "RANKED_FLEX_SR":
            queue = "Ranked Flex"
        elif queue == "RANKED_PREMADE_5x5":
            queue = "Ranked 5s"

        result += (
            f"{queue} Queue\n"
            f"Rank: {tier} {rank} ({lp} LP)\n"
            f"Wins: {wins} | Losses: {losses}\n"
            f"Win Rate: {win_rate:.1f}%\n"
            f"\n"
        )
    return result

#GET MatchID v5 match history with puuid
def get_match_history(puuid: str) -> list:
    """ Fetches the match history for a given PUUID from the Riot Games API.
        Args:
            puuid (str): The PUUID of the account.
        Returns:
            list: A list of 100 match IDs for the account.  
    """

    base_url = os.getenv("MATCH_V5")
    URL = f"{base_url}{puuid}/ids"
    headers={
        "User-Agent": os.getenv("USER_AGENT"),
        "Accept-Language": os.getenv("ACCEPT_LANGUAGE"),
        "Accept-Charset": os.getenv("ACCEPT_CHARSET"),
        "Origin": os.getenv("ORIGIN"),
        "X-Riot-Token": os.getenv("API_KEY")
    }
    params = {
        "start": 0,
        "count": 20
    }
    try:
        response = requests.get(
            URL,
            params=params,
            headers=headers            
        )
        # print("Actual URL sent:", response.request.url)
        # print("Status Code:", response.status_code)
        # print("Response:", response.text)
    except requests.RequestException as e:
        raise RuntimeError(f"Error fetching match history: {e}")
    match_history = response.json()

    return match_history

#GET Individual Match data with MatchID
def get_match_data(match_id: str) -> dict:
    """ Fetches the match data for a given match ID from the Riot Games API.
        Args:
            match_id (str): The ID of the match.        
        Returns:    
            dict: A dictionary containing the match data.
    """
    URL = os.getenv("MATCH_V5_DATA") + match_id
    headers={
        "User-Agent": os.getenv("USER_AGENT"),
        "Accept-Language": os.getenv("ACCEPT_LANGUAGE"),
        "Accept-Charset": os.getenv("ACCEPT_CHARSET"),
        "Origin": os.getenv("ORIGIN"),
        "X-Riot-Token": os.getenv("API_KEY")
    }

    try:
        response = requests.get(
            URL, 
            headers= headers
            )
    except requests.RequestException as e:
        raise RuntimeError(f"Error fetching trip updates: {e}")
    return response.json()

#HELPER FUNCTION TO DISPLAY MATCH DATA IN A MORE READABLE FORMAT
def display_match_data(match_data: dict, puuid: str) -> str:
    """ Displays the match data in a more readable format.
        Args:
            match_data (dict): The match data.
            puuid (str): The PUUID of the player.
        Returns:
            str: A string containing the formatted match data.
    """
    info = match_data["info"]

    queue_names = {
        420: "Ranked Solo/Duo",
        440: "Ranked Flex",
        400: "Normal Draft",
        430: "Normal Blind"
    }

    duration = info["gameDuration"]
    minutes = duration // 60
    seconds = duration % 60

    result = ""
    result += "=" * 65 + "\n"
    result += f"Match ID: {info['gameId']}\n"
    result += f"Mode: {queue_names.get(info['queueId'], info['gameMode'])}\n"
    result += f"Duration: {minutes}:{seconds:02d}\n"
    result += "=" * 65 + "\n"

    for team_id in [100, 200]:
        team = next(t for t in info["teams"] if t["teamId"] == team_id)

        team_name = "BLUE TEAM" if team_id == 100 else "RED TEAM"
        team_result = "VICTORY" if team["win"] else "DEFEAT"
        kills = team["objectives"]["champion"]["kills"]

        result += f"\n{team_name} - {team_result} ({kills} kills)\n"
        result += "-" * 65 + "\n"

        result += (
            f"{'Player':<20} {'Champion':<12} {'K/D/A':<10} "
            f"{'CS':<6} {'Damage':<10} {'Gold':<10}\n"
        )
        result += "-" * 65 + "\n"

        for player in info["participants"]:
            if player["teamId"] != team_id:
                continue

            name = player["riotIdGameName"]
            champion = player["championName"]
            kda = f"{player['kills']}/{player['deaths']}/{player['assists']}"
            cs = player["totalMinionsKilled"] + player["neutralMinionsKilled"]
            damage = player["totalDamageDealtToChampions"]
            gold = player["goldEarned"]

            # Mark your own player
            if player["puuid"] == puuid:
                name = f"> {name}"

            result += (
                f"{name:<20} {champion:<12} {kda:<10} "
                f"{cs:<6} {damage:<10,} {gold:<10,}\n"
            )

    result += "=" * 65 + "\n"
    print(result)
    return result


# def get_champ_mastery(): #GET CHAMPION MASTERY V4 options 1,2,3 all useful


# def get_live_game(): #GET SPECTATOR V5

# def get_summoner_level(): #GET Summoner V4
