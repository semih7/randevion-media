"""12 Aralık reel3 (güzellik/spa) müziği: 96 BPM, videonun sahne/öğe zamanlarına kilitli.
Kullanım: python3 tools/compose_reel3_1212.py out.mid  → fluidsynth ile render."""
import mido, sys
BPM=96; TPB=480; B=60/BPM
ev=[]  # (beat, kind, ch, note, vel, durbeats)
def N(beat,ch,note,vel,dur): ev.append((beat,ch,note,vel,dur))
progs={0:4,1:38,2:89,3:12,4:9,5:47,6:119,7:48}  # epiano, synthbass, warm pad, marimba, glock, timpani, reverse cym, strings
A,F,C,G=[57,60,64],[53,57,60],[48,52,55,60],[55,59,62]
chord={0:A,1:F,2:C,3:G}
root={0:45,1:41,2:36,3:43}
# --- intro bar (0-4): hook. Sparkle hit at 0 so there's sound immediately.
for i,n in enumerate([76,81,84,88]): N(0+i*0.06,4,n,92,1.5)
N(0,9,36,100,0.5); N(0,9,49,70,2)
for n in A: N(0,2,n+12,70,4)
for b in [1,2,3,3.5]: N(b,9,70,55,0.25)      # shaker pickup
# transition whoosh into bar 2 (lands at beat 4 = 2.5 s)
N(4-1.3/B,6,60,80,1.3/B)
# --- groove bars 2-3 (4-12) + end section (18-22.5)
def groove(b0,b1,ch_seq):
    b=b0
    while b<b1-1e-6:
        bar=int((b-b0)//4); c=ch_seq[bar%len(ch_seq)]
        for q in range(4):
            t=b+q
            if q in (0,2): N(t,9,36,108,0.5)
            if q==2: N(t+0.5,9,36,80,0.25)
            if q in (1,3): N(t,9,39,95,0.5)
            N(t,9,42,70,0.25); N(t+0.5,9,46 if q==3 else 42,62,0.25)
            # bass 8ths
            N(t,1,root[c],100,0.45); N(t+0.5,1,root[c]+(12 if q%2 else 0),85,0.45)
            # epiano offbeat stabs
            for n in chord[c]: N(t+0.5,0,n+12,74,0.4)
        for n in chord[c]: N(b,2,n+12,58,4)
        b+=4
groove(4,12,[1,2])            # F, C
# element hits: title (beat 4) + 4 calendar rows (beats 5,6,7,8) → marimba F-chord arpeggio rising
N(4,3,77,100,1)
for i,n in enumerate([77,81,84,89]): N(5+i,3,n,108,1)
# --- conflict bar (12-18): "Bu saat dolu" at beat 12 → drums drop, timpani + low strings
N(12,5,43,120,2); N(12,9,49,60,2); N(12,7,43,90,6); N(12,7,50,80,6)
for n in G: N(12,2,n+12,72,6)
N(12,1,43,95,4); N(16,1,43,95,2)
for k in range(12): N(12+k*0.5,9,42,48,0.25)
N(13,3,79,90,1)  # label (beat 13)
for i,n in enumerate([91,95,98]): N(14+i,4,n,110,1.5)   # 3 free slots, glock ding at beats 14,15,16
for k in range(8): N(16+k*0.25,9,38,50+k*8,0.25)          # snare roll into drop
N(18-1.3/B,6,60,95,1.3/B)                                  # riser lands on drop
# --- drop / end (18-24): logo at 18, line 19, button 20, info 21. F G | C ring
N(18,9,49,115,3); N(18,9,36,120,0.5)
seq=[(18,1),(20,3)]
for b0,c in seq:
    for q in range(2):
        t=b0+q
        N(t,9,36,108,0.5); N(t+1 if False else t,9,42,70,0.25); N(t+0.5,9,42,62,0.25)
        if q==1: N(t,9,39,95,0.5)
        N(t,1,root[c],100,0.45); N(t+0.5,1,root[c]+12,85,0.45)
        for n in chord[c]: N(t+0.5,0,n+12,76,0.4)
    for n in chord[c]: N(b0,2,n+12,62,2)
for i,n in enumerate([84,88,91]): N(19+i,3,n,96,1)          # line, button, info
# final C chord ring (22-24)
N(22,9,49,90,2); N(22,9,36,100,0.5); N(22,1,36,100,2)
for n in C: N(22,0,n+12,90,2); N(22,2,n+12,70,2)
N(22,4,84,100,2); N(22.08,4,88,90,2); N(22.16,4,91,85,2)
# --- write MIDI
m=mido.MidiFile(ticks_per_beat=TPB); tr=mido.MidiTrack(); m.tracks.append(tr)
tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM),time=0))
msgs=[(0,mido.Message('program_change',channel=c,program=p)) for c,p in progs.items()]
msgs+= [(0,mido.Message('control_change',channel=c,control=91,value=v)) for c,v in [(0,50),(2,70),(3,45),(4,60),(7,60)]]
msgs+= [(0,mido.Message('control_change',channel=c,control=7,value=v)) for c,v in [(0,88),(1,100),(2,72),(3,105),(4,96),(5,110),(6,92),(7,80),(9,110)]]
for b,ch,n,v,d in ev:
    msgs.append((int(round(b*TPB)),mido.Message('note_on',channel=ch,note=n,velocity=v)))
    msgs.append((int(round((b+d)*TPB))-1,mido.Message('note_off',channel=ch,note=n,velocity=0)))
msgs.sort(key=lambda x:(x[0],x[1].type=='note_on'))
last=0
for t,msg in msgs: tr.append(msg.copy(time=max(0,t-last))); last=max(last,t)
m.save(sys.argv[1])
