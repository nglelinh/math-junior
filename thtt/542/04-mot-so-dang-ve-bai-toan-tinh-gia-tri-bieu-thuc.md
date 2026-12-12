---
layout: thtt_article
title: "Một số dạng về bài toán tính giá trị biểu thức"
slug: mot-so-dang-ve-bai-toan-tinh-gia-tri-bieu-thuc
section: "Diễn đàn dạy học toán"
author: "Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)"
issue: 542
month: 8
year: 2022
magazine_pages: "13–18"
pages: "15–20"
lang: vi
permalink: /thtt/542/mot-so-dang-ve-bai-toan-tinh-gia-tri-bieu-thuc/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/542/photos/sec-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

## 1. ĐẶT VẤN ĐỀ

Bài toán tính giá trị biểu thức thường xuất hiện trong đề thi tuyển sinh vào lớp 10 phổ thông chuyên toán và học sinh giỏi lớp 9 THCS. Đây là dạng toán có cách giải phong phú và linh hoạt, vận dụng nhiều kiến thức toán bậc THCS. Qua theo dõi đề ra của nhiều tỉnh và nhiều năm, bài toán tính giá trị của biểu thức được chúng tôi hệ thống và đề xuất 5 dạng, mỗi dạng có bài toán tổng quát, phương pháp giải, có thí dụ minh họa và bài toán tương tự.

## 2. MỘT SỐ DẠNG VỀ BÀI TOÁN TÍNH GIÁ TRỊ BIỂU THỨC

### 2.1. TÍNH GIÁ TRỊ CỦA ĐA THỨC

**Bài toán 1.** Cho $x = \alpha$ với $\alpha$ là số vô tỉ. Tính giá trị của đa thức $f(x)$ tại $x = \alpha$.

**Phương pháp:**
- Từ $x = \alpha$ suy ra $\alpha$ là nghiệm của đa thức $g(x)$.
- Lấy $f(x)$ chia cho $g(x)$, phần dư là giá trị của đa thức $f(x)$ tại $x = \alpha$.

**Thí dụ 2.1.1.** Cho $x = \dfrac{1}{2 - \sqrt{3}}$. Tính giá trị của đa thức
$$f(x) = x^6 - 2\sqrt{3}x^5 - x^4 + x^3 - 4x^2 + 2x - \sqrt{3}.$$

**Lời giải.** Ta có: $x = \dfrac{1}{2 - \sqrt{3}} \Leftrightarrow x = 2 + \sqrt{3}$
$$\Leftrightarrow x - 2 = \sqrt{3} \Rightarrow x^2 - 4x + 1 = 0.$$
Suy ra $x = \dfrac{1}{2 - \sqrt{3}}$ là nghiệm của đa thức $g(x) = x^2 - 4x + 1$. Thay $\sqrt{3} = x - 2$ vào đa thức $f(x)$ ta có:
$$f(x) = x^6 - 2(x - 2)x^5 - x^4 + x^3 - 4x^2 + 2x - x + 2$$
$$\Leftrightarrow f(x) = -x^6 + 4x^5 - x^4 + x^3 - 4x^2 + x + 2.$$
Lấy đa thức $f(x)$ chia cho đa thức $g(x) = x^2 - 4x + 1$ ta được:
$$f(x) = (x^2 - 4x + 1)(-x^4 + x) + 2.$$
Vậy $f(x) = 2$.

**Thí dụ 2.1.2.** Cho $x = \sqrt[3]{y - \sqrt{y^2 + 1}} + \sqrt[3]{y + \sqrt{y^2 + 1}}$. Tính giá trị của đa thức
$$f(x) = x^4 + x^3 y + 3x^2 - 2y^2 + 1.$$

**Lời giải.** Đặt
$$\begin{cases} u = \sqrt[3]{y - \sqrt{y^2 + 1}} \\ v = \sqrt[3]{y + \sqrt{y^2 + 1}} \end{cases} \Rightarrow \begin{cases} uv = -1 \\ u^3 + v^3 = 2y. \end{cases}$$
Ta có: $x^3 = (u + v)^3 = u^3 + v^3 + 3uv(u + v)$
$$\Rightarrow x^3 = 2y - 3x \Leftrightarrow x^3 + 3x - 2y = 0.$$
Suy ra $x$ là nghiệm của đa thức $g(x) = x^3 + 3x - 2y$. Lấy đa thức $f(x)$ chia cho đa thức $g(x) = x^3 + 3x - 2y$ ta được:
$$f(x) = (x^3 + 3x - 2y)(x + y) + 1.$$
Vậy $f(x) = 1$.

**Thí dụ 2.1.3.** Cho $x = 1 + \sqrt[3]{2} + \sqrt[3]{4}$. Tính giá trị của đa thức $f(x) = x^4 - x^3 - 9x^2 - 7x + 2020$.

**Lời giải.** Ta có:
$$\begin{aligned}
x &= 1 + \sqrt[3]{2} + \sqrt[3]{4} \\
&\Leftrightarrow x(\sqrt[3]{2} - 1) = (\sqrt[3]{2} - 1)(\sqrt[3]{4} + \sqrt[3]{2} + 1) \\
&\Leftrightarrow \sqrt[3]{2}x - x = (\sqrt[3]{2})^3 - 1^3 \\
&\Leftrightarrow \sqrt[3]{2}x = x + 1 \\
&\Leftrightarrow 2x^3 = (x + 1)^3 \\
&\Leftrightarrow x^3 - 3x^2 - 3x - 1 = 0.
\end{aligned}$$
Suy ra $x = 1 + \sqrt[3]{2} + \sqrt[3]{4}$ là nghiệm của đa thức $g(x) = x^3 - 3x^2 - 3x - 1$.

Lấy đa thức $f(x)$ chia cho đa thức $g(x) = x^3 - 3x^2 - 3x - 1$ ta được:
$$f(x) = (x^3 - 3x^2 - 3x - 1)(x + 2) + 2022.$$
Vậy $f(x) = 2022$.

#### BÀI TẬP TƯƠNG TỰ

1. Cho $x = \dfrac{1}{2}\sqrt{\dfrac{\sqrt{2} - 1}{\sqrt{2} + 1}}$. Tính giá trị của đa thức
$$f(x) = (4x^5 + 4x^4 - 5x^3 + 5x - 2)^{2022} + 2023.$$

2. Cho $x = \sqrt[3]{\sqrt{28} + 1} - \sqrt[3]{\sqrt{28} - 1} + 2$. Tính giá trị của đa thức $f(x) = x^3 - 6x^2 + 21x + 2022$.

3. Cho $x = \sqrt[3]{3} + \sqrt[3]{9}$. Tính giá trị của đa thức
$$f(x) = x^4 - 2x^3 - 9x^2 - 6x + 2022.$$

---

### 2.2. BIỂU THỨC ĐỐI XỨNG

**Bài toán 2.** Cho biểu thức $g(a, b) = 0$. Tính giá trị biểu thức $T = f(a, b)$, trong đó $g(a, b)$ và $f(a, b)$ là những biểu thức đối xứng.

**Phương pháp:**
- Đặt $S = a + b, P = ab$.
- Khi đó $g(a, b) = g(S, P) = 0$ và $T = f(a, b) = f(S, P)$.
- Giải phương trình $g(S, P) = 0$, tìm được $S$ và $P$.
- Thay $S$ và $P$ vào biểu thức $T$.

**Thí dụ 2.2.1.** Cho 2 số thực $a, b > 0$ thỏa mãn $(a - 4)^2 + (b - 4)^2 + 2ab = 32$. Tính giá trị của biểu thức $T = a^3 + b^3 + 3(ab - 1)(a + b - 2) + 6ab$.

**Lời giải.** Đặt $S = a + b, P = ab$, ta có:
$$\begin{aligned}
&(a - 4)^2 + (b - 4)^2 + 2ab = 32 \\
&\Leftrightarrow a^2 + b^2 - 8(a + b) + 2ab = 0 \\
&\Leftrightarrow (a + b)^2 - 2ab - 8(a + b) + 2ab = 0 \\
&\Leftrightarrow (a + b)^2 - 8(a + b) = 0
\end{aligned}$$
hay $S^2 - 8S = 0 \Leftrightarrow \begin{cases} S = 0 \text{ (loại)} \\ S = 8 \end{cases}$ *(tức $S = 0$ hoặc $S = 8$, loại $S = 0$)*.

Khi đó:
$$\begin{aligned}
T &= (a + b)^3 - 3ab(a + b) + 3\big[ab(a + b) - 2ab - (a + b)\big] + 6ab \\
&= S^3 - 3SP + 3SP - 6P - 3S + 6P \\
&= S^3 - 3S = 8^3 - 3 \cdot 8 = 488.
\end{aligned}$$

**Thí dụ 2.2.2.** Cho 2 số thực phân biệt $a, b$ thỏa mãn $a^3 + b^3 = a^2 b^2 (ab - 3)$. Tính giá trị của biểu thức $T = a + b - ab + 2022$.

**Lời giải.** Ta có $a^3 + b^3 = (a + b)^3 - 3ab(a + b)$. Đặt $S = a + b, P = ab$. Từ giả thiết ta suy ra:
$$\begin{aligned}
S^3 - 3PS = P^2(P - 3) &\Leftrightarrow S^3 - P^3 - 3P(S - P) = 0 \\
&\Leftrightarrow (S - P)(S^2 + PS + P^2 - 3P) = 0.
\end{aligned}$$
Do
$$\begin{aligned}
S^2 + PS + P^2 - 3P &= (a + b)^2 + ab(a + b) + a^2 b^2 - 3ab \\
&= (a - b)^2 + 4ab + ab^2 + a^2 b + a^2 b^2 - 3ab \\
&= \frac{1}{2}\left[(a - b)^2 + a^2(1 + b)^2 + b^2(1 + a)^2\right] > 0
\end{aligned}$$
nên $S - P = 0 \Rightarrow a + b - ab = 0$. Vậy $T = 2022$.

**Thí dụ 2.2.3.** Cho 2 số thực $a, b$ không âm thỏa mãn $(a + 1)(b + 1) = 2$. Tính giá trị biểu thức
$$T = \sqrt{a^2 + b^2 - \sqrt{2(a^2 + 1)(b^2 + 1)} + 2} + ab.$$

**Lời giải.** $(a + 1)(b + 1) = 2 \Leftrightarrow ab + a + b = 1$.

Đặt $S = a + b, P = ab \Rightarrow S + P = 1$.

Ta có:
$$\begin{aligned}
T &= \sqrt{(a + b)^2 - 2ab - \sqrt{2\left[(a + b)^2 - 2ab + (ab)^2 + 1\right]} + 2} + ab \\
&= \sqrt{S^2 - 2P - \sqrt{2(S^2 - 2P + P^2 + 1)} + 2} + P \\
&= \sqrt{S^2 - 2P - \sqrt{2\big(S^2 + (P - 1)^2\big)} + 2} + P \\
&= \sqrt{S^2 - 2(P + S) + 2} + P \\
&= \sqrt{S^2 - 2 + 2} + P \\
&= S + P = 1.
\end{aligned}$$

#### BÀI TẬP TƯƠNG TỰ

1. Cho 2 số thực $a, b$ thỏa mãn $(a + b)^3 + a + b = 2$. Tính giá trị của biểu thức
$$T = 3(a^4 + b^4) - 2(a^2 + b^2) - 6a^2 b^2 + 8ab + 1.$$

2. Cho 2 số thực $a, b$ thỏa mãn $ab = 1, a + b \ne 0$. Tính giá trị của biểu thức
$$T = \frac{1}{(a + b)^3}\left(\frac{1}{a^3} + \frac{1}{b^3}\right) + \frac{1}{(a + b)^4}\left(\frac{1}{a^2} + \frac{1}{b^2}\right) + \frac{1}{(a + b)^5}\left(\frac{1}{a} + \frac{1}{b}\right).$$

3. Cho $a, b$ là 2 số thực dương thỏa mãn $a + b = 2020$. Tính giá trị của biểu thức
$$T = \sqrt{2\left(\sqrt{a^2 + b^2} - a\right)\left(\sqrt{a^2 + b^2} - b\right)} + \sqrt{a^2 + b^2}.$$

---

### 2.3. BIỂU THỨC THUẦN NHẤT

**Bài toán 3.** Cho biểu thức $g(a, b) = 0$. Tính giá trị biểu thức $P = f(a, b)$, trong đó $g(a, b)$ và $f(a, b)$ là những biểu thức thuần nhất.

**Phương pháp:**
- Đặt $t = \dfrac{a}{b}$ hoặc $t = \dfrac{b}{a}$. Khi đó $g(a, b) = g(t) = 0$ và $P = f(a, b) = f(t)$.
- Giải phương trình $g(t) = 0$, tìm được $t$.
- Thay $t$ vào biểu thức $P$.

**Thí dụ 2.3.1.** Cho 2 số thực $a, b$ khác không, $b \ne -2a$ và thỏa mãn $\dfrac{2}{a} + \dfrac{1}{b} = \dfrac{1}{2a + b}$. Tính giá trị của biểu thức $P = \dfrac{a^2}{b^2} + \dfrac{b^2}{a^2}$.

**Lời giải.** Ta có:
$$\begin{aligned}
\frac{2}{a} + \frac{1}{b} = \frac{1}{2a + b} &\Leftrightarrow (2b + a)(2a + b) = ab \\
&\Leftrightarrow 4ab + 2b^2 + 2a^2 + ab = ab \\
&\Leftrightarrow a^2 + 2ab + b^2 = 0 \\
&\Leftrightarrow \left(\frac{a}{b}\right)^2 + 2\frac{a}{b} + 1 = 0.
\end{aligned}$$
Đặt $t = \dfrac{a}{b}$ ta có: $t^2 + 2t + 1 = 0 \Leftrightarrow t = -1$.

Vậy $P = t^2 + \dfrac{1}{t^2} = 2$.

**Thí dụ 2.3.2.** Cho 2 số thực $a, b$ sao cho $|a| \ne |b|$ và $ab \ne 0$ thỏa mãn $\dfrac{a - b}{a^2 + ab} + \dfrac{a + b}{a^2 - ab} = \dfrac{3a - b}{a^2 - b^2}$. Tính giá trị của biểu thức $P = \dfrac{a^3 + 2a^2 b + 3b^3}{2a^3 + ab^2 + b^3}$.

**Lời giải.**
$$\begin{aligned}
\frac{a - b}{a^2 + ab} + \frac{a + b}{a^2 - ab} = \frac{3a - b}{a^2 - b^2} &\Leftrightarrow (a - b)^2 + (a + b)^2 = a(3a - b) \\
&\Leftrightarrow a^2 - ab - 2b^2 = 0 \\
&\Leftrightarrow \left(\frac{a}{b}\right)^2 - \frac{a}{b} - 2 = 0.
\end{aligned}$$
Đặt $t = \dfrac{a}{b}, t \ne \pm 1$ ta có: $t^2 - t - 2 = 0 \Leftrightarrow t = 2$ hoặc $t = -1$ (loại).

Vậy $P = \dfrac{t^3 + 2t^2 + 3}{2t^3 + t + 1} = \dfrac{2^3 + 2 \cdot 2^2 + 3}{2 \cdot 2^3 + 2 + 1} = 1$.

**Thí dụ 2.3.3.** Cho 3 số thực $a, b, c$ sao cho $a > b > 0$ và $c \ne 0$ thỏa mãn $(a - b)(a^2 + b^2) = 13c$ và $(a + b)(a^2 - b^2) = 25c$. Tính giá trị của biểu thức $P = \dfrac{3a^4 + 2a^2 b^2 + b^4}{a^4 + a^2 b^2 + 2b^4}$.

**Lời giải.** Ta có:
$$\begin{cases} (a - b)(a^2 + b^2) = 13c \\ (a + b)(a^2 - b^2) = 25c \end{cases} \Rightarrow \frac{(a + b)(a^2 - b^2)}{(a - b)(a^2 + b^2)} = \frac{25}{13}$$
$$\Leftrightarrow \frac{(a + b)^2}{a^2 + b^2} = \frac{25}{13} \Leftrightarrow 6a^2 - 13ab + 6b^2 = 0 \Leftrightarrow 6\left(\frac{a}{b}\right)^2 - 13\frac{a}{b} + 6 = 0.$$
Đặt $t = \dfrac{a}{b}$ ta có $6t^2 - 13t + 6 = 0 \Leftrightarrow t = \dfrac{3}{2}$, $t = \dfrac{2}{3}$ (loại). Vậy
$$P = \frac{3t^4 + 2t^2 + 1}{t^4 + t^2 + 2} = \frac{3\left(\frac{3}{2}\right)^4 + 2\left(\frac{3}{2}\right)^2 + 1}{\left(\frac{3}{2}\right)^4 + \left(\frac{3}{2}\right)^2 + 2} = \frac{331}{149}.$$
*(Ghi chú: Bản in tạp chí viết mẫu số có hệ số $2$ ở số hạng đầu và kết quả $\frac{331}{230}$.)*

#### BÀI TẬP TƯƠNG TỰ

1. Cho 3 số thực $a, b, c$ thỏa mãn $3a - b = 2c$ và $2a + b = 7c$. Tính giá trị của biểu thức $P = \dfrac{a^2 - 2ab}{a^2 + b^2}$.

2. Cho 2 số thực $a, b$ khác không thỏa mãn $\dfrac{2}{a} + \dfrac{1}{b} = \dfrac{1}{2a + b}$. Tính giá trị của biểu thức
$$P = \frac{(a + 2b)(a^2 - 3b^2)}{(2a + b)(a^2 + b^2)}.$$

3. Cho 3 số thực $a, b, c$ sao cho $a \cdot b \ne 0$ thỏa mãn $2a(a^2 + b^2) = bc$ và $b(a^2 + 15b^2) = 6ac$. Tính giá trị của biểu thức $P = \dfrac{a^4 + 6a^2 b^2 + 15b^4}{15a^4 + b^4}$.

---

### 2.4. DÙNG HẰNG ĐẲNG THỨC

**Bài toán 4.** Cho các số thực $a, b, c$ thỏa mãn $a + b + c = 0$ hoặc $a^3 + b^3 + c^3 = 3abc$. Tính giá trị biểu thức $P = f(a, b, c)$.

**Phương pháp:**
- Ta có:
$$(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a);$$
$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).$$
- Nếu $a + b + c = 0$ thì $a^3 + b^3 + c^3 = 3abc$.
- Ta có: $a^3 + b^3 + c^3 = 3abc \Leftrightarrow (a + b + c)\big[(a - b)^2 + (b - c)^2 + (c - a)^2\big] = 0 \Leftrightarrow a + b + c = 0$ hoặc $a = b = c$.

**Thí dụ 2.4.1.** Cho các số thực $a, b, c$ khác không thỏa mãn $a + b + c = 0$. Tính giá trị biểu thức
$$P = \frac{a^4}{a^4 - (b^2 - c^2)^2} + \frac{b^4}{b^4 - (c^2 - a^2)^2} + \frac{c^4}{c^4 - (a^2 - b^2)^2}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
a^4 - (b^2 - c^2)^2 &= (a^2 + b^2 - c^2)(a^2 + c^2 - b^2) \\
&= \big[(a + b)^2 - 2ab - c^2\big]\big[(a + c)^2 - 2ac - b^2\big] \\
&= (c^2 - 2ab - c^2)(b^2 - 2ac - b^2) = 4a^2 bc.
\end{aligned}$$
Suy ra: $\dfrac{a^4}{a^4 - (b^2 - c^2)^2} = \dfrac{a^2}{4bc}$.

Tương tự: $\dfrac{b^4}{b^4 - (c^2 - a^2)^2} = \dfrac{b^2}{4ac}$ và $\dfrac{c^4}{c^4 - (a^2 - b^2)^2} = \dfrac{c^2}{4ba}$.

Do đó:
$$P = \frac{1}{4}\left(\frac{a^2}{bc} + \frac{b^2}{ca} + \frac{c^2}{ab}\right) = \frac{1}{4} \cdot \frac{a^3 + b^3 + c^3}{abc} = \frac{1}{4} \cdot \frac{3abc}{abc} = \frac{3}{4}.$$

**Thí dụ 2.4.2.** Cho các số thực $a, b, c$ khác không thỏa mãn $a + b + c = 0$. Tính giá trị biểu thức
$$P = \left(\frac{a}{b - c} + \frac{b}{c - a} + \frac{c}{a - b}\right)\left(\frac{b - c}{a} + \frac{c - a}{b} + \frac{a - b}{c}\right).$$

**Lời giải.**
$$\begin{aligned}
P &= 1 + \frac{a}{b - c}\left(\frac{c - a}{b} + \frac{a - b}{c}\right) + 1 + \frac{b}{c - a}\left(\frac{b - c}{a} + \frac{a - b}{c}\right) + 1 + \frac{c}{a - b}\left(\frac{b - c}{a} + \frac{c - a}{b}\right) \\
&= 3 + \frac{a}{b - c} \cdot \frac{c^2 - ca + ab - b^2}{bc} + \frac{b}{c - a} \cdot \frac{a^2 + bc - ab - c^2}{ac} + \frac{c}{a - b} \cdot \frac{b^2 - cb + ac - a^2}{ab} \\
&= 3 + \frac{a}{b - c} \cdot \frac{(c - b)(c + b - a)}{bc} + \frac{b}{c - a} \cdot \frac{(a - c)(a + c - b)}{ca} + \frac{c}{a - b} \cdot \frac{(b - a)(b + a - c)}{ab} \\
&= 3 + \frac{2a^2}{bc} + \frac{2b^2}{ca} + \frac{2c^2}{ab} = 3 + 2\frac{a^3 + b^3 + c^3}{abc} = 3 + 2\frac{3abc}{abc} = 9.
\end{aligned}$$

**Thí dụ 2.4.3.** Cho các số thực $a, b, c$ đôi một khác nhau thỏa mãn $a^3 + b^3 + c^3 = 3abc$ và $abc \ne 0$. Tính giá trị biểu thức
$$P = \frac{ab^2}{a^2 + b^2 - c^2} + \frac{bc^2}{b^2 + c^2 - a^2} + \frac{ca^2}{c^2 + a^2 - b^2}.$$

**Lời giải.** Do $a^3 + b^3 + c^3 = 3abc$ và $a, b, c$ đôi một khác nhau nên $a + b + c = 0$.

Ta có: $a + b + c = 0 \Leftrightarrow a + b = -c \Rightarrow a^2 + b^2 + 2ab = c^2 \Rightarrow a^2 + b^2 - c^2 = -2ab$.

Tương tự: $b^2 + c^2 - a^2 = -2bc$; $c^2 + a^2 - b^2 = -2ca$.

Do đó:
$$P = \frac{ab^2}{-2ab} + \frac{bc^2}{-2bc} + \frac{ca^2}{-2ca} = -\frac{1}{2}(b + c + a) = 0.$$

#### BÀI TẬP TƯƠNG TỰ

1. Cho các số thực $a, b, c$ khác không thỏa mãn $a + b + c = 0$. Tính giá trị biểu thức
$$P = \frac{a^2}{b^2 + c^2 - a^2} + \frac{b^2}{c^2 + a^2 - b^2} + \frac{c^2}{a^2 + b^2 - c^2}.$$

2. Cho các số thực $a, b, c$ khác không thỏa mãn $ab + bc + ca = 0$. Tính giá trị biểu thức
$$P = \frac{bc}{a^2} + \frac{ca}{b^2} + \frac{ab}{c^2}.$$

**Bài toán 5.** Cho các số thực $a, b, c$ thỏa mãn $ab + bc + ca = k$. Tính giá trị biểu thức $P = f(a, b, c, k)$.

**Phương pháp:**
- Bài toán thường xuất hiện số hạng $a^2 + k$, $b^2 + k$ và $c^2 + k$.
- Khi đó $a^2 + k = a^2 + ab + bc + ca = (a + b)(a + c)$.

**Thí dụ 2.4.4.** Cho các số thực $a, b, c$ thỏa mãn $ab + bc + ca = 2022$. Tính giá trị biểu thức
$$P = \frac{a^2 - bc}{a^2 + 2022} + \frac{b^2 - ca}{b^2 + 2022} + \frac{c^2 - ab}{c^2 + 2022}.$$

**Lời giải.** Ta có: $a^2 + 2022 = a^2 + ab + bc + ca = (a + b)(a + c)$.

Tương tự: $b^2 + 2022 = (b + a)(b + c)$; $c^2 + 2022 = (c + b)(c + a)$.

Do đó:
$$P = \frac{a^2 - bc}{(a + b)(a + c)} + \frac{b^2 - ca}{(b + c)(b + a)} + \frac{c^2 - ab}{(c + a)(c + b)} = \frac{(a^2 - bc)(b + c) + (b^2 - ca)(c + a) + (c^2 - ab)(a + b)}{(a + b)(b + c)(c + a)} = 0.$$

**Thí dụ 2.4.5.** Cho $a, b, c$ là các số thực dương thỏa mãn $ab + bc + ca = 1$. Tính giá trị biểu thức
$$P = a\sqrt{\frac{(1 + b^2)(1 + c^2)}{1 + a^2}} + b\sqrt{\frac{(1 + c^2)(1 + a^2)}{1 + b^2}} + c\sqrt{\frac{(1 + a^2)(1 + b^2)}{1 + c^2}}.$$

**Lời giải.** Ta có:
$$1 + a^2 = (a + b)(a + c); \quad 1 + b^2 = (b + a)(b + c); \quad 1 + c^2 = (c + b)(c + a).$$
Do đó:
$$\begin{aligned}
P &= a\sqrt{\frac{(b + c)^2(c + a)(b + a)}{(a + b)(a + c)}} + b\sqrt{\frac{(a + c)^2(a + b)(c + b)}{(a + b)(b + c)}} + c\sqrt{\frac{(b + a)^2(a + c)(b + c)}{(c + b)(c + a)}} \\
&= a(b + c) + b(a + c) + c(a + b) = 2(ab + bc + ca) = 2.
\end{aligned}$$
Vậy $P = 2$.

---

### 2.5. MỘT SỐ DẠNG KHÁC

**Thí dụ 2.5.1.** Cho các số thực $a, b, c$ đôi một khác nhau, khác không thỏa mãn
$$a + \frac{1}{b} = b + \frac{1}{c} = c + \frac{1}{a} = x, \quad x \in \mathbb{R}.$$
Tính giá trị biểu thức $P = abcx$.

**Lời giải.** Từ giả thiết suy ra: $ab + 1 = bx, bc + 1 = cx, ca + 1 = ax$
$$\Rightarrow bx^2 = abx + x = (ac + 1)b + x = abc + b + x \Rightarrow b(x^2 - 1) = abc + x.$$
Tương tự: $c(x^2 - 1) = abc + x$; $a(x^2 - 1) = abc + x$.

Suy ra: $b(x^2 - 1) = c(x^2 - 1) = a(x^2 - 1)$.

Do $a, b, c$ đôi một khác nhau nên $x^2 - 1 = 0 \Rightarrow x^2 = 1$. Khi đó: $abc + x = 0 \Leftrightarrow abc = -x$.

Vậy $P = abcx = -x^2 = -1$.

**Thí dụ 2.5.2.** Cho các số thực $a, b, c$ đôi một khác nhau, thỏa mãn $a^2 + b = b^2 + c = c^2 + a$. Tính giá trị biểu thức
$$P = (a + b - 1)(b + c - 1)(c + a - 1).$$

**Lời giải.** Ta có: $a^2 + b = b^2 + c = c^2 + a$
$$\Leftrightarrow \begin{cases} a^2 - b^2 = c - b \\ b^2 - c^2 = a - c \\ c^2 - a^2 = b - a \end{cases} \Leftrightarrow \begin{cases} (a - b)(a + b) = c - b \\ (b - c)(b + c) = a - c \\ (c - a)(c + a) = b - a \end{cases}$$
$$\Leftrightarrow \begin{cases} a + b = \dfrac{c - b}{a - b} \\ b + c = \dfrac{a - c}{b - c} \\ c + a = \dfrac{b - a}{c - a} \end{cases} \Leftrightarrow \begin{cases} a + b - 1 = \dfrac{c - a}{a - b} \\ b + c - 1 = \dfrac{a - b}{b - c} \\ c + a - 1 = \dfrac{b - c}{c - a}. \end{cases}$$
Vậy $P = (a + b - 1)(b + c - 1)(c + a - 1) = 1$.

**Thí dụ 2.5.3.** Cho $a, b, c$ là các số thực dương, thỏa mãn $a + b + c + \sqrt{abc} = 4$. Tính giá trị biểu thức
$$P = \sqrt{a(4 - b)(4 - c)} + \sqrt{b(4 - c)(4 - a)} + \sqrt{c(4 - a)(4 - b)} - \sqrt{abc}.$$

**Lời giải.** Ta có:
$$a(4 - b)(4 - c) = a\big[16 - 4(b + c) + bc\big] = 16a - 4a(b + c) + abc.$$
Theo giả thiết $a + b + c + \sqrt{abc} = 4 \Leftrightarrow b + c = 4 - a - \sqrt{abc}$.

Do đó:
$$a(4 - b)(4 - c) = 16a - 4a(4 - a - \sqrt{abc}) + abc = 4a^2 + 4a\sqrt{abc} + abc = (2a + \sqrt{abc})^2.$$
Suy ra: $\sqrt{a(4 - b)(4 - c)} = 2a + \sqrt{abc}$.

Tương tự: $\sqrt{b(4 - c)(4 - a)} = 2b + \sqrt{abc}$; $\sqrt{c(4 - a)(4 - b)} = 2c + \sqrt{abc}$.

Vậy $P = 2(a + b + c) + 2\sqrt{abc} = 2(4 - \sqrt{abc}) + 2\sqrt{abc} = 8$.

## 3. KẾT LUẬN

- Do khuôn khổ bài báo nên không thể hệ thống hết được các dạng về bài toán tính giá trị của biểu thức, bài viết chỉ hệ thống và đề xuất được 5 dạng và đưa thêm một số dạng khác, thông qua một số thí dụ hay.
- Một số ví dụ trong bài viết có thể có những cách giải khác ngắn gọn hơn.
- Chúng tôi xin chân thành cám ơn các tác giả có bài toán mà bài báo trích dẫn.
