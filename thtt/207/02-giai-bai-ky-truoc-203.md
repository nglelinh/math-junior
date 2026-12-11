---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/203 – Bài T10/203 và L1/203 – L2/203)"
slug: "02-giai-bai-ky-truoc-203"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 207
month: "9"
year: 1994
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/207/02-giai-bai-ky-truoc-203/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước">
</figure>

### Bài T1/203

*Cho $n$ số thực $a_1, a_2, \dots, a_n$ thuộc đoạn $[-1, 1]$ sao cho*

$$a_1^3 + a_2^3 + \dots + a_n^3 = 0.$$

*Chứng minh rằng $a_1 + a_2 + \dots + a_n \le \dfrac{n}{3}$.*

**Lời giải** *(của đa số các bạn)*:

Ta có

$$4a^3 - 3a + 1 = 4(a + 1)\left(a - \frac{1}{2}\right)^2 \ge 0 \qquad (*) \quad \forall a \in [-1, 1].$$

Vậy:

$$\begin{aligned}
4a_1^3 - 3a_1 + 1 &\ge 0 \\
4a_2^3 - 3a_2 + 1 &\ge 0 \\
&\;\;\vdots \\
4a_n^3 - 3a_n + 1 &\ge 0.
\end{aligned}$$

Cộng các vế tương ứng, sẽ có:

$$4(a_1^3 + a_2^3 + \dots + a_n^3) - 3(a_1 + a_2 + \dots + a_n) + n \ge 0,$$

hay

$$a_1 + a_2 + \dots + a_n \le \frac{n}{3}.$$

*Nhận xét:* Đa số các bạn đều có lời giải đúng theo cách trên; một số bạn còn sử dụng lượng giác để chứng minh. Từ nhận xét $(*)$ đúng với mọi $a \ge -1$, một số bạn ở Hà Bắc, Thanh Hóa và Hà Nội đã đề nghị giảm nhẹ giả thiết bằng cách thay bằng điều kiện $a_1, a_2, \dots, a_n \ge -1$.

*Nguyễn Văn Mậu*

---

### Bài T2/203

*Phân tích đa thức $x^8 + 98x^4 + 1$ thành nhân tử.*

**Lời giải:**

**Cách 1** *(trình độ lớp 8 — của Trần Thị Ngọc Hải, Chuyên Lê Khiết, Quảng Ngãi và Cao Trần Kiên, Trưng Vương, Hà Nội)*:

$$\begin{aligned}
x^8 + 98x^4 + 1 &= x^8 + 64x^4 + 1 + 16x^6 + 16x^2 + 2x^4 - 16x^6 + 32x^4 - 16x^2 \\
&= (x^4 + 8x^2 + 1)^2 - (4x^3 - 4x)^2 \\
&= (x^4 - 4x^3 + 8x^2 + 4x + 1)(x^4 + 4x^3 + 8x^2 - 4x + 1).
\end{aligned}$$

**Cách 2** *(trình độ lớp 9 — của Viên Ngọc Quang, Thanh Hóa; Vũ Tất Thắng, Hà Nội và Trần Hữu Nhơn, Vĩnh Long)*:

$$\begin{aligned}
x^8 + 98x^4 + 1 &= (x^4 + 49 + 20\sqrt{6})(x^4 + 49 - 20\sqrt{6}) \\
&= \left[x^4 + (\sqrt{2} + \sqrt{3})^4\right]\left[x^4 + (\sqrt{2} - \sqrt{3})^4\right].
\end{aligned}$$

Áp dụng công thức $a^4 + b^4 = (a^2 + b^2)^2 - 2a^2b^2$, ta có:

$$\begin{aligned}
x^8 + 98x^4 + 1 &= \left[x^2 + \sqrt{2}(\sqrt{2}+\sqrt{3})x + (\sqrt{2}+\sqrt{3})^2\right] \\
&\quad \times \left[x^2 - \sqrt{2}(\sqrt{2}+\sqrt{3})x + (\sqrt{2}+\sqrt{3})^2\right] \\
&\quad \times \left[x^2 + \sqrt{2}(\sqrt{2}-\sqrt{3})x + (\sqrt{2}-\sqrt{3})^2\right] \\
&\quad \times \left[x^2 - \sqrt{2}(\sqrt{2}-\sqrt{3})x + (\sqrt{2}-\sqrt{3})^2\right].
\end{aligned}$$

Vậy:

$$\begin{aligned}
x^8 + 98x^4 + 1 &= \left[x^2 + (2+\sqrt{6})x + (5+2\sqrt{6})\right]\left[x^2 - (2+\sqrt{6})x + (5+2\sqrt{6})\right] \\
&\quad \times \left[x^2 + (2-\sqrt{6})x + (5-2\sqrt{6})\right]\left[x^2 - (2-\sqrt{6})x + (5-2\sqrt{6})\right].
\end{aligned}$$

*Nhận xét:* Nhiều bạn lớp 8 và lớp 9 ở Hà Nội, Nghệ An, Vĩnh Long, Thái Bình, Thừa Thiên Huế, Quảng Trị, Quảng Ngãi đã giải đúng theo một trong hai cách trên.

*Tố Nguyên*

---

### Bài T3/203

*Cho đoạn thẳng $AB$, điểm $C$ nằm giữa $A, B$ và tia $Cx$ vuông góc với $AB$. Trên tia $Cx$ lấy hai điểm $D, E$ sao cho $\dfrac{CE}{CB} = \dfrac{CA}{CD} = \sqrt{3}$. Đường tròn ngoại tiếp $\triangle ADC$ cắt đường tròn ngoại tiếp $\triangle BEC$ tại $H$ ($H \ne C$). Chứng minh rằng $HC$ luôn luôn đi qua một điểm cố định khi $C$ chuyển động trên đoạn thẳng $AB$.*

*Bài toán còn đúng không khi thay $\sqrt{3}$ bởi $m$ cho trước ($m > 0$)?*

**Lời giải:**

Ta có $\widehat{ACD} = \widehat{ECB} = 90^\circ$ và $\dfrac{CA}{CE} = \dfrac{CD}{CB} \Rightarrow \triangle CAD \sim \triangle CEB \Rightarrow \widehat{ADC} = \widehat{EBC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-02-t3-203.svg' | relative_url }}" alt="Hình vẽ Bài T3/203">
  <figcaption>Hình vẽ Bài T3/203</figcaption>
</figure>

Mà $\widehat{ADC} = \widehat{AHC}$ nên $\widehat{EBC} = \widehat{AHC}$.

Ta có $\widehat{AHE} = \widehat{AHC} + \widehat{CHE} = 180^\circ$ (vì $\widehat{CHE} + \widehat{EBC} = 180^\circ$). Từ đó $A, H, E$ thẳng hàng.

Kéo dài $AD$ cắt $EB$ tại $K$. Dễ thấy $\widehat{KAB} + \widehat{KBA} = 90^\circ$ nên $\widehat{AKB} = 90^\circ$, hay $AK \perp EB$. Mặt khác $EC \perp AB$ nên $D$ là trực tâm $\triangle EAB$.

Vậy $BD \perp AE$. Mà $DH \perp AE$ (do $\widehat{AHD} = 90^\circ$), từ đó $B, D, H$ thẳng hàng.

Suy ra $H$ chuyển động trên đường tròn đường kính $AB$ cố định.

Mặt khác $\widehat{AHC} = \widehat{ADC}$ mà $\widehat{ADC} = 60^\circ$ (vì $\widehat{C} = 90^\circ$, $\dfrac{CA}{CD} = \sqrt{3}$), nên $HC$ đi qua điểm $I$ của cung $\wideparen{AB}$ (không chứa $H$) sao cho $\operatorname{sđ}\wideparen{AI} = \dfrac{2}{3}\operatorname{sđ}\wideparen{AB}$. Rõ ràng $I$ cố định.

Bài toán vẫn đúng khi thay $\sqrt{3}$ bởi $m$ cho trước ($m > 0$). Thật vậy: $\widehat{ADC} = \alpha$ (không đổi) $\Rightarrow \widehat{AHC} = \alpha \Rightarrow \operatorname{sđ}\wideparen{AI} = 2\alpha \Rightarrow I$ cố định.

*Nhận xét:* Nhiều bạn học sinh THCS và lớp 9 ở Vĩnh Phú, Hà Tây, Hà Nội, Nam Hà, Hải Phòng, Nghệ An, Quảng Ngãi, Đồng Nai có lời giải tốt cho bài này.

*Vũ Kim Thủy*

---

### Bài T4/203

*Giải bất phương trình:*

$$x^2 + 6x + 7 < \sqrt{x + 5}.$$

**Lời giải** *(của các bạn Đặng Đại Thọ, Quảng Bình; Trần Hoài Việt, Hải Hưng; Vũ Đức Sơn, Ninh Bình)*:

Điều kiện $x \ge -5$. Đặt $t = \sqrt{x + 5} \ge 0$, ta có bất phương trình tương đương với:

$$(x + 5)^2 - 4(x + 5) - \sqrt{x + 5} + 2 < 0$$

$$\iff t^4 - 4t^2 - t + 2 < 0$$

$$\iff (t - 2)(t + 1)\left(t + \frac{\sqrt{5} + 1}{2}\right)\left(t - \frac{\sqrt{5} - 1}{2}\right) < 0.$$

Do $t \ge 0$ nên

$$\frac{\sqrt{5} - 1}{2} < t < 2.$$

Từ đó ta được

$$-\frac{7 + \sqrt{5}}{2} < x < -1.$$

*Nhận xét:* Gần 200 bạn gửi lời giải bài toán này hầu hết đều làm đúng, trừ 5 bạn có đáp số sai.

*Đặng Hùng Thắng*

---

### Bài T5/203

*Các đa thức $P(x)$ và $Q(x)$ nhận các giá trị nguyên tại cùng các điểm (nghĩa là $P(x) \in \mathbb{Z} \iff Q(x) \in \mathbb{Z}$). Chứng minh rằng hoặc $P(x) - Q(x) = \text{const}$ hoặc $P(x) + Q(x) = \text{const}$.*

**Lời giải** *(của Đinh Thành Trung, ĐHTH Hà Nội; Vũ Văn Điệp, Nam Hà; Nguyễn Việt Kiên, Thanh Hóa)*:

Nếu $P(x)$ và $Q(x)$ là hằng số thì khẳng định là đúng. Giả sử $P(x)$ và $Q(x)$ không là hằng số. Nếu cần nhân $P(x)$ hoặc $Q(x)$ với $-1$ ta có thể giả sử hệ số cao nhất của $P$ và $Q$ là dương. Khi đó tồn tại khoảng $[N, +\infty)$ để $P(x)$ và $Q(x)$ là thực sự tăng trên đó.

Tồn tại $x_0 > N$ sao cho $P(x_0) = a \in \mathbb{Z}$ và $Q(x_0) = b \in \mathbb{Z}$. Do $P(x)$ liên tục nên tồn tại dãy tăng $\{x_n\}_{n \ge 0}$ sao cho $P(x_n) = a + n$ ($n \ge 0$). Ta sẽ chứng minh rằng khi đó $Q(x_n) = b + n$.

Chứng minh bằng quy nạp: với $n = 0$, hiển nhiên đúng. Giả sử khẳng định đúng với $n$. Vì $x_{n+1} > x_n$ nên $Q(x_{n+1}) > Q(x_n)$, do đó $Q(x_{n+1}) = b + m$ với $m > n$.

Nếu $m = n + 1$ thì khẳng định được chứng minh. Nếu $m > n + 1$ ta có $Q(x_n) < b + n + 1 < Q(x_{n+1})$. Do tính liên tục của $Q$, tồn tại $x'_n$ với $x_n < x'_n < x_{n+1}$ để $Q(x'_n) = b + n + 1$. Vì $P$ đơn điệu nên $P(x_n) < P(x'_n) < P(x_{n+1})$, suy ra

$$a + n < P(x'_n) < a + n + 1. \qquad (*)$$

Vì $Q(x'_n)$ nguyên nên theo giả thiết $P(x'_n)$ nguyên. Điều này mâu thuẫn với $(*)$.

Vậy $Q(x_n) = b + n$. Suy ra $P(x_n) - Q(x_n) = a - b = R$ với mọi $n \ge 0$, suy ra $P(x) - Q(x) = \text{const}$ với mọi $x$.

*Nhận xét:* Mặc dù bài toán này không khó nhưng Tòa soạn nhận được ít bài giải gửi đến. Các bài giải này đều làm đúng tuy chưa gọn.

*Đặng Hùng Thắng*

---

### Bài T6/203

*Tìm giá trị nhỏ nhất của hàm số*

$$f(x, y) = |7x^2 + 13xy - 7y^2|$$

*trong đó $x, y$ nhận giá trị nguyên và không đồng thời bằng $0$.*

**Lời giải:**

Kí hiệu $\text{CP}$ là tập các số chính phương.

- Có $f(x, y) = 0 \iff g(x, y) = 7x^2 + 13xy - 7y^2 = 0$. Coi $g(x, y)$ là tam thức bậc 2 đối với $x$, có $\Delta = 365y^2$. Do $365 \notin \text{CP}$ nên $\Delta \notin \text{CP}$ với mọi $y \in \mathbb{Z}, y \ne 0 \Rightarrow g(x, y) \ne 0$ với mọi $x, y \in \mathbb{Z}, y \ne 0$. Mà $g(x, 0) = 0 \iff x = 0$, nên $g(x, y) \ne 0$ với mọi $x, y \in \mathbb{Z}, x^2 + y^2 \ne 0$. Do đó $f(x, y) \ne 0$ với mọi $x, y \in \mathbb{Z}, x^2 + y^2 \ne 0$. Suy ra với $a = f(x_0, y_0)$ là giá trị cần tìm thì $a \in \mathbb{N}^*$.
- Nếu $a$ chẵn thì phải có $x_0, y_0$ chẵn. Khi đó $\dfrac{x_0}{2}, \dfrac{y_0}{2} \in \mathbb{Z}$ và $f\left(\dfrac{x_0}{2}, \dfrac{y_0}{2}\right) = \dfrac{a}{4} < a$, trái với định nghĩa của $a$. Như vậy $a$ là số lẻ. Dễ thấy $f(1, 2) = 5$, suy ra $a \le 5$. Vậy $a \in \{1, 3, 5\}$.
- Nếu $a = 1$ thì $g(x_0, y_0) = \pm 1 \iff 7x_0^2 + 13x_0y_0 - 7y_0^2 \mp 1 = 0 \Rightarrow \Delta = 365y_0^2 \pm 28 \in \text{CP}$ $(*)$. Mặt khác, có $365y_0^2 \pm 28 \equiv \pm 3 \pmod 5$, mâu thuẫn với $(*)$ (do $b^2 \not\equiv \pm 3 \pmod 5$ với mọi $b \in \mathbb{Z}$).
- Nếu $a = 3$ thì

$$f(x_0, y_0) = \left|(x_0 - y_0)^2 + y_0^2 + (6x_0^2 + 15x_0y_0 - 9y_0^2)\right| \equiv 0 \pmod 3$$

$$\Rightarrow (x_0 - y_0)^2 + y_0^2 \equiv 0 \pmod 3 \Rightarrow x_0 - y_0 \equiv y_0 \equiv 0 \pmod 3 \Rightarrow x_0 \equiv y_0 \equiv 0 \pmod 3$$

$$\Rightarrow f(x_0, y_0) \equiv 0 \pmod 9,$$

mâu thuẫn với $f(x_0, y_0) = 3$.

Vậy $a = \min_{\substack{x, y \in \mathbb{Z} \\ x^2 + y^2 \ne 0}} f(x, y) = 5$.

*Nhận xét:* Nhiều bạn học sinh ở Hà Nội, Thanh Hóa, Nghệ An, Quảng Ngãi, Hà Tây, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên Huế, Bình Định, Bà Rịa – Vũng Tàu và Vĩnh Long đã gửi lời giải tương đối tốt.

*Nguyễn Khắc Minh*

---

### Bài T7/203

*Xác định tất cả các hàm số $f : \mathbb{R} \setminus \{-1\} \to \mathbb{R}$ thỏa mãn điều kiện:*

$$f\left(\frac{4x - 2}{x + 1}\right) = 2f(x) \qquad \forall x \ne -1. \qquad (*)$$

**Lời giải** *(của Đinh Thành Trung, ĐHTH Hà Nội; Vũ Thành Long, Hải Hưng)*:

Xét nghiệm của phương trình

$$\frac{4x - 2}{x + 1} = x \iff x^2 - 3x + 2 = 0 \iff \left[\begin{aligned} x &= 1 \\ x &= 2. \end{aligned}\right.$$

Vậy tại $x = 1$ và $x = 2$ thì $f(x) = 0$.

Đặt $x = \dfrac{2t - 1}{t - 1}$ $\left(t \ne 1,\; t \ne \dfrac{2}{3}\right)$, thì

$$\frac{4x - 2}{x + 1} = 2 + \frac{1}{\frac{3}{2}t - 1}; \qquad x = 2 + \frac{1}{t - 1}.$$

Khi đó $(*)$ có dạng:

$$f\left(2 + \frac{1}{\frac{3}{2}t - 1}\right) = 2f\left(2 + \frac{1}{t - 1}\right),$$

hay $g\left(\dfrac{3}{2}t\right) = 2g(t)$ với $g(t) = f\left(2 + \dfrac{1}{t - 1}\right)$, tức $f(x) = g\left(\dfrac{x - 1}{x - 2}\right)$ $(**)$.

Đặt

$$g(t) = \begin{cases} 0, & t = 0 \\ |t|^{\log_{3/2} 2}\, h(t), & t \ne 0. \end{cases}$$

Khi đó $(**) \iff h\left(\dfrac{3}{2}t\right) = h(t)$ với mọi $t \ne 0$.

Vậy:

$$\begin{cases} f(x) = g\left(\dfrac{x - 1}{x - 2}\right), \quad f(1) = f(2) = 0 \\[6pt] g(t) = \begin{cases} 0, & t = 0 \\ |t|^{\log_{3/2} 2}\, h(t), & t \ne 0 \end{cases} \end{cases}$$

trong đó $h(t)$ là hàm tuần hoàn nhân tính chu kì $\dfrac{3}{2}$ (tức $h(\frac{3}{2}t) = h(t)$ với mọi $t \ne 0$).

*Nhận xét:* Có rất ít bạn có lời giải đúng. Đa số chỉ nhận được nghiệm $f(x) \equiv 0$ với mọi $x$.

*Nguyễn Văn Mậu*

---

### Bài T8/203

*Cho một bảng hình vuông gồm có $1994 \times 1994$ ô vuông bằng nhau. Trong mỗi ô vuông ta viết một số nguyên không âm tùy ý thỏa mãn điều kiện: Nếu một ô nào đó được viết số $0$ thì tổng của tất cả các số viết ở dòng và cột chứa ô đó không nhỏ hơn $1994$. Tìm giá trị nhỏ nhất của tổng các số được viết trong bảng.*

**Lời giải** *(theo phương pháp của Nguyễn Nhật Nam, Bà Rịa – Vũng Tàu; Mai Nam Long, Quảng Bình; Phạm Lê Sơn, Thanh Hóa)*:

Ta giải *Bài toán tổng quát* — là bài nhận được từ bài đã ra bằng cách thay $1994$ bởi $n$ ($n \ge 2, n \in \mathbb{N}$).

Với mỗi $i = \overline{1, n}$ kí hiệu $a_i$ là tổng tất cả các số được viết ở dòng thứ $i$ (kể từ trên xuống dưới). Với mỗi $j = \overline{1, n}$ kí hiệu $b_j$ là tổng tất cả các số được viết ở cột thứ $j$ (kể từ trái qua phải).

Từ giả thiết của bài toán suy ra $a_i + b_j \ge n$ với mọi $i, j \in \{1, 2, \dots, n\}$. *(Nếu ô $(i, j)$ bằng $0$ thì $a_i + b_j \ge n$ theo giả thiết; thực tế nếu chứng minh chặt chẽ hơn với trường hợp ô khác $0$, chọn dòng/cột có tổng nhỏ nhất để suy ra $S \ge \lceil n^2/2 \rceil$).* Do đó:

$$T = \sum_{i=1}^n \sum_{j=1}^n (a_i + b_j) \ge n^3. \qquad (1)$$

Dễ thấy mỗi số được viết trong bảng xuất hiện trong tổng $T$ đúng $2n$ lần. Vì vậy, nếu kí hiệu $S$ là tổng tất cả các số được viết trong bảng thì $T = 2n \cdot S$. Kết hợp với $(1)$ suy ra $S \ge \dfrac{n^2}{2}$. Và do $S$ nguyên nên

$$S \ge \left[\frac{n^2 + 1}{2}\right].$$

Mặt khác, chia bảng đã cho thành 4 bảng con $A, B, C, D$ như Hình 1a nếu $n$ chẵn, như Hình 1b nếu $n$ lẻ ($n \ge 2$), rồi viết vào mỗi ô của bảng $A$ và bảng $C$ một số $1$, và viết vào mỗi ô của bảng $B$ và bảng $D$ một số $0$. Dễ thấy cách viết số nói trên thỏa mãn các điều kiện của bài toán và có $S = \left[\dfrac{n^2 + 1}{2}\right]$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-03-t8-203.svg' | relative_url }}" alt="Cách chia bảng thành 4 khối A, B, C, D cho trường hợp n chẵn (Hình 1a) và n lẻ (Hình 1b)">
  <figcaption>Hình 1a ($n$ chẵn) và Hình 1b ($n$ lẻ)</figcaption>
</figure>

Vậy $S_{\min} = \left[\dfrac{n^2 + 1}{2}\right]$. Với $n = 1994$, có $S_{\min} = 1994 \times 997$.

*Nhận xét:* Trong 22 bạn gửi lời giải, có tới 13 bạn hiểu sai đề bài; một số bạn chứng minh $S \ge \frac{1994^2}{2}$ nhưng quên chỉ ra dấu bằng. Ngoài ba bạn nêu trên, các bạn Đinh Thành Trung (Hà Nội), Phạm Đình Trường (Hải Phòng) và Lê Anh Vũ (Huế) cũng có lời giải tốt.

*Nguyễn Khắc Minh*

---

### Bài T9/203

*Trên mặt phẳng cho điểm $I$ cố định, ba đường tròn $(O_1; R_1)$, $(O_2; R_2)$, $(O_3; R_3)$ cùng qua $I$; ngoài ra các điểm $A, B, C$ theo thứ tự là giao điểm thứ hai của $(O_2)$ với $(O_3)$; $(O_3)$ với $(O_1)$; $(O_1)$ với $(O_2)$. Biết rằng $I$ nằm ở bên trong tam giác $ABC$. Một đường thẳng $MN$ tiếp xúc với $(O_1), (O_2)$ lần lượt tại $M$ và $N$ và không cắt $(O_3)$; tương tự, đường thẳng $PQ$ tiếp xúc với $(O_2), (O_3)$ và đường thẳng $EF$ tiếp xúc với $(O_3), (O_1)$. Giả sử các đường tròn $(O_1), (O_2)$ và $(O_3)$ thay đổi sao cho $R_1^2 + R_2^2 + R_3^2 \le 3$.*

*a) Hãy tính bán kính của các đường tròn và khoảng cách tâm các đường tròn sao cho tổng $S = S_{\triangle IMN} + S_{\triangle IPQ} + S_{\triangle IEF}$ lớn nhất.*

*b) Chứng minh rằng khi $S$ đạt được giá trị lớn nhất thì diện tích lục giác lồi $MNPQEF$ cũng đạt được giá trị lớn nhất của nó.*

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-04-t9-203.svg' | relative_url }}" alt="Ba đường tròn (O1), (O2), (O3) cùng đi qua I và các tiếp tuyến chung MN, PQ, EF">
  <figcaption>Hình vẽ Bài T9/203</figcaption>
</figure>

**a)** Gọi $x, y, z$ lần lượt là bán kính các đường tròn ngoại tiếp $\triangle IPQ, \triangle IEF, \triangle IMN$. Theo định lí hàm số sin thì:

$$\begin{cases}
\dfrac{MI}{\sin \widehat{MNI}} = 2z \\[8pt]
\dfrac{NI}{\sin \widehat{NPI}} = 2R_2 = \dfrac{NI}{\sin \widehat{MNI}}
\end{cases}$$

(vì $\widehat{MNI} = \dfrac{1}{2}\operatorname{sđ}\wideparen{NI} = \widehat{NPI}$). Suy ra $z = \dfrac{MI}{NI} \cdot R_2$. Tương tự ta cũng có $z = \dfrac{NI}{MI} \cdot R_1$, do đó $z^2 = R_1 R_2$. Cũng vậy, $x^2 = R_2 R_3$, $y^2 = R_1 R_3$.

Ngoài ra, ta đã biết $S_{\triangle IPQ} \le \dfrac{3\sqrt{3}}{4}x^2$, $S_{\triangle IEF} \le \dfrac{3\sqrt{3}}{4}y^2$, $S_{\triangle IMN} \le \dfrac{3\sqrt{3}}{4}z^2$, nên

$$S \le \frac{3\sqrt{3}}{4}(x^2 + y^2 + z^2) = \frac{3\sqrt{3}}{4}(R_2R_3 + R_1R_3 + R_1R_2) \le \frac{9\sqrt{3}}{4}.$$

Dấu "$=$" xảy ra khi và chỉ khi các dấu "$=$" thành phần xảy ra, hay các tam giác $IPQ, IMN, IEF$ đều, và $R_1^2 = R_2^2 = R_3^2 = \dfrac{3}{3} = 1$.

Vậy $R_1 = R_2 = R_3 = 1$, và $O_1O_2 = O_2O_3 = O_3O_1 = \sqrt{3}$.

**b)** Ta có:

$$S_{MNPQEF} = S + S_{\triangle INP} + S_{\triangle IQE} + S_{\triangle IFM} \le \frac{9\sqrt{3}}{4} + \frac{3\sqrt{3}}{4}(R_1^2 + R_2^2 + R_3^2) \le \frac{9\sqrt{3}}{2}.$$

Dấu "$=$" xảy ra khi và chỉ khi xảy ra dấu "$=$" ở câu a), từ đó ta có đpcm.

*Nhận xét:* Lời giải tốt rơi vào một bài giải không có địa chỉ.

*Đặng Viễn*

---

### Bài T10/203

*Giả sử tứ diện $ABCD$ có tất cả các cạnh tiếp xúc với một mặt cầu nào đó. Gọi các tiếp điểm của mặt cầu với các cạnh $AB, AC, AD, CD, DB, BC$ theo thứ tự là $M, N, P, Q, R, S$. Chứng minh rằng $MQ, NR, PS$ đồng quy.*

**Lời giải:**

Theo giả thiết $AM, BS, CQ, DP$ lần lượt bằng $PA, MB, SC, QD$ và các điểm $M, N, P, Q, R, S$ đều nằm trên các cạnh của tứ diện $ABCD$ nên:

$$\frac{\overline{AM}}{\overline{MB}} \cdot \frac{\overline{BS}}{\overline{SC}} \cdot \frac{\overline{CQ}}{\overline{QD}} \cdot \frac{\overline{DP}}{\overline{PA}} = 1.$$

Suy ra bốn điểm $M, P, Q, S$ nằm trên một mặt phẳng (định lí Mênêlauyt mở rộng cho không gian). Hơn nữa, xét nhị diện cạnh $AD$ chẳng hạn, số đo của nó nhỏ hơn $180^\circ$ nên $\widehat{MPQ} < 180^\circ$, các góc còn lại của tứ giác phẳng $MPQS$ cũng đều $< 180^\circ$, và tứ giác $MPQS$ lồi, hay hai đường chéo $MQ, PS$ cắt nhau tại 1 điểm gọi là $I$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-05-t10-203.svg' | relative_url }}" alt="Tứ diện ABCD với các tiếp điểm M, N, P, Q, R, S và ba đường MQ, NR, PS đồng quy tại I">
  <figcaption>Hình vẽ Bài T10/203</figcaption>
</figure>

Chứng minh tương tự ta có $MQ, PS, NR$ đôi một cắt nhau. Mà chúng không đồng phẳng nên chúng đồng quy tại $I$, đpcm.

*Nhận xét:* Có 22 bạn giải bài này; lời giải tốt thuộc về các bạn ở Hà Nội, Huế, Bình Định và Trà Vinh.

*Đặng Viễn*

---

### Bài L1/203

*Vật $M$ khối lượng $1\text{ kg}$ được giữ trên mặt $AB$ bằng một sợi dây, mặt $AB$ nghiêng $30^\circ$. Mặt $AB$ quay quanh trục thẳng đứng $AH$ với vận tốc góc không đổi $\omega = 10\text{ rad/s}$, dây bị giãn ra và có chiều dài $0,2\text{ m}$, lúc này $M$ vẫn nằm trên $AB$. Ma sát giữa $M$ và $AB$ không đáng kể. Tìm lực căng của dây treo và lực ép của $M$ lên $AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-06-l1-203.svg' | relative_url }}" alt="Mặt phẳng nghiêng AB quay quanh trục thẳng đứng AH với vật M">
  <figcaption>Hình vẽ Bài L1/203</figcaption>
</figure>

**Lời giải:**

Vật $M$ chịu tác dụng của các lực: trọng lực $P = mg$, lực căng của dây $T$, phản lực $Q$ của mặt $AB$. Chiếu hợp lực lên phương thẳng đứng $Oy$ và phương nằm ngang $Ox$ và dựa vào điều kiện $F_y = 0$ và $F_x = m\omega^2 R$ ($R$ là khoảng cách từ $M$ đến trục quay), suy ra $Q = 0$ và $T = 20\text{ N}$.

*Nhận xét:* Có 37 em gửi bài, trong đó có 24 bài giải đúng.

*OK*

---

### Bài L2/203

*Mắc hai vôn kế $V_1, V_2$ nối tiếp nhau vào hai cực của nguồn điện một chiều thì kim của vôn kế $V_1$ chỉ $6\text{ V}$, kim vôn kế $V_2$ chỉ $4\text{ V}$. Khi chỉ mắc vôn kế $V_1$ vào hai cực của nguồn điện trên thì kim của nó chỉ $9\text{ V}$.*

*a) Tìm suất điện động của nguồn điện.*

*b) Khi chỉ mắc vôn kế $V_2$ vào hai cực của nguồn điện trên thì kim của nó chỉ mấy vôn?*

*Qua kết quả tính toán hãy nêu ý nghĩa (ứng dụng) thực tế của bài toán trên.*

**Lời giải** *(của em Trương Hàm Yêng, PTTH Lí Tự Trọng, Cần Thơ)*:

Gọi $R_1, R_2$ là điện trở của $V_1$ và $V_2$; $E, r$ là suất điện động và điện trở trong của nguồn điện.

- Khi mắc $V_1$ và $V_2$ nối tiếp nhau vào hai cực của nguồn ta có:

$$\frac{E - (U_1 + U_2)}{r} = \frac{U_1}{R_1} = \frac{U_2}{R_2} \qquad (1)$$

với $U_1, U_2$ là số chỉ của $V_1, V_2$.

- Khi mắc một trong 2 vôn kế vào nguồn:

$$\frac{E - U}{U} = \frac{r}{R} \qquad (2)$$

với $U$ là số chỉ vôn kế và $R$ là điện trở vôn kế đó.

**a)** Với $R = R_1$, $U = 9\text{ V}$. Từ $(1)$ và $(2)$ suy ra:

$$\frac{E - (U_1 + U_2)}{U_1} = \frac{E - U}{U} \implies E = \frac{U_2 U}{U - U_1} = \frac{4 \cdot 9}{9 - 6} = 12\text{ V}.$$

**b)** Với $R = R_2$, từ $(1)$ và $(2)$ ta có:

$$\frac{E - (U_1 + U_2)}{U_2} = \frac{E - U}{U} \implies U = \frac{E U_2}{E - U_1} = \frac{12 \cdot 4}{12 - 6} = 8\text{ V}.$$

Vậy số chỉ vôn kế $V_2$ là $8\text{ V}$.

**Ứng dụng:** Bằng phương pháp này ta có thể đo chính xác suất điện động của một nguồn điện bằng hai vôn kế theo công thức

$$E = \frac{U_2 U}{U - U_1},$$

trong đó $U_1, U_2$ là số chỉ của hai vôn kế khi chúng được mắc nối tiếp vào hai cực của nguồn, và $U$ là số chỉ của một vôn kế trước đây đã chỉ $U_1$ bây giờ được mắc riêng vào nguồn.

*Nhận xét:* Có 43 em đã gửi bài giải, trong đó 41 em có đáp số đúng và 7 em có lời giải tốt đến từ Cần Thơ, Hải Hưng, Huế, Bình Định, Nghệ An, Thanh Hóa và Hà Nội.

*M.T.*
