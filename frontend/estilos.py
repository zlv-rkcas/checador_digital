APP_STYLE = """
* { font-family: 'Segoe UI', Arial; }
QMainWindow, QWidget#central { background: #0b1220; color: #e5e7eb; }
QFrame#sidebar { background: #111c2f; border-right: 1px solid #24334b; }
QFrame#topbar, QFrame#panel, QFrame#stat {
    background: #142238; border: 1px solid #263a56; border-radius: 16px;
}
QLabel#brand { color: #f8fafc; font-size: 20px; font-weight: 800; }
QLabel#eyebrow { color: #8ea4c3; font-size: 10px; font-weight: 800; }
QLabel#pageTitle { color: #f8fafc; font-size: 25px; font-weight: 800; }
QLabel#muted, QLabel#statLabel { color: #91a4bf; font-size: 12px; }
QLabel#clock { color: #f8fafc; font-size: 36px; font-weight: 800; }
QLabel#statValue { color: #f8fafc; font-size: 27px; font-weight: 800; }
QPushButton {
    background: #263a56; color: #eaf2ff; border: 1px solid #344b6b;
    border-radius: 10px; padding: 11px 15px; font-weight: 700;
}
QPushButton:hover { background: #345176; }
QPushButton#nav {
    text-align: left; background: transparent; border: none;
    color: #9fb0c8; padding: 13px; border-radius: 10px;
}
QPushButton#nav:hover { background: #1b2c45; color: white; }
QPushButton#navActive {
    text-align: left; background: #1d4ed8; border: none;
    color: white; padding: 13px; border-radius: 10px; font-weight: 800;
}
QPushButton#primary { background: #3978f6; border: none; color: white; }
QPushButton#green { background: #0f9f78; border: none; color: white; }
QPushButton#red { background: #c24150; border: none; color: white; }
QLineEdit, QComboBox {
    background: #0e1a2c; color: white; border: 1px solid #344b6b;
    border-radius: 9px; padding: 10px;
}
QTableWidget {
    background: #101d30; alternate-background-color: #15243a;
    color: #e5e7eb; border: 1px solid #263a56; border-radius: 12px;
    gridline-color: #263a56; selection-background-color: #244b82;
}
QHeaderView::section {
    background: #1d3554; color: #bcd0ec; padding: 11px;
    border: none; font-weight: 800;
}
QTabWidget::pane { border: 1px solid #263a56; }
QTabBar::tab {
    background: #1e293b; color: white; padding: 10px 16px;
}
QTabBar::tab:selected { background: #2563eb; }
"""
