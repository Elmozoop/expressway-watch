// The parts of three.js the opening scene uses, as window.THREE. About a third smaller than all of it. To rebuild
// tools/vendor/three.min.js (and copy it to docs/vendor/):
//   npm i three@0.160.0 esbuild
//   npx esbuild tools/vendor/three-entry.js --bundle --minify --format=iife --global-name=THREE --target=es2019 --outfile=tools/vendor/three.min.js
export {ACESFilmicToneMapping, Box3, BoxGeometry, BufferAttribute, BufferGeometry, CanvasTexture, CatmullRomCurve3, Color, ColorManagement,
  ConeGeometry, CylinderGeometry, DirectionalLight, ExtrudeGeometry, Fog, Group, HemisphereLight, IcosahedronGeometry, Matrix4, Mesh,
  MeshBasicMaterial, MeshStandardMaterial, PCFShadowMap, PerspectiveCamera, PlaneGeometry, REVISION, Raycaster, RepeatWrapping, SRGBColorSpace,
  Scene, Shape, SphereGeometry, Sprite, SpriteMaterial, TorusGeometry, Vector2, Vector3, WebGLRenderer} from "three";
