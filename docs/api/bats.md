# lib.bats

Download and parse BATS short sale volume files.

## fileName2date(fName)
Extract date from filename.

## date2fileName(date)
Return standardized filename for a given date.

## downloadUrl(date)
Build source URL for a date.

## class BATS_Data(dataDir)
- updateDb(): download missing days based on SPY business dates
- loadDate(date): load one day from local ZIP
- loadData(): load all available dates into a DataFrame of short ratios

Example:
```python
from lib.bats import BATS_Data
b = BATS_Data('/data/bats')
b.updateDb()
short_ratio = b.loadData()
```