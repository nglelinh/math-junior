---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/474 – T12/474, L1/474 – L2/474)"
slug: "07-giai-bai-ky-truoc-474"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 478
month: 4
year: 2017
magazine_pages: "18–26"
lang: vi
permalink: /thtt/478/07-giai-bai-ky-truoc-474/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/474 (*Việt Hải*)
*Chứng minh không tồn tại hai số tự nhiên $a, b > 1$ nguyên tố cùng nhau sao cho $a^{2007} + b^{2007} \vdots a^{2006} + b^{2006}$.*

**Lời giải.** Giả sử tồn tại $a > b > 1$, $(a, b) = 1$ thỏa mãn $a^{2007} + b^{2007} = k(a^{2006} + b^{2006})$ ($k > 1$). Suy ra $a^{2006}(a - k) = b^{2006}(k - b)$. Nếu $a \le k$ thì $k \le b$, vô lí. Nếu $a > k > b$: vì $(a^{2006}, b^{2006}) = 1$ nên $a^{2006} \mid (k - b) \Rightarrow k > a^{2006} > a$, mâu thuẫn. Vậy không tồn tại $a, b$ thỏa mãn.

---

### Bài T2/474 (*Nguyễn Xuân Bình*)
*Tìm các số nguyên tố $a, b, c, d, e$ sao cho $a^4 + b^4 + c^4 + d^4 + e^4 = abcde$.*

**Lời giải.** Với mọi $n \in \mathbb{N}$, $n^4 \equiv 0 \pmod 5$ nếu $5 \mid n$, và $n^4 \equiv 1 \pmod 5$ nếu $5 \nmid n$.
- Nếu không số nào chia hết cho $5$: VT $\equiv 5 \equiv 0 \pmod 5$, suy ra $5 \mid abcde$, vô lí.
- Do đó có ít nhất một số bằng $5$, giả sử $a = 5$. Khi đó $5^4 + b^4 + c^4 + d^4 + e^4 = 5bcde \Rightarrow b^4 + c^4 + d^4 + e^4 \vdots 5$. Vì mỗi lũy thừa bậc $4$ chia $5$ dư $0$ hoặc $1$, suy ra cả bốn số đều chia hết cho $5$, nên $a = b = c = d = e = 5$.

---

### Bài T3/474 (*Nguyễn Anh Dũng*)
*Cho $f(x) = a^{2016}x^2 + bx + a^{2016}c - 1$ ($a, b, c \in \mathbb{Z}$). Giả sử $f(x) = -2$ có hai nghiệm nguyên dương. Chứng minh $A = \frac{f^2(1) + f^2(-1)}{2}$ là hợp số.*

**Lời giải.** PT $a^{2016}x^2 + bx + a^{2016}c + 1 = 0$ có hai nghiệm nguyên dương $x_1, x_2$. Theo Viète, $x_1 x_2 = c + \frac{1}{a^{2016}} \in \mathbb{Z} \Rightarrow a^{2016} = 1$. Khi đó $x_1 + x_2 = -b$, $x_1 x_2 = c + 1$, và $f(1) = b + c$, $f(-1) = -b + c$. Vậy
$$A = b^2 + c^2 = (x_1 + x_2)^2 + (x_1 x_2 - 1)^2 = (x_1^2 + 1)(x_2^2 + 1).$$
Vì $x_1, x_2 \ge 1$ nên $x_1^2 + 1 > 1$ và $x_2^2 + 1 > 1$, suy ra $A$ là hợp số.

---

### Bài T4/474 (*Nguyễn Thanh Hồng*)
*Cho tam giác $ABC$, $(I)$ là đường tròn nội tiếp tiếp xúc $BC$ tại $D$. Đường thẳng qua $D$ vuông góc với $AI$ cắt $IB, IC$ tại $P, Q$. Chứng minh $B, C, P, Q$ cùng thuộc một đường tròn có tâm thuộc $AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/giai474-t4.svg' | relative_url }}" alt="Hình minh họa Bài T4/474">
</figure>

**Lời giải.** Gọi $E, F$ là tiếp điểm của $(I)$ với $CA, AB$; $M, N$ là giao điểm của $BI, CI$ với $EF$. Ta có $\widehat{BMC} = \widehat{BNC} = 90^\circ$ (Bổ đề 1), nên $B, C, M, N$ đồng viên. Vì $PQ \parallel EF \equiv MN$ nên $B, C, P, Q$ cùng thuộc đường tròn tâm $S$.

Gọi $X, Y$ là hình chiếu của $S$ trên $BI, CI$; $Z, T$ là hình chiếu của $A$ trên $BI, CI$; $H, K$ là giao điểm của $BI, CI$ với $DF, DE$. Tứ giác $HKZT$ nội tiếp nên $\widehat{BZD} = \widehat{QTD}$, suy ra $\Delta BDZ \sim \Delta QDT$. Do $X, Y$ là trung điểm $BH, QK$ nên $\frac{\overline{XZ}}{\overline{XH}} = \frac{\overline{YT}}{\overline{YK}}$. Kết hợp $XS \parallel ZA \parallel HD$ và $SY \parallel TA \parallel DK$, suy ra $S, A, D$ thẳng hàng.

---

### Bài T5/474 (*Trần Hữu Nam*)
*Tìm tất cả số thực $k$ sao cho với mọi $a, b, c \ge 0$: $[a + k(b - c)][b + k(c - a)][c + k(a - b)] \le abc$.*

**Lời giải.** Rõ ràng $k = 0$ thỏa mãn.
- Nếu $k > 0$: cho $c = 0 \Rightarrow (a + kb)(b - ka)k(a - b) \le 0$. Chọn $a = 2, b = k + 1 \Rightarrow (1 - k)^2 \le 0 \Rightarrow k = 1$.
- Nếu $k < 0$: đặt $k' = -k > 0$ và đổi vai trò $b, c$, quy về $k' = 1 \Rightarrow k = -1$.

Với $k = \pm 1$, BĐT trở thành $(a + b - c)(b + c - a)(c + a - b) \le abc$. Giả sử $a \ge b \ge c$: nếu $b + c - a \le 0$ thì VT $\le 0 \le$ VP; nếu $b + c - a > 0$ thì $bc \ge a(b + c - a) \Rightarrow abc \ge [a^2 - (b - c)^2](b + c - a)$. Vậy $k \in \{-1; 0; 1\}$.

---

### Bài T6/474 (*Phạm Thị Bạch Ngọc*)
*Tìm giá trị nhỏ nhất của $f(x) = \sqrt{x^2 - 2x + 2} + \sqrt{x^2 - 8x + 32} + \sqrt{x^2 - 6x + 25} + \sqrt{x^2 - 4x + 20} + \sqrt{x^2 - 10x + 26}$.*

**Lời giải.** Viết lại:
$$f(x) = \left(\sqrt{(x - 1)^2 + 1} + \sqrt{(5 - x)^2 + 1}\right) + \left(\sqrt{(x - 4)^2 + 4^2} + \sqrt{(2 - x)^2 + 4^2}\right) + \sqrt{(x - 3)^2 + 4^2}.$$
Áp dụng BĐT Minkowski $\sqrt{u_1^2 + v_1^2} + \sqrt{u_2^2 + v_2^2} \ge \sqrt{(u_1 + u_2)^2 + (v_1 + v_2)^2}$, ta được:
$$f(x) \ge \sqrt{4^2 + 2^2} + \sqrt{2^2 + 8^2} + 4 = 2\sqrt{5} + 2\sqrt{17} + 4.$$
Dấu bằng xảy ra tại $x = 3$. Vậy $\min f = 2(\sqrt{5} + \sqrt{17} + 2)$. *(Có thể dùng BĐT vectơ cho kết quả tương tự).*

---

### Bài T7/474 (*Nguyễn Minh Đức*)
*Phương trình $\log_{\frac{5\pi}{2}} x = \cos x$ có bao nhiêu nghiệm?*

**Lời giải.** Đặt $a = \frac{5\pi}{2} > 1$, $f(x) = \log_a x$, $g(x) = \cos x$ ($x > 0$).
- Trên $(0, \pi]$: $f$ tăng, $g$ giảm, $f(1) < g(1)$, $f(\pi) > g(\pi) \Rightarrow$ $1$ nghiệm $x_1$.
- Trên $(\pi, \frac{3\pi}{2}]$: $f(x) > 0 \ge g(x) \Rightarrow$ vô nghiệm.
- Trên $(\frac{3\pi}{2}, 6]$: $h'(x) = \frac{1}{x\ln a} + \sin x < 0$, $h(5)h(6) < 0 \Rightarrow$ $1$ nghiệm $x_2$.
- Trên $(6, 2\pi]$: $\log_a x \le \log_a 2\pi < \cos 6 < \cos x \Rightarrow$ vô nghiệm.
- Trên $(2\pi, \frac{5\pi}{2}]$: $f$ tăng, $g$ giảm, $f(2\pi) < 1 = g(2\pi)$, $f(\frac{5\pi}{2}) > 0 = g(\frac{5\pi}{2}) \Rightarrow$ $1$ nghiệm $x_3$.
- Trên $(\frac{5\pi}{2}, +\infty)$: $f(x) > 1 \ge g(x) \Rightarrow$ vô nghiệm.

Vậy phương trình có đúng $3$ nghiệm phân biệt.

---

### Bài T8/474 (*Hồ Quang Vinh*)
*Cho tứ diện $SABC$ có $SA, SB, SC$ đôi một vuông góc. Mặt phẳng $(P)$ qua trọng tâm $G$ cắt $SA, SB, SC$ tại $A_1, B_1, C_1$. Chứng minh $\frac{1}{SA_1^2} + \frac{1}{SB_1^2} + \frac{1}{SC_1^2} \ge \frac{4}{R^2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/giai474-t8.svg' | relative_url }}" alt="Hình minh họa Bài T8/474">
</figure>

**Lời giải.** Ta có $\overrightarrow{SG} = \frac{1}{4}\left(\frac{SA}{SA_1}\overrightarrow{SA_1} + \frac{SB}{SB_1}\overrightarrow{SB_1} + \frac{SC}{SC_1}\overrightarrow{SC_1}\right)$. Vì $G, A_1, B_1, C_1$ đồng phẳng nên $\frac{SA}{SA_1} + \frac{SB}{SB_1} + \frac{SC}{SC_1} = 4$. Theo BĐT Bunyakovsky và hệ thức $4R^2 = SA^2 + SB^2 + SC^2$:
$$16 = \left(\frac{SA}{SA_1} + \frac{SB}{SB_1} + \frac{SC}{SC_1}\right)^2 \le (SA^2 + SB^2 + SC^2)\left(\frac{1}{SA_1^2} + \frac{1}{SB_1^2} + \frac{1}{SC_1^2}\right) \Rightarrow \sum \frac{1}{SA_1^2} \ge \frac{4}{R^2}.$$

---

### Bài T9/474 (*Nguyễn Văn Mậu*)
*Tìm phần nguyên của $T = \frac{2}{1}\cdot\frac{4}{3}\cdot\frac{6}{5}\cdots\frac{2016}{2015}$.*

**Lời giải.** Ta có $T = \prod_{k=0}^{1007} \frac{2k+2}{2k+1}$. Chứng minh được:
$$\frac{2k+2}{2k+1} < \sqrt[4]{\frac{k+1}{k}\cdot\frac{2k+3}{2k+1}}, \qquad \frac{2k+2}{2k+1}\cdot\frac{2k}{2k-1} > \sqrt{\frac{k+1}{k}\cdot\frac{2k+1}{2k-1}}.$$
Nhân các BĐT tương ứng ta thu được:
$$T < \frac{8}{3}\sqrt[4]{\frac{1008 \times 2017}{2 \times 5}} < 57, \qquad T > \frac{2}{1}\cdot\frac{4}{3} \times 21 = 56.$$
Suy ra $56 < T < 57$, nên $[T] = 56$.

---

### Bài T10/474 (*Vũ Đình Hòa*)
*Cho dãy tăng nghiêm ngặt $(a_n)$ các số nguyên dương sao cho $\left(\frac{a_n}{n}\right)$ bị chặn. Chứng minh $(a_n)$ chứa vô hạn số có $2015$ chữ số $9$ liên tiếp.*

**Lời giải.** Chỉ cần chứng minh dãy chứa ít nhất một số như vậy. Vì $\frac{a_n}{n} \le M$ nên $\sum_{i=1}^n \frac{1}{a_i} \ge \frac{1}{M}\sum_{i=1}^n \frac{1}{i} \to +\infty$ (phân kỳ). Mặt khác, trong hệ cơ số $m = 10^{2015}$, tổng nghịch đảo của mọi dãy số không chứa chữ số $m - 1$ đều bị chặn trên bởi $m(m - 1)$. Do đó phải có ít nhất một $a_i$ chứa chữ số $m - 1$ trong cơ số $10^{2015}$, tức chứa $2015$ chữ số $9$ liên tiếp.

---

### Bài T11/474 (*Đặng Hùng Thắng*)
*Tính số cách điền $0, 1$ vào bảng $1 \times n$ ($n \ge 3$) sao cho không có $3$ ô liên tiếp giống nhau.*

**Lời giải.** *(Theo Lê Cẩm Thanh Hà, THPT chuyên Quốc học Huế)*. Xét dãy nhị phân thỏa mãn độ dài $n + 2$:
- Nếu $2$ bít cuối giống nhau: bỏ $2$ bít cuối được dãy thỏa mãn độ dài $n$ ($a_n$ cách).
- Nếu $2$ bít cuối khác nhau: bỏ bít cuối được dãy thỏa mãn độ dài $n + 1$ ($a_{n+1}$ cách).

Suy ra $a_{n+2} = a_{n+1} + a_n$ với $a_3 = 6, a_4 = 10$. Giải phương trình sai phân thu được:
$$a_n = \frac{1}{2^n\sqrt{5}}\left[(1 + \sqrt{5})^{n+1} - (1 - \sqrt{5})^{n+1}\right].$$

---

### Bài T12/474 (*Nguyễn Minh Hà*)
*Cho tam giác $ABC$, chứng minh $\sqrt{2}\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right) \ge \sqrt{\sin\frac{A}{2}} + \sqrt{\sin\frac{B}{2}} + \sqrt{\sin\frac{C}{2}}$.*

**Lời giải.** Đặt $x = 2\sin\frac{A}{2}, y = 2\sin\frac{B}{2}, z = 2\sin\frac{C}{2} > 0$, ta có $x^2 + y^2 + z^2 + xyz = 4$. BĐT tương đương:
$$(1 - x)(1 - y)(1 - z) + (1 - \sqrt{yz})^2 + (1 - \sqrt{zx})^2 + (1 - \sqrt{xy})^2 \ge 0.$$
Giả sử $z = \max\{x, y, z\} \Rightarrow 1 \le z < 2$. Ta có $(1 - x)(1 - y)(1 - z) + (1 - \sqrt{xy})^2 \ge (1 - \sqrt{xy})^2(2 - z) \ge 0$. Đẳng thức xảy ra khi $\Delta ABC$ đều.

---

### Bài L1/474 (*Đinh Thị Thái Quỳnh*)
*Đoạn mạch $AB$ như hình a: $u_{AB} = U_0\cos 100\pi t\text{ (V)}$, $R = 70\,\Omega$, cuộn dây $(L, r)$, tụ $C$ biến thiên. Đồ thị $U_{MN}(Z_C)$ như hình b. Tính $L, r$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/giai474-l1.svg' | relative_url }}" alt="Mạch điện và đồ thị Bài L1/474">
</figure>

**Lời giải.** Ta có:
$$U_{MN} = \frac{U_{AB}\sqrt{r^2 + (Z_L - Z_C)^2}}{\sqrt{(R + r)^2 + (Z_L - Z_C)^2}} = \frac{U_{AB}}{\sqrt{\frac{R^2 + 2rR}{r^2 + (Z_L - Z_C)^2} + 1}}.$$
- $U_{MN\min}$ khi $Z_L = Z_C = 150\,\Omega \Rightarrow L = \frac{1,5}{\pi}\text{ H}$.
- Khi $Z_C \to \infty \Rightarrow U_{MN} \to U_{AB} = 85\text{ V}$.
- Tại cực tiểu: $45,3 = \frac{85 \cdot r}{70 + r} \Rightarrow r \approx 80\,\Omega$.

---

### Bài L2/474 (*Nguyễn Xuân Quang*)
*Hai vật đồng thời xuất phát ở $A$ (ném xiên góc $\alpha$) và $C$ (trượt không ma sát trên máng nghiêng góc $\beta$). Tìm $(\alpha, \beta)$ để hai vật đến $B$ cùng lúc và cùng tốc độ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/giai474-l2.svg' | relative_url }}" alt="Hình minh họa Bài L2/474">
</figure>

**Lời giải.** Gọi $h$ là độ cao của $C$ so với $A$, vận tốc tại $B$ là $v_0 = \sqrt{2gh}$. Thời gian chuyển động:
$$t_1 = \sqrt{\frac{2h}{g}}\cdot\frac{1}{\sin\beta} = t_2 = \sqrt{\frac{2h}{g}}\cdot 2\sin\alpha \Rightarrow \sin\beta = \frac{1}{2\sin\alpha}.$$
Tầm xa ngang: $\frac{v_0^2 \sin 2\alpha}{g} = h\cot\beta \Rightarrow 16\sin^4\alpha - 12\sin^2\alpha - 1 = 0 \Rightarrow \sin\alpha = \frac{1}{2}\sqrt{\frac{3 + \sqrt{13}}{2}}$. Vậy $\alpha \approx 65,3^\circ$ và $\beta \approx 33,4^\circ$.
