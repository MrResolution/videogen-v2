"""This episode's soundtrack:  python3 episodes/<this folder>/mix.py   (from the project root). Writes public/<id>/audio/mix.wav."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(HERE, "../..")); sys.path.insert(0, "engine/audio")
from soundtrack import Soundtrack
s = Soundtrack(HERE)
s.outside([(0, 4)]); s.bed(.3, 4, s.MIN, .6, pad=.8)     # the place: wind, worried chords
s.reveal(5.4); s.scratch(5, 1.2)                          # the number lands, the pen signs
s.bed(7, 10.3, s.EXP, .5, pulse=.75, pad=.4, dens=4)      # explaining
s.whoosh(10.4, 1.0, .022, 300, 3000); s.theme(10.6, .9, upto=4)   # the memory
s.bed(12.5, 15.8, s.MAJ, .7); s.subscribe(12.8, 14.2, 15.0)
s.foley_from("story.tsx")
s.write(lead=[(10.5, 12.5)])
