from pathlib import Path


file = list(Path("/insta_scrapper").rglob('.json'))

print(file)