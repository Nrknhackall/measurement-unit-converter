# Measurement Unit Converter

Convert common length, mass, volume, and temperature units offline with decimal arithmetic. Units are explicit; incompatible categories are rejected. US customary volume definitions are used for `tsp`, `tbsp`, `cup`, and `gal`.

```powershell
py -3.12 .\measurement_unit_converter.py 12.5 mi km
py -3.12 .\measurement_unit_converter.py 32 F C
py -3.12 -m unittest discover -s tests -v
```

Output is rounded to six decimal places. Non-temperature quantities must be non-negative; temperature may be negative. This is a general conversion aid, not a calibration instrument.

Values that exceed the converter's decimal arithmetic precision return an error instead of an uncaught arithmetic traceback.
