import json
import requests

def main():
    artist = str(input("Enter any artist name: "))
    searchMusic(artist)
    
def searchMusic(artist):
    # music = str(input("Which song you want to search? "))

    response = requests.get("https://itunes.apple.com/search?entity=song&limit=20&term="+artist)

    # print(json.dumps(response.json(),indent=2))

    results = response.json()
    print(f"Following are some songs name of \"{artist}\"\n")
    for result in results["results"]:
        print(result["trackName"])
       
if __name__ == "__main__":  
    main()