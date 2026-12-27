import {AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Battle} from './Battle';
import {Captions, type Caption} from './Captions';
import {cameraOn, EmpireMap, mix, wide, type Label} from './EmpireMap';
import {regionIds, type RegionId} from './geo';
import {Secrets} from './Secrets';
import {BODY, C, DISPLAY, easeInOut, prog} from './theme';

export const MUGHAL_DURATION = 1800; // 60 seconds at 30 fps

// Scene starts, in frames.
const S = {hook: 0, babur: 150, battle: 330, humayun: 570, akbar: 780, secrets: 1110, peak: 1410, fall: 1620};

const captions: Caption[] = [
  {from: 14, to: 76, text: 'Shuruaat: lagbhag *12,000* sainik.'},
  {from: 78, to: 150, text: 'Anjaam: *40* *lakh* sq km ka empire.'},
  {from: 156, to: 240, text: 'Babur *Kabul* se Dilli ki taraf nikla.'},
  {from: 243, to: 330, text: 'Saamne tha sultan *Ibrahim* *Lodi.*'},
  {from: 336, to: 405, text: 'Lodi ki fauj *kai* *guna* badi thi.'},
  {from: 408, to: 475, text: 'Par Babur ke paas *topein* thi.'},
  {from: 478, to: 570, text: 'Haathi dar kar bhaage. *Dilli* *Babur* *ki!*'},
  {from: 578, to: 650, text: 'Phir beta *Humayun* sab haar gaya.'},
  {from: 653, to: 715, text: '*Sher* *Shah* ne use bhaga diya.'},
  {from: 718, to: 780, text: '*15* *saal* baad Dilli wapas li.'},
  {from: 786, to: 862, text: 'Akbar badshah bana, sirf *13* *saal* ka.'},
  {from: 865, to: 960, text: 'Phir usne *ek-ek* *karke* raajya jode.'},
  {from: 963, to: 1110, text: '*Gujarat* se *Bengal,* Kashmir se Sindh.'},
  {from: 1116, to: 1160, text: 'Raaz? Sirf talwar *nahi.*'},
  {from: 1162, to: 1241, text: 'Pehla: topein aur *barood.*'},
  {from: 1243, to: 1323, text: 'Doosra: *Rajput* raajaon se rishte.'},
  {from: 1325, to: 1410, text: 'Teesra: *Mansabdari.* Har afsar ka rank.'},
  {from: 1416, to: 1505, text: 'Phir Aurangzeb ne *Deccan* bhi jeeta.'},
  {from: 1508, to: 1620, text: 'Ab tak ka *sabse* *bada* Mughal Empire.'},
  {from: 1626, to: 1698, text: 'Par *1707* ke baad sab bikharne laga.'},
  {from: 1701, to: 1800, text: 'Jeetna ek baat, *sambhalna* *doosri.*'},
];

// When each region joins during Akbar's reign.
const akbarGains: [RegionId, number][] = [
  ['malwa', 872],
  ['rajputana', 900],
  ['gujarat', 932],
  ['bengal', 966],
  ['kashmir', 1000],
  ['sindh', 1032],
  ['orissa', 1040],
  ['kandahar', 1064],
];
const akbarLabels: {city: Label['city']; text: string; at: number; below?: boolean; side?: Label['side']}[] = [
  {city: 'malwa', text: 'Malwa 1561', at: 876, below: true},
  {city: 'chittor', text: 'Chittor 1568', at: 904},
  {city: 'gujarat', text: 'Gujarat 1573', at: 936, below: true},
  {city: 'bengal', text: 'Bengal 1576', at: 970},
  {city: 'kashmir', text: 'Kashmir 1586', at: 1004},
  {city: 'sindh', text: 'Sindh 1591', at: 1036, below: true},
  {city: 'kandahar', text: 'Kandahar 1595', at: 1068, side: 'right'},
];

type Held = Partial<Record<RegionId, number>>;

// Kandahar was lost to the Safavids in 1649, so it is not part of the peak.
const peakRegions = regionIds.filter((id) => id !== 'kandahar');
const allAt = (ids: RegionId[], value: (id: RegionId, i: number) => number): Held =>
  Object.fromEntries(ids.map((id, i) => [id, value(id, i)]));

const Header: React.FC<{small: string; big: string}> = ({small, big}) => {
  const p = prog(useCurrentFrame(), 2, 16);
  return (
    <div style={{position: 'absolute', top: 205, width: '100%', textAlign: 'center', opacity: p}}>
      <div
        style={{
          display: 'inline-block',
          backgroundColor: C.red,
          color: C.cream,
          fontFamily: BODY,
          fontWeight: 800,
          fontSize: 46,
          lineHeight: 1,
          padding: '13px 24px 8px',
          borderRadius: 8,
          transform: `translateY(${(1 - p) * -30}px)`,
        }}
      >
        {small}
      </div>
      <div
        style={{
          fontFamily: DISPLAY,
          fontSize: 178,
          lineHeight: 1.05,
          color: C.cream,
          WebkitTextStroke: `18px ${C.ink}`,
          paintOrder: 'stroke fill',
          fontVariantNumeric: 'tabular-nums',
        }}
      >
        {big}
      </div>
    </div>
  );
};

// Counts through [frame, value] pairs, so years stay in step with the map.
const countThrough = (frame: number, keys: [number, number][]) =>
  Math.round(
    interpolate(frame, keys.map((k) => k[0]), keys.map((k) => k[1]), {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    }),
  );
const count = (frame: number, from: number, to: number, a: number, b: number) =>
  countThrough(frame, [[from, a], [to, b]]);

const MapNote: React.FC = () => (
  <div
    style={{
      position: 'absolute',
      left: 40,
      top: 1325,
      fontFamily: BODY,
      fontWeight: 600,
      fontSize: 26,
      lineHeight: 1,
      padding: '7px 12px 4px',
      borderRadius: 6,
      color: C.cream,
      backgroundColor: 'rgba(20,14,10,0.6)',
    }}
  >
    Seemaayein lagbhag hain
  </div>
);

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <>
      <EmpireMap
        camera={mix(cameraOn('dilli', 1.25), wide, prog(frame, 0, 130, easeInOut))}
        held={allAt(peakRegions, (_, i) => (i === 0 ? 1 : prog(frame, 4 + i * 6, 30)))}
      />
      <div
        style={{
          position: 'absolute',
          top: 200,
          left: 60,
          right: 60,
          textAlign: 'center',
          fontFamily: DISPLAY,
          fontSize: 134,
          lineHeight: 1.02,
          color: C.cream,
          WebkitTextStroke: `20px ${C.ink}`,
          paintOrder: 'stroke fill',
        }}
      >
        Mughal Empire
        <br />
        <span style={{fontSize: 96}}>
          <span style={{color: C.gold}}>itna bada</span> kaise bana?
        </span>
      </div>
    </>
  );
};

const Babur: React.FC = () => {
  const frame = useCurrentFrame() + S.babur;
  const t = prog(frame, 150, 26);
  return (
    <>
      <EmpireMap
        camera={mix(mix(wide, cameraOn('kabul', 2), t), {x: 495, y: 640, zoom: 1.75}, prog(frame, 178, 80, easeInOut))}
        held={{kabul: 1}}
        route={prog(frame, 178, 80, easeInOut)}
        labels={[
          {city: 'kabul', text: 'Kabul', show: prog(frame, 160, 12)},
          {city: 'panipat', text: 'Panipat', show: prog(frame, 250, 14)},
          {city: 'dilli', text: 'Dilli', show: prog(frame, 262, 14), below: true},
        ]}
      />
      <Header small="Babur" big="1526" />
    </>
  );
};

const Humayun: React.FC = () => {
  const frame = useCurrentFrame() + S.humayun;
  const grip = 1 - prog(frame, 612, 50, easeInOut) + prog(frame, 716, 34, easeInOut);
  const year =
    frame < 600 ? 1530 : frame < 716 ? count(frame, 604, 640, 1530, 1540) : count(frame, 716, 748, 1540, 1555);
  return (
    <>
      <EmpireMap
        camera={mix(cameraOn('dilli', 1.5), cameraOn('dilli', 1.7), prog(frame, 570, 210, (n) => n))}
        held={{kabul: grip, hindustan: grip * prog(frame, 562, 30)}}
        labels={[{city: 'dilli', text: 'Dilli', show: prog(frame, 574, 12), below: true}]}
      />
      <Header small="Humayun" big={String(year)} />
    </>
  );
};

const Akbar: React.FC = () => {
  const frame = useCurrentFrame() + S.akbar;
  const held: Held = {kabul: 1, hindustan: 1};
  for (const [id, at] of akbarGains) held[id] = prog(frame, at, 26);
  return (
    <>
      <EmpireMap
        camera={mix(cameraOn('dilli', 1.7), {x: 520, y: 850, zoom: 1.08}, prog(frame, 800, 80, easeInOut))}
        held={held}
        labels={akbarLabels.map((l) => ({...l, show: prog(frame, l.at, 14) - prog(frame, l.at + 58, 10)}))}
      />
      <Header small="Akbar" big={String(countThrough(frame, [[862, 1556], [876, 1561], [904, 1568], [936, 1573], [970, 1576], [1004, 1586], [1036, 1591], [1068, 1595]]))} />
    </>
  );
};

const Peak: React.FC = () => {
  const frame = useCurrentFrame() + S.peak;
  const late: Partial<Record<RegionId, number>> = {
    khandesh: 1412,
    gondwana: 1414,
    ahmadnagar: 1420,
    bijapur: 1442,
    golconda: 1468,
  };
  const lakh = count(frame, 1512, 1560, 0, 40);
  const big = prog(frame, 1510, 14);
  return (
    <>
      <EmpireMap
        camera={mix({x: 540, y: 980, zoom: 1.12}, wide, prog(frame, 1410, 150, easeInOut))}
        held={allAt(peakRegions, (id) => (late[id] ? prog(frame, late[id] as number, 28) : 1))}
        labels={[
          {city: 'bijapur', text: 'Bijapur 1686', side: 'left', show: prog(frame, 1446, 14) * (1 - big)},
          {city: 'golconda', text: 'Golconda 1687', side: 'right', show: prog(frame, 1472, 14) * (1 - big)},
        ]}
      />
      <Header small="Aurangzeb" big={String(countThrough(frame, [[1412, 1658], [1446, 1686], [1472, 1687]]))} />
      {big > 0 ? (
        <div
          style={{
            position: 'absolute',
            top: 790,
            width: '100%',
            textAlign: 'center',
            color: C.cream,
            opacity: big,
            transform: `scale(${0.8 + 0.2 * big})`,
          }}
        >
          <div style={{fontFamily: DISPLAY, fontSize: 200, lineHeight: 1, WebkitTextStroke: `20px ${C.ink}`, paintOrder: 'stroke fill'}}>
            {lakh} lakh
          </div>
          <div style={{fontFamily: BODY, fontWeight: 800, fontSize: 60, lineHeight: 1.2, WebkitTextStroke: `12px ${C.ink}`, paintOrder: 'stroke fill'}}>
            sq km (lagbhag)
          </div>
        </div>
      ) : null}
    </>
  );
};

// Far provinces go first; the land around Delhi goes last.
const fallOrder: RegionId[] = [
  'bijapur', 'golconda', 'ahmadnagar', 'gujarat', 'kabul', 'malwa', 'khandesh', 'bengal',
  'gondwana', 'orissa', 'sindh', 'rajputana', 'kashmir', 'hindustan',
];
const Fall: React.FC = () => {
  const frame = useCurrentFrame() + S.fall;
  return (
    <>
      <EmpireMap
        camera={mix(wide, cameraOn('dilli', 1.35), prog(frame, 1640, 150, easeInOut))}
        held={allAt(fallOrder, (id, i) => {
          const gone = prog(frame, 1636 + i * 4, 26, easeInOut);
          return id === 'hindustan' ? 1 - gone * 0.86 : 1 - gone;
        })}
        labels={[{city: 'dilli', text: 'Dilli', show: prog(frame, 1735, 14), below: true}]}
      />
      <Header small="Girawat" big={String(countThrough(frame, [[1640, 1707], [1712, 1771], [1750, 1857]]))} />
      <div
        style={{
          position: 'absolute',
          top: 1130,
          width: '100%',
          textAlign: 'center',
          opacity: prog(frame, 1748, 14),
        }}
      >
        <span
          style={{
            fontFamily: BODY,
            fontWeight: 800,
            fontSize: 56,
            color: C.cream,
            backgroundColor: C.red,
            padding: '14px 28px 8px',
            borderRadius: 10,
          }}
        >
          Agla kaunsa empire? Comment karo
        </span>
      </div>
    </>
  );
};

const scenes: [number, number, React.FC, boolean][] = [
  [S.hook, S.babur, Hook, true],
  [S.babur, S.battle, Babur, true],
  [S.battle, S.humayun, Battle, false],
  [S.humayun, S.akbar, Humayun, true],
  [S.akbar, S.secrets, Akbar, true],
  [S.secrets, S.peak, Secrets, false],
  [S.peak, S.fall, Peak, true],
  [S.fall, MUGHAL_DURATION, Fall, true],
];

// The pictures alone, so the narrated version can reuse them.
export const MughalScenes: React.FC = () => {
  return (
    <AbsoluteFill style={{backgroundColor: C.sea}}>
      {scenes.map(([from, to, Scene, isMap]) => (
        <Sequence key={from} from={from} durationInFrames={to - from}>
          <Scene />
          {isMap ? <MapNote /> : null}
        </Sequence>
      ))}
      <Sequence from={S.battle} durationInFrames={S.humayun - S.battle}>
        <BattleTitle />
      </Sequence>
    </AbsoluteFill>
  );
};

export const MughalEmpire: React.FC = () => (
  <AbsoluteFill>
    <MughalScenes />
    <Captions lines={captions} />
    <Audio src={staticFile('history/mughal-sound.mp3')} />
  </AbsoluteFill>
);

const BattleTitle: React.FC = () => {
  const p = prog(useCurrentFrame(), 2, 16);
  return (
    <div style={{position: 'absolute', top: 205, width: '100%', textAlign: 'center', opacity: p, color: C.ink}}>
      <div style={{fontFamily: DISPLAY, fontSize: 118, lineHeight: 1}}>Panipat ki ladai</div>
      <div style={{fontFamily: BODY, fontWeight: 800, fontSize: 50, lineHeight: 1.3}}>21 April 1526</div>
    </div>
  );
};
