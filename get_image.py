import urllib.request
import re
try:
    req = urllib.request.Request('https://unsplash.com/s/photos/india-ngo', headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req).read().decode('utf-8')
    # Find image urls
    urls = re.findall(r'https://images.unsplash.com/photo-[a-zA-Z0-9-]+[^"]+', html)
    for u in urls[:5]:
        print(u)
except Exception as e:
    print(e)
