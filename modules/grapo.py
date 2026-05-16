from fontTools.ttLib.tables.S__i_l_f import attrs_attributes
from matplotlib.axes import Axes as T_axes
import numpy as np
from math import sqrt
from typing import Sequence, Dict, List, Tuple, Literal, Callable
import colorsys
import random

def regres_line( axes, A:float, B:float, umin:float = -10.0, umax:float=10.0, resolution:int=100,
                mode: Literal["x", "y", "xrev", "yrev"] = "x",
                color = "#EE9A4D", line_disp = True,
                error_disp = False, error_val = 1.0, error_label = "error" ) -> None:
  """
  Function modified axes object of figure regression line with possible draw error line.

  :param axes:
  :param A:
  :param B:
  :param umin:
  :param umax:
  :param resolution:
  :param mode:
  :param color:
  :param line_disp:
  :param error_disp:
  :param error_val:
  :param error_label:
  :return:
  """

  assert isinstance( axes, T_axes ), "Niepoprawny typ danych"
  assert mode in ["x", "y"], "Niepoprawny tryb"

  def pick_line(A, B, mode: Literal["x", "y", "xrev", "yrev"] = "x" , TX=0, TY=0) -> Callable[[float, float], float]:
    """
      line selector

      mode:
        x -> y(x) linepace normal x
        y -> x(y) linepace normal y
        xrev -> y(x) linepace reverse y
        yrev -> x(y) linepace revesee x
    """
    line = None

    if mode == "x":
      line = lambda u: A * (u - TX) + B + TY
    elif mode == 'y':
      line = lambda u: (u - B - TY) / A + TX
    elif mode == "xrev":
      line = lambda u: (u - B - TY) / A + TX
    elif mode == 'yrev':
      line = lambda u: A * (u - TX) + B + TY
    else:
      raise ValueError("Niepoprawny tryb")

    return line

  line = pick_line(A, B, mode)

  u = np.linspace(umin, umax, resolution)

  # dodanie lini regresji
  if line_disp:
    axes.plot( u, line(u), color=color, linestyle="-", label="regression" )

  # rysowanie błędu wzgledem regresji
  if error_disp:
    movx = error_val * A * sqrt( 1 / ( 1 + A**2) )
    movy = - error_val *sqrt( 1 / ( 1 + A**2) )

    # przesuniecie obszaru adekwatnie prostej regesji
    ur = np.linspace(umin+movx, umax+movx, resolution)
    ul = np.linspace(umin-movx, umax-movx, resolution)

    liner = pick_line(A, B, mode, movx, movy)
    linel = pick_line(A, B, mode, -movx, -movy)

    axes.plot( ur, liner(ur), color=color, linestyle="-.", label=error_label )
    axes.plot( ul, linel(ul), color=color, linestyle="-." )
  else:
    pass

  axes.legend(loc='center left', bbox_to_anchor=(1, 0.8) )


T_color = str

def generate_colors(n=1, seed=None,
                    saturation:Tuple[int, int]=(0.6, 0.9), lightness:Tuple[int, int]=(0.4, 0.7)
    )->T_color | Dict[int, T_color]:
    """
        Generation list of colora corelated with index
    :param n: amount of generated  values start from 0
    :param seed: colors base on seed
    :param saturation: values of (0, 1)
    :param lightness: values of (0, 1)
    :return:
    """

    """
      Generuje n matowych i jasnych kolorów w formacie HEX.

      saturation: niska (0.2 - 0.5) → matowe
      lightness:  wysoka (0.7 - 0.9) → jasne

      ::return Dict[int, str]
    """
    if seed:
        random.seed(seed)

    colors = []
    for _ in range(n):
        h = random.uniform(0, 1)         # losowy odcień
        s = random.uniform( *saturation )      # niska  saturacja → matowe
        l = random.uniform( *lightness )       # wysoka jasność → jasne

        r, g, b = colorsys.hls_to_rgb(h, l, s)
        hex_color = '#{:02x}{:02x}{:02x}'.format(
            int(r * 255), int(g * 255), int(b * 255)
        )
        colors.append(hex_color)

    # zwrot 1 koloru
    if n == 1:
      return colors[0]
    # zwrot serii kolorów
    else:
      return { i: c for i, c in enumerate(colors) }

print("Activate XY")

if __name__ == "__main__":
    import sys

    try:
        arg = int(sys.argv[1])
    except Exception as e:
        arg = 0

    print( ":->", arg, type(arg) )

    if arg == 1:
        print("Activate 1")
        print( generate_colors(n=10) )
    elif arg == 2:
        print( "Activate 2")
        import matplotlib.pyplot as plt
        from random import randint

        fig, axes = plt.subplots( nrows=1, ncols=1, figsize=(10,10) )

        x, y = [ randint(0,100) for _ in range(50) ], [ randint(0,100) for _ in range(50) ]

        axes.plot( x, y, "o" )
        regres_line( axes, 0, 50, 0, 100, error_val=50, error_disp=True )

        fig.show( )
        input("Press Enter to continue...")
