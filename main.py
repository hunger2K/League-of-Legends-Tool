from dotenv import load_dotenv
from helper import get_account_puuid, get_ranked_stats, get_match_history, get_match_data, display_match_data

load_dotenv()
import requests

def main():
    Username = "hunger2000"
    Tagline = "swift"

    puuid = get_account_puuid(Username, Tagline)
    print(f"Username: \n{Username}#{Tagline}\n")
    print(f"PUUID: \n{puuid}\n")
    
    # ranked_stats = get_ranked_stats(puuid)
    # print(ranked_stats)
    
    match_history = get_match_history(puuid)
    print(f"Match ID: \n{match_history[0]}\n")
    # print(match_history)

    # match_details = get_match_data(match_history[0])
    # display_match_data(match_details, puuid)




    return
if __name__ == "__main__":
    main()