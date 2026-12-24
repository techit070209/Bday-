import html

import streamlit as st

st.set_page_config(page_title="AYUSHEEEEEE", page_icon="🎂", layout="wide")

# Edit these two lines to change the birthday person and the note
NAME = "AYUSHE"
NOTE = ("May this year bring you big laughs, good health "
        "and everything you wished for. "
        "Thank you for making me a part of your life. "
        "Enjoy your day and the year ahead. LOVE YOU❤️")

# Full-screen stage
st.markdown("""
<style>
header[data-testid="stHeader"] {background: transparent;}
iframe {position: fixed; inset: 0; width: 100vw !important;
        height: 100vh !important; border: 0; z-index: 1;}
</style>
""", unsafe_allow_html=True)

PAGE = """
<!DOCTYPE html>
<html>
<head>
<link href="https://fonts.googleapis.com/css2?family=Pacifico&family=Nunito:wght@500;800&display=swap" rel="stylesheet">
<style>
  html, body {margin:0; height:100%; overflow:hidden; font-family:Nunito, sans-serif;}
  #stage {position:relative; height:100%; background:linear-gradient(#5b3f8c, #d9648b 60%, #ffb677);}
  #dark {position:absolute; inset:0; background:#070514; opacity:0; transition:opacity 1.5s;}
  .dark #dark {opacity:.85;}
  #floor {position:absolute; bottom:0; width:100%; height:20%;
          background:repeating-linear-gradient(90deg,#8a5432 0 90px,#7a4729 90px 93px);
          box-shadow:0 -8px 24px #0005;}
  h1 {position:absolute; top:6%; width:100%; margin:0; text-align:center; color:#fff;
      font:400 clamp(28px,6vw,60px) Pacifico, cursive; text-shadow:0 3px 14px #0008;}

  /* candle */
  #candle {position:absolute; bottom:18%; left:50%; transform:translateX(-50%);
           width:56px; height:190px; border-radius:10px;
           background:repeating-linear-gradient(135deg,#fff 0 18px,#ff5d8f 18px 36px);
           box-shadow:inset -12px 0 14px #0003, 0 8px 14px #0006;}
  #wick {position:absolute; top:-14px; left:26px; width:4px; height:16px; background:#222;}
  #flame {position:absolute; top:-64px; left:12px; width:32px; height:52px;
          border-radius:50% 50% 50% 50% / 62% 62% 38% 38%;
          background:radial-gradient(circle at 50% 75%,#fff 12%,#ffe25c 38%,#ff8a1f 75%,#ff3d0000);
          box-shadow:0 0 50px 22px #ffb3475c; transform-origin:bottom;
          animation:flicker .18s infinite alternate;}
  @keyframes flicker {from{transform:scale(1) rotate(-3deg)} to{transform:scale(.92,1.08) rotate(3deg)}}
  .dark #flame {animation:none; opacity:0; transform:scale(0) translateX(40px); transition:.6s;}
  #smoke {position:absolute; top:-40px; left:22px; width:12px; height:30px; border-radius:50%;
          background:#ddd; filter:blur(6px); opacity:0;}
  .dark #smoke {animation:rise 2.5s ease-out;}
  @keyframes rise {from{opacity:.8} to{opacity:0; transform:translateY(-140px) scale(2.5)}}

  .balloon {position:absolute; width:72px; height:90px; border-radius:50%;
            box-shadow:inset -12px -12px 20px #0004, inset 10px 10px 14px #fff6;
            animation:bob 2.4s ease-in-out infinite alternate;}
  .balloon::after {content:""; position:absolute; top:90px; left:35px;
                   width:1px; height:30px; background:#fff;}
  @keyframes bob {to{transform:translateY(-14px) rotate(4deg)}}

  button {position:absolute; bottom:5%; left:50%; transform:translateX(-50%);
          padding:14px 38px; border:0; border-radius:40px; cursor:pointer;
          background:#ffd93d; color:#3a1d4f; font:800 20px Nunito, sans-serif;
          box-shadow:0 5px 0 #b8901a; z-index:3;}
  button:focus-visible {outline:3px solid #fff;}

  canvas {position:absolute; inset:0; pointer-events:none; z-index:4;}
  #note {position:absolute; top:45%; left:50%; width:min(80%,420px); padding:30px;
         box-sizing:border-box; text-align:center; background:#fffaf0; color:#3a1d4f;
         border:4px dashed #ff5d8f; border-radius:18px; box-shadow:0 0 60px #ffd93d99;
         transform:translate(-50%,-50%) scale(0) rotate(-20deg); visibility:hidden;
         transition:transform .7s cubic-bezier(.2,1.6,.4,1), visibility .7s; z-index:5;}
  #note.show {transform:translate(-50%,-50%) scale(1) rotate(0); visibility:visible;}
  #note h2 {margin:0 0 10px; font:400 30px Pacifico, cursive; color:#e0457b;}
  #note p {font-size:18px; line-height:1.5; white-space:pre-wrap;}
</style>
</head>
<body>
<div id="stage">
  <div id="floor"></div>
  <div id="dark"></div>
  <h1>HAPPY BIRTHDAY , __NAME__!</h1>
  <div id="candle"><div id="wick"></div><div id="flame"></div><div id="smoke"></div></div>
  <button id="blow">Blow me 🌬️</button>
  <canvas id="fx"></canvas>
  <div id="note">
    <h2>Happy Birthday, __NAME__! 🎉</h2>
    <p>__NOTE__</p>
    <a href="#" id="again">Light the candle again</a>
  </div>
</div>
<script>
const stage = document.getElementById("stage"), note = document.getElementById("note"),
      blow = document.getElementById("blow"), canvas = document.getElementById("fx"),
      ctx = canvas.getContext("2d"),
      colors = ["#ff4d6d","#ffd93d","#4dd599","#4cc9f0","#b388ff","#ff9f1c"];
let sparks = [], timers = [];

function makeBalloons() {
  document.querySelectorAll(".balloon").forEach(b => b.remove());
  [2,11,20,29,64,73,82,90].forEach((x, i) => {
    const b = document.createElement("div");
    b.className = "balloon";
    b.style.cssText = `left:${x}%; bottom:${17 + (i % 3) * 3}%;
      background:${colors[i % colors.length]}; animation-delay:-${i * .4}s`;
    stage.insertBefore(b, blow);
  });
}

function burst(b) {
  const r = b.getBoundingClientRect(), color = b.style.backgroundColor;
  for (let i = 0; i < 90; i++) {
    const a = Math.random() * 6.28, s = 1 + Math.random() * 7;
    sparks.push({x: r.left + r.width / 2, y: r.top + r.height / 2,
      vx: Math.cos(a) * s, vy: Math.sin(a) * s - 2, life: 80 + Math.random() * 70,
      size: 2 + Math.random() * 4, color: i % 3 ? color : "#fff6b0"});
  }
  b.remove();
}

function animate() {
  if (canvas.width !== innerWidth || canvas.height !== innerHeight) {
    canvas.width = innerWidth; canvas.height = innerHeight;
  }
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  sparks = sparks.filter(p => p.life-- > 0);
  for (const p of sparks) {
    p.x += p.vx; p.y += p.vy; p.vx *= .98; p.vy = p.vy * .98 + .1;
    ctx.globalAlpha = Math.min(1, p.life / 50) * (.3 + Math.random() * .7);  // twinkle
    ctx.fillStyle = p.color; ctx.shadowColor = p.color; ctx.shadowBlur = 12;
    const s = p.size;
    ctx.fillRect(p.x - s, p.y - s / 6, s * 2, s / 3);  // star-shaped glitter
    ctx.fillRect(p.x - s / 6, p.y - s, s / 3, s * 2);
  }
  requestAnimationFrame(animate);
}

blow.onclick = () => {
  stage.classList.add("dark");
  blow.style.display = "none";
  const balloons = [...document.querySelectorAll(".balloon")];
  balloons.forEach((b, i) => timers.push(setTimeout(() => burst(b), 700 + i * 180)));
  timers.push(setTimeout(() => note.classList.add("show"), 2500));
};

document.getElementById("again").onclick = e => {
  e.preventDefault();
  timers.forEach(clearTimeout);
  stage.classList.remove("dark");
  note.classList.remove("show");
  blow.style.display = "";
  makeBalloons();
};

makeBalloons();
animate();
</script>
</body>
</html>
"""

page = (PAGE.replace("__NAME__", html.escape(NAME))
            .replace("__NOTE__", html.escape(NOTE)))

if hasattr(st, "iframe"):          # newer Streamlit
    st.iframe(page, height=700)
else:                              # older Streamlit
    import streamlit.components.v1 as components
    components.html(page, height=700)
