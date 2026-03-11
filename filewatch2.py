#!/usr/bin/env python3
"""filewatch2 - Watch directory for new files. Zero deps."""
import sys,os,time
def main():
    path=sys.argv[1] if len(sys.argv)>1 else '.'
    known=set()
    for r,_,fs in os.walk(path):
        for f in fs:known.add(os.path.join(r,f))
    print(f'Watching {path} ({len(known)} files)...')
    try:
        while True:
            time.sleep(1)
            for r,_,fs in os.walk(path):
                for f in fs:
                    fp=os.path.join(r,f)
                    if fp not in known:print(f'NEW: {fp}');known.add(fp)
    except KeyboardInterrupt:pass
if __name__=='__main__':main()
