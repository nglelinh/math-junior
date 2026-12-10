---
layout: thtt_article
title: "Giải các bài toán số 167 (Bài 1/167 – Bài 12/167)"
slug: "03-giai-bai-ky-truoc-167"
section: "Giải bài kỳ trước"
author: "Tòa soạn & Bạn đọc"
issue: 170
month: "11–12"
year: 1989
magazine_pages: "5–10"
lang: vi
permalink: /thtt/170/03-giai-bai-ky-truoc-167/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 170, tr. 5)</figcaption>
</figure>

## Bài 1/167

**Đề bài.** Ghi lên bảng các số $1, 2, 3, \dots, 1987, 1988, 1989$. Sau đó xóa đi một số số và thay vào đó ta ghi số dư của phép chia tổng các số vừa xóa cho $25$. Sau một số lần làm như vậy, trên bảng còn lại hai số. Biết rằng một trong hai số đó là $1964$. Hãy tìm số kia.

*Lời giải.* Gọi số cần tìm là $x$, ta có

$$x + 1964 \equiv \sum_{k=1}^{1989} k \pmod{25}.$$

Mà $1 + 2 + 3 + \dots + 1989 = \dfrac{1990}{2} \times 1989 \equiv 5 \pmod{25}$, và $1964 \equiv 14 \pmod{25}$ nên $x \equiv 16 \pmod{25}$. Theo thuật toán đã cho thì từ bước 2, trên bảng bao giờ cũng có ít nhất một số là số dư của phép chia cho $25$. Hiển nhiên đó không phải là $1964$ mà là $x$, hay $0 \le x \le 24$. Vậy $x = 16$.

*Nhận xét.* Các bạn đều giải đúng và có lí luận chặt chẽ tuy còn chưa gọn.

*Đ. V.*

## Bài 2/167

**Đề bài.** Cho hình thoi $ABCD$. Đường chéo $AC$ và $BD$ cắt nhau ở $O$. Đường trung trực của $AB$ cắt $BD$ và $AC$ lần lượt tại $O_1, O_2$. Biết rằng $O_1B = p,\; O_2A = q$. Tính diện tích hình thoi theo $p$ và $q$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-03-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2/167: Hình thoi ABCD và đường trung trực của AB">
  <figcaption>Hình vẽ Bài 2/167</figcaption>
</figure>

*Lời giải.* Gọi $E$ là trung điểm của $AB$. Từ các cặp tam giác đồng dạng $\triangle AOB \sim \triangle AEO_2$ và $\triangle AOB \sim \triangle O_1EB$ (dễ thấy) ta có:

$$\begin{aligned}
OA &= \frac{AE \cdot AB}{AO_2} = \frac{AB^2}{2q}, \\
OB &= \frac{BE \cdot AB}{BO_1} = \frac{AB^2}{2p}.
\end{aligned}$$

Ta có trong tam giác vuông $AOB$:

$$AB^2 = OA^2 + OB^2 = \frac{AB^4}{4}\left(\frac{1}{p^2} + \frac{1}{q^2}\right).$$

Suy ra $AB^2 = \dfrac{4}{\frac{1}{p^2} + \frac{1}{q^2}} = \dfrac{4p^2q^2}{p^2 + q^2}$.

Do đó

$$S(ABCD) = 2 \cdot OA \cdot OB = 2 \cdot \frac{AB^4}{4pq} = \frac{8p^3q^3}{(p^2 + q^2)^2}.$$

*Nhận xét.* Các bạn đều làm đúng nhưng trình bày còn dài.

*Đ. V.*

## Bài 3/167

**Đề bài.** Cho $a_1 \in \mathbb{R},\; a_{n+1} = a_n(a_n - 1),\; n > 0$. Hỏi rằng với giá trị nào của $a_1$ thì dãy $(a_n)$ hội tụ.

*Lời giải (của bạn Vũ Xuân Hạ, Lam Sơn, Thanh Hóa; Phạm Lực Thắng, $A_0$ ĐHTH Hà Nội).*

1) Nếu $a_1 > 2$ thì $a_1 < a_2 < \dots$ do đó nếu tồn tại $\lim a_n = \alpha < \infty$ thì $\alpha = \alpha(\alpha - 1)$. Suy ra $\alpha = 0$ hoặc $\alpha = 2$. Mâu thuẫn.

2) Nếu $a_1 < -1$ thì $a_2 > 2$. Suy ra $\lim a_n = \infty$.

3) Nếu $0 \le a_1 \le 1$. Khi đó:

$$\begin{aligned}
a_{2n+1} &= a_{2n-1}(a_{2n-1} - 1)\bigl(a_{2n-1}(a_{2n-1} - 1) - 1\bigr) \tag{1} \\
\iff a_{2n+1} - a_{2n-1} &= a_{2n-1}^3(a_{2n-1} - 2). \tag{2}
\end{aligned}$$

Từ hệ thức (1) và (2) bằng qui nạp dễ dàng suy ra $(a_{2n+1})$ là dãy giảm và $0 \le a_{2n+1} \le 1$ với mọi $n$. Do đó tồn tại giới hạn $\alpha = \lim_{n \to \infty} a_{2n+1},\; 0 \le \alpha \le 1$. Từ (2) suy ra

$$\alpha^3(\alpha - 2) = 0 \implies \alpha = 0.$$

Tương tự tồn tại $\lim_{n \to \infty} a_{2n} = 0$. Vậy tồn tại $\lim_{n \to \infty} a_n = 0$.

4) Nếu $1 < a_1 < 2$. Khi đó sẽ tồn tại một chỉ số $n_0$ để cho $a_{n_0} \le 1$. Thật vậy, nếu $a_n > 1\; \forall n$ thì ta có $1 < a_{n+1} < a_n < 2$ với mọi $n$. Vậy tồn tại $\lim_{n \to \infty} a_n = \alpha,\; 1 \le \alpha < 2$. Song từ hệ thức $\alpha = \alpha(\alpha - 1)$ suy ra $\alpha = 0$ hoặc $\alpha = 2$. Mâu thuẫn. Vậy ta trở về trường hợp 3): Dãy $a_n$ có giới hạn $\lim a_n = 0$.

5) Nếu $a_1 = 2$ thì $a_n = 2\; \forall n$. Vậy $\lim a_n = 2$.

6) Nếu $-1 \le a_1 < 0$ thì $0 < a_2 \le 2$. Theo trường hợp 3) và 4) $\lim a_n$ tồn tại.

**Kết luận:** Dãy $\{a_n\}$ hội tụ khi và chỉ khi $a_1 \in [-1, 2]$:

- $\lim a_n = 0$ nếu $a_1 \in (-1, 2)$,
- $\lim a_n = 2$ nếu $a_1 = -1$ hoặc $2$.

*Nhận xét.* Ít bạn tham gia giải bài này. Một số bạn có lời giải không chính xác hoặc không đúng.

*Đ. H. T.*

## Bài 4/167

**Đề bài.** Cho $k$ là số tự nhiên. Đặt $S_k = x^k + y^k + z^k$. Tìm tất cả các cặp số tự nhiên $(m, n)$ để với mọi $x, y, z$ thỏa mãn $x + y + z = 0$ ta có:

$$\frac{S_{m+n}}{m + n} = \frac{S_m}{m} \cdot \frac{S_n}{n}. \tag{1}$$

*Lời giải (Theo Vũ Xuân Hạ, 12T, PTTH Lam Sơn, Thanh Hóa).*

Thay $x = 1,\; y = -1,\; z = 0$ vào (1) ta có:

$$\frac{1 + (-1)^{m+n}}{m + n} = \frac{1 + (-1)^m}{m} \cdot \frac{1 + (-1)^n}{n}. \tag{2}$$

Suy ra $m, n$ không thể cùng lẻ. Xét 3 trường hợp sau:

1) $m, n$ cùng chẵn. Khi đó:

$$(2) \iff \frac{2}{m + n} = \frac{4}{m \cdot n} \iff (m - 2)(n - 2) = 4 \iff m = 4,\; n = 4.$$

Tuy nhiên, với $x = -1,\; y = -1,\; z = 2$ ta có:

$$\frac{S_8}{8} = \frac{2 + 2^8}{8} \ne \left(\frac{2^4 + 2}{4}\right)^2 = \frac{S_4}{4} \times \frac{S_4}{4}.$$

Điều đó chứng tỏ $m, n$ không thể cùng chẵn.

2) $m$ chẵn, $n$ lẻ. Thay $x = y = -1,\; z = 2$ vào (1) ta có

$$0 < \frac{2^{m+n} - 2}{m + n} = \frac{2^m + 2}{m} \cdot \frac{2^n - 2}{n}. \tag{3}$$

Suy ra $n \ge 3$. Mặt khác:

$$(3) \iff m \cdot n\,(2^{m+n} - 2) = (m + n)(2^{m+n} + 2^{n+1} - 2^{m+1} - 4). \tag{4}$$

Do $2^{m+n} + 2^{n+1} - 2^{m+1} - 4 < 2(2^{m+n} - 2)$ nên từ (4) suy ra:

$$m \cdot n < 2(m + n) \iff (m - 2)(n - 2) < 4. \tag{5}$$

Vì $m$ chẵn và $n \ge 3$ nên từ (5) suy ra $m$ chỉ có thể nhận $2$ giá trị $m = 2,\; m = 4$. Với $m = 4$ từ (5) suy ra $n = 3$. Bằng cách thử trực tiếp ta thấy cặp giá trị này không thỏa mãn (3). Do vậy cặp $(4, 3)$ không phải là cặp số cần tìm. Với $m = 2$, từ (4) ta có:

$$2n(2^{n+2} - 2) = (n + 2)(2^{n+2} + 2^{n+1} - 12) \iff n + 3 = (6 - n)\cdot 2^{n-2} \implies n < 6 \implies n = 3,\; n = 5$$

(do $n$ lẻ và $n \ge 3$).

Với $x + y + z = 0\; (*)$ dễ dàng tính được:

$$S_2 = 2(z^2 - xy), \quad S_3 = 3xyz, \quad S_5 = 5xyz(z^2 - xy), \quad S_7 = 7xyz(z^4 - 2xyz^2 + x^2y^2) = 7xyz(z^2 - xy)^2.$$

Từ đó ta thấy:

$$\frac{S_{2+3}}{2 + 3} = \frac{S_2}{2} \cdot \frac{S_3}{3} \qquad \text{và} \qquad \frac{S_{2+5}}{2 + 5} = \frac{S_2}{2} \cdot \frac{S_5}{5}$$

$\forall x, y, z$ thỏa mãn $(*)$. Như vậy $(2, 3)$ và $(2, 5)$ là các cặp số cần tìm.

3) $m$ lẻ, $n$ chẵn. Bằng cách đổi ký hiệu $m$ thành $n$ và $n$ thành $m$ và lặp lại toàn bộ quá trình 2) ta được các cặp số $(2, 3)$ và $(2, 5)$. Đổi ngược lại kí hiệu ta có $(3, 2)$ và $(5, 2)$ là các cặp số cần tìm.

Vậy tất cả các cặp số tự nhiên thỏa mãn bài ra là: $(2, 3),\; (2, 5),\; (3, 2)$ và $(5, 2)$.

*Nhận xét.* Số bạn tham gia giải bài này không nhiều. Một số bạn bỏ sót nghiệm $(2, 5)$ và $(5, 2)$.

*N. K. M.*

## Bài 5/167

**Đề bài.** Tìm nghiệm nguyên dương của phương trình

$$x^{1964} - y^{1989} = 7. \tag{1}$$

*Lời giải (của Ngô Diên Hy, 11T, Lam Sơn, Thanh Hóa).*

Đặt $X = x^{982},\; Y = y^{663}$ thì (1) trở thành

$$X^2 - Y^3 = 7. \tag{2}$$

Ta chứng minh (2) không có nghiệm nguyên dương. Thật vậy, giả sử (2) có nghiệm $X_0, Y_0$ nguyên dương thì:

$$X_0^2 + 1 = Y_0^3 + 8 = (Y_0 + 2)(Y_0^2 - 2Y_0 + 4). \tag{3}$$

Nếu $Y_0$ chẵn, từ (3) thấy $X_0^2 + 1 \;\vdots\; 4 \implies X_0^2 \equiv -1 \pmod{4}$, dễ dàng chứng tỏ điều này không thể xảy ra.

Nếu $Y_0$ lẻ. Xét:

a) $Y_0 \equiv -1 \pmod{4}$. Khi đó $Y_0 + 2 \equiv 1 \pmod{4}$ và $Y_0^2 - 2Y_0 + 4 \equiv -1 \pmod{4}$. Từ (3) suy ra $X_0^2 + 1 \equiv -1 \pmod{4}$ hay $X_0^2 \equiv -2 \pmod{4}$. Điều này không thể xảy ra.

b) $Y_0 \equiv 1 \pmod{4}$. Khi đó $Y_0 + 2 \equiv 3 \pmod{4}$ nên $Y_0 + 2$ có ít nhất một ước nguyên tố $p$ có dạng $4k + 3$. Vậy $X_0^2 + 1 \;\vdots\; p$ hay $X_0^2 \equiv -1 \pmod{p}$; suy ra $(X_0^2)^{2k+1} \equiv -1 \pmod{p}$ hay $X_0^{p-1} \equiv -1 \pmod{p}$. Theo định lý nhỏ Fec-ma $X_0^{p-1} \equiv 1 \pmod{p}$ nên điều này cũng không thể xảy ra.

Vậy phương trình (2) không có nghiệm nguyên dương. Từ đó suy ra phương trình (1) không có nghiệm nguyên dương.

*Nhận xét.* Các bạn Đỗ Nguyên Tín, Nguyễn Tú Anh cũng có lời giải tốt.

*L. T. H.*

## Bài 6/167

**Đề bài.** Giải phương trình:

$$x^6 - 7x^2 + \sqrt{6} = 0.$$

*Lời giải.*

**Cách 1** *(của nhiều bạn)*:

Ta có:

$$\begin{aligned}
x^6 - 7x^2 + \sqrt{6} = 0 &\iff x^2(x^4 - 6) - (x^2 - \sqrt{6}) = 0 \\
&\iff (x^2 - \sqrt{6})(x^4 + x^2\sqrt{6} - 1) = 0 \\
&\iff \left[\begin{array}{l} x^2 - \sqrt{6} = 0 \\ x^4 + x^2\sqrt{6} - 1 = 0 \end{array}\right. \\
&\iff \left[\begin{array}{l} x = \pm\sqrt[4]{6} \\ x = \pm\sqrt{\dfrac{\sqrt{10} - \sqrt{6}}{2}} = \pm\sqrt[4]{4 - \sqrt{15}}. \end{array}\right.
\end{aligned}$$

Vậy phương trình có $4$ nghiệm $x_{1,2} = \pm\sqrt[4]{6}$ và $x_{3,4} = \pm\sqrt[4]{4 - \sqrt{15}}$.

**Cách 2** *(Dựa trên cách giải của Trần Xuân Trường, 11T, PTTH Ngô Sĩ Liên, Bắc Giang, Hà Bắc)*:

Đặt $\sqrt{6} = a$ khi đó phương trình đã cho có dạng $x^6 - (a^2 + 1)x^2 + a = 0$. Giải phương trình này theo $a$ ta được $a_1 = x^2,\; a_2 = (1 - x^4)/x^2$. Vậy phương trình đã cho tương đương với

$$(a - x^2)\left(a - \frac{1 - x^4}{x^2}\right) = 0 \iff \left[\begin{array}{l} x^2 = a \\ x^4 + ax^2 - 1 = 0 \end{array}\right. \quad \text{hay} \quad \left[\begin{array}{l} x^2 = \sqrt{6} \\ x^4 + \sqrt{6}\,x^2 - 1 = 0. \end{array}\right.$$

Ta cũng được $4$ nghiệm như trên.

*Nhận xét.* Đa số các bạn đều giải đúng. Có bạn phải lập bảng biến thiên hoặc dùng phương pháp đồng nhất đa thức nên lời giải dài. Có bạn sai về kiến thức cơ bản, khai căn cả số âm.

*P. T. H.*

## Bài 7/167

**Đề bài.** Cho $f(n)$ là một hàm số xác định trên tập hợp tất cả các số nguyên dương và lấy giá trị trên cùng tập hợp đó. Giả sử rằng $f(f(m) + f(n)) = m + n$ với mọi số nguyên dương $m, n$. Tìm tất cả các giá trị có thể của $f(1988)$.

*Lời giải.*

**Cách 1** *(theo Vũ Xuân Hạ, Lam Sơn, Thanh Hóa và Võ Đức Khánh, TP Hồ Chí Minh)*:

Ký hiệu $\mathbb{Z}^+$ là tập hợp tất cả các số nguyên dương. $\forall m, m' \in \mathbb{Z}^+$ từ $f(m) = f(m')$ ta có $f(f(m) + f(1)) = f(f(m') + f(1))$. Suy ra $m + 1 = m' + 1 \iff m = m'$. Do vậy $\forall k \in \mathbb{Z}^+$ từ $f(f(k + 1) + f(1)) = f(f(k) + f(2))$ (vì cùng bằng $k + 2$) ta có $f(k + 1) + f(1) = f(k) + f(2)$. Suy ra $f(k + 1) - f(k) = f(2) - f(1)$. Do đó $\forall n \ge 2,\; n \in \mathbb{Z}^+$ ta có:

$$\begin{aligned}
f(n) &= \sum_{i=2}^{n} [f(i) - f(i - 1)] + f(1) \\
&= \sum_{i=2}^{n} [f(2) - f(1)] + f(1) \\
&= n[f(2) - f(1)] + [2f(1) - f(2)].
\end{aligned}$$

Hơn nữa, với $n = 1$ ta có: $f(1) = 1 \cdot [f(2) - f(1)] + [2f(1) - f(2)]$.

Như vậy $\forall n \in \mathbb{Z}^+$ ta luôn có: $f(n) = An + B$ với $A = f(2) - f(1)$ và $B = 2f(1) - f(2)$. Suy ra:

$$\begin{aligned}
2 &= f(f(1) + f(1)) = f(2A + 2B) = A(2A + 2B) + B, \tag{1} \\
3 &= f(f(2) + f(1)) = f(3A + 2B) = A(3A + 2B) + B. \tag{2}
\end{aligned}$$

Từ (1) và (2) suy ra: $2(1 - A^2) = B(2A + 1) = 3(1 - A^2) \iff A = 1,\; B = 0$ (do $A, B \in \mathbb{Z}$ và $f(n) \in \mathbb{Z}^+$). Do vậy $f(n) = n,\; \forall n \in \mathbb{Z}^+$. Dễ thấy hàm số này thỏa mãn mọi điều kiện của bài ra. Vậy hàm số đã cho có dạng $f(n) = n,\; \forall n \in \mathbb{Z}^+$ và do đó $f(1988)$ chỉ có duy nhất một giá trị là $1988$.

*Nhận xét.* Nhiều bạn tham gia giải bài. Một số bạn tỏ ra chưa nắm vững khái niệm «hàm số» qua việc các bạn mặc nhiên thừa nhận $f(m) = f(m') \implies m = m'$ như một điều đã cho sẵn trong đề bài. Một số bạn khác tỏ ra chưa nắm vững khái niệm «số nguyên dương» qua việc các bạn đi tính $f(0)$. Các bạn Lưu Thế Khương (Phan Bội Châu, Nghệ Tĩnh), Hoàng Ngọc Sơn (Thái Bình) và Hà Huy Tài (ĐHTH, Hà Nội) có lời giải tốt; tuy nhiên cách giải của các bạn phức tạp hơn cách giải trên của hai bạn Hạ, Khánh và cũng đồng thời là cách giải do Ban giám khảo cuộc thi toán quốc tế năm nay đưa ra. Bạn Đoàn Ngọc Hoàn (Lam Sơn, Thanh Hóa) tìm ra cách giải ngắn gọn và đơn giản hơn như sau:

**Cách 2:** Từ phương trình hàm của đề ra ta có $f(2f(n)) = 2n,\; \forall n \in \mathbb{Z}^+$ (1). Suy ra $f(2f(2f(n))) = 4f(n)$. Mặt khác, cũng theo (1), ta lại có: $f(2f(2f(n))) = f(2 \cdot 2n) = f(4n)$. Do đó $f(4n) = 4f(n),\; \forall n \in \mathbb{Z}^+$ (2). $\forall n \in \mathbb{Z}^+$ từ (1) suy ra: $f(2 \cdot f(4n)) = 8n$. Mặt khác theo (2), ta có: $f(2 \cdot f(4n)) = f(2 \cdot 4f(n)) = 4 \cdot 2f(n) = 8f(n)$. Do vậy $8f(n) = 8n \iff f(n) = n,\; \forall n \in \mathbb{Z}^+$. Dễ thấy hàm số $f(n) = n,\; \forall n \in \mathbb{Z}^+$ thỏa mãn mọi điều kiện của đề ra. Vậy hàm số đã cho có dạng $f(n) = n,\; \forall n \in \mathbb{Z}^+$ và do đó $f(1988)$ chỉ có một giá trị duy nhất là $1988$.

*N. K. M.*

## Bài 8/167

**Đề bài.** Đặt $S_n = \sum_{k=2}^{n} k\cos\dfrac{\pi}{k}$. Tìm $\lim_{n \to \infty} \dfrac{S_n}{n^2}$.

*Lời giải (Dựa trên cách giải của Vũ Dương Thắng, lớp 12T, PTTH Lam Sơn, Thanh Hóa).*

Nhận xét thấy $\cos x \ge 1 - \dfrac{x^2}{2}\; \forall x \in [0, \pi/2]$.

Thật vậy: xét hàm số $f(x) = \cos x + \dfrac{x^2}{2} - 1$, có $f'(x) = x - \sin x$, $f''(x) = 1 - \cos x \ge 0\; \forall x \in [0, \pi/2]$

$$\begin{aligned}
&\implies f'(x) \text{ không giảm trong } [0, \pi/2] \\
&\implies f'(x) \ge f'(0) = 0,\; \forall x \in [0, \pi/2] \\
&\implies f(x) \text{ không giảm trong } [0, \pi/2] \\
&\implies f(x) \ge f(0) = 0 \\
&\implies \cos x \ge 1 - \frac{x^2}{2},\; \forall x \in [0, \pi/2].
\end{aligned}$$

Trở lại bài toán ta có:

$$\begin{aligned}
\sum_{k=2}^{n} k \ge S_n = \sum_{k=2}^{n} k\cos\frac{\pi}{k} &\ge \sum_{k=2}^{n} k\left(1 - \frac{\pi^2}{2k^2}\right) = \sum_{k=2}^{n} k - \frac{\pi^2}{2}\sum_{k=2}^{n} \frac{1}{k} \\
&\ge \frac{(n + 2)(n - 1)}{2} - \frac{\pi^2(n - 1)}{2}.
\end{aligned}$$

Suy ra

$$\frac{(n + 2)(n - 1)}{2} \ge S_n \ge \frac{(n + 2)(n - 1)}{2} - \frac{\pi^2(n - 1)}{2}$$

$$\implies \lim_{n \to \infty} \frac{(n + 2)(n - 1)}{2n^2} \ge \lim_{n \to \infty} \frac{S_n}{n^2} \ge \lim_{n \to \infty} \left[\frac{(n + 2)(n - 1)}{2n^2} - \frac{\pi^2(n - 1)}{2n^2}\right]$$

$$\implies \frac{1}{2} \ge \lim_{n \to \infty} \frac{S_n}{n^2} \ge \frac{1}{2}.$$

Vậy $\lim_{n \to \infty} \dfrac{S_n}{n^2} = \dfrac{1}{2}$.

*Nhận xét.* Đa số các bạn (ngay cả bạn Thắng) đều có điểm không chính xác trong lập luận.

*P. T. H.*

## Bài 9/167

**Đề bài.** Cho tam giác $ABC$. Lấy các điểm $K \in BC,\; L \in AC,\; M \in AB,\; N \in LM,\; R \in MK$ và $F \in KL$. Kí hiệu $E_1, E_2, E_3, E_4, E_5, E_6$ và $E$ tương ứng là diện tích của các tam giác $AMR,\; CKR,\; BKF,\; ALF,\; BNM,\; CLN$ và $ABC$. Chứng minh rằng

$$E \ge 8\,(E_1 E_2 E_3 E_4 E_5 E_6)^{1/6}.$$

*Lời giải (Của các bạn Vũ Xuân Hạ lớp 12T Lam Sơn Thanh Hóa, Phạm Lực Thắng $A_011$ ĐHTH, Đỗ Nguyên Tín 11B Hoài Ân, Bình Định, Võ Đức Khánh 12CT Lê Hồng Phong TP Hồ Chí Minh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-03-bai9.svg' | relative_url }}" alt="Hình vẽ Bài 9/167: Tam giác ABC với các điểm M, K, R">
  <figcaption>Hình vẽ Bài 9/167</figcaption>
</figure>

Ta có:

$$E_1 = S_{AMR} = \frac{MR}{MK} \cdot S_{AMK}. \tag{1}$$

Mặt khác

$$S_{AMK} = \frac{AM}{AB} \cdot S_{ABK} \tag{2}$$

và

$$S_{ABK} = \frac{BK}{BC} \cdot S_{ABC}. \tag{3}$$

Từ (1), (2), (3) suy ra:

$$E_1 = \frac{MR}{MK} \cdot \frac{AM}{AB} \cdot \frac{BK}{BC} \cdot E.$$

Tương tự cho tam giác $RKC$ ta có:

$$S_{RKC} = E_2 = \frac{RK}{MK} \cdot \frac{BM}{AB} \cdot \frac{CK}{BC} \cdot E.$$

Do đó theo bất đẳng thức Cô-sy:

$$E_1 E_2 = E^2 \cdot \frac{MR \cdot RK}{MK^2} \cdot \frac{AM \cdot BM}{AB^2} \cdot \frac{BK \cdot KC}{BC^2} \le E^2 \cdot \frac{1}{4} \cdot \frac{1}{4} \cdot \frac{1}{4} = \frac{E^2}{64}.$$

Tương tự $E_3 E_4 \le E^2 / 64,\; E_5 E_6 \le E^2 / 64$.

Vậy $E_1 E_2 E_3 E_4 E_5 E_6 \le \dfrac{E^6}{64^3} \iff E \ge 8\,(E_1 E_2 E_3 E_4 E_5 E_6)^{1/6}$.

*Nhận xét.* Bài này có nhiều bạn tham gia giải với nhiều cách giải khác nhau.

*Đ. H. T.*

## Bài 10/167

**Đề bài.** Cho $ABC$ là một tam giác tù. Ba đường thẳng $L_A, L_B, L_C$ dựng qua các đỉnh $A, B, C$ như sau: Gọi $H$ là chân đường cao hạ từ đỉnh $A$ xuống cạnh $BC$. Đường tròn đường kính $AH$ cắt các cạnh $AB$ và $AC$ tại $M$ và $N$ tương ứng (ngoài $A$ ra) thì $L_A$ là đường thẳng qua $A$ vuông góc với $MN$. Các đường $L_B, L_C$ được xây dựng một cách tương tự. Chứng minh rằng $L_A, L_B, L_C$ đồng qui.

*Nhận xét 1.* Rất nhiều bạn tham gia giải bài. Một số ít bạn dùng định lý Céva để chứng minh, cho lời giải không đúng. Phần lớn các bạn có chung một ý tưởng là chứng minh $L_A, L_B, L_C$ đồng qui tại tâm $O$ của đường tròn ngoại tiếp $\triangle ABC$. Không ít bạn mắc nhược điểm: Sau khi chứng minh $L_A$ đi qua $O$ đã dùng «Chứng minh tương tự» để trình bày phần chứng minh $L_B, L_C$ cũng đi qua $O$. Các bạn có lời giải hoàn chỉnh: *Nguyễn Ân* (Quốc học Huế); *Nguyễn Tú Anh* và *Lưu Thế Khương* (Phan Bội Châu, Nghệ Tĩnh); *Ngô Diên Hy, Đoàn Ngọc Hoàn, Lê Hữu Thăng* và *Vũ Dương Thắng* (Lam Sơn, Thanh Hóa); *Hoàng Ngọc Sơn* (CT Thái Bình). Cách giải của bạn Khương và bạn Hoàn chặt chẽ và ngắn gọn hơn cả. Dưới đây là lời giải theo phương pháp của bạn Khương.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-03-bai10-h1.svg' | relative_url }}" alt="Hình 1 Bài 10/167: Đường thẳng L_A là đường kính AK của đường tròn ngoại tiếp tam giác tù ABC">
  <figcaption>Hình 1</figcaption>
</figure>

*Lời giải.* Không mất tổng quát, giả sử $\widehat{A} > 90^\circ$. Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Kẻ $Cx \perp AC$. Do $\widehat{AMN}$ và $\widehat{ANM}$ là các góc nhọn nên $L_A$ sẽ cắt $MN$ tại điểm nằm trong đoạn $MN$ và do vậy $L_A$ sẽ cắt $Cx$ tại điểm $K$ ở cùng phía với $B$ so với $AC$ (H. 1). Do $AMHN$ là tứ giác nội tiếp nên $\widehat{MAH} = \widehat{MNH}$. Ta lại có: $\widehat{MNH} = \widehat{CAK}$ (hai góc nhọn có cạnh tương ứng vuông góc). Suy ra $\widehat{MAH} = \widehat{CAK}$. Nhưng $\widehat{MAH} + \widehat{ABC} = 90^\circ$ và $\widehat{CAK} + \widehat{AKC} = 90^\circ$, nên $\widehat{ABC} = \widehat{AKC}$. Suy ra $K$ nằm trên đường tròn ngoại tiếp $\triangle ABC$. Và do $\widehat{ACK} = 90^\circ$ nên $AK$ là đường kính của đường tròn. Do vậy $AK$, và cũng là $L_A$, đi qua $O$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-03-bai10-h2.svg' | relative_url }}" alt="Hình 2 Bài 10/167: Đường thẳng L_B là đường kính BD của đường tròn ngoại tiếp tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Hạ $BI \perp AC$. Gọi $P, Q$ tương ứng là giao của đường tròn đường kính $BI$ với $AB$ và $BC$. Kẻ $Cy \perp BC$. Do $\widehat{A} > 90^\circ$ nên $I$ nằm trên $CA$ kéo dài về phía $A$. Do đó $P$ và $B$ nằm về hai phía của $IQ$. Suy ra $\widehat{BQP} > 90^\circ$ và do vậy $L_B$ cắt $PQ$ tại điểm nằm trên $PQ$ kéo dài về phía $Q$. Suy ra $L_B$ cắt $Cy$ tại $D$ ở khác phía với $A$ so với $BC$ (H. 2). Vì $BIPQ$ là tứ giác nội tiếp nên $\widehat{PBI} = \widehat{PQI}$. Mặt khác $\widehat{PQI} = \widehat{CBD}$ (hai góc nhọn có cạnh tương ứng vuông góc) nên $\widehat{PBI} = \widehat{CBD}$. Mà $\widehat{PBI} + \widehat{BAI} = 90^\circ$ và $\widehat{CBD} + \widehat{BDC} = 90^\circ$ nên $\widehat{BAI} = \widehat{BDC}$. Suy ra $\widehat{BDC} + \widehat{BAC} = 180^\circ$ (vì $\widehat{BAI} + \widehat{BAC} = 180^\circ$). Do vậy $D$ nằm trên đường tròn ngoại tiếp $\triangle ABC$. Và vì $\widehat{BCD} = 90^\circ$ nên $BD$ là đường kính của đường tròn. Như thế $BD$ và cũng là $L_B$ đi qua $O$.

Vì $B$ và $C$ có vai trò như nhau trong bài toán nên nếu gọi $E$ là giao của $L_C$ và $Bz$ ($Bz \perp BC$) thì bằng cách tương tự như đã chứng minh đối với $L_B$ ta cũng sẽ chứng minh được $CE$ là đường kính của đường tròn ngoại tiếp $\triangle ABC$ và do đó $CE$ cũng đồng thời là $L_C$ đi qua $O$.

Vậy $L_A, L_B, L_C$ đồng qui (đpcm).

*Nhận xét 2.* Nhiều bạn có nhận xét đúng là kết luận của bài toán vẫn không thay đổi nếu $ABC$ là tam giác nhọn (Bạn có thể dùng phương pháp của lời giải trên để kiểm tra lại!). Một số bạn sau khi đưa ra nhận xét trên đã kết luận rằng «như vậy kết quả của bài toán đúng cho $\triangle ABC$ bất kỳ»! Bạn nghĩ sao nếu $ABC$ là tam giác vuông?). Một số bạn khác đã giải bài toán trong trường hợp $\triangle ABC$ nhọn và từ đó kết luận rằng đề bài như đã ra là sai! Cả hai kết luận đều là quá vội vã.

*N. K. M.*

## Bài 11/167

**Đề bài.** Cho góc tam diện $Oxyz$ với các góc phẳng ở đỉnh là $\alpha, \beta, \gamma$. $M$ là điểm bất kỳ ở trong góc tam diện. Khoảng cách từ $M$ đến các mặt góc phẳng $\alpha, \beta, \gamma$ tương ứng là $a, b, c$. Chứng minh rằng:

$$OM \ge \frac{a\sin\alpha + b\sin\beta + c\sin\gamma}{2\sqrt{T}},$$

ở đó $T = \sin^2(\alpha/2)\sin^2(\beta/2) + \sin^2(\beta/2)\sin^2(\gamma/2) + \sin^2(\gamma/2)\sin^2(\alpha/2)$.

*Lời giải.* Trên $Ox, Oy, Oz$ lấy $OA = OB = OC = 1$ suy ra

$$V_{OABCM} = V_{OMAB} + V_{OMBC} + V_{OMCA} = \frac{a\sin\alpha}{6} + \frac{b\sin\beta}{6} + \frac{c\sin\gamma}{6}.$$

Mặt khác $V_{OABCM} \le \dfrac{OM \cdot S_{ABC}}{3}$ và $AB = 2\sin(\alpha/2),\; BC = 2\sin(\beta/2),\; CA = 2\sin(\gamma/2)$ rồi áp dụng công thức Hêrông cho $\triangle ABC$ và biến đổi ta có:

$$S_{ABC} = \sqrt{2T - \sin^4(\alpha/2) - \sin^4(\beta/2) - \sin^4(\gamma/2)} \le \sqrt{T}.$$

Vậy $OM \ge \dfrac{a\sin\alpha + b\sin\beta + c\sin\gamma}{2\sqrt{T}}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-03-bai11-h3.svg' | relative_url }}" alt="Hình 3 Bài 11/167: Góc tam diện Oxyz với OA = OB = OC = 1 và điểm M bên trong">
  <figcaption>Hình 3</figcaption>
</figure>

Đẳng thức xảy ra khi và chỉ khi $\alpha = \beta = \gamma$ và $M$ cách đều các mặt.

*Nhận xét.* Tất cả các bạn đều giải theo cách: qua $M$ dựng một mặt phẳng cắt các cạnh của tam diện tại $A, B, C$ sao cho $OA = OB = OC$. Cách giải đó cũng tốt và tự nhiên. Tuy vậy chỉ có các bạn Hạ, Thắng, Tín, Tài, Hy (và hai bạn không ghi tên) là nêu cách dựng mặt phẳng đó và như thế mới được coi là đầy đủ.

*P. T. H.*

## Bài 12/167

**Đề bài.** Cho góc tam diện vuông $Oabc$. Một mặt phẳng cố định cắt các cạnh $Oa, Ob, Oc$ tại các điểm $A, B, C$. Một mặt phẳng khác di động cắt $Oa, Ob, Oc$ tại $A', B', C'$ sao cho $OA \cdot OA' = OB \cdot OB' = OC \cdot OC'$. Tìm quỹ tích trọng tâm tam giác $A'B'C'$.

*Lời giải (của Huỳnh Ngọc Hải, 11/1, Phan Chu Trinh, Đà Nẵng).*

Gọi $G$ là trọng tâm tam giác $A'B'C'$. $M'$ là trung điểm của $B'C'$. Nối $OM'$ cắt $BC$ tại $M$ và gọi là tia $Om$. Nối $OG$ cắt mặt phẳng $(ABC)$ tại $H$ ($\implies H$ nằm trên $AM$) và gọi là tia $Oh$.

Từ $OB \cdot OB' = OC \cdot OC'$ suy ra tứ giác $BCC'B'$ nội tiếp. Do đó

$$\widehat{OB'M'} = \widehat{OCM}. \tag{1}$$

Tam giác $B'OC'$ vuông tại $O$. Suy ra

$$\widehat{OB'M'} = \widehat{B'OM'}. \tag{2}$$

Từ (1) và (2) suy ra $OM \perp BC$ (3). Theo giả thiết $OA \perp (BOC)$, vậy có $BC \perp OA$ (4). Từ (3) và (4) có $AM \perp BC$. Vậy $H$ nằm trên đường cao $AM$ của tam giác $ABC$. Bằng cách chứng minh hoàn toàn tương tự ta cũng có $H$ nằm trên các đường cao qua $B$ và qua $C$ của tam giác $ABC$. Vậy $H$ là trực tâm của tam giác $ABC$ và $Oh \perp (ABC)$. Ta bảo rằng trọng tâm $G$ của $\triangle A'B'C'$ nằm trên tia $Oh$ trong góc tam diện $Oabc$, vuông góc với $(ABC)$ và đi qua trực tâm $H$ của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/170/figures/fig-03-bai12.svg' | relative_url }}" alt="Hình vẽ Bài 12/167: Quỹ tích trọng tâm G trên tia Oh vuông góc với mặt phẳng (ABC)">
  <figcaption>Hình vẽ Bài 12/167</figcaption>
</figure>

**Đảo lại.** Lấy điểm $G' \in Oh$. Kẻ qua $G'$ đường thẳng song song với $Om$, cắt $Oa$ tại $I$. Trên $Om$ lấy điểm $M''$ sao cho $G'I / OM'' = 2/3$. Đường nối $M''G'$ cắt $Oa$ tại $A''$. Ta có $G'M'' / A''M'' = 1/3$. Trong mặt phẳng $(bOc)$ qua $M''$ kẻ đường thẳng cắt $Ob, Oc$ tại $B''$ và $C''$ sao cho $B''M'' = M''C''$. Khi đó $G'$ là trọng tâm của tam giác $A''B''C''$. Vì $M''$ là trung điểm của đường huyền $B''C''$ của tam giác vuông $B''OC''$ nên $\widehat{M''C''O} = \widehat{M''OC''}$ suy ra $\widehat{M''C''O} = \widehat{OBM}$ (vì $Om \perp BC$). Vậy tứ giác $BCC''B''$ nội tiếp nghĩa là có $OB \cdot OB'' = OC \cdot OC''$. Chứng minh một cách hoàn toàn tương tự ta cũng có $OA \cdot OA'' = OB \cdot OB''$. Nghĩa là $G'$ là trọng tâm của tam giác thỏa mãn điều kiện của đầu bài.

Vậy quĩ tích của trọng tâm các tam giác $A'B'C'$ là tia $Oh$ vuông góc với mặt phẳng tam giác $ABC$ tại trực tâm $H$.

*Nhận xét.* Các bạn Đỗ Nguyên Tín, Vũ Xuân Hạ cũng có lời giải tốt.

*L. T. H.*
