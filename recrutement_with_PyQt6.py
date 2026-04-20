import sys
import pandas as pd
from playwright.async_api import async_playwright
import asyncio
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QObject, Qt, QAbstractTableModel, QThread, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton,
    QWidget, QTableView, QVBoxLayout,
    QProgressBar, QFileDialog
)

semaphore = asyncio.Semaphore(5)


class Worker(QObject):
    finished = pyqtSignal(object)
    progress = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self.x = 0
        self.total_pages = 123

    async def scrape_page(self, context, page_number):
        async with semaphore:
            page = await context.new_page()

            await page.goto(
                f"https://www.emploi-public.ma/fr/concours-liste?page={page_number}"
            )

            await page.wait_for_selector("div.s-item")

            data = []

            items = page.locator("div.s-item:visible")
            count = await items.count()

            for i in range(count):
                item = items.nth(i)

                concours = await item.locator(".card-title").inner_text()
                organisatrice = await item.locator(".card-text").inner_text()
                nbre_postes = await item.locator(
                    ".card-footer div:nth-child(1)"
                ).inner_text()

                limite_locator = item.locator(".card-footer div:nth-child(2)")
                limite = await limite_locator.inner_text() if await limite_locator.count() > 0 else "Not specified"

                date_locator = item.locator(".card-footer div:nth-child(3)")
                date_concours = await date_locator.inner_text() if await date_locator.count() > 0 else "Not specified"

                data.append({
                    "Concours": concours,
                    "Organisatrice": organisatrice,
                    "Nbre postes": nbre_postes,
                    "Date du concours": date_concours,
                    "Limite de dépôt": limite,
                })

            print(f"page {page_number} scraped")

            await page.close()

            self.x += 1
            progress_value = int((self.x / self.total_pages) * 100)
            self.progress.emit(progress_value)

            return data

    async def main(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context()

            tasks = [
                self.scrape_page(context, i)
                for i in range(1, self.total_pages + 1)
            ]

            results = await asyncio.gather(*tasks)

            await browser.close()

            data_list = [item for sublist in results for item in sublist]
            df = pd.DataFrame(data_list)

            self.finished.emit(df)

    def run(self):
        asyncio.run(self.main())


class TableModel(QAbstractTableModel):
    def __init__(self, data):
        super().__init__()
        self._data = data

    def rowCount(self, parent=None):
        return self._data.shape[0]

    def columnCount(self, parent=None):
        return self._data.shape[1]

    def data(self, index, role):
        if role == Qt.ItemDataRole.DisplayRole:
            value = self._data.iloc[index.row(), index.column()]
            return str(value)

    def headerData(self, section, orientation, role):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                return str(self._data.columns[section])
            if orientation == Qt.Orientation.Vertical:
                return str(self._data.index[section])


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Scraper App")

        self.button = QPushButton("Start Scraping",icon=QIcon('scraper.ico'))
        self.save_button = QPushButton("Save to csv",icon=QIcon('export-csv.ico'))
        self.save_button.setEnabled(False)

        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)

        self.layout = QVBoxLayout()
        self.layout.addWidget(self.button)
        self.layout.addWidget(self.save_button)
        self.layout.addWidget(self.progress_bar)

        self.container = QWidget()
        self.container.setLayout(self.layout)
        self.setCentralWidget(self.container)

        self.button.clicked.connect(self.run)
        self.save_button.clicked.connect(self.save_data)

    def run(self):
        self.thread = QThread()
        self.worker = Worker()

        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)
        self.worker.progress.connect(self.update_progress)
        self.worker.finished.connect(self.display_result)

        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)

        self.button.setEnabled(False)
        self.thread.finished.connect(lambda: self.button.setEnabled(True))

        self.thread.start()

    def update_progress(self, value):
        self.progress_bar.setValue(value)

    def display_result(self, df):
        self.df = df  # تخزين البيانات

        self.model = TableModel(df)
        self.view = QTableView()
        self.view.setModel(self.model)

        self.layout.addWidget(self.view)

        self.save_button.setEnabled(True)

    def save_data(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save File",
            "",
            "Excel Files (*.xlsx);;CSV Files (*.csv)"
        )

        if file_path:
            if file_path.endswith(".csv"):
                self.df.to_csv(file_path, index=False)
            else:
                if not file_path.endswith(".xlsx"):
                    file_path += ".xlsx"
                self.df.to_excel(file_path, index=False)

            print("File saved:", file_path)


app = QApplication(sys.argv)
window = MyWindow()
window.show()
app.exec()