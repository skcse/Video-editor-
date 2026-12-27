import {geoMercator, geoPath} from 'd3-geo';
import {curveCatmullRom, curveCatmullRomClosed, line} from 'd3-shape';
import {feature} from 'topojson-client';
import landTopo from 'world-atlas/land-50m.json';

// Everything is projected once, when the module loads. Only land is drawn:
// modern borders would be wrong for this period.
type LonLat = [number, number];

export const MAP_CENTER: [number, number] = [540, 930];

const projection = geoMercator()
  .center([78.5, 22.8])
  .scale(1760)
  .translate(MAP_CENTER)
  .clipExtent([
    [-500, -300],
    [1700, 2300],
  ]);

export const project = (p: LonLat): [number, number] =>
  projection(p) as [number, number];

const topo = landTopo as any;
export const landPath = geoPath(projection)(
  feature(topo, topo.objects.land) as any,
) as string;

const blob = (points: LonLat[]) =>
  line().curve(curveCatmullRomClosed.alpha(0.5))(points.map(project)) as string;

const centroid = (points: LonLat[]): [number, number] => {
  const p = points.map(project);
  return [
    p.reduce((s, c) => s + c[0], 0) / p.length,
    p.reduce((s, c) => s + c[1], 0) / p.length,
  ];
};

// Approximate extents, hand-drawn from general historical maps. Neighbouring
// regions overlap on purpose so that no gaps show; edges that run into the sea
// are clipped to the coastline.
const outlines = {
  kabul: [[66.3, 35.6], [69, 36.2], [71.6, 36], [72.4, 34.4], [71.6, 32.8], [69, 31.8], [66.6, 32.4], [65.8, 34]],
  hindustan: [[71, 34], [74, 33.4], [76.2, 32.2], [78.6, 30.6], [80.6, 28.8], [84, 27.3], [85.2, 26], [84, 24.6], [80, 24.7], [77.4, 25], [75.8, 26.8], [74, 28.4], [72, 29.6], [70, 31.2], [69.8, 33]],
  malwa: [[74, 25.6], [77.5, 25.8], [80.4, 25.4], [80.8, 23.4], [78.4, 21.6], [75, 21.4], [73.6, 22.6]],
  rajputana: [[70, 28.8], [73, 30], [76.6, 27.4], [78.2, 25], [75, 23.8], [72.3, 23.9], [70, 25.6]],
  gujarat: [[67.8, 24.3], [71, 25.2], [74.2, 24.5], [74.7, 22], [73.6, 20], [71.5, 19.6], [68, 20.4]],
  bengal: [[83.4, 27.6], [88, 26.8], [89.8, 26.3], [91.4, 25.2], [91.8, 23], [91.2, 21.4], [87, 20.6], [85.4, 22], [82.6, 23.4], [80, 24.4], [81, 26.4]],
  kashmir: [[72.6, 33], [73, 35], [75, 35.6], [77.4, 34.8], [77.6, 33], [76.4, 31.6], [74.4, 32]],
  sindh: [[66, 24.4], [67, 28.5], [69.6, 32], [72.6, 30.8], [71.2, 28], [71.4, 24], [68, 22.8]],
  orissa: [[82.8, 23.8], [87.6, 22.6], [88, 20.4], [85.4, 18.6], [82.8, 20.2]],
  kandahar: [[61.8, 24.6], [62.4, 29], [64, 32.6], [67, 33.4], [70, 32.6], [68, 28.5], [67, 24.2]],
  khandesh: [[72.4, 21.6], [77, 22.6], [80.6, 22.4], [80.6, 19.6], [77, 19.2], [73.8, 19.6]],
  gondwana: [[79, 24.8], [84, 24.4], [84, 20.4], [80.4, 19.2], [78.6, 21.6]],
  ahmadnagar: [[72.2, 20.6], [77, 20.4], [81, 20.4], [80, 18.2], [76, 17.4], [72.6, 17.6]],
  bijapur: [[72.8, 18.4], [77.6, 18.6], [78.6, 15], [79, 12.4], [76.4, 13], [74, 14.6]],
  golconda: [[76.8, 19], [80, 20], [83.6, 20.2], [86, 19.2], [82.6, 16], [81, 13], [80.4, 10.8], [78, 11.2], [77.6, 15]],
} satisfies Record<string, LonLat[]>;

export type RegionId = keyof typeof outlines;
export const regionIds = Object.keys(outlines) as RegionId[];

export const regions = Object.fromEntries(
  regionIds.map((id) => {
    const pts = outlines[id] as LonLat[];
    const center = centroid(pts);
    const radius =
      Math.max(
        ...pts.map((p) => {
          const [x, y] = project(p);
          return Math.hypot(x - center[0], y - center[1]);
        }),
      ) * 1.15;
    return [id, {path: blob(pts), center, radius}];
  }),
) as Record<RegionId, {path: string; center: [number, number]; radius: number}>;

export const cities = {
  kabul: [69.17, 34.53],
  dilli: [77.21, 28.65],
  panipat: [76.97, 29.39],
  chittor: [74.63, 24.88],
  malwa: [75.4, 22.6],
  gujarat: [72.58, 23.03],
  bengal: [88.14, 24.9],
  kashmir: [74.8, 34.08],
  sindh: [68.37, 25.39],
  kandahar: [65.7, 31.61],
  bijapur: [75.71, 16.83],
  golconda: [78.4, 17.38],
} satisfies Record<string, LonLat>;
export type CityId = keyof typeof cities;

const smooth = (points: LonLat[]) =>
  line().curve(curveCatmullRom.alpha(0.5))(points.map(project)) as string;

// Babur's way in: Kabul, Khyber, Lahore, Sirhind, Panipat.
export const baburRoutePath = smooth([
  [69.17, 34.53], [71.1, 34.1], [72.4, 33.6], [74.34, 31.55], [76.38, 30.64], [76.97, 29.39],
]);

// Simplified courses, only there to help people read the map.
export const rivers = (
  [
    // Indus
    [[77.6, 34.1], [75, 35.4], [73.2, 35], [72.4, 34], [71.6, 32.5], [70.9, 31], [70.6, 29.5], [69.2, 28], [68.2, 26.6], [68.3, 25.2], [67.5, 23.9]],
    // Ganga
    [[79, 30.8], [78.2, 29.9], [78.9, 28], [80.3, 26.5], [81.9, 25.4], [83, 25.3], [85.1, 25.6], [87, 25.3], [88, 24.6], [89.5, 23.8], [90.7, 22.4]],
    // Yamuna
    [[78.4, 31], [77.4, 29.8], [77.25, 28.6], [77.7, 27.5], [78.1, 27.1], [79.5, 26.3], [81.9, 25.4]],
    // Brahmaputra
    [[95, 27.8], [92.5, 26.5], [90.2, 26], [89.8, 24.6], [89.7, 23.8]],
    // Narmada
    [[81.7, 22.7], [79.8, 23.1], [77.7, 22.7], [75.5, 22.2], [73.5, 21.8], [72.5, 21.6]],
    // Godavari
    [[73.6, 19.9], [75.5, 19.3], [77.5, 18.9], [79.8, 18.8], [80.7, 17.7], [82, 16.5]],
    // Krishna
    [[73.8, 17.9], [75.8, 16.6], [77.5, 16.3], [79.2, 16.6], [81, 15.7]],
  ] as LonLat[][]
).map(smooth);

// Hindu Kush and Himalaya: x, y, size. North to south so nearer peaks overlap.
export const mountains = (
  [
    [77.6, 36.6, 1], [75.4, 36.9, 1.1], [73.2, 37, 1], [71, 37, 1.1], [68.8, 36.7, 0.9],
    [79.2, 35, 1.1], [80.8, 33.4, 1], [79.3, 33.2, 1.2], [82.4, 32, 1], [80.7, 31.6, 1.2],
    [84.2, 30.8, 1], [82.4, 30.3, 1.2], [86.2, 29.9, 1], [84.2, 29.2, 1.2], [88.2, 29.5, 1],
    [86.2, 28.5, 1.3], [90.2, 29.3, 1], [88.2, 28.2, 1.2], [92.2, 29.4, 1], [90.2, 28.1, 1.1], [92.2, 28.1, 1.1],
  ] as [number, number, number][]
)
  .sort((a, b) => b[1] - a[1])
  .map(([lon, lat, size]) => [...project([lon, lat]), size] as [number, number, number]);
