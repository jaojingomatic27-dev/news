import requests
from datetime import datetime
import os
import re
import html

# 创建目录（输出到项目 data/ 目录）
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_DIR, 'data')
os.makedirs(DATA_DIR, exist_ok=True)

# 抓取 RSS
url = 'https://www.finanzen.net/rss/news'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
response = requests.get(url, headers=headers, timeout=30)
response.encoding = 'utf-8'

xml_data = response.text

# 解析新闻条目
items = []
item_regex = re.compile(r'<item>(.*?)</item>', re.DOTALL)
title_regex = re.compile(r'<title>(.*?)</title>', re.DOTALL)
link_regex = re.compile(r'<link>(.*?)</link>', re.DOTALL)
pubDate_regex = re.compile(r'<pubDate>(.*?)</pubDate>', re.DOTALL)
description_regex = re.compile(r'<description>(.*?)</description>', re.DOTALL)

def clean_text(text):
    """清理 CDATA 和 HTML 标签"""
    text = re.sub(r'<!\[CDATA\[(.*?)\]\]>', r'\1', text, flags=re.DOTALL)
    text = html.unescape(text)
    text = re.sub(r'<[^>]+>', '', text)
    return text.strip()

for match in item_regex.findall(xml_data):
    title = clean_text(title_regex.search(match).group(1)) if title_regex.search(match) else ''
    link = clean_text(link_regex.search(match).group(1)) if link_regex.search(match) else ''
    pubDate = clean_text(pubDate_regex.search(match).group(1)) if pubDate_regex.search(match) else ''
    description = clean_text(description_regex.search(match).group(1)) if description_regex.search(match) else ''
    
    if title and link:
        items.append({
            'title': title,
            'link': link,
            'pubDate': pubDate,
            'description': description
        })

# 生成格式化文本
now = datetime.now().astimezone()
date_str = now.strftime('%A, %d. %B %Y um %H:%M')

text = f'=== Finanzen.net News - {date_str} ===\n\n'
text += f'Quelle: {url}\n'
text += f'Anzahl Nachrichten: {len(items)}\n'
text += '=' * 50 + '\n\n'

for i, item in enumerate(items[:10], 1):
    text += f'[{i}] {item["title"]}\n'
    if item['pubDate']:
        text += f'    Datum: {item["pubDate"]}\n'
    if item['description']:
        desc = item['description'][:200]
        text += f'    {desc}{"..." if len(item["description"]) > 200 else ""}\n'
    text += f'    Link: {item["link"]}\n\n'

# 保存文件
filename = f'finanzen_news_{now.strftime("%Y%m%d_%H%M")}.txt'
filepath = os.path.join(DATA_DIR, filename)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(text)

print(f'✓ 已保存: {filepath}')
print(f'✓ 共抓取 {len(items)} 条新闻')