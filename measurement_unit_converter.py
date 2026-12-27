"""Convert common measurements using Decimal arithmetic."""
from __future__ import annotations
from decimal import Decimal, DecimalException, InvalidOperation, ROUND_HALF_UP
import argparse

UNITS={
"mm":("length",Decimal("0.001")),"cm":("length",Decimal("0.01")),"m":("length",Decimal("1")),"km":("length",Decimal("1000")),"in":("length",Decimal("0.0254")),"ft":("length",Decimal("0.3048")),"mi":("length",Decimal("1609.344")),
"mg":("mass",Decimal("0.001")),"g":("mass",Decimal("1")),"kg":("mass",Decimal("1000")),"oz":("mass",Decimal("28.349523125")),"lb":("mass",Decimal("453.59237")),
"ml":("volume",Decimal("1")),"l":("volume",Decimal("1000")),"tsp":("volume",Decimal("4.92892159375")),"tbsp":("volume",Decimal("14.78676478125")),"cup":("volume",Decimal("236.5882365")),"gal":("volume",Decimal("3785.411784")),
"c":("temperature",None),"f":("temperature",None),"k":("temperature",None)}

def dec(value):
    try: n=Decimal(str(value))
    except (InvalidOperation,ValueError) as exc: raise ValueError("value must be numeric") from exc
    if not n.is_finite(): raise ValueError("value must be finite")
    return n

def convert(value,source:str,target:str)->Decimal:
    source,target=source.lower(),target.lower()
    if source not in UNITS or target not in UNITS: raise ValueError("unknown unit")
    category,factor=UNITS[source]; out_category,out_factor=UNITS[target]
    if category!=out_category: raise ValueError("source and target units must be in the same category")
    amount=dec(value)
    if category!="temperature" and amount<0: raise ValueError("length, mass, and volume cannot be negative")
    try:
        if source=="c": base=amount
        elif source=="f": base=(amount-32)*Decimal(5)/Decimal(9)
        elif source=="k": base=amount-Decimal("273.15")
        else: base=amount*factor
        if target=="c": result=base
        elif target=="f": result=base*Decimal(9)/Decimal(5)+32
        elif target=="k": result=base+Decimal("273.15")
        else: result=base/out_factor
        return result.quantize(Decimal("0.000001"),rounding=ROUND_HALF_UP)
    except DecimalException as exc:
        raise ValueError("value exceeds supported conversion precision") from exc

def main():
    parser=argparse.ArgumentParser(description="Convert length, mass, volume, and temperature units offline.")
    parser.add_argument("value"); parser.add_argument("source"); parser.add_argument("target"); args=parser.parse_args()
    try: result=convert(args.value,args.source,args.target)
    except ValueError as exc: print(f"error: {exc}"); return 2
    print(f"{args.value} {args.source} = {result:f} {args.target}"); return 0

if __name__=="__main__": raise SystemExit(main())
