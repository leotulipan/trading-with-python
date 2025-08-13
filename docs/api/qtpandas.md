# lib.qtpandas

Integrate pandas DataFrame with PyQt4 models and views.

## class DataFrameModel(QAbstractTableModel)
- setFormat(fmt)
- setDataFrame(df)
- signalUpdate()
- appendRow(index, data=0)
- rowCount(), columnCount(), headerData(), data()
- sort(nCol, order)

## class TableView(QTableView)
Extended table with context menu and deleteRow hook.

## class DataFrameWidget(QWidget)
Convenience widget with a QTableView backed by a DataFrameModel.
- setFormat(fmt)
- fitColumns()
- setDataFrame(df)
- resizeColumnsToContents()
- insertRow(index, data=None)

Example:
```python
# Requires PyQt4
from lib.qtpandas import DataFrameWidget
from pandas import DataFrame
w = DataFrameWidget()
w.setDataFrame(DataFrame({'x':[1,2], 'y':[3,4]}))
```