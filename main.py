"""Scene-Locked: The Milo Animation Formula - entry writer.

Writes the Milo formula to /output/entry.txt (gate: UTF-8, 1-1000 chars).
Formula: locked character identity + locked look + locked sound mix,
Kling 3.0 image-to-video chain with last-frame continuity, Runway
Gen-4 fallback, 5 scenes, bounded QC retry gate. Built for make.fun bounty
u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.
"""
import os

ENTRY = """Milo:Rain
1 SHEET:front/side/back/leap/grey bg;pass=4/1cat
2 LOCKx5 verbatim:Milo/orange tabby #E8862E/2.5-head-tall/cream chest diamond/brow stripes3/dark tail rings3/amber eyes/teal collar+brass bell. No clothes/2nd cat/hands
3 LOOKx5:painterly 3D teal rain #1E3A4C/round lantern #FFB347 screen-right/cool rim left/wet reflection
4 GEN Kling 3.0 image2video/sheet ref/16:9/5s/image strength .8/seed7107/CFG0.5;chain last frame. Negative:morphing(stripes)/4th ring/recolor/2nd cat/text;Kling/QC fail? Runway Gen-4 sheet ref-strength .8/noCFG/seed7107/5s/16:9, redo all5
5 SOUND:rain -20LUFS;hum196Hz -26dB;piano G-E-D-G 72BPM-14dB;bell@cut 1x;no dialog;mew@S4 paw-touch;rain-26dB@S5. 1080p24 H.264
6 SCENES LOCK+LOOK:S1 wide static awning;S2 low tracking puddle-hops to glow,reflection follow;S3 push-in alley/ears flatten/lift;S4 close paw-lantern glow bloom;S5 close static curled in amber,rain eases
7 QC:stripes3/rings3/diamond/eyes/teal collar+bell/palette;seed+1/max3/scene/new sheet. Pass5."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
