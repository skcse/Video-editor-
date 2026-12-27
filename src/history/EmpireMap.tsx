import {AbsoluteFill} from 'remotion';
import {
  baburRoutePath,
  cities,
  landPath,
  mountains,
  rivers,
  MAP_CENTER,
  project,
  regionIds,
  regions,
  type CityId,
  type RegionId,
} from './geo';
import {BODY, C} from './theme';

export type Camera = {x: number; y: number; zoom: number};
export type Label = {city: CityId; text: string; show: number; below?: boolean; side?: 'left' | 'right'};

export const cameraOn = (city: CityId, zoom: number): Camera => {
  const [x, y] = project(cities[city]);
  return {x, y, zoom};
};
export const wide: Camera = {x: MAP_CENTER[0], y: MAP_CENTER[1], zoom: 1};
export const mix = (a: Camera, b: Camera, t: number): Camera => ({
  x: a.x + (b.x - a.x) * t,
  y: a.y + (b.y - a.y) * t,
  zoom: a.zoom * Math.pow(b.zoom / a.zoom, t),
});

const labelShift = ({side, below}: Label) => {
  if (side === 'left') return 'calc(-100% - 18px), -50%';
  if (side === 'right') return '18px, -50%';
  return below ? '-50%, 18px' : '-50%, calc(-100% - 16px)';
};

export const EmpireMap: React.FC<{
  camera: Camera;
  // 0 = not held, 1 = fully held.
  held: Partial<Record<RegionId, number>>;
  labels?: Label[];
  route?: number;
}> = ({camera, held, labels = [], route = 0}) => {
  const {x, y, zoom} = camera;
  const active = regionIds.filter((id) => (held[id] ?? 0) > 0);
  const place = (p: [number, number]) => ({
    left: (p[0] - x) * zoom + MAP_CENTER[0],
    top: (p[1] - y) * zoom + MAP_CENTER[1],
  });

  return (
    <AbsoluteFill style={{backgroundColor: C.sea}}>
      <svg width={1080} height={1920} style={{position: 'absolute'}}>
        <defs>
          <clipPath id="land">
            <path d={landPath} />
          </clipPath>
          {active.map((id) => (
            <clipPath key={id} id={`grow-${id}`}>
              <circle
                cx={regions[id].center[0]}
                cy={regions[id].center[1]}
                r={regions[id].radius * (held[id] as number)}
              />
            </clipPath>
          ))}
        </defs>
        <g
          transform={`translate(${MAP_CENTER[0]} ${MAP_CENTER[1]}) scale(${zoom}) translate(${-x} ${-y})`}
        >
          {/* Engraved-map style ripples along the coast */}
          {[54, 36, 20].map((w, i) => (
            <path
              key={w}
              d={landPath}
              fill="none"
              stroke={C.seaLight}
              strokeOpacity={0.35 + i * 0.2}
              strokeWidth={w}
              strokeLinejoin="round"
            />
          ))}
          <path d={landPath} fill={C.land} stroke={C.landEdge} strokeWidth={2} />
          {/* All outlines first, then all fills on top: only the outer edge of
              the whole empire stays visible. */}
          <g clipPath="url(#land)">
            {active.map((id) => (
              <g key={id} clipPath={`url(#grow-${id})`}>
                <path d={regions[id].path} fill="none" stroke={C.gold} strokeWidth={11} />
              </g>
            ))}
            {active.map((id) => (
              <g key={id} clipPath={`url(#grow-${id})`}>
                <path d={regions[id].path} fill={C.red} stroke={C.red} strokeWidth={1.5} />
              </g>
            ))}
          </g>
          <g clipPath="url(#land)" fill="none" strokeLinecap="round" strokeLinejoin="round">
            {rivers.map((d) => (
              <path key={d} d={d} stroke="#3f7f95" strokeWidth={4} />
            ))}
          </g>
          {mountains.map(([mx, my, size]) => (
            <g key={`${mx}-${my}`} transform={`translate(${mx} ${my}) scale(${size})`}>
              <path d="M-17,10 L0,-16 L17,10Z" fill="#c7a970" stroke={C.ink} strokeWidth={2.5} strokeLinejoin="round" />
              <path d="M0,-16 L17,10 L4,10Z" fill={C.landEdge} />
            </g>
          ))}
          {route > 0 ? (
            <path
              d={baburRoutePath}
              pathLength={1}
              fill="none"
              stroke={C.ink}
              strokeWidth={5}
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeDasharray={1}
              strokeDashoffset={1 - route}
            />
          ) : null}
        </g>
      </svg>
      {labels
        .filter((l) => l.show > 0)
        .map((l) => {
          const at = place(project(cities[l.city]));
          return (
            <div key={l.text} style={{position: 'absolute', ...at, opacity: Math.min(1, l.show * 2)}}>
              <div
                style={{
                  position: 'absolute',
                  width: 22,
                  height: 22,
                  left: -11,
                  top: -11,
                  borderRadius: 11,
                  backgroundColor: C.cream,
                  border: `6px solid ${C.ink}`,
                  boxSizing: 'border-box',
                  transform: `scale(${l.show})`,
                }}
              />
              <div
                style={{
                  position: 'absolute',
                  transform: `translate(${labelShift(l)}) scale(${0.7 + 0.3 * l.show})`,
                  whiteSpace: 'nowrap',
                  fontFamily: BODY,
                  fontWeight: 800,
                  fontSize: 42,
                  lineHeight: 1,
                  padding: '10px 16px 6px',
                  borderRadius: 8,
                  color: C.ink,
                  backgroundColor: C.cream,
                }}
              >
                {l.text}
              </div>
            </div>
          );
        })}
    </AbsoluteFill>
  );
};
