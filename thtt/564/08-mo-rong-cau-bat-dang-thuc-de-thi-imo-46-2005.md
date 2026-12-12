---
layout: thtt_article
title: "Mở rộng câu bất đẳng thức trong đề thi IMO lần thứ 46 năm 2005"
slug: "mo-rong-cau-bat-dang-thuc-de-thi-imo-46-2005"
section: "Bạn đọc tìm tòi"
author: "Ngô Văn Thái (Tổ 34, phường Hoàng Diệu, TP. Thái Bình)"
issue: 564
month: 6
year: 2024
magazine_pages: "37–39"
pages: [39, 40, 41]
lang: vi
permalink: /thtt/564/mo-rong-cau-bat-dang-thuc-de-thi-imo-46-2005/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Kỳ thi Toán học Quốc tế IMO lần thứ 46 năm 2005 tại Mexico có bài toán số 3 đẹp, khó như sau:

> *Cho ba số thực dương $a, b, c$ thỏa mãn $abc \ge 1$. Chứng minh rằng*
>
> $$\frac{a^5 - a^2}{a^5 + b^2 + c^2} + \frac{b^5 - b^2}{b^5 + c^2 + a^2} + \frac{c^5 - c^2}{c^5 + a^2 + b^2} \ge 0. \tag{*}$$

Tạp chí TH&TT số 345 tháng 3 năm 2006 đăng bài viết về các hướng mở rộng bất đẳng thức $(*)$ của tác giả *Nairi M. Sedrakyan* sau đây:

> *"Given $a, b, c > 0$ and $abc \ge 1$, prove that:*
>
> *a) $\frac{a^\alpha - a^2}{a^\alpha + b^2 + c^2} + \frac{b^\alpha - b^2}{b^\alpha + c^2 + a^2} + \frac{c^\alpha - c^2}{c^\alpha + a^2 + b^2} \ge 0$, where $2 \le \alpha \le 5$.*
>
> *b) $\frac{a^\alpha - a^2}{a^\alpha + b^2 + c^2} + \frac{b^\alpha - b^2}{b^\alpha + c^2 + a^2} + \frac{c^\alpha - c^2}{c^\alpha + a^2 + b^2} \le 0$, where $-1 \le \alpha \le 2$."*

Dễ thấy câu a) là một mở rộng đẹp của $(*)$, nhưng $\alpha$ chỉ thuộc $[2; 5]$. Còn câu b) không phải là một mở rộng của $(*)$, nó chỉ là câu tương tự với câu a) mà thôi. Bây giờ từ cách giải đẹp bất đẳng thức $(*)$ của *Iurie Boreico*, tôi xin đề xuất thêm một số mở rộng mới, mở rộng tương tự của $(*)$ để bạn đọc tham khảo.

Trước hết ta hãy xem cách giải bất đẳng thức $(*)$ của *Iurie Boreico* (đổi biến thành $x, y, z > 0$ với $xyz \ge 1$). Đặt vế trái của bài toán là $S$. Nhận thấy với $x, y, z > 0$ thì

$$(x^3 - 1)\left[x^3(x^2 + y^2 + z^2) - (x^5 + y^2 + z^2)\right] = (x^3 - 1)^2(y^2 + z^2) \ge 0,$$

hay

$$\frac{x^5 - x^2}{x^5 + y^2 + z^2} \ge \frac{x^3 - 1}{x(x^2 + y^2 + z^2)} = \frac{x^2 - \frac{1}{x}}{x^2 + y^2 + z^2}.$$

Tương tự:

$$\frac{y^5 - y^2}{y^5 + z^2 + x^2} \ge \frac{y^2 - \frac{1}{y}}{x^2 + y^2 + z^2}, \qquad \frac{z^5 - z^2}{z^5 + x^2 + y^2} \ge \frac{z^2 - \frac{1}{z}}{x^2 + y^2 + z^2}.$$

Cộng theo vế các bất đẳng thức này ta được:

$$S \ge \frac{x^2 - \frac{1}{x} + y^2 - \frac{1}{y} + z^2 - \frac{1}{z}}{x^2 + y^2 + z^2} = \frac{x^2 + y^2 + z^2 - \frac{xy + yz + zx}{xyz}}{x^2 + y^2 + z^2}.$$

Do $xyz \ge 1$ suy ra:

$$S \ge \frac{(x^2 + y^2 + z^2) - (xy + yz + zx)}{x^2 + y^2 + z^2} \ge 0. \tag{1}$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$. Bài toán được chứng minh.

Cách giải trên tuy có thiếu tự nhiên một chút, nhưng hết sức ngắn gọn, tường minh, các bạn học sinh THCS đều có thể hiểu được. Bây giờ ta lặp lại cách giải đó sẽ mở rộng và giải được các bài toán sau đây.

---

### Mở rộng 1

Cho $x, y, z > 0$; $r \ge 0$, $2r \le k \le \frac{5}{2}r$, $xyz \ge 1$. Chứng minh rằng

$$\frac{x^k - x^r}{x^k + y^r + z^r} + \frac{y^k - y^r}{y^k + z^r + x^r} + \frac{z^k - z^r}{z^k + x^r + y^r} \ge 0.$$

**Lời giải.** Đặt vế trái của bài toán là $M$. Với giả thiết đã cho thì

$$(x^{k - r} - 1)\left[x^{k - r}(x^r + y^r + z^r) - (x^k + y^r + z^r)\right] = (x^{k - r} - 1)^2(y^r + z^r) \ge 0$$

$$\Leftrightarrow \frac{x^k - x^r}{x^k + y^r + z^r} \ge \frac{x^{k - r} - 1}{x^{k - 2r}(x^r + y^r + z^r)} = \frac{x^r - \frac{1}{x^{k - 2r}}}{x^r + y^r + z^r}.$$

Tương tự:

$$\frac{y^k - y^r}{y^k + z^r + x^r} \ge \frac{y^r - \frac{1}{y^{k - 2r}}}{x^r + y^r + z^r}, \qquad \frac{z^k - z^r}{z^k + x^r + y^r} \ge \frac{z^r - \frac{1}{z^{k - 2r}}}{x^r + y^r + z^r}.$$

Cộng theo vế các bất đẳng thức này ta được:

$$M \ge \frac{x^r - \frac{1}{x^{k - 2r}} + y^r - \frac{1}{y^{k - 2r}} + z^r - \frac{1}{z^{k - 2r}}}{x^r + y^r + z^r} = \frac{x^r + y^r + z^r - \frac{(xy)^{k - 2r} + (yz)^{k - 2r} + (zx)^{k - 2r}}{(xyz)^{k - 2r}}}{x^r + y^r + z^r}.$$

Do $xyz \ge 1$ và $k - 2r \ge 0$ suy ra $(xyz)^{k - 2r} \ge 1$. Khi đó:

$$M \ge \frac{(x^r + y^r + z^r) - \left[(xy)^{k - 2r} + (yz)^{k - 2r} + (zx)^{k - 2r}\right]}{x^r + y^r + z^r}. \tag{2}$$

Vì $(2)$ là bất đẳng thức đối xứng, không mất tính tổng quát giả sử $x \ge y \ge z > 0$, kết hợp với giả thiết $r \ge 0$, $2r \le k \le \frac{5}{2}r$ ta có $5r - 2k \ge 0$ và $2(k - 2r) \ge 0$, nên:

$$x^{5r - 2k} \ge y^{5r - 2k} \ge z^{5r - 2k} > 0, \qquad x^{2(k - 2r)} \ge y^{2(k - 2r)} \ge z^{2(k - 2r)} > 0.$$

Theo bất đẳng thức Chebyshev ta được:

$$x^r + y^r + z^r \ge \frac{1}{3}\left(x^{5r - 2k} + y^{5r - 2k} + z^{5r - 2k}\right)\left(x^{2(k - 2r)} + y^{2(k - 2r)} + z^{2(k - 2r)}\right).$$

Mặt khác $xyz \ge 1$ suy ra $(xyz)^{5r - 2k} \ge 1$. Theo bất đẳng thức Cauchy, ta có:

$$\frac{1}{3}\left(x^{5r - 2k} + y^{5r - 2k} + z^{5r - 2k}\right) \ge \sqrt[3]{(xyz)^{5r - 2k}} \ge 1.$$

Do đó $x^r + y^r + z^r \ge x^{2(k - 2r)} + y^{2(k - 2r)} + z^{2(k - 2r)}$. Vậy:

$$M \ge \frac{x^{2(k - 2r)} + y^{2(k - 2r)} + z^{2(k - 2r)} - \left[(xy)^{k - 2r} + (yz)^{k - 2r} + (zx)^{k - 2r}\right]}{x^r + y^r + z^r}. \tag{3}$$

Áp dụng bất đẳng thức quen thuộc $a^2 + b^2 + c^2 \ge ab + bc + ca$ để đánh giá biểu thức ở vế phải của $(3)$ sẽ được $M \ge 0$. Đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$. Bài toán được chứng minh.

---

### Mở rộng 2

Cho ba số thực dương $x, y, z$ thỏa mãn $xyz \ge 1$ và $\alpha \ge \beta + 3$, $\beta > -1$, $\lambda \in \mathbb{R}$. Chứng minh rằng

$$\frac{x^\alpha - x^\beta}{x^{\beta + \lambda + 1} + y^\lambda + z^\lambda} + \frac{y^\alpha - y^\beta}{y^{\beta + \lambda + 1} + z^\lambda + x^\lambda} + \frac{z^\alpha - z^\beta}{z^{\beta + \lambda + 1} + x^\lambda + y^\lambda} \ge 0.$$

**Lời giải.** Đặt vế trái của bài toán là $P$. Nhận thấy với $x, y, z > 0$, $\alpha \ge \beta + 3$, $\beta > -1$, $\lambda \in \mathbb{R}$ thì:

$$(x^{\alpha - \beta} - 1)\left[x^{\beta + 1}(x^\lambda + y^\lambda + z^\lambda) - (x^{\beta + \lambda + 1} + y^\lambda + z^\lambda)\right] = (x^{\alpha - \beta} - 1)(x^{\beta + 1} - 1)(y^\lambda + z^\lambda) \ge 0$$

$$\Leftrightarrow \frac{x^\alpha - x^\beta}{x^{\beta + \lambda + 1} + y^\lambda + z^\lambda} \ge \frac{x^{\alpha - \beta} - 1}{x(x^\lambda + y^\lambda + z^\lambda)} = \frac{x^{\alpha - \beta - 1} - \frac{1}{x}}{x^\lambda + y^\lambda + z^\lambda}.$$

Tương tự cho $y$ và $z$. Cộng theo vế các bất đẳng thức này ta được:

$$P \ge \frac{(x^{\alpha - \beta - 1} + y^{\alpha - \beta - 1} + z^{\alpha - \beta - 1}) - \frac{xy + yz + zx}{xyz}}{x^\lambda + y^\lambda + z^\lambda}.$$

Do $xyz \ge 1$ suy ra:

$$P \ge \frac{(x^{\alpha - \beta - 1} + y^{\alpha - \beta - 1} + z^{\alpha - \beta - 1}) - (xy + yz + zx)}{x^\lambda + y^\lambda + z^\lambda}. \tag{4}$$

Vì $(4)$ là bất đẳng thức đối xứng, không mất tính tổng quát giả sử $x \ge y \ge z > 0$. Suy ra $x^{\alpha - \beta - 3} \ge y^{\alpha - \beta - 3} \ge z^{\alpha - \beta - 3} > 0$ và $x^2 \ge y^2 \ge z^2 > 0$.

Theo bất đẳng thức Chebyshev ta có:

$$x^{\alpha - \beta - 1} + y^{\alpha - \beta - 1} + z^{\alpha - \beta - 1} \ge \frac{1}{3}\left(x^{\alpha - \beta - 3} + y^{\alpha - \beta - 3} + z^{\alpha - \beta - 3}\right)(x^2 + y^2 + z^2).$$

Mặt khác theo bất đẳng thức Cauchy thì:

$$\frac{1}{3}\left(x^{\alpha - \beta - 3} + y^{\alpha - \beta - 3} + z^{\alpha - \beta - 3}\right) \ge \sqrt[3]{(xyz)^{\alpha - \beta - 3}} \ge 1 \Rightarrow x^{\alpha - \beta - 1} + y^{\alpha - \beta - 1} + z^{\alpha - \beta - 1} \ge x^2 + y^2 + z^2.$$

Vậy

$$P \ge \frac{(x^2 + y^2 + z^2) - (xy + yz + zx)}{x^\lambda + y^\lambda + z^\lambda} \ge 0.$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z = 1$. Bài toán được chứng minh.

---

### Mở rộng tương tự

Cho ba số thực dương $a, b, c$ thỏa mãn $abc \ge 1$ và $\alpha \ge \beta \ge 0$, $\lambda \in \mathbb{R}$. Chứng minh rằng

$$\frac{a^\alpha - a^\beta}{a^{\beta + \lambda} + b^\lambda + c^\lambda} + \frac{b^\alpha - b^\beta}{b^{\beta + \lambda} + c^\lambda + a^\lambda} + \frac{c^\alpha - c^\beta}{c^{\beta + \lambda} + a^\lambda + b^\lambda} \ge 0.$$

**Lời giải.** Đặt vế trái của bài toán là $N$. Dễ thấy với $x, y, z > 0$, $\alpha \ge \beta \ge 0$, $\lambda \in \mathbb{R}$ thì:

$$(x^{\alpha - \beta} - 1)\left[x^\beta(x^\lambda + y^\lambda + z^\lambda) - (x^{\beta + \lambda} + y^\lambda + z^\lambda)\right] = (x^{\alpha - \beta} - 1)(x^\beta - 1)(y^\lambda + z^\lambda) \ge 0,$$

hay

$$\frac{x^\alpha - x^\beta}{x^{\beta + \lambda} + y^\lambda + z^\lambda} \ge \frac{x^{\alpha - \beta} - 1}{x^\lambda + y^\lambda + z^\lambda}. \tag{5}$$

Áp dụng $(5)$ ta được:

$$N \ge \frac{a^{\alpha - \beta} - 1}{a^\lambda + b^\lambda + c^\lambda} + \frac{b^{\alpha - \beta} - 1}{b^\lambda + c^\lambda + a^\lambda} + \frac{c^{\alpha - \beta} - 1}{c^\lambda + a^\lambda + b^\lambda} = \frac{(a^{\alpha - \beta} + b^{\alpha - \beta} + c^{\alpha - \beta}) - 3}{a^\lambda + b^\lambda + c^\lambda}.$$

Mà giả thiết cho $abc \ge 1$, theo BĐT Cauchy thì $a^{\alpha - \beta} + b^{\alpha - \beta} + c^{\alpha - \beta} \ge 3\sqrt[3]{(abc)^{\alpha - \beta}} \ge 3$. Vậy $N \ge \frac{3 - 3}{a^\lambda + b^\lambda + c^\lambda} = 0$.

Đẳng thức xảy ra $\Leftrightarrow a = b = c = 1$ hoặc $\alpha = \beta$. Bài toán được chứng minh.

---

### Bài tập

Trước khi kết thúc bài viết, tác giả xin gửi tới bạn đọc hai bài toán sau để thử sức:

**Bài 1.** Cho $\alpha \ge \beta \ge 0$ và ba số thực dương thỏa mãn $abc \ge 1$. Chứng minh rằng

$$\frac{1}{a^\alpha + b^\beta + c^\beta} + \frac{1}{b^\alpha + c^\beta + a^\beta} + \frac{1}{c^\alpha + a^\beta + b^\beta} \le 1.$$

**Bài 2.** Cho $n$ số thực dương $a_1, a_2, \dots, a_n$ ($n \ge 3$) thỏa mãn $a_1 a_2 \cdots a_n \ge 1$ và $\alpha \ge \beta \ge 0$, $\lambda \in \mathbb{R}$, đặt $S = a_1^\lambda + a_2^\lambda + \dots + a_n^\lambda$. Chứng minh rằng

$$\sum_{i=1}^{n} \frac{a_i^\alpha - a_i^\beta}{a_i^{\beta + \lambda} + S - a_i^\lambda} \ge 0.$$
