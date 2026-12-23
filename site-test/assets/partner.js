/* Counsellor view. Does nothing for visitors: it only wakes up in a browser tab where /partner/ has signed in.
 * No list is stored in this file or anywhere on the website; the server sends it after the Google sign-in. */
(function(){
var KEY='us_pt',S=null;
try{S=JSON.parse(sessionStorage.getItem(KEY)||'null')}catch(e){}
if(S&&!(S.exp>Date.now()&&S.names&&S.names.length)){S=null;try{sessionStorage.removeItem(KEY)}catch(e){}}
var on=!!(S&&S.on),set=on?new Set(S.names):null;
window.usPartner={on:on,has:function(s){return !set||set.has(s[0])}};
if(!S)return;
var top=document.querySelector('header.top'),call=top&&top.querySelector('.apply-top');if(!call)return;
var css=document.createElement('style');
css.textContent='.top .apply-top{display:none!important}.ptm{all:unset;box-sizing:border-box;cursor:pointer;display:inline-flex;align-items:center;gap:10px;margin-left:auto;flex:none;border:1.5px solid #e3d8da;border-radius:999px;padding:9px 12px 9px 18px;font:600 15px Poppins,sans-serif;color:#4a3c40;background:#fff;white-space:nowrap}'+
'.ptm i{flex:none;width:46px;height:26px;border-radius:99px;background:#8f8386;position:relative}.ptm i:after{content:"";position:absolute;left:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff;box-shadow:0 1px 4px #0004}'+
'.ptm[aria-checked=true]{border-color:#8C1238;color:#8C1238;background:#FBE6EC}.ptm[aria-checked=true] i{background:#8C1238}.ptm[aria-checked=true] i:after{left:23px}.ptm:focus-visible{outline:3px solid #8C1238;outline-offset:3px}.ptm b{font-weight:600}'+
'.pts{background:#FBE6EC;color:#8C1238;text-align:center;font:600 15px Poppins,sans-serif;padding:9px;border-top:1px solid #f3d3dc}'+
'@media(min-width:901px) and (max-width:1240px){.ptm b span{display:none}.ptm{padding:7px 9px 7px 13px;gap:7px}}'+
'@media(max-width:900px){.ptm{padding:5px 6px 5px 11px;gap:7px;font-size:13px}.ptm b span{display:none}.ptm i{width:38px;height:22px}.ptm i:after{width:16px;height:16px}.ptm[aria-checked=true] i:after{left:19px}.pts{font-size:13px;padding:7px}}'+
'@media(max-width:600px){.top>.wrap{gap:8px!important}.top .cn{margin-left:0!important;margin-right:0!important}.top .ptm{margin-left:0}}';
if(on)css.textContent+='#toast{display:none!important}'; // no call-back pop-up during a meeting
document.head.appendChild(css);
var b=document.createElement('button');b.type='button';b.className='ptm';b.setAttribute('role','switch');b.setAttribute('aria-checked',String(on));b.setAttribute('aria-label','Partner mode');
b.innerHTML='<b>Partner<span> mode</span></b><i></i>';
if(matchMedia('(max-width:900px)').matches)top.querySelector('.menu-btn').before(b);else call.before(b);
b.onclick=function(){S.on=!on;try{sessionStorage.setItem(KEY,JSON.stringify(S))}catch(e){}location.reload()};
if(on){var s=document.createElement('div');s.className='pts';s.textContent='Showing partner universities';top.appendChild(s)}
})();
