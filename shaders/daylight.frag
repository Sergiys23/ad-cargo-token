precision mediump float;
uniform float uTime;
varying vec2 vUv;
void main() {
  float daylight = 0.5 + 0.5 * sin(uTime * 0.00008 - 1.5707963);
  vec3 night = vec3(0.055, 0.10, 0.17);
  vec3 day = vec3(0.60, 0.78, 0.90);
  gl_FragColor = vec4(mix(night, day, smoothstep(0.08, 0.92, daylight)), 1.0);
}