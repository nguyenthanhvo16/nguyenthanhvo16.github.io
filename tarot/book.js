/* Nút "Đặt lịch" nổi ở mọi trang + hộp thoại đặt lịch.
   Gửi về Google Sheet và email báo cho Nguyên. Link Facebook sửa ở FB bên dưới. */
(function(){
  var FB='https://www.facebook.com/tarotdaocungnguyen/';
  if(location.pathname.indexOf('/tarot/viet-bai')===0||location.pathname.indexOf('/tarot/dat-lich')===0)return;
  var css=document.createElement('style');
  css.textContent=
  '.bk-fab{position:fixed;right:16px;bottom:72px;z-index:60;background:var(--mint);color:#1f1b2e;border:2px solid var(--line);border-radius:99px;padding:12px 20px;font:800 15px var(--sans);box-shadow:var(--pop);cursor:pointer;transition:transform .15s}'+
  '.bk-fab:hover{transform:translate(-2px,-2px) rotate(-1deg)}'+
  '@media(max-width:640px){.bk-fab{bottom:138px;right:12px;padding:10px 16px;font-size:14px}}'+
  '.bk-ov{position:fixed;inset:0;z-index:100;background:rgba(31,27,46,.55);display:none;align-items:center;justify-content:center;padding:16px;overflow:auto}'+
  '.bk-ov.on{display:flex}'+
  '.bk-box{position:relative;width:100%;max-width:480px;max-height:92vh;overflow:auto;background:var(--surface);color:var(--ink);border:2px solid var(--line);border-radius:22px;box-shadow:var(--pop);padding:24px 22px}'+
  '.bk-x{position:absolute;right:12px;top:10px;width:36px;height:36px;border:2px solid var(--line);border-radius:99px;background:var(--surface);color:var(--ink);font:800 18px var(--sans);cursor:pointer;line-height:1}'+
  '.bk-box h2{font:800 26px/1.15 var(--sans);margin:0 40px 6px 0;letter-spacing:-.02em}'+
  '.bk-box p.s{margin:0 0 6px;color:var(--ink-soft);font-size:15px}'+
  '.bk-box label{display:block;font:700 13.5px var(--sans);margin:13px 0 5px}'+
  '.bk-box textarea{min-height:84px}'+
  '.bk-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}'+
  '.bk-box .btn{margin:18px 0 0;width:100%;text-align:center}'+
  '.bk-fb{display:block;text-align:center;margin-top:14px;font-weight:700;font-size:14px}'+
  '.bk-err{margin-top:12px;background:var(--accent-soft);border:2px dashed var(--line);border-radius:12px;padding:10px 14px;font-size:14px}';
  document.head.appendChild(css);

  var ov=document.createElement('div');ov.className='bk-ov';
  ov.innerHTML='<div class="bk-box" role="dialog" aria-modal="true" aria-label="Đặt lịch xem bài"><button class="bk-x" aria-label="Đóng">×</button><div id="bk-body"></div></div>';
  var fab=document.createElement('button');fab.className='bk-fab';fab.type='button';fab.textContent='Đặt lịch xem bài';
  document.addEventListener('DOMContentLoaded',function(){document.body.appendChild(fab);document.body.appendChild(ov)});
  if(document.body){document.body.appendChild(fab);document.body.appendChild(ov)}

  var $=function(i){return document.getElementById(i)};
  function form(){
    $('bk-body').innerHTML='<h2>Đặt lịch xem bài</h2><p class="s">Để lại vài dòng, mình nhắn lại để chốt thời gian và địa điểm.</p>'+
    '<form id="bk-f"><label for="bk-n">Tên bạn muốn mình gọi</label><input id="bk-n" required maxlength="100" placeholder="VD: Lan">'+
    '<label for="bk-c">Cách liên hệ (Zalo, số điện thoại hoặc email)</label><input id="bk-c" required maxlength="150" placeholder="Mình sẽ nhắn bạn qua đây">'+
    '<label for="bk-t">Hình thức</label><select id="bk-t"><option>Online</option><option>Offline (gặp trực tiếp)</option><option>Nào cũng được</option></select>'+
    '<label for="bk-w">Thời gian bạn tiện (không bắt buộc)</label><input id="bk-w" maxlength="150" placeholder="VD: tối thứ 6, cuối tuần">'+
    '<label for="bk-m">Muốn kể thêm gì không (không bắt buộc)</label><textarea id="bk-m" maxlength="1000" placeholder="Vài dòng về điều bạn đang băn khoăn"></textarea>'+
    '<div class="bk-hp" aria-hidden="true"><label>Đừng điền<input id="bk-h" tabindex="-1" autocomplete="off"></label></div>'+
    '<button class="btn mint" id="bk-s">Gửi đặt lịch</button><div id="bk-o"></div></form>'+
    '<a class="bk-fb" href="'+FB+'" target="_blank" rel="noopener">Hoặc nhắn thẳng qua page Facebook →</a>';
    $('bk-f').onsubmit=send;
  }
  function api(cb){
    if(window.BLOG_API)return cb();
    var s=document.createElement('script');s.src='/tarot/blog-api.js';s.onload=cb;s.onerror=function(){cb()};document.head.appendChild(s);
  }
  function send(e){
    e.preventDefault();
    var b=$('bk-s');b.disabled=true;b.textContent='Đang gửi...';
    var data={action:'book',name:$('bk-n').value,contact:$('bk-c').value,hinh_thuc:$('bk-t').value,when:$('bk-w').value,note:$('bk-m').value,website:$('bk-h').value};
    api(function(){
      fetch(window.BLOG_API,{method:'POST',headers:{'Content-Type':'text/plain'},body:JSON.stringify(data)})
      .then(function(r){return r.json()}).then(function(r){
        if(!r.ok)throw new Error(r.error||'');
        window.track&&window.track('dat_lich_gui',{hinh_thuc:data.hinh_thuc});
        $('bk-body').innerHTML='<h2>Mình nhận được rồi.</h2><p class="s">Cảm ơn '+data.name.replace(/[<>&"]/g,'')+'. Mình sẽ nhắn lại bạn qua cách liên hệ bạn để lại, thường trong vòng một hai ngày.</p><button class="btn" id="bk-d" type="button">Đóng</button>';
        $('bk-d').onclick=close;
      }).catch(function(err){
        b.disabled=false;b.textContent='Gửi đặt lịch';
        $('bk-o').innerHTML='<div class="bk-err">'+(err.message==='busy'?'Hôm nay mình nhận khá nhiều lượt, bạn thử lại sau nhé, hoặc nhắn qua page Facebook bên dưới.':'Chưa gửi được. Bạn thử lại sau một chút, hoặc nhắn qua page Facebook bên dưới.')+'</div>';
      });
    });
  }
  var last=null;
  function open(pos){
    last=document.activeElement;form();ov.classList.add('on');document.body.style.overflow='hidden';
    window.track&&window.track('dat_lich',{vi_tri:pos});
    setTimeout(function(){var n=$('bk-n');n&&n.focus()},50);
  }
  function close(){ov.classList.remove('on');document.body.style.overflow='';last&&last.focus&&last.focus()}
  fab.onclick=function(){open('nut-noi')};
  ov.addEventListener('click',function(e){if(e.target===ov||e.target.className==='bk-x')close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&ov.classList.contains('on'))close()});
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href="/tarot/dat-lich/"]');
    if(a&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey){e.preventDefault();open(a.getAttribute('data-pos')||'nut')}
  });
})();
