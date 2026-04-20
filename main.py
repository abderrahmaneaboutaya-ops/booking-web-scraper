import sys
from bs4 import BeautifulSoup
import time
import asyncio
from playwright.async_api import async_playwright
from PyQt6.QtWidgets import QApplication,QMainWindow,QCalendarWidget,QVBoxLayout,QWidget,QLabel,QLineEdit,QPushButton,QProgressBar
from PyQt6.QtCore import  Qt,QDate,QObject,pyqtSignal,QThread,QSize
from PyQt6.QtGui import QPixmap,QTextCharFormat,QMovie

class Worker(QObject):
    loaded=pyqtSignal(str)
    finished = pyqtSignal()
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
            self.finished.emit()

    def run(self):
         asyncio.run(self.main())



class Window(QMainWindow):
    glob = pyqtSignal(str,str,str)
    def __init__(self):
        super().__init__()
        self.loading=QMovie("Spinner.GIF")
        self.scraping=QMovie('Gear.GIF')
        self.setWindowTitle("Hotels's Scraper.. ")
        self.setGeometry(300,300,300,300)
        self.note=QLabel("Welcome! We're glad to have you here—enjoy your experience 🚀")
        self.note.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Enter the city...")
        self.btn_calender=QPushButton('check in / check out')
        self.dates_label=QLabel('Check-in: ________  |  Check-out: ________  ')
        self.dates_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scrap_btn=QPushButton("Star Scraping....")
        self.scrap_btn.setEnabled(False)
        self.layout1=QVBoxLayout()
        self.layout2=QVBoxLayout()
        self.progress_bar=QProgressBar()
        self.layout2.addWidget(self.input_field)
        self.layout2.addWidget(self.btn_calender)
        self.layout2.addWidget(self.dates_label)
        self.layout2.addWidget(self.scrap_btn)
        self.layout1.addWidget(self.note)
        self.layout1.addLayout(self.layout2)
        container=QWidget()
        container.setLayout(self.layout1)
        self.setCentralWidget(container)
        self.my_calendar=My_calendar()
        self.btn_calender.clicked.connect(self.my_calendar.show)
        self.my_calendar.extr.connect(self.handle_dates)
        self.input_field.editingFinished.connect(lambda:self.scrap_btn.setEnabled(True))
        self.scrap_btn.clicked.connect(self.run)
      

        
        
    def handle_dates(self, date1,date2):
            self.dates_label.setText(f"Check-in: {date1}  |  Check-out: {date2} ")
            self.checkin = date1
            self.checkout = date2


    
    def Aggregation(self):
      self.city = self.input_field.text()  # ✅
      self.glob.emit(self.city,self.checkin,self.checkout)


    def run(self):
          self.city = self.input_field.text() 
          self.note.setMovie(self.loading)
        #   self.note.setMovie(self.scraping)
          self.loading.start()
          self.thread=QThread()
          self.worker=Worker( self.city,self.checkin,self.checkout)

          self.worker.moveToThread(self.thread)
          print(self.city)
          print(self.checkin,self.checkout)
          self.thread.start()

          self.thread.started.connect(self.worker.run)

          

          self.worker.finished.connect(self.thread.quit)
          self.worker.finished.connect(self.worker.deleteLater)
          self.thread.finished.connect(self.thread.deleteLater)
          self.worker.loaded.connect(self.note.setText)

        
          
    

class My_calendar(QCalendarWidget):

    extr = pyqtSignal(str,str)

    def __init__(self):
        super().__init__()

        self.dates = []

        self.selectionChanged.connect(self.ectraction)

    def ectraction(self):
        date = self.selectedDate()
        self.setDateTextFormat(QDate(), QTextCharFormat())

        if len(self.dates) < 2:
            self.dates.append(date)

        if len(self.dates) == 2:
            start = self.dates[0]
            end = self.dates[1]

            # ترتيب التواريخ (باش ما يكونش مشكل)
            if start > end:
                start, end = end, start

            # highlight range
            self.highlight_range(start, end)

            # emit
            self.extr.emit(
                start.toString("yyyy-MM-dd"),
                end.toString("yyyy-MM-dd")
            )

            # reset
            self.dates = []
          

    def highlight_range(self, start_date, end_date):
        self.setDateTextFormat(QDate(), QTextCharFormat())

        fmt = QTextCharFormat()
        fmt.setBackground(Qt.GlobalColor.black)

        current = start_date

        while current <= end_date:
            self.setDateTextFormat(current, fmt)
            current = current.addDays(1)
           

app=QApplication(sys.argv)
window=Window()
window.show()

sys.exit(app.exec())
