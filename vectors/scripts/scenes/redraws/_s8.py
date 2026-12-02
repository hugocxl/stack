"""Isometric building blocks for slice s8 redraws, on top of the s9 frames and objects.

Every helper keeps surfaces on the axis planes or tilted about one horizontal axis, and
extrudes thickness along each plate's own normal.
"""
from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE, GUIDE, oval, rounded
from scenes.redraws._s9 import (Frame, accordion, arc_pts, arrow2, barcode, browser, bubble, calendar,
                                clipboard, clock, cylinder, front, hatch, laptop, lean, magnifier, monitor,
                                ring_plate, rod, route, side, smartphone, ticket, top, turned, watch)


def profile(frame, x, y, r, ink=EDGE):
    """A printed profile glyph: head and shoulders inside a ring."""
    frame.circle(x, y, r, ink)
    frame.circle(x, y + r*.22, r*.3, ink)
    frame.line(arc_pts(x, y - r*.52, r*.5, 160, 20, 12), ink)


def card_stand(s, x=0, y=0, w=96, h=70, ink=EDGE):
    """An index card standing upright in the slot of a wooden desk holder. Returns the card frame."""
    s.box(x - 8, y - 16, 0, w + 16, 30, 12, 4)
    front(s, x - 8, y + 14, 0).line([(6, 6), (w + 10, 6)], GUIDE)
    s.box(x - 2, y - 3, 12, w + 4, 4, .01, .5)
    card = front(s, x, y, 8)
    card.plate(rounded(0, 0, w, h, 4), 1.6, ink)
    return card


def task_face(card, w=96, h=70, *, checked=False, owner=False, date=False, check_ink=EDGE):
    """Checkbox, title, notes, and the optional owner row or date field of a task card."""
    card.rect(8, h - 22, 14, 14, 2.5, check_ink)
    if checked:
        card.glyph("check", 15, h - 15, 5, check_ink)
    card.line([(28, h - 13), (78, h - 13)], EDGE)
    card.line([(28, h - 20), (62, h - 20)], DETAIL)
    if owner:
        card.line([(8, 26), (w - 8, 26)], GUIDE)
        profile(card, 16, 14, 7, EDGE)
        card.line([(28, 15), (60, 15)], DETAIL)
    elif date:
        card.rect(8, 8, 40, 16, 2, EDGE)
        card.grid(12, 11, 12, 9, 3, 2, DETAIL)
        card.line([(28, 17), (44, 17)], DETAIL)
    else:
        card.rules(8, 30, [72, 56, 64], 7, GUIDE)


def task(s, state=None, *, checked=False, owner=False, date=False, check_ink=EDGE, ink=EDGE):
    """The shared task card in its desk holder, with an optional state badge at its status corner."""
    from scenes.redraws._kit import badge
    card = card_stand(s, 0, 0, 96, 70, ink)
    task_face(card, owner=owner, date=date, checked=checked, check_ink=check_ink)
    if state:
        badge(s, state, 96, 4, 76, 13)
    return card


def envelope(s, x=0, y=0, z=0, w=110, d=70, flap=60, ink=EDGE):
    """An open envelope lying flat with its flap folded back and up. Returns the pocket frame."""
    back = top(s, x, y + d, z)
    back.plate([(0, 0), (w, 0), (w, d), (0, d)], 1.6, ink)
    f = Frame(s, (x, y, z + 1.6), (1, 0, 0), (0, -cos(radians(flap)), sin(radians(flap))))
    f.plate([(0, 0), (w, 0), (w/2, d*.55)], 1.2, ink)
    return back


def envelope_front(s, x, y, z, w, d, ink=EDGE):
    """The front pocket of an open envelope, drawn after its contents."""
    p = top(s, x, y + d, z + 2.2)
    p.plate([(0, 0), (w, 0), (w, d*.7), (w/2, d*.42), (0, d*.7)], 1, ink)
    p.line([(0, 0), (w*.36, d*.36)], DETAIL)
    p.line([(w, 0), (w*.64, d*.36)], DETAIL)
    return p


def book(s, x=0, y=0, z=0, w=70, d=96, rise=6, cover=4):
    """An open hardcover lying flat. Returns (left page, right page)."""
    s.box(x - cover, y - cover, z, 2*w*.995 + 2*cover, d + 2*cover, 3.5, 3)
    for k in range(3):
        s.line([(x + 2, y + d + 1, z + 3.5 + k*1.2), (x + 2*w - 2, y + d + 1, z + 3.5 + k*1.2)], GUIDE)
    (left, right), _ = accordion(s, x, y, z + 3.5, 2, w, d, rise)
    return left, right


def closed_book(s, x=0, y=0, z=0, w=80, d=104, h=16, ink=EDGE):
    """A closed hardcover lying flat with page edges showing. Returns the cover frame."""
    s.box(x, y, z, w, d, h, 2, ink)
    f = front(s, x, y + d, z)
    for k in range(1, 4):
        f.line([(4, k*h/4), (w - 3, k*h/4)], GUIDE)
    sd = side(s, x + w, y + d, z)
    for k in range(1, 4):
        sd.line([(3, k*h/4), (d - 3, k*h/4)], GUIDE)
    cover = top(s, x, y + d, z + h)
    cover.line([(8, 0), (8, d)], DETAIL)
    return cover


def lanyard_badge(s, x=0, y=0, z=0, w=64, h=92, ink=EDGE):
    """A credential in a clear holder hanging from a two-strap lanyard and clip. Returns the card frame."""
    for x0 in (x + 10, x + w - 10):
        rod(s, (x0, y - 4, z + h + 56), (x + w/2 + (4 if x0 > x + w/2 else -4), y - 4, z + h + 10), 2.6)
    s.box(x + w/2 - 7, y - 6, z + h + 2, 14, 6, 10, 2)
    rod(s, (x + w/2, y - 3, z + h - 2), (x + w/2, y - 3, z + h + 2), 2)
    holder = front(s, x, y, z)
    holder.plate(rounded(0, 0, w, h, 6), 3, ink)
    holder.rect(w/2 - 7, h - 8, 14, 3, 1.5, DETAIL)
    return holder.at(0, 0, 0).raised(rounded(4, 4, w - 8, h - 16, 4), .8)


def desk_mic(s, x=0, y=0, z=0, h=58, ink=EDGE):
    """A broadcast microphone on a weighted desk stand with a ribbed capsule."""
    turned(s, [(22, 0), (22, 3), (17, 5), (3, 6), (2.6, h*.5), (.01, h*.5)], x, y, z)
    turned(s, [(.01, 0), (9, 2), (12, 9), (12, 32), (9, 39), (.01, 41)], x, y, z + h*.5, ink)
    for k in range(5):
        s.ellipse(x, y, z + h*.5 + 12 + k*4, 11.8, 11.8, DETAIL, -45, 135)
    s.ellipse(x, y, z + h*.5 + 9, 12, 12, EDGE, -45, 135)


def player(s, x=0, y=0, z=0, w=140, h=84):
    """A flat-screen display on two feet. Returns the glass frame."""
    for fx in (x + 16, x + w - 16):
        s.box(fx - 10, y - 24, z, 20, 28, 3, 2)
        s.box(fx - 2, y - 10, z + 3, 4, 4, 10, 1)
    tv = front(s, x, y, z + 12)
    tv.plate(rounded(0, 0, w, h, 4), 6)
    tv.rect(5, 5, w - 10, h - 10, 2, DETAIL)
    return tv.at(5, 5)


def globe(s, cx=0, cy=0, base=0, R=34, ink=EDGE):
    """A desk globe on a turned foot with a half-meridian arm, its graticule on the axis planes."""
    turned(s, [(18, 0), (18, 3), (11, 5), (3, 7), (2.4, 14), (.01, 14)], cx, cy, base)
    c = base + 18 + R
    arm = front(s, cx, cy - 2, c)
    arm.line(arc_pts(0, 0, R + 5, -110, 110, 40), EDGE)
    turned(s, [(.01, -R), (R*.5, -R*.866), (R*.866, -R*.5), (R, 0), (R*.866, R*.5), (R*.5, R*.866), (.01, R)], cx, cy, c, ink)
    s.ellipse(cx, cy, c, R, R, DETAIL, -45, 135)
    for k in (.5, -.5):
        s.ellipse(cx, cy, c + R*k, R*.866, R*.866, GUIDE, -45, 135)
    front(s, cx, cy, c).line(arc_pts(0, 0, R, -90, 90, 30), DETAIL)
    side(s, cx, cy, c).line(arc_pts(0, 0, R, 90, 270, 30), GUIDE)
    return c


def moon(frame, x, y, r, ink=EDGE):
    """A crescent printed on a frame."""
    outer = arc_pts(x, y, r, 70, 290, 24)
    inner = arc_pts(x + r*.5, y, r*.82, 250, 110, 20)
    frame.loop(outer + inner, ink)


def receipt(frame, w=50, h=90, ink=EDGE, teeth=True):
    """A slip of paper with a torn top on a frame."""
    top_edge = [(w - k*w/12, h + (2.5 if k % 2 else 0)) for k in range(13)] if teeth else [(w, h), (0, h)]
    frame.plate([(0, 0), (w, 0)] + top_edge, .8, ink)
    return frame


__all__ = ["BOLD", "DETAIL", "EDGE", "GUIDE", "Frame", "accordion", "arc_pts", "arrow2", "barcode", "book",
           "browser", "bubble", "calendar", "card_stand", "clipboard", "clock", "closed_book", "cylinder",
           "desk_mic", "envelope", "envelope_front", "front", "globe", "hatch", "lanyard_badge", "laptop",
           "lean", "magnifier", "moon", "monitor", "player", "profile", "receipt", "ring_plate", "rod", "route", "side",
           "smartphone", "task", "task_face", "ticket", "top", "turned", "watch"]
