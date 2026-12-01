import httpx 


URL = "https://careers-tunisia.sagemcom.com/offre-de-emploi/liste-toutes-offres.aspx"
def main():
	response = httpx.get(URL, timeout=20.0, follow_redirects=True)
	print(f"Status code :{response.status_code}")
	print(f"Content length :{len(response.text)}")
	print(f"Offres :{response.text[:500]}")
	
	
if __name__ == "__main__":
	main()
