---
layout: thtt_article
title: "Ứng dụng đạo hàm vào giải quyết bài toán thực tiễn (Kỳ 1)"
slug: "ung-dung-dao-ham-vao-giai-quyet-bai-toan-thuc-tien"
section: "Diễn đàn Dạy học Toán"
author: "Nguyễn Hữu Tiến (GV Khoa Kỹ thuật Cơ sở, Học viện PK-KQ, Sơn Tây, Hà Nội)"
issue: 578
month: 8
year: 2025
magazine_pages: "14–17"
pages: "14–17"
lang: vi
permalink: /thtt/578/ung-dung-dao-ham-vao-giai-quyet-bai-toan-thuc-tien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/photos/sec-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Bài viết giới thiệu phương pháp dùng đạo hàm giải quyết các bài toán thực tiễn theo định hướng chương trình GDPT 2018 và đề thi tốt nghiệp THPT.

## A. Lý thuyết

### 1. Vận tốc tức thời và gia tốc tức thời

Nếu quãng đường chuyển động là $$S = S(t)$$, thì vận tốc tức thời tại $$t_0$$ là $$v(t_0) = S'(t_0)$$ và gia tốc tức thời là $$a(t_0) = v'(t_0) = S''(t_0)$$.

**Thí dụ 1.** Chất điểm chuyển động theo quy luật $$S(t) = t^3 + 3t^2 - 9t + 27$$ ($$t \ge 0$$).
a) Tính vận tốc tại $$t = 2\text{ s}$$.
b) Tính gia tốc tại thời điểm vận tốc triệt tiêu.

**Lời giải.** a) $$v(t) = 3t^2 + 6t - 9 \Rightarrow v(2) = 15\text{ m/s}$$.
b) $$v(t) = 0 \Leftrightarrow t = 1$$ (vì $$t \ge 0$$), khi đó $$a(1) = 6 \cdot 1 + 6 = 12\text{ m/s}^2$$.

### 2. Cường độ tức thời của dòng điện và công suất mạch

Điện lượng $$Q = Q(t)$$ cho cường độ dòng điện tức thời $$I(t_0) = Q'(t_0)$$.

**Thí dụ 2.** Nguồn điện suất điện động $$E$$, điện trở trong $$r$$ nối với biến trở $$R$$. Công suất tỏa nhiệt mạch ngoài là $$P = \dfrac{RE^2}{(R+r)^2}$$. Tìm $$R$$ để $$P$$ đạt cực đại.
- **A.** $$R = r$$ · **B.** $$R = 2r$$ · **C.** $$R = 3r$$ · **D.** $$R = 4r$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art04-fig01.svg' | relative_url }}" alt="Sơ đồ mạch điện nguồn (E, r) và biến trở R">
</figure>

**Lời giải.** $$P'(R) = E^2 \cdot \dfrac{r - R}{(R+r)^3} = 0 \Leftrightarrow R = r$$. Lập bảng biến thiên suy ra $$P_{\max}$$ tại $$R = r$$ (chọn **A**).

### 3. Bài toán tối ưu

**Thí dụ 3.** Độ giảm huyết áp là $$G(x) = 0{,}025x^2(30 - x)$$ ($$0 < x < 30$$, $$x$$ tính bằng mg). Tìm $$x$$ để độ giảm huyết áp lớn nhất.

**Lời giải.** $$G'(x) = 1{,}5x - 0{,}075x^2 = 0 \Leftrightarrow x = 20$$ (với $$0 < x < 30$$). Vậy liều thuốc cần tiêm là $$x = 20\text{ mg}$$.

**Thí dụ 4.** Trên mỗi đơn vị diện tích mặt hồ có $$n$$ con cá thì cân nặng trung bình mỗi con sau một vụ là $$P(n) = 480 - 20n$$ (gam). Tìm $$n$$ để tổng sản lượng lớn nhất.

**Lời giải.** Tổng sản lượng $$f(n) = 480n - 20n^2$$ có $$f'(n) = 480 - 40n = 0 \Leftrightarrow n = 12$$. Vậy cần thả $$12$$ con trên mỗi đơn vị diện tích.

## B. Bài tập tự luận

**Câu 1.** Cấy $$2000$$ vi khuẩn, số lượng thay đổi theo $$N(t) = 2000 + \dfrac{500t}{100 + t^2}$$ ($$t \ge 0$$, giây). Tìm số lượng vi khuẩn lớn nhất.

**Lời giải.** $$N'(t) = 500 \cdot \dfrac{100 - t^2}{(100+t^2)^2} = 0 \Leftrightarrow t = 10$$. Vậy $$\max N(t) = N(10) = 2025$$ con.

**Câu 2.** Cần lắp đường ống dẫn dầu theo đường gấp khúc $$ADB$$ từ kho $$A$$ trên bờ biển đến đảo $$B$$ cách bờ $$BC = 6\text{ km}$$, với $$AC = 9\text{ km}$$ và $$D \in AC$$. Chi phí trên bờ $$100$$ triệu đồng/km, dưới nước $$260$$ triệu đồng/km. Tìm $$AD$$ để chi phí thấp nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/figures/art04-fig02.svg' | relative_url }}" alt="Sơ đồ đường ống dẫn dầu ADB">
</figure>

**Lời giải.** Đặt $$AD = x$$ ($$0 \le x \le 9$$), $$CD = 9 - x$$, $$BD = \sqrt{36 + (9-x)^2}$$. Chi phí tỷ lệ với

$$f(x) = 10x + 26\sqrt{36 + (9-x)^2}.$$

Giải $$f'(x) = 10 - \dfrac{26(9-x)}{\sqrt{36+(9-x)^2}} = 0 \Leftrightarrow 4x^2 - 72x + 299 = 0 \Rightarrow x = \dfrac{13}{2} = 6{,}5\text{ km}$$ (thỏa mãn $$0 \le x \le 9$$). Vậy $$AD = 6{,}5\text{ km}$$.

## C. Luyện tập (Trắc nghiệm)

**Câu 1.** Chuyển động $$S(t) = -t^3 + 3t^2 + 9t$$ ($$t > 0$$). Vận tốc khi gia tốc triệt tiêu là:
- **A.** $$10\text{ m/s}$$ · **B.** $$12\text{ m/s}$$ · **C.** $$14\text{ m/s}$$ · **D.** $$16\text{ m/s}$$.

*Giải:* $$a(t) = -6t + 6 = 0 \Leftrightarrow t = 1 \Rightarrow v(1) = 12\text{ m/s}$$ (chọn **B**).

**Câu 2.** Vật bắn thẳng đứng có độ cao $$h(t) = 2 + 24{,}5t - 4{,}9t^2$$. Độ cao lớn nhất đạt được là:
- **A.** $$23{,}625\text{ m}$$ · **B.** $$32{,}625\text{ m}$$ · **C.** $$23{,}256\text{ m}$$ · **D.** $$32{,}256\text{ m}$$.

*Giải:* $$h'(t) = 24{,}5 - 9{,}8t = 0 \Leftrightarrow t = 2{,}5 \Rightarrow h(2{,}5) = 32{,}625\text{ m}$$ (chọn **B**).

**Câu 3.** Số người nhiễm bệnh $$X$$ là $$G(t) = 45t^2 - t^3$$. Tốc độ truyền bệnh $$G'(t)$$ lớn nhất vào ngày thứ:
- **A.** $$25$$ · **B.** $$30$$ · **C.** $$20$$ · **D.** $$15$$.

*Giải:* $$G''(t) = 90 - 6t = 0 \Leftrightarrow t = 15$$ (chọn **D**).

**Câu 4.** Số vi khuẩn HP tại ngày thứ $$m$$ là $$F(m) = 500\ln(2m+1) + 2000$$. Phát hiện sớm ($$\le 4000$$ con) thì cứu được. Sau $$15$$ ngày:
- **A.** $$5434$$ con, không cứu được · **B.** $$1499$$ con, cứu được · **C.** $$283$$ con, cứu được · **D.** $$3717$$ con, cứu được.

*Giải:* $$F(15) = 500\ln 31 + 2000 \approx 3717 < 4000$$ (chọn **D**).

**Câu 5.** Bệnh dịch $$Y$$ có $$f(t) = 45t^2 - t^3 + 10t$$. Tốc độ truyền bệnh $$f'(t)$$ lớn nhất vào ngày thứ:
- **A.** $$15$$ · **B.** $$30$$ · **C.** $$31$$ · **D.** $$685$$.

*Giải:* $$f''(t) = 90 - 6t = 0 \Leftrightarrow t = 15$$ (chọn **A**).

**Câu 6.** Dân số thành phố từ năm $$2020$$ là $$P(t) = \dfrac{t^2+3t+1}{t+1}\cdot 16900 + 1000000$$ ($$t = T - 2020$$). Tốc độ gia tăng dân số năm $$2025$$ là:
- **A.** $$17370$$ · **B.** $$17369$$ · **C.** $$17576$$ · **D.** $$17577$$.

*Giải:* $$P'(t) = 16900\left(1 + \dfrac{1}{(t+1)^2}\right) \Rightarrow P'(5) = 16900\left(1 + \dfrac{1}{36}\right) \approx 17369$$ người (chọn **B**). *(Kỳ sau đăng tiếp).*
