import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator
import cycler
import numpy as np


# Font selection:
# - "figtree": the KTH font
# - "EB Garamond": alternative to Times New Roman
# - "heuristica": alternative to Times New Roman
# - "libertinus serif": default Typst font
#
# import matplotlib.font_manager
# matplotlib.font_manager.findSystemFonts(fontpaths=None, fontext='ttf')
#
# Remove ~/.cache/matplotlib/* or you will have an awful time


# Figsize:
# - Width=3.5 (inches) for plots in a double column paper
#
#
#

DutchField = [
    "#e60049", "#0bb4ff", "#50e991",
    "#e6d800", "#9b19f5", "#ffa300",
    "#dc0ab4", "#b3d4ff", "#00bfa0"
]

kth_colors = {
  "primary": {
    "white": "#FFFFFF",
    "sand": "#EBE5E0",
    "kth_blue": "#004791",
    "sky_blue": "#6298D2",
    "navy": "#000061",
    "light_blue": "#DEF0FF",
    "digital_blue": "#0029ED",
  },
  "secondary": {
    "green": {
      "dark": "#0D4A21",
      "normal": "#4DA060",
      "light": "#C7EBBA",
    },
    "turquoise": {
      "dark": "#1C434C",
      "normal": "#339C9C",
      "light": "#B2E0E0",
    },
    "brick": {
      "dark": "#78001A",
      "normal": "#E86A58",
      "light": "#FFCCC4",
    },
    "yellow": {
      "dark": "#A65900",
      "normal": "#FFBE00",
      "light": "#FFF0B0",
    },
    "grey": {
      "dark": "#323232",
      "normal": "#A5A5A5",
      "light": "#E6E6E6",
    },
    "broken_black": "#212121",
    "broken_white": "#FCFCFC"
  }
}

DEFAULT_RC_PARAMS = {
      "figure": {
         "facecolor": "#00000000",
         "figsize": (8, 6),
      },
      "font": {
        "family": "heuristica",
        "size": 9
      },
      "xtick": {
        "direction": "in"
      },
      "ytick": {
        "direction": "in"
      },
      "grid": {
        "linestyle": [1.0, 2.0],
        "linewidth": 0.8
      },
      "legend": {
         "fancybox": False,
         "edgecolor": "#000000",
         "borderaxespad": 0,
         "facecolor": "#FFFFFF",
         "framealpha": 1
      },
      "axes": {
         "prop_cycle": cycler.cycler(color=[DutchField[1], DutchField[0], DutchField[2], DutchField[3]]),
         "facecolor": "#FFFFFF"
      },
      "lines": {
         "linewidth": 2,
         "markersize": 3
      },
}


class Style:
  def __init__(self):
    self.rc_params = {}


  @classmethod
  def ieee_double_columns(cls):
    out = cls.default()
    out.rc_params["figure"]["figsize"] = (3.5, 3)
    out.rc_params["font"]["size"] = 8
    out.rc_params["savefig"] = { "dpi":  400}
    return out


  @classmethod
  def default(cls):
    out = cls()
    out.rc_params = DEFAULT_RC_PARAMS
    return out


  def apply(self):
     for (key, values) in self.rc_params.items():
        plt.rc(key, **values)


  def add_minor_ticks(self, *axes, axis="both"):
    for ax in axes:
      if type(ax) == np.ndarray:
        for x in ax:
          if axis == "x" or axis == "both":
            x.xaxis.set_minor_locator(AutoMinorLocator())

          if axis == "y" or axis == "both":
            x.yaxis.set_minor_locator(AutoMinorLocator())
      else:
        if axis == "x" or axis == "both":
          ax.xaxis.set_minor_locator(AutoMinorLocator())

        if axis == "y" or axis == "both":
          ax.yaxis.set_minor_locator(AutoMinorLocator())


def figure(*x, **y):
  return plt.figure(*x, layout="tight", **y)

def subplots(*x, **y):
  return plt.subplots(*x, layout="tight", **y)
    
MINOR_GRID_CONFIG = { "which": "minor", "linewidth": 0.3 }