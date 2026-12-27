import {geoMercator} from 'd3-geo';
import {random} from 'remotion';
import {easeInOut} from '../history/theme';
import {
  Blocks, CENTER, country, Draw, Header, makeMap, MapView, mix, Note, Pin, Shell, Stage, Text, Title,
  toScreen, useTimeline, type LonLat, type Theme,
} from './kit';

const theme: Theme = {
  sea: '#0a1a2b', ripple: '#17395a', land: '#3b2c1f', edge: '#6d5236', ink: '#120d0a', paper: '#f4dfb4',
  main: '#0f7f86', accent: '#ffc24a', onAccent: '#1b1208',
};
const WATER = '#38c5cc';
const SAND = '#d9a558';

const map = makeMap(
  geoMercator().center([30.6, 26.9]).scale(3700).translate(CENTER).clipExtent([[-2600, -2600], [3800, 7000]]),
);
const egypt = map.shape(country('Egypt'));

const nile: LonLat[] = [
  [32.9, 22], [32.3, 22.8], [32.9, 24.1], [32.95, 25.1], [32.6, 25.6], [32.75, 26.15], [31.9, 26.3], [31.2, 27.2],
  [30.8, 28.1], [31.1, 29.1], [31.23, 30.05],
];
const rosetta: LonLat[] = [[31.23, 30.05], [30.85, 30.6], [30.4, 31.45]];
const damietta: LonLat[] = [[31.23, 30.05], [31.3, 30.7], [31.8, 31.5]];
const whiteNile: LonLat[] = [[33.2, 0.4], [32.2, 2.3], [31.6, 4.8], [31.2, 7.5], [32, 9.6], [32.8, 12.5], [32.5, 15.6]];
const blueNile: LonLat[] = [[37.3, 11.6], [37.8, 10.4], [35.1, 11.2], [33.6, 13.6], [32.5, 15.6]];
const upperNile: LonLat[] = [[32.5, 15.6], [33.9, 17.8], [32.6, 19.3], [30.6, 18.2], [30.4, 20.2], [32.9, 22]];
const d = {
  nile: map.line(nile), rosetta: map.line(rosetta), damietta: map.line(damietta),
  white: map.line(whiteNile), blue: map.line(blueNile), upper: map.line(upperNile),
};

// One light is about one percent of the population: 95 by the river, 5 elsewhere.
const between = (pts: LonLat[], t: number): LonLat => {
  const n = Math.min(pts.length - 2, Math.floor(t * (pts.length - 1)));
  const k = t * (pts.length - 1) - n;
  return [pts[n][0] + (pts[n + 1][0] - pts[n][0]) * k, pts[n][1] + (pts[n + 1][1] - pts[n][1]) * k];
};
const lights = Array.from({length: 100}, (_, i) => {
  const r = (k: string) => random(`${k}${i}`);
  let p: LonLat;
  if (i < 40) {
    const [lon, lat] = between(nile, 0.2 + 0.8 * r('a'));
    p = [lon + (r('b') - 0.5) * 0.3, lat + (r('c') - 0.5) * 0.2];
  } else if (i < 95) {
    const up = Math.sqrt(r('d'));
    p = [31.2 + (r('e') - 0.5) * 2.1 * up, 30 + up * 1.35];
  } else {
    p = ([[33.8, 27.2], [28.9, 25.5], [27.3, 31.1], [25.6, 29.2], [33.8, 31]] as LonLat[])[i - 95];
  }
  return {at: map.project(p), i};
});

const Lights: React.FC<{show: (i: number) => number; f: number; zoom: number}> = ({show, f, zoom}) => (
  <g>
    {lights.map(({at, i}) => {
      const s = show(i);
      if (s <= 0) return null;
      const glow = 0.8 + 0.2 * Math.sin(f * 0.12 + i);
      return (
        <g key={i} opacity={s}>
          <circle cx={at[0]} cy={at[1]} r={(24 * glow) / zoom} fill="#ffb52e" opacity={0.22} />
          <circle cx={at[0]} cy={at[1]} r={9 / zoom} fill="#ffe3a0" />
        </g>
      );
    })}
  </g>
);

const River: React.FC<{p: number; zoom: number; width?: number; opacity?: number}> = ({p, zoom, width = 12, opacity = 1}) => (
  <g opacity={opacity}>
    {[[3, 0.22], [1, 1]].map(([k, o]) => (
      <g key={k} opacity={o}>
        <Draw d={d.nile} p={Math.min(1, p / 0.8)} color={WATER} width={(width * k) / zoom} />
        <Draw d={d.rosetta} p={Math.max(0, (p - 0.8) / 0.2)} color={WATER} width={(width * 0.8 * k) / zoom} />
        <Draw d={d.damietta} p={Math.max(0, (p - 0.8) / 0.2)} color={WATER} width={(width * 0.8 * k) / zoom} />
      </g>
    ))}
  </g>
);

const dune = (y: number, h: number, shift: number) => {
  let path = `M-20,${y}`;
  for (let x = -20; x <= 1100; x += 20) {
    const a = (x + shift) / 210;
    path += ` L${x},${y - h * (0.5 + 0.35 * Math.sin(a) + 0.15 * Math.sin(a * 2.3 + 1))}`;
  }
  return `${path} V1920 H-20Z`;
};

const Desert: React.FC<{f: number; rain: number}> = ({f, rain}) => (
  <Stage color="#e98f45">
    <rect width={1080} height={1920} fill="#e98f45" />
    <rect width={1080} height={900} fill="#f4b45f" />
    <circle cx={760} cy={640} r={210 + Math.sin(f * 0.08) * 8} fill="#f9d27f" />
    <circle cx={760} cy={640} r={150} fill="#fff0b8" />
    <path d={dune(1020, 240, f * 0.4)} fill="#d98a3f" />
    <path d={dune(1170, 230, 500 + f * 0.7)} fill="#bd6d2e" />
    <path d={dune(1330, 200, 900 + f)} fill="#8f4b20" />
    {rain > 0 ? (
      <g opacity={rain} transform={`translate(${(1 - rain) * -80} 0)`}>
        <path d="M200,560 V1080 Q200,1130 250,1130 H330 Q380,1130 380,1080 V560" fill="#ffffff44" stroke="#fffaf0" strokeWidth={14} strokeLinecap="round" />
        {[0, 1, 2, 3, 4].map((i) => (
          <path key={i} d={`M214,${640 + i * 96} h${i % 2 ? 40 : 70}`} stroke="#fffaf0" strokeWidth={8} />
        ))}
        <rect x={210} y={1112} width={160} height={10} fill={WATER} />
        <Text x={290} y={520} size={56} fill="#2a1408">Aswan</Text>
        <Text x={420} y={1120} size={92} fill="#fffaf0" display anchor="start">~0 mm</Text>
      </g>
    ) : null}
  </Stage>
);

// Cross-section of the river bank: flood, silt, crops and, later, the dam.
const Bank: React.FC<{f: number; flood: number; silt: number; crops: number; dam: number}> = ({f, flood, silt, crops, dam}) => {
  const level = 1175 - flood * 135;
  const wave = (y: number, x0: number, x1: number, shift: number) => {
    let s = `M${x0},${y}`;
    for (let x = x0; x < x1; x += 60) s += ` q15,${-9} 30,0 t30,0`;
    return `${s} V1420 H${x0}Z`.replace(`M${x0}`, `M${x0 - shift}`);
  };
  return (
    <Stage color="#f3cf8b">
      <rect width={1080} height={1920} fill="#f7dca0" />
      <circle cx={210} cy={620} r={92} fill="#e9683c" />
      <g transform={`translate(0 ${(1 - crops) * 420})`}>
        <path d="M560,1130 L760,800 L960,1130Z" fill="#d59a4c" />
        <path d="M760,800 L960,1130 H800Z" fill="#a86f2f" />
        <path d="M840,1130 L950,945 L1060,1130Z" fill="#cf9246" />
        <path d="M950,945 L1060,1130 H975Z" fill="#9b642a" />
      </g>
      <path d="M0,1100 C180,1095 300,1110 390,1190 S560,1300 640,1290 S820,1130 1080,1096 V1920 H0Z" fill={SAND} />
      {/* Dark silt left on both banks */}
      <g opacity={silt} fill="none" stroke="#2c1c12" strokeWidth={34} strokeLinecap="round">
        <path d="M-20,1106 C180,1100 300,1115 380,1186" />
        <path d="M700,1240 C790,1150 900,1112 1100,1102" />
      </g>
      <clipPath id="river">
        <path d="M0,1100 C180,1095 300,1110 390,1190 S560,1300 640,1290 S820,1130 1080,1096 V600 H0Z" />
      </clipPath>
      <g clipPath="url(#river)">
        <path d={wave(level, -120, 1200, (f * 2) % 60)} fill={WATER} opacity={0.92} />
      </g>
      {crops > 0
        ? Array.from({length: 22}, (_, i) => {
            const left = i < 11;
            const x = left ? 16 + i * 31 : 772 + (i - 11) * 30;
            const y = left ? 1100 + Math.max(0, i - 7) ** 2 * 3.2 : 1160 - (i - 11) * 6;
            const h = 74 * Math.min(1, Math.max(0, crops * 1.6 - (i % 11) * 0.055));
            const sway = Math.sin(f * 0.1 + i) * 5;
            return (
              <g key={i} stroke="#3d7a35" strokeWidth={9} strokeLinecap="round" fill="none">
                <path d={`M${x},${y} q${sway / 2},${-h / 2} ${sway},${-h}`} />
                <path d={`M${x},${y - h * 0.4} l${-h * 0.2},${-h * 0.25} M${x},${y - h * 0.4} l${h * 0.2},${-h * 0.25}`} />
              </g>
            );
          })
        : null}
      <path d="M0,1330 H1080 V1920 H0Z" fill="#8a5a2a" />
      {dam > 0 ? (
        <g>
          <rect x={0} y={1330 - dam * 420} width={500} height={dam * 420} fill={WATER} />
          <path d={`M470,1360 L530,${1360 - dam * 500} H590 L720,1360Z`} fill="#8d8a86" stroke="#3a3632" strokeWidth={10} strokeLinejoin="round" />
          {[0, 1, 2].map((i) => (
            <path key={i} d={`M${560 + i * 14},${1300 - i * 6} V${1300 - dam * (330 - i * 40)}`} stroke="#6c6965" strokeWidth={6} />
          ))}
        </g>
      ) : null}
    </Stage>
  );
};

const PERSON = 'M0,-70 a19,19 0 1,1 0.1,0Z M-30,38 V-4 Q-30,-26 0,-26 Q30,-26 30,-4 V38Z';

export const Egypt: React.FC = () => {
  const {f, at, p, on} = useTimeline('egypt');
  const home = {x: 560, y: 870, zoom: 1};
  const basin = map.look([32.6, 15.6], 0.4);
  const cairo = map.look([31.6, 29.8], 2.5);
  const up = map.look([34, 19.5], 0.62);

  let camera = mix({...home, zoom: 1.12}, home, p(0, 0, 90));
  if (on(6)) camera = mix(home, basin, p(6, 0, 45, easeInOut));
  if (on(12)) camera = mix(home, cairo, p(12, 0, 40, easeInOut));
  if (on(13, 14)) camera = mix(home, up, p(13, 0, 40, easeInOut));
  if (on(15, 16)) camera = mix(up, home, p(15, 0, 45, easeInOut));
  const z = camera.zoom;
  const s = (ll: LonLat) => toScreen(camera, map.project(ll));
  const mapOn = on(0, 3) || on(6) || on(12, 16);
  const flow = on(3) ? p(3, 4, 50, easeInOut) : f >= at(6) ? 1 : 0;
  const low = p(14, 6, 40);

  return (
    <Shell id="egypt" theme={theme}>
      {mapOn ? (
        <MapView map={map} camera={camera}>
          <path d={egypt} fill="#6a4a2a" stroke={theme.accent} strokeWidth={5 / z} />
          {f >= at(6) ? (
            <g>
              <Draw d={d.white} p={on(6) ? p(6, 24, 34, easeInOut) : 1} color={WATER} width={9 / z} />
              <Draw d={d.blue} p={on(6) ? p(6, 24, 34, easeInOut) : 1} color={WATER} width={(on(14) ? 9 - 5 * low : 9) / z} />
              <Draw d={d.upper} p={on(6) ? p(6, 44, 24, easeInOut) : 1} color={WATER} width={(on(14) ? 9 - 5 * low : 9) / z} />
            </g>
          ) : null}
          <River p={flow} zoom={z} width={on(14) ? 12 - 8 * low : 12} opacity={on(14) ? 1 - 0.35 * low : 1} />
          <Lights
            f={f}
            zoom={Math.max(z, 0.6)}
            show={(i) => (f < at(1) ? 0 : on(1) ? p(1, 6 + i * 0.5, 8) : on(6) ? 0.5 : on(12) ? 0.8 : 1)}
          />
        </MapView>
      ) : null}

      {on(0) ? (
        <svg width={1080} height={1920} style={{position: 'absolute'}}>
          <g opacity={p(0, 14, 14)}>
            <rect x={60} y={1090} width={960} height={222} rx={18} fill="#120d0ae6" />
            <Text x={92} y={1164} size={46} fill="#fffaf0" anchor="start">India</Text>
            <Blocks x={260} y={1118} count={10} size={62} lit={(i) => p(0, 18 + i, 8)} color={SAND} off="#ffffff18" />
            <Text x={92} y={1272} size={46} fill={theme.accent} anchor="start">Egypt</Text>
            <Blocks x={260} y={1226} count={3} size={62} lit={(i) => p(0, 34 + i * 5, 10)} color={theme.accent} off="#ffffff18" />
          </g>
        </svg>
      ) : null}
      {on(0, 2) ? (
        <Title top="Egypt" bottom={<>itna <span style={{color: theme.accent}}>khaali</span> kyun hai?</>} size={160} />
      ) : null}
      {on(1) ? <Note>1 roshni = lagbhag 1% log</Note> : null}
      {on(2) ? (
        <>
          <Pin at={s([27.6, 27.2])} text="Khaali" show={p(2, 4)} size={56} />
          <Pin at={s([33.4, 28.9])} text="Khaali" show={p(2, 12)} side="right" size={46} />
          <Pin at={s([27.2, 24])} text="Khaali" show={p(2, 20)} size={56} />
        </>
      ) : null}
      {on(3) ? <Header small="Jawab" big="Nile" show={p(3, 6)} size={210} /> : null}

      {on(4, 5) ? <Desert f={f} rain={p(5, 4, 16)} /> : null}
      {on(4, 5) ? <Header small="Egypt" big="Registaan" show={p(4, 2)} size={150} /> : null}

      {on(6) ? (
        <>
          <Header small="Nile" big="~6,600 km" show={p(6, 10)} size={150} />
          <Pin at={s([33.2, 0.4])} text="Lake Victoria" show={p(6, 26)} side="left" />
          <Pin at={s([37.3, 11.6])} text="Ethiopia" show={p(6, 34)} side="up" />
          <Pin at={s([31.23, 30.05])} text="Cairo" show={p(6, 60)} side="left" />
        </>
      ) : null}

      {on(7, 9) ? (
        <Bank
          f={f}
          flood={p(7, 14, 40, easeInOut) - p(8, 2, 34, easeInOut)}
          silt={p(8, 6, 26)}
          crops={p(9, 4, 50)}
          dam={0}
        />
      ) : null}
      {on(7, 9) ? (
        <Header small="Purana Egypt" big={on(7) ? 'Baadh' : on(8) ? 'Kaali mitti' : 'Kheti'} show={p(on(7) ? 7 : on(8) ? 8 : 9, 2)} size={150} />
      ) : null}
      {on(10) ? <Bank f={f} flood={0.15} silt={0} crops={1} dam={p(10, 14, 40, easeInOut)} /> : null}
      {on(10) ? <Header small="Aswan High Dam" big="1970" show={p(10, 2)} /> : null}

      {on(11) ? (
        <Stage color="#123b45">
          {Array.from({length: 10}, (_, i) => {
            const start = i < 2 ? 1 : p(11, 14 + i * 5, 10);
            const x = 220 + (i % 5) * 160;
            const y = 690 + Math.floor(i / 5) * 240;
            return (
              <g key={i} transform={`translate(${x} ${y}) scale(1.8)`}>
                <path d={PERSON} fill="#ffffff1c" />
                <path d={PERSON} fill={i < 2 ? SAND : theme.accent} opacity={start} />
              </g>
            );
          })}
          <Text x={540} y={1130} size={52} fill="#fffaf0">1 aadmi = 1 crore log</Text>
          <rect x={100} y={1200} width={880} height={46} rx={10} fill="#ffffff1c" />
          <rect x={100} y={1200} width={44} height={46} rx={10} fill={WATER} />
          <Text x={170} y={1300} size={42} fill={WATER} anchor="start">Rehne layak zameen: lagbhag 5%</Text>
        </Stage>
      ) : null}
      {on(11) ? <Header small={f < at(11) + 24 ? '1950' : 'Aaj'} big={f < at(11) + 24 ? '2 crore' : '10 crore'} show={p(11, 2)} /> : null}

      {on(12) ? (
        <>
          <Header small="Cairo ke paas" big="Nayi rajdhani" show={p(12, 4)} size={126} />
          <Pin at={s([31.23, 30.05])} text="Cairo" show={p(12, 20)} side="left" />
          <Pin at={s([31.75, 30.0])} text="Nayi rajdhani" show={p(12, 34)} side="right" dot={theme.accent} />
        </>
      ) : null}
      {on(13, 14) ? (
        <>
          <Header small={on(13) ? 'Ethiopia' : 'Egypt ka darr'} big={on(13) ? 'Bada dam' : 'Kam paani?'} show={p(on(13) ? 13 : 14, 4)} size={140} />
          <Pin at={s([35.09, 11.21])} text="GERD dam" show={p(13, 26)} side="up" dot={theme.accent} />
          <Pin at={s([31.23, 30.05])} text="Cairo" show={p(13, 34)} side="left" />
        </>
      ) : null}
      {on(15, 16) ? <Header small="5,000 saal baad bhi" big="Sirf Nile" show={p(15, 8)} size={170} /> : null}
    </Shell>
  );
};
