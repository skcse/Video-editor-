import {continueRender, delayRender, Easing, interpolate} from 'remotion';
import '@fontsource/rozha-one/latin-400.css';
import '@fontsource/mukta/latin-800.css';
import '@fontsource/mukta/latin-600.css';

export const C = {
  sea: '#12263a',
  seaLight: '#1d3b52',
  land: '#e6d3ac',
  landEdge: '#8d7446',
  ink: '#1b1512',
  red: '#b8321c',
  redDark: '#7c1d10',
  gold: '#f0b429',
  cream: '#fff6e0',
  green: '#2c6e57',
  sand: '#d9b777',
};
export const DISPLAY = '"Rozha One", serif';
export const BODY = 'Mukta, sans-serif';

const handle = delayRender('Loading fonts');
Promise.all([
  document.fonts.load(`400 40px ${DISPLAY}`),
  document.fonts.load(`800 40px ${BODY}`),
  document.fonts.load(`600 40px ${BODY}`),
]).then(() => continueRender(handle));

export const easeOut = Easing.bezier(0.16, 1, 0.3, 1);
export const easeInOut = Easing.bezier(0.65, 0, 0.35, 1);

// Progress 0→1 starting at `from`, lasting `length` frames.
export const prog = (
  frame: number,
  from: number,
  length: number,
  easing: (n: number) => number = easeOut,
) =>
  interpolate(frame, [from, from + length], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing,
  });
