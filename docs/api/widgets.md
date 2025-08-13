# lib.widgets

PyQt4-based Matplotlib widgets.

## class MatplotlibWidget(QWidget)
- plot(*args, **kwargs)
- clear()
- update()
- onPick(event)
- axes, fig, toolbar attributes

## class PlotWindow(QMainWindow)
- plot(dataFrame)
- getAxes(), getFigure(), update()

## class MainForm(QMainWindow)
Demo form instantiating MatplotlibWidget.

Example:
```python
# Requires PyQt4 and a running Qt event loop
from lib.widgets import PlotWindow
win = PlotWindow()
# win.plot(df)
```