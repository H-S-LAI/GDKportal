"""打開每個 Streamlit 網站；如果在睡眠中，就按「Yes, get this app back up!」把它叫醒。"""
import sys
from playwright.sync_api import sync_playwright

URLS = [
    "https://gdkport.streamlit.app/",          # 新版一站式
    "https://reportgoodingk.streamlit.app/",   # 舊版日報表（備用）
    "https://goodinksales.streamlit.app/",     # 舊版日銷量表（備用）
    "https://gdkdistribution.streamlit.app/",  # 舊版配貨系統（備用）
]

failed = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    for url in URLS:
        page = browser.new_page()
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60_000)
            page.wait_for_timeout(8_000)
            btn = page.get_by_role("button", name="get this app back up")
            if btn.count() > 0:
                btn.first.click()
                print(f"{url}: 睡著了，已按喚醒")
                page.wait_for_timeout(60_000)  # 等它開機
            else:
                print(f"{url}: 醒著")
        except Exception as e:
            print(f"{url}: 失敗 {e}")
            failed.append(url)
        finally:
            page.close()
    browser.close()

sys.exit(1 if failed else 0)
