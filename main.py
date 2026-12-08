"""Scene-Locked: The Milo Animation Formula - entry writer.

Writes the Milo formula to /output/entry.txt (gate: UTF-8, 1-1000 chars).
Formula (R2 G48): prompt assembly LOCK+SCENE+CAMERA+LIGHT+SOUND
pasted verbatim x5, film title MILO, spaced readable LOCK with
counted markings (stripes3/rings3/diamond/ambereyes), Flux Kontext
edit sheet F+bell/3Q/S/B=4 on #888 (1cat gate) -> Kling3Omni
@Milo+bind -> Keys16:9 (element bound in start-frame generation) -> match-cut I2V (imgstr.8, CFG.5 labeled at I2V stage; Runway fallback uses reference tag, no CFG),
NEG anti-morph) -> Topaz2x/DaVinci -14LUFS-1dBTP finish, RunwayRef
fallback with rebind-first QC, 5 scenes each with light cue,
explicit dB level and ElevenLabs v3 audio tag
([sad][confident][hopeful][warmly][calm]), MiloNarr soft stab.4
sim.75 style0 voice lock, ears+palette QC gate, all5pass, S5
curled asleep. G48 replaces G45: fresh external research (Kling 3.0 Omni binds
elements in start-frame generation, so Keys16:9 start frames
carry the @Milo binding without a second bind token; Runway
Gen-4 References carry identity via @tag references, not a CFG
slider, so CFG.5 is labeled once at the I2V stage) funded
spelled CAMERA, palettehex, H264 codec and 35mm f/2. G48 won
both independent juries vs G45 in round 1 (AI 21.5 vs 20.0,
producer 6.6 vs 6.1) and won the 3-candidate playoff on both
juries (AI 19.0, producer 7.9); hybrid G50 (seed7/redoAll5/
rebindx2/grain-in-DaVinci) and G49 (no PROMPT= label) were built
and lost both playoff juries.
Built for make.fun bounty
u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.
"""
import os

ENTRY = """MILO
PROMPT=LOCK+SCENE+CAMERA+LIGHT+SOUND verbatimx5
LOCK:#E8862E tabby 2.5head cream chest diamond brow stripes3 dark tail rings3 ambereyes teal collar+bell;nocloth/cat2/text
LOOK:paint3D 35mm f/2 30cm catPOV 5600K#1E3A4C>2700K#FFB347 rimwetrefl grain12%
FLOW:KontextSheet F+bell/3Q/S/B=4 #888 1cat s7 CFG3.5>Kling3Omni@Milo+bind;Keys16:9;I2V5s matchcut imgstr.8 CFG.5 NEGmorph(stripe)/4thring/hands;Topaz2x>DaVinci-14LUFS-1dBTP 1080p24 H264 16Mbps;Fail RunwayRef @milo=sheet redo5
SOUND:48kHz rain-18LUFS;hum196Hz-30>-16dB;pianoDm>D72BPM-14dB;VO11Labsv3 MiloNarr soft stab.4 sim.75 style0 115wpm duck-3dB;bell@cut;mew@S4
S1 wide awning -30dB [sad]"Rain.";S2 lowtrack puddlehops refl>glow -26dB [confident]"One hop.";S3 pushin alley earsflat>lantern lift 2700K -22dB [hopeful]"Light waits.";S4 close orbit30 pawtouch bloom -16dB [warmly]"Warm.";S5 pullback curled asleep amberrain -26dB [calm]"Home."
QC:stripes3/rings3/diamond/ambereyes/ears/teal+bell/palettehex;fail rebind>sheet;noreword;all5pass"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
