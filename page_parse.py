from bs4 import BeautifulSoup


HTML_FILE="sagemcom_sample.html"
JOB_CARD_SELECTOR = ".ts-offer-card"    
TITLE_SELECTOR = "h3.ts-offer-card__title"   
LINK_SELECTOR = "a.ts-offer-card__title-link"


def parse_jobs(html:str) -> list[dict]:
	soup = BeautifulSoup(html,"html.parser")
	jobs: list[dict]= []
	
	for card in soup.select(JOB_CARD_SELECTOR):
		title_element=card.select_one(TITLE_SELECTOR)
		link_element=card.select_one(LINK_SELECTOR)
		
		if title_element is None or link_element is None:
			continue
			
		title=title_element.get_text(strip=True)
		url=link_element.get("href","")
		# If the site uses relative links, prefix them with the base URL
		if url.startswith("/"):
			url="https://careers-tunisia.sagemcom.com"+ url
			
		jobs.append({"title": title,"url": url})
		
	return jobs
	
def main():
	with open(HTML_FILE,encoding="utf-8") as f :
		html=f.read()
		
	jobs=parse_jobs(html)
	print(f"Parsed {len(jobs)} Jobs from {HTML_FILE}\n")
	
	for job in jobs[:10]:
		print(f"{job['title']}")
		print(f"{job['url']}")
		print()
		
		
if __name__ == "__main__":
	main()
		
		
	
