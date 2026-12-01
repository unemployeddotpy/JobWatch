import httpx


URL = "https://careers-tunisia.sagemcom.com/offre-de-emploi/liste-toutes-offres.aspx"
OUTPUT_FILE = "sagemcom_sample.html"

def main ():
	print(f"Fetching {URL}")
	response=httpx.get(URL, timeout=20.0, follow_redirects=True)
	print(f"Status code : {response.status_code}")
	print(f"Content length : {len(response.text)} chars")
	
	response.raise_for_status()
	
	with open(OUTPUT_FILE, "w",encoding="utf-8") as f :
		f.write(response.text)
		
	print(f"Saved to {OUTPUT_FILE}")



if __name__ == "__main__":
	main()
