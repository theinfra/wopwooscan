import re, json, logging, logging.config
from random import randint
from time import sleep
from sys import argv, exit
from os import makedirs, getcwd, path, remove, rename
from bs4 import BeautifulSoup
from requests import get
from urllib import parse

import wws.logging as wl
from wws.scan import wws_getter as g

from wws.logging.Configuration import dict_config
logging.config.dictConfig(dict_config)

#user_agent = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/35.0.1916.47 Safari/537.36"
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:152.0) Gecko/20100101 Firefox/152.0"

def sleeprand():
    sleep(randint(1, 1000)*0.001)

if len(argv) < 2:
    wl.error("Missing argument DOMAIN. Usage 'python main.py https://example.com'")
    exit()

def link_is_preload(tag):
    return tag.name == 'link' and tag.has_attr('rel') and tag.attrs['rel'] == 'preload' and tag.has_attr('as') and tag.attrs['as'] == 'image'

domain = argv[1]
wl.success(f"******************* Executing for {domain} **********************************")
domain_root = getcwd()+'/downloads/'+parse.urlsplit(domain)[1]
if len(argv) > 2:
    sitemap_filename = argv[2]
else:
    sitemap_filename = 'sitemap.xml'

wl.debug(f"Try to locate {domain_root+'/'+sitemap_filename}")
if path.exists(domain_root+'/'+sitemap_filename):
    sitemap = open(domain_root+'/'+sitemap_filename, 'r', encoding="utf-8").read()
    wl.info(f'read from {sitemap_filename}')
else:
    wl.debug(f"obtain {sitemap_filename} from {domain}")
    result = g(f"{domain}/{sitemap_filename}", headers={'accept': 'application/xml'})
    sitemap = result.content
    with open(domain_root+'/'+sitemap_filename, 'w', encoding="utf-8") as f:
        try:
            f.write(sitemap.decode('utf-8'))
        except Exception as e:
            wl.error(f"Error writing file: {e}")
            remove(f)
            exit()
    sleeprand()
soup = BeautifulSoup(sitemap, features="xml")

urls = soup.find_all('url')
wl.info(f"process {len(urls)} urls")

i = 1
for u in urls:
    product_url = u.loc.contents[0]
    url_split = parse.urlsplit(product_url)
    wl.info(f"{i} {product_url}")
    i+=1

    product_dir = domain_root + url_split[2]
    wl.debug(f"check {product_dir}")
    if not path.exists(product_dir):
        makedirs(product_dir, exist_ok=True)

    product_html = product_dir + 'page.html'
    if path.exists(product_html):
        wl.debug(f"read from file {url_split[2]}")
        product_page = open(product_html, "r", encoding='utf-8')
    else:
        try:
            product_page = g(product_url, headers={'accept': 'application/html'})
        except Exception as e:
            wl.error(f"Error: {e}")
            continue
        wl.info(f"write to file {product_html}")
        with open(product_html, "w", encoding="utf-8") as f:
            f.write(product_page.content.decode('utf-8'))
        product_page = product_page.content
    product_soup = BeautifulSoup(product_page, features="xml")

    images_filename = product_dir+'images.json'
    images_file = open(images_filename, "w")
    if(path.exists(images_filename)):
        wl.debug(f"skip image file exists {images_filename}")
        continue

    wl.debug(f"find images in {images_filename}")
    images = product_soup.find_all('img', class_=re.compile("woocommerce"))
    thumbs = []
    for image in images:
    #    d({'img': image.attrs['data-src'], 'classes': image['class'].split(' ')})
        thumbs.append(image.attrs['data-src'])
    preloads = product_soup.find_all(link_is_preload)

    preloads = []
    for preload in preloads:
        wl.debug(f"preload {preload.attrs['rel']} href {preload.attrs['href']}")
        preloads.append(preload.attrs['href'])

    images_file.write(json.dumps({
        'thumbs': thumbs,
        'preloads': preloads
    }))
    images_file.close()
    sleeprand()

wl.success('Finished scanning')