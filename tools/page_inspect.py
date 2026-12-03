from collections import Counter
from bs4 import BeautifulSoup

HTML_FILE = "sagemcom_sample.html"


def main():
    with open(HTML_FILE, encoding="utf-8") as f:
        html = f.read()
    soup = BeautifulSoup(html, "html.parser")
    counter = Counter()
    for element in soup.find_all(True):
        classes = element.get("class")
        if not classes:                
            continue
        first_class = classes[0]
        key = f"{element.name}.{first_class}"
        counter[key] += 1
    print("Most common tag.class combinations in the page:")
    print("(You are looking for one with a count close to 62)\n")

    for key, count in counter.most_common(30):
        if count >= 10:
            print(f"{count:4d}x  {key}")

if __name__ == "__main__":
    main()
