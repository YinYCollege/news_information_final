# All the imports needed for the project
import os
import httpx
from dotenv import load_dotenv
from json import dump, load
from pathlib import Path
from PySide6.QtCore import QSize
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QComboBox, QScrollArea, QLabel

# Initial run to see if there's a cached file
# Between me and you (whoever's reading) the cached file does not mean anything since there's no rate limiting to fetching
CACHE_FILE = Path(__file__).resolve().parent/"cache.json"
cache = {}
try:
    with open(CACHE_FILE, "r") as f:
        cache = load(f)
except FileNotFoundError:
    print("No cached file. Making one now.")

# All the countries that MediaStack supports in a dictionary
COUNTRIES = {
    "Argentina": "ar",
    "Australia": "au",
    "Austria": "at",
    "Belgium": "be",
    "Brazil": "br",
    "Bulgaria": "bg",
    "Canada": "ca",
    "China": "cn",
    "Colombia": "co",
    "Czech Republic": "cz",
    "Egypt": "eg",
    "France": "fr",
    "Germany": "de",
    "Greece": "gr",
    "Hong Kong": "hk",
    "Hungary": "hu",
    "India": "in",
    "Indonesia": "id",
    "Ireland": "ie",
    "Israel": "il",
    "Italy": "it",
    "Japan": "jp",
    "Latvia": "lv",
    "Lithuania": "lt",
    "Malaysia": "my",
    "Mexico": "mx",
    "Morocco": "ma",
    "Netherlands": "nl",
    "New Zealand": "nz",
    "Nigeria": "ng",
    "Norway": "no",
    "Philippines": "ph",
    "Poland": "pl",
    "Portugal": "pt",
    "Romania": "ro",
    "Saudi Arabia": "sa",
    "Serbia": "rs",
    "Singapore": "sg",
    "Slovakia": "sk",
    "Slovenia": "si",
    "South Africa": "za",
    "South Korea": "kr",
    "Sweden": "se",
    "Switzerland": "ch",
    "Taiwan": "tw",
    "Thailand": "th",
    "Turkey": "tr",
    "United Arab Emirates": "ae",
    "Ukraine": "ua",
    "United Kingdom": "gb",
    "United States": "us",
    "Venezuela": "ve",
}

# A class that inherits from QWidget as an entry for each news article fetched
class NewsEntry(QWidget):
    def __init__(self, author: str | None = None, title: str | None = None, description: str | None = None, link: str | None = None):
        super().__init__()

        layout = QVBoxLayout(self)

        self.author = QLabel(f"Author: {author}" or "No Author")
        self.title = QLabel(f"Title: {title}" or "No Title")
        self.description = QLabel(f"Description: {description}" or "No Description")
        self.link = QLabel(f'Link: <a href="{link}">{link}</a>' or "No Link")
        self.link.setOpenExternalLinks(True)

        layout.addWidget(self.author)
        layout.addWidget(self.title)
        layout.addWidget(self.description)
        layout.addWidget(self.link)

# Subclass QMainWindow to customize the application's main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("News App")

        centralLayout = QVBoxLayout()
        centralPanel = QWidget()
        centralPanel.setLayout(centralLayout)

        topLayout = QHBoxLayout()
        topPanel = QWidget()
        topPanel.setLayout(topLayout)
        centralLayout.addWidget(topPanel)

        bottomLayout = QVBoxLayout()
        bottomPanel = QWidget()
        bottomPanel.setLayout(bottomLayout)
        centralLayout.addWidget(bottomPanel)

        self.countrySelection = QComboBox()
        self.countrySelection.addItems(list(COUNTRIES.keys()))
        self.countrySelection.setCurrentIndex(50)
        self.button = QPushButton("Load sources")
        self.button.clicked.connect(self.clicked)
        topLayout.addWidget(self.countrySelection)
        topLayout.addWidget(self.button)

        scrollArea = QScrollArea()
        scrollArea.setWidgetResizable(True)
        bottomLayout.addWidget(scrollArea)
        container = QWidget()
        self.newsItems = QVBoxLayout(container)
        #self.newsItems.addStretch()
        scrollArea.setWidget(container)

        # this as the method name implies, sets the window to be a fixed size meaning you cannot resize it
        # QSize is used that accepts a width and height in this case it's in pixels
        self.setBaseSize(QSize(400, 300))

        self.setCentralWidget(centralPanel)

    # Every time the button is clicked it fetches the data, clears the previous data in the widget and adds the new data
    def clicked(self):
        data = fetch(country=COUNTRIES[self.countrySelection.currentText()])
        self.clearNews()
        for i in range(len(data)):
            self.newsItems.addWidget(NewsEntry(data[i]["author"], data[i]["title"], data[i]["description"], data[i]["url"]))

    # Clears the data that was previously in the widget
    def clearNews(self):
        while self.newsItems.count() > 0:
            cur = self.newsItems.takeAt(0)
            if cur.widget() != None:
                cur.widget().deleteLater()

# Helper function that fetches from the api endpoint (?) and returns the data and writes to the useless cache file
def fetch(url: str = "https://api.apilayer.net/mediastack/v1/news", country: str = "us"):
    global cache
    params = {
            "access_key": os.getenv("API_KEY"),
            "countries": country,
            "limit": "100",
            "offset": "0",
            }
    r = httpx.get(url, params=params)
    with open(CACHE_FILE, "w") as f:
        dump(r.json(), f, indent = 2)
    with open(CACHE_FILE, "r") as f:
        cache = load(f)
    ls = list(cache["data"])
    return ls

# Main function that runs along with the code snippet under the imports every time this python script is called
def main():
    load_dotenv()

    app = QApplication([])
    window = MainWindow()
    window.show()

    app.exec()

# Good coding practice or something (when imported to another python file this file does not run or somthing like that)
if __name__ == "__main__":
    main()
