from pathlib import Path
from zipfile import ZipFile
import sys
from xml.etree import ElementTree as E
src,out=map(Path,sys.argv[1:])
assert src.resolve()!=out.resolve()
with ZipFile(src) as zr:
 style=E.fromstring(zr.read('score_style.mss')); s=style.find('Style'); assert s is not None
 for key,val in {'pageWidth':'11.692913','pageHeight':'16.535433','pagePrintableWidth':'10.905511'}.items():
  e=s.find(key); assert e is not None; e.text=val
 with ZipFile(out,'x',compression=8) as zw:
  for name in zr.namelist():
   zw.writestr(name,E.tostring(style,encoding='utf-8',xml_declaration=True) if name=='score_style.mss' else zr.read(name))
with ZipFile(out) as z:
 assert z.testzip() is None
