---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 51, Đề bài toán 53 & Đố vui Dán nhãn"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-51"
section: "Nhiều cách giải cho một bài toán"
author: "Ngô Văn Thái, Lê Mai, Nguyễn Văn Xá & Nguyễn Thanh Giang"
issue: 530
month: 8
year: 2021
magazine_pages: "43–45"
pages: "43–45"
lang: vi
permalink: /thtt/530/10-nhieu-cach-giai-cho-mot-bai-toan-51/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Biểu trưng mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 51

**Đề bài.** Cho bốn số thực dương $a, b, c, d$. Chứng minh rằng:
$$N = \frac{a}{b+c} + \frac{b}{c+d} + \frac{c}{d+a} + \frac{d}{a+b} \ge 2.$$

### Cách 1 (BĐT Schwarz và biến đổi tương đương)
Áp dụng BĐT Cauchy–Schwarz dạng Engel:
$$N = \frac{a^2}{a(b+c)} + \frac{b^2}{b(c+d)} + \frac{c^2}{c(d+a)} + \frac{d^2}{d(a+b)} \ge \frac{(a+b+c+d)^2}{ab+ac+bc+bd+cd+ca+da+db}.$$
Ta cần chứng minh $(a+b+c+d)^2 \ge 2(ab+bc+cd+da+2ac+2bd) \Leftrightarrow (a-c)^2 + (b-d)^2 \ge 0$, luôn đúng. Dấu bằng xảy ra khi và chỉ khi $a = c$ và $b = d$ *(trên tạp chí ghi dấu bằng khi $a=b=c=d$)*.

### Cách 2 (BĐT Schwarz kết hợp Cauchy)
Từ mẫu số ở Cách 1 viết lại là $(a+c)(b+d) + 2ac + 2bd$. Theo BĐT Cauchy:
$$(a+c)(b+d) + 2ac + 2bd \le (a+c)(b+d) + \frac{(a+c)^2}{2} + \frac{(b+d)^2}{2} = \frac{(a+b+c+d)^2}{2}.$$
Do đó $N \ge \frac{2(a+b+c+d)^2}{(a+b+c+d)^2} = 2$.

### Cách 3 (Đặt tổng phụ $P, Q$ và dùng Cauchy + Schwarz)
Đặt
$$P = \frac{b}{b+c} + \frac{c}{c+d} + \frac{d}{d+a} + \frac{a}{a+b}, \qquad Q = \frac{c}{b+c} + \frac{d}{c+d} + \frac{a}{d+a} + \frac{b}{a+b}.$$
Dễ thấy $P + Q = 4$. Theo BĐT Cauchy cho $4$ số:
$$N + P = \frac{a+b}{b+c} + \frac{b+c}{c+d} + \frac{c+d}{d+a} + \frac{d+a}{a+b} \ge 4.$$
Theo BĐT Schwarz:
$$N + Q = (a+c)\left(\frac{1}{b+c}+\frac{1}{d+a}\right) + (b+d)\left(\frac{1}{c+d}+\frac{1}{a+b}\right) \ge \frac{4(a+c)}{a+b+c+d} + \frac{4(b+d)}{a+b+c+d} = 4.$$
Cộng lại được $2N + P + Q \ge 8 \Rightarrow 2N \ge 4 \Rightarrow N \ge 2$.

### Cách 4 (Xét dấu biểu thức phụ $P$)
Đặt $P = \frac{1}{b+c} - \frac{1}{c+d} + \frac{1}{d+a} - \frac{1}{a+b}$. Ta biểu diễn:
$$N = \left(\frac{a+b}{c+d} + \frac{c+d}{d+a} + \frac{d+a}{a+b}\right) - 1 + aP \ge 3 - 1 + aP = 2 + aP,$$
$$N = \left(\frac{a+b}{b+c} + \frac{b+c}{d+a} + \frac{d+a}{a+b}\right) - 1 - bP \ge 3 - 1 - bP = 2 - bP.$$
Nếu $P \ge 0$ thì từ bất đẳng thức đầu có $N \ge 2$; nếu $P \le 0$ thì từ bất đẳng thức thứ hai có $N \ge 2$.

### Cách 5 (Đánh giá $N \ge Q$ và BĐT Schwarz cho $N+Q$)
Với $P, Q$ như Cách 3, từ $N+P \ge 4 = P+Q$ suy ra $N \ge Q$. Mặt khác theo BĐT Schwarz:
$$N + Q = \frac{(a+c)^2}{(a+c)(b+c)} + \frac{(b+d)^2}{(b+d)(c+d)} + \frac{(c+a)^2}{(c+a)(d+a)} + \frac{(d+b)^2}{(d+b)(a+b)} \ge \frac{4(a+b+c+d)^2}{(a+b+c+d)^2} = 4.$$
Vì $N \ge Q$ nên $2N \ge N + Q \ge 4 \Rightarrow N \ge 2$.

### Cách 6 (Dùng BĐT Schwarz cho cả $N+P$ và $N+Q$)
Tương tự Cách 5, áp dụng BĐT Schwarz cho cả hai biểu thức:
$$N + P = \sum_{\text{cyc}} \frac{(a+b)^2}{(a+b)(b+c)} \ge \frac{4(a+b+c+d)^2}{(a+b+c+d)^2} = 4, \qquad N + Q \ge 4.$$
Suy ra $2N + 4 = (N+P) + (N+Q) \ge 8 \Rightarrow N \ge 2$.

**Chú ý về Bất đẳng thức Shapiro.** Năm 1954, nhà toán học Harold Seymour Shapiro (chân dung trên trang bìa số 530) đề xuất giả thuyết mở rộng BĐT Nesbitt: $\sum_{i=1}^n \frac{x_i}{x_{i+1}+x_{i+2}} \ge \frac{n}{2}$ (chỉ số theo modulo $n$). Năm 1989, Troesch đã hoàn tất chứng minh định lý: *BĐT Shapiro đúng với mọi $n$ chẵn $n < 13$ và mọi $n$ lẻ $n < 24$, và sai với tất cả các giá trị khác của $n$.*

*Ngô Văn Thái (TP. Thái Bình) & Nhận xét của Lê Mai (Hà Nội).*

## Đề bài toán 53

**Bài toán 53.** Cho ba số thực dương $x, y, z$. Tìm giá trị nhỏ nhất của biểu thức:
$$P = \frac{x^2 + y^2 + z^2}{xy + 2yz + zx}.$$

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh) — Gửi lời giải trước ngày 30.9.2021.*

## Đố vui: Dán nhãn

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-do-vui.webp' | relative_url }}" alt="Biểu trưng mục Đố vui">
</figure>

Doanh nghiệp $A$ chuyển ba thùng hàng mẫu quần, áo cho ba bạn hàng ở nước ngoài bằng đường hàng không: một thùng gồm các mẫu quần; một thùng gồm các mẫu áo; một thùng có cả mẫu quần và mẫu áo. Trên ba thùng dán các nhãn tương ứng **MẪU QUẦN**, **MẪU ÁO**, **MẪU QUẦN – ÁO**, nhưng cả ba thùng đều bị dán sai nhãn. Mỗi chiếc quần hoặc áo đựng trong một túi ni lông riêng, khi mở nắp thùng chỉ nhìn thấy túi hàng trên cùng. Thời gian còn lại chỉ đủ mở nắp đúng một thùng, không được nhấc túi ra khỏi thùng, rồi dán lại cho đúng tất cả các nhãn. Làm thế nào để dán lại đúng nhãn cho cả ba thùng hàng đó?

*Nguyễn Thanh Giang (Hưng Yên)*
