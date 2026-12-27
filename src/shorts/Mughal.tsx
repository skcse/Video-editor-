import {Freeze, interpolate, useCurrentFrame} from 'remotion';
import {MUGHAL_DURATION, MughalScenes} from '../history/MughalEmpire';
import {C} from '../history/theme';
import {Shell, type Theme} from './kit';
import scripts from './scripts.json';
import timing from './timing.json';

const theme: Theme = {
  sea: C.sea, ripple: C.sea, land: C.cream, edge: C.ink, ink: C.ink, paper: C.cream,
  main: C.red, accent: C.gold, onAccent: C.ink,
};

// The original video is timed to its captions. "story" is the original frame
// each line starts on, so the pictures speed up or slow down to fit the voice.
const {duration, lines} = timing.mughal;
const spoken = [0, ...lines.map((l) => l.from), duration];
const story = [0, ...scripts.mughal.lines.map((l) => l.story), MUGHAL_DURATION - 1];

export const Mughal: React.FC = () => (
  <Shell id="mughal" theme={theme}>
    <Freeze frame={interpolate(useCurrentFrame(), spoken, story)}>
      <MughalScenes />
    </Freeze>
  </Shell>
);
