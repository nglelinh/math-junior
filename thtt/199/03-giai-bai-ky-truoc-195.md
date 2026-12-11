---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/195 – Bài T10/195 và L1/195 – L2/195)"
slug: "03-giai-bai-ky-truoc-195"
section: "Giải bài kì trước"
author: "Tố Nguyên, Lê Thống Nhất, Đặng Viễn, Nguyễn Khắc Minh, Nguyễn Văn Mậu, Vũ Kim Thủy, MT, OK"
issue: 199
month: "1"
year: 1994
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/199/03-giai-bai-ky-truoc-195/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/195

*Đề bài:* Cho ba số $x, y, z$ nguyên dương thỏa mãn hệ thức $x^2 + y^2 + z^2 = 1992$. Hỏi số $A = 8^{2x} + 3^{2y} + 1993^{2z}$ có thể là số chính phương không, tại sao?

**Lời giải:** Xét số $A = 8^{2x} + 3^{2y} + 1993^{2z}$ ta thấy:
- $8^{2x} = (9 - 1)^{2x} \equiv 1 \pmod 3$,
- $3^{2y} \equiv 0 \pmod 3$,
- $1993^{2z} = (1992 + 1)^{2z} \equiv 1 \pmod 3$.

Vậy $A \equiv 2 \pmod 3$. $(1)$

Mặt khác ta thấy một số nguyên dương $n$ bao giờ cũng biểu diễn được dưới dạng $n = 3k$ hoặc $n = 3k \pm 1$. Như vậy ta có hoặc $n^2 \equiv 0 \pmod 3$ hoặc $n^2 \equiv 1 \pmod 3$. $(2)$

Từ $(1)$ và $(2)$ ta thấy $A$ không thể là số chính phương.

**Nhận xét:**
1. Rất nhiều bạn có lời giải như trên.
2. Một số bạn chứng tỏ rằng $A \equiv 2 \pmod 4$ và nhận xét rằng một số chính phương bao giờ cũng có hoặc $n^2 \equiv 0 \pmod 4$ hoặc $n^2 \equiv 1 \pmod 4$, từ đó rút ra $A$ không thể là số chính phương.
3. Một số bạn dựa vào điều kiện $x^2 + y^2 + z^2 = 1992$ chứng tỏ rằng chữ số tận cùng của $A$ là $8$ và đi đến kết luận $A$ không thể là số chính phương.
4. Có rất đông học sinh lớp 7–9 từ nhiều trường chuyên, năng khiếu và PTCS trên cả nước (Hà Nội, Hải Hưng, Nghệ An, Hà Bắc, Vĩnh Phú, Thanh Hóa, Hà Tây, Hải Phòng, Thái Bình, Nam Hà, Thừa Thiên Huế, Bình Định, Vĩnh Long...) gửi lời giải tốt.

*Tố Nguyên*

### Bài T2/195

*Đề bài:* Cho $n$ số dương $a_1, a_2, \ldots, a_n$. Chứng minh rằng:
$$\frac{a_1^4}{(a_1 + a_2)(a_1^2 + a_2^2)} + \frac{a_2^4}{(a_2 + a_3)(a_2^2 + a_3^2)} + \cdots + \frac{a_n^4}{(a_n + a_1)(a_n^2 + a_1^2)} \ge \frac{1}{4}\sum_{i=1}^n a_i.$$

**Lời giải** *(của rất nhiều bạn)*: Gọi vế trái của bất đẳng thức là $Q$ và đặt
$$P = \frac{a_2^4}{(a_1 + a_2)(a_1^2 + a_2^2)} + \frac{a_3^4}{(a_2 + a_3)(a_2^2 + a_3^2)} + \cdots + \frac{a_1^4}{(a_n + a_1)(a_n^2 + a_1^2)}$$
thì
$$Q - P = (a_1 - a_2) + (a_2 - a_3) + \cdots + (a_n - a_1) = 0 \Rightarrow Q = P.$$

Do đó (kí hiệu $a_{n+1} = a_1$):
$$Q = \frac{1}{2}(Q + P) = \frac{1}{2}\sum_{i=1}^n \frac{a_i^4 + a_{i+1}^4}{(a_i + a_{i+1})(a_i^2 + a_{i+1}^2)}.$$

Nhưng $2(a_i^2 + a_{i+1}^2) \ge (a_i + a_{i+1})^2$, suy ra
$$2(a_i^2 + a_{i+1}^2)^2 \ge (a_i + a_{i+1})^2(a_i^2 + a_{i+1}^2). \tag{1}$$

Mặt khác:
$$4(a_i^4 + a_{i+1}^4) \ge 2(a_i^2 + a_{i+1}^2)^2. \tag{2}$$

Từ $(1)$ và $(2)$ ta có:
$$4(a_i^4 + a_{i+1}^4) \ge (a_i + a_{i+1})^2(a_i^2 + a_{i+1}^2) \Rightarrow \frac{a_i^4 + a_{i+1}^4}{(a_i + a_{i+1})(a_i^2 + a_{i+1}^2)} \ge \frac{1}{4}(a_i + a_{i+1}).$$

Vì vậy:
$$Q = \frac{1}{2}\sum_{i=1}^n \frac{a_i^4 + a_{i+1}^4}{(a_i + a_{i+1})(a_i^2 + a_{i+1}^2)} \ge \frac{1}{8}\sum_{i=1}^n (a_i + a_{i+1}) = \frac{1}{4}\sum_{i=1}^n a_i \quad (\text{đpcm}).$$

Dấu đẳng thức xảy ra $\Leftrightarrow n$ số bằng nhau.

**Nhận xét:** Hầu hết các bạn gửi lời giải về đều giải đúng (nhiều lời giải tốt đến từ Hà Nội, Quảng Ngãi, Thanh Hóa, Thái Bình...).

Bạn Phạm Ngọc Lan (9 Chuyên Toán – Việt Trì – Vĩnh Phú) xuất phát từ bất đẳng thức khá độc đáo:
$$\frac{a_i^4}{(a_i + a_{i+1})(a_i^2 + a_{i+1}^2)} \ge \frac{1}{2}a_i - \frac{1}{4}a_{i+1}$$
để suy ra điều phải chứng minh. Các bạn Phạm Huy Quang (Thái Bình), Doãn Thế Dũng (Hà Nội) đã cố gắng tổng quát hóa bài toán với lời giải hoàn toàn như bài trên. *(Các bạn khác thử tổng quát bài toán?)*

*Lê Thống Nhất*

### Bài T3/195

*Đề bài:* Cho tam giác đều $ABC$, $M$ là một điểm trong tam giác. Chứng minh rằng:
$$60^\circ < \widehat{MAB} + \widehat{MBC} + \widehat{MCA} < 120^\circ.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-04-t3-195.svg' | relative_url }}" alt="Tam giác đều ABC với điểm M bên trong và các góc A1, A2, B1, B2, C1, C2">
  <figcaption>Hình vẽ Bài T3/195</figcaption>
</figure>

**Lời giải:** Do $M$ nằm trong $\triangle ABC$ nên
$$\widehat{A}_1 + \widehat{A}_2 = \widehat{B}_1 + \widehat{B}_2 = \widehat{C}_1 + \widehat{C}_2 = 60^\circ$$
và $\widehat{C}_1 < 60^\circ$. $(1)$

Không làm mất tính tổng quát, giả sử $\widehat{A}_1 \le \widehat{B}_2$. Như vậy:
$$\widehat{A}_1 + \widehat{B}_1 \le \widehat{B}_2 + \widehat{B}_1 = 60^\circ. \tag{2}$$

Kết hợp $(2)$ với $(1)$, ta có:
$$\widehat{A}_1 + \widehat{B}_1 + \widehat{C}_1 < 120^\circ. \tag{3}$$

Chứng minh tương tự, ta cũng có:
$$\widehat{A}_2 + \widehat{B}_2 + \widehat{C}_2 < 120^\circ. \tag{4}$$

Kết hợp $(4)$ với $(1)$, ta có:
$$\widehat{A}_1 + \widehat{B}_1 + \widehat{C}_1 = 180^\circ - (\widehat{A}_2 + \widehat{B}_2 + \widehat{C}_2) > 60^\circ.$$

Bài toán đã được giải xong.

**Nhận xét:** Có $109$ bạn tham gia giải, trong đó một số bạn là học sinh lớp 10 PTTH, lớp 10 chuyên Tin, chuyên Hóa; các bạn đều giải đúng (tiêu biểu có nhiều học sinh từ Vĩnh Phú, Thanh Hóa, Hải Hưng, Hà Nội, Bình Định, Vĩnh Long, Quảng Ngãi).

*Đặng Viễn*

### Bài T4/195

*Đề bài:* Cho dãy số $\{a_n\}$ xác định theo quy luật sau: $a_1 = 2$, $a_{n+1} = a_n^3 - 3a_n^2 - 3$. Tìm số hạng tổng quát $a_n$.

**Lời giải** *(của nhiều bạn)*: Đặt $b_n = a_n + 1\;\; \forall n \ge 1$, từ dãy $\{a_n\}$ ta có dãy $\{b_n\}$ được xác định bởi: $b_1 = 3$, $b_{n+1} = b_n^3 - 3b_n\;\; \forall n \ge 1$.

Xét phương trình $x^2 - 3x + 1 = 0$. $(1)$ Dễ thấy $(1)$ có hai nghiệm phân biệt $x_1, x_2$ và $x_1 + x_2 = 3$, $x_1 x_2 = 1$. Ta sẽ chứng minh, bằng quy nạp theo $n$, rằng
$$b_n = x_1^{3^{n-1}} + x_2^{3^{n-1}} \quad \forall n \ge 1. \tag{2}$$

Thật vậy, với $n = 1$ hiển nhiên có $(2)$. Giả sử đã có $(2)$ với $n = k$, $k \ge 1$. Khi đó:
$$b_{k+1} = b_k^3 - 3b_k = \left(x_1^{3^{k-1}} + x_2^{3^{k-1}}\right)^3 - 3\left(x_1^{3^{k-1}} + x_2^{3^{k-1}}\right)$$
$$= x_1^{3^k} + x_2^{3^k} + 3(x_1 x_2)^{3^{k-1}}\left(x_1^{3^{k-1}} + x_2^{3^{k-1}}\right) - 3\left(x_1^{3^{k-1}} + x_2^{3^{k-1}}\right) = x_1^{3^k} + x_2^{3^k}$$
(vì $x_1 x_2 = 1$), nghĩa là ta cũng có $(2)$ với $n = k + 1$. Vậy $(2)$ đúng $\forall n \ge 1$.

Từ đó $a_n = x_1^{3^{n-1}} + x_2^{3^{n-1}} - 1$. Dễ thấy $(1)$ có hai nghiệm $x_{1,2} = \dfrac{3 \pm \sqrt{5}}{2}$. Vậy:
$$a_n = \left(\frac{3 - \sqrt{5}}{2}\right)^{3^{n-1}} + \left(\frac{3 + \sqrt{5}}{2}\right)^{3^{n-1}} - 1.$$

**Nhận xét:** Một số bạn học sinh PTCS tham gia giải bài nhưng cho lời giải sai vì chưa hiểu đúng thế nào là số hạng tổng quát của một dãy số. Nhiều học sinh PTTH chuyên (Vĩnh Phú, ĐHSP I Hà Nội, ĐHTH Hà Nội, Lam Sơn – Thanh Hóa, ĐHSP Vinh, Phan Bội Châu – Nghệ An, Đông Hà – Quảng Trị) gửi lời giải tốt.

*Nguyễn Khắc Minh*

### Bài T5/195

*Đề bài:* Giải phương trình:
$$x^2 + x - 1 = x \cdot e^{x^2 - 1} + (x^2 - 1)e^x. \tag{1}$$

**Lời giải** *(của nhiều bạn)*: Ta có:
$$(1) \Leftrightarrow (x^2 - 1)(e^x - 1) + x(e^{x^2 - 1} - 1) = 0. \tag{2}$$

- Xét $x \ne 0; \pm 1$. Khi đó:
$$(2) \Leftrightarrow \frac{e^x - 1}{x} + \frac{e^{x^2 - 1} - 1}{x^2 - 1} = 0. \tag{3}$$

Với $t \ne 0$, xét $f(t) = \dfrac{e^t - 1}{t}$. Có:
- Với $t < 0$ thì $e^t - 1 < 0$ (vì $e > 1$) $\Rightarrow f(t) > 0$.
- Với $t > 0$ thì $e^t - 1 > 0 \Rightarrow f(t) > 0$.

Như vậy $f(t) > 0\;\; \forall t \ne 0$. Từ đó:
$$\frac{e^x - 1}{x} = f(x) > 0 \quad \forall x \ne 0 \qquad \text{và} \qquad \frac{e^{x^2 - 1} - 1}{x^2 - 1} = f(x^2 - 1) > 0 \quad \forall x \ne \pm 1.$$

Suy ra phương trình $(3)$ vô nghiệm, và do đó $(1)$ vô nghiệm trong $\mathbb{R} \setminus \{0; 1; -1\}$.

- Xét $x = 0; \pm 1$. Thay lần lượt các giá trị này vào $(1)$ ta thấy chúng đều thỏa $(1)$.

Vậy phương trình đã cho có tất cả $3$ nghiệm là: $x = 0$; $x = -1$; $x = 1$.

**Nhận xét:**
1. Có rất nhiều bạn gửi lời giải và đa số có lời giải đúng (đặc biệt có cả học sinh lớp 9 PTCS ở Hà Bắc và Hà Nội tham gia giải đúng, bên cạnh đông đảo học sinh PTTH trên cả nước).
2. Các bạn Phan Hoàng Việt và Lê Văn Thông có nhận xét đúng rằng kết quả của bài toán vẫn không thay đổi nếu thay $e$ bởi một số dương $a \ne 1$ bất kì. Hơn thế, các bạn Giang Kiệt Quốc và Ngô Minh Nghĩa đã đưa ra khẳng định đúng sau:
$$\forall a > 0,\; a \ne 1 \text{ ta có: } f(x)\cdot a^{g(x)} + g(x)\cdot a^{f(x)} = f(x) + g(x) \Leftrightarrow f(x)\cdot g(x) = 0.$$

*Nguyễn Khắc Minh*

### Bài T6/195

*Đề bài:* Tìm tất cả các hàm số liên tục $f : [0, 1] \to \mathbb{R}$ thỏa mãn $f(x) \ge 2x f(x^2)\;\; \forall x \in [0, 1]$.

**Lời giải:** Từ giả thiết, thay $x = 0$ và $x = 1$ ta có:
$$f(0) \ge 0,\quad f(1) \le 0. \tag{1}$$

Với $0 < x < \dfrac{1}{2}$ thì bằng phương pháp quy nạp, suy ra:
$$f(x) \ge 2x f(x^2) \ge (2x)^n \cdot x^{2^n - n - 1} f(x^{2^n}) \quad \forall n \ge 1. \tag{2}$$

Vì $0 < 2x < 1$ nên:
$$\lim_{n \to +\infty} \left[(2x)^n \cdot x^{2^n - n - 1} \cdot f(x^{2^n})\right] = 0. \tag{*}$$

Do vậy, từ $(1)$, $(2)$ sẽ có:
$$f(x) \ge 0 \quad \forall x \in \left[0, \frac{1}{2}\right). \tag{3}$$

Mặt khác, với $0 < x < 1$ thì $f(\sqrt{x}) \ge 2\sqrt{x}\, f(x)$, suy ra:
$$f(x) \le \frac{f(\sqrt{x})}{2\sqrt{x}} \le \frac{f\left(x^{\frac{1}{2^n}}\right)}{2^n \cdot x^{1 - \frac{1}{2^n}}}. \tag{4}$$

Vì $\displaystyle \lim_{n \to +\infty} \frac{f\left(x^{\frac{1}{2^n}}\right)}{2^n x^{1 - \frac{1}{2^n}}} = 0$ nên từ $(4)$ suy ra:
$$f(x) \le 0 \quad \forall x \in (0, 1). \tag{5}$$

$(3)$ và $(5)$ kéo theo $f(x) = 0\;\; \forall x \in \left[0, \dfrac{1}{2}\right)$.

Với mỗi $x \in \left[\dfrac{1}{2}, 1\right)$ tồn tại $n \in \mathbb{N}$ để $x^{2^n} < \dfrac{1}{2}$ (chọn $n > \log_2\left(\log_x \dfrac{1}{2}\right)$). Từ $(2)$ ta có:
$$f(x) \ge 2^n x^{2^n - 1} f(x^{2^n}) = 0.$$

Vậy $f(x) \ge 0\;\; \forall x \in \left[\dfrac{1}{2}, 1\right)$. Kết hợp với $(5)$ ta được $f(x) = 0\;\; \forall x \in \left[\dfrac{1}{2}, 1\right)$.

Vậy $f(x) = 0\;\; \forall x \in [0, 1)$. Vì $f(x)$ liên tục trên $[0, 1]$ nên $f(x) = 0\;\; \forall x \in [0, 1]$.

**Nhận xét:**
1. Có rất nhiều bạn gửi lời giải theo cách trên, nhưng lời giải chưa chính xác vì từ $(2)$ đều tìm cách suy ra trực tiếp $f(x) \ge 0\;\; \forall x \in (0, 1)$ trong khi đó đẳng thức $(*)$ chưa thiết lập một cách chặt chẽ cho mọi $x \in (0, 1)$.
2. Một số bạn đã biết sử dụng nguyên hàm để giải (tập thể học sinh ở Lam Sơn, Hùng Vương, Phan Bội Châu,...):

Gọi $F(x)$ là nguyên hàm của $f(x)$ ($F'(x) = f(x)$) và đặt $g(x) = F(x) - F(x^2)$ thì $g(0) = g(1) = 0$ và
$$g'(x) = F'(x) - 2x F'(x^2) = f(x) - 2x f(x^2) \ge 0.$$

Suy ra $g(x)$ là hàm không giảm trong $[0, 1]$. Vậy $g(x) = 0\;\; \forall x \in [0, 1]$ (do $g(1) = g(0)$).

Vậy $F(x) = F(x^2) = \cdots = F(x^{2^n})$. Với $0 < x < 1$ thì $\displaystyle \lim_{n \to +\infty} F(x^{2^n}) = F(0)$ (do $F(x)$ liên tục). Vậy $F(x) = F(0)\;\; \forall x \in (0, 1)$ nên $f(x) = 0\;\; \forall x \in (0, 1)$. Do $f(x)$ liên tục trong $[0, 1]$ nên $f(x) = 0\;\; \forall x \in [0, 1]$.

*Nguyễn Văn Mậu*

### Bài T7/195

*Đề bài:* Tam giác $ABC$ có $BC = a$, $CA = b$ và
$$a^2 + b^2 = \tan\frac{C}{2}\,(a^2 \tan A + b^2 \tan B). \tag{1}$$
Chứng minh rằng tam giác $ABC$ cân.

**Lời giải:** Từ giả thiết suy ra $A \ne 90^\circ$, $B \ne 90^\circ$.
$$(1) \Rightarrow a^2\left(1 - \tan\frac{C}{2}\tan A\right) + b^2\left(1 - \tan\frac{C}{2}\tan B\right) = 0$$
$$\Rightarrow a^2 \frac{\cos\frac{C}{2}\cos A - \sin\frac{C}{2}\sin A}{\cos\frac{C}{2}\cdot\cos A} + b^2 \frac{\cos\frac{C}{2}\cos B - \sin\frac{C}{2}\sin B}{\cos\frac{C}{2}\cdot\cos B} = 0$$
$$\Rightarrow \frac{a^2}{\cos A}\cos\left(\frac{C}{2} + A\right) + \frac{b^2}{\cos B}\cos\left(\frac{C}{2} + B\right) = 0. \tag{2}$$

Vì $a = 2R\sin A$, $b = 2R\sin B$ và $\left(\dfrac{C}{2} + A\right) + \left(\dfrac{C}{2} + B\right) = 180^\circ$ nên:
$$(2) \Rightarrow \frac{4R^2\sin^2 A}{\cos A}\cos\left(\frac{C}{2} + A\right) - \frac{4R^2\sin^2 B}{\cos B}\cos\left(\frac{C}{2} + A\right) = 0$$
$$\Rightarrow \frac{\cos\left(\frac{C}{2} + A\right)}{\cos A\cos B}\left(\sin^2 A\cos B - \sin^2 B\cos A\right) = 0$$
$$\Rightarrow \cos\left(\frac{C}{2} + A\right)\left[(1 - \cos^2 A)\cos B - (1 - \cos^2 B)\cos A\right] = 0$$
$$\Rightarrow \cos\left(\frac{C}{2} + A\right)(\cos B - \cos A)(1 + \cos A\cos B) = 0. \tag{3}$$

Vì $0^\circ < A, B, C < 180^\circ$ nên $1 + \cos A\cos B > 0$. Vậy $(3)$ tương đương với:
$$\left[\begin{array}{l} \cos\left(\dfrac{C}{2} + A\right) = 0 \\[6pt] \cos B - \cos A = 0 \end{array}\right. \Rightarrow \left[\begin{array}{l} \dfrac{C}{2} + A = 90^\circ \\[6pt] B = A \end{array}\right. \Rightarrow \left[\begin{array}{l} \dfrac{C}{2} + A = \dfrac{C}{2} + B \\[6pt] B = A \end{array}\right. \Rightarrow B = A.$$

Vậy $\triangle ABC$ cân tại $C$.

**Nhận xét:** Tòa soạn nhận được gần $200$ bài giải. Đại đa số các bạn giải theo cách trình bày trên. Nhiều bạn đã mắc sai lầm trong việc giản ước hai vế của $(2)$ cho $\cos\left(\dfrac{C}{2} + A\right)$. Ngoài ra còn có một số cách giải khác bằng hình học và chuyển về cạnh, tuy nhiên dài dòng hơn và tương đối phức tạp. Bạn Hồ Trọng Long (Qui Nhơn) còn mở rộng bài toán cho số tự nhiên $n$ tùy ý:
$$a^n + b^n = \tan\frac{C}{2}\,(a^n \tan A + b^n \tan B).$$

*Nguyễn Văn Mậu*

### Bài T8/195

*Đề bài:* Trong hình tròn cho $1956$ điểm không có $3$ điểm nào thẳng hàng. Chứng minh rằng có thể chia hình tròn đó bằng $2$ đường thẳng thành ba phần sao cho trong mỗi phần tương ứng có $2$, $9$, $1945$ điểm.

**Lời giải:** Giữa $2$ điểm bất kì trong $1956$ điểm đã cho ta nối bằng một đường thẳng. Dễ thấy số đường thẳng này là hữu hạn. Như vậy trên đường tròn tồn tại điểm $A$ sao cho không thuộc các đường thẳng trên. Kẻ tia $Ax$ tiếp xúc với đường tròn. Cho tia $Ax$ quay xung quanh $A$.

Mỗi đường thẳng đã nối trên chỉ chứa đúng $2$ điểm trong các điểm đã cho (vì không có $3$ điểm nào thẳng hàng). Do $A$ không thuộc các đường đó nên tia $Ax$ sẽ lần lượt đi qua từng điểm một của các điểm đang xét. Ta đánh số các điểm này theo thứ tự gặp $Ax$, từ $1$ đến $1956$. Hai vị trí khi gặp điểm thứ $2$ và thứ $3$ của $Ax$ sẽ tạo thành $1$ góc đỉnh $A$. Kẻ phân giác của góc này ta được đường thứ nhất cần tìm. Tương tự kẻ phân giác của góc tạo bởi hai tia qua điểm thứ $11$ và $12$ ta được đường thứ hai. Rõ ràng hai đường này chia hình tròn thành ba phần mà trong mỗi phần tương ứng có $2$, $9$, $1945$ điểm.

**Nhận xét:**
1. Đa số các bạn giải bằng cách so sánh các khoảng cách từ các điểm đã cho đến một đường thẳng không song song với các đường thẳng nói trên.
2. Nhiều học sinh từ các trường chuyên (Hùng Vương – Vĩnh Phú, Hà Nội – Amsterdam, Marie Curie – Hà Nội, Lê Hồng Phong – Nam Hà, Nguyễn Huệ – Hà Tây, Chuyên Thái Bình, Lam Sơn – Thanh Hóa, Đông Hà – Quảng Trị, Quốc học Huế, Lê Khiết – Quảng Ngãi) đã giải tốt bài toán.

*Vũ Kim Thủy*

### Bài T9/195

*Đề bài:* Cho trước một quả bi-a hình cầu. Sử dụng com-pa, thước kẻ, hãy dựng một đoạn thẳng có độ dài bằng bán kính quả bi-a đó.

**Lời giải** *(dựa vào lời giải của bạn Lê Minh Hiếu và Lê Anh Cường – Lam Sơn – Thanh Hóa)*:

Mở khẩu độ com-pa sao cho cả $2$ đầu com-pa chạm được vào mặt quả bi-a. Dựng đoạn thẳng có độ dài bằng khoảng cách $2$ mũi com-pa ở trên một tờ giấy. Chia đôi đoạn thẳng này để được đoạn thẳng $r$. Lấy một điểm bất kì $A$ trên mặt quả bi-a làm tâm vẽ đường tròn $(S_1)$ với khẩu độ com-pa là $r$. Trên $(S_1)$ lấy $3$ điểm $B, C, D$ sao cho có thể dùng com-pa đo được độ dài các cạnh của tam giác $BCD$. Trên một tờ giấy ta dựng tam giác $B'C'D'$ sao cho $B'C' = BC$; $C'D' = CD$; $D'B' = DB$ và đường tròn $(S_2)$ ngoại tiếp tam giác này. Vẽ đường kính $MN$ của $(S_2)$. Lấy khẩu độ com-pa với $2$ đầu cách nhau một khoảng $MN$, đặt $1$ đầu vào $B$ và quay một cung tròn cắt $(S_1)$ tại $E$ thì $BE$ là đường kính của $(S_1)$.

Do đó $A, B, E$ thuộc đường tròn lớn của bi-a. Trên giấy dựng tam giác $MNP$ sao cho $MN = AB$, $NP = BE$ và $MP = AE$ thì đường tròn ngoại tiếp tam giác $MNP$ có bán kính đúng là bán kính quả bi-a. Việc xác định tâm $O$ của đường tròn ngoại tiếp tam giác $MNP$ là dễ dàng, từ đó đoạn thẳng cần dựng chính là $OM$.

**Nhận xét:** Các bạn Nguyễn Quốc Thái (12S – Amsterdam – Hà Nội), Nguyễn Xuân Thắng (10T – Đông Hà – Quảng Trị) dựng tam giác vuông $XYZ$ có $XY = AB$, $XZ = \dfrac{MN}{2}$ và $\widehat{XZY} = 90^\circ$; từ $X$ kẻ đường thẳng vuông góc với $XY$ cắt $YZ$ kéo dài tại $U$ thì $YU$ chính là đường kính quả bi-a, chia đôi $YU$ ta có đoạn thẳng với độ dài là bán kính quả bi-a. Các bạn Phùng Sơn Lâm (12 – Phan Bội Châu – Nghệ An), Kiều Hữu Dũng (12A – Hùng Vương – Phú Thọ VP) thiết lập tứ diện $ABCD$ có $5$ cạnh bằng nhau để tính bán kính mặt cầu ngoại tiếp $ABCD$ qua độ dài hai cạnh khác nhau, sau đó chỉ ra cách dựng liên tiếp các đoạn thẳng để đi tới yêu cầu bài toán (khá phức tạp!).

Nhiều bạn mắc phải sai lầm: dùng thước và com-pa dựng đường thẳng vuông góc với mặt phẳng, đặt quả bi-a lên mặt bàn và chấm đánh dấu tiếp điểm, dựng hai đường tròn tiếp xúc nhau trên mặt quả bi-a v.v... Nói chung, tuy bài toán không khó nhưng có chút vận dụng thực tế làm cho một số bạn khá lúng túng.

*Lê Thống Nhất*

### Bài T10/195

*Đề bài:* Cho tứ giác $ABCD$ có $AC \perp BD$. Dựng ra phía ngoài tứ giác bốn hình vuông $ABEF, BCGH, CDIJ, DAKL$. Kí hiệu $P_1, Q_1, R_1, S_1$ lần lượt là các giao điểm của bốn đường thẳng $CL, DF, AH, BJ$ và $P_2, Q_2, R_2, S_2$ lần lượt là giao điểm của bốn đường thẳng $AI, BK, CE, DG$. Chứng minh rằng hai tứ giác $P_1 Q_1 R_1 S_1$ và $P_2 Q_2 R_2 S_2$ bằng nhau (tương đẳng).

**Lời giải:** Theo đề ra, ta có các tứ giác $P_1 Q_1 R_1 S_1$, $P_2 Q_2 R_2 S_2$ trong các Hình 1 và Hình 2. Kẻ các hình vuông $AB'CD'$, $BC'DA'$ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-05-t10-195-h1.svg' | relative_url }}" alt="Bài T10/195 Hình 1: Tứ giác P1Q1R1S1">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-06-t10-195-h2.svg' | relative_url }}" alt="Bài T10/195 Hình 2: Tứ giác P2Q2R2S2">
  <figcaption>Hình 2</figcaption>
</figure>

Do $BD \parallel B'D'$ (vì cùng $\perp AC$) nên hai hình vuông này là ảnh và tạo ảnh trong một phép vị tự. Vậy $AA', BB', CC', DD'$ đồng quy tại tâm vị tự (gọi là $O$).

Gọi $A''$ là giao điểm của $DF$ và $BK$ (Hình 4), ta có $\triangle AFD = \triangle ABK$ (c.g.c) hay $\widehat{AFD} = \widehat{ABK}$, suy ra bốn điểm $A, F, B, A''$ nằm trên một đường tròn, do đó $\widehat{BA''F} = \widehat{BAF} = 90^\circ$. Như vậy $\widehat{BA''D} = 90^\circ = \widehat{BA'D}$ và tứ giác $BA''DA'$ nội tiếp, do đó
$$\widehat{A''}_1 = \widehat{DBA'} = 45^\circ = \widehat{BDA'} = \widehat{A''}_2. \tag{1}$$

Hơn nữa, $\widehat{BAF} = 90^\circ = \widehat{BA''F}$ nên tứ giác $BA''AF$ nội tiếp và ta có
$$\widehat{A''}_3 = \widehat{ABF} = 45^\circ. \tag{2}$$

Kết hợp $(2)$ với $(1)$ suy ra $A, A'', A'$ thẳng hàng. Kết hợp với $(1)$, ta có $AA'$ là phân giác góc $\widehat{BA''D}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-07-t10-195-h3.svg' | relative_url }}" alt="Bài T10/195 Hình 3: Hai hình vuông AB'CD' và BC'DA' có tâm vị tự O">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-08-t10-195-h4.svg' | relative_url }}" alt="Bài T10/195 Hình 4: Giao điểm A'' của DF và BK">
  <figcaption>Hình 4</figcaption>
</figure>

Do $O$ nằm trên $AA'$ nên nó cách đều các đường thẳng $DF, BK$. Ta có phép quay $R(O, +90^\circ)$ biến:
$$DF \to BK.$$

Một cách tương tự, ta cũng có $R(O, +90^\circ)$ biến:
$$AH \to EC;\quad BJ \to GD;\quad CL \to IA.$$

Do đó:
$$P_1 (= DF \cap CL) \to P_2 (= BK \cap IA);\quad Q_1 \to Q_2;\quad R_1 \to R_2;\quad S_1 \to S_2.$$

Vậy $P_1 Q_1 R_1 S_1 \to P_2 Q_2 R_2 S_2$ qua phép quay $R(O, +90^\circ)$ và ta có đpcm.

**Nhận xét:** Các bạn đều giải đúng. Tiêu biểu có các lời giải tốt của Phạm Lê Sơn (10T Lam Sơn – Thanh Hóa), Nguyễn Xuân Thắng (10T Đông Hà – Quảng Trị), Nguyễn Tuấn Hải (11M Marie Curie – Hà Nội).

*Đặng Viễn*

### Bài L1/195

*Đề bài:* Một quả cầu bán kính $R$ lăn trên mặt bàn nằm ngang với vận tốc không đổi $v$ (vận tốc của tâm). Thí nghiệm cho thấy khi đi hết bàn, tới điểm $O$, quả cầu có thể rời khỏi bàn theo phương nằm ngang, nhưng cũng có thể rời khỏi mặt bàn theo một phương chếch xuống, như bị dính ở $O$. Tìm điều kiện giữa $R, v$ và $g$ (gia tốc rơi tự do) để quả cầu rời khỏi bàn theo phương nằm ngang.

**Lời giải:** Đa số các bài gửi đến tòa soạn đều có đáp số đúng. Dưới đây là lời giải tóm tắt dựa vào bài giải của em Nguyễn Hồng Thắng (TP. Hồ Chí Minh):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-09-l1-195.svg' | relative_url }}" alt="Quả cầu bán kính R lăn tới mép bàn O với các lực N, mg và vận tốc v">
  <figcaption>Minh họa Bài L1/195</figcaption>
</figure>

Nếu trọng lực đủ lớn để gây ra gia tốc hướng tâm, tâm (khối tâm) $C$ của quả cầu sẽ chuyển động tròn (tức thời) xung quanh $O$. Do đó quả cầu sẽ rời khỏi bàn theo phương chếch xuống khi:
$$mg > m\frac{v^2}{R} \quad \text{hay} \quad g > \frac{v^2}{R}.$$

Ngược lại, khi $mg \le m\dfrac{v^2}{R}$ hay $v^2 \ge gR$, trọng lực không đủ sức giữ quả cầu theo cung tròn tâm $O$, và khi đó quả cầu sẽ rời khỏi bàn theo phương nằm ngang.

**Nhận xét:** Có $12$ em đã gửi bài giải (nhiều bài tốt đến từ TP. Hồ Chí Minh, Nam Định, Thái Bình, Hà Nội, Hải Hưng, Vĩnh Phú).

*MT*

### Bài L2/195

*Đề bài:* Một cuộn dây có độ tự cảm bằng $L$, điện trở thuần $r_L$ không đáng kể và một điện trở $R$ mắc song song vào một nguồn điện một chiều có suất điện động $\mathcal{E}$ và điện trở trong $r$. Lúc đầu khóa $K$ mở và trong mạch không có dòng điện. Hỏi sau khi đóng khóa $K$ thì điện lượng chạy qua $R$ bằng bao nhiêu?

**Lời giải:** Sau khi đóng khóa $K$ một thời gian ngắn $\Delta t$ thì dòng điện trong mạch đạt đến giá trị không đổi. Khi ấy cuộn dây chỉ có vai trò như một điện trở thuần, mà điện trở này theo đầu bài lại bằng không. Vậy sau $\Delta t$ thì cường độ dòng điện qua $R$ bằng không, còn cường độ dòng điện qua cuộn dây là $I_0 = \dfrac{\mathcal{E}}{r}$.

Như vậy dòng điện chỉ chạy qua $R$ trong khoảng thời gian $\Delta t$ khi mà cường độ dòng điện qua cuộn dây $I_L$ còn đang tăng. Trong khoảng thời gian ấy cuộn dây đóng vai trò như một nguồn có suất điện động tự cảm bằng
$$\mathcal{E}_c = L\frac{\Delta I_L}{\Delta t}.$$

Vì cuộn dây mắc song song với điện trở $R$ nên ta có $u_R = \mathcal{E}_c = L\dfrac{\Delta I_L}{\Delta t}$ (vì $r_L \approx 0$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-10-l2-195.svg' | relative_url }}" alt="Mạch điện Bài L2/195 gồm nguồn E, r, khóa K, cuộn dây L song song điện trở R">
  <figcaption>Sơ đồ mạch điện Bài L2/195</figcaption>
</figure>

Cường độ dòng điện trung bình qua $R$ trong thời gian ngắn $\Delta t$ được tính bằng công thức:
$$I_R = \frac{\mathcal{E}_c}{R} = \frac{L}{R}\frac{\Delta I_L}{\Delta t}.$$

Từ đó ta suy ra điện lượng chạy qua $R$:
$$\Delta q = I_R \Delta t = \frac{L}{R}\Delta I_L = \frac{L}{R}(I_0 - 0) = \frac{L\mathcal{E}}{Rr}.$$

**Nhận xét:** Có $7$ em gửi bài giải, trong đó có $5$ em có lời giải đúng (TP. Hồ Chí Minh, Thái Bình, Hà Nội, Thanh Hóa).

*OK*
