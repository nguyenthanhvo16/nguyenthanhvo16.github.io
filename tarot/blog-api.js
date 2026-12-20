/* Bài viết đăng từ trang admin (/tarot/viet-bai/) được lưu ở Google Sheet qua Apps Script.
   Dán địa chỉ web app (kết thúc bằng /exec) vào BLOG_API. Để trống thì web chỉ dùng posts.js. */
window.BLOG_API = "https://script.google.com/macros/s/AKfycbykw6GABNCRNm-WMa7NPi1V-BAPmDQZTkP0KrfVozlc8SImh__tYsKPq2MfCg7L0tlVOQ/exec";

(function(){
  var esc=function(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')};
  var remote=[];
  try{remote=JSON.parse(localStorage.getItem('cnnk_remote')||'[]')}catch(e){}
  function dt(v){v=String(v);if(/^\d{4}-\d\d-\d\d$/.test(v))return v;var d=new Date(v);if(isNaN(d))return v.slice(0,10);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
  function clean(p){return {id:String(p.id),title:esc(p.title),date:dt(p.date),cat:esc(p.cat),nam:p.nam?esc(p.nam):undefined,excerpt:esc(p.excerpt),body:String(p.body||''),cover:/^data:image\/(jpeg|png|webp);base64,/.test(p.cover||'')?p.cover:''}}
  var CATIMG={'Tarot':'cat-tarot','Trải bài theo năm sinh':'cat-namsinh','Trải bài chung':'cat-chung','Tản mạn':'cat-tanman'};
  window.COVER=function(p){return p.cover||'/tarot/images/'+(CATIMG[p.cat]||'cat-tarot')+'.webp'};
  /* tất cả bài: bài từ admin (mới nhất trước) + bài trong posts.js */
  window.ALL_POSTS=function(){
    var local=window.POSTS||[],ids={};
    var r=remote.map(clean).filter(function(p){ids[p.id]=1;return true});
    return r.concat(local.filter(function(p){return !ids[p.id]})).sort(function(a,b){return a.date<b.date?1:a.date>b.date?-1:0});
  };
  /* lấy bài mới từ Google Sheet; nếu có thay đổi thì gọi window.onPostsUpdate() để vẽ lại */
  if(window.BLOG_API){
    fetch(window.BLOG_API+'?posts=1').then(function(r){return r.json()}).then(function(d){
      if(!d||!d.posts)return;
      var s=JSON.stringify(d.posts);
      if(s!==JSON.stringify(remote)){
        remote=d.posts;
        try{localStorage.setItem('cnnk_remote',s)}catch(e){}
        if(window.onPostsUpdate)window.onPostsUpdate();
      }
    }).catch(function(){});
  }
})();
