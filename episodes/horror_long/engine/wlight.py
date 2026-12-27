# The Shorts' light (../horror_shorts/engine/light.py) on our widescreen canvas: same names, W=480, H=270.
import os
from engine.wpx import *
from engine.wpx import SHORTS
_s = open(os.path.join(SHORTS, 'engine', 'light.py')).read(); assert _s.count('from engine.px import *') == 1
exec(compile(_s.split("if __name__ == '__main__'")[0].replace('from engine.px import *', ''), 'light.py', 'exec'))
