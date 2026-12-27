import {geoMercator} from 'd3-geo';
import {random} from 'remotion';
import {regions as old, rivers} from '../history/geo';
import {easeInOut} from '../history/theme';
import {
  Header, makeMap, MapView, mix, Note, Pin, Shell, Stage, Text, Title, toScreen, useTimeline,
  type Camera, type LonLat, type Theme,
} from './kit';

const theme: Theme = {
  sea: '#22304f', ripple: '#36496f', land: '#efe3c6', edge: '#8b7a52', ink: '#141b2e', paper: '#f3e8cc',
  main: '#a3262a', accent: '#e0a32b', onAccent: '#1b1208',
};
const RED = '#a3262a';
const GOLD = '#e0a32b';
const GREEN = '#2c6e57';

// Same projection as the Mughal map, so its regions can be reused.
const map = makeMap(
  geoMercator().center([78.5, 22.8]).scale(1760).translate([540, 930]).clipExtent([[-900, -600], [2100, 2700]]),
);
type Area = {path: string; from: number; soft?: boolean};
const own = (pts: LonLat[], from: number, soft?: boolean): Area => ({path: map.area(pts), from, soft});
const reuse = (id: keyof typeof old, from: number, soft?: boolean): Area => ({path: old[id].path, from, soft});

// Rough areas, by the year they came under the Company. "soft" areas were
// ruled through local princes.
const areas: Area[] = [
  reuse('bengal', 1765),
  own([[74.4, 15.2], [77.5, 15.2], [78.4, 12.5], [77, 11.2], [75.2, 11.4], [74.2, 13.5]], 1799, true),
  own([[79.4, 16.2], [81, 16.4], [80.6, 13], [80.2, 10.4], [79.2, 9], [77.4, 7.8], [76.8, 10.2], [78, 12.5], [78.6, 15]], 1801),
  own([[75.6, 11.8], [77.2, 10.6], [77.7, 7.8], [76, 8.6]], 1801, true),
  own([[75.4, 30], [78.6, 31.2], [80.6, 28.8], [84, 27.4], [85.2, 26], [84, 24.4], [80, 24.4], [77.2, 24.8], [75.8, 27]], 1803),
  reuse('orissa', 1803),
  reuse('golconda', 1803, true),
  reuse('bijapur', 1818),
  reuse('ahmadnagar', 1818),
  reuse('khandesh', 1818),
  reuse('gujarat', 1818),
  reuse('malwa', 1818, true),
  reuse('gondwana', 1818),
  reuse('rajputana', 1818, true),
  own([[89.6, 26.9], [95.6, 28], [96.2, 27], [93, 24.2], [91.2, 23.2], [89.8, 25]], 1826),
  reuse('sindh', 1843),
  own([[69.8, 34.2], [74, 33.4], [76.6, 32], [77, 29.8], [74.5, 29], [71.4, 28.4], [69.8, 31]], 1849),
  reuse('kashmir', 1849, true),
];

const Rule: React.FC<{year: number; zoom: number}> = ({year, zoom}) => {
  const now = areas.map((a) => ({...a, o: Math.min(1, Math.max(0, year - a.from + 1))})).filter((a) => a.o > 0);
  return (
    <g>
      <clipPath id="c-land"><path d={map.land} /></clipPath>
      <g clipPath="url(#c-land)">
        {now.map((a) => (
          <path key={`e${a.path.slice(0, 30)}${a.from}`} d={a.path} fill="none" stroke={theme.ink} strokeWidth={8 / zoom} opacity={a.o} />
        ))}
        {[...now.filter((a) => a.soft), ...now.filter((a) => !a.soft)].map((a) => (
          <path key={`f${a.path.slice(0, 30)}${a.from}`} d={a.path} fill={a.soft ? '#d98a72' : RED} stroke={a.soft ? '#d98a72' : RED} strokeWidth={1.5} opacity={a.o} />
        ))}
        {rivers.map((r) => (
          <path key={r} d={r} fill="none" stroke="#6f8fa8" strokeWidth={3.5 / zoom} strokeLinecap="round" />
        ))}
      </g>
    </g>
  );
};

const Ship: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => (
  <g transform={`translate(${x} ${y + Math.sin(f * 0.07) * 8}) scale(${s}) rotate(${Math.sin(f * 0.05) * 2})`}>
    {[-120, 0, 115].map((m, i) => (
      <g key={m}>
        <rect x={m - 5} y={-330 + Math.abs(i - 1) * 50} width={10} height={330} fill="#3a2414" />
        {[0, 1].map((k) => {
          const top = -305 + Math.abs(i - 1) * 50 + k * 112;
          const w = 46 + k * 14;
          return <path key={k} d={`M${m - w},${top} H${m + w} Q${m + w + 22},${top + 50} ${m + w + 6},${top + 98} H${m - w + 4} Q${m - w + 20},${top + 50} ${m - w},${top}Z`} fill="#fff6e0" stroke="#3a2414" strokeWidth={5} strokeLinejoin="round" />;
        })}
      </g>
    ))}
    <path d="M0,-352 l58,14 l-58,16Z" fill={RED} />
    <path d="M160,-60 L262,-128" stroke="#3a2414" strokeWidth={9} strokeLinecap="round" />
    <path d="M-206,-70 L-196,-6 Q-186,66 -120,72 H110 Q176,64 196,-50 L150,-34 H-146 L-154,-70Z" fill="#6d3f1e" stroke="#3a2414" strokeWidth={7} strokeLinejoin="round" />
    <path d="M-190,4 H172" stroke={GOLD} strokeWidth={9} />
    {[-130, -80, -30, 20, 70, 118].map((w) => <rect key={w} x={w} y={20} width={20} height={20} fill="#26160b" />)}
  </g>
);

const waves = (y: number, shift: number) => {
  let d = `M-140,${y}`;
  for (let i = 0; i < 12; i++) d += ' q60,-34 120,0';
  return `${d} V1920 H-140Z`.replace('M-140', `M${-140 + shift}`);
};

const Sea: React.FC<{f: number; goods: number}> = ({f, goods}) => (
  <Stage color="#e9cf98">
    <circle cx={250} cy={640} r={105} fill="#f3e8cc" />
    <path d={waves(1010, (f * 1.1) % 120)} fill="#47648f" />
    <Ship x={goods > 0 ? 560 : 420 + f * 0.35} y={1010} s={1.3} f={f} />
    <path d={waves(1100, 60 - ((f * 1.7) % 120))} fill="#2f4872" />
    <path d={waves(1230, (f * 2.3) % 120)} fill="#22304f" />
    {goods > 0
      ? [['Masaale', 270, '#c4622d'], ['Kapda', 790, '#3b6f8f']].map(([name, x, c], i) => {
          const s = Math.min(1, Math.max(0, goods * 1.6 - i * 0.6));
          return (
            <g key={name} transform={`translate(${x} ${1210 + (1 - s) * 200})`} opacity={s}>
              <rect x={-170} y={-90} width={340} height={180} rx={12} fill="#a87439" stroke="#3a2414" strokeWidth={9} />
              <path d="M-170,-30 H170 M-170,32 H170" stroke="#3a2414" strokeWidth={5} />
              <rect x={-150} y={-46} width={300} height={92} rx={8} fill={c as string} />
              <Text x={0} y={24} size={70} fill="#fff6e0">{name}</Text>
            </g>
          );
        })
      : null}
  </Stage>
);

/* Plassey: one dot is about 1,000 soldiers. */
const Plassey: React.FC<{f: number; turned: number; rout: number}> = ({f, turned, rout}) => (
  <Stage color="#b9c48d">
    {Array.from({length: 60}, (_, i) => (
      <path key={i} d={`M${random(`px${i}`) * 1080},${470 + random(`py${i}`) * 900} l6,-20 l6,20`} stroke="#8a9a5b" strokeWidth={5} fill="none" />
    ))}
    <path d="M-20,560 C130,700 40,900 150,1050 S60,1300 130,1420" fill="none" stroke="#7fa6b8" strokeWidth={74} />
    {Array.from({length: 50}, (_, i) => {
      const show = Math.min(1, Math.max(0, (f - 8 - i * 0.6) / 8));
      const jafar = i % 10 > 4; // the wing that stood aside
      const x = 250 + (i % 10) * 82 + (jafar ? turned * 40 : 0);
      const y = 590 + Math.floor(i / 10) * 62;
      const run = jafar ? 0 : rout * (380 + random(`rr${i}`) * 380);
      return (
        <circle
          key={i}
          cx={x + (random(`rx${i}`) - 0.5) * run * 0.8}
          cy={y - run}
          r={20 * show}
          fill={jafar && turned > 0.5 ? '#8b8674' : GREEN}
          opacity={jafar ? 1 : 1 - rout * 0.7}
        />
      );
    })}
    {[0, 1, 2].map((i) => <circle key={i} cx={550 + i * 70} cy={1170 - rout * 90} r={20 * Math.min(1, Math.max(0, (f - 30 - i * 4) / 8))} fill={RED} />)}
    <Text x={620} y={540} size={54} fill="#1c3b2f" opacity={1 - rout}>Nawab: ~50,000</Text>
    <Text x={620} y={1270} size={54} fill="#6f1518">Clive: ~3,000</Text>
    {turned > 0 ? (
      <g opacity={turned}>
        <rect x={640} y={905} width={400} height={92} rx={10} fill="#141b2e" />
        <Text x={840} y={970} size={54} fill={GOLD}>Mir Jafar</Text>
      </g>
    ) : null}
  </Stage>
);

const loop = [
  {t: 'Bengal ka tax', x: 540, y: 610},
  {t: 'Badi fauj', x: 800, y: 930},
  {t: 'Nayi jeet', x: 540, y: 1250},
  {t: 'Aur tax', x: 280, y: 930},
];
const Loop: React.FC<{f: number; show: (i: number) => number; spin: number}> = ({f, show, spin}) => (
  <Stage color="#22304f">
    <ellipse cx={540} cy={930} rx={270} ry={310} fill="none" stroke="#45597f" strokeWidth={16} strokeDasharray="4 34" strokeLinecap="round" />
    {Array.from({length: 14}, (_, i) => {
      const a = (i / 14) * Math.PI * 2 - Math.PI / 2 + f * 0.035;
      return (
        <g key={i} transform={`translate(${540 + 270 * Math.cos(a)} ${930 + 310 * Math.sin(a)})`} opacity={spin}>
          <circle r={28} fill="#b27a17" />
          <circle r={22} fill={GOLD} />
          <circle r={12} fill="none" stroke="#b27a17" strokeWidth={4} />
        </g>
      );
    })}
    {loop.map((n, i) => {
      const w = n.t.length * 25 + 60;
      return (
        <g key={n.t} transform={`translate(${n.x} ${n.y}) scale(${show(i)})`}>
          <rect x={-w / 2} y={-52} width={w} height={104} rx={14} fill={i === 0 ? RED : '#f3e8cc'} />
          <Text x={0} y={19} size={54} fill={i === 0 ? '#fff6e0' : '#141b2e'}>{n.t}</Text>
        </g>
      );
    })}
  </Stage>
);

const Famine: React.FC<{t: number}> = ({t}) => (
  <Stage color="#1b1a1d">
    <path d="M0,1150 Q540,1100 1080,1150 V1920 H0Z" fill="#3a3029" />
    {[[80, 1200, 250, 40], [360, 1180, 470, 1330], [720, 1190, 610, 1330], [980, 1180, 860, 1340]].map(([a, b, c, e], i) => (
      <path key={i} d={`M${a},${b} L${(a + c) / 2 + 20},${b + 60} L${c},${Math.max(e, 1290)}`} stroke="#1b1a1d" strokeWidth={9} fill="none" />
    ))}
    {Array.from({length: 13}, (_, i) => (
      <path key={i} d={`M${70 + i * 80},1160 q${10 + (i % 3) * 8},-70 ${40 + (i % 2) * 12},-${76 + (i % 4) * 14} q18,10 14,40`} stroke="#8c7a52" strokeWidth={8} fill="none" strokeLinecap="round" opacity={Math.min(1, Math.max(0, (t - i) / 14))} />
    ))}
    <Text x={540} y={760} size={64} fill="#d8cdb6" opacity={Math.min(1, t / 20)}>Andaaze alag hain:</Text>
    <Text x={540} y={860} size={74} fill="#fff6e0" opacity={Math.min(1, Math.max(0, (t - 14) / 16))}>12 lakh se 1 crore maut</Text>
  </Stage>
);

const Army: React.FC<{t: number}> = ({t}) => (
  <Stage color="#e6d4a8">
    {Array.from({length: 200}, (_, i) => {
      const show = Math.min(1, Math.max(0, (t - 6 - i * 0.22) / 6));
      const british = i < 30;
      return <circle key={i} cx={122 + (i % 20) * 44} cy={620 + Math.floor(i / 20) * 50} r={16 * show} fill={british ? RED : '#3b5a86'} />;
    })}
    <circle cx={140} cy={1190} r={20} fill="#3b5a86" />
    <Text x={176} y={1210} size={52} fill="#141b2e" anchor="start">Indian sipahi (zyadatar)</Text>
    <circle cx={140} cy={1270} r={20} fill={RED} />
    <Text x={176} y={1290} size={52} fill="#141b2e" anchor="start">British</Text>
  </Stage>
);

const Seal: React.FC<{flip: number}> = ({flip}) => {
  const c = Math.cos(flip * Math.PI);
  const front = c > 0;
  return (
    <g transform={`translate(540 880) scale(${Math.max(0.03, Math.abs(c))} 1)`}>
      <circle r={290} fill={front ? '#7c1a1e' : '#b27a17'} />
      <circle r={262} fill={front ? RED : GOLD} />
      <circle r={226} fill="none" stroke={front ? '#7c1a1e' : '#b27a17'} strokeWidth={10} strokeDasharray="6 18" strokeLinecap="round" />
      {front ? (
        <>
          <Text x={0} y={-30} size={82} fill="#fff6e0" display>Company</Text>
          <Text x={0} y={60} size={62} fill="#fff6e0">1600 se 1858</Text>
        </>
      ) : (
        <>
          <path d="M-110,10 L-130,-110 L-62,-52 L0,-140 L62,-52 L130,-110 L110,10Z" fill="#141b2e" />
          <rect x={-112} y={24} width={224} height={26} rx={6} fill="#141b2e" />
          <Text x={0} y={134} size={66} fill="#141b2e">British raaj</Text>
        </>
      )}
    </g>
  );
};

const Scales: React.FC<{tip: number}> = ({tip}) => {
  const a = tip * 13;
  const r = (a * Math.PI) / 180;
  const pan = (side: number) => [540 + side * 300 * Math.cos(r), 700 + side * 300 * Math.sin(r)];
  const [lx, ly] = pan(-1);
  const [rx, ry] = pan(1);
  return (
    <Stage color="#22304f">
      <rect x={528} y={660} width={24} height={560} fill={GOLD} />
      <path d="M380,1240 Q540,1160 700,1240Z" fill={GOLD} />
      <g transform={`rotate(${a} 540 700)`}><rect x={230} y={688} width={620} height={24} rx={12} fill={GOLD} /></g>
      <circle cx={540} cy={700} r={30} fill="#b27a17" />
      {[[lx, ly], [rx, ry]].map(([x, y], i) => (
        <g key={i} transform={`translate(${x} ${y})`}>
          <path d="M0,0 L-130,240 M0,0 L130,240" stroke="#8b9bbd" strokeWidth={6} />
          {i === 0 ? (
            <g transform="translate(0 214) rotate(76)">
              <path d="M-14,-150 L0,-182 L14,-150 V50 H-14Z" fill="#dfe6ee" />
              <rect x={-50} y={48} width={100} height={18} rx={9} fill="#b27a17" />
              <rect x={-11} y={64} width={22} height={62} rx={8} fill="#6d3f1e" />
            </g>
          ) : (
            <g transform="translate(0 236)">
              <path d="M-84,0 Q-116,-104 -30,-142 H30 Q116,-104 84,0Z" fill="#c9954f" />
              <path d="M-42,-168 H42 L28,-138 H-28Z" fill="#a87439" />
              <Text x={0} y={-36} size={84} fill="#3a2414">₹</Text>
            </g>
          )}
          <path d="M-150,240 H150 Q110,312 0,312 T-150,240Z" fill="#b27a17" />
        </g>
      ))}
      <Text x={240} y={1180} size={56} fill="#dfe6ee">Talwar</Text>
      <Text x={840} y={1290} size={56} fill={GOLD} opacity={tip}>Paisa</Text>
    </Stage>
  );
};

export const Company: React.FC = () => {
  const {f, at, p, on} = useTimeline('company');
  const wide: Camera = {x: 540, y: 930, zoom: 1};
  let camera = wide;
  if (on(0)) camera = mix({...wide, zoom: 1.15}, wide, p(0, 0, 70));
  if (on(3, 4)) camera = mix(wide, {x: 520, y: 1030, zoom: 1.2}, p(3, 0, 40, easeInOut));
  if (on(13)) camera = mix(wide, map.look([79, 27.5], 1.9), p(13, 0, 34, easeInOut));
  const s = (ll: LonLat) => toScreen(camera, map.project(ll));
  const progress = (i: number) => Math.min(1, Math.max(0, (f - at(i)) / (at(i + 1) - at(i) - 26)));
  const year = on(0) ? 1765 + 85 * p(0, 6, 60, easeInOut) : on(12) ? 1790 + 60 * progress(12) : f >= at(13) ? 1857 : 0;
  const mughal = 1 - 0.8 * p(4, 20, 44, easeInOut);

  return (
    <Shell id="company" theme={theme}>
      {on(0) || on(3, 4) || on(12, 13) ? (
        <MapView map={map} camera={camera}>
          {on(3, 4) ? (
            <g>
              <clipPath id="m-land"><path d={map.land} /></clipPath>
              <clipPath id="m-grow">
                <circle {...{cx: map.project([77.2, 28.6])[0], cy: map.project([77.2, 28.6])[1]}} r={820 * mughal} />
              </clipPath>
              <g clipPath="url(#m-land)">
                <g clipPath="url(#m-grow)" opacity={0.9}>
                  {(Object.keys(old) as (keyof typeof old)[]).filter((k) => k !== 'kandahar').map((k) => (
                    <path key={k} d={old[k].path} fill={GREEN} stroke={GREEN} strokeWidth={2} />
                  ))}
                </g>
              </g>
            </g>
          ) : (
            <Rule year={year} zoom={camera.zoom} />
          )}
        </MapView>
      ) : null}

      {on(0) ? <Title top="Ek company ne" bottom={<><span style={{color: GOLD}}>India</span> kaise jeeta?</>} size={128} small={112} /> : null}

      {on(1, 2) ? <Sea f={f} goods={on(2) ? p(2, 2, 30) : 0} /> : null}
      {on(1) ? <Header small="London" big="1600" show={p(1, 4)} /> : null}
      {on(2) ? <Header small="Company ko chahiye" big="Vyapaar" show={p(2, 2)} size={150} /> : null}

      {on(3) ? (
        <>
          <Header small="Company ke adde" big="4 bandargah" show={p(3, 2)} size={140} />
          <Pin at={s([72.83, 21.17])} text="Surat" show={p(3, 8)} side="left" />
          <Pin at={s([80.27, 13.08])} text="Madras" show={p(3, 32)} side="right" />
          <Pin at={s([72.88, 19.08])} text="Bombay" show={p(3, 48)} side="left" />
          <Pin at={s([88.36, 22.57])} text="Calcutta" show={p(3, 64)} side="down" />
        </>
      ) : null}
      {on(4) ? <Header small="Mughal kamzor" big="1707" show={p(4, 2)} /> : null}

      {on(5, 7) ? <Plassey f={f - at(5)} turned={p(6, 10, 26, easeInOut)} rout={p(7, 4, 46, easeInOut)} /> : null}
      {on(5, 7) ? <Header small="Plassey" big="1757" show={p(5, 2)} /> : null}

      {on(8, 9) ? <Loop f={f} show={(i) => (i === 0 ? p(8, 20, 14) : p(9, 4 + i * 12, 14))} spin={p(8, 34, 20)} /> : null}
      {on(8, 9) ? <Header small="Bengal ki Diwani" big="1765" show={p(8, 2)} /> : null}

      {on(10) ? <Famine t={f - at(10)} /> : null}
      {on(10) ? <Header small="Bengal ka akaal" big="1770" show={p(10, 2)} /> : null}

      {on(11) ? <Army t={f - at(11)} /> : null}
      {on(11) ? <Header small="Company ki fauj, 1803" big="~2 lakh" show={p(11, 2)} /> : null}

      {on(12) ? (
        <>
          <Header small="Company ka kabza" big={String(Math.min(1849, Math.round(year)))} />
          <Pin at={s([76.7, 12.3])} text="Mysore 1799" show={year >= 1799 ? 1 : 0} side="left" />
          <Pin at={s([73.86, 18.52])} text="Marathe 1818" show={year >= 1818 ? 1 : 0} side="left" />
          <Pin at={s([74.34, 31.55])} text="Punjab 1849" show={year >= 1849 ? 1 : 0} side="left" />
          <Note y={1335}>Halka rang: raajaon ke zariye raaj. Seemaayein lagbhag hain</Note>
        </>
      ) : null}
      {on(13) ? (
        <>
          <Header small="Bagaawat" big="1857" show={p(13, 2)} />
          {([['Meerut', [77.7, 28.98], 'up'], ['Dilli', [77.21, 28.45], 'left'], ['Kanpur', [80.33, 26.45], 'down'], ['Lucknow', [80.95, 26.85], 'right'], ['Jhansi', [78.57, 25.45], 'left']] as const).map(
            ([name, ll, side], i) => {
              const q = s(ll as unknown as LonLat);
              const pulse = ((f - at(13) - 14 - i * 7) % 34) / 34;
              return (
                <div key={name}>
                  {pulse > 0 ? (
                    <div style={{position: 'absolute', left: q[0] - 90 * pulse, top: q[1] - 90 * pulse, width: 180 * pulse, height: 180 * pulse, borderRadius: 90, border: `8px solid ${GOLD}`, boxSizing: 'border-box', opacity: 1 - pulse}} />
                  ) : null}
                  <Pin at={q} text={name} side={side} show={p(13, 14 + i * 7)} dot={GOLD} />
                </div>
              );
            },
          )}
        </>
      ) : null}

      {on(14) ? (
        <>
          <Stage color="#22304f"><Seal flip={p(14, 26, 28, easeInOut)} /></Stage>
          <Header small="Sirf maalik badla" big="1858" show={p(14, 2)} />
        </>
      ) : null}
      {on(15, 16) ? <Scales tip={p(15, 26, 34, easeInOut)} /> : null}
      {on(15, 16) ? <Header small="Asli hathiyaar" big="Paisa" show={p(15, 40)} /> : null}
    </Shell>
  );
};
