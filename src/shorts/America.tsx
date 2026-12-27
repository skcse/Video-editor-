import {geoAzimuthalEqualArea} from 'd3-geo';
import {easeInOut} from '../history/theme';
import {
  CENTER, country, Draw, Header, makeMap, MapView, mix, Note, Pin, Shell, Stage, Text, Title, toScreen,
  useTimeline, type Camera, type LonLat, type Theme,
} from './kit';

const theme: Theme = {
  sea: '#0e4a54', ripple: '#1b6570', land: '#d9cfb8', edge: '#7d7560', ink: '#0d2226', paper: '#f6edd8',
  main: '#d9581e', accent: '#ffd04f', onAccent: '#1b1208',
};
const BLUE = '#2f62b8';
const ORANGE = '#e2762b';
const CREAM = '#f6edd8';

const map = makeMap(
  geoAzimuthalEqualArea().rotate([82, -6]).scale(560).translate(CENTER).clipExtent([[-900, -700], [2100, 2700]]),
);
const usa = map.shape(country('United States of America'));
const latinNames = [
  'Mexico', 'Guatemala', 'Honduras', 'El Salvador', 'Nicaragua', 'Costa Rica', 'Panama', 'Cuba', 'Dominican Rep.',
  'Haiti', 'Colombia', 'Venezuela', 'Ecuador', 'Peru', 'Bolivia', 'Brazil', 'Paraguay', 'Uruguay', 'Argentina', 'Chile',
];
const latin = latinNames.map((n) => map.shape(country(n)));
const uruguay = map.shape(country('Uruguay'));

const rivers = (
  [
    [[-95.2, 47.2], [-93.2, 45], [-91.2, 43.5], [-91.1, 41], [-90.2, 38.7], [-89.2, 37], [-90.1, 35.1], [-91.1, 32.5], [-91.2, 30.5], [-89.4, 29.2]],
    [[-111.5, 46], [-108, 47.8], [-103, 48], [-100.6, 45], [-96.5, 42.5], [-95.5, 40], [-92, 38.6], [-90.2, 38.7]],
    [[-80, 40.4], [-82.2, 38.6], [-85.7, 38.3], [-87.6, 37.8], [-89.2, 37]],
    [[-103.5, 38], [-98, 38], [-95.8, 36.1], [-92.3, 34.7], [-91.1, 33.8]],
  ] as LonLat[][]
).map(map.line);
const amazonRiver = map.line([[-76, -4.5], [-70, -4], [-63, -3.6], [-58, -3], [-54, -2.3], [-50.5, -0.8]]);
const amazonArea = map.area([[-76, 1], [-68, 3], [-60, 3], [-52, 2], [-49, -3], [-54, -9], [-62, -11], [-70, -11], [-76, -7]]);
const south = map.area([[-100, 34.5], [-95, 36.8], [-88, 37], [-80, 39.2], [-75, 38.6], [-75, 34.5], [-79.5, 30.5], [-79.5, 25], [-83.5, 25], [-90, 28], [-97.5, 26]]);
const andes: LonLat[] = [
  [-73, 8], [-75, 5], [-76.5, 2], [-78.4, -1], [-78.8, -5], [-77.3, -9], [-75, -12.5], [-71.5, -15.5], [-68.3, -18.5],
  [-67.8, -22.5], [-69, -26.5], [-70, -31], [-70.6, -35], [-71.4, -40], [-72.6, -45], [-73, -49.5],
];

const Countries: React.FC<{us?: number; la?: number}> = ({us = 1, la = 1}) => (
  <g>
    <path d={usa} fill={BLUE} opacity={us} stroke={CREAM} strokeWidth={1.5} />
    {latin.map((d, i) => <path key={i} d={d} fill={ORANGE} opacity={la} stroke={CREAM} strokeWidth={1.2} />)}
  </g>
);

const Reason: React.FC<{n: number; text: string; show: number; children?: React.ReactNode}> = ({n, text, show, children}) => (
  <Stage color="#0e4a54">
    <circle cx={540} cy={900} r={330 * show} fill="#d9581e" />
    <circle cx={540} cy={900} r={292 * show} fill="none" stroke="#ffd04f" strokeWidth={8} />
    <Text x={540} y={1015} size={340} fill={CREAM} display opacity={show}>{n}</Text>
    <Text x={540} y={420} size={150} fill="#ffd04f" display opacity={show}>{text}</Text>
    {children}
  </Stage>
);

// Mountain cut open to show the mine shafts.
const Mine: React.FC<{f: number}> = ({f}) => (
  <Stage color="#f0b56a">
    <circle cx={860} cy={590} r={90} fill="#fbe3a6" />
    <path d="M-60,1330 L330,560 L470,700 L600,520 L1140,1330Z" fill="#9c4f2b" />
    <path d="M600,520 L1140,1330 H760Z" fill="#7d3c20" />
    <path d="M330,560 L390,620 L350,650 L300,640Z M600,520 L660,610 L600,630 L560,580Z" fill="#fff6e0" />
    <g stroke="#2a140a" strokeWidth={74} fill="none" strokeLinecap="round" strokeLinejoin="round">
      <path d="M130,1240 H560 L640,1080 H860" />
      <path d="M400,1240 L360,1010 H560" />
    </g>
    {[[250, 985], [600, 985], [900, 1056], [770, 1190], [180, 1165], [470, 1140], [690, 960]].map(([x, y], i) => (
      <path key={i} d="M0,-22 L20,-4 L12,20 L-14,18 L-22,-4Z" transform={`translate(${x} ${y})`} fill={i % 2 ? '#e8edf2' : '#ffd04f'} opacity={0.75 + 0.25 * Math.sin(f * 0.2 + i)} />
    ))}
    {[0, 1, 2].map((i) => {
      const x = 540 - ((f * 2.2 + i * 150) % 450);
      return (
        <g key={i} transform={`translate(${x} 1236)`}>
          <path d="M-34,-24 H34 L26,14 H-26Z" fill="#8d8a86" />
          <path d="M-28,-24 Q0,-50 28,-24Z" fill={i % 2 ? '#e8edf2' : '#ffd04f'} />
          <circle cx={-15} cy={20} r={9} fill="#d8d4cc" />
          <circle cx={15} cy={20} r={9} fill="#d8d4cc" />
        </g>
      );
    })}
    <path d="M0,1330 H1080 V1920 H0Z" fill="#5c2c17" />
  </Stage>
);

const Fields: React.FC<{f: number; t: number}> = ({f, t}) => (
  <Stage color="#bfe0e4">
    <circle cx={200} cy={600} r={84} fill="#ffd97a" />
    <path d="M0,800 Q300,720 640,790 T1080,760 V1920 H0Z" fill="#6f9a4b" />
    {[0, 1, 2].map((row) =>
      [0, 1, 2].map((col) => {
        const s = Math.min(1, Math.max(0, (t - 4 - (row * 3 + col) * 4) / 10));
        const x = 60 + col * 330;
        const y = 850 + row * 165;
        return (
          <g key={`${row}${col}`} opacity={s} transform={`translate(${x} ${y + (1 - s) * 30})`}>
            <rect width={300} height={140} rx={8} fill={(row + col) % 2 ? '#d8b24a' : '#8fb653'} />
            {[0, 1, 2, 3, 4].map((k) => (
              <path key={k} d={`M${110 + k * 38},16 V124`} stroke={(row + col) % 2 ? '#b8912f' : '#6f9a3c'} strokeWidth={9} />
            ))}
            <rect x={22} y={60} width={62} height={52} fill="#fff6e0" />
            <path d="M12,64 L53,24 L94,64Z" fill="#a5442a" />
            <rect x={45} y={84} width={18} height={28} fill="#6d3f1e" />
            <circle cx={74} cy={18 - ((f * 0.6 + col * 9) % 26)} r={7} fill="#ffffff" opacity={0.7} />
          </g>
        );
      }),
    )}
  </Stage>
);

const people = ['Lakota', 'Cherokee', 'Comanche', 'Pawnee', 'Cheyenne', 'Osage'];
const Land: React.FC<{left: number; right: number; native: number}> = ({left, right, native}) => (
  <Stage color="#f6edd8">
    <Text x={280} y={540} size={52} fill="#a9501a">Latin America</Text>
    <Text x={800} y={540} size={52} fill={BLUE} opacity={right}>America</Text>
    <g opacity={left}>
      <rect x={60} y={580} width={440} height={680} rx={10} fill="#eadcbc" />
      <rect x={60} y={580} width={440} height={560 * left} rx={10} fill={ORANGE} />
      <Text x={280} y={860} size={62} fill="#fff6e0">1 bada</Text>
      <Text x={280} y={930} size={62} fill="#fff6e0">zameendaar</Text>
      {Array.from({length: 10}, (_, i) => <rect key={i} x={64 + (i % 5) * 88} y={1152 + Math.floor(i / 5) * 54} width={80} height={46} rx={5} fill="#c9a878" />)}
    </g>
    <g>
      {Array.from({length: 40}, (_, i) => {
        const s = Math.min(1, Math.max(0, right * 2 - (i / 40)));
        return <rect key={i} x={580 + (i % 5) * 88} y={582 + Math.floor(i / 5) * 85} width={80 * s} height={77 * s} rx={5} fill={BLUE} opacity={1 - native * 0.8} />;
      })}
      {people.map((n, i) => (
        <Text key={n} x={800} y={660 + i * 108} size={66} fill="#3a2414" opacity={Math.min(1, Math.max(0, native * 2 - i * 0.18))}>{n}</Text>
      ))}
    </g>
  </Stage>
);

const Bars: React.FC<{grow: number}> = ({grow}) => (
  <Stage color="#0e4a54">
    <path d="M110,1290 H970" stroke={CREAM} strokeWidth={6} />
    <rect x={210} y={1290 - 720 * grow} width={260} height={720 * grow} fill={BLUE} />
    <rect x={610} y={1290 - 90 * grow} width={260} height={90 * grow} fill={ORANGE} />
    <Text x={340} y={1290 - 720 * grow - 28} size={62} fill={CREAM}>{`$${(Math.round(858 * grow) / 10).toFixed(0)},000`}</Text>
    <Text x={740} y={1290 - 90 * grow - 28} size={62} fill={CREAM}>{`$${Math.round(11 * grow)},000`}</Text>
    <Text x={340} y={1345} size={46} fill={CREAM}>America</Text>
    <Text x={740} y={1345} size={46} fill={CREAM}>Latin America</Text>
  </Stage>
);

export const America: React.FC = () => {
  const {f, at, p, on} = useTimeline('america');
  const wide: Camera = {x: 560, y: 905, zoom: 1};
  const us = map.look([-95, 37], 2.5);
  const sa = map.look([-65, -14], 1.35);
  const uy = map.look([-56, -31], 2.6);
  const east = map.look([-86, 35.5], 3);
  let camera = wide;
  if (on(0)) camera = mix({...wide, zoom: 1.12}, wide, p(0, 0, 80));
  if (on(6)) camera = mix(us, east, p(6, 0, 60, easeInOut));
  if (on(12)) camera = mix(us, map.look([-94, 38], 2.9), p(12, 0, 80));
  if (on(13)) camera = mix(wide, sa, p(13, 0, 34, easeInOut));
  if (on(14)) camera = mix(sa, uy, p(14, 0, 50, easeInOut));
  const z = camera.zoom;
  const s = (ll: LonLat) => toScreen(camera, map.project(ll));
  const arc = (a: LonLat, b: LonLat) => {
    const [x0, y0] = map.project(a);
    const [x1, y1] = map.project(b);
    return `M${x0},${y0} Q${(x0 + x1) / 2},${Math.min(y0, y1) - 90} ${x1},${y1}`;
  };

  return (
    <Shell id="america" theme={theme}>
      {on(0, 1) || on(6) || on(12, 14) ? (
        <MapView map={map} camera={camera}>
          <Countries
            us={on(13, 14) ? 0.35 : on(0) ? p(0, 4, 20) : 1}
            la={on(6) || on(12) ? 0.35 : on(14) ? 0.45 : on(0) ? p(0, 26, 20) : 1}
          />
          {on(1) ? (
            <g>
              <Draw d={arc([-6, 50], [-74, 40.5])} p={p(1, 6, 30, easeInOut)} color="#ffd04f" width={12} />
              <Draw d={arc([-8, 39], [-75, 8])} p={p(1, 14, 32, easeInOut)} color="#ffd04f" width={12} />
              <Draw d={arc([-10, 37], [-40, -11])} p={p(1, 20, 32, easeInOut)} color="#ffd04f" width={12} />
            </g>
          ) : null}
          {on(6) ? (
            <g>
              <clipPath id="us"><path d={usa} /></clipPath>
              <g clipPath="url(#us)"><path d={south} fill="#2a1a17" opacity={0.85 * p(6, 24, 26)} /></g>
            </g>
          ) : null}
          {on(12) ? rivers.map((r, i) => (
            <g key={r}>
              <Draw d={r} p={p(12, 4 + i * 9, 34, easeInOut)} color={CREAM} width={(i ? 13 : 20) / z} />
              <Draw d={r} p={p(12, 4 + i * 9, 34, easeInOut)} color="#39b3d6" width={(i ? 8 : 13) / z} />
            </g>
          )) : null}
          {on(13) ? (
            <g>
              <path d={amazonArea} fill="#1f6b3a" opacity={0.92 * p(13, 40, 20)} />
              <Draw d={amazonRiver} p={p(13, 44, 26)} color="#39b3d6" width={8 / z} />
              {andes.map((ll, i) => {
                const [x, y] = map.project(ll);
                return (
                  <g key={i} transform={`translate(${x} ${y}) scale(${(1.5 * p(13, 14 + i * 1.6, 10)) / z})`}>
                    <path d="M-30,20 L0,-34 L30,20Z" fill="#7a5a44" stroke={theme.ink} strokeWidth={4} strokeLinejoin="round" />
                    <path d="M-11,-14 L0,-34 L11,-14 L0,-8Z" fill="#fff" />
                  </g>
                );
              })}
            </g>
          ) : null}
          {on(14) ? <path d={uruguay} fill="#ffd04f" stroke={theme.ink} strokeWidth={4 / z} opacity={p(14, 20, 16)} /> : null}
        </MapView>
      ) : null}

      {on(0) ? <Title top="America ameer," bottom={<>Latin America <span style={{color: '#ffd04f'}}>peeche.</span> Kyun?</>} size={126} small={76} /> : null}
      {on(1) ? (
        <>
          <Header small="Dono par raaj" big="Europe" show={p(1, 2)} size={150} />
          <Pin at={s([-76, 38])} text="1776 azaad" show={p(1, 44)} side="left" />
          <Pin at={s([-62, -14])} text="1800s mein azaad" show={p(1, 52)} side="down" />
        </>
      ) : null}
      {on(2) ? <Bars grow={p(2, 8, 40, easeInOut)} /> : null}
      {on(2) ? <Header small="GDP per person, 2024" big="8 guna" show={p(2, 2)} /> : null}

      {on(3) ? <Reason n={1} text="Sona-chaandi" show={p(3, 2, 18)} /> : null}
      {on(4) ? <Mine f={f} /> : null}
      {on(4) ? <Header small="Mexico aur Peru" big="Khadaanein" show={p(4, 2)} size={140} /> : null}
      {on(5) ? <Fields f={f} t={f - at(5)} /> : null}
      {on(5) ? <Header small="North America" big="Kheti" show={p(5, 2)} size={160} /> : null}
      {on(6) ? (
        <>
          <Header small="Sach yeh bhi hai" big="Ghulaami" show={p(6, 2)} size={150} />
          <Pin at={s([-86, 33.5])} text="South" show={p(6, 36)} size={54} />
        </>
      ) : null}

      {on(7) ? <Reason n={2} text="Zameen" show={p(7, 2, 18)} /> : null}
      {on(8, 10) ? <Land left={p(8, 6, 30, easeInOut)} right={p(9, 6, 40, easeInOut)} native={p(10, 6, 44)} /> : null}
      {on(8, 10) ? (
        <Header small={on(8) ? 'Kiske paas?' : on(9) ? 'Homestead Act' : 'Asli maalik'} big={on(8) ? 'Zameen' : on(9) ? '1862' : 'Native log'} show={p(on(8) ? 8 : on(9) ? 9 : 10, 2)} size={150} />
      ) : null}

      {on(11) ? <Reason n={3} text="Bhoogol" show={p(11, 2, 18)} /> : null}
      {on(12) ? (
        <>
          <Header small="Sasta highway" big="Mississippi" show={p(12, 2)} size={140} />
          <Pin at={s([-90.07, 29.95])} text="New Orleans" show={p(12, 42)} side="down" />
          <Pin at={s([-90.2, 38.63])} text="St. Louis" show={p(12, 26)} side="left" />
        </>
      ) : null}
      {on(13) ? (
        <>
          <Header small="Bade rode" big="Pahaad, jungle" show={p(13, 2)} size={128} />
          <Pin at={s([-70.3, -29])} text="Andes" show={p(13, 24)} side="left" size={50} />
          <Pin at={s([-60, -5])} text="Amazon" show={p(13, 50)} side="right" size={50} />
        </>
      ) : null}
      {on(14) ? (
        <>
          <Header small="High income desh" big="Uruguay" show={p(14, 14)} size={150} />
          <Pin at={s([-56, -33])} text="Uruguay" show={p(14, 34)} side="right" size={50} />
        </>
      ) : null}

      {on(15) ? (
        <Stage color="#0e4a54">
          {['Sona-chaandi', 'Zameen', 'Bhoogol'].map((t, i) => {
            const k = p(15, 2 + i * 8, 14);
            return (
              <g key={t} transform={`translate(${(1 - k) * -300} ${600 + i * 235})`} opacity={k}>
                <rect x={90} y={0} width={900} height={190} rx={20} fill={['#d9581e', '#2f62b8', '#1f6b3a'][i]} />
                <circle cx={200} cy={95} r={64} fill="#ffd04f" />
                <Text x={200} y={122} size={80} fill="#1b1208">{i + 1}</Text>
                <Text x={310} y={128} size={100} fill={CREAM} display anchor="start">{t}</Text>
              </g>
            );
          })}
        </Stage>
      ) : null}
      {on(15) ? <Header small="Historians ki behas jaari hai" big="Aap batao" show={p(15, 2)} size={150} /> : null}
      {on(8, 9) ? <Note>Chitra sirf samjhane ke liye</Note> : null}
    </Shell>
  );
};
