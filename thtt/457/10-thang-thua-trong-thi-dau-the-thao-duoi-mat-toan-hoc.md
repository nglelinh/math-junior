---
layout: thtt_article
title: "Thắng thua trong thi đấu thể thao dưới mắt toán học (và Đọc lại cho đúng)"
slug: "10-thang-thua-trong-thi-dau-the-thao-duoi-mat-toan-hoc"
section: "Toán học và đời sống"
author: "Phan Thanh Quang"
issue: 457
month: "07"
year: 2015
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/457/10-thang-thua-trong-thi-dau-the-thao-duoi-mat-toan-hoc/
---

*Phan Thanh Quang (Theo La Recherche)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/photos/banner-thds.webp' | relative_url }}" alt="Toán học và đời sống — THTT Số 457">
  <figcaption>Chuyên mục Toán học &amp; Đời sống</figcaption>
</figure>

Xác định trình độ của một đấu thủ trên cơ sở những thành tích đã đạt được là điều lâu nay vẫn thực hiện. Nhưng các nhà toán học Tây Ban Nha lại nhìn vấn đề này dưới con mắt *"không giống ai"* và theo họ là *"có tình, có lý, chính xác hơn"* hơn!

Khi hai đấu thủ quần vợt đấu với nhau để xem ai tài hơn thì quá dễ! Kết quả thắng thua sau trận đấu cho ngay câu trả lời.

Nhưng khi số đấu thủ lớn hơn 2 thì vấn đề xếp loại đã có khác! Phải tổ chức nhiều cuộc đấu hơn để xác định thứ hạng chung cuộc.

Trong việc so sánh đơn giản (ví dụ tài sản, điểm số, cân nặng, vòng ngực, ...) thì nếu $A$ lớn hơn $B$, mà $B$ lớn hơn $C$, thì hiển nhiên (không ai tranh cãi) $A$ lớn hơn $C$. Nhưng trong việc so sánh tài năng khi thi đấu (bóng bàn, quần vợt, bóng đá, ...) thì hiếm gì trường hợp $A$ hơn $B$, $B$ hơn $C$, mà $A$ lại thua $C$! Vậy thì trong trường hợp này, làm sao so sánh tài năng các đấu thủ? Để giải quyết vấn đề này, người ta tìm cách toán học hóa việc so sánh, bằng cách gán cho mỗi đấu thủ một *"thế năng"* (*potentiel*) được xác định (là một hàm số) theo kết quả của cuộc thi đấu. Ví dụ, nếu $A$ thắng $B$ hai ván cách biệt thì thế năng của $A$ cao hơn thế năng của $B$ hai bậc và cứ thế mà tiến hành. Kết quả của những trận đấu khác nhau cho phép viết một hệ phương trình. Muốn hệ này có nghiệm thì khi $A$ thắng cách biệt $B$ hai ván, $B$ thắng cách biệt một ván ta phải có $A$ thắng $C$: $2 + 1 = 3$ (ván). Trường hợp này khó xảy ra lắm, và nói chung hệ vô nghiệm. Nhưng có thể dựa vào những thủ thuật toán học, tìm ra được một cách xếp loại gần sát hơn, nghĩa là sát nhất có thể được với nghiệm của phương trình. *Michel Brozos – Vasquez* và đồng nghiệp ở Tây Ban Nha đề cập đến bài toán bằng cách cho rằng sự kiện một đấu thủ có thế năng cao hơn đấu thủ khác không đảm bảo cho đấu thủ đó thắng, mà chỉ chứng tỏ rằng xác suất thắng là cao hơn thôi. Hai bàn thắng cách biệt chỉ là một chỉ số trên những giá trị tương đối của thế năng của hai đối thủ.

Phương pháp để xác định thế năng được tiến hành theo cách xuất phát từ những *"giá trị tiên khởi"* (*a priori*) cho trước và biến đổi theo kết quả của trận đấu. Để tránh trường hợp các kết quả ảnh hưởng quá nhiều đến việc xếp hạng chung cuộc, họ có ý tưởng là áp dụng phương pháp đó một lần nữa bằng cách lấy những kết quả đầu làm *"giá trị tiên khởi"* mới (ví dụ: một trận có nhiều ván, thì lấy kết quả của ván đầu). Rồi cứ như thế mà tiếp tục từ đầu. Các tác giả chứng tỏ rằng bằng cách đó cộng thêm một số kỹ thuật được thực hiện cẩn thận, người ta có thể tiếp cận đến một sự xếp loại không phụ thuộc vào sự chọn lựa thế năng xuất phát ban đầu, nói cách khác kết quả chung cuộc vẫn không đổi, dù sự lựa chọn thế năng ban đầu ra sao và cuối cùng có được một sự xếp loại khách quan, phản ánh đúng thực lực các đấu thủ, khiến cho người thua cũng *"tâm phục, khẩu phục"*.

---

### ĐỌC LẠI CHO ĐÚNG

- Trên Tạp chí TH&amp;TT số 456, Bài L2/456 trang 17, cột phải thiếu hình vẽ bên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/figures/fig-10-dlcd.svg' | relative_url }}" alt="Hình vẽ bổ sung Bài L2/456">
  <figcaption>Hình vẽ bổ sung cho Bài L2/456 (số 456, trang 17)</figcaption>
</figure>

- TH&amp;TT số 455, cột 1, trang 9 sửa lại là:

$$I = \frac{3}{2}\ln|1 - t|\Big|_2^3 - \frac{5}{2}\ln|1 + t|\Big|_2^3 = \frac{5}{2}\ln 3 - \frac{7}{2}\ln 2.$$

Thành thật xin lỗi bạn đọc. — *TH&amp;TT*
