/* Windows does not draw country flag emoji (shows letters like "GB"). On such browsers only,
   load a small flag font so the flags show. Flag art: Twemoji (CC-BY 4.0, twitter.github.io/twemoji);
   method from country-flag-emoji-polyfill (MIT, TalkJS). 22 Dec 2026. */
(function(){try{
var F='"Twemoji Mozilla","Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif';
var c=document.createElement('canvas');c.width=c.height=1;var x=c.getContext('2d',{willReadFrequently:true});
x.textBaseline='top';x.font='100px '+F;x.scale(.01,.01);
function px(t,col){x.clearRect(0,0,100,100);x.fillStyle=col;x.fillText(t,0,0);return x.getImageData(0,0,1,1).data.join(',')}
function color(t){var a=px(t,'#fff'),b=px(t,'#000');return a===b&&b.indexOf('0,0,0,')!==0}
if(!color('\uD83D\uDE0A')||color('\uD83C\uDDE8\uD83C\uDDED'))return;
var src=(document.currentScript&&document.currentScript.src||'').replace(/flags\.js.*$/,'flags.woff2');
var s=document.createElement('style');
s.textContent='@font-face{font-family:"Twemoji Country Flags";unicode-range:U+1F1E6-1F1FF;src:url('+src+') format("woff2");font-display:swap}'+
 'body,body *{font-family:"Twemoji Country Flags",Poppins,system-ui,-apple-system,"Segoe UI",sans-serif!important}';
document.head.appendChild(s);
}catch(e){}})();
