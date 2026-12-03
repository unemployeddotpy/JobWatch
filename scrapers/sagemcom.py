import httpx
from bs4 import BeautifulSoup
from jobs import Job


URL = "https://careers-tunisia.sagemcom.com/offre-de-emploi/liste-toutes-offres.aspx"
BASE_URL = "https://careers-tunisia.sagemcom.com"

JOB_CARD_SELECTOR = ".ts-offer-card"    
TITLE_SELECTOR = "h3.ts-offer-card__title"   
LINK_SELECTOR = "a.ts-offer-card__title-link"
COMPANY_NAME = "Sagemcom"

def fetch_jobs() -> list[Job]:
	response = httpx.get(URL, timeout=20.0, follow_redirects=True)
	response.raise_for_status()
	soup = BeautifulSoup(response.text, "html.parser")
	
	jobs:list[Job]=[]
	
	for card in soup.select(JOB_CARD_SELECTOR):
		title_element=card.select_one(TITLE_SELECTOR)
		link_element=card.select_one(LINK_SELECTOR)
		
		
		if title_element is None or link_element is None:
			continue
			
		title = title_element.get_text(strip=True)
		url = link_element.get_text("href", "")
		if url.startswith("/"):
			url = BASE_URL + url
		jobs.append(Job(company=COMPANY_NAME,title=title,url=url))
	
	return jobs

