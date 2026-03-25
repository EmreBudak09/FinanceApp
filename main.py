import sys
import pyodbc
from datetime import datetime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QMessageBox, QWidget, QVBoxLayout,
    QHBoxLayout, QLabel, QPushButton, QLineEdit, QRadioButton,
    QButtonGroup, QTableWidget, QTableWidgetItem, QHeaderView,
    QTabWidget, QComboBox, QDialog, QFormLayout, QDialogButtonBox,
    QFrame, QSizePolicy, QSpacerItem, QGridLayout, QScrollArea
)
from PyQt5.QtChart import (
    QChart, QChartView, QPieSeries, QBarSeries, QBarSet,
    QBarCategoryAxis, QValueAxis, QLineSeries
)
from PyQt5.QtGui import QPainter, QColor, QFont, QIcon, QPalette, QBrush
from PyQt5.QtCore import Qt, QSize

# ───────────────────────────── TEMALAR ──────────────────────────────

DARK_THEME = """
QMainWindow, QWidget#centralWidget {
    background-color: #1a1d2e;
}
QWidget {
    background-color: #1a1d2e;
    color: #e8eaf6;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13px;
}
QTabWidget::pane {
    border: 1px solid #2d3154;
    border-radius: 8px;
    background-color: #1f2235;
}
QTabBar::tab {
    background-color: #252840;
    color: #9a9dc0;
    padding: 10px 22px;
    border-radius: 6px 6px 0 0;
    margin-right: 2px;
    font-weight: 500;
}
QTabBar::tab:selected {
    background-color: #3d5afe;
    color: #ffffff;
}
QTabBar::tab:hover:!selected {
    background-color: #2d3154;
    color: #e8eaf6;
}
QPushButton {
    background-color: #3d5afe;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: 600;
    font-size: 13px;
}
QPushButton:hover {
    background-color: #5c6bc0;
}
QPushButton:pressed {
    background-color: #283593;
}
QPushButton:disabled {
    background-color: #2d3154;
    color: #555980;
}
QPushButton#btn_danger {
    background-color: #c62828;
}
QPushButton#btn_danger:hover {
    background-color: #ef5350;
}
QPushButton#btn_warning {
    background-color: #e65100;
}
QPushButton#btn_warning:hover {
    background-color: #ff7043;
}
QPushButton#btn_success {
    background-color: #2e7d32;
}
QPushButton#btn_success:hover {
    background-color: #43a047;
}
QPushButton#btn_theme {
    background-color: #37474f;
    padding: 6px 14px;
    font-size: 12px;
}
QPushButton#btn_theme:hover {
    background-color: #546e7a;
}
QLineEdit {
    background-color: #252840;
    border: 1px solid #3d4270;
    border-radius: 8px;
    padding: 9px 14px;
    color: #e8eaf6;
    font-size: 13px;
}
QLineEdit:focus {
    border: 1px solid #3d5afe;
}
QRadioButton {
    color: #b0b3d6;
    spacing: 8px;
    padding: 6px;
}
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border-radius: 8px;
    border: 2px solid #3d4270;
    background-color: #252840;
}
QRadioButton::indicator:checked {
    background-color: #3d5afe;
    border: 2px solid #3d5afe;
}
QRadioButton:hover {
    color: #e8eaf6;
}
QTableWidget {
    background-color: #1f2235;
    alternate-background-color: #252840;
    border: 1px solid #2d3154;
    border-radius: 8px;
    gridline-color: #2d3154;
    color: #e8eaf6;
}
QTableWidget::item {
    padding: 8px 12px;
}
QTableWidget::item:selected {
    background-color: #3d5afe;
    color: white;
}
QHeaderView::section {
    background-color: #252840;
    color: #9a9dc0;
    padding: 10px 12px;
    border: none;
    border-bottom: 2px solid #3d5afe;
    font-weight: 600;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
QComboBox {
    background-color: #252840;
    border: 1px solid #3d4270;
    border-radius: 8px;
    padding: 9px 14px;
    color: #e8eaf6;
    min-width: 140px;
}
QComboBox:focus {
    border: 1px solid #3d5afe;
}
QComboBox::drop-down {
    border: none;
    padding-right: 10px;
}
QComboBox QAbstractItemView {
    background-color: #252840;
    border: 1px solid #3d4270;
    color: #e8eaf6;
    selection-background-color: #3d5afe;
}
QLabel#lbl_title_main {
    font-size: 22px;
    font-weight: 700;
    color: #e8eaf6;
    letter-spacing: 1px;
}
QLabel#lbl_user_badge {
    background-color: #1a237e;
    color: #7986cb;
    border-radius: 12px;
    padding: 4px 14px;
    font-size: 12px;
    font-weight: 600;
}
QLabel#lbl_stat {
    background-color: #252840;
    border: 1px solid #2d3154;
    border-radius: 10px;
    padding: 14px;
}
QFrame#separator {
    background-color: #2d3154;
    max-height: 1px;
}
QScrollBar:vertical {
    background: #1a1d2e;
    width: 8px;
    border-radius: 4px;
}
QScrollBar::handle:vertical {
    background: #3d4270;
    border-radius: 4px;
    min-height: 20px;
}
QScrollBar::handle:vertical:hover {
    background: #3d5afe;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
"""

LIGHT_THEME = """
QMainWindow, QWidget#centralWidget {
    background-color: #f5f6fa;
}
QWidget {
    background-color: #f5f6fa;
    color: #1a1d2e;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13px;
}
QTabWidget::pane {
    border: 1px solid #dce1f0;
    border-radius: 8px;
    background-color: #ffffff;
}
QTabBar::tab {
    background-color: #eef0f8;
    color: #6b6f8a;
    padding: 10px 22px;
    border-radius: 6px 6px 0 0;
    margin-right: 2px;
    font-weight: 500;
}
QTabBar::tab:selected {
    background-color: #3d5afe;
    color: #ffffff;
}
QTabBar::tab:hover:!selected {
    background-color: #dce1f0;
    color: #1a1d2e;
}
QPushButton {
    background-color: #3d5afe;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: 600;
    font-size: 13px;
}
QPushButton:hover {
    background-color: #5c6bc0;
}
QPushButton:pressed {
    background-color: #283593;
}
QPushButton:disabled {
    background-color: #dce1f0;
    color: #a0a4c0;
}
QPushButton#btn_danger {
    background-color: #e53935;
}
QPushButton#btn_danger:hover {
    background-color: #ef5350;
}
QPushButton#btn_warning {
    background-color: #f57c00;
}
QPushButton#btn_warning:hover {
    background-color: #ff9800;
}
QPushButton#btn_success {
    background-color: #388e3c;
}
QPushButton#btn_success:hover {
    background-color: #43a047;
}
QPushButton#btn_theme {
    background-color: #90a4ae;
    padding: 6px 14px;
    font-size: 12px;
}
QPushButton#btn_theme:hover {
    background-color: #78909c;
}
QLineEdit {
    background-color: #ffffff;
    border: 1px solid #dce1f0;
    border-radius: 8px;
    padding: 9px 14px;
    color: #1a1d2e;
    font-size: 13px;
}
QLineEdit:focus {
    border: 1px solid #3d5afe;
}
QRadioButton {
    color: #4a4e6a;
    spacing: 8px;
    padding: 6px;
}
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border-radius: 8px;
    border: 2px solid #c5cae9;
    background-color: #ffffff;
}
QRadioButton::indicator:checked {
    background-color: #3d5afe;
    border: 2px solid #3d5afe;
}
QTableWidget {
    background-color: #ffffff;
    alternate-background-color: #f5f6fa;
    border: 1px solid #dce1f0;
    border-radius: 8px;
    gridline-color: #eef0f8;
    color: #1a1d2e;
}
QTableWidget::item {
    padding: 8px 12px;
}
QTableWidget::item:selected {
    background-color: #3d5afe;
    color: white;
}
QHeaderView::section {
    background-color: #eef0f8;
    color: #6b6f8a;
    padding: 10px 12px;
    border: none;
    border-bottom: 2px solid #3d5afe;
    font-weight: 600;
    font-size: 12px;
}
QComboBox {
    background-color: #ffffff;
    border: 1px solid #dce1f0;
    border-radius: 8px;
    padding: 9px 14px;
    color: #1a1d2e;
    min-width: 140px;
}
QComboBox:focus {
    border: 1px solid #3d5afe;
}
QComboBox::drop-down {
    border: none;
    padding-right: 10px;
}
QComboBox QAbstractItemView {
    background-color: #ffffff;
    border: 1px solid #dce1f0;
    color: #1a1d2e;
    selection-background-color: #3d5afe;
}
QLabel#lbl_title_main {
    font-size: 22px;
    font-weight: 700;
    color: #1a1d2e;
    letter-spacing: 1px;
}
QLabel#lbl_user_badge {
    background-color: #e8eaf6;
    color: #3d5afe;
    border-radius: 12px;
    padding: 4px 14px;
    font-size: 12px;
    font-weight: 600;
}
QLabel#lbl_stat {
    background-color: #ffffff;
    border: 1px solid #dce1f0;
    border-radius: 10px;
    padding: 14px;
}
QFrame#separator {
    background-color: #dce1f0;
    max-height: 1px;
}
QScrollBar:vertical {
    background: #f5f6fa;
    width: 8px;
    border-radius: 4px;
}
QScrollBar::handle:vertical {
    background: #c5cae9;
    border-radius: 4px;
    min-height: 20px;
}
QScrollBar::handle:vertical:hover {
    background: #3d5afe;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
"""

# ───────────────────────── ANA UYGULAMA ─────────────────────────────

class FinanceApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("💰 FinansApp Pro")
        self.setMinimumSize(1000, 700)
        self.resize(1100, 750)

        self.aktif_kullanici_id = None
        self.aktif_kullanici_ad = ""
        self.karanlik_tema = True

        self._arayuz_olustur()
        self.db_hazirla()
        self.tema_uygula()

    # ─────────────────── ARAYÜZ KURULUMU ────────────────────────────

    def _arayuz_olustur(self):
        central = QWidget()
        central.setObjectName("centralWidget")
        self.setCentralWidget(central)
        ana_layout = QVBoxLayout(central)
        ana_layout.setContentsMargins(20, 16, 20, 16)
        ana_layout.setSpacing(12)

        # ── Üst başlık çubuğu ──
        baslik_layout = QHBoxLayout()
        self.lbl_title = QLabel("💰 FinansApp Pro")
        self.lbl_title.setObjectName("lbl_title_main")
        self.lbl_user_badge = QLabel("Giriş yapılmadı")
        self.lbl_user_badge.setObjectName("lbl_user_badge")
        self.btn_tema = QPushButton("🌙 Koyu Tema")
        self.btn_tema.setObjectName("btn_theme")
        self.btn_tema.setFixedWidth(140)
        self.btn_tema.clicked.connect(self.tema_degistir)
        baslik_layout.addWidget(self.lbl_title)
        baslik_layout.addStretch()
        baslik_layout.addWidget(self.lbl_user_badge)
        baslik_layout.addWidget(self.btn_tema)
        ana_layout.addLayout(baslik_layout)

        # Ayraç
        sep = QFrame(); sep.setObjectName("separator"); sep.setFrameShape(QFrame.HLine)
        ana_layout.addWidget(sep)

        # ── Giriş paneli ──
        giris_layout = QHBoxLayout()
        giris_layout.setSpacing(10)
        self.txt_user = QLineEdit(); self.txt_user.setPlaceholderText("👤  Ad Soyad...")
        self.txt_user.setFixedWidth(220)
        self.txt_user.returnPressed.connect(self.kullanici_giris_kontrol)
        self.btn_login = QPushButton("🔑  Giriş Yap")
        self.btn_login.setFixedWidth(130)
        self.btn_login.clicked.connect(self.kullanici_giris_kontrol)
        self.btn_logout = QPushButton("🚪  Çıkış")
        self.btn_logout.setObjectName("btn_danger")
        self.btn_logout.setFixedWidth(90)
        self.btn_logout.setEnabled(False)
        self.btn_logout.clicked.connect(self.cikis_yap)
        giris_layout.addWidget(QLabel("Kullanıcı:"))
        giris_layout.addWidget(self.txt_user)
        giris_layout.addWidget(self.btn_login)
        giris_layout.addWidget(self.btn_logout)
        giris_layout.addStretch()
        ana_layout.addLayout(giris_layout)

        # ── İstatistik kartları ──
        self.stat_layout = QHBoxLayout()
        self.stat_layout.setSpacing(12)
        self.lbl_gelir_stat   = self._stat_kart("💚 Bu Ay Gelir",    "0 TL")
        self.lbl_gider_stat   = self._stat_kart("🔴 Bu Ay Gider",    "0 TL")
        self.lbl_bakiye_stat  = self._stat_kart("💰 Net Bakiye",      "0 TL")
        self.lbl_toplam_stat  = self._stat_kart("📊 Tüm Zamanlar",   "0 TL")
        ana_layout.addLayout(self.stat_layout)

        # ── Sekmeler ──
        self.tabs = QTabWidget()
        ana_layout.addWidget(self.tabs)

        self._sekme_harcama_ekle()
        self._sekme_gecmis()
        self._sekme_grafik()

        self.tabs.setEnabled(False)

    def _stat_kart(self, baslik, deger):
        kart = QLabel()
        kart.setObjectName("lbl_stat")
        kart.setAlignment(Qt.AlignCenter)
        kart.setText(f"<div style='font-size:11px;color:#9a9dc0;margin-bottom:4px'>{baslik}</div>"
                     f"<div style='font-size:20px;font-weight:700'>{deger}</div>")
        kart.setMinimumWidth(180)
        self.stat_layout.addWidget(kart)
        return kart

    def _stat_kart_guncelle(self, kart, baslik, deger, renk="#e8eaf6"):
        kart.setText(f"<div style='font-size:11px;color:#9a9dc0;margin-bottom:4px'>{baslik}</div>"
                     f"<div style='font-size:20px;font-weight:700;color:{renk}'>{deger}</div>")

    # ──────────────── SEKME 1: Harcama / Gelir Ekle ─────────────────

    def _sekme_harcama_ekle(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        # Tutar + Tip
        row1 = QHBoxLayout(); row1.setSpacing(12)
        self.txt_amount = QLineEdit()
        self.txt_amount.setPlaceholderText("💵  Tutar girin (TL)...")
        self.txt_amount.setFixedWidth(200)

        self.combo_tip = QComboBox()
        self.combo_tip.addItems(["💸  Harcama", "💚  Gelir"])
        self.combo_tip.setFixedWidth(150)
        self.combo_tip.currentIndexChanged.connect(self._tip_degisti)

        row1.addWidget(QLabel("Tutar:"))
        row1.addWidget(self.txt_amount)
        row1.addWidget(QLabel("İşlem Tipi:"))
        row1.addWidget(self.combo_tip)
        row1.addStretch()
        layout.addLayout(row1)

        # Kategoriler
        kat_lbl = QLabel("Kategori:")
        kat_lbl.setStyleSheet("font-weight: 600; margin-top: 4px;")
        layout.addWidget(kat_lbl)

        self.kat_group = QButtonGroup(self)
        self.radio_widgets = []
        kategoriler = [
            ("🍔  Beslenme",   "Beslenme"),
            ("🔧  Araç-Gereç", "Araç-Gereç"),
            ("🎉  Eğlence",    "Eğlence"),
            ("💳  Borç",       "Borç"),
            ("⛽  Akaryakıt",  "Akaryakıt"),
            ("🛍️  Alışveriş",  "Alışveriş"),
            ("🏥  Sağlık",     "Sağlık"),
            ("📚  Eğitim",     "Eğitim"),
            ("💰  Maaş",       "Maaş"),
            ("📈  Yatırım",    "Yatırım"),
            ("🎁  Diğer",      "Diğer"),
        ]
        radio_layout = QGridLayout()
        radio_layout.setSpacing(6)
        for i, (etiket, deger) in enumerate(kategoriler):
            rb = QRadioButton(etiket)
            rb.setProperty("kategori", deger)
            self.kat_group.addButton(rb)
            self.radio_widgets.append(rb)
            radio_layout.addWidget(rb, i // 4, i % 4)
        layout.addLayout(radio_layout)

        # Not alanı
        row2 = QHBoxLayout(); row2.setSpacing(10)
        self.txt_not = QLineEdit()
        self.txt_not.setPlaceholderText("📝  Not ekle (isteğe bağlı)...")
        row2.addWidget(QLabel("Not:"))
        row2.addWidget(self.txt_not)
        layout.addLayout(row2)

        # Ekle butonu
        self.btn_add = QPushButton("➕  Kaydet")
        self.btn_add.setObjectName("btn_success")
        self.btn_add.setFixedWidth(160)
        self.btn_add.clicked.connect(self.hareket_ekle)
        layout.addWidget(self.btn_add, alignment=Qt.AlignLeft)
        layout.addStretch()

        self.tabs.addTab(w, "➕  Ekle")

    def _tip_degisti(self, idx):
        # Gelir seçilince gelir kategorilerini öne çıkar
        pass  # UI zaten her iki tip için tüm kategorileri gösteriyor

    # ──────────────── SEKME 2: Geçmiş ───────────────────────────────

    def _sekme_gecmis(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(10)

        # Filtreler
        filtre_layout = QHBoxLayout(); filtre_layout.setSpacing(10)

        self.combo_ay = QComboBox()
        aylar = ["Tüm Aylar"] + [f"{i:02d}. Ay" for i in range(1, 13)]
        self.combo_ay.addItems(aylar)
        self.combo_ay.setCurrentIndex(datetime.now().month)

        self.combo_yil = QComboBox()
        yil = datetime.now().year
        self.combo_yil.addItems([str(y) for y in range(yil - 3, yil + 2)])
        self.combo_yil.setCurrentText(str(yil))

        self.combo_kat_filtre = QComboBox()
        self.combo_kat_filtre.addItems(["Tüm Kategoriler",
            "Beslenme","Araç-Gereç","Eğlence","Borç","Akaryakıt",
            "Alışveriş","Sağlık","Eğitim","Maaş","Yatırım","Diğer"])

        self.combo_tip_filtre = QComboBox()
        self.combo_tip_filtre.addItems(["Tümü", "Harcama", "Gelir"])

        btn_filtrele = QPushButton("🔍  Filtrele")
        btn_filtrele.setFixedWidth(110)
        btn_filtrele.clicked.connect(self.gecmis_listele)

        filtre_layout.addWidget(QLabel("Ay:"));  filtre_layout.addWidget(self.combo_ay)
        filtre_layout.addWidget(QLabel("Yıl:")); filtre_layout.addWidget(self.combo_yil)
        filtre_layout.addWidget(QLabel("Kategori:")); filtre_layout.addWidget(self.combo_kat_filtre)
        filtre_layout.addWidget(QLabel("Tip:")); filtre_layout.addWidget(self.combo_tip_filtre)
        filtre_layout.addWidget(btn_filtrele)
        filtre_layout.addStretch()
        layout.addLayout(filtre_layout)

        # Tablo
        self.tablo = QTableWidget()
        self.tablo.setColumnCount(6)
        self.tablo.setHorizontalHeaderLabels(["ID", "Tip", "Kategori", "Tutar (TL)", "Tarih", "Not"])
        self.tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tablo.horizontalHeader().setSectionResizeMode(0, QHeaderView.Fixed)
        self.tablo.setColumnWidth(0, 50)
        self.tablo.setAlternatingRowColors(True)
        self.tablo.setSelectionBehavior(QTableWidget.SelectRows)
        self.tablo.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tablo.verticalHeader().setVisible(False)
        layout.addWidget(self.tablo)

        # Alt butonlar
        alt_layout = QHBoxLayout(); alt_layout.setSpacing(10)
        self.btn_sil = QPushButton("🗑️  Seçili Kaydı Sil")
        self.btn_sil.setObjectName("btn_danger")
        self.btn_sil.setFixedWidth(180)
        self.btn_sil.clicked.connect(self.kayit_sil)

        self.btn_duzenle = QPushButton("✏️  Düzenle")
        self.btn_duzenle.setObjectName("btn_warning")
        self.btn_duzenle.setFixedWidth(130)
        self.btn_duzenle.clicked.connect(self.kayit_duzenle)

        self.btn_yenile = QPushButton("🔄  Yenile")
        self.btn_yenile.setFixedWidth(110)
        self.btn_yenile.clicked.connect(self.gecmis_listele)

        alt_layout.addWidget(self.btn_sil)
        alt_layout.addWidget(self.btn_duzenle)
        alt_layout.addWidget(self.btn_yenile)
        alt_layout.addStretch()
        layout.addLayout(alt_layout)

        self.tabs.addTab(w, "📋  Geçmiş")

    # ──────────────── SEKME 3: Grafikler ────────────────────────────

    def _sekme_grafik(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Grafik kontrolleri
        ctrl = QHBoxLayout(); ctrl.setSpacing(10)

        self.combo_grafik_ay = QComboBox()
        self.combo_grafik_ay.addItems(["Tüm Aylar"] + [f"{i:02d}. Ay" for i in range(1, 13)])
        self.combo_grafik_ay.setCurrentIndex(datetime.now().month)

        self.combo_grafik_yil = QComboBox()
        yil = datetime.now().year
        self.combo_grafik_yil.addItems([str(y) for y in range(yil - 3, yil + 2)])
        self.combo_grafik_yil.setCurrentText(str(yil))

        self.combo_grafik_tip = QComboBox()
        self.combo_grafik_tip.addItems(["🥧  Pasta Grafiği", "📊  Bar Grafiği", "📈  Aylık Trend"])

        btn_grafik = QPushButton("📊  Grafiği Oluştur")
        btn_grafik.setFixedWidth(160)
        btn_grafik.clicked.connect(self.grafik_olustur)

        ctrl.addWidget(QLabel("Ay:")); ctrl.addWidget(self.combo_grafik_ay)
        ctrl.addWidget(QLabel("Yıl:")); ctrl.addWidget(self.combo_grafik_yil)
        ctrl.addWidget(QLabel("Grafik:")); ctrl.addWidget(self.combo_grafik_tip)
        ctrl.addWidget(btn_grafik)
        ctrl.addStretch()
        layout.addLayout(ctrl)

        self.chart_view = QChartView()
        self.chart_view.setRenderHint(QPainter.Antialiasing)
        layout.addWidget(self.chart_view)

        self.tabs.addTab(w, "📊  Grafikler")

    # ─────────────────── VERİTABANI ─────────────────────────────────

    def db_hazirla(self):
        try:
            conn_str = (
                "Driver={ODBC Driver 17 for SQL Server};"
                "Server=DESKTOP-TMSN901\\SQLEXPRESS;"
                "Database=FinansDB;"
                "Trusted_Connection=yes;"
            )
            self.conn   = pyodbc.connect(conn_str)
            self.cursor = self.conn.cursor()

            self.cursor.execute("""
                IF NOT EXISTS (SELECT * FROM sys.tables WHERE name='kullanicilar')
                CREATE TABLE kullanicilar (
                    id INT PRIMARY KEY IDENTITY(1,1),
                    ad_soyad NVARCHAR(100) UNIQUE
                )
            """)
            self.cursor.execute("""
                IF NOT EXISTS (SELECT * FROM sys.tables WHERE name='hareketler')
                CREATE TABLE hareketler (
                    id INT PRIMARY KEY IDENTITY(1,1),
                    kullanici_id INT FOREIGN KEY REFERENCES kullanicilar(id),
                    tip NVARCHAR(20) DEFAULT 'Harcama',
                    kategori NVARCHAR(50),
                    tutar INT,
                    tarih DATE,
                    not_alan NVARCHAR(200)
                )
            """)
            # tip ve not_alan sütunu yoksa ekle (eski DB desteği)
            for sutun, tanim in [("tip", "NVARCHAR(20) DEFAULT 'Harcama'"),
                                  ("not_alan", "NVARCHAR(200)")]:
                try:
                    self.cursor.execute(
                        f"ALTER TABLE hareketler ADD {sutun} {tanim}")
                except:
                    pass
            self.conn.commit()
        except Exception as e:
            QMessageBox.critical(self, "Veritabanı Hatası",
                                 f"SQL Server'a bağlanılamadı:\n{str(e)}")

    # ─────────────────── GİRİŞ / ÇIKIŞ ─────────────────────────────

    def kullanici_giris_kontrol(self):
        ad = self.txt_user.text().strip().upper()
        if not ad:
            QMessageBox.warning(self, "Hata", "Lütfen ad soyad girin!"); return

        self.cursor.execute("SELECT id FROM kullanicilar WHERE ad_soyad=?", (ad,))
        row = self.cursor.fetchone()
        if row:
            self.aktif_kullanici_id = row[0]
            self.aktif_kullanici_ad = ad
        else:
            cevap = QMessageBox.question(self, "Yeni Kayıt",
                f"'{ad}' bulunamadı. Yeni hesap oluşturulsun mu?",
                QMessageBox.Yes | QMessageBox.No)
            if cevap != QMessageBox.Yes: return
            self.cursor.execute("INSERT INTO kullanicilar (ad_soyad) VALUES (?)", (ad,))
            self.conn.commit()
            self.cursor.execute("SELECT id FROM kullanicilar WHERE ad_soyad=?", (ad,))
            self.aktif_kullanici_id = self.cursor.fetchone()[0]
            self.aktif_kullanici_ad = ad

        self.lbl_user_badge.setText(f"👤  {self.aktif_kullanici_ad}")
        self.tabs.setEnabled(True)
        self.btn_logout.setEnabled(True)
        self.btn_login.setEnabled(False)
        self.txt_user.setEnabled(False)
        self.istatistikleri_guncelle()
        self.gecmis_listele()

    def cikis_yap(self):
        self.aktif_kullanici_id = None
        self.aktif_kullanici_ad = ""
        self.lbl_user_badge.setText("Giriş yapılmadı")
        self.txt_user.clear(); self.txt_user.setEnabled(True)
        self.btn_login.setEnabled(True); self.btn_logout.setEnabled(False)
        self.tabs.setEnabled(False)
        self.tablo.setRowCount(0)
        for k in [self.lbl_gelir_stat, self.lbl_gider_stat,
                  self.lbl_bakiye_stat, self.lbl_toplam_stat]:
            k.setText(k.text().split("<div style='font-size:20")[0] +
                      "<div style='font-size:20px;font-weight:700'>0 TL</div>")

    # ─────────────────── HAREKET EKLE ───────────────────────────────

    def hareket_ekle(self):
        tutar_str = self.txt_amount.text().strip()
        secili = next((rb.property("kategori")
                       for rb in self.radio_widgets if rb.isChecked()), None)
        tip = "Gelir" if self.combo_tip.currentIndex() == 1 else "Harcama"
        not_txt = self.txt_not.text().strip()
        tarih = datetime.now().strftime("%Y-%m-%d")

        if not tutar_str.isdigit():
            QMessageBox.warning(self, "Hata", "Geçerli bir tutar girin!"); return
        if not secili:
            QMessageBox.warning(self, "Hata", "Lütfen kategori seçin!"); return

        try:
            self.cursor.execute("""
                INSERT INTO hareketler (kullanici_id, tip, kategori, tutar, tarih, not_alan)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (self.aktif_kullanici_id, tip, secili, int(tutar_str), tarih, not_txt))
            self.conn.commit()
            QMessageBox.information(self, "✅ Başarılı",
                f"{tip} kaydedildi: {secili} — {tutar_str} TL")
            self.txt_amount.clear(); self.txt_not.clear()
            self.kat_group.setExclusive(False)
            for rb in self.radio_widgets: rb.setChecked(False)
            self.kat_group.setExclusive(True)
            self.istatistikleri_guncelle()
            self.gecmis_listele()
        except Exception as e:
            QMessageBox.critical(self, "Hata", f"Kaydedilemedi:\n{e}")

    # ─────────────────── GEÇMİŞ LİSTELE ────────────────────────────

    def gecmis_listele(self):
        if not self.aktif_kullanici_id: return

        ay_idx  = self.combo_ay.currentIndex()
        yil_txt = self.combo_yil.currentText()
        kat     = self.combo_kat_filtre.currentText()
        tip     = self.combo_tip_filtre.currentText()

        sorgu  = "SELECT id, tip, kategori, tutar, tarih, not_alan FROM hareketler WHERE kullanici_id=?"
        params = [self.aktif_kullanici_id]

        if ay_idx > 0:
            sorgu  += " AND MONTH(tarih)=?"; params.append(ay_idx)
        sorgu  += " AND YEAR(tarih)=?"; params.append(int(yil_txt))
        if kat != "Tüm Kategoriler":
            sorgu  += " AND kategori=?"; params.append(kat)
        if tip != "Tümü":
            sorgu  += " AND tip=?"; params.append(tip)
        sorgu  += " ORDER BY tarih DESC"

        self.cursor.execute(sorgu, params)
        rows = self.cursor.fetchall()

        self.tablo.setRowCount(0)
        for row in rows:
            r = self.tablo.rowCount()
            self.tablo.insertRow(r)
            id_item = QTableWidgetItem(str(row[0]))
            id_item.setTextAlignment(Qt.AlignCenter)
            self.tablo.setItem(r, 0, id_item)

            tip_item = QTableWidgetItem(row[1] or "Harcama")
            tip_item.setTextAlignment(Qt.AlignCenter)
            if (row[1] or "Harcama") == "Gelir":
                tip_item.setForeground(QColor("#4caf50"))
            else:
                tip_item.setForeground(QColor("#ef5350"))
            self.tablo.setItem(r, 1, tip_item)
            self.tablo.setItem(r, 2, QTableWidgetItem(row[2] or ""))

            tutar_item = QTableWidgetItem(f"{row[3]:,} TL")
            tutar_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.tablo.setItem(r, 3, tutar_item)

            tarih_item = QTableWidgetItem(str(row[4]))
            tarih_item.setTextAlignment(Qt.AlignCenter)
            self.tablo.setItem(r, 4, tarih_item)
            self.tablo.setItem(r, 5, QTableWidgetItem(row[5] or ""))

    # ─────────────────── KAYIT SİL ──────────────────────────────────

    def kayit_sil(self):
        row = self.tablo.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Uyarı", "Silmek için bir satır seçin."); return
        rec_id = int(self.tablo.item(row, 0).text())
        cevap = QMessageBox.question(self, "Sil",
            f"ID={rec_id} kaydı silinsin mi?", QMessageBox.Yes | QMessageBox.No)
        if cevap != QMessageBox.Yes: return
        self.cursor.execute("DELETE FROM hareketler WHERE id=? AND kullanici_id=?",
                            (rec_id, self.aktif_kullanici_id))
        self.conn.commit()
        self.istatistikleri_guncelle()
        self.gecmis_listele()

    # ─────────────────── KAYIT DÜZENLE ──────────────────────────────

    def kayit_duzenle(self):
        row = self.tablo.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Uyarı", "Düzenlemek için bir satır seçin."); return
        rec_id   = int(self.tablo.item(row, 0).text())
        eski_tip = self.tablo.item(row, 1).text()
        eski_kat = self.tablo.item(row, 2).text()
        eski_tut = self.tablo.item(row, 3).text().replace(",","").replace(" TL","")
        eski_not = self.tablo.item(row, 5).text()

        dlg = QDialog(self)
        dlg.setWindowTitle("✏️  Kaydı Düzenle")
        dlg.setMinimumWidth(360)
        form = QFormLayout(dlg)
        form.setContentsMargins(20, 20, 20, 20)
        form.setSpacing(12)

        e_tip = QComboBox(); e_tip.addItems(["Harcama", "Gelir"])
        e_tip.setCurrentText(eski_tip)
        e_kat = QComboBox()
        e_kat.addItems(["Beslenme","Araç-Gereç","Eğlence","Borç","Akaryakıt",
                        "Alışveriş","Sağlık","Eğitim","Maaş","Yatırım","Diğer"])
        e_kat.setCurrentText(eski_kat)
        e_tut = QLineEdit(eski_tut)
        e_not = QLineEdit(eski_not)

        form.addRow("Tip:", e_tip)
        form.addRow("Kategori:", e_kat)
        form.addRow("Tutar (TL):", e_tut)
        form.addRow("Not:", e_not)

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(dlg.accept)
        btns.rejected.connect(dlg.reject)
        form.addRow(btns)

        dlg.setStyleSheet(DARK_THEME if self.karanlik_tema else LIGHT_THEME)
        if dlg.exec_() != QDialog.Accepted: return

        yeni_tut = e_tut.text().strip()
        if not yeni_tut.isdigit():
            QMessageBox.warning(self, "Hata", "Geçerli tutar girin!"); return

        self.cursor.execute("""
            UPDATE hareketler SET tip=?, kategori=?, tutar=?, not_alan=?
            WHERE id=? AND kullanici_id=?
        """, (e_tip.currentText(), e_kat.currentText(),
              int(yeni_tut), e_not.text().strip(),
              rec_id, self.aktif_kullanici_id))
        self.conn.commit()
        self.istatistikleri_guncelle()
        self.gecmis_listele()

    # ─────────────────── İSTATİSTİKLER ──────────────────────────────

    def istatistikleri_guncelle(self):
        if not self.aktif_kullanici_id: return
        ay  = datetime.now().month
        yil = datetime.now().year

        def q(sorgu, *p):
            self.cursor.execute(sorgu, p)
            r = self.cursor.fetchone()
            return r[0] or 0 if r else 0

        gelir  = q("SELECT SUM(tutar) FROM hareketler WHERE kullanici_id=? AND tip='Gelir' AND MONTH(tarih)=? AND YEAR(tarih)=?",
                   self.aktif_kullanici_id, ay, yil)
        gider  = q("SELECT SUM(tutar) FROM hareketler WHERE kullanici_id=? AND tip='Harcama' AND MONTH(tarih)=? AND YEAR(tarih)=?",
                   self.aktif_kullanici_id, ay, yil)
        toplam_gider = q("SELECT SUM(tutar) FROM hareketler WHERE kullanici_id=? AND tip='Harcama'",
                         self.aktif_kullanici_id)
        bakiye = gelir - gider
        bakiye_renk = "#4caf50" if bakiye >= 0 else "#ef5350"

        self._stat_kart_guncelle(self.lbl_gelir_stat,  "💚 Bu Ay Gelir",  f"{gelir:,} TL",    "#4caf50")
        self._stat_kart_guncelle(self.lbl_gider_stat,  "🔴 Bu Ay Gider",  f"{gider:,} TL",    "#ef5350")
        self._stat_kart_guncelle(self.lbl_bakiye_stat, "💰 Net Bakiye",   f"{bakiye:,} TL",   bakiye_renk)
        self._stat_kart_guncelle(self.lbl_toplam_stat, "📊 Toplam Gider", f"{toplam_gider:,} TL", "#ff9800")

    # ─────────────────── GRAFİKLER ──────────────────────────────────

    def grafik_olustur(self):
        if not self.aktif_kullanici_id: return
        tip_idx = self.combo_grafik_tip.currentIndex()
        if   tip_idx == 0: self._pasta_grafik()
        elif tip_idx == 1: self._bar_grafik()
        else:              self._trend_grafik()

    def _pasta_grafik(self):
        ay_idx = self.combo_grafik_ay.currentIndex()
        yil    = int(self.combo_grafik_yil.currentText())
        params = [self.aktif_kullanici_id, yil]
        sorgu  = "SELECT kategori, SUM(tutar) FROM hareketler WHERE kullanici_id=? AND YEAR(tarih)=? AND tip='Harcama'"
        if ay_idx > 0:
            sorgu += " AND MONTH(tarih)=?"; params.append(ay_idx)
        sorgu += " GROUP BY kategori"
        self.cursor.execute(sorgu, params)
        rows = self.cursor.fetchall()
        if not rows:
            QMessageBox.information(self, "Bilgi", "Bu filtre için veri yok."); return

        series = QPieSeries()
        for kat, toplam in rows:
            series.append(f"{kat}: {toplam:,} TL", toplam)
        for slc in series.slices():
            slc.setLabelVisible(True)

        chart = QChart()
        chart.addSeries(series)
        chart.setTitle(f"Harcama Dağılımı — {self.aktif_kullanici_ad}")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.setBackgroundVisible(False)
        chart.legend().setVisible(True)
        chart.legend().setAlignment(Qt.AlignRight)
        self.chart_view.setChart(chart)

    def _bar_grafik(self):
        ay_idx = self.combo_grafik_ay.currentIndex()
        yil    = int(self.combo_grafik_yil.currentText())
        params = [self.aktif_kullanici_id, yil]
        sorgu  = "SELECT kategori, SUM(tutar) FROM hareketler WHERE kullanici_id=? AND YEAR(tarih)=? AND tip='Harcama'"
        if ay_idx > 0:
            sorgu += " AND MONTH(tarih)=?"; params.append(ay_idx)
        sorgu += " GROUP BY kategori ORDER BY SUM(tutar) DESC"
        self.cursor.execute(sorgu, params)
        rows = self.cursor.fetchall()
        if not rows:
            QMessageBox.information(self, "Bilgi", "Bu filtre için veri yok."); return

        bar_set    = QBarSet("Harcama (TL)")
        kategoriler = []
        for kat, toplam in rows:
            bar_set.append(toplam)
            kategoriler.append(kat)

        series = QBarSeries(); series.append(bar_set)
        chart  = QChart()
        chart.addSeries(series)
        chart.setTitle(f"Kategoriye Göre Harcama — {self.aktif_kullanici_ad}")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.setBackgroundVisible(False)

        axis_x = QBarCategoryAxis(); axis_x.append(kategoriler)
        axis_y = QValueAxis()
        chart.addAxis(axis_x, Qt.AlignBottom)
        chart.addAxis(axis_y, Qt.AlignLeft)
        series.attachAxis(axis_x); series.attachAxis(axis_y)
        chart.legend().setVisible(False)
        self.chart_view.setChart(chart)

    def _trend_grafik(self):
        yil = int(self.combo_grafik_yil.currentText())
        self.cursor.execute("""
            SELECT MONTH(tarih), SUM(CASE WHEN tip='Harcama' THEN tutar ELSE 0 END),
                                 SUM(CASE WHEN tip='Gelir'   THEN tutar ELSE 0 END)
            FROM hareketler WHERE kullanici_id=? AND YEAR(tarih)=?
            GROUP BY MONTH(tarih) ORDER BY MONTH(tarih)
        """, (self.aktif_kullanici_id, yil))
        rows = self.cursor.fetchall()
        if not rows:
            QMessageBox.information(self, "Bilgi", "Bu yıl için veri yok."); return

        line_gider = QLineSeries(); line_gider.setName("Harcama")
        line_gelir = QLineSeries(); line_gelir.setName("Gelir")
        for ay, gider, gelir in rows:
            line_gider.append(ay, gider)
            line_gelir.append(ay, gelir)

        chart = QChart()
        chart.addSeries(line_gider); chart.addSeries(line_gelir)
        chart.setTitle(f"Aylık Trend — {yil} — {self.aktif_kullanici_ad}")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.setBackgroundVisible(False)
        chart.createDefaultAxes()
        chart.legend().setVisible(True)
        self.chart_view.setChart(chart)

    # ─────────────────── TEMA ───────────────────────────────────────

    def tema_degistir(self):
        self.karanlik_tema = not self.karanlik_tema
        self.tema_uygula()

    def tema_uygula(self):
        stil = DARK_THEME if self.karanlik_tema else LIGHT_THEME
        self.setStyleSheet(stil)
        self.btn_tema.setText("☀️ Açık Tema" if self.karanlik_tema else "🌙 Koyu Tema")
        # Grafik arka plan rengini güncelle
        if self.chart_view.chart():
            self.chart_view.chart().setBackgroundVisible(False)
            bg = QColor("#1a1d2e") if self.karanlik_tema else QColor("#ffffff")
            self.chart_view.setBackgroundBrush(QBrush(bg))


# ─────────────────────────── MAIN ───────────────────────────────────

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = FinanceApp()
    window.show()
    sys.exit(app.exec_())