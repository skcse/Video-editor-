// Quiet background music for the narrated shorts, with hits on the scene cuts.
// Reads the narration timings, so run it after scripts/voice.py.
// Usage: node scripts/shorts-sound.mjs [id ...]
import {readFileSync} from 'node:fs';
import {boom, drum, pluck, track, whoosh, writeTrack} from './synth.mjs';

const FPS = 30;
const read = (f) => JSON.parse(readFileSync(new URL(`../src/shorts/${f}`, import.meta.url), 'utf8'));
const scripts = read('scripts.json');
const timing = read('timing.json');

// scale: semitones above the root. tune: scale steps, "." is a rest.
const styles = {
  egypt: {root: 146.83, scale: [0, 1, 4, 5, 7, 8, 10, 12], bpm: 104, beat: 'D..nD.n.', tune: '0.1.2...4.3.2.1.0...', drone: [0.75, 1, 1, 0.5]},
  russia: {root: 164.81, scale: [0, 2, 3, 5, 7, 8, 10, 12], bpm: 112, beat: 'D.n.D.nn', tune: '4.4.3.2.1...3.3.2.1.0...', drone: [0.5, 0.75, 1, 0.75]},
  company: {root: 130.81, scale: [0, 2, 3, 5, 7, 9, 10, 12], bpm: 108, beat: 'D.nnD.n.', tune: '0..2.4..5.4...7.6.4..2.0...', drone: [0.75, 1, 1, 0.5]},
  america: {root: 146.83, scale: [0, 2, 4, 7, 9, 12, 14, 16], bpm: 116, beat: 'D.nD..n.', tune: '0.2.3.5.4.3...2.3.1.0...', drone: [0.5, 1, 0.75, 1]},
  mughal: {root: 146.83, scale: [0, 1, 4, 5, 7, 8, 11, 12], bpm: 120, beat: 'D.nnD.n.D.nnDnn.', tune: '0.2.3.4.5.4...3.2.1.0...', drone: [0.75, 1, 1, 0.5]},
};

for (const id of process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(styles)) {
  const s = styles[id];
  const seconds = timing[id].duration / FPS;
  const {out, add} = track(seconds);
  const step = 30 / s.bpm; // an eighth note
  const cues = scripts[id].lines
    .map((l, i) => ({cut: l.cut ?? 0, at: i ? (timing[id].lines[i].from - 4) / FPS : 0}))
    .filter((c) => c.cut);

  const strings = s.drone.map((m) => pluck(s.root * m, 5, 0.9985));
  for (let t = 0, i = 0; t < seconds - 1; t += step * 2, i++) add(t, strings[i % 4], 0.3);

  // The beat rests for one bar after each big cut.
  const low = drum(165, 58, 0.5, 0.2);
  const high = drum(420, 330, 0.14, 0.5);
  for (let t = 0, i = 0; t < seconds - 2; t += step, i++) {
    if (cues.some((c) => c.cut === 2 && t >= c.at && t < c.at + step * 8)) continue;
    const c = s.beat[i % s.beat.length];
    if (c === 'D') add(t, low, 0.42);
    if (c === 'n') add(t, high, 0.13);
  }

  // The tune plays, then leaves a gap of the same length.
  const notes = s.scale.map((n) => pluck(s.root * 2 * 2 ** (n / 12), 2.2, 0.996));
  for (let t = 0; t < seconds - 3; t += step * s.tune.length * 1.5) {
    [...s.tune].forEach((c, i) => c !== '.' && add(t + i * step, notes[Number(c)], 0.2));
  }

  const hit = boom(2.4);
  for (const c of cues) {
    add(c.at, hit, c.cut === 2 ? 0.75 : 0.4);
    if (c.at > 0.5) add(c.at - 0.45, whoosh(0.5), 0.8);
  }
  writeTrack(out, `shorts/${id}-music`, -27);
}
