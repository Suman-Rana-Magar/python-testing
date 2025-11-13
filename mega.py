import requests

def download_mega_file(url):
    try:
        # Send a GET request to the provided URL.
        response = requests.get(url)
        
        # Check that the request was successful.
        if response.status_code == 200:
            # Write the content of the response to a local file.
            with open('File', 'wb') as f:
                f.write(response.content)

            print("File downloaded successfully.")
        else:
            print(f"Failed to download. HTTP status code: {response.status_code}")
    
    except Exception as e:
        print('An error occurred during download:', str(e))

# Provide the MEGA file link
link = input("Enter Mega file link: ")
download_mega_file(link)
