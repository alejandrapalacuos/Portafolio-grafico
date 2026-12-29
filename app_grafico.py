<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>María Alejandra Palacios Anaya · Portafolio Diseño Gráfico</title>
<meta name="description" content="Portafolio de Diseño Gráfico de María Alejandra Palacios Anaya: identidad visual, diseño editorial, ilustración, animación 2D y modelado 3D.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='%23D98BA8'/><text x='32' y='43' font-family='Georgia,serif' font-size='30' font-weight='900' font-style='italic' text-anchor='middle' fill='%231E1B1A'>M</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&family=Instrument+Serif:ital@0;1&family=Kalam:wght@400;700&family=Shrikhand&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{
  --paper: #F3EDE4;
  --paper-2: #EAE1D4;
  --ink: #1C1917;
  --ink-soft: #5A504B;
  --pink-bubble: #E595B4;
  --pink-deep: #C86D8F;
  --berry: #9D4E6B;
  --card: #FAF7F2;
  --line: rgba(28,25,23,.18);
  --tape: rgba(226, 186, 158, .72);
  --grain-opacity: .30;
  --max: 1060px;
  --shadow-paper: 0 12px 30px rgba(28,25,23,.10);
  --shadow-photo: 0 8px 22px rgba(28,25,23,.16);
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --paper: #171314;
    --paper-2: #201A1C;
    --ink: #F6EFE8;
    --ink-soft: #CBB9B2;
    --pink-bubble: #E8A2BC;
    --pink-deep: #F2B8CE;
    --berry: #9D4E6B;
    --card: #241C1F;
    --line: rgba(246,239,232,.18);
    --tape: rgba(232,162,188,.24);
    --grain-opacity: .18;
    --shadow-paper: 0 14px 34px rgba(0,0,0,.42);
    --shadow-photo: 0 10px 26px rgba(0,0,0,.48);
  }
}
:root[data-theme="dark"]{
  --paper: #171314;
  --paper-2: #201A1C;
  --ink: #F6EFE8;
  --ink-soft: #CBB9B2;
  --pink-bubble: #E8A2BC;
  --pink-deep: #F2B8CE;
  --berry: #9D4E6B;
  --card: #241C1F;
  --line: rgba(246,239,232,.18);
  --tape: rgba(232,162,188,.24);
  --grain-opacity: .18;
  --shadow-paper: 0 14px 34px rgba(0,0,0,.42);
  --shadow-photo: 0 10px 26px rgba(0,0,0,.48);
}

*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html{scroll-behavior:smooth;scroll-padding-top:96px;-webkit-text-size-adjust:100%;max-width:100%;overflow-x:hidden}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}

body{
  margin:0;
  background:var(--paper);
  color:var(--ink);
  font:400 16.5px/1.62 "DM Sans",system-ui,sans-serif;
  width:100%;
  max-width:100%;
  overflow-x:hidden;
  position:relative;
  transition:background-color .3s,color .3s;
  overscroll-behavior-y:contain;
}
body::before{
  content:"";
  position:fixed;inset:0;z-index:-2;pointer-events:none;opacity:var(--grain-opacity);
  background-image:url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.22'/%3E%3C/svg%3E");
}

h1,h2,h3,h4,h5{margin:0}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;cursor:pointer;background:none;border:0;padding:0}
img{max-width:100%;display:block}
:focus-visible{outline:3px dashed var(--pink-deep);outline-offset:4px}

.wrap{max-width:var(--max);margin:0 auto;padding:0 24px;width:100%}
.skip{position:absolute;left:-9999px;top:0;background:var(--ink);color:var(--paper);padding:10px 18px;z-index:100}
.skip:focus{left:0}

/* Barra superior */
header.topbar{
  position:fixed;top:12px;left:50%;transform:translateX(-50%);
  width:calc(100% - 24px);max-width:980px;z-index:50;
  background:color-mix(in srgb,var(--paper) 92%,transparent);
  backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
  border:1px solid var(--line);border-radius:999px;
  box-shadow:var(--shadow-paper);
  transition:background-color .3s,border-color .3s;
}
.topbar-in{
  display:flex;align-items:center;justify-content:space-between;
  gap:10px;padding:8px 12px 8px 16px;width:100%;
}
.brand{
  font-family:"Space Mono",monospace;font-size:11px;font-weight:700;
  text-transform:uppercase;letter-spacing:.05em;white-space:nowrap;flex:0 0 auto;
}
.nav-links{
  display:flex;align-items:center;gap:6px;
  overflow-x:auto;scrollbar-width:none;flex:1 1 auto;min-width:0;
  padding:2px 0;
}
.nav-links::-webkit-scrollbar{display:none}
.nav-links a{
  white-space:nowrap;flex:0 0 auto;
  padding:6px 11px;border-radius:999px;
  font-size:12px;font-weight:700;
  font-family:"Space Mono",monospace;
  text-transform:uppercase;letter-spacing:.03em;
  transition:background .2s,color .2s;
}
.nav-links a:hover{background:var(--pink-bubble);color:#1C1917}
.theme-btn{
  flex:0 0 auto;width:34px;height:34px;border-radius:50%;
  border:1px solid var(--line);background:var(--card);color:var(--ink);
  display:grid;place-items:center;font-size:15px;line-height:1;
  transition:transform .2s,background .2s;
}
.theme-btn:hover{transform:scale(1.08);background:var(--pink-bubble);color:#1C1917}

/* Portada */
.hero{position:relative;padding:104px 0 64px;border-bottom:1px solid var(--line);overflow:hidden}
.hero-meta{
  display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;
  font-family:"Space Mono",monospace;font-size:11.5px;text-transform:uppercase;
  letter-spacing:.08em;color:var(--ink-soft);margin-bottom:24px;
}
.hero-stage{position:relative;min-height:560px;display:grid;grid-template-columns:1fr 1.05fr .85fr;align-items:center}
.hero-note-left{
  position:relative;z-index:4;font-family:"Kalam",cursive;
  font-size:clamp(20px,2.3vw,27px);line-height:1.25;transform:rotate(-3deg);max-width:240px;color:var(--ink);
}
.hero-note-left small{
  display:block;margin-top:18px;font-family:"DM Sans",sans-serif;
  font-size:13.5px;font-weight:700;letter-spacing:.03em;color:var(--ink-soft);line-height:1.4;
}
.hero-bubble-wrap{position:relative;grid-column:1 / -1;text-align:center;z-index:1;pointer-events:none;margin-top:-12px}
.hero-bubble{
  font-family:"Shrikhand",cursive;
  font-size:clamp(52px,10.5vw,132px);
  color:var(--pink-bubble);
  line-height:.86;
  letter-spacing:-.01em;
  white-space:nowrap;
  user-select:none;
}
.hero-bubble .line2{display:block;margin-top:-.05em}
.hero-subnote{
  position:absolute;top:-26px;left:50%;transform:translateX(-58%) rotate(-2deg);
  font-family:"Kalam",cursive;font-size:clamp(18px,2vw,24px);color:var(--ink);white-space:nowrap;
}
.hero-right-note{
  position:absolute;top:12px;right:6%;z-index:4;font-family:"Kalam",cursive;
  font-size:clamp(17px,1.9vw,22px);line-height:1.25;transform:rotate(3deg);max-width:230px;text-align:left;color:var(--ink);
}
.hero-cutout{
  position:relative;z-index:3;width:clamp(220px,27vw,320px);aspect-ratio:4/5;
  margin:-28px auto -28px;background:#EADFD3;border:7px solid var(--card);
  box-shadow:var(--shadow-photo);transform:rotate(-1.5deg);overflow:hidden;
}
.hero-cutout-fallback{
  position:absolute;inset:0;z-index:1;display:grid;place-content:center;text-align:center;
  background:#EADFD3;color:#1C1917;font-family:"Shrikhand",cursive;font-size:44px;
}
.hero-cutout img{
  position:absolute;inset:0;z-index:2;width:100%;height:100%;object-fit:cover;object-position:center 20%;
  filter:contrast(1.03) saturate(1.03);
}
.hero-cutout .star-badge{position:absolute;right:-14px;bottom:12px;width:62px;height:62px;z-index:4}
.hero-bottom{display:flex;justify-content:space-between;align-items:end;flex-wrap:wrap;gap:16px;margin-top:14px;padding-top:16px;border-top:1px dashed var(--line)}
.hero-role{font-family:"Space Mono",monospace;font-size:12.5px;text-transform:uppercase;letter-spacing:.06em}
.hero-lead{max-width:54ch;font-size:17px;color:var(--ink-soft);margin:8px 0 0}
.hero-cta-row{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.pill-btn{
  display:inline-flex;align-items:center;gap:8px;padding:11px 21px;border-radius:999px;
  background:var(--ink);color:var(--paper);font-family:"Space Mono",monospace;font-size:12.5px;font-weight:700;
  text-transform:uppercase;transition:transform .2s,background .2s;
}
.pill-btn:hover{transform:translateY(-2px);background:var(--berry);color:#fff}
.pill-btn.alt{background:var(--pink-bubble);color:#1C1917}
.pill-btn.alt:hover{background:var(--pink-deep);color:#1C1917}

/* Secciones generales */
section{padding:74px 0;border-bottom:1px solid var(--line);position:relative}
.sec-head{display:flex;justify-content:space-between;align-items:end;flex-wrap:wrap;gap:12px;margin-bottom:24px}
.sec-kicker{font-family:"Space Mono",monospace;font-size:12px;text-transform:uppercase;letter-spacing:.1em;color:var(--ink-soft);margin-bottom:6px;display:block}
.sec-title{font-family:"Instrument Serif",Georgia,serif;font-size:clamp(36px,5vw,56px);line-height:1;font-weight:400}
.sec-title em{font-style:italic;color:var(--pink-deep)}
.sec-note{font-family:"Caveat",cursive;font-size:clamp(20px,2.2vw,26px);color:var(--ink-soft);max-width:34ch;text-align:right}
.sub{color:var(--ink-soft);max-width:68ch;margin:0 0 28px;font-size:17px;font-weight:500}

/* Sobre mí */
.tour-grid{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:start}
.tour-note{
  background:var(--card);border:1px solid var(--line);padding:28px 28px 24px;
  box-shadow:var(--shadow-paper);position:relative;transform:rotate(-.5deg);
}
.tour-note::before{
  content:"";position:absolute;top:-12px;left:38px;width:88px;height:24px;
  background:var(--tape);transform:rotate(-3deg);
}
.tour-note p{font-size:16.5px;margin:0 0 14px}
.tour-note p:last-child{margin-bottom:0}
.tour-quote{
  margin-top:18px;padding-top:14px;border-top:1px dashed var(--line);
  font-family:"Kalam",cursive;font-size:21px;line-height:1.3;color:var(--pink-deep);
}
.dotted-path{display:flex;align-items:center;gap:10px;margin:16px 0;color:var(--ink-soft);font-family:"Kalam",cursive;font-size:19px}
.dotted-path svg{flex:1;height:24px;stroke:var(--ink-soft);fill:none;stroke-width:1.6;stroke-dasharray:5 5}

.enfoque-card{
  background:var(--berry);color:#FAF4F6;
  border:1px solid rgba(255,255,255,.22);padding:26px 24px;
  box-shadow:var(--shadow-paper);transform:rotate(.6deg);
}
.enfoque-card h3{font-family:"Instrument Serif",serif;font-size:28px;margin-bottom:12px;line-height:1.1}
.enfoque-card ul{margin:0;padding-left:18px;display:grid;gap:8px;font-size:15px;line-height:1.5}
.enfoque-card li::marker{color:var(--pink-bubble)}

.exp-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:26px}
.exp-ticket{background:var(--card);border:1px solid var(--line);padding:18px 20px;box-shadow:var(--shadow-paper)}
.exp-ticket .mono{font-size:11px;color:var(--ink-soft);display:block;margin-bottom:4px;font-family:"Space Mono",monospace;text-transform:uppercase;letter-spacing:.08em}
.exp-ticket h4{font-family:"Instrument Serif",serif;font-size:23px;margin-bottom:6px}
.exp-ticket p{font-size:14.5px;margin:0;color:var(--ink-soft)}

/* Habilidades */
.skills-strip{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:20px}
.skill-tape{background:var(--card);border:1px solid var(--line);padding:22px;box-shadow:var(--shadow-paper);position:relative}
.skill-tape:nth-child(2){transform:rotate(1deg)}
.skill-tape:nth-child(3){transform:rotate(-.8deg)}
.skill-tape .label{
  display:inline-block;background:var(--ink);color:var(--paper);padding:3px 10px;
  font-family:"Space Mono",monospace;font-size:11px;font-weight:700;text-transform:uppercase;margin-bottom:10px;
}
.skill-tape h3{font-family:"Instrument Serif",serif;font-size:26px;margin-bottom:8px}
.skill-tape p{font-size:15px;margin:0;color:var(--ink-soft)}

/* Línea de tiempo */
.timeline-scrubber{
  position:sticky;top:76px;z-index:30;
  background:color-mix(in srgb,var(--card) 94%,transparent);
  backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);
  border:1px solid var(--line);border-radius:18px;
  padding:12px 16px 10px;margin-bottom:38px;
  box-shadow:var(--shadow-paper);
  transition:background-color .3s,border-color .3s;
}
.scrubber-top{
  display:flex;justify-content:space-between;align-items:center;gap:10px;
  font-family:"Space Mono",monospace;font-size:10.5px;text-transform:uppercase;
  letter-spacing:.08em;color:var(--ink-soft);margin-bottom:8px;
}
.scrubber-track{position:relative;height:4px;background:var(--line);border-radius:99px;margin-bottom:12px}
.scrubber-fill{
  height:100%;width:0%;background:var(--pink-deep);border-radius:99px;
  transition:width .35s ease;
}
.scrubber-years{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
.scrubber-years::-webkit-scrollbar{display:none}
.scrub-btn{
  flex:0 0 auto;padding:7px 14px;border-radius:999px;
  border:1px solid var(--line);background:var(--paper);color:var(--ink);
  font-family:"Space Mono",monospace;font-size:11.5px;font-weight:700;
  text-transform:uppercase;letter-spacing:.04em;
  transition:all .2s;
}
.scrub-btn:hover{background:var(--pink-bubble);color:#1C1917}
.scrub-btn.active{background:var(--pink-bubble);color:#1C1917;border-color:transparent;transform:scale(1.04)}

.timeline{position:relative;padding:8px 0 12px}
.timeline::before{
  content:"";position:absolute;top:0;bottom:0;left:50%;
  border-left:3px dashed var(--line);transform:translateX(-50%);
}

.tl-item{
  position:relative;display:grid;
  grid-template-columns:minmax(0,1fr) 96px minmax(0,1fr);
  align-items:start;margin-bottom:46px;
}
.tl-axis{
  grid-column:2;display:flex;flex-direction:column;align-items:center;
  position:relative;z-index:3;padding-top:16px;gap:8px;
}
.tl-dot{
  width:16px;height:16px;border-radius:50%;
  background:var(--paper);border:3px solid var(--pink-deep);
  box-shadow:0 0 0 5px var(--paper);
  transition:transform .25s,background .25s;
}
.tl-item.in-view .tl-dot{background:var(--pink-bubble);transform:scale(1.25)}
.tl-date{
  font-family:"Space Mono",monospace;font-size:10px;font-weight:700;
  text-transform:uppercase;letter-spacing:.06em;color:var(--ink-soft);
  background:var(--paper);padding:2px 6px;border-radius:99px;
  border:1px solid var(--line);white-space:nowrap;
}
.tl-year-stamp{
  background:var(--pink-bubble);color:#1C1917;
  border:2px solid var(--ink);border-radius:12px;
  padding:4px 8px;font-family:"Shrikhand",cursive;font-size:22px;line-height:1;
  box-shadow:3px 3px 0 var(--ink);
  transform:rotate(-4deg);white-space:nowrap;text-align:center;
}
.tl-stage{
  font-family:"Kalam",cursive;font-size:16px;line-height:1.15;text-align:center;
  color:var(--ink-soft);max-width:92px;
}

.tl-card-wrap{grid-column:1;justify-self:end;width:100%;max-width:440px}
.tl-item.tl-right .tl-card-wrap{grid-column:3;justify-self:start}

.tl-card{
  background:var(--card);border:1px solid var(--line);
  padding:14px 14px 18px;box-shadow:var(--shadow-paper);
  position:relative;cursor:pointer;
  transition:transform .25s ease,box-shadow .25s ease;
}
.tl-item.tl-left .tl-card{transform:rotate(-.6deg)}
.tl-item.tl-right .tl-card{transform:rotate(.6deg)}
.tl-card:hover{transform:translateY(-5px) rotate(0deg);box-shadow:0 18px 36px rgba(28,25,23,.18)}
.tl-card::before{
  content:"";position:absolute;top:-10px;left:50%;transform:translateX(-50%) rotate(-2deg);
  width:80px;height:20px;background:var(--tape);z-index:4;
}
.tl-media{
  position:relative;overflow:hidden;background:var(--paper-2);
  border:1px solid var(--line);aspect-ratio:16/10;
  display:grid;place-items:center;
}
.tl-media.ratio-4-3{aspect-ratio:4/3}
.tl-media.ratio-16-9{aspect-ratio:16/9}
.tl-media img{
  width:100%;height:100%;object-fit:contain;background:var(--card);
  transition:transform .4s ease;
}
.tl-card:hover .tl-media img{transform:scale(1.03)}
.tl-media-fallback{
  position:absolute;inset:0;display:grid;place-content:center;text-align:center;
  padding:14px;background:linear-gradient(135deg,var(--paper-2),var(--paper));
  color:var(--ink-soft);font-family:"Instrument Serif",serif;font-size:22px;
}
.tl-body{padding-top:14px}
.tl-meta{
  display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;
  font-family:"Space Mono",monospace;font-size:10.5px;text-transform:uppercase;
  letter-spacing:.07em;color:var(--ink-soft);margin-bottom:6px;
}
.tl-title{font-family:"Instrument Serif",serif;font-size:clamp(25px,3vw,32px);line-height:1.05;margin-bottom:8px}
.tl-desc{font-size:15px;color:var(--ink-soft);margin:0 0 14px;line-height:1.55}
.tl-actions{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.tl-tag{
  display:inline-block;background:var(--ink);color:var(--paper);
  padding:4px 10px;font-family:"Space Mono",monospace;font-size:10px;
  font-weight:700;text-transform:uppercase;letter-spacing:.04em;
}
.tl-open{
  padding:7px 15px;border-radius:999px;background:var(--pink-bubble);color:#1C1917;
  font-family:"Space Mono",monospace;font-size:11px;font-weight:700;text-transform:uppercase;
  transition:transform .2s,background .2s;
}
.tl-open:hover{transform:scale(1.04);background:var(--pink-deep)}

.tl-growth-note{
  position:relative;
