"""Deals tab (Library): search any PC game, see every store's price cheapest first, key reseller prices (labelled, with
the user's own GG.deals key), and a wishlist that Game Grave checks while it runs and mentions quietly when a price drops.

Rules live in `deals_core` (tested), network calls in `deals_net`. This module is the screen and the background watch.
Game Grave never buys anything: "Open store" opens the store's own page in the browser.
"""
from __future__ import annotations

from types import SimpleNamespace
import os
import time

from PySide6.QtCore import QRectF, QSize, Qt, QTimer, QUrl, Signal
from PySide6.QtGui import QColor, QDesktopServices, QFont, QFontMetrics, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QAbstractItemView, QDoubleSpinBox, QFrame, QHBoxLayout, QHeaderView, QInputDialog, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QPushButton, QSizePolicy, QStackedWidget, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget,
)
from shiboken6 import isValid

from gg_desktop import deals_core as dc
from gg_desktop.header_banner import HeaderBannerArtwork

SUBTITLE = "Cheapest prices for any game, plus a wishlist that watches them."
FIRST_WATCH_MS = 2 * 60 * 1000
WATCH_TICK_MS = 15 * 60 * 1000    # followed games are due every hour (dc.WISH_HOURS); a tick costs nothing when not due
STARTUP_MS = 8 * 1000          # Deals starts finding things this long after Game Grave opens (owner, 2026-12-04)
STARTUP_RETRY_MS = 30 * 1000   # while a game, scan or clean-up runs, it looks again this often
STARTUP_TRIES = 40             # about 20 minutes of looking; after that the 30-minute watch takes over
FRONT_HOURS = 1                # the storefront is loaded again this often while Game Grave runs

STYLE = """
QFrame#dealsCard { background:#09121a; border:1px solid #1b2836; border-radius:12px; }
QFrame#dealsWarn { background:rgba(246,190,36,18); border:1px solid rgba(246,190,36,90); border-radius:10px; }
QLabel#dealsSection { color:#8C9AA9; font-size:12px; font-weight:800; letter-spacing:1.6px; }
QLabel#dealsTitle { font-size:20px; font-weight:800; color:#ffffff; }
QLabel#dealsBest { font-size:15px; font-weight:700; color:#32d67a; }
QLabel#dealsNote { font-size:12px; color:#8fa0b3; }
QLabel#dealsText { font-size:13px; color:#d6dee8; }
QListWidget#dealsList { background:#070d13; border:1px solid #1b2836; border-radius:10px; padding:4px; color:#e8eef5; }
QListWidget#dealsList::item { padding:6px; border-radius:6px; }
QListWidget#dealsList::item:selected { background:#2a0f17; }
QListWidget#dealsList::item:hover { background:#0f1a24; }
QTableWidget#dealsTable { background:#070d13; border:1px solid #1b2836; border-radius:10px; color:#e8eef5;
                          gridline-color:#111c26; }
QLineEdit#dealsSearch { font-size:14px; padding:8px 10px; }
QFrame#dealCard { background:#0b131b; border:1px solid #1b2836; border-radius:12px; }
QFrame#dealCard:hover { border:1px solid rgba(255,40,74,150); background:#0f1923; }
QLabel#dealCardTitle { font-size:13px; font-weight:700; color:#f2f5f8; }
QLabel#dealPrice { font-size:15px; font-weight:800; color:#32d67a; }
QLabel#dealFree { font-size:15px; font-weight:800; color:#f6be24; }
QLabel#dealOld { font-size:12px; color:#6f8091; }
QLabel#dealBadge { background:#1d7a45; color:#ffffff; font-size:12px; font-weight:800; border-radius:6px; padding:1px 6px; }
QLabel#dealBadgeFree { background:#a86f00; color:#ffffff; font-size:12px; font-weight:800; border-radius:6px; padding:1px 6px; }
QLabel#dealStore { font-size:12px; color:#8fa0b3; }
QLabel#dealAbout { font-size:12px; color:#a7b4c2; }
QLabel#dealRating { font-size:12px; color:#7fd7ff; }
QLabel#dealsRowTitle { font-size:17px; font-weight:800; color:#ffffff; }
QPushButton#dealsBack { padding:4px 10px; }
QPushButton#dealHover { background:rgba(6,10,14,215); color:#f2f5f8; border:1px solid #2a3a4a; border-radius:8px;
                        padding:3px 9px; font-size:12px; font-weight:700; }
QPushButton#dealHover:hover { border:1px solid rgba(255,40,74,170); background:rgba(20,10,14,235); }
QPushButton#dealHoverOn { background:rgba(29,122,69,225); color:#ffffff; border:1px solid #32d67a; border-radius:8px;
                          padding:3px 9px; font-size:12px; font-weight:700; }
QFrame#dealCardFree { background:#0f1209; border:1px solid rgba(246,190,36,90); border-radius:12px; }
QFrame#dealCardFree:hover { border:1px solid rgba(246,190,36,200); background:#15180d; }
QFrame#dealsShowcase { background:#0a1118; border:1px solid #1d2b39; border-top:3px solid #e0233f; border-radius:14px; }
QFrame#dealsShowcaseFree { background:#0d1110; border:1px solid #2e2a17; border-top:3px solid #f6be24; border-radius:14px; }
QFrame#dealsShowcaseBig { background:#0a0f17; border:1px solid #1a2a40; border-top:3px solid #3f8cff; border-radius:14px; }
QLabel#dealsTagBig { background:#1f4f99; color:#ffffff; font-size:12px; font-weight:800; letter-spacing:1px;
                     border-radius:7px; padding:3px 9px; }
QLabel#dealsShowTitle { font-size:24px; font-weight:800; color:#ffffff; }
QLabel#dealsTagHot { background:#9b1229; color:#ffffff; font-size:12px; font-weight:800; letter-spacing:1px;
                     border-radius:7px; padding:3px 9px; }
QLabel#dealsTagFree { background:#a86f00; color:#ffffff; font-size:12px; font-weight:800; letter-spacing:1px;
                      border-radius:7px; padding:3px 9px; }
QLabel#dealsCount { font-size:13px; font-weight:700; color:#8fa0b3; }
QFrame#dealsHiddenBar { background:#0b131b; border:1px solid #1b2836; border-radius:10px; }
"""


def state(window):
    if not hasattr(window, "_deals"):
        window._deals = SimpleNamespace(hits=[], game=None, keyshops=None, images={}, timer=None, checking=False,
                                        query="", pending_images=set(), front={}, front_at=0.0, front_error="",
                                        icons={}, loading_front=False)
    return window._deals


def _section(text):
    widget = QLabel(text.upper())
    widget.setObjectName("dealsSection")
    return widget


def _text(value, role="dealsText", wrap=True):
    widget = QLabel(value)
    widget.setObjectName(role)
    widget.setWordWrap(wrap)
    widget.setTextFormat(Qt.PlainText)
    return widget


def _button(caption, action, primary=False, tip=""):
    control = QPushButton(caption)
    control.setAccessibleName(caption.replace("…", ""))
    control.setCursor(Qt.PointingHandCursor)
    if primary:
        control.setObjectName("primary")
    if tip:
        control.setToolTip(tip)
    control.clicked.connect(action)
    return control


def open_url(url):
    if url.startswith("https://"):
        QDesktopServices.openUrl(QUrl(url))


def _run(window, work, done, title="Deals"):
    """Network work off the screen's thread; a failure comes back as a sentence for the page."""
    from gg_desktop import deals_net

    def job(_progress):
        try:
            return "ok", work()
        except deals_net.DealsError as exc:
            return "error", str(exc)
        except Exception as exc:  # anything unexpected is still shown, never raised into the window
            return "error", f"Something went wrong while getting prices: {type(exc).__name__}"
    window.job(job, lambda packet: done(*packet), error_title=title)


# ------------------------------------------------------------------ pictures
def _fit(pix, size):
    """Cards and the big picture are filled edge to edge (cropped); small icons keep their shape."""
    if size.width() > 60:
        return pix.scaled(size, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation).copy(0, 0, size.width(), size.height())
    return pix.scaled(size, Qt.KeepAspectRatio, Qt.SmoothTransformation)


def _show(label, pix, size, whole=False, after=None):
    if label is None or not isValid(label):
        return
    label.setPixmap(pix.scaled(size, Qt.KeepAspectRatio, Qt.SmoothTransformation) if whole else _fit(pix, size))
    if after is not None:
        after(label)


def picture(window, url, size, label=None, fallback="", whole=False, after=None):
    """Load a picture once and give it to every label waiting for it (the same game can be in two storefront rows).
    A picture that can't be loaded falls back to `fallback` (the store's own thumbnail). `whole` shows all of it (the
    media viewer) instead of filling the label; `after(label)` runs once the label has its picture."""
    st = state(window)
    if not hasattr(st, "waiting"):
        st.waiting = {}
    if not url:
        if fallback:
            picture(window, fallback, size, label, whole=whole, after=after)
        return
    if url in st.images:
        pix = st.images[url]
        if pix.isNull():
            if fallback and fallback != url:
                picture(window, fallback, size, label, whole=whole, after=after)
        else:
            _show(label, pix, size, whole, after)
        return
    if label is not None or fallback:
        st.waiting.setdefault(url, []).append((label, size, fallback, whole, after))
    if url in st.pending_images:
        return
    st.pending_images.add(url)
    from gg_desktop import deals_net

    def done(kind, data):
        st.pending_images.discard(url)
        pix = QPixmap()
        if kind == "ok" and data:
            pix.loadFromData(data)
        st.images[url] = pix
        for waiting_label, waiting_size, waiting_fallback, waiting_whole, waiting_after in st.waiting.pop(url, []):
            if pix.isNull():
                if waiting_fallback and waiting_fallback != url:
                    picture(window, waiting_fallback, waiting_size, waiting_label, whole=waiting_whole, after=waiting_after)
            else:
                _show(waiting_label, pix, waiting_size, waiting_whole, waiting_after)
        if window.current_route == "Deals":
            refresh_pictures(window)
    _run(window, lambda: deals_net.image(url), done)


def refresh_pictures(window):
    page = getattr(window, "deals_page_widgets", None)
    if page is None or not isValid(page.results):
        return
    st = state(window)
    for n in range(page.results.count()):
        item = page.results.item(n)
        pix = st.images.get(item.data(Qt.UserRole + 1) or "")
        if pix is not None and not pix.isNull():
            item.setIcon(QIcon(pix))
    for n in range(page.wish.count()):
        item = page.wish.item(n)
        pix = st.images.get(item.data(Qt.UserRole + 1) or "")
        if pix is not None and not pix.isNull():
            item.setIcon(QIcon(pix))
    for r in range(page.table.rowCount()):
        cell = page.table.item(r, 0)
        if cell is not None and cell.icon().isNull():
            pix = st.images.get(st.icons.get(str(cell.data(Qt.UserRole) or ""), ""))
            if pix is not None and not pix.isNull():
                cell.setIcon(QIcon(pix))


# ------------------------------------------------------------------ storefront pieces
CARD_W, ART_H = 214, 100
BIG_W, BIG_ART = 262, 122          # the Best deals and Free to keep showcases (owner, 2026-12-12: "larger and more eye catching")
BIG_MIN, BIG_MAX = 250, 380        # showcase cards stretch to fill their row, between these widths
SHOWCASE_FIRST = 6                 # Best deals and Big games show their top six big; "Show more" reveals the rest
SHOWCASE = {"best": ("dealsShowcase", "dealsTagHot", "HOT DEALS"),
            "free": ("dealsShowcaseFree", "dealsTagFree", "FREE · LIMITED TIME"),
            "big": ("dealsShowcaseBig", "dealsTagBig", "AAA SALE")}     # owner, 2026-12-12: "do the same thing with big games"


def fit_lines(text, metrics, width, lines):
    """The longest start of `text`, ending on a whole word plus "…", that wraps into `lines` lines of `width` pixels."""
    from PySide6.QtCore import QRect
    room = metrics.lineSpacing() * lines + 1
    fits = lambda t: metrics.boundingRect(QRect(0, 0, width, 10000), int(Qt.TextWordWrap), t).height() <= room
    if fits(text):
        return text
    words = text.split()
    low, high = 1, len(words)
    while low < high:
        mid = (low + high + 1) // 2
        if fits(" ".join(words[:mid]).rstrip(",.;:") + "…"):
            low = mid
        else:
            high = mid - 1
    return " ".join(words[:low]).rstrip(",.;:") + "…"


class DealCard(QFrame):
    """One game on the storefront: its picture, discount badge, price, usual price, store and Steam rating. Hovering shows
    Follow (the wishlist) and Not interested (owner, 2026-12-12), also on right-click and for keyboard focus."""
    clicked = Signal(str)
    hide_me = Signal(object)
    follow_me = Signal(object)

    def __init__(self, window, deal, big=False):
        super().__init__()
        self.deal = deal
        self.card_w, art_h = (BIG_W, BIG_ART) if big else (CARD_W, ART_H)
        self.window_, self.big = window, big
        self.setObjectName("dealCardFree" if big and deal.price == 0 else "dealCard")
        self.setFixedWidth(self.card_w)
        self.setCursor(Qt.PointingHandCursor)
        self.setAccessibleName(f"{deal.title}, {dc.price_text(deal.price)} at {deal.store}")
        self.setToolTip(f"{deal.title}: every store's price")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 10)
        lay.setSpacing(5)
        self.art = QLabel()
        self.art.setFixedSize(self.card_w - 2, art_h)
        self.art.setAlignment(Qt.AlignCenter)
        self.art.setStyleSheet("background:#111b25;border-top-left-radius:11px;border-top-right-radius:11px;")
        lay.addWidget(self.art)
        self.art_url = dc.art_url(deal.steam_app_id, deal.thumb)
        picture(window, self.art_url, QSize(self.card_w - 2, art_h), self.art, fallback=deal.thumb)
        self.follow_button = QPushButton("+ Follow", self.art)
        self.follow_button.setCursor(Qt.PointingHandCursor)
        self.follow_button.clicked.connect(lambda: self.follow_me.emit(self.deal))
        self.skip_button = QPushButton("Not interested", self.art)
        self.skip_button.setObjectName("dealHover")
        self.skip_button.setCursor(Qt.PointingHandCursor)
        self.skip_button.setAccessibleName(f"Not interested in {deal.title}")
        self.skip_button.setToolTip("Hide this game from Deals. Undo right after, or bring it back from Hidden games.")
        self.skip_button.clicked.connect(lambda: self.hide_me.emit(self.deal))
        self.set_following(dc.on_wishlist(dc.wishlist(window.settings), deal.game_id))
        self._show_hover(False)
        inner = QVBoxLayout()
        inner.setContentsMargins(10, 0, 10, 0)
        inner.setSpacing(3)
        title = _text(deal.title, "dealCardTitle")
        if big:
            title.setStyleSheet("font-size:15px;")
        title.setFixedHeight(40 if big else 36)
        title.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        inner.addWidget(title)
        self.about = _text("", "dealAbout")            # what the game is, from Steam's store page (filled in a moment)
        font = self.about.font()
        font.setPixelSize(12)
        self.about.setFont(font)
        self.about.setFixedHeight(self.about.fontMetrics().lineSpacing() * 3 + 3)   # exactly three whole lines
        self.about.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        inner.addWidget(self.about)
        st_ = state(window)
        app_ = app_of(window, deal)
        self.set_about(getattr(st_, "about", {}).get(app_, ""), known=bool(app_ and app_ in getattr(st_, "about", {})))
        prices = QHBoxLayout()
        prices.setSpacing(6)
        free = deal.price == 0
        badge = _text("FREE" if free else f"-{deal.savings}%", "dealBadgeFree" if free else "dealBadge", wrap=False)
        if deal.savings or free:
            prices.addWidget(badge)
        now = _text(dc.price_text(deal.price), "dealFree" if free else "dealPrice", wrap=False)
        if big:
            now.setStyleSheet("font-size:19px;")
            badge.setStyleSheet("font-size:13px;padding:2px 7px;")
        prices.addWidget(now)
        if deal.retail and deal.retail > deal.price:
            old = _text(dc.price_text(deal.retail), "dealOld", wrap=False)
            font = old.font()
            font.setStrikeOut(True)
            old.setFont(font)
            prices.addWidget(old)
        prices.addStretch(1)
        inner.addLayout(prices)
        store = QHBoxLayout()
        store.setSpacing(5)
        self.store_icon = QLabel()
        self.store_icon.setFixedSize(16, 16)
        store.addWidget(self.store_icon)
        icon_url = state(window).icons.get(deal.store_id, "")
        if icon_url:
            picture(window, icon_url, QSize(16, 16), self.store_icon)
        store.addWidget(_text(deal.store, "dealStore", wrap=False), 1)
        if deal.rating:
            store.addWidget(_text(f"{deal.rating}", "dealRating", wrap=False))
        inner.addLayout(store)
        lay.addLayout(inner)

    def set_about(self, text, known=True):
        """Three lines that end on a whole word with "…" (never cut through a line); the whole text is on hover and on the
        game's page. Until Steam has been asked, nothing; a game Steam doesn't have says so."""
        if not text:
            self.about.setText("" if not known else "No Steam description for this one. Pick it for the store's page.")
            return
        self._about_text = text
        self.about.setText(fit_lines(text, self.about.fontMetrics(), self.card_w - 22, 3))
        self.setToolTip(f"{self.deal.title}: {text}\n\nPick it for its pictures, trailers and every store's price.")

    def set_following(self, on):
        self.following = bool(on)
        self.follow_button.setText("✓ Following" if on else "+ Follow")
        self.follow_button.setObjectName("dealHoverOn" if on else "dealHover")
        self.follow_button.setAccessibleName(("Stop following " if on else "Follow ") + self.deal.title)
        self.follow_button.setToolTip("Following: Game Grave checks its price every hour while it runs and tells you, with a "
                                      "sound, when it drops. Click to stop following." if on else
                                      "Follow this game: you get a notice and a sound when a better deal appears.")
        self.follow_button.style().unpolish(self.follow_button)
        self.follow_button.style().polish(self.follow_button)
        self._place_hover()

    def set_width(self, width):
        """Showcase cards fill their row: the card, its 16:7.5 picture and the description follow the new width."""
        width = int(width)
        if width == self.card_w:
            return
        self.card_w = width
        self.setFixedWidth(width)
        self.art.setFixedSize(width - 2, round((width - 2) * 0.468))
        picture(self.window_, self.art_url, self.art.size(), self.art, fallback=self.deal.thumb)
        about = getattr(self, "_about_text", "")
        if about:
            self.about.setText(fit_lines(about, self.about.fontMetrics(), width - 22, 3))
        self._place_hover()

    def _place_hover(self):
        for b in (self.follow_button, self.skip_button):
            font = b.font()
            font.setPixelSize(12)
            font.setBold(True)
            b.setFont(font)
            b.setFixedSize(QFontMetrics(font).horizontalAdvance(b.text()) + 22, 24)
        self.follow_button.move(6, 6)
        self.skip_button.move(self.art.width() - self.skip_button.width() - 6, 6)

    def _show_hover(self, on):
        self.follow_button.setVisible(on or self.following)   # a followed game keeps its green mark
        self.skip_button.setVisible(on)

    def enterEvent(self, event):
        self._show_hover(True)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._show_hover(self.hasFocus())
        super().leaveEvent(event)

    def focusInEvent(self, event):
        self._show_hover(True)
        super().focusInEvent(event)

    def focusOutEvent(self, event):
        self._show_hover(self.underMouse())
        super().focusOutEvent(event)

    def contextMenuEvent(self, event):
        from PySide6.QtWidgets import QMenu
        menu = QMenu(self)
        menu.addAction("Stop following" if self.following else "Follow this game", lambda: self.follow_me.emit(self.deal))
        menu.addAction("Not interested", lambda: self.hide_me.emit(self.deal))
        menu.exec(event.globalPos())

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.clicked.emit(self.deal.game_id)
        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space):
            self.clicked.emit(self.deal.game_id)
            return
        if event.key() == Qt.Key_Delete:
            self.hide_me.emit(self.deal)
            return
        super().keyPressEvent(event)


class ShowcaseGrid(QWidget):
    """The showcase's cards in even columns that fill the width (2 at 1280 px, 3 or more on wide windows)."""

    def __init__(self, cards, spacing=12):
        super().__init__()
        from PySide6.QtWidgets import QGridLayout
        self.cards, self.columns = cards, 0
        self.grid = QGridLayout(self)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setSpacing(spacing)
        self.grid.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        # The cards' widths must never hold the row open: the grid takes the width it's given and re-arranges to it.
        from PySide6.QtWidgets import QLayout
        self.grid.setSizeConstraint(QLayout.SetNoConstraint)
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        self.arrange(BIG_W * 2 + spacing)

    def shown(self):
        return [c for c in self.cards if isValid(c) and not getattr(c, "off", False)]

    def arrange(self, width, force=False):
        gap = self.grid.spacing()
        cols = max(1, (max(1, width) + gap) // (BIG_MIN + gap))
        card_w = min(BIG_MAX, (width - gap * (cols - 1)) // cols) if width > BIG_MIN else max(200, width)
        if cols != self.columns or force:
            self.columns = cols
            for c in self.cards:
                if isValid(c):
                    self.grid.removeWidget(c)
            for n, c in enumerate(self.shown()):
                self.grid.addWidget(c, n // cols, n % cols)
        for c in self.shown():
            c.set_width(card_w)
        self.updateGeometry()

    def sizeHint(self):
        return QSize(BIG_W * 2, self.grid.sizeHint().height())

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if event.size().width() != event.oldSize().width():
            self.arrange(event.size().width())

    def minimumSizeHint(self):
        return QSize(0, self.grid.sizeHint().height())


class DealMeter(QWidget):
    """Lowest ever on the left, the usual price on the right, today's best price marked between them."""

    def __init__(self):
        super().__init__()
        self.values = None
        self.setFixedHeight(46)
        self.setAccessibleName("Deal meter")

    def set_values(self, values):
        self.values = values
        if values:
            now, usual, low = values
            self.setToolTip(f"Today {dc.price_text(now)} · usual {dc.price_text(usual)} · lowest ever {dc.price_text(low)}")
        self.setVisible(values is not None)
        self.update()

    def paintEvent(self, _event):
        if not self.values:
            return
        now, usual, low = self.values
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(6, 20, self.width() - 12, 8)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#1b2836"))
        p.drawRoundedRect(r, 4, 4)
        span = max(0.01, usual - low)
        where = min(1.0, max(0.0, (now - low) / span))
        good = QColor("#32d67a") if where <= .25 else QColor("#f6be24") if where <= .6 else QColor("#ff6b7e")
        p.setBrush(good)
        p.drawRoundedRect(QRectF(r.left(), r.top(), max(8, r.width() * (1 - where)), r.height()), 4, 4)
        x = r.left() + r.width() * where
        p.setBrush(QColor("#ffffff"))
        p.drawEllipse(QRectF(x - 6, r.center().y() - 6, 12, 12))
        small = QFont(self.font())
        small.setPixelSize(12)
        p.setFont(small)
        p.setPen(QColor("#8fa0b3"))
        p.drawText(QRectF(0, 30, 160, 16), Qt.AlignLeft, "Lowest ever " + dc.price_text(low))
        p.drawText(QRectF(self.width() - 160, 30, 160, 16), Qt.AlignRight, "Usual " + dc.price_text(usual))
        p.setPen(good)
        bold = QFont(small)
        bold.setBold(True)
        p.setFont(bold)
        p.drawText(QRectF(min(max(0, x - 60), self.width() - 120), 0, 120, 16), Qt.AlignCenter, "Today " + dc.price_text(now))
        p.end()


def build_front(window, holder):
    """Fill the storefront: three rows of cards from CheapShark, loaded once an hour while Game Grave runs."""
    st = state(window)
    clear_layout(holder)
    if st.loading_front and not st.front:
        holder.addWidget(_text("Loading today's deals from 30+ stores…", "dealsNote"))
        return
    if not any(st.front.values()):
        holder.addWidget(_text(st.front_error or "Today's deals show here.", "dealsNote"))
        retry = _button("Try again", lambda: load_front(window, force=True))
        holder.addWidget(retry, 0, Qt.AlignLeft)
        return
    from gg_desktop.insight_widgets import ActionFlow
    for key, title, note, _params in dc.FRONT:
        deals = dc.visible(st.front.get(key) or [], window.settings)     # "Not interested" games stay off the storefront
        if not deals:
            continue
        show = SHOWCASE.get(key)
        target = holder
        if show:                     # Best deals and Free to keep: a framed showcase with big cards
            frame = QFrame()
            frame.setObjectName(show[0])
            target = QVBoxLayout(frame)
            target.setContentsMargins(16, 12, 16, 14)
            target.setSpacing(6)
            holder.addSpacing(6)
            holder.addWidget(frame)
            holder.addSpacing(6)
        head = QHBoxLayout()
        head.setSpacing(10)
        head.addWidget(_text(title, "dealsShowTitle" if show else "dealsRowTitle", wrap=bool(show)), 0 if show else 1)
        if show:
            head.addWidget(_text(show[2], show[1], wrap=False), 0, Qt.AlignVCenter)
        head.addStretch(1)
        target.addLayout(head)
        if show:
            note = f"{len(deals)} {'game' if len(deals) == 1 else 'games'} · {note}"
        target.addWidget(_text(note, "dealsNote"))
        flow = None if show else ActionFlow(spacing=10)
        cards = []
        for deal in deals:
            card = DealCard(window, deal, big=bool(show))
            card.setFocusPolicy(Qt.StrongFocus)
            card.clicked.connect(lambda game_id: pick(window, game_id))
            card.hide_me.connect(lambda deal: not_interested(window, deal))
            card.follow_me.connect(lambda deal: follow_from_card(window, deal))
            cards.append(card)
            if flow is not None:
                flow.addWidget(card)
        if show:
            more = cards[SHOWCASE_FIRST:] if key in ("best", "big") else []
            for card in more:
                card.off = True
                card.hide()
            box = ShowcaseGrid(cards)
            target.addWidget(box)
            if more:
                extra = _button(f"Show {len(more)} more", lambda: None)

                def reveal(_=False, grid=box, rest=more, button=extra):
                    for c in rest:
                        if c.deal.game_id not in dc.hidden_ids(window.settings):
                            c.off = False
                            c.show()
                    grid.arrange(grid.width(), force=True)
                    button.hide()
                extra.clicked.connect(reveal)
                target.addWidget(extra, 0, Qt.AlignLeft)
        else:
            box = QWidget()
            box.setLayout(flow)
            target.addWidget(box)
    holder.addWidget(_text("Prices in US dollars, as CheapShark reports them. Descriptions are Steam's own. Pick a card "
                           "for every store's price. Hover a card to Follow it or mark it Not interested. Game Grave never "
                           "buys anything.", "dealsNote"))
    count = len(dc.hidden(window.settings))
    if count:
        holder.addWidget(_button(f"Hidden games ({count}): show again…", lambda: show_hidden(window),
                                 tip="Games you marked Not interested. Pick any to bring them back to Deals."), 0, Qt.AlignLeft)
    holder.addStretch(1)
    load_about(window, front_deals(window))


def app_of(window, deal_or_game):
    """The Steam app number: CheapShark's, else one found by the game's exact name on Steam."""
    app = str(getattr(deal_or_game, "steam_app_id", "") or "")
    return app or getattr(state(window), "title_apps", {}).get(getattr(deal_or_game, "title", ""), "")


def load_about(window, deals):
    """Fill each card's short description from Steam's store page (cached for 30 days), in the background. Games
    CheapShark lists without a Steam number are matched by their exact name first."""
    st = state(window)
    for name, empty in (("about", {}), ("title_apps", {})):
        if not hasattr(st, name):
            setattr(st, name, dict(empty))
    deals = list(deals)
    titles = [d.title for d in deals if not d.steam_app_id and d.title not in st.title_apps]
    known = [d.steam_app_id for d in deals if d.steam_app_id]
    if (not titles and all(a in st.about for a in known)) or getattr(st, "loading_about", False):
        _fill_about(window)
        return
    st.loading_about = True
    from gg_desktop import deals_net

    def work():
        found = deals_net.steam_ids(titles) if titles else {}
        apps = list(dict.fromkeys(known + [a for a in found.values() if a]))
        wanted = [a for a in apps if a not in st.about]
        return found, (deals_net.about(wanted) if wanted else {}), wanted

    def done(kind, value):
        st.loading_about = False
        if kind == "ok":
            found, about, wanted = value
            st.title_apps.update(found)
            st.about.update(about)
            for app in wanted:             # never ask again this run, even when Steam had nothing
                st.about.setdefault(app, "")
        for title in titles:
            st.title_apps.setdefault(title, "")
        _fill_about(window)
    _run(window, work, done)


def _fill_about(window):
    st = state(window)
    w = widgets(window)
    if w is None:
        return
    for card in w.front_lay.parentWidget().findChildren(DealCard) if w.front_lay.parentWidget() else []:
        if isValid(card):
            app = app_of(window, card.deal)
            card.set_about(getattr(st, "about", {}).get(app, ""), known=bool(app) or
                           card.deal.title in getattr(st, "title_apps", {}))


def load_front(window, force=False):
    st = state(window)
    if st.loading_front or (not force and st.front and time.time() - st.front_at < 3600):
        return
    from gg_desktop import deals_net
    st.loading_front = True
    w = widgets(window)
    if w is not None:
        build_front(window, w.front_lay)

    def work():
        return deals_net.front(), deals_net.store_icons()

    def done(kind, value):
        st.loading_front = False
        if kind == "error":
            st.front_error = value
        else:
            st.front, st.icons = value
            st.front_at, st.front_error = time.time(), ""
        w2 = widgets(window)
        if w2 is not None:
            build_front(window, w2.front_lay)
        elif kind != "error":
            prefetch(window)
    _run(window, work, done)


def front_deals(window):
    st = state(window)
    return dc.visible([d for key, *_r in dc.FRONT for d in (st.front.get(key) or [])], window.settings)


def prefetch(window):
    """With Deals not open yet, get the storefront's pictures, store icons and Steam descriptions ready in the background,
    so the cards are filled the moment the tab opens. Each is fetched once (the same loader and caches as the cards)."""
    st = state(window)
    deals = front_deals(window)
    for deal in deals:
        picture(window, dc.art_url(deal.steam_app_id, deal.thumb), QSize(CARD_W - 2, ART_H), None, fallback=deal.thumb)
    for store_id in dict.fromkeys(d.store_id for d in deals):
        icon_url = st.icons.get(store_id, "")
        if icon_url:
            picture(window, icon_url, QSize(16, 16))
    load_about(window, deals)


def _page(w, index):
    """Switch between the deals (0) and a game's page (1). The page not showing gives up its width, so a hidden game
    page can never make the deals wider than the window."""
    w.stack.setCurrentIndex(index)
    for n in range(w.stack.count()):
        page = w.stack.widget(n)
        policy = page.sizePolicy()
        policy.setHorizontalPolicy(QSizePolicy.Preferred if n == index else QSizePolicy.Ignored)
        page.setSizePolicy(policy)


def show_front(window):
    w = widgets(window)
    if w is not None:
        st = state(window)
        st.showing_game = False
        st.pick_id = getattr(st, "pick_id", 0) + 1   # a price lookup still running won't pull the page back up
        if hasattr(w, "hero"):
            w.hero.stop()
        _page(w, 0)
        sync_side(window)
        w.results.clearSelection()


# ------------------------------------------------------------------ the page
def build(window):
    self = window
    st = state(self)
    page = self._insight_page("Deals", SUBTITLE, "games", "tag", 66)
    page.banner_artwork = HeaderBannerArtwork(self, page, page.content.itemAt(0).widget(), route="Deals",
                                              scene="games", source=(900, 0, 380, 110), excluded=((1090, 0, 190, 40),))
    page.setStyleSheet(STYLE)
    w = SimpleNamespace()
    self.deals_page_widgets = w

    bar = QHBoxLayout()
    bar.setSpacing(8)
    w.search = QLineEdit(st.query)
    w.search.setObjectName("dealsSearch")
    w.search.setPlaceholderText("Search any PC game, for example Elden Ring")
    w.search.setAccessibleName("Search for a game's price")
    w.search.returnPressed.connect(lambda: search(self))
    bar.addWidget(w.search, 1)
    w.go = _button("Find prices", lambda: search(self), primary=True)
    bar.addWidget(w.go)
    w.side_toggle = _button("Wishlist", lambda: toggle_side(self),
                            tip="Open or close your wishlist, search results and alert switches.")
    w.side_toggle.setCheckable(True)
    bar.addWidget(w.side_toggle)
    page.content.addLayout(bar)
    w.status = _text("Official stores come from CheapShark (prices in US dollars). Key reseller prices need your free "
                     "GG.deals key. Game Grave never buys anything; it opens the store's page.", "dealsNote")
    page.content.addWidget(w.status)
    w.hidden_bar = QFrame()
    w.hidden_bar.setObjectName("dealsHiddenBar")
    bar2 = QHBoxLayout(w.hidden_bar)
    bar2.setContentsMargins(12, 6, 8, 6)
    w.hidden_text = _text("", "dealsText")
    bar2.addWidget(w.hidden_text, 1)
    w.hidden_undo = _button("Undo", lambda: undo_hide(window), primary=True)
    bar2.addWidget(w.hidden_undo)
    w.hidden_bar.hide()
    page.content.addWidget(w.hidden_bar)

    main = QHBoxLayout()
    main.setSpacing(12)
    left = QVBoxLayout()
    left.setSpacing(6)
    side_head = QHBoxLayout()
    side_head.addWidget(_text("Wishlist and alerts", "dealsRowTitle", wrap=False), 1)
    side_head.addWidget(_button("Hide", lambda: toggle_side(self, False), tip="Close this panel. The Wishlist button opens it again."))
    left.addLayout(side_head)
    w.results_label = _section("Results")
    left.addWidget(w.results_label)
    w.results = QListWidget()
    w.results.setObjectName("dealsList")
    w.results.setAccessibleName("Games found")
    w.results.setIconSize(QSize(92, 34))
    w.results.setWordWrap(True)
    w.results.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    w.results.setTextElideMode(Qt.ElideRight)
    w.results.setMinimumHeight(220)
    w.results.currentItemChanged.connect(lambda cur, _old: cur is not None and pick(self, cur.data(Qt.UserRole)))
    left.addWidget(w.results, 3)
    left.addWidget(_section("Your wishlist"))
    w.wish = QListWidget()
    w.wish.setObjectName("dealsList")
    w.wish.setAccessibleName("Wishlist")
    w.wish.setIconSize(QSize(92, 34))
    w.wish.setWordWrap(True)
    w.wish.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    w.wish.setTextElideMode(Qt.ElideRight)
    w.wish.setMinimumHeight(170)
    w.wish.setSelectionMode(QAbstractItemView.SingleSelection)
    w.wish.itemDoubleClicked.connect(lambda item: pick(self, item.data(Qt.UserRole)))
    w.wish.currentItemChanged.connect(lambda cur, _old: sync_wish_buttons(self))
    left.addWidget(w.wish, 2)
    wish_buttons = QHBoxLayout()
    w.check = _button("Check prices now", lambda: check_wishlist(self, manual=True),
                      tip="Asks CheapShark for today's prices of every game on your wishlist.")
    w.show_wish = _button("Show", lambda: w.wish.currentItem() and pick(self, w.wish.currentItem().data(Qt.UserRole)))
    w.remove_wish = _button("Remove", lambda: remove_from_wishlist(self))
    for control in (w.check, w.show_wish, w.remove_wish):
        wish_buttons.addWidget(control)
    left.addLayout(wish_buttons)
    w.checked = _text("", "dealsNote")
    left.addWidget(w.checked)
    from PySide6.QtWidgets import QCheckBox
    w.free_alerts = QCheckBox("Tell me when a game is free to keep")
    w.free_alerts.setAccessibleName("Free game alerts")
    w.free_alerts.setToolTip("Checked when Game Grave starts and every 6 hours while it runs, never while you play. One quiet notice per "
                             "new giveaway. Game Grave never claims anything for you.")
    w.free_alerts.setChecked(dc.free_alerts_on(self.settings))
    w.free_alerts.toggled.connect(lambda on: toggle_free_alerts(self, on))
    left.addWidget(w.free_alerts)
    w.sound = QCheckBox("Play a sound with deal alerts")
    w.sound.setAccessibleName("Deal alert sound")
    w.sound.setToolTip("A short chime when a game you follow gets a better deal, or a game goes free to keep. Never while "
                       "you play: Game Grave doesn't check prices then.")
    w.sound.setChecked(dc.sound_on(self.settings))
    w.sound.toggled.connect(lambda on: _save(self, dict(self.settings, **{dc.SOUND_KEY: bool(on)})))
    left.addWidget(w.sound)
    holder = QWidget()
    holder.setLayout(left)
    holder.setMinimumWidth(250)
    holder.setMaximumWidth(340)
    main.addWidget(holder)

    from gg_desktop import deals_game
    from gg_desktop.insight_widgets import ActionFlow
    card = deals_game.build_view(self, w, st, show_front, open_url, add_to_wishlist, ActionFlow,
                                 lambda text, fn, primary=False, tip="": _button(text, fn, primary=primary, tip=tip),
                                 DealMeter)
    w.side = holder
    w.stack = QStackedWidget()
    front = QWidget()
    w.front_lay = QVBoxLayout(front)
    w.front_lay.setContentsMargins(0, 0, 0, 0)
    w.front_lay.setSpacing(6)
    w.stack.addWidget(front)
    w.stack.addWidget(card)
    main.addWidget(w.stack, 1)
    page.content.addLayout(main, 1)

    fill_results(self)
    fill_wishlist(self)
    show_game(self)
    build_front(self, w.front_lay)
    _page(w, 1 if st.game is not None and getattr(st, "showing_game", False) else 0)
    sync_side(self)
    load_front(self)
    if not st.hits and not st.game:
        w.search.setFocus()
    return page


def widgets(window):
    w = getattr(window, "deals_page_widgets", None)
    return w if w is not None and isValid(w.results) else None


def search(window):
    w = widgets(window)
    if w is None:
        return
    st = state(window)
    st.query = w.search.text().strip()
    if len(st.query) < 2:
        w.status.setText("Type at least two letters of the game's name.")
        return
    from gg_desktop import deals_net
    w.status.setText(f"Looking up prices for “{st.query}”…")
    w.go.setEnabled(False)

    def done(kind, value):
        w2 = widgets(window)
        if w2 is None:
            return
        w2.go.setEnabled(True)
        if kind == "error":
            w2.status.setText(value)
            return
        st.hits = value
        w2.status.setText(f"{len(value)} games match “{st.query}”. Pick one to see every store's price."
                          if value else f"No game matches “{st.query}” in CheapShark's stores. Check the spelling.")
        fill_results(window)
        if value:
            w2.results.setCurrentRow(0)
    _run(window, lambda: deals_net.search(st.query), done)


def fill_results(window):
    w = widgets(window)
    if w is None:
        return
    st = state(window)
    for widget in (w.results_label, w.results):      # only after a search, so the storefront has no empty box beside it
        widget.setVisible(bool(st.hits))
    if st.hits and not side_open(window) and hasattr(w, "side_toggle"):
        toggle_side(window, True)                    # search results live in the panel, so it opens to show them
    w.results.blockSignals(True)
    w.results.clear()
    for hit in st.hits:
        item = QListWidgetItem(f"{hit.title}\nfrom {dc.price_text(hit.cheapest)}")
        item.setData(Qt.UserRole, hit.game_id)
        item.setData(Qt.UserRole + 1, hit.thumb)
        item.setToolTip(hit.title)
        w.results.addItem(item)
        picture(window, hit.thumb, QSize(92, 34))
        if st.game is not None and st.game.game_id == hit.game_id:
            w.results.setCurrentItem(item)
    w.results.blockSignals(False)
    refresh_pictures(window)


def pick(window, game_id):
    st = state(window)
    w = widgets(window)
    if w is None or not game_id:
        return
    from gg_desktop import deals_net
    w.best.setText("Getting every store's price…")
    _page(w, 1)
    st.showing_game = True
    st.pick_id = getattr(st, "pick_id", 0) + 1
    mine = st.pick_id
    key = deals_net.load_key()

    def work():
        found = deals_net.game(game_id)
        shops, problem = None, ""
        if key and found.steam_app_id:
            try:
                shops = deals_net.keyshops(found.steam_app_id, key)
            except deals_net.DealsError as exc:
                problem = str(exc)
        return found, shops, problem

    def done(kind, value):
        if widgets(window) is None or st.pick_id != mine or not st.showing_game:
            return                           # Back was pressed (or another game picked) while the prices loaded
        if kind == "error":
            widgets(window).best.setText(value)
            return
        st.game, st.keyshops, st.keyshop_problem = value
        show_game(window)
    _run(window, work, done)


def show_game(window):
    w = widgets(window)
    if w is None:
        return
    st = state(window)
    g = st.game
    w.table.setRowCount(0)
    for control in (w.buy, w.watch, w.target):
        control.setEnabled(g is not None)
    clear_layout(w.reseller_row)
    if g is None:
        w.resellers.setVisible(False)
        return
    _page(w, 1)
    sync_side(window)                        # the game's page gets the whole width; Back to deals brings the lists back
    if not w.search.hasFocus():
        w.stack.currentWidget().setFocus()   # so Esc goes back (another Esc shortcut in the window would make one ambiguous)
    st.showing_game = True
    w.title.setText(g.title)
    w.info_line.setText("")
    w.meter.set_values(dc.meter(g))
    best = g.best
    w.best_price.setText(dc.price_text(best.price) if best else "Not on sale")
    w.best.setText(f"{dc.price_text(best.price)} at {best.store}" if best else "Not on sale in CheapShark's stores right now")
    w.summary.setText(dc.summary(g) + "  Prices as CheapShark reports them, in US dollars.")
    w.buy.setText(f"Open {best.store}" if best else "Open the cheapest store")
    w.buy.setEnabled(best is not None)
    w.table.setRowCount(len(g.offers))
    for r, offer in enumerate(g.offers):
        cells = (offer.store, dc.price_text(offer.price), dc.price_text(offer.retail), f"{offer.savings}%" if offer.savings else "")
        for c, value in enumerate(cells):
            cell = QTableWidgetItem(value)
            if c == 0:
                cell.setData(Qt.UserRole, offer.store_id)
                icon_url = st.icons.get(offer.store_id, "")
                pix = st.images.get(icon_url)
                if pix is not None and not pix.isNull():
                    cell.setIcon(QIcon(pix))
                elif icon_url:
                    picture(window, icon_url, QSize(16, 16))
            if r == 0 and c in (0, 1):
                cell.setForeground(QColor("#32d67a"))
            w.table.setItem(r, c, cell)
        control = _button("Open", lambda _=False, u=offer.url: open_url(u),
                          tip=f"Opens {offer.store}'s page for {g.title} in your browser.")
        control.setMinimumWidth(72)
        w.table.setCellWidget(r, 4, control)
    on_list = dc.on_wishlist(dc.wishlist(window.settings), g.game_id)
    w.watch.setText("Update wishlist" if on_list else "Add to wishlist")
    current = next((i for i in dc.wishlist(window.settings) if i["game_id"] == g.game_id), None)
    w.target.setValue((current["target"] or 0) if current else 0)
    from gg_desktop import deals_game
    deals_game.fit_table(w)
    w.art.clear()
    w.hero.source = None
    w.hero_caption.setText("")
    w.hero_full.hide()
    w.hero_pause.hide()
    w.hero.stop()
    w.hero.stack.setCurrentWidget(w.hero.picture)

    def header_shown(label):
        if isValid(label) and label.pixmap() is not None and not label.pixmap().isNull():
            pix = st.images.get(dc.art_url(g.steam_app_id, g.thumb)) or st.images.get(g.thumb)
            if pix is not None and not pix.isNull():
                w.hero.show_pixmap(pix)
    picture(window, dc.art_url(g.steam_app_id, g.thumb), QSize(640, 300), w.art, fallback=g.thumb, whole=True,
            after=header_shown)
    load_media(window, g)

    # Key resellers
    w.resellers.setVisible(True)
    from gg_desktop import deals_net
    has_key = bool(deals_net.load_key())
    shops = st.keyshops
    if shops is not None and (shops.current is not None or shops.lowest is not None):
        line = f"GG.deals lists key resellers from {dc.price_text(shops.current, shops.currency)} now"
        if shops.lowest is not None:
            line += f" (lowest seen {dc.price_text(shops.lowest, shops.currency)})"
        w.keyshop.setText(line + ". The individual shop offers are on GG.deals.")
        if shops.url.startswith("https://"):
            w.reseller_row.addWidget(_button("See reseller offers", lambda _=False, u=shops.url: open_url(u)))
    elif has_key:
        problem = getattr(st, "keyshop_problem", "")
        w.keyshop.setText(problem or ("GG.deals has no key reseller price for this game." if g.steam_app_id else
                                      "Key reseller prices need a Steam version of the game; search the shops below."))
    else:
        w.keyshop.setText("Key reseller prices need a free GG.deals API key (gg.deals > Settings > API). "
                          "Until then, search the shops yourself:")
    if not (shops is not None and shops.url):
        for name, url in dc.reseller_links(g.title):
            w.reseller_row.addWidget(_button(name, lambda _=False, u=url: open_url(u),
                                             tip=f"Searches {name} for {g.title} in your browser. Game Grave reads nothing from it."))
    if has_key:
        w.reseller_row.addWidget(_button("Remove GG.deals key", lambda: remove_key(window)))
    else:
        w.reseller_row.addWidget(_button("Add GG.deals key…", lambda: add_key(window), primary=True))


def load_media(window, g):
    """Steam's trailers and screenshots under the game's prices, fetched in the background once per game per run."""
    from gg_desktop import deals_media
    w = widgets(window)
    st = state(window)
    if w is None or not hasattr(w, "media"):
        return
    if not hasattr(st, "media"):
        st.media = {}
    app = str(g.steam_app_id or "") or getattr(st, "title_apps", {}).get(g.title, "")
    w.media.app_id = app
    about = getattr(st, "about", {}).get(app, "")
    w.about_line.setText(about)
    w.about_line.setVisible(bool(about))
    if app.isdigit() and app not in getattr(st, "about", {}):
        def told(kind, value):
            if kind == "ok":
                st.about = dict(getattr(st, "about", {}), **value)
            w3 = widgets(window)
            if w3 is not None and isValid(w3.about_line) and str(getattr(w3.media, "app_id", "")) == app:
                text = getattr(st, "about", {}).get(app, "")
                w3.about_line.setText(text)
                w3.about_line.setVisible(bool(text))
        from gg_desktop import deals_net as _net
        _run(window, lambda: _net.about([app], pause=0), told)

    def show(found):
        w2 = widgets(window)
        if w2 is None or not isValid(w2.media) or str(getattr(w2.media, "app_id", "")) != app:
            return
        shots, movies, details = found if len(found) == 3 else (found[0], found[1], {})
        from gg_desktop import deals_game
        loader = lambda url, size, label, after: picture(window, url, size, label, whole=size.width() > 300, after=after)
        deals_media.fill(window, w2.media, g.title, shots, movies, loader,
                         on_pick=lambda i: deals_game.show_item(window, w2, i, loader, open_url))
        w2.info_line.setText(dc.details_line(details))
        full = details.get("about", "")
        if full:
            w2.about_line.setText(full)
            w2.about_line.show()
        w2.steam_link.setVisible(app.isdigit())
    if not app.isdigit():
        w.media.hide()
        return
    if app in st.media:
        show(st.media[app])
        return
    w.media.hide()
    from gg_desktop import deals_net

    def done(kind, value):
        st.media[app] = value if kind == "ok" else ([], [], {})
        show(st.media[app])
    _run(window, lambda: deals_net.media(app), done)


def clear_layout(layout):
    while layout.count():
        item = layout.takeAt(0)
        if item.widget() is not None:
            item.widget().deleteLater()
        elif item.layout() is not None:          # rows of the storefront are layouts inside the layout
            clear_layout(item.layout())
            item.layout().deleteLater()


def add_key(window):
    from gg_desktop import deals_net
    key, ok = QInputDialog.getText(window, "GG.deals API key",
                                   "Paste your GG.deals API key (free: sign in at gg.deals, Settings, API).\n"
                                   "It's kept on this PC, encrypted for your Windows account, and sent only to api.gg.deals.",
                                   QLineEdit.Password)
    if not ok or not key.strip():
        return
    try:
        deals_net.save_key(key)
    except deals_net.DealsError as exc:
        window.error("Key not saved", str(exc))
        return
    st = state(window)
    if st.game is not None:
        pick(window, st.game.game_id)


def remove_key(window):
    from gg_desktop import deals_net
    if window.confirm("Remove GG.deals key", "Remove your GG.deals API key from this PC? Key reseller prices stop showing."):
        deals_net.forget_key()
        state(window).keyshops = None
        show_game(window)


# ------------------------------------------------------------------ wishlist
def _save(window, settings):
    from core import save_settings
    try:
        save_settings(settings)
    except (OSError, ValueError) as exc:
        window.error("Wishlist not saved", str(exc))
        return False
    window.settings = settings
    return True


def add_to_wishlist(window):
    st, w = state(window), widgets(window)
    if st.game is None or w is None:
        return
    target = w.target.value() or None
    try:
        items = dc.add_item(dc.wishlist(window.settings), st.game, target)
    except ValueError as exc:
        window.error("Wishlist is full", str(exc))
        return
    if _save(window, dc.with_wishlist(window.settings, items)):
        w.status.setText(f"{st.game.title} is on your wishlist. Game Grave checks its price when it starts and every "
                         "hour while it runs, and tells you with a notice and a sound when it drops.")
        fill_wishlist(window)
        show_game(window)


def remove_from_wishlist(window):
    w = widgets(window)
    item = w.wish.currentItem() if w else None
    if item is None:
        return
    items = dc.remove_item(dc.wishlist(window.settings), item.data(Qt.UserRole))
    if _save(window, dc.with_wishlist(window.settings, items)):
        fill_wishlist(window)
        show_game(window)


def fill_wishlist(window):
    w = widgets(window)
    if w is None:
        return
    if hasattr(w, "side_toggle"):
        sync_side(window)                            # the Wishlist button shows the count
    items = dc.wishlist(window.settings)
    w.wish.clear()
    for i in items:
        line = f"{i['title']}\n{dc.price_text(i['best'])}" + (f" at {i['store']}" if i["store"] else "")
        if i["target"]:
            line += f"  ·  target {dc.price_text(i['target'])}"
        item = QListWidgetItem(line)
        item.setData(Qt.UserRole, i["game_id"])
        item.setData(Qt.UserRole + 1, i["thumb"])
        item.setToolTip("Double-click to see every store's price.")
        w.wish.addItem(item)
        picture(window, i["thumb"], QSize(92, 34))
    if not items:
        empty = QListWidgetItem("Nothing yet. Pick a game, then Add to wishlist.")
        empty.setFlags(Qt.NoItemFlags)
        w.wish.addItem(empty)
    when = window.settings.get(dc.CHECKED_KEY)
    every = "Checked when Game Grave starts and every hour, never while you play."
    w.checked.setText(("Last checked " + time.strftime("%b %d, %I:%M %p", time.localtime(float(when))) + ". " + every)
                      if when else every)
    w.check.setEnabled(bool(items) and not state(window).checking)
    sync_wish_buttons(window)
    refresh_pictures(window)


def sync_wish_buttons(window):
    w = widgets(window)
    if w is None:
        return
    chosen = w.wish.currentItem() is not None and bool(w.wish.currentItem().data(Qt.UserRole))
    w.show_wish.setEnabled(chosen)
    w.remove_wish.setEnabled(chosen)


def check_wishlist(window, manual=False):
    """Ask CheapShark for every wishlist game's price, update the list, and post a quiet notice for real drops."""
    st = state(window)
    items = dc.wishlist(window.settings)
    if st.checking or not items:
        return False
    from gg_desktop import deals_net
    st.checking = True
    _save(window, dict(window.settings, **{dc.CHECKED_KEY: time.time()}))
    w = widgets(window)
    if w is not None:
        w.check.setEnabled(False)
        w.checked.setText("Checking wishlist prices…")
    ids = [i["game_id"] for i in items]

    def done(kind, value):
        st.checking = False
        if kind == "error":
            fill_wishlist(window)
            if manual and widgets(window) is not None:
                widgets(window).checked.setText(value)
            return
        fresh, news = dc.refreshed(dc.wishlist(window.settings), value)
        _save(window, dc.with_wishlist(window.settings, fresh))
        fill_wishlist(window)
        notify_drops(window, news, manual)
    _run(window, lambda: deals_net.games(ids), done)
    return True


def notify_drops(window, news, manual=False):
    from gg_desktop import comfort
    if news:
        _save(window, dc.remember_drops(window.settings, news))
    if not news:
        if manual and widgets(window) is not None:
            widgets(window).status.setText("No price drops on your wishlist since the last check.")
        return
    play_chime(window)
    if len(news) <= 2:
        for title, message in news:
            comfort.notify(window, f"Price drop: {title}", message, "good", "tab:Deals")
    else:
        names = ", ".join(t for t, _ in news[:3]) + (f" and {len(news) - 3} more" if len(news) > 3 else "")
        comfort.notify(window, f"Price drops on {len(news)} wishlist games", names + ". Open Deals to see them.", "good",
                       "tab:Deals")


def install(window):
    """The quiet watch. A few seconds after start Deals loads the storefront and checks the wishlist and free games once
    (`startup`). Then every 15 minutes it asks for wishlist prices once the last check is an hour old, free games once it is 6+ hours old,
    and reloads the storefront once it is an hour old; never while a game, scan or clean-up is running."""
    if getattr(window, "reference_preview", False):
        return
    st = state(window)
    st.timer = QTimer(window)
    st.timer.setInterval(WATCH_TICK_MS)
    st.timer.timeout.connect(lambda: (watch_tick(window), refresh_front(window)))
    st.timer.start()
    QTimer.singleShot(FIRST_WATCH_MS, lambda: watch_tick(window))
    if os.environ.get("GAME_GRAVE_DEALS_STARTUP", "1") != "0":
        QTimer.singleShot(STARTUP_MS, lambda: startup(window))


def busy(window):
    try:
        from gg_desktop.autopsy_ui import game_running
        return bool(window.scanning or window.cleaning or game_running(window))
    except Exception:
        return True


def startup(window, tries=0):
    """Deals starts finding things on its own when Game Grave opens (owner, 2026-12-04: "deals should automatically start
    finding things on startup and not only after i click it"): today's storefront with its pictures and descriptions, the
    wishlist's prices and the free games check, once per start. Never while a game, scan or clean-up runs: it looks again
    every 30 seconds for about 20 minutes, then leaves it to the 30-minute watch."""
    st = state(window)
    if getattr(st, "started", False):
        return False
    if busy(window):
        if tries < STARTUP_TRIES:
            QTimer.singleShot(STARTUP_RETRY_MS, lambda: startup(window, tries + 1))
        return False
    st.started = True
    load_front(window)
    if dc.free_alerts_on(window.settings):
        check_free(window)
    if dc.wishlist(window.settings):
        check_wishlist(window)
    return True


def refresh_front(window, now=None):
    """The storefront again once it is an hour old, while Game Grave runs (never while a game, scan or clean-up runs)."""
    st = state(window)
    if not getattr(st, "started", False) or busy(window):
        return False
    if (now if now is not None else time.time()) - st.front_at < FRONT_HOURS * 3600:
        return False
    load_front(window, force=True)
    return True


def watch_tick(window, now=None):
    """Followed (wishlist) games every hour, free game alerts every 6 hours, never while a game, scan or clean-up runs."""
    if busy(window):
        return False
    ran = False
    if dc.free_alerts_on(window.settings) and dc.free_due(window.settings, now):
        ran = check_free(window, now) or ran
    if dc.wishlist(window.settings) and dc.due(window.settings, now):
        ran = check_wishlist(window) or ran
    return ran


def check_free(window, now=None):
    """Free game alerts (owner, 2026-11-27): one quiet notice when a store starts giving a game away."""
    st = state(window)
    if getattr(st, "checking_free", False):
        return False
    from gg_desktop import comfort, deals_net
    st.checking_free = True
    _save(window, dict(window.settings, **{dc.FREE_CHECKED_KEY: now if now is not None else time.time()}))

    def done(kind, value):
        st.checking_free = False
        if kind == "error":
            return
        updated, fresh = dc.free_update(window.settings, value, now)
        _save(window, updated)
        message = dc.free_message(fresh)
        if message:
            play_chime(window)
            comfort.notify(window, message[0], message[1], "good", "tab:Deals")
    _run(window, deals_net.free_now, done)
    return True


def toggle_free_alerts(window, on):
    _save(window, dict(window.settings, **{dc.FREE_ALERTS_KEY: bool(on)}))
    w = widgets(window)
    if w is not None:
        w.status.setText("Game Grave will tell you quietly when a store gives a game away." if on else
                         "Free game alerts are off. The Free to keep row still shows today's giveaways.")


# ------------------------------------------------------------------ follow, "Not interested" and the chime (owner, 2026-12-12:
# "if you follow a game when a deal become available and you have the app open you should recieve some sort of notification
# or sound effect or both... if you hover a mouse over something and click lets say 'not interested' it no longer appears")
CHIME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sounds", "deal_chime.wav")


def play_chime(window):
    """A short chime with a deal alert, unless the Deals switch is off. Windows' own player, asynchronous: it never waits,
    loads no video or audio library of Game Grave's, and a missing file or sound device stays silent."""
    if not dc.sound_on(window.settings) or getattr(window, "reference_preview", False):
        return False
    if os.environ.get("GAME_GRAVE_DEALS_SOUND") == "0":
        return False
    try:
        import winsound
        winsound.PlaySound(CHIME, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
        return True
    except Exception:
        return False


def _cards(window):
    w = widgets(window)
    parent = w.front_lay.parentWidget() if w is not None else None
    return [c for c in (parent.findChildren(DealCard) if parent else []) if isValid(c)]


def follow_from_card(window, deal):
    """Follow (or stop following) a storefront card's game: the same wishlist as Add to wishlist."""
    items = dc.wishlist(window.settings)
    following = dc.on_wishlist(items, deal.game_id)
    try:
        items = dc.remove_item(items, deal.game_id) if following else dc.follow_item(items, deal)
    except ValueError as exc:
        window.error("Wishlist is full", str(exc))
        return
    if not _save(window, dc.with_wishlist(window.settings, items)):
        return
    for card in _cards(window):
        if card.deal.game_id == deal.game_id:
            card.set_following(not following)
            card._show_hover(card.underMouse() or card.hasFocus())
    fill_wishlist(window)
    w = widgets(window)
    if w is not None:
        w.status.setText(f"Stopped following {deal.title}." if following else
                         f"Following {deal.title} at {dc.price_text(deal.price)}. Game Grave checks its price every hour "
                         "while it runs and tells you, with a notice and a sound, when a better deal appears.")


def not_interested(window, deal):
    """Hide a game from the storefront (every row it's in) and from free game alerts. Kept in settings; Undo right away,
    or Hidden games brings it back later. Following it is a separate choice and stays as it is."""
    if not _save(window, dc.hide(window.settings, deal.game_id, deal.title)):
        return
    st = state(window)
    st.last_hidden = deal
    for card in _cards(window):
        if card.deal.game_id == deal.game_id:
            card.off = True
            card.hide()
    w = widgets(window)
    if w is None:
        return
    for grid in w.front_lay.parentWidget().findChildren(ShowcaseGrid):
        grid.arrange(grid.width(), force=True)      # close the gap the hidden card left
    w.hidden_text.setText(f"{deal.title} won't show in Deals anymore.")
    w.hidden_bar.show()
    st.hide_stamp = getattr(st, "hide_stamp", 0) + 1
    mine = st.hide_stamp
    QTimer.singleShot(12000, lambda: _fade_bar(window, mine))
    _refresh_hidden_count(window)


def _fade_bar(window, stamp):
    w = widgets(window)
    if w is not None and isValid(w.hidden_bar) and getattr(state(window), "hide_stamp", 0) == stamp:
        w.hidden_bar.hide()


def undo_hide(window):
    deal = getattr(state(window), "last_hidden", None)
    w = widgets(window)
    if w is not None:
        w.hidden_bar.hide()
    if deal is None:
        return
    state(window).last_hidden = None
    unhide(window, [deal.game_id])


def unhide(window, game_ids):
    if _save(window, dc.unhide(window.settings, game_ids)):
        w = widgets(window)
        if w is not None:
            w.hidden_bar.hide()
            build_front(window, w.front_lay)


def _refresh_hidden_count(window):
    """The Hidden games button follows the count without rebuilding the rows (no jump in the page)."""
    w = widgets(window)
    if w is None:
        return
    count = len(dc.hidden(window.settings))
    caption = f"Hidden games ({count}): show again…"
    found = None
    for n in range(w.front_lay.count()):
        item = w.front_lay.itemAt(n).widget()
        if isinstance(item, QPushButton) and item.text().startswith("Hidden games"):
            found = item
    if found is not None:
        found.setText(caption)
        found.setAccessibleName(caption.replace("…", ""))
        return
    spot = max(0, w.front_lay.count() - 1)          # just above the closing stretch
    w.front_lay.insertWidget(spot, _button(caption, lambda: show_hidden(window),
                                           tip="Games you marked Not interested. Pick any to bring them back to Deals."),
                             0, Qt.AlignLeft)


def show_hidden(window):
    """Games marked Not interested, newest first; tick any to show them in Deals again."""
    from PySide6.QtWidgets import QDialog
    items = list(reversed(dc.hidden(window.settings)))
    dialog = QDialog(window)
    dialog.setWindowTitle("Hidden games")
    dialog.setStyleSheet(STYLE)
    dialog.resize(420, 460)
    lay = QVBoxLayout(dialog)
    lay.addWidget(_text("Games you marked Not interested. They stay off the storefront and out of free game alerts. "
                        "Search still finds them.", "dealsNote"))
    listing = QListWidget()
    listing.setObjectName("dealsList")
    listing.setAccessibleName("Hidden games")
    listing.setSelectionMode(QAbstractItemView.ExtendedSelection)
    for i in items:
        row = QListWidgetItem(i["title"])
        row.setData(Qt.UserRole, i["game_id"])
        listing.addItem(row)
    lay.addWidget(listing, 1)
    buttons = QHBoxLayout()
    buttons.addWidget(_button("Close", dialog.reject))
    buttons.addStretch(1)
    every = _button("Show all again", lambda: (unhide(window, [i["game_id"] for i in items]), dialog.accept()))
    picked = _button("Show selected again", lambda: (unhide(window, [r.data(Qt.UserRole) for r in listing.selectedItems()]),
                                                      dialog.accept()), primary=True)
    picked.setEnabled(False)
    listing.itemSelectionChanged.connect(lambda: picked.setEnabled(bool(listing.selectedItems())))
    buttons.addWidget(every)
    buttons.addWidget(picked)
    lay.addLayout(buttons)
    window._deals_hidden_dialog = dialog
    dialog.open()
    return dialog


# ------------------------------------------------------------------ the wishlist panel opens and closes (owner, 2026-12-12:
# "the wishlist should be something expandable not just always present on the left side")
SIDE_KEY = "deals_side_open"            # remembered; closed by default


def side_open(window):
    return bool(window.settings.get(SIDE_KEY, False)) if isinstance(window.settings, dict) else False


def sync_side(window):
    """The panel shows only on the storefront and only when opened; the button says what it does and how many games."""
    w = widgets(window)
    if w is None:
        return
    on_front = w.stack.currentIndex() == 0
    opened = side_open(window)
    w.side.setVisible(on_front and opened)
    count = len(dc.wishlist(window.settings))
    w.side_toggle.setVisible(on_front)
    w.side_toggle.blockSignals(True)
    w.side_toggle.setChecked(opened)
    w.side_toggle.blockSignals(False)
    w.side_toggle.setText(("Hide wishlist" if opened else "Wishlist") + (f" ({count})" if count else ""))
    w.side_toggle.setAccessibleName("Close the wishlist panel" if opened else "Open the wishlist panel")


def toggle_side(window, opened=None):
    opened = (not side_open(window)) if opened is None else bool(opened)
    _save(window, dict(window.settings, **{SIDE_KEY: opened}))
    sync_side(window)
    w = widgets(window)
    if w is not None and opened and w.side.isVisible():
        (w.results if w.results.isVisible() and w.results.count() else w.wish).setFocus()
