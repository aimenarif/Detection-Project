import requests
import pandas as pd
from bs4 import BeautifulSoup

def extract_title_and_text(url):
    """Fetches title and main text from a given URL."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an error for bad status codes
        
        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract title
        title = soup.title.string if soup.title else "No title found"

        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.extract()

        # Extract visible text
        text = soup.get_text(separator=" ", strip=True)

        return title, text
    except requests.exceptions.RequestException as e:
        return "Error", str(e)

# List of URLs to process
urls = [
    "https://mousetrapnews.com/drinking-age-at-disney-world-may-be-lowered-to-18/",
    "https://web.archive.org/web/20170310140734/http://www.learnprogress.org/trump-caught-investing-pipeline/",
    "https://www.masscops.com/threads/executive-order-leads-to-capture-of-isis-leader-rasheed-muhammad.185305/",
     "https://www.foxnews.com/entertainment/2017/07/12/donald-trump-jr-releases-email-exchange-celebrities-on-twitter-react.html",
    "https://web.archive.org/web/20170415165124/http://thenewyorkevening.com:80/2017/04/10/breaking-malia-obama-expelled-harvard",
    "https://hollywoodlife.com/2018/04/02/justin-bieber-response-the-weeknd-song-selena-gomez-kidney-donor/",
    "https://www.usatoday.com/story/news/politics/onpolitics/2017/08/13/charlottesville-ivanka-trump-condemns-white-supremacy/562903001/",
    "https://web.archive.org/web/20170702174006/http://freedomcrossroads.us:80/malia-obama-fired-from-cushy-internship-at-spanish-embassy",
    "https://variety.com/2017/biz/news/president-trump-james-comey-tweet-total-complete-vindication-1202459855/",
    "http://breaking13news.com/malia-obama-arrested-gang-thugs-chicago/",
    "https://thehill.com/homenews/media/361544-cbs-this-morning-wants-oprah-to-fill-in-for-charlie-rose-after-firing-report/",
    "https://fmobserver.com/fargo-man-arrested-for-clearing-snow-with-flamethrower/",
    "https://wayback.archive-it.org/8171/20180307080133/http://DuhProgressive.com/",

    "https://www.usatoday.com/story/news/politics/2018/04/17/barbara-bush-dead-former-first-lady/518856002/",
    "https://www.bbc.com/news/articles/cpdx75zgg88o",
    "https://www.cnn.com/2025/02/10/tech/openai-elon-musk-purchase/index.html",
    "https://www.upi.com/Dinosaurs-face-extinction-again-in-Jurassic-World-Fallen-Kingdom-trailer/3581512702116/",
    "https://abcnews.go.com/US/super-bowl-sports-reporter-death-investigation/story?id=118657797",
    "https://abcnews.go.com/US/live-updates/reagan-airport-crash-live-updates-white-house-military/?id=118247845",
    "https://www.foxnews.com/politics/hegseth-bans-future-trans-soldiers-changes-current-ones",
    "https://www.cbc.ca/news/world/famous-ufo-abductee-dies-1.467398",
     "https://www.seacoastonline.com/story/news/2004/10/19/woman-who-gained-fame-with/50247562007/",
    "https://newatlas.com/flying-car-cell-craft-concept/8508/",
    "https://www.aarp.org/entertainment/celebrities/info-2018/famous-fathers-over-50.html"


    
    
   
   
]

# Extract data and store in a list
data = []
for url in urls:
    title, text = extract_title_and_text(url)
    data.append([url, title, text])

# Save to CSV
df = pd.DataFrame(data, columns=["URL", "Title", "Text"])
df.to_csv("extracted_data.csv", index=False, encoding="utf-8")

print("CSV file saved: extracted_data.csv")
