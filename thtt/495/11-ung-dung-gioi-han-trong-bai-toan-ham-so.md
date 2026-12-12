---
layout: thtt_article
title: "Ứng dụng giới hạn trong bài toán hàm số"
slug: 11-ung-dung-gioi-han-trong-bai-toan-ham-so
section: "Phương pháp giải toán"
author: "Trần Trung Dũng (B12 D48, T31, Bộ Công an)"
issue: 495
month: "09"
year: 2018
magazine_pages: "37–42"
pages: [39, 40, 41, 42, 43, 44]
lang: vi
permalink: /thtt/495/11-ung-dung-gioi-han-trong-bai-toan-ham-so/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Giới hạn là một phát minh mang tính đột phá của giải tích sơ cấp, có rất nhiều ứng dụng trong cả lý thuyết và thực tiễn. Chúng ta có thể tìm thấy ứng dụng của giới hạn trong nhiều dạng toán thuộc các lĩnh vực khác nhau của Toán học như Đại số (qua các bài toán xây dựng dãy số để chứng minh BĐT), Giải tích, Số học (qua các bài toán về giới hạn liên quan đến hàm phần nguyên và phần lẻ), Hình học giải tích, ... Bài báo này tập trung vào việc phân tích ứng dụng của giới hạn trong các dạng toán về hàm số bao gồm giải phương trình, bất phương trình hàm, chứng minh BĐT hàm, tìm hằng số tốt nhất cho một BĐT hàm số, xác định các giá trị của tham số để tồn tại một hàm số thỏa mãn yêu cầu nhất định, ... Mời các bạn đến với những thí dụ đầu tiên.

## I. Ứng dụng giới hạn trong bài toán chứng minh BĐT hàm số

**Thí dụ 1.** *Cho $a \ge 1$ là một số thực và $f: \mathbb{R} \to \mathbb{R}$ là một hàm số thỏa mãn đồng thời hai điều kiện:*
- $(f(ax))^2 \le a^3 x^2 f(x)$ *với mọi số thực $x$;*
- *$f$ bị chặn trên một lân cận nào đó của $0$.*

*Chứng minh rằng $|f(x)| \le \dfrac{x^2}{a}$ với mọi số thực $x$.*

**Lời giải.** Cho $x = 0$ vào điều kiện thứ nhất ta được $(f(0))^2 \le 0 \Rightarrow f(0) = 0$. Cũng từ điều kiện này kết hợp $a \ge 1$ suy ra $f(x) \ge 0,\ \forall x \in \mathbb{R}$. Do đó (đpcm) $\Leftrightarrow f(x) \le \dfrac{x^2}{a},\ \forall x \in \mathbb{R}$. Điều này hiển nhiên với $x = 0$. Xét $x \ne 0$, đặt $g(x) = \dfrac{af(x)}{x^2}$, ta cần chứng minh $g(x) \le 1,\ \forall x \ne 0$. Ta có

$$g(ax) = \frac{f(ax)}{ax^2} \Rightarrow f(ax) = ax^2 g(ax);\ f(x) = \frac{x^2 g(x)}{a}.$$

Điều kiện thứ nhất cho $(g(ax))^2 \le g(x),\ \forall x \ne 0$. Thay $x$ bởi $\dfrac{x}{a}$ và lặp lại $n$ lần ta thu được:

$$g(x) \le \sqrt[2^n]{g\!\left(\frac{x}{a^n}\right)}, \quad \forall x \ne 0,\ \forall n \in \mathbb{N}.$$

Từ điều kiện thứ hai, tồn tại $M > 0, c > 0$ sao cho $f(x) < M,\ \forall x \in (-c; c)$.
- Với $a = 1$: $(g(x))^2 \le g(x)$ và $g(x) \ge 0 \Rightarrow g(x) \le 1$.
- Với $a > 1$: cố định $x \ne 0$, chọn $n$ đủ lớn để $\dfrac{x}{a^n} \in (-c; c)$. Khi đó

$$g(x) \le \sqrt[2^n]{g\!\left(\frac{x}{a^n}\right)} < \frac{\sqrt[2^n]{aM}}{\sqrt[2^n]{x^2}} \cdot a^{\frac{n}{2^{n-1}}}.$$

Cho $n \to +\infty$, vì $\lim_{n\to+\infty}\sqrt[2^n]{\dfrac{aM}{x^2}} = 1$ và $\lim_{n\to+\infty} a^{\frac{n}{2^{n-1}}} = a^0 = 1$, suy ra $g(x) \le 1,\ \forall x \ne 0$. Vậy BĐT được chứng minh hoàn toàn.

---

**Thí dụ 2.** *Cho $P(x)$ là một đa thức bậc $n \ge 1$ thỏa mãn $P(x) \ge 0,\ \forall x \in \mathbb{R}$. Chứng minh:*

$$P(x) + P'(x) + P''(x) + \dots + P^{(n)}(x) \ge 0, \quad \forall x \in \mathbb{R}.$$

**Lời giải.** Đặt $G(x) = P(x) + P'(x) + P''(x) + \dots + P^{(n)}(x)$. Vì $P^{(n+1)}(x) = 0$ nên $G(x) - G'(x) = P(x) \ge 0,\ \forall x$. Đặt $f(x) = e^{-x}G(x)$ thì $f'(x) = e^{-x}(-G(x) + G'(x)) \le 0,\ \forall x$, nên $f(x)$ nghịch biến, suy ra $f(x) \ge \lim_{x\to+\infty} f(x)$.

Vì $P(x) \ge 0,\ \forall x \in \mathbb{R}$ nên $P(x)$ có bậc $n$ chẵn với hệ số cao nhất dương, suy ra $G(x), G'(x), \dots, G^{(n-1)}(x)$ đều tiến tới $+\infty$ khi $x \to +\infty$. Theo quy tắc L'Hospital:

$$\lim_{x\to+\infty} f(x) = \lim_{x\to+\infty}\frac{G(x)}{e^x} = \lim_{x\to+\infty}\frac{G'(x)}{e^x} = \dots = \lim_{x\to+\infty}\frac{G^{(n)}(x)}{e^x} = 0$$

(do $G^{(n)}(x) = \text{const}$). Vì thế $f(x) \ge 0 \Rightarrow G(x) \ge 0,\ \forall x \in \mathbb{R}$. (đpcm)

## II. Ứng dụng giới hạn trong bài toán giải phương trình hàm, bất phương trình hàm

**Thí dụ 3.** *Tìm tất cả các hàm số liên tục $f: \mathbb{R}^+ \to \mathbb{R}$ thỏa mãn $f(x) = x^{x-1}f(x^x)$ với mọi $x > 0$.*

**Lời giải.**
- Với $0 < a < 1$: xét dãy $(u_n)$ với $u_1 = a,\ u_{n+1} = u_n^{u_n}$. Ta có $u_{n+1}f(u_{n+1}) = u_n f(u_n) = \dots = af(a)$ (1). Vì $0 < u_n < 1$ nên $u_{n+1} > u_n$, suy ra $(u_n)$ tăng và bị chặn trên bởi $1$, có giới hạn $L \le 1$ thỏa $L = L^L \Rightarrow L = 1$. Từ (1) cho $n \to +\infty$ được $af(a) = f(1) \Rightarrow f(a) = \dfrac{f(1)}{a}$.
- Với $a \ge 1$: hàm $g(x) = x^x$ tăng chặt trên $[1; +\infty)$ nên có hàm ngược $g^{-1}$. Xét $u_1 = a,\ u_{n+1} = g^{-1}(u_n)$. Ta có $u_{n+1}f(u_{n+1}) = u_n f(u_n) = \dots = af(a)$ (2), và $(u_n)$ là dãy không tăng, bị chặn dưới bởi $1$, nên hội tụ về $L \ge 1$ thỏa $L = L^L \Rightarrow L = 1$. Cho $n \to +\infty$ được $f(a) = \dfrac{f(1)}{a}$.

Đáp số: $f(x) = \dfrac{c}{x},\ \forall x > 0$ ($c$ là hằng số).

---

**Thí dụ 4.** *Tìm tất cả các hàm số $f: [0; +\infty) \to [0; +\infty)$ thỏa mãn $3f(x) \ge 2x,\ \forall x \ge 0$ và $f(3f(x)-2x) = x,\ \forall x \ge 0$.*

**Lời giải.** Từ $f(x) \ge \dfrac{2}{3}x$ suy ra $x = f(3f(x)-2x) \ge \dfrac{2}{3}(3f(x)-2x) \Rightarrow f(x) \le \dfrac{7}{6}x,\ \forall x \ge 0$.

Xét hai dãy $a_1 = \dfrac{2}{3},\ b_1 = \dfrac{7}{6},\ a_{n+1} = \dfrac{2b_n+1}{3b_n},\ b_{n+1} = \dfrac{2a_n+1}{3a_n}$. Bằng quy nạp ta có $a_n x \le f(x) \le b_n x,\ \forall x \ge 0,\ \forall n \ge 1$ (1), với $(a_n)$ tăng bị chặn trên bởi $1$, $(b_n)$ giảm bị chặn dưới bởi $1$, và cả hai cùng có giới hạn bằng $1$. Cho $n \to +\infty$ trong (1) suy ra $f(x) = x,\ \forall x \ge 0$ (thỏa mãn).

---

**Thí dụ 5.** *Tìm tất cả các hàm số $f: [1; +\infty) \to [1; +\infty)$ thỏa mãn:*
i) $f(x) \ge x$ *với mọi $x \ge 1$;*
ii) $f\!\left(\dfrac{f(x)}{x}\right) = x^2$ *với mọi $x \ge 1$.*

**Lời giải.** Thay $x$ bởi $\dfrac{f(x)}{x}$ trong i) và kết hợp ii) được $x \le f(x) \le x^3,\ \forall x \ge 1$. Xét hai dãy $a_1 = 1,\ b_1 = 3,\ a_{n+1} = \dfrac{b_n+2}{b_n},\ b_{n+1} = \dfrac{a_n+2}{a_n}$. Bằng quy nạp ta chứng minh được $x^{a_n} \le f(x) \le x^{b_n},\ \forall x \ge 1,\ \forall n \ge 1$ (1). Tương tự Thí dụ 4, $\lim a_n = \lim b_n = 2$, suy ra $f(x) = x^2,\ \forall x \ge 1$.

---

**Thí dụ 6.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn:*
i) $f(x+y) \le f(x) + f(y),\ \forall x, y \in \mathbb{R}$;
ii) $f(x)\ln 2018 \le 2018^x - 1,\ \forall x \in \mathbb{R}$.

**Lời giải.** Cho $x = y = 0$ vào i) và $x = 0$ vào ii) được $f(0) = 0$. Từ i) quy nạp được $f(x) \le 2^n f\!\left(\dfrac{x}{2^n}\right),\ \forall n \in \mathbb{N}$. Kết hợp với ii) tại $\dfrac{x}{2^n}$ ta được:

$$f(x) \le \frac{2018^{\frac{x}{2^n}} - 1}{\dfrac{x}{2^n}\ln 2018}\cdot x, \quad \forall x \ne 0,\ n \in \mathbb{N}.$$

Cho $n \to +\infty$ ta được $f(x) \le x,\ \forall x \ne 0$. Suy ra $f(-x) \le -x \Rightarrow f(x) + f(-x) \le 0$. Mặt khác từ i) cho $y = -x$ được $f(x) + f(-x) \ge f(0) = 0$, nên $f(x) + f(-x) = 0 \Rightarrow f(x) = x,\ \forall x \in \mathbb{R}$. Đáp số: $f(x) = x,\ \forall x \in \mathbb{R}$.

---

**Thí dụ 7.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x+y^2) \ge (y+1)f(x),\ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Thay $x$ bởi $x - 1$ và $y = -1$ được $f(x) \ge 0,\ \forall x \in \mathbb{R}$. Lặp lại giả thiết $n$ lần thu được $f(x + ny^2) \ge (y+1)^n f(x),\ \forall n \ge 1$ (1). Thay $y = \dfrac{1}{n}$ rồi lặp lại $n$ lần ta được:

$$f(x+1) \ge \left(\frac{1}{n} + 1\right)^{n^2} f(x), \quad \forall x \in \mathbb{R},\ n \ge 1. \quad (4)$$

Nếu tồn tại $x_0$ để $f(x_0) > 0$, cho $n \to +\infty$ trong (4) với chú ý $\lim_{n\to+\infty}\left(\dfrac{1}{n}+1\right)^{n^2} = +\infty$ dẫn tới mâu thuẫn. Vậy $f(x) = 0,\ \forall x \in \mathbb{R}$.

## III. Ứng dụng giới hạn trong bài toán tìm hằng số tốt nhất và tìm giá trị của tham số để tồn tại hàm số thỏa mãn yêu cầu

**Thí dụ 8** *(VMO 2003)*. *Gọi $F$ là tập hợp các hàm số $f: (0; +\infty) \to (0; +\infty)$ thỏa mãn $f(3x) \ge f(f(2x)) + x,\ \forall x \in (0; +\infty)$. Tìm số thực $\alpha$ tốt nhất (lớn nhất) sao cho với mọi $f \in F$ ta có $f(x) \ge \alpha x,\ \forall x \in (0; +\infty)$.*

**Lời giải.** Hàm $f(x) = \dfrac{x}{2}$ thuộc $F$ nên $\alpha \le \dfrac{1}{2}$. Ta chứng minh $\alpha = \dfrac{1}{2}$ thỏa mãn. Thật vậy, $f(3x) \ge f(f(2x)) + x > x \Rightarrow f(x) \ge \dfrac{x}{3}$. Xét dãy $a_1 = \dfrac{1}{3},\ a_{n+1} = \dfrac{2a_n^2 + 1}{3}$. Bằng quy nạp ta có $f(x) \ge a_n x,\ \forall n \ge 1$, và $\lim_{n\to+\infty} a_n = \dfrac{1}{2}$, suy ra $f(x) \ge \dfrac{x}{2}$. Vậy $\alpha = \dfrac{1}{2}$.

---

**Thí dụ 9.** *Tìm tất cả các số thực $a > 1$ sao cho tồn tại hàm số $f: (0; +\infty) \to (0; +\infty)$ thỏa mãn đồng thời các điều kiện sau:*
i) $f(x) \le x + \dfrac{a}{2}f\!\left(\dfrac{x}{a}\right),\ \forall x > 0$;
ii) $f(x) \le 4,\ \forall x \in (0; 1]$;
iii) $f(2018) > 4036$.

**Lời giải.** Đặt $g(x) = \dfrac{f(x)}{2x},\ \forall x > 0$. Ta có $g(x) \le \dfrac{1}{2} + \dfrac{1}{2}g\!\left(\dfrac{x}{a}\right)$ (1), $g(x) \le \dfrac{2}{x},\ \forall x \in (0; 1]$ (2), và $g(2018) > 1$ (3).

Lặp lại (1) $n$ lần ta được $g(x) \le 1 - \dfrac{1}{2^n} + \dfrac{1}{2^n}g\!\left(\dfrac{x}{a^n}\right)$. Cố định $x > 0$, chọn $n$ đủ lớn để $\dfrac{x}{a^n} \in (0; 1]$, kết hợp (2) ta có:

$$g(x) \le 1 - \frac{1}{2^n} + \frac{2}{x}\left(\frac{a}{2}\right)^n.$$

- Nếu $1 < a < 2$: cho $n \to +\infty$ suy ra $g(x) \le 1,\ \forall x > 0$, mâu thuẫn với $g(2018) > 1$.
- Nếu $a \ge 2$: hàm $f(x) = 2(x+1),\ \forall x > 0$ thỏa mãn mọi điều kiện. Vậy $a \ge 2$.

## Bài tập vận dụng

1. Tìm số thực $k$ lớn nhất để nếu $f(x)$ là hàm số xác định trên $\mathbb{R}$ thỏa mãn BPT hàm $\sqrt{3f(x)} - \sqrt{3f(x) - \dfrac{9}{4}f\!\left(\dfrac{4}{3}x\right)} \ge 1,\ \forall x \in \mathbb{R}$ thì ta luôn có $f(x) \ge k,\ \forall x \in \mathbb{R}$.
2. Cho hàm số $f: (0; +\infty) \to (0; +\infty)$ thỏa mãn $f(2x) \ge x + f(f(x)),\ \forall x > 0$. Chứng minh rằng $f(x) \ge x,\ \forall x > 0$.
3. Tìm tất cả các hàm số $f: \mathbb{R} \to (0; +\infty)$ thỏa mãn đồng thời $f(x+y) \ge f(x)f(y),\ \forall x, y \in \mathbb{R}$ và $f(x) \ge 1 + x,\ \forall x \in \mathbb{R}$.
4. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $\lim_{x\to 0}\dfrac{f(x)}{x} = 1$ và $f(x+y) \le f(x) + f(y),\ \forall x, y \in \mathbb{R}$.
5. Tìm tất cả các hàm số $f: (-1; 1) \to \mathbb{R}$ liên tục thỏa mãn $f(x) = f\!\left(\dfrac{2x}{1+x^2}\right),\ \forall x \in (-1; 1)$.
