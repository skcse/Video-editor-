import {geoAzimuthalEqualArea, geoConicEqualArea} from 'd3-geo';
import {random} from 'remotion';
import {easeInOut} from '../history/theme';
import {
  Blocks, CENTER, country, Draw, Header, makeMap, MapView, mix, Note, Pin, Shell, Stage, Text, Title,
  toScreen, useTimeline, type Camera, type LonLat, type Theme,
} from './kit';

const theme: Theme = {
  sea: '#8fb9c9', ripple: '#b7d5df', land: '#f3efe6', edge: '#8a9aa0', ink: '#14222b', paper: '#f3efe6',
  main: '#b3262b', accent: '#b3262b', onAccent: '#fffaf0',
};
const RED = '#b3262b';
const NAVY = '#1d3a4c';

const map = makeMap(
  geoConicEqualArea().parallels([50, 70]).rotate([-100, 0]).center([0, 62]).scale(880).translate(CENTER)
    .clipExtent([[-500, -700], [1700, 2100]]),
);
// Modern Russia only. The annexed Crimean peninsula is left out, as on UN maps.
const inside = ([x, y]: number[]) => x > 32 && x < 36.8 && y > 44 && y < 46.3;
const modern = country('Russia');
const russiaGeo = {
  ...modern,
  geometry: {
    ...modern.geometry,
    coordinates: modern.geometry.coordinates.filter((poly: number[][][]) => !poly[0].every(inside)),
  },
};
const russia = map.shape(russiaGeo);

// Rough outlines of what Moscow held by each date; clipped to modern Russia.
const steps: Record<string, LonLat[]> = {
  moscow: [[33, 55], [35, 58.5], [31, 61], [34, 66.5], [44, 67.5], [56, 65.5], [55, 60.5], [46, 58], [42, 54.6], [37, 53.2]],
  volga: [[44, 59], [56, 60], [57, 55], [52, 50.5], [49.5, 45], [45, 45], [43, 49.5], [36.5, 50.5], [36, 54]],
  west: [[52, 68.5], [66, 71], [80, 73.5], [84, 66], [84, 54.5], [70, 54.5], [58, 53], [53, 59]],
  yenisei: [[76, 77.5], [104, 79], [112, 70], [108, 58], [104, 50], [84, 49.5], [80, 58], [80, 70]],
  lena: [[100, 77], [130, 75], [140, 70], [136, 58], [122, 52.5], [106, 48.5], [100, 60]],
  pacific: [[128, 75], [160, 72.5], [179, 71.5], [179, 63], [164, 54], [156, 49.5], [146, 46], [131, 42], [118, 48.5], [126, 58]],
  baltic: [[26, 57], [29, 62], [34, 62.5], [35, 57], [30, 55]],
  black: [[33, 52], [44, 52], [48, 46], [47, 41], [39, 43], [36, 45]],
};
const areas = Object.fromEntries(Object.entries(steps).map(([k, v]) => [k, map.area(v)]));
const reach = Object.fromEntries(
  Object.entries(steps).map(([k, v]) => {
    const pts = v.map(map.project);
    const c = [pts.reduce((s, q) => s + q[0], 0) / pts.length, pts.reduce((s, q) => s + q[1], 0) / pts.length];
    return [k, {c, r: Math.max(...pts.map((q) => Math.hypot(q[0] - c[0], q[1] - c[1]))) * 1.2}];
  }),
);

const forts: {name: string; at: LonLat; year: number; side?: 'up' | 'down'}[] = [
  {name: 'Tobolsk 1587', at: [68.25, 58.2], year: 1587},
  {name: 'Tomsk 1604', at: [84.95, 56.5], year: 1604, side: 'down'},
  {name: 'Yeniseysk 1619', at: [92.17, 58.45], year: 1619},
  {name: 'Yakutsk 1632', at: [129.7, 62.03], year: 1632},
  {name: 'Pacific 1639', at: [143, 59.4], year: 1639, side: 'down'},
];
const route = map.line([[56.3, 58], ...forts.map((f) => f.at)]);
const rivers = [
  [[85, 52.5], [84.5, 56.5], [77, 60.5], [69, 61], [66.5, 64.5], [70, 66.8]],
  [[92.8, 54], [92.2, 58.4], [89, 62], [87.5, 66], [84.5, 69.5], [82.5, 71.5]],
  [[106, 54], [108, 58], [116, 60.3], [125, 60.5], [129.7, 62], [125, 65], [124, 69.5], [127, 72.5]],
].map((r) => map.line(r as LonLat[]));

const Held: React.FC<{show: Record<string, number>; zoom: number; dim?: number; full?: number}> = ({show, zoom, dim = 0, full = 0}) => {
  const on = Object.keys(steps).filter((k) => (show[k] ?? 0) > 0);
  return (
    <g>
      <defs>
        <clipPath id="russia"><path d={russia} /></clipPath>
        {on.map((k) => (
          <clipPath key={k} id={`r-${k}`}>
            <circle cx={reach[k].c[0]} cy={reach[k].c[1]} r={reach[k].r * show[k]} />
          </clipPath>
        ))}
      </defs>
      <g clipPath="url(#russia)" opacity={1 - dim}>
        {[['#f1c9a5', 9 / zoom], [RED, 1.2 / zoom]].map(([c, w], layer) =>
          on.map((k) => (
            <g key={`${k}${layer}`} clipPath={`url(#r-${k})`}>
              <path d={areas[k]} fill={layer ? (c as string) : 'none'} stroke={c as string} strokeWidth={w as number} />
            </g>
          )),
        )}
      </g>
      {/* Today's whole country, for the opening and the ending */}
      {full > 0 ? <path d={russia} fill={RED} opacity={full} /> : null}
      {rivers.map((r) => (
        <path key={r} d={r} fill="none" stroke="#5f9db5" strokeWidth={3.4 / zoom} strokeLinecap="round" />
      ))}
    </g>
  );
};

/* Alaska needs a map centred on the Bering Strait. */
const bering = makeMap(
  geoAzimuthalEqualArea().rotate([165, -62]).scale(1250).translate(CENTER).clipExtent([[-400, -500], [1500, 2400]]),
);
const usa = bering.shape(country('United States of America'));
const farEast = bering.shape(country('Russia'));
const alaskaBox = bering.area([[-141, 71.5], [-141, 60.2], [-136.5, 58.8], [-131, 56], [-130, 54], [-142, 57], [-160, 50], [-179, 50], [-172, 63], [-168.5, 66], [-168.5, 72]]);

const Snow: React.FC<{f: number; amount?: number}> = ({f, amount = 60}) => (
  <g fill="#ffffff">
    {Array.from({length: amount}, (_, i) => (
      <circle
        key={i}
        cx={(random(`sx${i}`) * 1080 + Math.sin(f * 0.03 + i) * 30 + 1080) % 1080}
        cy={(random(`sy${i}`) * 1400 + f * (2 + random(`sv${i}`) * 3)) % 1400}
        r={3 + random(`sr${i}`) * 5}
        opacity={0.8}
      />
    ))}
  </g>
);

const Pine: React.FC<{x: number; y: number; s: number; c: string}> = ({x, y, s, c}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-7} y={-6} width={14} height={26} fill="#4b3527" />
    <path d="M0,-150 L38,-90 H20 L54,-40 H28 L66,0 H-66 L-28,-40 H-54 L-20,-90 H-38Z" fill={c} />
    <path d="M0,-150 L38,-90 H20 L6,-104 L-8,-90 H-38Z" fill="#fff" />
  </g>
);

const Fur: React.FC<{f: number; t: number}> = ({f, t}) => (
  <Stage color="#bcd3dc">
    <circle cx={830} cy={560} r={95} fill="#fbeed0" />
    {[90, 230, 380, 700, 860, 1010].map((x, i) => (
      <Pine key={x} x={x} y={900 + (i % 2) * 24} s={1.5 + (i % 3) * 0.35} c={i % 2 ? '#2d5a57' : '#23474b'} />
    ))}
    <path d="M0,890 Q270,840 560,890 T1080,870 V1920 H0Z" fill="#f4f8f9" />
    <path d="M0,1040 Q300,990 640,1050 T1080,1020 V1920 H0Z" fill="#e3edf0" />
    {/* Paw prints leading to the coin */}
    {Array.from({length: 9}, (_, i) => {
      const s = Math.min(1, Math.max(0, (t - 4 - i * 3.5) / 5));
      return (
        <g key={i} transform={`translate(${90 + i * 78} ${1290 - i * 24 + (i % 2) * 44}) rotate(${70 + (i % 2) * 8}) scale(${s})`} fill="#5b7480">
          <ellipse rx={18} ry={15} />
          {[-20, -7, 7, 20].map((x) => (
            <circle key={x} cx={x} cy={-22 + Math.abs(x) * 0.35} r={7} />
          ))}
        </g>
      );
    })}
    <g transform={`translate(880 ${1080 - Math.abs(Math.sin(f * 0.09)) * 14}) scale(${Math.min(1, Math.max(0, (t - 32) / 8))})`}>
      <circle r={112} fill="#c98a1c" />
      <circle r={100} fill="#f0b83a" />
      <circle r={78} fill="none" stroke="#c98a1c" strokeWidth={7} />
      <g fill="#8d5a0e" transform="translate(0 10) scale(2)">
        <ellipse rx={18} ry={15} />
        {[-20, -7, 7, 20].map((x) => <circle key={x} cx={x} cy={-22 + Math.abs(x) * 0.35} r={7} />)}
      </g>
    </g>
    <Snow f={f} />
  </Stage>
);

export const Russia: React.FC = () => {
  const {f, at, p, on} = useTimeline('russia');
  const wide: Camera = {x: 530, y: 800, zoom: 0.94};
  const moscow = map.look([42, 57], 2.7);
  const ural = map.look([62, 58], 2.2);
  const siberia = map.look([92, 62], 1.75);
  const east = map.look([128, 62], 1.7);
  const west = map.look([37, 53], 2.6);

  // Yermak to the Pacific runs across three lines without a cut.
  const trek = f >= at(7) ? Math.min(1, (f - at(7)) / (at(10) - at(7) - 24)) : 0;
  const year = Math.round(1582 + 57 * trek);

  let camera = wide;
  if (on(0)) camera = mix({...wide, zoom: 1.08}, wide, p(0, 0, 70));
  if (on(2, 4)) camera = mix(wide, moscow, p(2, 2, 44, easeInOut));
  if (on(5)) camera = mix(moscow, siberia, p(5, 6, 60, easeInOut));
  if (on(7, 9)) camera = trek < 0.4 ? mix(ural, siberia, easeInOut(trek / 0.4)) : mix(siberia, east, easeInOut((trek - 0.4) / 0.6));
  if (on(10)) camera = mix(east, {...wide, y: 780, zoom: 0.96}, p(10, 0, 40, easeInOut));
  if (on(11)) camera = mix(wide, west, p(11, 0, 34, easeInOut));
  const z = camera.zoom;
  const s = (ll: LonLat) => toScreen(camera, map.project(ll));

  const after = (i: number, d = 0, l = 26) => (f < at(i) ? 0 : p(i, d, l));
  const held: Record<string, number> =
    on(0, 1) || f >= at(14)
      ? Object.fromEntries(Object.keys(steps).map((k, i) => [k, on(0) ? p(0, i * 4, 30) : on(14) ? 1 : 1]))
      : {
          moscow: after(2, 26),
          volga: after(4, 8),
          west: Math.min(1, trek / 0.3),
          yenisei: Math.min(1, Math.max(0, (trek - 0.28) / 0.3)),
          lena: Math.min(1, Math.max(0, (trek - 0.55) / 0.3)),
          pacific: f >= at(10) ? 1 : Math.max(0, (trek - 0.82) / 0.18) * 0.6,
          baltic: after(11, 16),
          black: after(11, 44),
        };

  const sold = p(13, 26, 20);
  const see = {x: 540, y: 930, zoom: 1.02};

  return (
    <Shell id="russia" theme={theme}>
      {!on(6) && !on(12, 13) ? (
        <MapView map={map} camera={camera}>
          <Held show={held} zoom={z} dim={on(10) ? 0.35 * p(10, 0, 20) : 0} full={on(0) ? p(0, 30, 16) : on(1) || f >= at(14) ? 1 : 0} />
          {on(7, 9) ? <Draw d={route} p={trek} color={theme.ink} width={6 / z} /> : null}
        </MapView>
      ) : null}

      {on(0) ? <Title top="Russia" bottom={<>itna <span style={{color: '#ffcf5a'}}>bada</span> kaise bana?</>} size={160} /> : null}
      {on(1) ? (
        <>
          <Title top="Russia" bottom={<>itna <span style={{color: '#ffcf5a'}}>bada</span> kaise bana?</>} size={160} />
          <svg width={1080} height={1920} style={{position: 'absolute'}}>
            <rect x={60} y={1010} width={960} height={320} rx={18} fill="#14222be8" />
            <Text x={96} y={1100} size={50} fill="#fffaf0" anchor="start">India</Text>
            <Blocks x={300} y={1036} count={1} size={124} lit={() => p(1, 4, 8)} color="#f0b83a" off="#ffffff18" />
            <Text x={96} y={1246} size={50} fill="#fffaf0" anchor="start">Russia</Text>
            <Blocks x={300} y={1182} count={5} size={124} lit={(i) => p(1, 14 + i * 5, 8)} color={RED} off="#ffffff18" />
          </svg>
        </>
      ) : null}

      {on(2) ? <Header small="Shuruaat" big="Moscow" show={p(2, 14)} /> : null}
      {on(3) ? <Header small="Mongol raaj khatam" big="1480" show={p(3, 2)} /> : null}
      {on(4) ? <Header small="Ivan the Terrible" big="1552" show={p(4, 2)} /> : null}
      {on(2, 4) ? <Pin at={s([37.6, 55.75])} text="Moscow" show={p(2, 34)} side="left" /> : null}
      {on(4) ? <Pin at={s([49.1, 55.8])} text="Kazan" show={p(4, 14)} side="right" /> : null}
      {on(5) ? <Header small="Ural ke paar" big="Siberia" show={p(5, 8)} size={190} /> : null}
      {on(5) ? (
        <svg width={1080} height={1920} style={{position: 'absolute'}}>
          <path
            d={`M${s([60, 58])[0]},${s([60, 58])[1]} L${s([60, 58])[0] + 620 * p(5, 34, 30)},${s([60, 58])[1]}`}
            stroke={RED} strokeWidth={26} strokeDasharray="44 26" fill="none"
          />
        </svg>
      ) : null}

      {on(6) ? <Fur f={f} t={f - at(6)} /> : null}
      {on(6) ? <Header small="Sable ki fur" big="Naram sona" show={p(6, 4)} size={150} /> : null}

      {on(7, 9) ? (
        <>
          <Header small="Yermak se Pacific tak" big={String(year)} />
          {forts.map((x) => (
            <Pin key={x.name} at={s(x.at)} text={x.name} side={x.side ?? 'up'} show={year >= x.year ? 1 : 0} />
          ))}
        </>
      ) : null}

      {on(10) ? (
        <>
          <Header small="Siberia ke log" big="Fur ka tax" show={p(10, 2)} size={150} />
          {([['Khanty', [70, 62], 'up'], ['Evenki', [101, 63], 'down'], ['Sakha', [128, 66], 'up'], ['Chukchi', [172, 67], 'left']] as const).map(
            ([name, ll, side], i) => (
              <Pin key={name} at={s(ll as unknown as LonLat)} text={name} side={side} show={p(10, 14 + i * 6)} />
            ),
          )}
          <Note y={1250}>Tax, ladai aur nayi beemariyon se bahut log mare</Note>
        </>
      ) : null}

      {on(11) ? (
        <>
          <Header small="Samundar tak" big={f < at(11) + 44 ? '1703' : '1783'} show={p(11, 2)} />
          <Pin at={s([30.3, 59.9])} text="Peter: Baltic" show={p(11, 20)} side="up" />
          <Pin at={s([37.5, 43.6])} text="Catherine: Black Sea" show={p(11, 48)} side="down" />
        </>
      ) : null}

      {on(12, 13) ? (
        <>
          <MapView map={bering} camera={mix({...see, zoom: 1.2}, see, p(12, 0, 60))}>
            <path d={farEast} fill={RED} />
            <clipPath id="alaska"><path d={alaskaBox} /></clipPath>
            <g clipPath="url(#alaska)">
              <path d={usa} fill={RED} />
              <path d={usa} fill="#2c5aa0" opacity={f >= at(13) ? sold : 0} />
            </g>
          </MapView>
          <Header small={on(12) ? 'Russia ka' : 'Bik gaya'} big={on(12) ? 'Alaska' : '1867'} show={p(on(12) ? 12 : 13, 2)} />
          <Pin at={toScreen(see, bering.project([-152, 65]))} text="Alaska" show={p(12, 12)} />
          <Pin at={toScreen(see, bering.project([172, 66.5]))} text="Russia" show={p(12, 6)} side="down" />
          {on(13) ? (
            <div style={{position: 'absolute', top: 1130, width: '100%', textAlign: 'center', opacity: p(13, 30, 10), transform: `rotate(-3deg) scale(${1.3 - 0.3 * p(13, 30, 12)})`}}>
              <span style={{fontFamily: 'Mukta', fontWeight: 800, fontSize: 84, color: '#14222b', backgroundColor: '#f0b83a', padding: '18px 34px 6px', borderRadius: 14}}>
                72 lakh dollar
              </span>
            </div>
          ) : null}
        </>
      ) : null}

      {on(14, 15) ? (
        <>
          <Header small="Aaj" big="11 time zone" show={p(14, 2)} size={150} />
          <svg width={1080} height={1920} style={{position: 'absolute'}}>
            {Array.from({length: 11}, (_, i) => {
              const show = p(14, 8 + i * 3, 10);
              const hour = (2 + i) % 12;
              return (
                <g key={i} transform={`translate(${96 + i * 88.8} ${1180 + (i % 2) * 92}) scale(${show})`}>
                  <circle r={42} fill="#fffaf0" stroke={NAVY} strokeWidth={7} />
                  <path d="M0,0 V-30" stroke={NAVY} strokeWidth={5} strokeLinecap="round" />
                  <path d="M0,0 V-21" stroke={RED} strokeWidth={8} strokeLinecap="round" transform={`rotate(${hour * 30})`} />
                </g>
              );
            })}
          </svg>
        </>
      ) : null}
    </Shell>
  );
};
