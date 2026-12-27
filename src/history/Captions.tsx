import {useCurrentFrame} from 'remotion';
import {BODY, C, prog} from './theme';

export type Caption = {from: number; to: number; text: string};

// Word-by-word captions. Words wrapped in *stars* get the gold highlight.
export const Captions: React.FC<{lines: Caption[]}> = ({lines}) => {
  const frame = useCurrentFrame();
  const line = lines.find((l) => frame >= l.from && frame < l.to);
  if (!line) return null;

  const words = line.text.split(' ');
  const total = words.reduce((s, w) => s + w.length + 2, 0);
  // All words are out by 60% of the line, so the full line can be read.
  const speakFor = Math.min((line.to - line.from) * 0.6, words.length * 9);
  let used = 0;

  return (
    <div
      style={{
        position: 'absolute',
        left: 90,
        right: 90,
        top: 1385,
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'center',
        gap: '6px 18px',
        opacity: 1 - prog(frame, line.to - 5, 5),
      }}
    >
      {words.map((raw, i) => {
        const start = line.from + (used / total) * speakFor;
        used += raw.length + 2;
        const p = prog(frame, start, 9);
        const strong = raw.startsWith('*');
        return (
          <span
            key={i}
            style={{
              fontFamily: BODY,
              fontWeight: 800,
              fontSize: 76,
              lineHeight: 1.18,
              padding: '4px 16px 0',
              borderRadius: 10,
              color: strong ? C.ink : C.cream,
              backgroundColor: strong ? C.gold : 'rgba(20,14,10,0.86)',
              opacity: p,
              transform: `translateY(${(1 - p) * 26}px)`,
            }}
          >
            {raw.replaceAll('*', '')}
          </span>
        );
      })}
    </div>
  );
};
