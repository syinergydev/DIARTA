(function(){
var d=document,h=d.documentElement,rm=matchMedia("(prefers-reduced-motion: reduce)").matches,g=window.gsap;
/* Progressive enhancement: content stays visible until animation dependencies are confirmed. */
if(!g||!window.ScrollTrigger||rm){h.classList.remove("js")}else{h.classList.add("js");g.registerPlugin(ScrollTrigger)}
var $=function(s,c){return(c||d).querySelector(s)},$$=function(s,c){return[].slice.call((c||d).querySelectorAll(s))};
/* header */
var hd=$(".hd"),bu=$(".burger");
function sc(){hd.classList.toggle("is-s",scrollY>8)}sc();addEventListener("scroll",sc,{passive:true});
function tog(o,returnFocus){
 h.classList.toggle("nav-open",o);bu.setAttribute("aria-expanded",String(o));bu.setAttribute("aria-label",o?"Tutup menu":"Buka menu");
 if(o){var first=$(".nav a");if(first)first.focus()}else if(returnFocus){bu.focus()}
}
bu.addEventListener("click",function(){tog(!h.classList.contains("nav-open"))});
$$(".nav a").forEach(function(a){a.addEventListener("click",function(){tog(false)})});
d.addEventListener("pointerdown",function(e){if(h.classList.contains("nav-open")&&!e.target.closest(".hd"))tog(false)});
d.addEventListener("keydown",function(e){if(e.key==="Escape"&&h.classList.contains("nav-open"))tog(false,true)});
/* hero carousel */
var car=$(".car");
if(car){
 var sl=$$(".slide",car),dots=$$(".dot",car),i=0,t=null,paused=false;
 function go(n){i=(n+sl.length)%sl.length;var pr=$(".car-prog",car);if(pr){pr.classList.remove("go");void pr.offsetWidth;pr.classList.add("go")};sl.forEach(function(s,k){var on=k===i;s.classList.toggle("is-on",on);s.setAttribute("aria-hidden",!on)});
  dots.forEach(function(x,k){x.classList.toggle("is-on",k===i);x.setAttribute("aria-current",k===i)})}
 function run(){stop();if(rm)return;var pr=$(".car-prog",car);if(pr){pr.classList.remove("go");void pr.offsetWidth;pr.classList.add("go")}t=setInterval(function(){if(!paused&&!d.hidden)go(i+1)},4500)}
 function stop(){clearInterval(t)}
 $(".prev",car).onclick=function(){go(i-1);run()};$(".next",car).onclick=function(){go(i+1);run()};
 dots.forEach(function(x,k){x.onclick=function(){go(k);run()}});
 car.addEventListener("mouseenter",function(){paused=true});car.addEventListener("mouseleave",function(){paused=false});
 car.addEventListener("focusin",function(){paused=true});car.addEventListener("focusout",function(){paused=false});
 car.addEventListener("keydown",function(e){if(e.key==="ArrowLeft"){go(i-1);run()}if(e.key==="ArrowRight"){go(i+1);run()}});
 run();
}
/* motion */
if(h.classList.contains("js")){
 g.set(".js [data-r]",{y:24});
 g.to("[data-r]",{opacity:1,y:0,duration:.9,ease:"power3.out",stagger:.1,delay:.1});
 var sec=$(".car .slides");if(sec)g.from(sec,{clipPath:"inset(0 0 100% 0)",duration:1.2,ease:"power3.inOut",delay:.25,clearProps:"clipPath"});
 g.set("[data-reveal]",{y:24});
 ScrollTrigger.batch("[data-reveal]",{start:"top 90%",once:true,onEnter:function(b){g.to(b,{opacity:1,y:0,duration:.8,ease:"power3.out",stagger:.08,overwrite:true})}});
 /* link transition */
 $$('a[href]').forEach(function(a){var u=a.getAttribute("href");
  if(!u||u[0]==="#"||/^(https?:|mailto:|tel:)/.test(u)||a.target)return;
  a.addEventListener("click",function(e){if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();
   g.to("main",{opacity:0,duration:.22,onComplete:function(){location.href=a.href}})})});
 addEventListener("pageshow",function(e){if(e.persisted)g.set("main",{opacity:1})});
 /* magnetic cta */
 if(matchMedia("(hover:hover) and (pointer:fine)").matches)$$("[data-mag]").forEach(function(b){
  b.addEventListener("mousemove",function(e){var r=b.getBoundingClientRect();g.to(b,{x:(e.clientX-r.left-r.width/2)*.18,y:(e.clientY-r.top-r.height/2)*.28,duration:.3})});
  b.addEventListener("mouseleave",function(){g.to(b,{x:0,y:0,duration:.5,ease:"elastic.out(1,.6)"})})});
}
/* portfolio filter */
var fl=$$(".filt button");
fl.forEach(function(b){b.addEventListener("click",function(){
 fl.forEach(function(x){x.classList.toggle("is-on",x===b)});
 $$("#grid .pf").forEach(function(p){p.hidden=!(b.dataset.f==="*"||p.dataset.cat===b.dataset.f);p.style.opacity=1;p.style.transform="none"});
 if(window.ScrollTrigger)ScrollTrigger.refresh()})});
/* contact form -> WhatsApp */
var f=$("#cform");
if(f)f.addEventListener("submit",function(e){e.preventDefault();
 var er=$(".err",f),n=f.nama,m=f.pesan,bad=[];
 [n,m].forEach(function(x){var b=!x.value.trim();x.classList.toggle("bad",b);x.setAttribute("aria-invalid",String(b));if(b)bad.push(x)});
 if(bad.length){er.hidden=false;er.textContent="Mohon isi nama dan kebutuhan Anda.";bad[0].focus();return}
 er.hidden=true;
 var t="Halo DIARTA, saya "+n.value.trim()+"."+(f.layanan.value?"\nLayanan: "+f.layanan.value:"")+(f.lokasi.value.trim()?"\nLokasi proyek: "+f.lokasi.value.trim():"")+"\nKebutuhan: "+m.value.trim();
 window.open("https://wa.me/"+f.dataset.wa+"?text="+encodeURIComponent(t),"_blank","noopener")});
})();
