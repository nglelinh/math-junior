---
layout: thtt_article
title: "Hàm số về hạnh phúc"
slug: "12-ham-so-ve-hanh-phuc"
section: "Toán học và đời sống"
author: "Phan Thanh Quang"
issue: 326
month: "08"
year: 2004
magazine_pages: "25–26"
pages: "25–26"
lang: vi
permalink: /thtt/326/12-ham-so-ve-hanh-phuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/photos/banner-toan-hoc-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học & Đời sống">
</figure>

Nghiên cứu quan hệ gia đình với tất cả những khía cạnh phức tạp của nó là một nhiệm vụ của các nhà khoa học xã hội và nhân văn, có thể có sự hỗ trợ của các nhà sinh lí học. Không ai nghĩ rằng các nhà toán học, mà đối tượng nghiên cứu là lí luận, tư duy trừu tượng, lại cũng có tiếng nói trong vấn đề này.

Tiến sĩ Murray và nhà tâm lí học John Gotln ở Đại học Washington ở Seattle đã nghiên cứu 700 cặp vợ chồng người Mỹ, và đưa ra hai công thức toán học cho phép xác định xem một cuộc hôn nhân tốt hay xấu (theo nghĩa đem lại hạnh phúc, hay không chắc đưa đến hạnh phúc). Độ chính xác theo họ là $94\%$. Tất cả những cặp tham gia vào thí nghiệm đều được quan sát sau ngày cưới, trong một cuộc nói chuyện mười lăm phút.

Họ trao đổi với nhau những vấn đề dễ xảy ra *mâu thuẫn* trong gia đình, thường gọi là những vấn đề *nhạy cảm* như tiền bạc, quan hệ "chăn gối", cách đối xử với gia đình hai bên, con cái... Mức độ đánh giá được cho theo thang điểm: điểm cộng và điểm trừ. Điểm cộng dành cho những *dấu hiệu tốt* biểu hiện qua thái độ vui vẻ, câu trả lời có tính hóm hỉnh (*humour*), nụ cười và cử chỉ thỏa mãn, dịu dàng, nói tóm lại là thái độ bằng lòng, phấn khởi, yêu đời của đối tượng. Điểm trừ dành cho những *dấu hiệu xấu* biểu hiện qua thái độ buồn, không muốn đả động đến quan hệ gia đình, có vẻ chán nản, bất mãn, thậm chí còn chỉ trích, chế diễu người bạn đời.

Hai nhà nghiên cứu nói: *"Chúng tôi đã sử dụng một hệ thống cho điểm đã được công nhận trong tâm lí học, theo đó:*
- *Sự khinh bỉ được $-3$*
- *Sự hóm hỉnh được $+2$*

*Sau đó chúng tôi đặt những điểm trên đồ thị và biến đổi những đường cong thành hàm số đại số, qua đó chúng tôi kết luận rằng có hay không có sự li dị trong tương lai. Tất nhiên chúng tôi không bao giờ thông báo kết quả xấu cho đương sự, vì không ai muốn nghe nói rằng đám cưới của họ sẽ dẫn đến tan vỡ."* Những kết quả thu được cho từng cá nhân của mỗi cặp được đặt thành phương trình, rồi các nhà nghiên cứu đã gặp các cặp hai năm một lần để xem thử tình hình cuộc sống vợ chồng của họ ra sao. Nhiều điều khác đã được xét đến trong quá trình thực nghiệm để xác định sự tương thích giữa hai bên, như là ảnh hưởng của người này trên tính cách của người khác trong lúc trò chuyện. *"Chúng tôi có thể tính được cách mà những người có liên hệ ảnh hưởng đến nhau. Ví dụ nếu có người vợ có tính nhường nhịn, tránh mọi va chạm, mà người chồng có cá tính nóng nảy, hay làm ầm ĩ, thì cuộc hôn nhân sẽ không bền được. Công thức đó cũng có một khía cạnh tích cực. Nó nói cho chúng ta biết tại sao một số người nào đó có những vấn đề và cần phải làm gì để cứu vãn hạnh phúc."*

Sau đây là các hàm số cho vợ và cho chồng:

**Hàm số cho vợ:**
$$f(t + 1) = a + r_1 f(t) + \operatorname{imf}[m(t)]$$
- $f$: vợ; $m$: chồng; $t$: thời gian;
- $a$: hằng số biểu thị trạng thái tinh thần của người vợ khi không có mặt của người chồng;
- $r_1 f(t)$: sự dễ dàng thay đổi trạng thái tinh thần của người vợ khi bàn cãi với chồng;
- $\operatorname{imf}$: "hàm ảnh hưởng" do ảnh hưởng của những nhận xét của chồng về người vợ;
- $m(t)$: số điểm của người chồng trong cuộc nói chuyện kéo dài 15 phút;
- $f(t + 1)$: phản ứng của người vợ về người chồng.

**Hàm số cho chồng:**
$$m(t + 1) = b + r_2 m(t) + \operatorname{ifm}[f(t)]$$
- $b$: hằng số biểu thị trạng thái tinh thần của người chồng khi không có mặt của người vợ;
- $r_2 m(t)$: sự dễ dàng thay đổi trạng thái tinh thần của người chồng khi bàn cãi với vợ;
- $\operatorname{ifm}$: "hàm ảnh hưởng" do ảnh hưởng của những nhận xét của vợ về người chồng;
- $f(t)$: số điểm của người vợ trong cuộc nói chuyện kéo dài 15 phút;
- $m(t + 1)$: phản ứng của người chồng về người vợ.

Kết quả càng cao thì nguy cơ li dị càng lớn.

*Lời bàn:* Khi lấy vợ, lấy chồng ai cũng muốn có hạnh phúc gia đình nồng thắm, đầm ấm, bền lâu cho đến "đầu bạc, răng long". Những hàm số trên là *những điều nghiêm túc hay chỉ là chuyện tầm phào?* Xin để bạn đọc đánh giá. Chỉ biết rằng bài này được đăng vào ngày tình yêu Valentine năm 2004 trên báo Pháp *Courrier International* của tác giả Chris Lackner số 263 ra vào tuần 12–18 tháng 2 năm 2004. Xin viết lại để bạn đọc tham khảo.

*PHAN THANH QUANG (Sưu tầm)*
