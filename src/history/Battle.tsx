import {AbsoluteFill, interpolate, random, useCurrentFrame} from 'remotion';
import {BODY, C, easeInOut, prog} from './theme';

// Top-down sketch of Panipat, 1526. One dot stands for about 1,000 soldiers.
// Elephant icon: Material Design Icons (Apache 2.0).
const ELEPHANT =
  'M19.5,15.5A0.5,0.5 0 0,1 19,16A0.5,0.5 0 0,1 18.5,15.5V8.5C18.5,6.57 16.43,5 14.5,5H6A4,4 0 0,0 2,9V19H6V15H11V19H15V14.5A0.5,0.5 0 0,1 15.5,14A0.5,0.5 0 0,1 16,14.5V16A3,3 0 0,0 19,19A3,3 0 0,0 22,16V14H19.5V15.5Z';

const CANNONS = [220, 380, 540, 700, 860];
const FIRE = 150; // first shot, in frames from the start of the scene
const shots = [0, 1, 2, 3].flatMap((round) =>
  CANNONS.map((x, i) => ({x, at: FIRE + round * 20 + ((i * 7) % 11)})),
);

const lodi = Array.from({length: 50}, (_, i) => ({
  x: 135 + (i % 10) * 90,
  y: 520 + Math.floor(i / 10) * 52,
  i,
}));
const babur = Array.from({length: 12}, (_, i) => ({x: 178 + i * 66, y: 1262}));

const Tag: React.FC<{y: number; name: string; count: string; color: string; show: number}> = ({
  y,
  name,
  count,
  color,
  show,
}) => (
  <div
    style={{
      position: 'absolute',
      top: y,
      left: 90,
      right: 90,
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'baseline',
      fontFamily: BODY,
      fontWeight: 800,
      color,
      opacity: show,
      transform: `translateX(${(1 - show) * -60}px)`,
    }}
  >
    <span style={{fontSize: 54}}>{name}</span>
    <span style={{fontSize: 54}}>{count}</span>
  </div>
);

export const Battle: React.FC = () => {
  const frame = useCurrentFrame();
  const rout = prog(frame, FIRE + 28, 60, easeInOut);
  const shake = shots.reduce((s, shot) => {
    const d = frame - shot.at;
    return d >= 0 && d < 8 ? s + (8 - d) : s;
  }, 0);

  return (
    <AbsoluteFill style={{backgroundColor: C.sand, overflow: 'hidden'}}>
      <AbsoluteFill
        style={{
          transform: `translate(${Math.sin(frame * 2.1) * Math.min(shake, 14) * 0.6}px, ${Math.cos(frame * 1.7) * Math.min(shake, 14) * 0.6}px)`,
        }}
      >
        <svg width={1080} height={1920} style={{position: 'absolute'}}>
          {/* Ground */}
          {Array.from({length: 46}, (_, i) => (
            <path
              key={i}
              d={`M${random(`gx${i}`) * 1080},${440 + random(`gy${i}`) * 1000} q14,-12 28,0`}
              fill="none"
              stroke="#b38f4d"
              strokeWidth={4}
              strokeLinecap="round"
            />
          ))}
          {/* Lodi's army */}
          {lodi.map(({x, y, i}) => {
            const show = prog(frame, 6 + i * 0.7, 12);
            const away = rout * (260 + random(`d${i}`) * 420);
            const dir = (random(`a${i}`) - 0.5) * 2.4;
            return (
              <circle
                key={i}
                cx={x + Math.sin(dir) * away}
                cy={y - Math.cos(dir) * away * 0.7}
                r={17 * show}
                fill={C.green}
                opacity={1 - rout * 0.75}
              />
            );
          })}
          {Array.from({length: 6}, (_, i) => {
            const show = prog(frame, 40 + i * 4, 14);
            const x = 175 + i * 146;
            const y =
              interpolate(prog(frame, 60, 90, (n) => n), [0, 1], [800, 870]) -
              rout * (520 + random(`e${i}`) * 260);
            const sway = Math.sin(frame * (rout > 0 && rout < 1 ? 0.9 : 0.25) + i) * 5;
            return (
              <g
                key={i}
                transform={`translate(${x + (random(`ex${i}`) - 0.5) * 260 * rout} ${y}) rotate(${sway}) scale(${4.6 * show * (rout > 0.05 ? -1 : 1)} ${4.6 * show}) translate(-12 -12)`}
              >
                <path d={ELEPHANT} fill={C.ink} opacity={1 - rout * 0.8} />
              </g>
            );
          })}
          {/* Babur's line: roped wagons, cannons, soldiers behind */}
          <g opacity={prog(frame, 74, 10)}>
            <path d="M120,1205 H960" stroke={C.ink} strokeWidth={5} strokeDasharray="16 10" />
            {[140, 300, 460, 620, 780, 940].map((x) => (
              <g key={x}>
                <rect x={x - 34} y={1182} width={68} height={44} rx={6} fill="#7a4d22" stroke={C.ink} strokeWidth={5} />
                <circle cx={x - 34} cy={1204} r={13} fill={C.ink} />
                <circle cx={x + 34} cy={1204} r={13} fill={C.ink} />
              </g>
            ))}
          </g>
          {babur.map(({x, y}, i) => (
            <circle key={i} cx={x} cy={y} r={17 * prog(frame, 30 + i * 2, 12)} fill={C.red} />
          ))}
          {CANNONS.map((x, i) => {
            const show = prog(frame, 84 + i * 5, 12);
            const last = shots.filter((s) => s.x === x && frame >= s.at).pop();
            const recoil = last ? Math.max(0, 1 - (frame - last.at) / 10) : 0;
            return (
              <g key={x} transform={`translate(${x} ${1196 + recoil * 18}) scale(${show})`}>
                <rect x={-15} y={-66} width={30} height={92} rx={8} fill={C.ink} />
                <rect x={-20} y={-70} width={40} height={14} rx={5} fill={C.ink} />
                <circle cx={-27} cy={12} r={18} fill="#7a4d22" stroke={C.ink} strokeWidth={6} />
                <circle cx={27} cy={12} r={18} fill="#7a4d22" stroke={C.ink} strokeWidth={6} />
              </g>
            );
          })}
          {shots.map((s, i) => {
            const d = frame - s.at;
            if (d < 0 || d > 26) return null;
            const fly = d / 11;
            const end = 830 - random(`h${i}`) * 200;
            return (
              <g key={i}>
                <circle cx={s.x} cy={1100 - d * 3} r={16 + d * 2.6} fill={C.cream} opacity={0.85 * (1 - d / 26)} />
                {d < 4 ? <circle cx={s.x} cy={1112} r={34} fill={C.gold} /> : null}
                {fly < 1 ? (
                  <circle cx={s.x} cy={1110 + (end - 1110) * fly} r={11} fill={C.ink} />
                ) : (
                  <circle cx={s.x} cy={end} r={(d - 11) * 5} fill="none" stroke={C.red} strokeWidth={10} opacity={1 - (d - 11) / 15} />
                )}
              </g>
            );
          })}
        </svg>
      </AbsoluteFill>
      <Tag y={412} name="Lodi" count="50,000 se zyada" color={C.green} show={prog(frame, 8, 14) * (1 - rout)} />
      <Tag y={1286} name="Babur" count="lagbhag 12,000" color={C.redDark} show={prog(frame, 34, 14)} />
    </AbsoluteFill>
  );
};
