// Shared parts for the narrated shorts. Every scene is placed by narration
// line number, so re-recording the voice moves the pictures with it.
import type {GeoProjection} from 'd3-geo';
import {geoPath} from 'd3-geo';
import {curveCatmullRom, curveCatmullRomClosed, line} from 'd3-shape';
import {createContext, useContext} from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import {feature} from 'topojson-client';
import countriesTopo from 'world-atlas/countries-50m.json';
import landTopo from 'world-atlas/land-50m.json';
import {BODY, DISPLAY, prog} from '../history/theme';
import scripts from './scripts.json';
import timing from './timing.json';

export type ShortId = keyof typeof scripts;
export type Theme = {
  sea: string;
  ripple: string;
  land: string;
  edge: string;
  ink: string;
  paper: string;
  main: string;
  accent: string;
  onAccent: string;
};
export type LonLat = [number, number];
export type XY = [number, number];
export type Camera = {x: number; y: number; zoom: number};

const ThemeContext = createContext<Theme>(null as unknown as Theme);
export const useTheme = () => useContext(ThemeContext);

export const durationOf = (id: ShortId) => timing[id].duration;

export const useTimeline = (id: ShortId) => {
  const f = useCurrentFrame();
  const lines = timing[id].lines;
  // Scenes change just before the line that starts them.
  const at = (i: number) => (i <= 0 ? 0 : i >= lines.length ? timing[id].duration : lines[i].from - 4);
  return {
    f,
    at,
    p: (i: number, delay = 0, length = 16, easing?: (n: number) => number) =>
      prog(f, at(i) + delay, length, easing),
    // True while lines a to b (inclusive) are being spoken.
    on: (a: number, b = a) => f >= at(a) && f < at(b + 1),
  };
};

/* ---------- Text ---------- */

const Captions: React.FC<{id: ShortId}> = ({id}) => {
  const f = useCurrentFrame();
  const t = useTheme();
  const times = timing[id].lines;
  const i = times.findIndex((l, n) => f >= l.from - 2 && f < (times[n + 1]?.from ?? 1e9) - 2);
  if (i < 0) return null;
  const words = scripts[id].lines[i].t.split(' ');
  const total = words.reduce((s, w) => s + w.length + 2, 0);
  const speak = (times[i].to - times[i].from) * 0.92;
  let used = 0;
  return (
    <div
      style={{
        position: 'absolute',
        left: 70,
        right: 70,
        top: 1385,
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'center',
        gap: '6px 16px',
      }}
    >
      {words.map((raw, n) => {
        const start = times[i].from - 2 + (used / total) * speak;
        used += raw.length + 2;
        const p = prog(f, start, 7);
        const strong = raw.startsWith('*');
        return (
          <span
            key={`${i}-${n}`}
            style={{
              fontFamily: BODY,
              fontWeight: 800,
              fontSize: scripts[id].lines[i].t.length > 46 ? 67 : 74,
              lineHeight: 1.18,
              padding: '4px 15px 0',
              borderRadius: 10,
              color: strong ? t.onAccent : '#fffaf0',
              backgroundColor: strong ? t.accent : 'rgba(16,13,12,0.88)',
              opacity: p,
              transform: `translateY(${(1 - p) * 22}px)`,
            }}
          >
            {raw.replaceAll('*', '')}
          </span>
        );
      })}
    </div>
  );
};

export const outline = (color: string, width: number): React.CSSProperties => ({
  WebkitTextStroke: `${width}px ${color}`,
  paintOrder: 'stroke fill',
});

export const Title: React.FC<{top: string; bottom: React.ReactNode; size?: number; small?: number}> = ({
  top,
  bottom,
  size = 134,
  small = 92,
}) => {
  const t = useTheme();
  return (
    <div
      style={{
        position: 'absolute',
        top: 195,
        left: 40,
        right: 40,
        textAlign: 'center',
        fontFamily: DISPLAY,
        lineHeight: 1.06,
        color: '#fffaf0',
        ...outline(t.ink, 20),
      }}
    >
      <div style={{fontSize: size}}>{top}</div>
      <div style={{fontSize: small}}>{bottom}</div>
    </div>
  );
};

// Small tag plus one big word or year at the top of the frame.
export const Header: React.FC<{small: string; big: string; show?: number; size?: number}> = ({
  small,
  big,
  show = 1,
  size = 170,
}) => {
  const t = useTheme();
  return (
    <div style={{position: 'absolute', top: 200, width: '100%', textAlign: 'center', opacity: show}}>
      <span
        style={{
          display: 'inline-block',
          backgroundColor: t.main,
          color: '#fffaf0',
          fontFamily: BODY,
          fontWeight: 800,
          fontSize: 46,
          lineHeight: 1,
          padding: '13px 24px 8px',
          borderRadius: 8,
        }}
      >
        {small}
      </span>
      <div
        style={{
          fontFamily: DISPLAY,
          fontSize: size,
          lineHeight: 1.08,
          color: '#fffaf0',
          transform: `translateY(${(1 - show) * -24}px)`,
          ...outline(t.ink, 18),
        }}
      >
        {big}
      </div>
    </div>
  );
};

export const Note: React.FC<{children: React.ReactNode; y?: number}> = ({children, y = 1322}) => (
  <div
    style={{
      position: 'absolute',
      left: 40,
      top: y,
      fontFamily: BODY,
      fontWeight: 600,
      fontSize: 27,
      lineHeight: 1,
      padding: '8px 12px 4px',
      borderRadius: 6,
      color: '#fffaf0',
      backgroundColor: 'rgba(16,13,12,0.62)',
    }}
  >
    {children}
  </div>
);

export const Text: React.FC<{
  x: number;
  y: number;
  size: number;
  fill: string;
  display?: boolean;
  anchor?: 'start' | 'middle' | 'end';
  opacity?: number;
  children: React.ReactNode;
}> = ({x, y, size, fill, display, anchor = 'middle', opacity = 1, children}) => (
  <text
    x={x}
    y={y}
    textAnchor={anchor}
    fontFamily={display ? DISPLAY : BODY}
    fontWeight={display ? 400 : 800}
    fontSize={size}
    fill={fill}
    opacity={opacity}
  >
    {children}
  </text>
);

/* ---------- Maps ---------- */

const topo = (t: unknown, name: string) => {
  const any = t as any;
  return feature(any, any.objects[name]) as any;
};
const landGeo = topo(landTopo, 'land');
const countryList = topo(countriesTopo, 'countries').features as any[];
export const country = (name: string) => {
  const found = countryList.find((c) => c.properties.name === name);
  if (!found) throw new Error(`No country called ${name}`);
  return found;
};

export const CENTER: XY = [540, 900];

// Full coastlines are slow to draw on every frame. This drops points closer
// together than "step" pixels and islands smaller than "tiny" pixels.
const simplify = (d: string, step: number, tiny: number) =>
  d
    .split('M')
    .slice(1)
    .map((ring) => {
      const pts = ring.replace('Z', '').split('L').map((p) => p.split(',').map(Number));
      const xs = pts.map((p) => p[0]);
      const ys = pts.map((p) => p[1]);
      if (Math.max(...xs) - Math.min(...xs) < tiny && Math.max(...ys) - Math.min(...ys) < tiny) return '';
      const kept = [pts[0]];
      for (const p of pts) {
        const last = kept[kept.length - 1];
        if (Math.hypot(p[0] - last[0], p[1] - last[1]) >= step) kept.push(p);
      }
      return kept.length < 3 ? '' : `M${kept.map((p) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join('L')}Z`;
    })
    .join('');

export const makeMap = (projection: GeoProjection) => {
  const path = geoPath(projection);
  const project = (p: LonLat) => projection(p) as XY;
  const land = path(landGeo) as string;
  return {
    project,
    land: simplify(land, 1.2, 3),
    coast: simplify(land, 7, 14),
    shape: (geo: any) => simplify(path(geo) as string, 1.2, 3),
    line: (pts: LonLat[]) => line().curve(curveCatmullRom.alpha(0.5))(pts.map(project)) as string,
    area: (pts: LonLat[]) => line().curve(curveCatmullRomClosed.alpha(0.5))(pts.map(project)) as string,
    look: (p: LonLat, zoom: number): Camera => {
      const [x, y] = project(p);
      return {x, y, zoom};
    },
  };
};
export type MapKit = ReturnType<typeof makeMap>;

export const mix = (a: Camera, b: Camera, t: number): Camera => ({
  x: a.x + (b.x - a.x) * t,
  y: a.y + (b.y - a.y) * t,
  zoom: a.zoom * Math.pow(b.zoom / a.zoom, t),
});

export const toScreen = (c: Camera, [x, y]: XY): XY => [
  (x - c.x) * c.zoom + CENTER[0],
  (y - c.y) * c.zoom + CENTER[1],
];

export const MapView: React.FC<{map: MapKit; camera: Camera; children?: React.ReactNode; over?: React.ReactNode}> = ({
  map,
  camera: c,
  children,
  over,
}) => {
  const t = useTheme();
  return (
    <AbsoluteFill style={{backgroundColor: t.sea}}>
      <svg width={1080} height={1920} style={{position: 'absolute'}}>
        <g transform={`translate(${CENTER[0]} ${CENTER[1]}) scale(${c.zoom}) translate(${-c.x} ${-c.y})`}>
          {[42, 20].map((w, i) => (
            <path
              key={w}
              d={map.coast}
              fill="none"
              stroke={t.ripple}
              strokeOpacity={0.4 + i * 0.3}
              strokeWidth={w / c.zoom}
              strokeLinejoin="round"
            />
          ))}
          <path d={map.land} fill={t.land} stroke={t.edge} strokeWidth={2 / c.zoom} />
          {children}
        </g>
        {over}
      </svg>
    </AbsoluteFill>
  );
};

// A place label that stays the same size however far the map is zoomed.
export const Pin: React.FC<{
  at: XY;
  text: string;
  show: number;
  side?: 'up' | 'down' | 'left' | 'right';
  size?: number;
  dot?: string;
}> = ({at, text, show, side = 'up', size = 42, dot}) => {
  const t = useTheme();
  if (show <= 0) return null;
  const shift = {
    up: '-50%, calc(-100% - 18px)',
    down: '-50%, 18px',
    left: 'calc(-100% - 20px), -50%',
    right: '20px, -50%',
  }[side];
  return (
    <div style={{position: 'absolute', left: at[0], top: at[1], opacity: Math.min(1, show * 2)}}>
      <div
        style={{
          position: 'absolute',
          width: 24,
          height: 24,
          left: -12,
          top: -12,
          borderRadius: 12,
          boxSizing: 'border-box',
          backgroundColor: dot ?? '#fffaf0',
          border: `6px solid ${t.ink}`,
          transform: `scale(${show})`,
        }}
      />
      <div
        style={{
          position: 'absolute',
          transform: `translate(${shift}) scale(${0.7 + 0.3 * show})`,
          whiteSpace: 'nowrap',
          fontFamily: BODY,
          fontWeight: 800,
          fontSize: size,
          lineHeight: 1,
          padding: '10px 15px 6px',
          borderRadius: 8,
          color: '#1b1512',
          backgroundColor: '#fffaf0',
        }}
      >
        {text}
      </div>
    </div>
  );
};

// Draws a path from start to end.
export const Draw: React.FC<{d: string; p: number; color: string; width: number; opacity?: number}> = ({
  d,
  p,
  color,
  width,
  opacity = 1,
}) =>
  p <= 0 ? null : (
    <path
      d={d}
      pathLength={1}
      fill="none"
      stroke={color}
      strokeWidth={width}
      strokeLinecap="round"
      strokeLinejoin="round"
      strokeDasharray="1 1"
      strokeDashoffset={1 - p}
      opacity={opacity}
    />
  );

// Rows of equal blocks for "this many times bigger" comparisons.
export const Blocks: React.FC<{
  x: number;
  y: number;
  count: number;
  size: number;
  gap?: number;
  lit: (i: number) => number;
  color: string;
  off: string;
}> = ({x, y, count, size, gap = 10, lit, color, off}) => (
  <g>
    {Array.from({length: count}, (_, i) => (
      <g key={i}>
        <rect x={x + i * (size + gap)} y={y} width={size} height={size} rx={6} fill={off} />
        <rect
          x={x + i * (size + gap)}
          y={y + size * (1 - lit(i))}
          width={size}
          height={size * lit(i)}
          rx={6}
          fill={color}
        />
      </g>
    ))}
  </g>
);

export const Stage: React.FC<{color: string; children: React.ReactNode}> = ({color, children}) => (
  <AbsoluteFill style={{backgroundColor: color, overflow: 'hidden'}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      {children}
    </svg>
  </AbsoluteFill>
);

export const Shell: React.FC<{id: ShortId; theme: Theme; children: React.ReactNode}> = ({id, theme, children}) => (
  <ThemeContext.Provider value={theme}>
    <AbsoluteFill style={{backgroundColor: theme.sea}}>
      {children}
      <Captions id={id} />
      <Audio src={staticFile(`shorts/${id}-voice.mp3`)} />
      <Audio src={staticFile(`shorts/${id}-music.mp3`)} />
    </AbsoluteFill>
  </ThemeContext.Provider>
);
