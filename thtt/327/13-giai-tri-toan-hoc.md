---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Ngang và dọc» & «Nghỉ hè trên hành tinh Số nguyên (Intégra)»"
slug: "13-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Vũ Đô Quan, Bính Nam Hà"
issue: 327
month: "09"
year: 2004
magazine_pages: "26 & 11"
pages: "26, 11"
lang: vi
permalink: /thtt/327/13-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/photos/banner-giai-tri-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp: NGANG VÀ DỌC

Đánh số các ô như hình vẽ. Các ô $3, 4, 5, 6$ gọi là các ô trung tâm. Nam đi quân có 2 ô dọc nên chỉ có thể đặt vào các vị trí $03, 14, 35, 46, 58$ và $69$. Hà đi sau cần chiếm các ô trung tâm và giành chiến thắng theo chiến lược sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/gtth-ngang-doc.svg' | relative_url }}" alt="Hình đánh số 10 ô 0 đến 9 trong trò chơi Ngang và dọc">
  <figcaption>Cách đánh số các ô (các ô trung tâm 3, 4, 5, 6 được tô đậm)</figcaption>
</figure>

| Lượt thứ nhất — Nam | Lượt thứ nhất — Hà | Lượt thứ hai — Nam | Lượt thứ hai — Hà |
| :---: | :---: | :---: | :---: |
| 03 | 56 | 14 | 89 |
| 14 | 56 | 03 | 89 |
| 35 | 67 | 14 | 89 |
| 46 | 23 | 58 | 01 |
| 58 | 34 | 69 | 01 |
| 69 | 34 | 58 | 01 |

Rõ ràng ở lượt 2 Nam chỉ có thể đi như trên. Sau lượt 2 này Hà đi xong sẽ thắng.

*Nhận xét.* Giải tốt bài này có các bạn: Đào Đức Trung (Phú Thọ), Lê Hoàng Mai (Thái Nguyên), Nguyễn Anh Tuấn (THPT Nguyễn Trãi), Hàn Ngọc Đức (ĐHKHTN Hà Nội), Nguyễn Khắc Dũng (PTCTT ĐHSP Hà Nội), Bùi Ngọc Hà (Nam Định), Nguyễn Xuân Đạt (TP. Hồ Chí Minh).

*Vũ Đô Quan*

---

## Giải đáp: NGHỈ HÈ TRÊN HÀNH TINH SỐ NGUYÊN (INTÉGRA)

Theo giả thiết nếu mỗi gói có $x$ đơn vị mặt hàng thì giá một mặt hàng là $x$ (F) theo tiền Fermat, suy ra mỗi gói giá $x^2$ (F) và mỗi hộp có $x$ gói nên giá mỗi hộp là $x^3$ (F).

### 1. Mua hàng khi xuống cầu thang

Gọi $a, b$ tương ứng là giá một đơn vị mặt hàng $A, B$ trên tầng 2; $m, n$ là giá ở tầng 1. Thế thì:

$$a^2 + b^2 = 3(m^2 + n^2) \quad (1)$$

Vì $a^2 + b^2$ chia hết cho 3 thì $a$ và $b$ đều chia hết cho 3, tức $a = 3x, b = 3y$. Khi đó (1) trở thành $m^2 + n^2 = 3(x^2 + y^2)$.

Cứ như thế $a, b, m, n$ phải chia hết cho $3^k$ với mọi $k = 1, 2, \dots$ Điều này vô lí vì $3^k$ không thể lớn hơn $a, b, m, n$. Vậy Yvan nói không đúng.

### 2. Mua hàng giảm giá liên tục

Gọi $c$ là giá một đơn vị mặt hàng $C$. Tổng số tiền mua 3 hộp ngày sau là:

$$(c - 1)^3 + (c - 2)^3 + (c - 3)^3 = 3c^3 - 18c^2 + 42c - 36.$$

Số tiền mua hộp trong ngày trước là $c^3$. Do đó:

$$c^3 = 3c^3 - 18c^2 + 42c - 36 \iff 2c^3 - 18c^2 + 42c - 36 = 0 \iff 2(c - 6)(c^2 - 3c + 3) = 0.$$

$c = 6$ là thích hợp. Vậy số tiền Michel trả một ngày là $c^3 = 216$ Fermat.

### 3. Mua hàng quá hăng

Gọi số ngày nghỉ của người đó là $N$. Ngày thứ nhất mua một gói giá $N = a_1^2$ (Fermat), ngày thứ hai mua hai gói giá $N = a_2^2 + a_3^2$ (F), ngày thứ ba mua ba gói giá $N = a_4^2 + a_5^2 + a_6^2$ (F).

Ta phải tìm số $N = a_1^2$ biểu diễn được thành tổng của hai, ba, bốn, ... các số chính phương. Giải phương trình Pitago $a_1^2 = a_2^2 + a_3^2$ ta được các hệ số nhỏ nhất rồi tăng dần là $5^2 = 4^2 + 3^2$, $10^2 = 8^2 + 6^2$, $13^2 = 12^2 + 5^2$, $17^2 = 15^2 + 8^2, \dots$ Xét các số dạng $5k + r$ với $r$ bằng $0, 1, 2, -1, -2$ thì $r^2$ bằng $0, 1, 4$ nên trong phương trình $a_1^2 = a_4^2 + a_5^2 + a_6^2$ nếu $a_1$ chia hết cho 5 thì phải có ít nhất một số trong ba số $a_4, a_5, a_6$ chia hết cho 5, lúc đó các PT $5^2 - 5^2 = a_5^2 + a_6^2$ và $10^2 - 5^2 = a_5^2 + a_6^2$ đều vô nghiệm, nghĩa là các số $5^2, 10^2$ không biểu diễn được thành tổng 3 số chính phương.

Ta thấy:

$$169 = 13^2 = 12^2 + 5^2 = 12^2 + 4^2 + 3^2 = 10^2 + 7^2 + 4^2 + 2^2 = 10^2 + 6^2 + 5^2 + 2^2 + 2^2$$
$$= 10^2 + 6^2 + 4^2 + 3^2 + 2^2 + 2^2 = 10^2 + 7^2 + 4^2 + 1^2 + 1^2 + 1^2 + 1^2 = \dots$$

Ta cũng có:

$$289 = 17^2 = 15^2 + 8^2 = 12^2 + 9^2 + 8^2 = 16^2 + 5^2 + 2^2 + 2^2 = 12^2 + 8^2 + 8^2 + 4^2 + 1^2 = 12^2 + 9^2 + 4^2 + 4^2 + 4^2 + 4^2 = \dots$$

Các bạn điền tiếp nhé! Như vậy số ngày nghỉ và cũng là số ngày của một năm có thể là $169$ hoặc $289\dots$

### 4. Giá bán lẻ mặt hàng $E$

Gọi $e$ là giá một đơn vị mặt hàng $E$ mà Paul đã mua. Gọi $s(n)$ là tổng các chữ số của $n$ (viết trong hệ thập phân). Theo giả thiết có:

$$s(e^3) = e \quad (2)$$

Gọi $k$ là số chữ số của $e$ thì $e^3$ có không quá $3k$ chữ số. Nếu $k > 2$ thì $e \ge 10^{k-1} > 27k = 3k \times 9 \ge s(e^3)$ (chứng minh bằng quy nạp).

Do đó $k \le 2$ và $e = s(e^3) \le 27 \times 2 = 54$. Các giá trị thích hợp của $e$ là $1, 8, 17, 18, 26, 27$ qua phép thử trực tiếp.

Vậy $E$ có thể có một trong các giá trị trên.

*Nhận xét.* 1) Nhiều bạn giải sai câu 3 vì cho rằng $x^2 = 2y^2$ với $x$ là giá tiền mặt hàng mua ngày thứ nhất còn $y$ là giá tiền mặt hàng mua ngày thứ hai.

2) Các bạn được quà tặng lần này: Nguyễn Khắc Dũng (ĐHSP Hà Nội), Hàn Ngọc Đức (ĐHKHTN Hà Nội), Vũ Văn Tú (Bắc Ninh), Trần Vũ Minh Trang, Lê Thị Ngọc Anh (TP. HCM), Trần Minh Hòa (Đà Nẵng), Hoàng Thị Lý (Quảng Trị).

*Bính Nam Hà*
