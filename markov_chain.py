#!/usr/bin/env python3
"""markov_chain - Markov chain with transition matrix and steady state."""
import sys, random

def build_matrix(transitions):
    states=sorted(set(s for pair in transitions for s in pair[:2]))
    n=len(states); idx={s:i for i,s in enumerate(states)}
    matrix=[[0.0]*n for _ in range(n)]
    for fr,to,prob in transitions:
        matrix[idx[fr]][idx[to]]=prob
    return states, matrix

def steady_state(matrix, steps=1000):
    n=len(matrix)
    state=[1/n]*n
    for _ in range(steps):
        new=[0.0]*n
        for j in range(n):
            for i in range(n): new[j]+=state[i]*matrix[i][j]
        state=new
    return state

def simulate(states, matrix, start, steps=20):
    idx={s:i for i,s in enumerate(states)}
    current=start; path=[current]
    for _ in range(steps):
        i=idx[current]
        r=random.random(); cumul=0
        for j,p in enumerate(matrix[i]):
            cumul+=p
            if r<=cumul: current=states[j]; break
        path.append(current)
    return path

def demo():
    # Weather model
    transitions=[('Sunny','Sunny',0.8),('Sunny','Rainy',0.2),
                 ('Rainy','Rainy',0.6),('Rainy','Sunny',0.4)]
    states,matrix=build_matrix(transitions)
    print("Weather Markov Chain:")
    print(f"  States: {states}")
    for i,s in enumerate(states):
        print(f"  {s}: {['%.1f'%p for p in matrix[i]]}")
    ss=steady_state(matrix)
    print(f"\n  Steady state: {dict(zip(states,['%.3f'%p for p in ss]))}")
    path=simulate(states,matrix,'Sunny',30)
    print(f"\n  Simulation: {' -> '.join(path[:15])}...")

def main():
    args=sys.argv[1:]
    if not args or args[0]=='demo': demo()

if __name__=='__main__': main()
