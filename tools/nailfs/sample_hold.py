import json, subprocess, build_fs as B, build_make
spec = dict(view='hold', hand=True, camA={'p': [-6.4, 2.2, 10.0]}, camB={'p': [-5.2, 1.9, 8.8]},
  keys=[[0, {'nailLen': 0.12, 'grip': 0, 'handIn': 0, 'lift': 0}], [0.15, {'nailLen': 0.12, 'grip': 0, 'handIn': 1, 'lift': 0}],
        [0.3, {'nailLen': 0.12, 'grip': 1, 'handIn': 1, 'lift': 0}], [0.48, {'nailLen': 0.12, 'grip': 1, 'handIn': 1, 'lift': 0.65}],
        [0.6, {'nailLen': 0.12, 'grip': 1, 'handIn': 1, 'lift': 0.65}], [0.78, {'nailLen': 0.12, 'grip': 1, 'handIn': 1, 'lift': 0}],
        [0.9, {'nailLen': 0.12, 'grip': 0, 'handIn': 1, 'lift': 0}], [1, {'nailLen': 0.12, 'grip': 0, 'handIn': 0.6, 'lift': 0}]])
s = B.V['2027-01-19'][1][2]
sc = dict(a=s['a'], b=s['b'], voice=s['voice'], spec=spec, ov=B.band('握ってから上げる・着いてから離す'), at=0.3, min=3.5)
D = max(3.5, B.dur(B.wav('2027-01-19', 2)) + 0.5)
json.dump([{'name': 'hold_sample', 'secs': round(D, 3), 'spec': spec}], open('jobsH.json', 'w'), ensure_ascii=False)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'make':
        V = {'2027-01-19s': ('爪のケア⑤', [sc])}
        import os
        os.makedirs('frames', exist_ok=True)
        if not os.path.exists('frames/2027-01-19s_0'): os.symlink(os.path.abspath('frames/hold_sample'), 'frames/2027-01-19s_0')
        build_make.run(V, {'2027-01-19s': B.TITLE['2027-01-19']}, ['2027-01-19s'], B.HERE, 15, lambda d, i: B.wav('2027-01-19', 2))
