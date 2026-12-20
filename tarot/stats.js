/* Điểm trung bình hai bài test: lấy từ Google Apps Script (chỉ số tổng hợp, không có dữ liệu cá nhân).
   Script trả JSON: { n, avg (0-10), tiers }. Trang chỉ hiển thị avg. */
window.TEST_STATS = {
  hp: "https://script.google.com/macros/s/AKfycbyEKGDPKCIz_lbk97yebdo8INKZss3KKcppowOchr7paGjzdd2xETS0J2-GYATIKsiL/exec?stats=1",
  gk: "https://script.google.com/macros/s/AKfycby2TCD0IMLFr5QQb0qVrfaJ4dVY165BzKKoxTXjhHxvQJfELU-DYW6F6Q_MuQq6S5_eRQ/exec?stats=1"
};
(function(){
  var fmt=function(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,'.')};
  var cols=['#2fbf8f','#ffb62e','#ff6b5e','#8b5cf6'];
  var names=['Khá ổn','Vài khoảng trống','Cần quan tâm','Quá tải'];
  function paint(el,d){
    var avg=+d.avg||0,lv=avg>=8?'Khá ổn':avg>=6?'Vài khoảng trống':avg>=4?'Cần quan tâm':'Đang quá tải';
    el.classList.remove('loading');
    el.innerHTML=
      '<div class="st-top"><div class="st-big"><b>'+avg.toFixed(1).replace('.',',')+'<small>/10</small></b><span>điểm trung bình của mọi người</span></div>'+
      '<div class="st-big r"><b class="st-lv">'+lv+'</b><span>mức chung</span></div></div>'+
      '<div class="st-meter" aria-label="Điểm trung bình '+avg.toFixed(1)+' trên 10"><i style="left:'+Math.max(2,Math.min(98,avg*10))+'%"></i></div>'+
      '<div class="st-leg st-scale"><em>1 · quá tải</em><em>10 · rất ổn</em></div>';
  }
  document.querySelectorAll('[data-stat]').forEach(function(el){
    var url=(window.TEST_STATS||{})[el.getAttribute('data-stat')];
    el.classList.add('loading');
    if(!url){el.remove();return}
    fetch(url).then(function(r){return r.json()}).then(function(d){
      if(!d||typeof d.n!=='number'){throw 0}
      paint(el,d);
    }).catch(function(){el.remove()});
  });
})();
