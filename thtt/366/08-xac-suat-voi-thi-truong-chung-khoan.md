---
layout: thtt_article
title: "Xác suất với thị trường chứng khoán"
slug: "08-xac-suat-voi-thi-truong-chung-khoan"
section: "Toán học & Đời sống"
author: "Đặng Hùng Thắng (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 366
month: "12"
year: 2007
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/366/08-xac-suat-voi-thi-truong-chung-khoan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/photos/banner-toan-hoc-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học & Đời sống">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/photos/chart-chung-khoan.webp' | relative_url }}" alt="Xác suất với thị trường chứng khoán">
</figure>

Một trong những sự thay đổi lớn về chương trình Toán ở THPT của lần thay sách giáo khoa này là việc đưa vào giảng dạy một số kiến thức cơ bản về Xác suất – Thống kê (Thống kê ở lớp 10 và Xác suất ở lớp 11). Đây là lần đầu tiên ở nước ta Xác suất – Thống kê được chính thức đưa vào dạy ở cấp THPT. Bài viết này trình bày đôi nét về vị trí và tầm quan trọng của Xác suất – Thống kê, sự cần thiết phải trang bị một số yếu tố cơ bản về Xác suất – Thống kê cho học vấn phổ thông. Đồng thời, chúng tôi cũng giới thiệu một số bài toán xác suất tương đối đơn giản liên quan đến thị trường chứng khoán.

## I. Tại sao tất cả học sinh THPT cần phải học Xác suất – Thống kê?

Trong khoa học cũng như trong đời sống hàng ngày, chúng ta rất thường gặp các hiện tượng (biến cố) ngẫu nhiên. Đó là các biến cố mà ta không thể dự báo một cách chắc chắn rằng chúng xảy ra hay không xảy ra.

Nhà triết học Mỹ Benjamin Franklin có nói: *"Ở nước Mỹ, không có gì là chắc chắn cả ngoại trừ hai điều: chắc chắn ai cũng sẽ chết và chắc chắn ai cũng phải nộp thuế"*. Ngẫu nhiên hiện diện mọi nơi, mọi lúc, tác động sâu sắc đến cuộc sống của chúng ta. Ngẫu nhiên mang lại cho ta cả niềm vui và nỗi buồn, cả hạnh phúc và sự khổ đau. Ngẫu nhiên đích thị là một phần tất yếu của cuộc sống.

Lí thuyết Xác suất là bộ môn toán học nghiên cứu tìm ra các quy luật chi phối và đưa ra các phương pháp tính toán xác suất của các hiện tượng, biến cố ngẫu nhiên. Ngày nay Lí thuyết Xác suất đã trở thành một ngành toán học quan trọng cả về phương diện Lí thuyết và ứng dụng. Nó là công cụ không thể thiếu được mỗi khi ta nói đến dự báo, bảo hiểm, mỗi khi cần đánh giá các cơ may, các nguy cơ rủi ro. Nhà toán học Pháp La-pla-xơ (Laplace) ở thế kỉ XIX đã tiên đoán rằng: *"Môn khoa học này hứa hẹn trở thành một trong những đối tượng quan trọng nhất của trí thức nhân loại. Rất nhiều những vấn đề quan trọng nhất của đời sống thực tế thuộc về những bài toán của Lí thuyết Xác suất"*.

Xác suất gắn bó chặt chẽ và liên hệ mật thiết với khoa học Thống kê. Thống kê là khoa học về các phương pháp thu thập, tổ chức, trình bày, phân tích và diễn dịch dữ liệu. Vì thế nó đóng một vai trò cực kì quan trọng trong nhiều ngành khoa học, nhất là trong các ngành khoa học thực nghiệm như Y khoa, Sinh học, Nông nghiệp, Kinh tế. Đặc biệt Thống kê rất cần cho các cấp lãnh đạo, các nhà quản lí, hoạch định chính sách. Khoa học thống kê cung cấp cho họ phương pháp thu thập, xử lí và diễn giải các thông tin về dân số, kinh tế, giáo dục... để từ đó có thể vạch chính sách và ra quyết định đúng đắn. Thiếu khoa học thống kê, họ chẳng khác nào người không có tai mắt và giống như một người mù và điếc mò mẫm trong căn nhà kho tối đen để tìm một con mèo đen đã không còn ở đó nữa.

Ngay từ đầu thế kỉ XX nhà triết học người Anh Wells đã dự báo: *"Trong một tương lai không xa, kiến thức thống kê và tư duy thống kê sẽ trở thành một yếu tố không thể thiếu được trong học vấn phổ thông của mỗi công dân giống như là khả năng biết đọc, biết viết vậy"*.

Chính vì thế UNESCO (tổ chức Giáo dục và Văn hóa của Liên hiệp quốc) đã khẳng định rằng Xác suất – Thống kê là một trong các quan điểm chủ chốt để xây dựng học vấn trong thời đại ngày nay. Ngày nay ở hầu hết các nước trên thế giới, Xác suất – Thống kê đã được đưa vào giảng dạy ở bậc trung học phổ thông và là môn cơ sở bắt buộc của nhiều ngành ở bậc Đại học.

## II. Một số bài toán xác suất đơn giản liên quan tới chứng khoán

Thị trường chứng khoán là một minh họa rất rõ cho sự ngự trị của ngẫu nhiên. Ngày mai điều gì sẽ xảy ra với cổ phiếu của Công ti FPT? Cổ phiếu sẽ tăng giá? đứng giá? hay xuống giá? Khó có thể nói chắc chắn một điều gì. Tính không chắc chắn, sự rủi ro, tính biến động lên xuống một cách ngẫu nhiên là thuộc tính cố hữu của thị trường chứng khoán.

Dù rằng thị trường chứng khoán là một đối tượng hết sức phức tạp, diễn biến tăng giảm của nó rất khó dự báo, nhưng các nhà kinh tế cùng với các nhà toán học đã cố gắng sử dụng các công cụ của toán học, đặc biệt là các công cụ của Xác suất – Thống kê để mô hình hóa thị trường chứng khoán. Việc áp dụng các mô hình đó giúp các nhà đầu tư tối đa hóa các cơ hội đạt lợi nhuận và tối thiểu hóa các nguy cơ rủi ro. Một mô hình nổi tiếng nhất là mô hình Black–Scholes do hai nhà kinh tế học người Mỹ là F. Black và M.S. Scholes đề xuất năm 1973, trong đó sử dụng các công cụ giải tích ngẫu nhiên. Mô hình này được rất nhiều thị trường chứng khoán trên thế giới sử dụng. Hai ông đã được giải Nobel về Kinh tế vào năm 1997 nhờ những nghiên cứu về thị trường chứng khoán.

Sau đây xin giới thiệu với bạn đọc một số bài toán xác suất đơn giản liên quan tới thị trường chứng khoán.

Giả sử tại thời điểm hiện tại cổ phiếu của công ti A có mệnh giá là $a$ đơn vị với $a$ là số nguyên dương (đơn vị ở đây có thể là mười nghìn, một trăm nghìn hay một triệu...). Giả thiết rằng:

- Sau một đơn vị thời gian (một giờ, nửa ngày, một ngày, ...) với xác suất $p$, giá cổ phiếu của công ti sẽ tăng và với xác suất $1 - p$ giá cổ phiếu của công ti sẽ giảm (không có khả năng đứng giá).
- Mỗi lần giá cổ phiếu tăng hay giảm chỉ $1$ đơn vị.
- Sự lên xuống của giá cổ phiếu của mỗi đơn vị thời gian là độc lập với diễn biến của giá cổ phiếu đó trong quá khứ.

Để đơn giản cách nói, từ nay về sau ta sẽ coi đơn vị thời gian là ngày.

### Bài toán 1

*Tính xác suất để:*

a) *Sau hai ngày cổ phiếu vẫn có giá như hiện tại.*

b) *Sau ba ngày cổ phiếu tăng giá lên $1$ đơn vị.*

**Lời giải.**

a) Cổ phiếu đứng giá sau hai ngày nếu một trong các biến cố sau xảy ra:
- $A$: "Ngày đầu giá cổ phiếu tăng, ngày thứ hai giảm";
- $B$: "Ngày đầu giá cổ phiếu giảm, ngày thứ hai tăng".

Sử dụng quy tắc nhân xác suất ta có $P(A) = p(1 - p)$; $P(B) = (1 - p)p$. Theo quy tắc cộng xác suất, ta có xác suất cần tìm là $P(A) + P(B) = 2p(1 - p)$.

b) Cổ phiếu sau ba ngày tăng $1$ đơn vị nếu một trong các biến cố sau xảy ra:
- $A$: "Hai ngày đầu giá cổ phiếu tăng, ngày thứ ba giảm";
- $B$: "Ngày đầu giá cổ phiếu giảm, hai ngày sau tăng";
- $C$: "Ngày đầu giá cổ phiếu tăng, ngày thứ hai giảm và ngày thứ ba tăng".

Sử dụng quy tắc nhân xác suất ta có $P(A) = pp(1 - p) = p^2(1 - p)$; $P(B) = (1 - p)pp = p^2(1 - p)$; $P(C) = p(1 - p)p = p^2(1 - p)$. Theo quy tắc cộng xác suất, ta có xác suất cần tìm là $P(A) + P(B) + P(C) = 3p^2(1 - p)$. $\square$

Một cách tổng quát ta có bài toán sau đây.

### Bài toán 2

*Cho trước hai số nguyên dương $N$ và $h$ ($N > h$). Tính xác suất để:*

a) *Sau $N$ ngày cổ phiếu vẫn có giá như cũ;*

b) *Sau $N$ ngày giá của cổ phiếu tăng lên $h$ đơn vị;*

c) *Sau $N$ ngày giá của cổ phiếu là giảm đi $h$ đơn vị.*

**Lời giải.** Trong $N$ ngày, nếu ngày nào mà cổ phiếu tăng thì ta ghi chữ số $1$; nếu ngày nào giá cổ phiếu giảm thì ta ghi chữ số $0$. Như vậy diễn biến của giá cổ phiếu trong $N$ ngày được thể hiện bằng một dãy nhị phân (dãy gồm các chữ số $0$ và $1$) có độ dài $N$.

a) Gọi $E$ là biến cố đang xét. Sau $N$ ngày giá cổ phiếu vẫn như cũ nếu trong dãy nhị phân đó số chữ số $0$ bằng số chữ số $1$. Thành thử:
- Nếu $N$ lẻ thì $E$ là biến cố không thể. Do đó $P(E) = 0$.
- Giả sử $N$ chẵn, $N = 2k$ ($k \in \mathbb{N}^*$). Khi đó có $C_{2k}^k$ dãy nhị phân độ dài $2k$ trong đó có $k$ chữ số $0$ và $k$ chữ số $1$. Xác suất xảy ra một dãy nhị phân như vậy là $p^k(1 - p)^k$. Do đó

$$P(E) = C_{2k}^k p^k(1 - p)^k, \quad \text{nếu } N = 2k.$$

b) Gọi $F$ là biến cố đang xét. Sau $N$ ngày giá cổ phiếu tăng $h$ đơn vị nếu trong dãy nhị phân đó số chữ số $1$ nhiều hơn số chữ số $0$ là $h$. Do đó số chữ số $1$ là $\dfrac{N + h}{2}$ và số chữ số $0$ là $\dfrac{N - h}{2}$.
- Nếu $N$ và $h$ khác tính chẵn lẻ thì $F$ là biến cố không thể. Do đó $P(F) = 0$ nếu $N + h$ lẻ.
- Giả sử $N$ và $h$ có cùng tính chẵn lẻ. Đặt $k = \dfrac{N + h}{2}$. Cổ phiếu sau $N$ ngày mệnh giá tăng lên $h$ đơn vị nếu trong dãy nhị phân đó có $k$ chữ số $1$ và $N - k$ chữ số $0$. Vậy

$$P(F) = C_N^k p^k(1 - p)^{N - k} \quad \text{nếu } N + h = 2k.$$

c) Gọi $G$ là biến cố đang xét. Lập luận tương tự như b) ta có kết quả $P(G) = 0$ nếu $N + h$ lẻ, và

$$P(G) = C_N^k p^{N - k}(1 - p)^k \quad \text{nếu } N + h = 2k. \quad \square$$

*(Kì sau đăng tiếp)*
