/* Gắn khung "bao nhiêu người đã làm" vào trang giới thiệu của hai bài test. Dùng màu của trang chứa nó. */
(function(){
  var btn=document.getElementById('btn-start'); if(!btn) return;
  var key=location.pathname.indexOf('hanh-phuc')>-1?'hp':'gk';
  var css=document.createElement('style');
  css.textContent=
   '.stat.embed{margin:0 0 18px;background:var(--surface,#fff);color:var(--ink,#1f1b2e);border:1px solid var(--line-strong,rgba(0,0,0,.2));border-radius:18px;padding:14px 18px;text-align:left}'+
   '.stat.embed.loading{min-height:120px;opacity:.6}'+
   '.stat .st-top{display:flex;justify-content:space-between;gap:12px;align-items:flex-end}'+
   '.stat .st-big b{display:block;font:800 34px/1 system-ui,sans-serif;letter-spacing:-.03em}'+
   '.stat .st-big b small{font-size:.45em;font-weight:700;opacity:.55;margin-left:2px}'+
   '.stat .st-big span{display:block;font:600 12px system-ui,sans-serif;opacity:.65;margin-top:3px}'+
   '.stat .st-big.r{text-align:right}'+
   '.stat .st-meter{position:relative;height:10px;border-radius:99px;margin:14px 0 10px;background:linear-gradient(90deg,#8b5cf6 0 40%,#ff6b5e 40% 60%,#ffb62e 60% 80%,#2fbf8f 80%)}'+
   '.stat .st-meter i{position:absolute;top:50%;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:#fff;border:3px solid var(--ink,#1f1b2e)}'+
   '.stat .st-dist{display:flex;gap:3px;height:8px}.stat .st-dist span{border-radius:6px;min-width:6px}'+
   '.stat .st-leg{display:flex;flex-wrap:wrap;gap:4px 12px;margin-top:8px;font:600 11.5px system-ui,sans-serif}'+
   '.stat .st-leg em{font-style:normal;display:inline-flex;align-items:center;gap:5px;opacity:.8}'+
   '.stat .st-big b.st-lv{font-size:19px;letter-spacing:-.01em}.stat .st-scale{justify-content:space-between;opacity:.7}'+
   '.stat .st-leg u{width:9px;height:9px;border-radius:50%;display:inline-block}';
  document.head.appendChild(css);
  var box=document.createElement('div'); box.className='stat embed'; box.setAttribute('data-stat',key);
  var anchor=btn.parentNode.id||btn.parentNode.tagName!=='DIV'||btn.parentNode.className.indexOf('hero')>-1?btn:btn.parentNode;
  anchor.parentNode.insertBefore(box,anchor);
  var s=document.createElement('script'); s.src='/tarot/stats.js'; document.body.appendChild(s);
})();
