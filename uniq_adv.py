#!/usr/bin/env python3
"""uniq_adv - Advanced unique line filter. Zero deps."""
import sys
def main():
    count='-c' in sys.argv;only_dupes='-d' in sys.argv;only_uniq='-u' in sys.argv
    seen={};order=[]
    for line in sys.stdin:
        l=line.rstrip()
        if l not in seen:seen[l]=0;order.append(l)
        seen[l]+=1
    for l in order:
        if only_dupes and seen[l]<2:continue
        if only_uniq and seen[l]>1:continue
        if count:print(f'{seen[l]:>6} {l}')
        else:print(l)
if __name__=='__main__':main()
