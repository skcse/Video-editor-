import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {BODY, C, DISPLAY, easeInOut, prog} from './theme';

// The three reasons, one panel each, inside a cusped Mughal arch.
const ARCH =
  'M170,1330 V760 C170,715 200,700 232,690 C228,640 262,606 312,600 C318,552 360,522 412,524 C430,482 480,462 540,410 C600,462 650,482 668,524 C720,522 762,552 768,600 C818,606 852,640 848,690 C880,700 910,715 910,760 V1330 Z';

const Cannon: React.FC<{t: number}> = ({t}) => {
  const d = t - 24;
  const recoil = d > 0 ? Math.max(0, 1 - d / 14) : 0;
  return (
    <g transform={`translate(${-recoil * 34} 0)`}>
      <g transform="rotate(-14 470 985)">
        <path d="M330,930 L720,948 V1022 L330,1040 Q290,985 330,930Z" fill={C.ink} />
        <rect x={700} y={934} width={40} height={102} rx={10} fill={C.gold} />
        <rect x={400} y={930} width={22} height={110} fill={C.gold} />
        <circle cx={300} cy={985} r={20} fill={C.gold} />
      </g>
      <path d="M430,1080 L250,1180" stroke={C.redDark} strokeWidth={34} strokeLinecap="round" />
      <circle cx={470} cy={1090} r={98} fill={C.land} stroke={C.ink} strokeWidth={20} />
      {[0, 45, 90, 135].map((a) => (
        <path key={a} d="M380,1090 H560" stroke={C.ink} strokeWidth={13} transform={`rotate(${a} 470 1090)`} />
      ))}
      <circle cx={470} cy={1090} r={20} fill={C.gold} />
      {d > 0
        ? [0, 1, 2, 3].map((i) => (
            <circle
              key={i}
              cx={760 + i * 22 + d * 1.6}
              cy={880 - i * 24 - d * 0.8}
              r={24 + Math.min(d, 26) * (1.5 + i * 0.3)}
              fill={i === 0 && d < 6 ? C.gold : C.cream}
              opacity={Math.max(0, 1 - d / 46)}
            />
          ))
        : null}
    </g>
  );
};

const Shield: React.FC<{x: number; color: string; children: React.ReactNode}> = ({x, color, children}) => (
  <g transform={`translate(${x} 990)`}>
    <circle r={138} fill={color} stroke={C.ink} strokeWidth={12} />
    <circle r={110} fill="none" stroke={C.gold} strokeWidth={8} />
    {[45, 135, 225, 315].map((a) => (
      <circle key={a} r={11} cx={84 * Math.cos((a * Math.PI) / 180)} cy={84 * Math.sin((a * Math.PI) / 180)} fill={C.gold} />
    ))}
    {children}
  </g>
);

const Alliance: React.FC<{t: number}> = ({t}) => {
  const p = prog(t, 6, 24, easeInOut);
  const hit = prog(t, 28, 18);
  return (
    <g>
      <Shield x={250 + p * 192} color={C.red}>
        {Array.from({length: 8}, (_, i) => (
          <path key={i} d="M0,-10 Q-20,-36 0,-62 Q20,-36 0,-10Z" fill={C.gold} transform={`rotate(${i * 45})`} />
        ))}
      </Shield>
      <Shield x={830 - p * 192} color="#d9771e">
        <circle r={30} fill={C.gold} />
        {Array.from({length: 12}, (_, i) => (
          <path key={i} d="M-7,-38 L0,-60 L7,-38Z" fill={C.gold} transform={`rotate(${i * 30})`} />
        ))}
      </Shield>
      {hit > 0 && hit < 1
        ? Array.from({length: 12}, (_, i) => (
            <path
              key={i}
              d={`M0,${-160 - hit * 60} V${-190 - hit * 90}`}
              stroke={C.gold}
              strokeWidth={10}
              strokeLinecap="round"
              opacity={1 - hit}
              transform={`translate(540 990) rotate(${i * 30})`}
            />
          ))
        : null}
    </g>
  );
};

const RANKS = [
  {rank: '5,000', w: 330},
  {rank: '1,000', w: 420},
  {rank: '100', w: 510},
  {rank: '10', w: 600},
];
const Ranks: React.FC<{t: number}> = ({t}) => (
  <g>
    {RANKS.map(({rank, w}, i) => {
      const p = prog(t, 4 + (3 - i) * 8, 14);
      return (
        <g key={rank} opacity={p} transform={`translate(0 ${(1 - p) * -40})`}>
          <rect x={540 - w / 2} y={790 + i * 112} width={w} height={96} rx={10} fill={i === 0 ? C.gold : C.redDark} />
          <text
            x={540}
            y={858 + i * 112}
            textAnchor="middle"
            fontFamily={BODY}
            fontWeight={800}
            fontSize={58}
            fill={i === 0 ? C.ink : C.cream}
          >
            {i === 0 ? `Rank ${rank}` : rank}
          </text>
        </g>
      );
    })}
  </g>
);

const panels = [
  {from: 50, title: 'Barood', Art: Cannon},
  {from: 132, title: 'Rishte', Art: Alliance},
  {from: 214, title: 'System', Art: Ranks},
];

export const Secrets: React.FC = () => {
  const frame = useCurrentFrame();
  const index = panels.reduce((n, p, i) => (frame >= p.from ? i : n), -1);
  const open = prog(frame, 0, 24);
  const panel = panels[index];
  const t = panel ? frame - panel.from : 0;

  return (
    <AbsoluteFill style={{backgroundColor: C.redDark}}>
      <svg width={1080} height={1920} style={{position: 'absolute'}}>
        <defs>
          <pattern id="jaali" width={90} height={90} patternUnits="userSpaceOnUse">
            <path d="M45,5 L57,33 L85,45 L57,57 L45,85 L33,57 L5,45 L33,33Z" fill="none" stroke={C.red} strokeWidth={5} />
          </pattern>
        </defs>
        <rect width={1080} height={1920} fill="url(#jaali)" />
        <g transform={`translate(0 ${(1 - open) * 900})`}>
          <path d={ARCH} fill={C.land} stroke={C.gold} strokeWidth={16} />
          {panel ? <panel.Art t={t} /> : null}
          {panel ? (
            <text
              x={540}
              y={716}
              textAnchor="middle"
              fontFamily={DISPLAY}
              fontSize={128}
              fill={C.redDark}
              opacity={prog(t, 0, 10)}
            >
              {panel.title}
            </text>
          ) : (
            <text x={540} y={1080} textAnchor="middle" fontFamily={DISPLAY} fontSize={420} fill={C.redDark}>
              3
            </text>
          )}
        </g>
      </svg>
      {panel ? (
        <div
          style={{
            position: 'absolute',
            top: 225,
            width: '100%',
            display: 'flex',
            justifyContent: 'center',
            gap: 20,
          }}
        >
          {panels.map((p, i) => (
            <div
              key={p.title}
              style={{
                width: 92,
                height: 92,
                borderRadius: 46,
                display: 'grid',
                placeItems: 'center',
                fontFamily: BODY,
                fontWeight: 800,
                fontSize: 54,
                lineHeight: 1,
                paddingTop: 6,
                boxSizing: 'border-box',
                color: i <= index ? C.ink : C.cream,
                backgroundColor: i <= index ? C.gold : 'rgba(0,0,0,0.35)',
                transform: `scale(${i === index ? 1 + 0.25 * (1 - prog(t, 0, 14)) : 1})`,
              }}
            >
              {i + 1}
            </div>
          ))}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
