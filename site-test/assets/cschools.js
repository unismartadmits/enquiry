/* Country pages: "Business schools in X" block from the QS 2027 sheet (v5.9, 18 Dec 2026) */
(function(){var box=document.getElementById('cs-box'),D=window.QS27,PT=window.usPartner||{on:false,has:function(){return true}};if(!box||!D)return;
var c=box.dataset.country,SHORT=['MBA','Management','Finance','Business Analytics','Marketing','Supply Chain'];
function n(r){var m=/^(\d+)/.exec(r);return m?+m[1]:9999}
function best(s){var b=9999,k0=0;for(var k in s[2])if(n(s[2][k])<b){b=n(s[2][k]);k0=k}return [b,k0]}
function esc(t){return String(t).replace(/[&<>"]/g,function(x){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[x]})}
var arr=[];D.s.forEach(function(s,i){if(s[1]===c&&PT.has(s))arr.push([s,i])});
arr.sort(function(a,b){return best(a[0])[0]-best(b[0])[0]});
var href='study-route.html#country/'+encodeURIComponent(c);
if(!arr.length){box.innerHTML='<p>'+(PT.on?'No partner university here yet.':'No school from the QS 2027 business lists here yet.')+' <a href="contact.html#call" data-call>Ask a counsellor</a> about the best options for you.</p>';return}
var h='<p class="cs-sub">'+arr.length+(PT.on?' partner universities here.':' schools here are ranked by QS in 2027 for an MBA or a business master\'s.')+' Tap one to see its ranks.</p><div class="cs-list">';
arr.slice(0,6).forEach(function(x){var s=x[0],b=best(s);h+='<a class="cs-row" href="study-route.html#school/'+x[1]+'"><b>'+esc(s[0])+'</b><span>'+SHORT[b[1]]+' #'+esc(String(s[2][b[1]]).replace(/=$/,''))+'</span><em>›</em></a>'});
h+='</div><a class="btn btn-ol cs-all" href="'+href+'">See all '+arr.length+' in Your Study Route →</a><p class="src">Ranks: QS Global MBA and Business Masters Rankings 2027.</p>';
box.innerHTML=h})();
