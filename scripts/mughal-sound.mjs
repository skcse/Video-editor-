// Makes the soundtrack for the Mughal video from scratch (no samples, so there
// is no copyright to clear): a tanpura-style drone, a drum beat and hits placed
// on the cuts. Writes public/history/mughal-sound.mp3. Needs ffmpeg.
import {execFileSync} from 'node:child_process';
import {mkdirSync, rmSync, writeFileSync} from 'node:fs';
import {dirname, join} from 'node:path';
import {fileURLToPath} from 'node:url';

const RATE = 44100;
const FPS = 30;
const SECONDS = 60;
const out = new Float32Array(RATE * SECONDS);
let seed = 7;
const noise = () => {
  seed = (seed * 16807) % 2147483647;
  return (seed / 2147483647) * 2 - 1;
};
const add = (atSec, samples, gain) => {
  const start = Math.round(atSec * RATE);
  for (let i = 0; i < samples.length && start + i < out.length; i++) out[start + i] += samples[i] * gain;
};

// Plucked string (Karplus-Strong).
const pluck = (freq, seconds, damp) => {
  const n = Math.round(RATE / freq);
  const buf = Float32Array.from({length: n}, noise);
  const res = new Float32Array(RATE * seconds);
  let low = 0;
  for (let i = 0; i < res.length; i++) {
    const a = buf[i % n];
    buf[i % n] = damp * 0.5 * (a + buf[(i + 1) % n]);
    low += 0.35 * (a - low);
    res[i] = low * Math.min(1, (res.length - i) / 8000);
  }
  return res;
};
const drum = (from, to, seconds, hiss) => {
  const res = new Float32Array(RATE * seconds);
  let phase = 0;
  for (let i = 0; i < res.length; i++) {
    const t = i / RATE;
    phase += (2 * Math.PI * (to + (from - to) * Math.exp(-t * 28))) / RATE;
    res[i] = Math.sin(phase) * Math.exp((-t * 5) / seconds) + noise() * hiss * Math.exp(-t * 60);
  }
  return res;
};
const boom = (seconds) => {
  const res = drum(120, 38, seconds, 0.6);
  let low = 0;
  for (let i = 0; i < res.length; i++) {
    low += 0.06 * (noise() - low);
    res[i] += low * 2.2 * Math.exp((-i / RATE) * 3.2);
  }
  return res;
};
const whoosh = (seconds) => {
  const res = new Float32Array(RATE * seconds);
  let low = 0;
  for (let i = 0; i < res.length; i++) {
    const p = i / res.length;
    low += (0.02 + 0.25 * p) * (noise() - low);
    res[i] = low * Math.sin(Math.PI * p) ** 2;
  }
  return res;
};

// Drone: Pa Sa Sa Sa', in D.
const drone = [110, 146.83, 146.83, 73.42].map((f) => pluck(f, 5, 0.9985));
for (let t = 0, i = 0; t < SECONDS - 1; t += 1, i++) add(t, drone[i % 4], 0.32);

// Beat, 120 bpm in eighths, only where the story is moving.
const dha = drum(170, 62, 0.5, 0.25);
const na = drum(420, 330, 0.14, 0.5);
const pattern = 'D.nnD.n.D.nnDnn.';
const beat = (fromFrame, toFrame, gain) => {
  for (let t = fromFrame / FPS, i = 0; t < toFrame / FPS - 0.05; t += 0.25, i++) {
    const c = pattern[i % pattern.length];
    if (c === 'D') add(t, dha, 0.5 * gain);
    if (c === 'n') add(t, na, 0.2 * gain);
  }
};
beat(0, 150, 0.8);
beat(178, 330, 0.7);
beat(330, 470, 0.9);
beat(720, 780, 0.6);
beat(862, 1110, 1);
beat(1160, 1410, 0.8);
beat(1410, 1620, 1);

// Sparse melody (raga Bhairav notes: S r G m P d N).
const D4 = 293.66;
const note = {S: 1, r: 16 / 15, G: 5 / 4, m: 4 / 3, P: 3 / 2, d: 8 / 5, N: 15 / 8, H: 2};
const tune = (fromFrame, notes, step, gain) =>
  [...notes].forEach((c, i) => {
    if (note[c]) add(fromFrame / FPS + i * step, pluck(D4 * note[c], 2.2, 0.996), gain);
  });
tune(0, 'S.G.mP.dP.m.G.r.S', 0.25, 0.26);
tune(180, 'S.r.G...m.G.r.', 0.25, 0.22);
tune(600, 'd..P..m..G..r..S', 0.25, 0.26);
tune(870, 'S.G.m.P.d.P.N.H.P.d.P.m.G.m.P.', 0.25, 0.24);
tune(1420, 'S.G.mP.dN.H...H.N.d.P.m.', 0.25, 0.24);
tune(1640, 'H...d...P...m...r...S', 0.25, 0.28);

// Hits on the cuts and whooshes just before them.
const big = boom(2.4);
const shot = boom(0.9);
for (const f of [0, 330, 1110, 1510, 1620]) add(f / FPS, big, 0.75);
for (const f of [150, 570, 780, 1410]) add(f / FPS, big, 0.4);
for (const f of [150, 330, 570, 780, 1110, 1410, 1620]) add(f / FPS - 0.45, whoosh(0.5), 0.9);
for (const f of [1160, 1242, 1324]) add(f / FPS, dha, 0.9);
add(1184 / FPS, shot, 0.7); // cannon panel
add(1270 / FPS, drum(900, 700, 0.5, 0.6), 0.25); // shields meet
// Cannon shots: same timing as Battle.tsx.
for (let round = 0; round < 4; round++) {
  for (let i = 0; i < 5; i++) add((330 + 150 + round * 20 + ((i * 7) % 11)) / FPS, shot, 0.42);
}

// Soft limiting, fade out, 16-bit WAV, then MP3.
const pcm = Buffer.alloc(44 + out.length * 2);
pcm.write('RIFF', 0);
pcm.writeUInt32LE(36 + out.length * 2, 4);
pcm.write('WAVEfmt ', 8);
pcm.writeUInt32LE(16, 16);
pcm.writeUInt16LE(1, 20);
pcm.writeUInt16LE(1, 22);
pcm.writeUInt32LE(RATE, 24);
pcm.writeUInt32LE(RATE * 2, 28);
pcm.writeUInt16LE(2, 32);
pcm.writeUInt16LE(16, 34);
pcm.write('data', 36);
pcm.writeUInt32LE(out.length * 2, 40);
for (let i = 0; i < out.length; i++) {
  const fade = Math.min(1, (out.length - i) / (RATE * 1.5));
  pcm.writeInt16LE(Math.round(Math.tanh(out[i] * 1.1) * 0.92 * fade * 32767), 44 + i * 2);
}
const dir = join(dirname(fileURLToPath(import.meta.url)), '..', 'public', 'history');
mkdirSync(dir, {recursive: true});
const wav = join(dir, 'mughal-sound.wav');
writeFileSync(wav, pcm);
execFileSync('ffmpeg', [
  '-v', 'error', '-y', '-i', wav,
  '-af', 'aecho=0.8:0.6:60|110:0.22|0.14,loudnorm=I=-15:TP=-1.5',
  '-ar', '44100', '-ac', '2', '-b:a', '160k', '-t', String(SECONDS),
  join(dir, 'mughal-sound.mp3'),
]);
rmSync(wav);
console.log('Wrote public/history/mughal-sound.mp3');
