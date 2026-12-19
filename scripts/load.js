// k6 run -e BASE_URL=http://HOST -e RATE=20 -e DURATION=5m scripts/load.js
import http from 'k6/http';
import { check } from 'k6';
export const options = { scenarios: { steady: { executor: 'constant-arrival-rate', rate: Number(__ENV.RATE || 20),
  timeUnit: '1s', duration: __ENV.DURATION || '5m', preAllocatedVUs: 20, maxVUs: 100 } } };
const terms = ['lamp', 'chair', 'vase', 'pan', 'bench'];
export default function () {
  const r = http.get(`${__ENV.BASE_URL}/products?q=${terms[Math.floor(Math.random() * 5)]}&size=10`);
  check(r, { 'status 200': (x) => x.status === 200 });
}
