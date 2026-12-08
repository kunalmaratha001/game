import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Lamborghini Racing LIVE",
    page_icon="🏎️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] { background:#080d18 !important; }
header, footer, #MainMenu { visibility:hidden; }
.block-container {
    max-width:620px !important;
    width:100% !important;
    padding:0.15rem 0.2rem 0.25rem !important;
}
[data-testid="stVerticalBlock"] { gap:0.35rem !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center;color:#ffe000;font-weight:900;font-size:18px;padding:2px 0">
  🏎️ LAMBORGHINI RACING
</div>
""", unsafe_allow_html=True)

game_speed = 5
difficulty_factor = 1.0

# Gaming girl portrait panel.
import base64
from pathlib import Path

girl_file = Path(__file__).parent / "gaming_girl.png"
girl_b64 = base64.b64encode(girl_file.read_bytes()).decode("ascii")
girl_panel = f"""
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:#090d18; font-family:Arial,sans-serif; }}
  .stage {{
    width:100%; height:132px; overflow:hidden; position:relative;
    border:2px solid #d9c600; border-radius:13px; background:#171022;
  }}
  .portrait {{
    width:100%; height:100%; object-fit:cover; object-position:center 34%;
    animation: gentle 7s ease-in-out infinite alternate;
    filter:saturate(1.05);
  }}
  @keyframes gentle {{ from {{ transform:scale(1.00); }} to {{ transform:scale(1.045); }} }}
  .tag {{
    position:absolute; top:12px; left:12px; color:white; background:#e21d32;
    padding:7px 12px; border-radius:7px; font-weight:800; letter-spacing:1px;
  }}
  .bubble {{
    position:absolute; right:12px; bottom:14px; max-width:65%;
    color:white; background:rgba(8,10,25,.82); border:1px solid #ec54d8;
    border-radius:12px; padding:9px 12px; font-size:13px;
  }}
  .voice {{
    position:absolute; left:12px; bottom:12px; border:0; border-radius:20px;
    padding:8px 13px; color:#111; background:#ffe000; font-weight:bold; cursor:pointer;
  }}
  @media(max-width:600px) {{
    .stage {{ height:124px; }}
    .bubble {{ font-size:11px; max-width:58%; }}
  }}
</style>
</head>
<body>
  <div class="stage">
    <img class="portrait" src="data:image/png;base64,{girl_b64}" alt="Gaming girl">
    <div class="tag">● GAMING GIRL</div>
    <button class="voice" id="voiceBtn">🔊 Voice: OFF</button>
    <div class="bubble" id="bubble">“Chalo race shuru karte hain!”</div>
  </div>
<script>
const lines = [
  "Hello dosto, race mein aapka swagat hai!",
  "Arey wah, kitni smooth driving hai!",
  "Chalo dekhte hain aaj ka high score kitna jaata hai.",
  "Oho, saamne traffic hai, bach ke nikalna hoga!",
  "Yellow Lamborghini aaj kamaal lag rahi hai!",
  "Aap log chat mein batao, next car ka colour kya ho?",
  "Nice, ek aur gaadi safely cross ho gayi!",
  "Thoda relax, race abhi jaari hai!",
  "Thank you dosto, live dekhne ke liye!",
  "Chalo, agla target high score todna hai!"
];
let voiceOn = false, timer = null, bag = [], lastLine = "";
const btn = document.getElementById("voiceBtn");
const bubble = document.getElementById("bubble");
function nextLine() {{
  if (!bag.length) {{
    bag = [...lines].sort(() => Math.random() - 0.5);
    if (bag[bag.length - 1] === lastLine) bag.unshift(bag.pop());
  }}
  lastLine = bag.pop();
  return lastLine;
}}
function sayLine() {{
  const line = nextLine();
  bubble.textContent = "“" + line + "”";
  if (voiceOn && window.speechSynthesis) {{
    const utter = new SpeechSynthesisUtterance(line);
    utter.lang = "hi-IN";
    utter.rate = 0.91;
    utter.pitch = 1.28;
    const voices = window.speechSynthesis.getVoices();
    const hindiVoices = voices.filter(v => /^hi(-|_)?IN$/i.test(v.lang) || /hindi/i.test(v.name));
    const preferred = hindiVoices.find(v => /female|woman/i.test(v.name)) || hindiVoices[0];
    if (preferred) utter.voice = preferred;
    window.speechSynthesis.speak(utter);
  }}
  if (voiceOn) timer = setTimeout(sayLine, 19000 + Math.random() * 9000);
}}
btn.addEventListener("click", () => {{
  voiceOn = !voiceOn;
  btn.textContent = voiceOn ? "🔊 Voice: ON" : "🔇 Voice: OFF";
  if (voiceOn) sayLine();
  else {{
    clearTimeout(timer);
    if (window.speechSynthesis) window.speechSynthesis.cancel();
  }}
}});
</script>
</body>
</html>
"""
components.html(girl_panel, height=145, scrolling=False)

html = r"""
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* { box-sizing: border-box; }
html, body { margin:0; padding:0; background:#080d18; overflow:hidden; font-family:Arial,sans-serif; }
#game-wrap { position:relative; width:100%; max-width:480px; height: min(66vh, 680px); min-height:440px; margin:auto; border:2px solid #e5d000; border-radius:14px; overflow:hidden; background:#111; }
canvas { display:block; width:100%; height:100%; }
#hud { position:absolute; inset:14px 14px auto 14px; display:flex; justify-content:space-between; gap:8px; pointer-events:none; }
.panel { color:white; background:rgba(4,10,20,.78); border:1px solid rgba(255,230,0,.5); border-radius:10px; padding:10px 14px; min-width:130px; backdrop-filter:blur(5px); }
.big { font-size:24px; font-weight:800; color:#ffe000; }
.small { font-size:11px; color:#aab6c5; letter-spacing:1px; }
#status { position:absolute; bottom:14px; left:50%; transform:translateX(-50%); white-space:nowrap; color:#d9faff; background:rgba(0,0,0,.7); border:1px solid #00d9ff; border-radius:20px; padding:8px 16px; font-size:12px; letter-spacing:1px; }
#message { position:absolute; top:50%; left:50%; transform:translate(-50%,-50%); text-align:center; color:white; font-weight:bold; font-size:24px; text-shadow:0 2px 8px #000; pointer-events:none; display:none; }
@media(max-width:600px) { .panel { min-width:0; padding:7px 9px; } .big{font-size:17px;} .small{font-size:9px;} #status{font-size:9px;padding:6px 10px;} }
</style>
</head>
<body>
<div id="game-wrap">
  <div id="hud">
    <div class="panel"><div class="small">LAMBORGHINI</div><div class="big" id="score">000000</div><div class="small">DISTANCE / SCORE</div></div>
    <div class="panel" style="text-align:right"><div class="small">BEST SCORE</div><div class="big" id="best">000000</div><div class="small" id="crashes">CRASHES: 0</div></div>
  </div>
  <div id="status">● AUTOMATIC RACE IN PROGRESS</div>
  <div id="message">RESTARTING RACE...</div>
</div>

<script type="module">
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js";

const wrap = document.getElementById("game-wrap");
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x87b9d7);
scene.fog = new THREE.Fog(0x87b9d7, 45, 190);

const camera = new THREE.PerspectiveCamera(58, 480/500, 0.1, 350);
camera.position.set(0, 8.8, 15.5);
camera.lookAt(0, 0, -15);

const renderer = new THREE.WebGLRenderer({antialias:true, powerPreference:"high-performance"});
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.7));
renderer.setSize(480, 500);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.15;
wrap.insertBefore(renderer.domElement, wrap.firstChild);

scene.add(new THREE.HemisphereLight(0xe6f5ff, 0x35402a, 2.0));
const sun = new THREE.DirectionalLight(0xffffff, 2.5);
sun.position.set(-12, 25, 12);
sun.castShadow = true;
sun.shadow.mapSize.set(1024,1024);
scene.add(sun);

const mat = (color, roughness=0.75, metalness=0) =>
  new THREE.MeshStandardMaterial({color, roughness, metalness});

const roadMat = mat(0x292d34, 0.95);
const grassMat = mat(0x367b3b);
const lineMat = mat(0xf4f1dc);
const yellowMat = mat(0xffdf00, 0.28, 0.55);
const blackMat = mat(0x101319, 0.5);
const glassMat = new THREE.MeshStandardMaterial({color:0x142b3b, roughness:0.18, metalness:0.35});
const whiteLight = new THREE.MeshBasicMaterial({color:0xffffff});
const redLight = new THREE.MeshBasicMaterial({color:0xff1515});

function box(parent, x,y,z, sx,sy,sz, material, cast=true) {
  const mesh = new THREE.Mesh(new THREE.BoxGeometry(sx,sy,sz), material);
  mesh.position.set(x,y,z); mesh.castShadow=cast; mesh.receiveShadow=true; parent.add(mesh); return mesh;
}
function cylinder(parent,x,y,z,rt,rb,h,material,segments=8) {
  const mesh = new THREE.Mesh(new THREE.CylinderGeometry(rt,rb,h,segments),material);
  mesh.position.set(x,y,z); mesh.castShadow=true; parent.add(mesh); return mesh;
}

const ground = new THREE.Mesh(new THREE.PlaneGeometry(260,400), grassMat);
ground.rotation.x=-Math.PI/2; ground.position.set(0,-0.13,-100); ground.receiveShadow=true; scene.add(ground);

const road = new THREE.Mesh(new THREE.PlaneGeometry(13,400),roadMat);
road.rotation.x=-Math.PI/2; road.position.set(0,-0.05,-100); road.receiveShadow=true; scene.add(road);

// Road edges and dashed lane markers are repeated segments that scroll toward the camera.
const laneMarkers=[];
for(let lane=-1; lane<=1; lane+=2) {
  for(let i=0;i<18;i++) {
    const m=new THREE.Mesh(new THREE.BoxGeometry(0.13,0.025,3.0),lineMat);
    m.position.set(lane*2.16,0.0,-i*10-5); scene.add(m); laneMarkers.push(m);
  }
}
for(const x of [-6.45,6.45]) {
  const edge=new THREE.Mesh(new THREE.BoxGeometry(0.18,0.04,400),mat(0xffd84a));
  edge.position.set(x,0.02,-100); scene.add(edge);
}

function makeTree(x,z) {
  const g=new THREE.Group();
  cylinder(g,0,0.9,0,0.18,0.25,1.8,mat(0x684329));
  const leaves=new THREE.Mesh(new THREE.ConeGeometry(1.0,2.8,7),mat(0x155c32));
  leaves.position.y=2.8; leaves.castShadow=true; g.add(leaves);
  g.position.set(x,0,z); scene.add(g); return g;
}
const scenery=[];
for(let i=0;i<24;i++) {
  scenery.push(makeTree(-10-Math.random()*5,-i*15-10));
  scenery.push(makeTree(10+Math.random()*5,-i*15-10));
}

// Car model assembled from simple 3D shapes.
function makeCar(color, isPlayer=false) {
  const g=new THREE.Group();
  const bodyMat=mat(color,0.24,0.62);
  // Low wedge body
  box(g,0,0.53,0,1.75,0.48,3.45,bodyMat);
  const hood=box(g,0,0.79,-1.02,1.62,0.18,1.15,bodyMat);
  hood.rotation.x=-0.07;
  const cabin= new THREE.Mesh(new THREE.BoxGeometry(1.28,0.58,1.48),glassMat);
  cabin.position.set(0,1.02,0.12); cabin.castShadow=true; g.add(cabin);
  box(g,0,1.34,0.12,1.35,0.08,1.48,bodyMat);
  // Front splitter / rear wing
  box(g,0,0.34,-1.77,1.9,0.12,0.28,blackMat);
  box(g,0,0.84,1.55,1.8,0.12,0.22,blackMat);
  // Wheels
  for(const x of [-0.94,0.94]) for(const z of [-1.05,1.08]) {
    const wheel=new THREE.Mesh(new THREE.CylinderGeometry(0.39,0.39,0.22,16),blackMat);
    wheel.rotation.z=Math.PI/2; wheel.position.set(x,0.39,z); wheel.castShadow=true; g.add(wheel);
    const hub=new THREE.Mesh(new THREE.CylinderGeometry(0.17,0.17,0.235,12),mat(0xb9c2ca,0.25,0.8));
    hub.rotation.z=Math.PI/2; hub.position.set(x*1.01,0.39,z); g.add(hub);
  }
  // Headlights face forward (-Z)
  box(g,-0.59,0.66,-1.76,0.42,0.12,0.06,whiteLight,false);
  box(g,0.59,0.66,-1.76,0.42,0.12,0.06,whiteLight,false);
  box(g,-0.59,0.55,1.76,0.38,0.11,0.05,redLight,false);
  box(g,0.59,0.55,1.76,0.38,0.11,0.05,redLight,false);
  if(isPlayer) {
    const glow=new THREE.PointLight(0xffe000,1.2,7);
    glow.position.set(0,1.3,-2.0); g.add(glow);
  }
  g.userData.isPlayer=isPlayer;
  scene.add(g);
  return g;
}

const player=makeCar(0xffd900,true);
player.position.set(0,0.02,5.0);

const trafficColors=[0xe53935,0x1976d2,0xf5f5f5,0x42a047,0x9c27b0,0xff8f00];
const traffic=[];
const laneX=[-4.25,0,4.25];
let targetLane=1;
let score=0, best=0, crashes=0, frame=0, gameOverTimer=0;
let currentSpeed=RACE_SPEED;
let paused=false;

function spawnTraffic() {
  const lane=Math.floor(Math.random()*3);
  const car=makeCar(trafficColors[Math.floor(Math.random()*trafficColors.length)]);
  car.scale.setScalar(0.88);
  car.position.set(laneX[lane],0.02,-115);
  car.userData.lane=lane;
  car.userData.passed=false;
  traffic.push(car);
}
function safeLane(lane) {
  for(const c of traffic) {
    const dz=c.position.z-player.position.z;
    if(c.userData.lane===lane && dz<0 && dz>-25) return false;
  }
  return true;
}
function aiChooseLane() {
  let chosen=targetLane, bestCost=Infinity;
  for(let lane=0;lane<3;lane++) {
    let cost=Math.abs(lane-targetLane)*0.55;
    for(const c of traffic) {
      if(c.userData.lane!==lane) continue;
      const gap=player.position.z-c.position.z;
      if(gap>0 && gap<34) cost += 180/(Math.max(1,gap));
    }
    if(lane===targetLane) cost-=0.35;
    if(cost<bestCost) {bestCost=cost;chosen=lane;}
  }
  if(!safeLane(chosen)) {
    for(let lane=0;lane<3;lane++) if(safeLane(lane)) {chosen=lane;break;}
  }
  targetLane=chosen;
}
function resetRace() {
  crashes++;
  score=0;
  for(const c of traffic) scene.remove(c);
  traffic.length=0;
  targetLane=1;
  player.position.x=0;
  gameOverTimer=85;
  document.getElementById("message").style.display="block";
}
function animate() {
  requestAnimationFrame(animate);
  if(paused) return;
  frame++;

  const move=currentSpeed*0.105*DIFFICULTY;
  // Move road dashes and scenery toward the player.
  for(const m of laneMarkers) {
    m.position.z+=move*2.1;
    if(m.position.z>12) m.position.z-=180;
  }
  for(const t of scenery) {
    t.position.z+=move*2.1;
    if(t.position.z>18) t.position.z-=360;
  }

  if(frame%Math.max(34,Math.floor(90/DIFFICULTY))===0) spawnTraffic();
  if(frame%22===0) aiChooseLane();

  player.position.x += (laneX[targetLane]-player.position.x)*0.075;
  player.rotation.z=(laneX[targetLane]-player.position.x)*-0.025;
  camera.position.x += (player.position.x*0.22-camera.position.x)*0.025;
  camera.lookAt(player.position.x*0.12,0,-17);

  let crashed=false;
  for(let i=traffic.length-1;i>=0;i--) {
    const c=traffic[i];
    c.position.z += move*(1.0 + DIFFICULTY*0.06);
    if(!c.userData.passed && c.position.z>player.position.z+3) {
      c.userData.passed=true; score+=100;
    }
    const dx=Math.abs(c.position.x-player.position.x);
    const dz=Math.abs(c.position.z-player.position.z);
    if(dx<1.55 && dz<2.5 && gameOverTimer===0) {
      resetRace(); crashed=true; break;
    }
    if(c.position.z>22) {
      scene.remove(c); traffic.splice(i,1);
    }
  }

  if(gameOverTimer>0) {
    gameOverTimer--;
    if(gameOverTimer===0) document.getElementById("message").style.display="none";
  } else {
    score += currentSpeed*0.035;
  }

  best=Math.max(best,Math.floor(score));
  document.getElementById("score").textContent=String(Math.floor(score)).padStart(6,"0");
  document.getElementById("best").textContent=String(best).padStart(6,"0");
  document.getElementById("crashes").textContent="CRASHES: "+crashes;

  renderer.render(scene,camera);
}

function resize() {
  const width=wrap.clientWidth;
  const height=wrap.clientHeight;
  renderer.setSize(width,height,false);
  camera.aspect=width/height;
  camera.updateProjectionMatrix();
}
window.addEventListener("resize",resize);
resize();
animate();
</script>
</body>
</html>
"""

html = html.replace("RACE_SPEED", str(game_speed))
html = html.replace("DIFFICULTY", str(difficulty_factor))

components.html(html, height=560, scrolling=False)

st.markdown("""
<div style="text-align:center;color:#aab6c5;font-size:13px;padding:8px">
  Portrait mobile layout • Automatic Lamborghini race
</div>
""", unsafe_allow_html=True)

with st.expander("Mobile se YouTube LIVE kaise karein"):
    st.markdown("""
    1. Is game ko ek public website URL par host karna hoga; phone par sirf link kholne se local Python app nahi chalega.
    2. Android par game ka link Chrome mein kholo, phone ko portrait rakho aur browser menu se **Add to Home screen** kar lo.
    3. YouTube app mein **Create (+) → Live → Screencast** chuno, phir Go Live karo. Ya PRISM Live Studio mein Screen mode use karo.
    4. Stream shuru karne se pehle notifications/OTP band kar do aur Do Not Disturb on kar lo.

    YouTube mobile live ke liye aam taur par 50 subscribers, verified channel aur pichhle 90 din mein live restriction na hona zaroori hai. Pehli baar live enable hone mein 24 ghante lag sakte hain.

    **Note:** Girl ka portrait still image hai; sirf halka zoom effect hai. Voice browser ki Hindi speech voice par depend karti hai, isliye har phone par same natural female voice nahi milegi.
    """)
