/* Google Analytics 4 — cùng thuộc tính (G-XS38REFMFH) với hai bài test, để xem được cả hành trình người đọc.
   Không đo khi chạy trên máy mình (localhost) hoặc trang admin. */
(function(){
  var ID='G-XS38REFMFH';
  window.dataLayer=window.dataLayer||[];
  function gtag(){dataLayer.push(arguments)}
  window.track=function(){};
  if(/^(localhost|127\.|\[::1\])/.test(location.hostname)||location.pathname.indexOf('/tarot/viet-bai')===0)return;
  var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.appendChild(s);
  gtag('js',new Date());gtag('config',ID);
  window.track=function(name,params){gtag('event',name,params||{})};
  /* bài viết đổi bằng #hash nên cần báo lượt xem thủ công */
  window.trackView=function(title){gtag('event','page_view',{page_location:location.href,page_title:title})};
})();
