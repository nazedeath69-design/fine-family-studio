# The wedding (11:40 to 13:20 of SCRIPT_3.md): the yard by lantern light, the bride, the groom, the guests. Shots here start with g_ ; the dance is in dance.py and uses place, bride, groom.
from arrows import *
import temple as TP
FEAST_ = (((255, 200, 130), .14), ((150, 70, 90), .08), ((30, 24, 90), .28))   # light on the people
def place(c, V, T, guests=1, flash=0.):   # the whole wedding behind the couple: yard, lanterns, tables, guests. guests 0 = nobody, 1 = they watch the dance. flash 0..1 = firelight on everything
    TP.YARD['night'](c, V, T)
def bride(c, V, x, d, p, T, z=0., **k): who(c, V, 'runa', x, d, p, T, z, FEAST_, **k)
def groom(c, V, x, d, p, T, z=0., **k): man(c, V, 'kaen', x, d, {**dict(P(), prop=None, cuff=1, wind=.10), **p}, T, z, FEAST_, **k)
SHOTS_, SAY_, CUES_ = [], [], []
