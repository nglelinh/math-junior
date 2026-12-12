---
layout: thtt_article
title: "Bổ đề chặn tích cho nhiều biến số"
slug: "09-bo-de-chan-tich-cho-nhieu-bien-so"
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Anh (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 550
month: 4
year: 2023
magazine_pages: "33–42"
pages: "33–42"
lang: vi
permalink: /thtt/550/09-bo-de-chan-tich-cho-nhieu-bien-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Năm 2007 trên Tạp chí *Mathematical Reflections*, tác giả *Võ Quốc Bá Cẩn* có đưa ra một kết quả như sau: *Với $a_1, a_2, \dots, a_n$ là các số thực không âm có tổng là $n$. Khi đó tồn tại $t \in [0; 1]$ sao cho $a_1^2 + a_2^2 + \dots + a_n^2 = n + 2C_n^2 t^2$ và $1 - (n - 1)t \le a_i \le 1 + (n - 1)t$, $\forall i = 1, 2, \dots, n$.*

Đây là kết quả hay và hữu dụng. Đặc biệt, với $n = 3$ kết quả trên còn được đi kèm với kết quả $(1 + t)^2(1 - 2t) \le a_1a_2a_3 \le (1 - t)^2(1 + 2t)$ (thường được gọi là bổ đề chặn tích). Khi đó rất nhiều bài toán BĐT $3$ biến có thể được giải quyết triệt để dù đó là các BĐT khó và chặt. Bài viết này sẽ đề cập đến ba vấn đề: Thứ nhất xây dựng bổ đề chặn tích cho trường hợp nhiều biến (lớn hơn $3$ biến). Tiếp theo là ứng dụng bổ đề chặn tích trong chứng minh BĐT. Bổ đề còn là công cụ hiệu quả trong khâu làm chặt, tìm hằng số tốt cũng như sáng tạo BĐT, đây sẽ là nội dung của phần cuối bài viết. Rất mong nhận được góp ý từ bạn đọc.

### 1. Bổ đề chặn tích cho nhiều biến

**Bổ đề.** *Với $a_1, a_2, \dots, a_n$ là các số thực không âm có tổng là $n$. Khi đó tồn tại $t \in [0; 1]$ sao cho $a_1^2 + a_2^2 + \dots + a_n^2 = n + 2C_n^2 t^2$ và:*

(i) *$1 - (n - 1)t \le a_i \le 1 + (n - 1)t$, $\forall i = 1, 2, \dots, n$.*

(ii) *$(1 + t)^{n-1}[1 - (n - 1)t] \le a_1a_2\dots a_n \le (1 - t)^{n-1}[1 + (n - 1)t]$.*

**Chứng minh.** Theo BĐT Cauchy, ta có:
$$\left(\sum_{i=1}^n a_i^2\right)(1 + 1 + \dots + 1) \ge \left(\sum_{i=1}^n a_i\right)^2 = n^2.$$
Hay nói cách khác $\sum_{i=1}^n a_i^2 \ge n$. Khi đó tồn tại $t \ge 0$ sao cho $\sum_{i=1}^n a_i^2 = n + 2C_n^2 t^2$. Hơn nữa $\sum_{i=1}^n a_i^2 \le \left(\sum_{i=1}^n a_i\right)^2 = n^2$, nên $t$ không vượt quá $1$.

**(i)** Áp dụng BĐT Schwarz ta được:
$$n + 2C_n^2 t^2 = a_1^2 + \sum_{i=2}^n a_i^2 \ge a_1^2 + \frac{\left(\sum_{i=2}^n a_i\right)^2}{n - 1} = a_1^2 + \frac{(n - a_1)^2}{n - 1}.$$
Suy ra $1 - (n - 1)t \le a_1 \le 1 + (n - 1)t$. Tương tự cho các $a_i$ khác, tính chất đầu tiên của bổ đề được chứng minh.

**(ii)** Nếu tồn tại $a_i$ nào đó bằng $0$, giả sử $a_1 = 0$. Khi đó:
$$n + 2C_n^2 t^2 = a_2^2 + a_3^2 + \dots + a_n^2 \ge \frac{1}{n - 1}(a_1 + a_2 + \dots + a_n)^2 = \frac{n^2}{n - 1}.$$
Suy ra $t \ge \dfrac{1}{n - 1}$. Do đó khẳng định của bổ đề là hiển nhiên. Ngược lại, ta xét với $a_i > 0$ với mọi $i$.

Xét hàm đa thức:
$$H(x) = \prod_{i=1}^n (x - a_i) = x^n - nx^{n-1} + \frac{n(n - 1)(1 - t^2)}{2}x^{n-2} + \sum_{i=3}^{n-1} (-1)^i b_i x^{n-i} + (-1)^n P,$$
trong đó $b_i > 0$ và $P = a_1a_2\dots a_n$.

Xét hàm số $f(x) = \dfrac{H(x)}{x}$, lấy đạo hàm hàm $f$ cấp $n - 3$, ta có $f^{(n-3)}(x) = \dfrac{(n - 3)! Q(x)}{x^{n-2}}$, với
$$Q(x) = (n - 2)(n - 1)x^n - 2n(n - 2)x^{n-1} + n(n - 1)(1 - t^2)x^{n-2} - 2P.$$
Để ý rằng $\lim_{x \to 0^+} Q(x) = -2P < 0$ và $\lim_{x \to +\infty} Q(x) = +\infty$. Từ đó ta có bảng biến thiên cho hàm $Q$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/figures/fig-09-1.svg' | relative_url }}" alt="Bảng biến thiên của hàm Q(x)">
</figure>

Vì $H(x) = 0$ có $n$ nghiệm dương nên $f^{(n-3)}$ phải có ít nhất $3$ nghiệm (có thể có trùng). Điều này xảy ra khi và chỉ khi:
$$Q(1 - t) \ge 0 \ge Q(1 + t).$$
Hay nói cách khác:
$$(1 + t)^{n-1}[1 - (n - 1)t] \le P \le (1 - t)^{n-1}[1 + (n - 1)t].$$
Bổ đề được chứng minh.

*Nhận xét.* Với $n = 3$ bổ đề có một chứng minh đơn giản khác là khai thác từ một đẳng thức.

**Hệ quả 1.** *Với $a, b, c \ge 0$, $a + b + c = 3$ thì tồn tại $t \in [0; 1]$ sao cho $a^2 + b^2 + c^2 = 3 + 6t^2$. Khi đó:*
$$1 - 2t \le a, b, c \le 1 + 2t \quad \text{và} \quad (1 + t)^2(1 - 2t) \le abc \le (1 - t)^2(1 + 2t).$$
Hơn nữa, trong cách chứng minh trên với $n = 3$ ta không cần xây dựng hàm $f$ nên kết quả trên vẫn đúng với $a, b, c$ là các số thực có tổng bằng $3$ (và điều kiện $t$ khi đó sẽ là $t \ge 0$).

**Hệ quả 2.** *Với $a, b, c, d \ge 0$, $a + b + c + d = 4$ thì tồn tại $t \in [0; 1]$ sao cho $a^2 + b^2 + c^2 + d^2 = 4 + 12t^2$ và $1 - 3t \le a, b, c, d \le 1 + 3t$ và:*
$$(1 + t)^3(1 - 3t) \le abcd \le (1 - t)^3(1 + 3t).$$

---

### 2. Ứng dụng

Một lưu ý nhỏ khi vận dụng là với các biến là các số dương thì $t \in [0; 1)$.

**Thí dụ 1.** *Với $a, b, c$ là các số thực dương. Chứng minh rằng:*
$$(a + b + c)\!\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 9 + \frac{16(a^3 + b^3 + c^3 - 3abc)}{(a + b + c)^3}.$$

**Lời giải.** Ta chuẩn hóa $a + b + c = 3$. Khi đó tồn tại $t \in [0; 1)$ sao cho $a^2 + b^2 + c^2 = 3 + 6t^2$. BĐT được viết lại là:
$$3\!\left(\frac{3 - 3t^2}{abc}\right) \ge 9 + \frac{16(27t^2)}{27} = 9 + 16t^2.$$
Theo hệ quả 1, ta chỉ cần chứng minh:
$$3\!\left[\frac{3 - 3t^2}{(1 - t)^2(1 + 2t)}\right] \ge 9 + 16t^2.$$
Quy đồng và thu gọn biểu thức, BĐT trên tương đương với $\dfrac{2t^2(4t - 1)^2}{(1 - t)(2t + 1)} \ge 0$. BĐT được chứng minh. Đẳng thức xảy ra khi $t = 0$ hoặc $t = \dfrac{1}{4}$, tức đẳng thức xảy ra khi $a = b = c$ hoặc $a = 2b = 2c$ và các hoán vị của nó.

---

**Thí dụ 2.** *Với $a, b, c$ là các số thực dương. Chứng minh rằng:*
$$\sqrt[3]{\frac{a^3 + b^3 + c^3}{3abc} } + \frac{ab + bc + ca}{a^2 + b^2 + c^2} \ge 2.$$

**Lời giải.** Ta chuẩn hóa $a + b + c = 3$. Khi đó tồn tại $t \in [0; 1)$ sao cho $a^2 + b^2 + c^2 = 3 + 6t^2$. Áp dụng hệ quả 1, BĐT được viết lại là:
$$\sqrt[3]{\frac{9t^2}{abc} + 1} + \frac{1 - t^2}{1 + 2t^2} \ge 2.$$
Như vậy ta chỉ cần chứng minh:
$$\sqrt[3]{\frac{9t^2}{(1 - t)^2(1 + 2t)} + 1} + \frac{1 - t^2}{1 + 2t^2} \ge 2 \Leftrightarrow \sqrt[3]{\frac{9t^2}{(1 - t)^2(1 + 2t)} + 1} \ge \frac{5t^2 + 1}{2t^2 + 1}.$$
Lũy thừa $3$ hai vế, BĐT tương đương với:
$$\left[9t^2 + (1 - t)^2(1 + 2t)\right](2t^2 + 1)^3 \ge (1 - t)^2(1 + 2t)(5t^2 + 1)^3.$$
Thu gọn ta được:
$$9t^4(-26t^5 + 47t^4 - 14t^3 + 20t^2 - 2t + 2) \ge 0.$$
BĐT cuối đúng vì với $\forall t \in [0; 1)$ thì $-26t^5 + 47t^4 - 14t^3 + 20t^2 - 2t + 2 \ge 21t^4 + 6t^2 \ge 0$. Bài toán hoàn tất.

Nếu bạn đọc để ý có thể thấy, hai thí dụ bên trên $abc$ xuất hiện rất thuận lợi để ta áp dụng hệ quả 1. Ngược lại, $abc$ xuất hiện ở nhiều vị trí khác nhau trong BĐT, ta sẽ gặp khó khăn khi sử dụng. Lúc này, một kỹ thuật nhỏ được sử dụng là khảo sát hàm số.

---

**Thí dụ 3.** *Với $a, b, c$ là các số thực dương có tổng bằng $3$. Chứng minh rằng:*
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{75}{9 + 16abc}.$$

**Lời giải.** BĐT được viết lại là $(9 + 16abc)(ab + bc + ca) - 75abc \ge 0$. Khi đó tồn tại $t \in [0; 1)$ sao cho $a^2 + b^2 + c^2 = 3 + 6t^2$. Áp dụng hệ quả 1, BĐT được viết lại là $(9 + 16abc)(3 - 3t^2) - 75abc \ge 0$.

Ta xét hàm số $f(x) = (9 + 16x)(3 - 3t^2) - 75x$ (với $t$ là tham số). Ta có $f'(x) = 16(3 - 3t^2) - 75 < 0$ (vì $t \in [0; 1)$). Do đó $f(abc) \ge f\!\left((1 - t)^2(1 + 2t)\right)$. Vậy nên ta chỉ cần chứng minh:
$$\left[9 + 16(1 - t)^2(1 + 2t)\right](3 - 3t^2) - 75(1 - t)^2(1 + 2t) \ge 0.$$
BĐT trên tương đương với $6t^2(1 - t)(4t - 1)^2 \ge 0$. Chứng minh hoàn tất. Đẳng thức xảy ra không chỉ với $a = b = c = 1$ mà còn xảy ra với $a = b = \dfrac{3}{4}$, $c = \dfrac{3}{2}$ và các hoán vị của nó.

---

**Thí dụ 4.** *Với $a, b, c$ là các số thực không âm sao cho không có hai số nào đồng thời bằng $0$. Chứng minh rằng:*
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} + \frac{16(ab + bc + ca)}{a^2 + b^2 + c^2} \ge 8.$$

**Lời giải.** Ta chuẩn hóa $a + b + c = 3$. Khi đó tồn tại $t \in [0; 1]$ sao cho $a^2 + b^2 + c^2 = 3 + 6t^2$. Áp dụng hệ quả 1, BĐT được viết lại là:
$$\frac{3abc + 9 + 18t^2}{-abc + 9 - 9t^2} + \frac{16(3 - 3t^2)}{3 + 6t^2} \ge 8.$$
Ta thấy rằng hàm số $f(x) = \dfrac{3x + 9 + 18t^2}{-x + 9 - 9t^2}$ (với $t$ là tham số) là hàm số tăng trên khoảng $(-\infty; 9 - 9t^2)$ và $x = abc$, $x = 0$ cùng thuộc khoảng đó. Tất nhiên rằng $abc \ge 0$ nên BĐT sẽ được chứng minh nếu ta chứng minh được rằng:
$$\frac{9 + 18t^2}{9 - 9t^2} + \frac{16(3 - 3t^2)}{3 + 6t^2} \ge 8 \quad \text{hay} \quad \frac{9(2t^2 - 1)^2}{(1 - t^2)(2t^2 + 1)} \ge 0.$$
Đẳng thức xảy ra khi và chỉ khi $a = 0$, $b = kb'$, $c = kc'$ với $k > 0$ và $b', c'$ là hai nghiệm của phương trình $X^2 - 3X + \dfrac{3}{2} = 0$. Bài toán hoàn tất.

*Nhận xét.* Trong hai bài giải bên trên, ta đã sử dụng hai đánh giá $abc \ge 0$ và $abc \ge (1 + t)^2(1 - 2t)$. Có một dấu hiệu để chọn đánh giá hợp lý đó là dựa vào điều kiện để đẳng thức xảy ra. Tuy nhiên trong một số bài toán khác hai đánh giá này cần phải kết hợp với nhau (vì với $t \ge \dfrac{1}{2}$ đánh giá thứ 2 bên trên khá lỏng lẻo và có thể không thể hoàn tất bài toán).

---

**Thí dụ 5.** *Với $a, b, c$ là các số thực không âm thỏa mãn $ab + bc + ca = 3$. Chứng minh rằng:*
$$a^3 + b^3 + c^3 + 7abc \ge 10.$$

**Lời giải.** Ta viết lại BĐT dưới dạng thuần nhất như sau:
$$27(a^3 + b^3 + c^3 + 7abc)^2 \ge 100(ab + bc + ca)^3.$$
Đến đây ta có thể chuẩn hóa lại $a + b + c = 3$. Khi đó tồn tại $t \in [0; 1]$ sao cho $a^2 + b^2 + c^2 = 3 + 6t^2$. Theo hệ quả 1, BĐT được viết lại là:
$$27(27t^2 + 10abc)^2 \ge 100(3 - 3t^2)^3.$$
Ta có hai trường hợp sau:

- TH1: Với $t \ge \dfrac{1}{2}$, BĐT đúng vì:
$$27(27t^2 + 10abc)^2 \ge \frac{27^3}{16} > \frac{18225}{16} = 100\!\left(3 - \frac{3}{4}\right)^3 \ge 100(3 - 3t^2)^3.$$
- TH2: Với $t < \dfrac{1}{2}$, ta cần chứng minh:
$$27\left[27t^2 + 10(1 + t)^2(1 - 2t)\right]^2 \ge 100(3 - 3t^2)^3$$
hay $27t^2(4 - 5t)(60 - 100t^3 - 104t^2 - 25t) \ge 0$. BĐT cuối đúng vì $100t^3 + 104t^2 + 25t < \dfrac{100}{8} + \dfrac{104}{4} + \dfrac{25}{2} = 51$.

Bài toán hoàn tất. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

---

**Thí dụ 6 (Chọn đội dự thi VMO 2022 – Kiên Giang).** *Với $a, b, c$ là các số thực không âm thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng:*
$$3 - 5(ab + bc + ca) + 6abc(a + b + c) \ge 0.$$

**Lời giải.** Trước tiên ta thuần nhất hóa BĐT như sau:
$$3(a^2 + b^2 + c^2)^2 - 5(ab + bc + ca)(a^2 + b^2 + c^2) + 6abc(a + b + c) \ge 0.$$
Ta chuẩn hóa $a + b + c = 3$. Khi đó tồn tại $t \in [0; 1]$ sao cho $a^2 + b^2 + c^2 = 3 + 6t^2$. Áp dụng hệ quả 1, BĐT trên được viết lại là:
$$3(3 + 6t^2)^2 - 5(3 - 3t^2)(3 + 6t^2) + 18abc \ge 0, \quad \text{hay} \quad 18abc \ge 18 - 198t^4 - 63t^2.$$
Cũng theo hệ quả 1, BĐT trên sẽ được chứng minh nếu ta chứng minh được rằng:
$$18(1 + t)^2(1 - 2t) \ge 18 - 198t^4 - 63t^2 \Leftrightarrow 9t^2(22t^2 - 4t + 1) \ge 0.$$
BĐT cuối là đúng, bài toán hoàn tất.

*Nhận xét.* Hoàn toàn tương tự ta có lời giải cho bài toán sau:

**(Việt Nam TST 2021).** *Với các số thực không âm $a, b, c$ thỏa mãn $2(a^2 + b^2 + c^2) + 3(ab + bc + ca) = 5(a + b + c)$. Chứng minh rằng:*
$$4(a^2 + b^2 + c^2) + 2(ab + bc + ca) + 7abc \le 25.$$

Tiếp theo ta đến với các BĐT nhiều biến hơn.

---

**Thí dụ 7.** *Với $a, b, c, d$ là các số thực không âm. Chứng minh rằng:*
$$\frac{(ab + bc + cd + da + ac + bd)(a + b + c + d)}{4} \ge 3\sqrt{(a^2 + b^2 + c^2 + d^2)abcd}.$$

**Lời giải.** Nếu ít nhất một trong bốn số $a, b, c, d$ bằng $0$ thì BĐT là hiển nhiên. Ngược lại ta chuẩn hóa $a + b + c + d = 4$. Áp dụng hệ quả 2, BĐT được viết lại là:
$$6 - 6t^2 \ge 3\sqrt{(4 + 12t^2)abcd}.$$
Khi đó ta chỉ cần chứng minh:
$$6 - 6t^2 \ge 3\sqrt{(4 + 12t^2)(1 - t)^3(1 + 3t)}.$$
Bình phương hai vế và thu gọn, BĐT trên tương đương với $4t^2(3t - 1)^2(t - 1)^2 \ge 0$. BĐT được chứng minh.

---

**Thí dụ 8.** *Với $a_1, a_2, \dots, a_n$ là các số không âm có tổng bằng $n$. Chứng minh rằng:*
$$\sqrt{(n - 1)\!\left(\frac{a_1^2 + a_2^2 + \dots + a_n^2}{n}\right)} + (\sqrt{n} - \sqrt{n - 1})a_1a_2\dots a_n \ge \sqrt{n}.$$

**Lời giải.** Theo bổ đề, tồn tại $t \in [0; 1]$ sao cho $a_1^2 + a_2^2 + \dots + a_n^2 = n + 2C_n^2 t^2$ và $(1 + t)^{n-1}[1 - (n - 1)t] \le a_1a_2\dots a_n \le (1 - t)^{n-1}[1 + (n - 1)t]$.

- TH1: Với $t \ge \dfrac{1}{n - 1}$, ta chỉ cần chứng minh $\sqrt{(n - 1)[1 + (n - 1)t^2]} \ge \sqrt{n}$ hay $t \ge \dfrac{1}{n - 1}$. Vậy BĐT là đúng.
- TH2: Với $0 \le t < \dfrac{1}{n - 1}$, ta chỉ cần chứng minh:
$$(\sqrt{n} - \sqrt{n - 1})(1 + t)^{n-1}[1 - (n - 1)t] \ge \sqrt{n} - \sqrt{(n - 1)[1 + (n - 1)t^2]},$$
hay
$$(\sqrt{n} - \sqrt{n - 1})(1 + t)^{n-1} \ge \frac{1 + (n - 1)t}{\sqrt{(n - 1)[1 + (n - 1)t^2]} + \sqrt{n} }.$$
Xét hàm số $f(t) = (\sqrt{n} - \sqrt{n - 1})(1 + t)^{n-1}\!\left(\sqrt{(n - 1)[1 + (n - 1)t^2]} + \sqrt{n}\right) - 1 - (n - 1)t$. Ta có:
$$\begin{aligned}
f''(t) &= (\sqrt{n} - \sqrt{n - 1})(n - 2)(n - 1)\!\left(\sqrt{(n - 1)[1 + (n - 1)t^2]} + \sqrt{n}\right)(t + 1)^{n-3} \\
&\quad + \frac{2(\sqrt{n} - \sqrt{n - 1})(n - 1)^3 t(t + 1)^{n-2} }{\sqrt{(n - 1)[(n - 1)t^2 + 1]} } + \frac{(\sqrt{n} - \sqrt{n - 1})(n - 1)^2(t + 1)^{n-1} }{((n - 1)t^2 + 1)\sqrt{(n - 1)[(n - 1)t^2 + 1]} } \ge 0,
\end{aligned}$$
tức là $f''(t) \ge 0$ với mọi $t \in \left[0; \dfrac{1}{n - 1}\right)$. Suy ra $f'(t) \ge f'(0) = 0$. Điều này dẫn đến $f(t) \ge f(0) = 0$. Phép chứng minh hoàn tất.

---

**Thí dụ 9.** *Với $a, b, c, d$ là bốn số thực dương có tổng bằng $4$. Chứng minh rằng:*
$$4\!\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d}\right) \ge 4 + 3(a^2 + b^2 + c^2 + d^2).$$

**Lời giải.** Theo bổ đề thì tồn tại $t \in [0; 1)$ sao cho $a^2 + b^2 + c^2 + d^2 = 4 + 12t^2$ và $1 - 3t \le a, b, c, d \le 1 + 3t$. Với $t = 0$ tức $a = b = c = d = 1$, BĐT đúng. Với $0 < t < 1$, BĐT được viết lại:
$$4\sum_{\text{cyc}} \left(\frac{1}{a} - \frac{1}{1 + 3t}\right) \ge 4 + 3(4 + 12t^2) - \frac{16}{1 + 3t} \quad \text{hay} \quad \frac{4}{1 + 3t}\sum_{\text{cyc}} \frac{1 + 3t - a}{a} \ge \frac{12t(9t^2 + 3t + 4)}{3t + 1}.$$
Theo BĐT Schwarz, ta có:
$$\sum_{\text{cyc}} \frac{1 + 3t - a}{a} = \sum_{\text{cyc}} \frac{(1 + 3t - a)^2}{a(1 + 3t - a)} \ge \frac{144t^2}{4(1 + 3t) - 4 - 12t^2} = \frac{144t^2}{12t - 12t^2} = \frac{12t}{1 - t}.$$
Do đó, ta cần chứng minh:
$$\frac{12t}{1 - t} \cdot \frac{4}{1 + 3t} \ge \frac{12t(9t^2 + 3t + 4)}{3t + 1} \Leftrightarrow \frac{12t^2(3t - 1)^2}{(1 - t)(3t + 1)} \ge 0.$$
Bài toán hoàn tất.

#### Một số bài toán tương tự để bạn đọc tự luyện

1) **(Iran MO năm 1996).** Với $a, b, c$ là các số thực không âm sao cho không có hai số nào đồng thời bằng $0$. Chứng minh rằng:
$$(ab + bc + ca)\!\left[\frac{1}{(a + b)^2} + \frac{1}{(b + c)^2} + \frac{1}{(c + a)^2}\right] \ge \frac{9}{4}.$$

2) **(Chọn đội tuyển trường AMS – 2021).** Với $a, b, c > 0$, $a + b + c = 3$. Chứng minh rằng:
$$\frac{2}{3 + ab + bc + ca} + \frac{\sqrt{abc} }{6} + \sqrt[3]{\frac{abc}{(1 + a)(1 + b)(1 + c)} } \le 1.$$

3) **(Vasile Cîrtoaje).** Với $a, b, c$ là các số thực. Chứng minh rằng:
$$(a^2 + b^2 + c^2)^3 \ge (a + b + c)(ab + bc + ca)(a^3 + b^3 + c^3).$$

4) **(PTNK – 2021).** Với $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng:
$$a^{4n} + b^{4n} + c^{4n} + a^nb^n + b^nc^n + c^na^n \ge 6, \quad \forall n \in \mathbb{N}.$$

5) Với $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng:
$$a^{4n} + b^{4n} + c^{4n} + \left(\sqrt[3]{a^nb^nc^n}\right)^2(a^nb^n + b^nc^n + c^na^n) \ge 6, \quad \forall n \in \mathbb{R}, n \ge 2.$$

6) Với $a, b, c$ là các số thực dương. Chứng minh rằng:
$$\sqrt[6]{\frac{a^3 + b^3 + c^3}{3abc} } + \sqrt{\frac{ab + bc + ca}{a^2 + b^2 + c^2} } \ge 2.$$

7) **(AoPs).** Với $a, b, c$ là các số thực không âm sao cho không có hai số nào đồng thời bằng $0$ và $a + b + c = 3$. Chứng minh rằng:
$$\frac{1}{b + c} + \frac{1}{c + a} + \frac{1}{a + b} + \frac{12}{9 - abc} \ge 3.$$

8) Với $a_1, a_2, \dots, a_n$ là các số không âm có tổng bằng $n$. Chứng minh rằng:
$$(n - 1)(a_1^2 + a_2^2 + \dots + a_n^2) + na_1a_2\dots a_n \ge n^2.$$

9) Với $a_1, a_2, \dots, a_n$ ($n \in \mathbb{N}, n \ge 4$) là các số thực thỏa mãn $\sum_{i=1}^n a_i = \dfrac{n(n - 1)}{n - 2}$ và $\sum_{i=1}^n a_i^2 = \dfrac{n^2(n - 1)}{(n - 2)^2}$. Chứng minh rằng $a_1a_2\dots a_n \le \dfrac{2(n - 1)}{n - 2}$.

10) Với $k > -1$ và $a, b, c$ là các số thực không âm có tổng bằng $3$. Chứng minh rằng:
$$\frac{(3 + ka)(3 + kb)(3 + kc)}{(3 - a)(3 - b)(3 - c)} \ge \min\!\left\{\frac{1}{8}(k + 3)^3, (k + 2)^2\right\}.$$

---

### 3. Một số hướng khai thác bổ đề

#### a) Sử dụng bổ đề làm chặt BĐT

Với $a, b, c \ge 0$ có tổng bằng $3$ thì theo hệ quả 1, $\exists t \in [0; 1]$ sao cho $ab + bc + ca = 3 - 3t^2$ và $(1 + t)^2(1 - 2t) \le abc \le (1 - t)^2(1 + 2t)$. Khi đó $a^3 + b^3 + c^3 - 3abc = 27t^2$. Ta sẽ chọn một BĐT cơ bản, chẳng hạn với $a, b, c \ge 0$ sao cho $ab + bc + ca > 0$:
$$\frac{(a^2 + b^2 + c^2)(a + b + c)^2}{(ab + bc + ca)^2} \ge 3.$$
BĐT trên được viết lại là $\dfrac{3 + 6t^2}{(1 - t^2)^2} \ge 3$. Bây giờ ta tiến hành làm chặt, thêm vào vế phải một lượng $\dfrac{k(a^3 + b^3 + c^3 - 3abc)}{(a + b + c)^3} = kt^2$:
$$\frac{3 + 6t^2}{(1 - t^2)^2} \ge 3 + kt^2.$$
Với $t \in (0; 1)$, ta cần $\dfrac{3(4 - t^2)}{(t^2 - 1)^2} \ge k$. Cho $t \to 0^+$ ta được $k \le 12$. Kiểm tra lại thấy đúng với $k = 12$, ta thu được bài toán:
$$\frac{(a^2 + b^2 + c^2)(a + b + c)^2}{(ab + bc + ca)^2} \ge 3 + \frac{12(a^3 + b^3 + c^3 - 3abc)}{(a + b + c)^3}.$$

Tương tự, với $a, b, c \ge 0$ không có hai số nào đồng thời bằng $0$, ta có các BĐT làm chặt sau:
- a) $\dfrac{(a + b + c)^2}{ab + bc + ca} \ge 3 + \dfrac{3(a^3 + b^3 + c^3 - 3abc)}{(a + b + c)^3}$.
- b) Với $a, b, c > 0$: $(a + b + c)\!\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9 + \dfrac{16(a^3 + b^3 + c^3 - 3abc)}{(a + b + c)^3}$.
- c) $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2} + \dfrac{2(a^3 + b^3 + c^3 - 3abc)}{(a + b + c)^3}$.
- d) $\dfrac{2}{a + b} + \dfrac{2}{b + c} + \dfrac{2}{c + a} \ge \dfrac{9}{a + b + c} + \dfrac{2(\sqrt{3} - 1)(a^3 + b^3 + c^3 - 3abc)}{(a^2 + b^2 + c^2)(a + b + c)^2}$.
- e) $\dfrac{24(a^3 + b^3 + c^3)}{(a + b)(b + c)(c + a)} + \dfrac{168(ab + bc + ca)}{(a + b + c)^2} \ge 65 + \dfrac{(18\sqrt{3} - 29)(a^3 + b^3 + c^3 - 3abc)}{(a + b + c)^3}$.

#### b) Tìm hằng số tốt

**Thí dụ 10.** *Với $a, b, c$ là các số thực không âm. Tìm số thực dương $k$ nhỏ nhất sao cho BĐT sau đây là đúng:*
$$(1 + k)\cdot\frac{a + b + c}{3} \ge \sqrt{\frac{a^2 + b^2 + c^2}{3} } + k\sqrt[3]{abc}.$$

**Lời giải.** Với $a = b = c = 0$ BĐT luôn đúng với mọi $k$. Xét $a + b + c > 0$, chuẩn hóa $a + b + c = 3$. Theo hệ quả 1, BĐT viết lại là $k + 1 \ge \sqrt{1 + 2t^2} + k\sqrt[3]{abc}$. Điều kiện đủ của $k$ là:
$$k + 1 \ge \sqrt{1 + 2t^2} + k\sqrt[3]{(1 - t)^2(1 + 2t)}.$$
Với $t \in (0; 1]$, ta cần $k \ge \dfrac{\sqrt{1 + 2t^2} - 1}{1 - \sqrt[3]{(1 - t)^2(1 + 2t)} }$. Bằng khảo sát hàm số, ta thu được:
$$\max_{0 < t \le 1} \frac{\sqrt{1 + 2t^2} - 1}{1 - \sqrt[3]{(1 - t)^2(1 + 2t)} } = \frac{1}{11}(7 + 3\sqrt{3}).$$
Đẳng thức xảy ra khi và chỉ khi $t = \dfrac{18\sqrt{3} - 7}{71}$, tương ứng với $a = \dfrac{1}{4}(5 + 3\sqrt{3})b = \dfrac{1}{4}(5 + 3\sqrt{3})c$. Thay $a = \dfrac{1}{4}(5 + 3\sqrt{3})$, $b = c = 1$ vào BĐT đề bài, ta cũng thu được điều kiện cần $k \ge \dfrac{1}{11}(7 + 3\sqrt{3})$. Vậy $k_{\min} = \dfrac{1}{11}(7 + 3\sqrt{3})$.

---

**Thí dụ 11 (Làm chặt đề Kiên Giang).** *Với $a, b, c$ là các số thực không âm thỏa mãn $a^2 + b^2 + c^2 = 1$. Tìm số thực $k$ nhỏ nhất để BĐT sau luôn đúng:*
$$k - 5(ab + bc + ca) + 3(5 - k)abc(a + b + c) \ge 0.$$

**Lời giải.** Thuần nhất hóa BĐT:
$$k(a^2 + b^2 + c^2)^2 - 5(ab + bc + ca)(a^2 + b^2 + c^2) + 3(a + b + c)(5 - k)abc \ge 0 \quad (*).$$
Chuẩn hóa $a + b + c = 3$, áp dụng hệ quả 1, BĐT trở thành:
$$k(3 + 6t^2)^2 - 5(3 - 3t^2)(3 + 6t^2) + 9(5 - k)abc \ge 0 \quad (**).$$
Với $t \in (0; 1]$, viết lại thành $k \ge \dfrac{-45abc + 5(3 - 3t^2)(3 + 6t^2)}{-9abc + (3 + 6t^2)^2}$. Vì hàm $f(x) = \dfrac{-45x + 5(3 - 3t^2)(3 + 6t^2)}{-9x + (3 + 6t^2)^2}$ giảm trên $(-\infty; 1)$:
- Với $t \ge \dfrac{1}{2}$: vế phải $\le \dfrac{5(3 - 3t^2)}{3 + 6t^2} \le \dfrac{5}{2}$.
- Với $0 < t < \dfrac{1}{2}$: thay $abc \ge (1 + t)^2(1 - 2t)$, vế phải $\le \dfrac{10(-t^2 + t + 2)}{4t^2 + 2t + 7} \le \dfrac{5\sqrt{3}}{3}$ (đạt được khi $t = \dfrac{3\sqrt{3} - 5}{2}$).

Kiểm tra điều kiện cần bằng cách thay $a = \sqrt{3} - 1, b = c = 1$ vào $(*)$: $-6(4\sqrt{3} - 7)k - 70\sqrt{3} + 120 \ge 0 \Leftrightarrow k \ge \dfrac{5\sqrt{3}}{3}$. Vậy $k_{\min} = \dfrac{5\sqrt{3}}{3}$.

#### Một số bài toán tương tự (Tìm hằng số tốt)

*Với $a, b, c$ là các số thực không âm sao cho không có hai số nào đồng thời bằng $0$:*

1) Tìm số thực dương $k$ lớn nhất sao cho $\sqrt{\dfrac{a^2 + b^2 + c^2}{3} } + k\sqrt[3]{abc} \ge (k + 1)\dfrac{a + b + c}{3}$. *(Gợi ý: $k_{\max} = \dfrac{\sqrt{6}}{2} - 1$.)*

2) Tìm số thực dương $k$ lớn nhất sao cho $\dfrac{a^3 + b^3 + c^3}{(a + b)(b + c)(c + a)} + \dfrac{k(ab + bc + ca)}{(a + b + c)^2} \ge \dfrac{3}{8} + \dfrac{k}{3}$. *(Gợi ý: $k_{\max} = \dfrac{9(3 + 2\sqrt{3})}{8}$.)*

3) Tìm số thực dương $k$ nhỏ nhất sao cho $\dfrac{8abc}{(a + b)(b + c)(c + a)} + \dfrac{k(a^2 + b^2 + c^2)}{(a + b + c)^2} \ge 1 + \dfrac{k}{3}$. *(Gợi ý: $k_{\min} = \dfrac{27}{8}$.)*

4) Tìm số thực dương $k$ lớn nhất sao cho $\dfrac{a^2 + b^2 + c^2}{ab + bc + ca} + k \ge \dfrac{2}{3}(1 + k)\!\left(\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b}\right)$. *(Gợi ý: $k_{\max} = \dfrac{1}{2}$.)*

5) Tìm số thực $k$ lớn nhất sao cho $\sqrt{\dfrac{a^2 + b^2 + c^2}{ab + bc + ca} } + \dfrac{8kabc}{(a + b)(b + c)(c + a)} \ge k + 1$. *(Gợi ý: $k_{\max} = \sqrt{2} - 1$.)*

#### c) Sáng tạo bất đẳng thức

**Thí dụ 12 (Chọn đội dự thi VMO tỉnh Bình Dương năm 2021).** *Với $a, b, c \ge 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm số thực $k$ lớn nhất sao cho BĐT sau đây luôn đúng:*
$$a + b + c + k(1 - abc) \le 3.$$
Sử dụng bổ đề, ta tìm được $k_{\max} = \dfrac{8(3 - \sqrt{6})}{9}$.

Từ giả thiết bài toán ta suy ra $3abc \le 3\sqrt[3]{abc} \le a + b + c \le 3$. Đây là cơ sở để sáng tác các BĐT mới (với $a, b, c \ge 0$, $a^2 + b^2 + c^2 = 3$):

- **Hoán đổi $a + b + c \leftrightarrow abc$:** Tìm $k$ lớn nhất sao cho $abc + k(3 - a - b - c) \le 1$. *(Gợi ý: $k_{\max} = \dfrac{3 + \sqrt{3}}{6}$.)*
- **Hoán đổi $abc \leftrightarrow \sqrt[k]{abc}$ ($k = 2, 3$):** Tìm $k$ lớn nhất sao cho $a + b + c + k(1 - \sqrt{abc}) \le 3$ *(Gợi ý: $k_{\max} = 3 - \sqrt{6}$)* và $a + b + c + k(1 - \sqrt[3]{abc}) \le 3$ *(Gợi ý: $k_{\max} = 3 - \sqrt{6}$)*.
- **Đảo đại lượng lớn – nhỏ:** Tìm $k$ nhỏ nhất sao cho $3 \le a + b + c + k(1 - abc)$. *(Gợi ý: $k_{\min} = 2$.)*
- **So sánh hai đại lượng lớn – nhỏ:** Tìm $k$ lớn nhất sao cho $k[3 - (a + b + c)] \le 1 - abc$ *(Gợi ý: $k_{\max} = \dfrac{3 + \sqrt{3}}{6}$)* và $k[3 - (a + b + c)] \le 1 - \sqrt[3]{abc}$ *(Gợi ý: $k_{\max} = \dfrac{3 - \sqrt{3}}{2}$)*.
- **Ghép "cơ học":** Tìm $k$ lớn nhất sao cho $k[3 - (a + b + c)] \le (1 - abc) + (1 - \sqrt{abc}) + (1 - \sqrt[3]{abc})$.

**Lời kết.** Trên là những ứng dụng cho bổ đề chặn tích. Với trường hợp nhiều hơn $3$ biến đánh giá của bổ đề cho tích chưa hẳn là chặt và tốt nhất. Rất mong nhận được những đánh giá chặt và tốt hơn từ bạn đọc.
