from pipeline import demo
import argparse
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ['foreground','background','mask']: p.add_argument('--'+name,required=True)
    for name in ['x','y','width']: p.add_argument('--'+name,type=int,required=True)
    p.add_argument('--method',choices=['alpha','poisson'],default='alpha'); p.add_argument('--radius',type=int,default=7); p.add_argument('--threshold',type=float,default=.5); p.add_argument('--strength',type=float,default=0)
    demo(**vars(p.parse_args()))
