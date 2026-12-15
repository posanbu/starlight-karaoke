"""Inspect horizontal dark pixel rows in an 8-bit PNG crop.
Usage: python3 pixel_rows.py IMAGE.png X_START:X_END [...]
Used for staff-line and notehead alignment during manual proofreading.
"""
import struct,zlib,sys
b=open(sys.argv[1],'rb').read();i=8;chunks=[]
while i<len(b):
 n=struct.unpack('>I',b[i:i+4])[0];t=b[i+4:i+8];v=b[i+8:i+8+n];i+=12+n
 if t==b'IHDR':w,h,depth,ct,*_=struct.unpack('>IIBBBBB',v)
 if t==b'IDAT':chunks.append(v)
r=zlib.decompress(b''.join(chunks));channels={2:3,6:4,0:1}[ct];stride=w*channels;rows=[];prev=bytearray(stride);j=0
for y in range(h):
 f=r[j];j+=1;row=bytearray(r[j:j+stride]);j+=stride
 for x in range(stride):
  a=row[x-channels] if x>=channels else 0;bb=prev[x];c=prev[x-channels] if x>=channels else 0
  if f==1:v=a
  elif f==2:v=bb
  elif f==3:v=(a+bb)//2
  elif f==4:
   p=a+bb-c;pa=abs(p-a);pb=abs(p-bb);pc=abs(p-c);v=a if pa<=pb and pa<=pc else bb if pb<=pc else c
  else:v=0
  row[x]=(row[x]+v)%256
 rows.append(row);prev=row
for args in sys.argv[2:]:
 x1,x2=map(int,args.split(':'));ys=[y for y,row in enumerate(rows) if sum(row[x*channels]<140 for x in range(x1,x2))>0.7*(x2-x1)];groups=[]
 for y in ys:
  if groups and y==groups[-1][-1]+1:groups[-1].append(y)
  else:groups.append([y])
 print(args,[(g[0],g[-1]) for g in groups])
