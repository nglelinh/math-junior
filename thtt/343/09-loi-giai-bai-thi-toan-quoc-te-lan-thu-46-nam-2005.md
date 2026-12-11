---
layout: thtt_article
title: "Lời giải bài thi Toán Quốc tế lần thứ 46 năm 2005 (Ngày thứ nhất)"
slug: "09-loi-giai-bai-thi-toan-quoc-te-lan-thu-46-nam-2005"
section: "Olympic Quốc tế"
author: "Vũ Đình Hòa (GV trường ĐHSP Hà Nội)"
issue: 343
month: "01"
year: 2006
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/343/09-loi-giai-bai-thi-toan-quoc-te-lan-thu-46-nam-2005/
---

Kì thi Toán Quốc tế lần thứ 46 được tổ chức tại Mérida thuộc Mexico từ 9.7.2005 tới ngày 19.7.2005. Ở bài báo dưới đây chúng tôi xin giới thiệu đề và lời giải của sáu bài toán trong kì thi đó.

### NGÀY THỨ NHẤT

#### Bài 1

*Trên các cạnh của tam giác đều $ABC$ chọn sáu điểm: $A_1, A_2$ trên $BC$; $B_1, B_2$ trên $CA$; $C_1, C_2$ trên $AB$. Các điểm này là đỉnh của một lục giác lồi $A_1A_2B_1B_2C_1C_2$ có sáu cạnh bằng nhau. Chứng minh rằng các đường thẳng $A_1B_2, B_1C_2$ và $C_1A_2$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/imo-2005-bai-1.svg' | relative_url }}" alt="Hình vẽ lời giải Bài 1 IMO 2005">
  <figcaption>Hình vẽ Bài 1 — IMO 2005</figcaption>
</figure>

**Lời giải.** Bài toán này có thể giải bằng nhiều cách khác nhau. Sau đây là một lời giải đơn giản.

Dựng tam giác đều $PA_1A_2$ bên trong tam giác $ABC$ (xem hình vẽ). Do tam giác $ABC$ là tam giác đều, nên ta có $PA_2 \parallel AC$ và $PA_1 \parallel AB$. Từ đó suy ra các tứ giác $PA_2B_1B_2$ và $PA_1C_2C_1$ là các hình thoi. Tam giác $PC_1B_2$ có ba cạnh bằng cạnh của lục giác $A_1A_2B_1B_2C_1C_2$ nên là tam giác đều.

Đặt $\alpha = \widehat{C_1C_2A_1}$, $\beta = \widehat{A_2A_1C_2}$, $\gamma = \widehat{A_2B_1B_2}$.

Dùng kết quả góc ngoài của tam giác bằng tổng các góc trong không kề với nó, ta có $\alpha + \beta = 240^\circ$. Mặt khác, $PA_2B_1B_2$ và $PA_1C_2C_1$ là các hình thoi, $PA_1A_2$ và $PC_1B_2$ là các tam giác đều, ta có: $\alpha + \gamma = 240^\circ$. Suy ra $\beta = \gamma$.

Một cách tương tự, ta cũng có $\widehat{B_2C_1C_2} = \beta$. Từ đó có ba tam giác cân $B_2C_1C_2$, $C_2A_2A_1$ và $A_2B_1B_2$ bằng nhau. Suy ra tam giác $B_2C_2A_2$ là tam giác đều. Như vậy, các đường thẳng $A_1B_2$, $B_1C_2$ và $C_1A_2$ là các đường trung trực các cạnh của tam giác $B_2C_2A_2$ nên chúng đồng quy.

#### Bài 2

*Cho $a_1, a_2, \ldots$ là một dãy số nguyên với vô hạn số hạng dương và vô hạn số hạng âm. Biết rằng với mỗi số nguyên dương $n$, các số $a_1, a_2, \ldots, a_n$ cho $n$ số dư khác nhau trong phép chia cho $n$. Chứng minh rằng mỗi số nguyên xuất hiện đúng một lần trong dãy số này.*

**Lời giải.** Ta có các nhận xét sau:

*Nhận xét 1.* Với $i < j$ thì $a_i \ne a_j$, vì nếu $a_i = a_j$ thì tập hợp $\{a_1, a_2, \ldots, a_j\}$ chỉ cho không quá $j - 1$ số dư khác nhau trong phép chia cho $j$.

*Nhận xét 2.* Nếu $i < j \le n$, thì $|a_i - a_j| \le n - 1$, vì nếu $m = |a_i - a_j| > n - 1$ thì các số $a_1, a_2, \ldots, a_m$ cho ta nhiều nhất là $m - 1$ số dư trong phép chia cho $m$ mà thôi.

*Nhận xét 3.* Với mỗi $n \ge 1$, $\{a_1, a_2, \ldots, a_n\}$ là tập hợp gồm $n$ số nguyên liên tiếp.

*Chứng minh:* Với $n \ge 1$, kí hiệu $i(n)$ và $j(n)$ thứ tự là chỉ số của số lớn nhất và số nhỏ nhất của dãy $a_1, a_2, \ldots, a_n$. Theo nhận xét 1, $n$ số $a_1, a_2, \ldots, a_n$ nhận $n$ giá trị đôi một khác nhau từ $a_{i(n)}$ tới $a_{j(n)}$ tức là $|a_{j(n)} - a_{i(n)}| \ge n - 1$.

Do $|a_{j(n)} - a_{i(n)}| \le n - 1$ theo nhận xét 2, nên có $|a_{j(n)} - a_{i(n)}| = n - 1$ và $\{a_1, a_2, \ldots, a_n\}$ là tập hợp số $\{a_{i(n)}, a_{i(n)} + 1, \ldots, a_{j(n)} = a_{i(n)} + (n - 1)\}$.

Từ nhận xét 1, mỗi số nguyên xuất hiện nhiều nhất một lần trong dãy đã cho. Xét số nguyên $x$ tùy ý. Do dãy đã cho có vô hạn số âm, nên tồn tại $a_i < x$, tương tự do dãy có vô hạn số dương, nên tồn tại $a_j > x$. Với $n \ge \max(i, j)$, dãy $a_1, a_2, \ldots, a_n$ chứa $x$ theo nhận xét 3.

#### Bài 3

*Cho $x, y$ và $z$ là các số thực dương sao cho $xyz \ge 1$. Chứng minh rằng*

$$\frac{x^5 - x^2}{x^5 + y^2 + z^2} + \frac{y^5 - y^2}{y^5 + z^2 + x^2} + \frac{z^5 - z^2}{z^5 + x^2 + y^2} \ge 0.$$

**Lời giải.** Bất đẳng thức (BĐT) cần chứng minh tương đương với:

$$\frac{x^2 + y^2 + z^2}{x^5 + y^2 + z^2} + \frac{x^2 + y^2 + z^2}{x^2 + y^5 + z^2} + \frac{x^2 + y^2 + z^2}{x^2 + y^2 + z^5} \le 3.$$

Sử dụng BĐT Bunhiacôpxki cho các số dương và điều kiện $xyz \ge 1$, ta có

$$(x^5 + y^2 + z^2)(yz + y^2 + z^2) \ge \left(x^{5/2}(yz)^{1/2} + y^2 + z^2\right)^2 \ge (x^2 + y^2 + z^2)^2,$$

nghĩa là

$$\frac{x^2 + y^2 + z^2}{x^5 + y^2 + z^2} \le \frac{yz + y^2 + z^2}{x^2 + y^2 + z^2}.$$

Tương tự:

$$\frac{x^2 + y^2 + z^2}{x^2 + y^5 + z^2} \le \frac{zx + x^2 + z^2}{x^2 + y^2 + z^2}; \qquad \frac{x^2 + y^2 + z^2}{x^2 + y^2 + z^5} \le \frac{yx + y^2 + x^2}{x^2 + y^2 + z^2}.$$

Cộng theo vế các BĐT trên và áp dụng kết quả $xy + yz + zx \le x^2 + y^2 + z^2$, ta có:

$$\frac{x^2 + y^2 + z^2}{x^5 + y^2 + z^2} + \frac{x^2 + y^2 + z^2}{x^2 + y^5 + z^2} + \frac{x^2 + y^2 + z^2}{x^2 + y^2 + z^5} \le 2 + \frac{xy + yz + zx}{x^2 + y^2 + z^2} \le 3 \quad (\text{đpcm}).$$

Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

*(Kì sau đăng tiếp)*
