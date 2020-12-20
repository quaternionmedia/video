#!/bin/python3

from sys import argv
from subprocess import run
from csv import reader
from pprint import pprint

def seconds(t):
    return sum(x * round(float(s), 2) for x, s in zip([3600, 60, 1], t.split(":")))

def main():
    edl = []
    infiles = set()
    with open(argv[1], 'r') as f:
        csvReader = reader(f)
        for row in csvReader:
            edl.append(row)
            infiles.add(row[0])

    pprint(edl)
    print(infiles)
    clips = []
    meta = [';FFMETADATA1\n', 'title=Xmas2\n', 'artist=Harbert Home Videos\n\n']
    t = 0
    for clip in edl:
        clips.append(f'file {clip[0]}\ninpoint {clip[1]}\noutpoint {clip[2]}\n\n')
        meta.append('[CHAPTER]\n')
        meta.append('TIMEBASE=1/1\n')
        meta.append(f'START={t}\n')
        end = t + seconds(clip[3])
        meta.append(f'END={end}\n')
        meta.append(f'title={clip[4]}\n\n')
        t = end
    with open('test.ffconcat', 'w') as f:
        f.write(''.join(clips))
    with open('test.ffmeta', 'w') as f:
        f.write(''.join(meta))
    run([
        'ffmpeg', '-f', 'concat',
        '-i', 'test.ffconcat',
        '-c', 'copy',
        'xmas2.mp4'
    ])
    run([
        'ffmpeg', '-i', 'xmas2.mp4',
        '-i', 'test.ffmeta',
        '-map_metadata', '1',
        '-c', 'copy',
        'xmas2b.mp4'
    ])
        

if __name__ == '__main__':
    main()