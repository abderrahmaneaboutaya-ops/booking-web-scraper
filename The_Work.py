from bs4 import BeautifulSoup
import asyncio
from playwright.async_api import async_playwright
from PyQt6.QtCore import  QObject,pyqtSignal
import pandas as pd

class Worker(QObject):
    loaded=pyqtSignal(str)
    finished = pyqtSignal()
    send_data=pyqtSignal(object)
    def __init__(self,city, date_check_in,date_check_out):
        super().__init__()
        self.city=city
        self.date_check_in=date_check_in 
        self.date_check_out=date_check_out
               


    async def main(self):
        
            async with async_playwright() as pw:

                browser = await pw.chromium.launch(headless=False)
                context=await  browser.new_context()
                page = await context.new_page()

                # منع تحميل الصور لتسريع الصفحة
                await page.route("**/*.{png,jpg,jpeg,webp}", lambda route: route.abort())

                await page.goto("https://www.booking.com/")
                await page.wait_for_load_state("load")
                # await asyncio.sleep(30000)

                # إغلاق نافذة الكوكيز إن وجدت
                x_bnt = page.locator('button[aria-label="Dismiss sign-in info."]')
                await x_bnt.wait_for(state="visible", timeout=10000)
                if await x_bnt.is_visible():
                    await x_bnt.click()

                # البحث عن المكان
                search = page.get_by_placeholder("Where are you going?")
                await search.fill(self.city)

                searchbox_dates = page.locator('button[data-testid="searchbox-dates-container"]')
                await searchbox_dates.click()

                print("done")
                await page.mouse.wheel(0, 300)

                Next_mbt = page.locator('button[aria-label="Next month"]')
            


                while True:
                    check_in = page.locator(f'span[data-date="{self.date_check_in}"]')
                    if await check_in.is_visible():
                        await check_in.click()
                        break
                    else:
                        await Next_mbt.click()

                while True:
                    check_out = page.locator(f'span[data-date="{self.date_check_out}"]')
                    if await check_out.is_visible():
                        await check_out.click()
                        break
                    else:
                        await Next_mbt.click()

                await page.get_by_role("button", name="Search").click()
                await page.wait_for_load_state("load")

                # عرض النتائج Grid
                grid = page.get_by_label("Grid")
                if await grid.count() > 0:
                    await grid.first.click()

                Try = 0
                prev_count = 0
                all_data = []

                while True:
                    hotels = page.locator('div[data-testid="property-card-container"]')
                    load_more = page.get_by_role("button", name="Load more results")

                    current_count = await hotels.count()

                    print("Hotels loaded:", current_count)
                    self.loaded.emit("Loading "+str(current_count)+" hotels")


                    if await load_more.count() > 0:
                        await load_more.click()

                    elif current_count == prev_count:
                        Try += 1
                        if Try == 4:
                            break
                    else:
                        Try = 0

                    prev_count = current_count

                    await page.mouse.wheel(0, 8000)
                    await page.wait_for_timeout(500)

                html = await page.content()
                await browser.close()
            soup = BeautifulSoup(html, "html.parser")
            hotels = soup.select('div[data-testid="property-card-container"]')

            total = len(hotels)

            for  hotel in hotels:
                # الاسم
                name_el = hotel.select_one('[data-testid="title"]')
                name = name_el.get_text(strip=True) if name_el else "N/D"

                # التقييم
                review_el = hotel.select_one('[data-testid="review-score"]')
                review_score = review_el.get_text(strip=True) if review_el else "N/D"

                # المسافة من المركز
                center_el = hotel.select_one('[data-testid="distance"]')
                distance_center = center_el.get_text(strip=True) if center_el else "N/D"

                # المسافة من الشاطئ
                beach_el = hotel.select_one('span.fff1944c52.d4d73793a3')
                distance_beach = beach_el.get_text(strip=True) if beach_el else "N/D"

                # السعر
                price_el = hotel.select_one('[data-testid="price-and-discounted-price"]')
                price = price_el.get_text(strip=True) if price_el else "N/D"

                all_data.append({
                    "name": name,
                    "review_score": review_score,
                    "distance_center": distance_center,
                    "distance_beach": distance_beach,
                    "price": price
                })
                self.df=pd.DataFrame(all_data)
            self.finished.emit()
            self.send_data.emit(self.df)



    def run(self):
         asyncio.run(self.main())