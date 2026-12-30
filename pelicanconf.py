AUTHOR = 'Ashwin S'
SITENAME = 'Ashwin'
SITETITLE = 'Ashwin'
SITESUBTITLE = 'AI & GenAI Builder'
# Home page hero
SITE_MONOGRAM = 'AS'
HERO_BADGE = 'Welcome to my Tech Blog'
HERO_TAGLINE = 'GenAI, LLMs, Python, Azure & Agentic AI notes.'
HERO_TEXT = 'Explore my technical notes, tutorials and insights on GenAI, LLMs, Python, Azure and more...'
HERO_BOOKS = ('Python', 'LLMs', 'Azure', 'RAG', 'AI Agents')
SITEURL = ""
PATH = "content"
TIMEZONE = 'Asia/Kolkata'
DEFAULT_LANG = 'en'
THEME = 'theme'

# Disable URL hash fragments in article links
DISABLE_URL_HASH = True

# Copyright
COPYRIGHT_YEAR = 2026
COPYRIGHT_NAME = 'Ashwin S'

# Syntax highlighting (the theme is dark only)
PYGMENTS_STYLE = 'native'

# Search page is rendered from the theme (client-side search)
DIRECT_TEMPLATES = ['index', 'tags', 'categories', 'authors', 'archives', 'search']
SEARCH_SAVE_AS = 'search.html'
# Static files
STATIC_PATHS = ['images']
SITELOGO = '/images/ashwins.jpeg'

# Feed generation is usually not desired when developing1
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Pages
DISPLAY_PAGES_ON_MENU = True

# Social widget
SOCIAL = (
    ("github", "https://github.com/ashwinsuresh-ngr"),
    ("linkedin", "https://www.linkedin.com/in/ashwin-s-214a87302/"),
    ("rss", "https://articlevil.substack.com/"),
    ("python", "https://ashwinsuresh-ngr.github.io/pynotes/"),
)

DEFAULT_PAGINATION = 20

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True
