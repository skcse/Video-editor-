// Small synthesiser shared by the soundtrack scripts. No samples are used, so
// there is no copyright to clear. Needs ffmpeg to write the MP3.
import {execFileSync} from 'node:child_process';
import {mkdirSync, rmSync, writeFileSync} from 'node:fs';
import {dirname, join} from 'node:path';
import {fileURLToPath} from 'node:url';

export const RATE = 44100;
export const PUBLIC = join(dirname(fileURLToPath(import.meta.url)), '..', 'public');

export const track = (seconds) => {
  const out = new Float32Array(Math.round(RATE * seconds));
  const add = (atSec, samples, gain) => {
    const start = Math.round(atSec * RATE);
    for (let i = 0; i < samples.length && start + i < out.length; i++) {
      if (start + i >= 0) out[start + i] += samples[i] * gain;
    }
  };
  return {out, add};
};

let seed = 7;
const noise = () => {
  seed = (seed * 16807) % 2147483647;
  return (seed / 2147483647) * 2 - 1;
};
// Plucked string (Karplus-Strong).
export const pluck = (freq, seconds, damp) => {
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
export const drum = (from, to, seconds, hiss) => {
  const res = new Float32Array(RATE * seconds);
  let phase = 0;
  for (let i = 0; i < res.length; i++) {
    const t = i / RATE;
    phase += (2 * Math.PI * (to + (from - to) * Math.exp(-t * 28))) / RATE;
    res[i] = Math.sin(phase) * Math.exp((-t * 5) / seconds) + noise() * hiss * Math.exp(-t * 60);
  }
  return res;
};
export const boom = (seconds) => {
  const res = drum(120, 38, seconds, 0.6);
  let low = 0;
  for (let i = 0; i < res.length; i++) {
    low += 0.06 * (noise() - low);
    res[i] += low * 2.2 * Math.exp((-i / RATE) * 3.2);
  }
  return res;
};
export const whoosh = (seconds) => {
  const res = new Float32Array(RATE * seconds);
  let low = 0;
  for (let i = 0; i < res.length; i++) {
    const p = i / res.length;
    low += (0.02 + 0.25 * p) * (noise() - low);
    res[i] = low * Math.sin(Math.PI * p) ** 2;
  }
  return res;
};

// Soft limiting, fade out, 16-bit WAV, then MP3 at the given loudness.
export const writeTrack = (out, name, loudness) => {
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
  const mp3 = join(PUBLIC, `${name}.mp3`);
  mkdirSync(dirname(mp3), {recursive: true});
  const wav = join(PUBLIC, `${name}.wav`);
  writeFileSync(wav, pcm);
  execFileSync('ffmpeg', [
    '-v', 'error', '-y', '-i', wav,
    '-af', `aecho=0.8:0.6:60|110:0.22|0.14,loudnorm=I=${loudness}:TP=-1.5`,
    '-ar', '44100', '-ac', '2', '-b:a', '160k', '-t', String(out.length / RATE),
    mp3,
  ]);
  rmSync(wav);
  console.log(`Wrote public/${name}.mp3`);
};
