/* Sự kiện chiêm tinh để nhắc nhở. Nguyên sửa/thêm ở đây.
   type: "range" (từ start đến end) hoặc "day" (một ngày). Ngày dạng YYYY-MM-DD.
   Ngày lấy từ các lịch chiêm tinh công khai (giờ Mỹ/UTC), có thể lệch 1 ngày theo múi giờ VN. */
window.ASTRO = [
  { type:"range", start:"2026-10-24", end:"2026-11-13", title:"Thuỷ nghịch hành",
    note:"Giao tiếp dễ hiểu lầm, đồ điện tử dễ trục trặc. Đọc kỹ trước khi gửi, chậm lại một nhịp." },
  { type:"range", start:"2027-01-25", end:"2027-02-08", title:"Tiền Thuỷ nghịch (shadow)",
    note:"Thuỷ sắp nghịch hành. Chốt sớm những việc quan trọng, sao lưu dữ liệu, đừng ký vội." },
  { type:"range", start:"2027-02-09", end:"2027-03-03", title:"Thuỷ nghịch hành",
    note:"Hợp để xem lại, sửa lại, liên lạc lại với người cũ. Hạn chế khởi động việc lớn hoặc ký hợp đồng mới. Kiểm tra lại lịch hẹn, tin nhắn, email." },
  { type:"range", start:"2027-06-10", end:"2027-07-04", title:"Thuỷ nghịch hành",
    note:"Nhịp chậm lại. Nói điều mình thật sự nghĩ nhưng nói nhẹ nhàng, và xác nhận lại mọi thoả thuận." },
  { type:"range", start:"2027-10-07", end:"2027-10-28", title:"Thuỷ nghịch hành",
    note:"Dành thời gian ôn lại những gì đã bắt đầu từ đầu năm." },
  { type:"day", start:"2026-12-10", title:"Trăng non ở Nhân Mã",
    note:"Hợp để đặt ý định mới về học hỏi, đi xa, mở rộng góc nhìn.",
    more:"Trăng non là lúc mặt trăng 'tắt', thường được xem như điểm bắt đầu một vòng mới. Ở Nhân Mã, chủ đề là niềm tin, sự tự do và những điều mình muốn tìm hiểu. Viết ra một điều muốn thử trong 6 tháng tới là cách giản dị để dùng dịp này." },
  { type:"range", start:"2026-12-13", end:"2027-04-12", title:"Mộc tinh nghịch hành (ở Sư Tử)",
    note:"Sao của may mắn và mở rộng quay đầu nhìn vào trong. Phát triển chậm mà chắc.",
    more:"Mộc tinh nghịch hành khoảng bốn tháng mỗi năm. Đây không phải điềm xấu: nhiều người dùng thời gian này để xem lại niềm tin, kế hoạch lớn và những cơ hội đang cầm trên tay. Ở Sư Tử, câu hỏi hay gặp là mình có đang sống đúng với điều mình tự hào không." },
  { type:"day", start:"2026-12-21", title:"Đông chí, Mặt Trời vào Ma Kết",
    note:"Ngày đêm dài nhất ở bán cầu bắc, mùa Ma Kết bắt đầu: kỷ luật, mục tiêu, cấu trúc.",
    more:"Đông chí đánh dấu điểm xoay của năm theo chu kỳ Mặt Trời. Mùa Ma Kết kéo dài đến khoảng 19/1, hợp cho việc nhìn lại một năm đã qua và dựng kế hoạch cho năm mới theo cách thực tế." },
  { type:"day", start:"2026-12-24", title:"Trăng tròn ở Cự Giải",
    note:"Cảm xúc về gia đình, nhà cửa, những người thân dễ trào lên. Nhẹ tay với mình và người khác.",
    more:"Trăng tròn là lúc mọi thứ lộ rõ. Ở Cự Giải (cung của trăng), cảm xúc và nhu cầu được quan tâm nổi lên rõ hơn. Trùng dịp cuối năm nên dễ có cảm giác nhớ nhà hoặc nhớ người." },
  { type:"day", start:"2027-02-06", title:"Nhật thực hình khuyên",
    note:"Mốc đổi hướng lớn về các mối quan hệ và nhóm bạn. Không cần làm gì lớn, chỉ cần để ý.",
    more:"Nhật thực xảy ra khi trăng non trùng đường đi của Mặt Trời, thường được xem như một lần 'đặt lại'. Hiệu ứng được cho là kéo dài vài tuần đến vài tháng. Nhiều người chọn không quyết định lớn ngay trong ngày mà đợi lắng xuống." },
  { type:"range", start:"2027-01-10", end:"2027-04-01", title:"Hoả tinh nghịch hành",
    note:"Dễ cáu, dễ mệt. Việc dở dang cần được xem lại thay vì ép làm mới.",
    more:"Hoả tinh nghịch hành khoảng hai năm một lần, kéo dài vài tháng. Chủ đề là năng lượng, cách mình đòi hỏi điều mình muốn và cách mình xử lý tức giận. Ngủ đủ, tập nhẹ và tránh cãi vã nóng sẽ giúp nhiều." },
  { type:"day", start:"2027-08-02", title:"Nhật thực toàn phần",
    note:"Nhật thực lớn trong năm, nằm ở Sư Tử.",
    more:"Nhật thực toàn phần 2/8/2027 đi qua Bắc Phi và Trung Đông. Về mặt chiêm tinh, nó thường gắn với chủ đề tự thể hiện, sáng tạo và điều mình muốn được thấy là chính mình." }
];

/* Vẽ danh sách sự kiện vào phần tử el. days = số ngày tới cần hiện (mặc định 45). */
window.renderAstro=function(el,days,key){
  days=days||45;
  var d=new Date(),k=key||d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
  var t=new Date(k+'T00:00:00'),f=function(s){return s.split('-').reverse().join('/')};
  var items=(window.ASTRO||[]).map(function(e){
    var s=new Date(e.start+'T00:00:00'),en=new Date((e.end||e.start)+'T23:59:59');
    return {e:e,s:s,en:en,now:t>=s&&t<=en,past:t>en,soon:s>t&&(s-t)/864e5<=days};
  }).filter(function(x){return x.now||x.soon}).sort(function(a,b){return a.s-b.s});
  el.innerHTML=items.map(function(x){
    var e=x.e,when=e.end?f(e.start)+' → '+f(e.end):f(e.start);
    var tag=x.now?'<span class="badge">đang diễn ra</span>':'<span class="badge" style="background:var(--accent)">sắp tới · '+Math.ceil((x.s-t)/864e5)+' ngày</span>';
    return '<div class="ev'+(x.now?' now':'')+'"><div><h3>'+e.title+tag+'</h3><div class="when">'+when+'</div><p>'+e.note+'</p>'+(e.more?'<details><summary>Hiểu thêm</summary><p>'+e.more+'</p></details>':'')+'</div></div>';
  }).join('')||'<div class="ev"><div><h3>Bầu trời khá yên</h3><p>Chưa có sự kiện lớn trong '+days+' ngày tới. Cứ sống nhịp bình thường của mình.</p></div></div>';
};
