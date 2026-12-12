---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 566 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-566"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 570
month: 12
year: 2024
magazine_pages: "22–31"
pages: "22–31"
lang: vi
permalink: /thtt/570/giai-bai-ky-truoc-566/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/566
*Cho tổng $S = 3a^2 + 3a - 2027$, trong đó $a$ là số nguyên. Tìm $a$ để $S$ là lập phương của một số nguyên.*

**Lời giải.** Giả sử $S = 3a^2 + 3a - 2027 = 3(a^2 + a - 676) + 1 = b^3$ (1) với $b$ là số nguyên. Từ đó số nguyên $b$ không chia hết cho $3$ và $b^3$ chia cho $3$ dư $1$.
- Nếu $b = 3n + 2$ với $n$ là số nguyên thì $b^3 = (3n + 2)^3 = 27n^3 + 54n^2 + 36n + 8 = 3(9n^3 + 18n^2 + 12n + 2) + 2$, không thỏa mãn $b^3$ chia cho $3$ dư $1$ (loại).
- Nếu $b = 3n + 1$ với $n$ là số nguyên thì $b^3 = (3n + 1)^3 = 27n^3 + 27n^2 + 9n + 1$. Thay vào (1) và giản ước được:
  $$a^2 + a - 676 = 9n^3 + 9n^2 + 3n \Leftrightarrow a(a + 1) = 3(3n^3 + 3n^2 + n + 225) + 1,$$
  suy ra $a(a + 1)$ chia cho $3$ dư $1$ (2).
  - Nếu $a = 3m$ thì $a(a + 1)$ chia hết cho $3$, không thỏa mãn (2).
  - Nếu $a = 3m + 2$ thì $a + 1 = 3(m + 1)$ nên $a(a + 1)$ chia hết cho $3$, không thỏa mãn (2).
  - Nếu $a = 3m + 1$ thì $a(a + 1) = (3m + 1)(3m + 2) = 3(3m^2 + 3m) + 2$ nên $a(a + 1)$ chia cho $3$ dư $2$, không thỏa mãn (2).

Vậy không tồn tại số nguyên $a$ nào để $S$ là lập phương của một số nguyên.

*Nhận xét.* Cách giải khác: nếu $b = 3n + 1$ thì $b^3 \equiv 1 \pmod{9}$, trong khi với $a = 3m$ hoặc $a = 3m + 2$ thì $S \equiv 7 \pmod{9}$, với $a = 3m + 1$ thì $S \equiv 4 \pmod{9}$. *(Các bạn có lời giải đúng: học sinh Nghệ An, TP. Hồ Chí Minh, Cộng hòa Áo — Nguyễn Việt Hải)*

---

### Bài T2/566
*Cho tam giác nhọn $ABC$. $D$ là điểm nằm trong tam giác $ABC$. Đường thẳng qua $D$ song song với $AB$ cắt cạnh $AC$ ở $M$. Trên tia đối của tia $MD$ lấy điểm $E$ sao cho $ME = MD$. Chứng minh rằng $AE < AD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/566">
</figure>

Từ giả thiết $AB \parallel DM$ suy ra $\widehat{BAC} + \widehat{AMD} = 180^\circ$ (hai góc trong cùng phía). Lại vì $\widehat{BAC}$ là góc nhọn nên $\widehat{AMD}$ là góc tù. Từ đó tìm được điểm $H$ trên tia $ME$ sao cho $\widehat{AHM} = 90^\circ$. Có hai trường hợp xảy ra:
- **Trường hợp 1:** Điểm $E$ nằm giữa $M$ và $H$ (hình a). Khi đó rõ ràng là $HE < HD$. Suy ra $AE < AD$.
- **Trường hợp 2:** Điểm $H$ nằm giữa $M$ và $E$ (hình b). Vì $HE < ME$, mà $ME = MD$ và $MD < HD$ nên $HE < HD$. Dẫn tới $AE < AD$.

Tóm lại trong cả hai trường hợp ta đều có $AE < AD$. *(Hồ Hải)*

---

### Bài T3/566
*Tìm các cặp số nguyên $(x; y)$ sao cho $(\lvert x - y \rvert + \lvert x + y \rvert)^5 = x^5 + \lvert y \rvert^5 + 30$ (1).*

**Lời giải.** Nếu $x = 0$ thì từ (1) suy ra $31\lvert y \rvert^5 = 30$, do đó $y$ không là số nguyên. Nếu $y = 0$ thì từ (1) ta cũng suy ra $x$ không là số nguyên. Vậy cặp số nguyên $(x; y)$ thỏa mãn (1) cần có điều kiện $x \ne 0,\ y \ne 0$.

Áp dụng công thức $\lvert a \rvert + \lvert b \rvert \ge \lvert a + b \rvert$ và $\lvert a \rvert = \lvert -a \rvert$, ta có:
$$(\lvert x - y \rvert + \lvert x + y \rvert)^5 \ge \lvert x - y + x + y \rvert^5 = 32\lvert x \rvert^5;$$
$$(\lvert x - y \rvert + \lvert x + y \rvert)^5 \ge \lvert y - x + x + y \rvert^5 = 32\lvert y \rvert^5.$$
Từ đó suy ra $2(\lvert x - y \rvert + \lvert x + y \rvert)^5 \ge 32\lvert x \rvert^5 + 32\lvert y \rvert^5$, nên $(\lvert x - y \rvert + \lvert x + y \rvert)^5 \ge 16\lvert x \rvert^5 + 16\lvert y \rvert^5$ (2).

Do $\lvert x \rvert^5 \ge x^5$, kết hợp với (1) và (2) ta có:
$$\lvert x \rvert^5 + \lvert y \rvert^5 + 30 \ge x^5 + \lvert y \rvert^5 + 30 \ge 16\lvert x \rvert^5 + 16\lvert y \rvert^5 \Rightarrow \lvert x \rvert^5 + \lvert y \rvert^5 \le 2 \quad (3).$$
Do $x, y$ là các số nguyên khác $0$ nên $\lvert x \rvert \ge 1,\ \lvert y \rvert \ge 1 \Rightarrow \lvert x \rvert^5 + \lvert y \rvert^5 \ge 2$ (4). Từ (3) và (4) dẫn đến $\lvert x \rvert^5 + \lvert y \rvert^5 = 2 \Rightarrow \lvert x \rvert = 1,\ \lvert y \rvert = 1$. Thử 4 khả năng $(1; -1),\ (1; 1),\ (-1; 1),\ (-1; -1)$ vào (1), chỉ có hai cặp số nguyên $(x; y)$ là $(1; 1)$ và $(1; -1)$ thỏa mãn. *(Phạm Thị Bạch Ngọc)*

---

### Bài T4/566
*Cho tam giác $ABC$ có các trung tuyến $BN$ và $CP$ vuông góc với nhau. Chứng minh $3BC < AB + AC \le \sqrt{10}\,BC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/566">
</figure>

Gọi $M$ là trung điểm $BC$, $G$ là trọng tâm tam giác $ABC$. Theo giả thiết, $BN \perp CP$ nên $2GM = BC$. Lấy điểm $Q$ sao cho $M$ là trung điểm $AQ$. Khi đó $ABQC$ là hình bình hành. Ta có:
$$AB + AC = AB + BQ > AQ = 6GM = 3BC \quad (1).$$
Lại có tam giác $BGC$ vuông tại $G$, áp dụng định lí Pythagoras ta có $BC^2 = GB^2 + GC^2 = 4GP^2 + 4GN^2$. Suy ra:
$$5BC^2 = 4(GB^2 + GP^2) + 4(GC^2 + GN^2) = 4BP^2 + 4CN^2 = AB^2 + AC^2.$$
Lại có $(AB - AC)^2 \ge 0$ nên $AB^2 + AC^2 \ge 2AB \cdot AC$. Từ đó suy ra:
$$(AB + AC)^2 \le 2(AB^2 + AC^2) = 10BC^2 \Rightarrow AB + AC \le \sqrt{10}\,BC \quad (2).$$
Từ (1) và (2) ta có điều phải chứng minh. *(Nguyễn Thanh Hồng)*

---

### Bài T5/566
*Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = 2025$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{a^3}{a^2 + b^2 + ab} + \frac{b^3}{b^2 + c^2 + bc} + \frac{c^3}{c^2 + a^2 + ca}.$$

**Lời giải.** Áp dụng bất đẳng thức quen thuộc $\dfrac{a^2 + b^2}{2} \ge ab$ hay $a^2 + b^2 + ab \le \dfrac{3}{2}(a^2 + b^2)$, ta có:
$$\frac{a^3}{a^2 + b^2 + ab} \ge \frac{2}{3} \cdot \frac{a^3}{a^2 + b^2} = \frac{2}{3} \cdot \frac{a^3 + ab^2 - ab^2}{a^2 + b^2} = \frac{2}{3}\left(a - \frac{ab^2}{a^2 + b^2}\right) \ge \frac{2}{3}\left(a - \frac{b}{2}\right) = \frac{2a - b}{3} \quad (1),$$
dấu đẳng thức xảy ra khi và chỉ khi $a = b$. Tương tự:
$$\frac{b^3}{b^2 + c^2 + bc} \ge \frac{2b - c}{3} \quad (2);\qquad \frac{c^3}{c^2 + a^2 + ca} \ge \frac{2c - a}{3} \quad (3).$$
Cộng theo vế (1), (2), (3) ta được:
$$P \ge \frac{2a - b}{3} + \frac{2b - c}{3} + \frac{2c - a}{3} = \frac{a + b + c}{3} = \frac{2025}{3} = 675.$$
Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = 675$. Vậy $\min P = 675$.

*Nhận xét.* Cách 2: từ $\dfrac{a^3 - b^3}{a^2 + b^2 + ab} + \dfrac{b^3 - c^3}{b^2 + c^2 + bc} + \dfrac{c^3 - a^3}{c^2 + a^2 + ca} = 0$, ta suy ra $2P = \sum_{\text{cyc} } (a + b)\dfrac{a^2 + b^2 - ab}{a^2 + b^2 + ab} \ge \sum_{\text{cyc} } \dfrac{a + b}{3} = \dfrac{2(a + b + c)}{3} \Rightarrow P \ge 675$. *(Nguyễn Anh Dũng)*

---

### Bài T6/566
*Giải phương trình $x\sqrt[3]{\dfrac{9(x^3 + 1)(2x^3 + 1)}{2} } = x^2 + x\sqrt{x} + 1$.*

**Lời giải.** ĐK: $x \ge 0$. Ta thấy $x = 1$ là nghiệm của phương trình đã cho. Ta sẽ chứng minh đó là nghiệm duy nhất.
- Nếu $0 \le x < 1$ thì $x^3 \le x^2 \le x\sqrt{x}$. Áp dụng bất đẳng thức Cauchy, ta có:
  $$\text{VT} = 3\sqrt[3]{x^3 \cdot \frac{x^3 + 1}{2} \cdot \frac{2x^3 + 1}{3} } \le x^3 + \frac{x^3 + 1}{2} + \frac{2x^3 + 1}{3} = \frac{13x^3 + 5}{6} < \frac{6x^2 + 6x\sqrt{x} + 6}{6} = x^2 + x\sqrt{x} + 1.$$
- Nếu $x > 1$ thì $x^3 > x^2 > x\sqrt{x}$. Khi đó:
  $$\text{VT} = \sqrt[3]{\frac{9x^3(x^3 + 1)}{2}(2x^3 + 1)} = \sqrt[3]{\left[(2x^3 + 1)^2 + \frac{1}{2}(x^3 - 1)(x^3 + 2)\right](2x^3 + 1)} > 2x^3 + 1 > x^2 + x\sqrt{x} + 1.$$

Vậy phương trình đã cho có nghiệm duy nhất $x = 1$. *(Hoàng Ngọc Minh)*

---

### Bài T7/566
*Chứng minh rằng đa thức $x^{9999} + x^{8888} + x^{7777} + x^{6666} + x^{5555}$ chia hết cho đa thức $x^4 + x^3 + x^2 + x + 1$.*

**Lời giải.** Ta giải bài toán tổng quát: Với mọi số tự nhiên $a, b, c, d, e$ thì đa thức $P(x) = x^{5a+4} + x^{5b+3} + x^{5c+2} + x^{5d+1} + x^{5e}$ chia hết cho đa thức $Q(x) = x^4 + x^3 + x^2 + x + 1$.

Thật vậy, ta có hằng đẳng thức $a^n - b^n = (a - b)(a^{n-1} + a^{n-2}b + \cdots + ab^{n-2} + b^{n-1})$ (*). Xét hiệu:
$$P(x) - Q(x) = x^4(x^{5a} - 1) + x^3(x^{5b} - 1) + x^2(x^{5c} - 1) + x(x^{5d} - 1) + (x^{5e} - 1).$$
Theo (*) thì với mọi số nguyên dương $n$, $x^{5n} - 1 = (x^5)^n - 1^n = (x^5 - 1)M$ và $x^5 - 1 = (x - 1)(x^4 + x^3 + x^2 + x + 1)$, suy ra $x^{5n} - 1$ chia hết cho $Q(x)$. Áp dụng điều này suy ra $P(x) - Q(x)$ chia hết cho $Q(x)$, kéo theo $P(x)$ chia hết cho $Q(x)$. Chọn $a = 1999,\ b = 1777,\ c = 1555,\ d = 1333,\ e = 1111$ ta thu được điều phải chứng minh. *(Nguyễn Tiến Lâm)*

---

### Bài T8/566
*Cho tam giác $ABC$ nhọn. Qua các đỉnh $A, B, C$ lần lượt kẻ các đường thẳng $(a), (b), (c)$ sao cho $(a) \perp AB,\ (b) \perp BC,\ (c) \perp CA$. Biết rằng $D = (a) \cap (b),\ E = (b) \cap (c),\ F = (c) \cap (a)$. Chứng minh $S_{DEF} \ge 3S_{ABC}$.*

**Lời giải** *(theo bạn Nguyễn Chánh Thiện, 10CT1, THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ giải Bài T8/566">
</figure>

Đặt $BC = a,\ CA = b,\ AB = c$, gọi $R$ là bán kính đường tròn ngoại tiếp $\triangle ABC$. Ta có $S_{DEF} = S_{ABC} + S_{ABD} + S_{BCE} + S_{ACF}$ nên cần chỉ ra:
$$S_{ABD} + S_{BCE} + S_{ACF} \ge 2S_{ABC} = \frac{abc}{2R} \Leftrightarrow 2(S_{ABD} + S_{BCE} + S_{ACF}) \ge \frac{abc}{R} \quad (1).$$
Lại có $2(S_{ABD} + S_{BCE} + S_{ACF}) = c \cdot AD + a \cdot BE + b \cdot CF$ và $AD = c\tan(90^\circ - B) = c\cot B,\ BE = a\cot C,\ CF = b\cot A$, suy ra:
$$2(S_{ABD} + S_{BCE} + S_{ACF}) = a^2\cot C + b^2\cot A + c^2\cot B \quad (2).$$
Từ (1) và (2) ta cần chứng minh $a^2\cot C + b^2\cot A + c^2\cot B \ge \dfrac{abc}{R}$ (3). Dùng $\cot A = \dfrac{R(b^2 + c^2 - a^2)}{abc}$ và các công thức tương tự, (3) tương đương với:
$$a^4 + b^4 + c^4 \ge \frac{a^2b^2c^2}{R^2} \Leftrightarrow \sin^4 A + \sin^4 B + \sin^4 C \ge 4\sin^2 A \sin^2 B \sin^2 C \quad (4).$$
Theo BĐT Cauchy, $\sin^4 A + \sin^4 B + \sin^4 C \ge 3(\sin A \sin B \sin C)^{4/3}$, nên chỉ cần chứng minh:
$$3(\sin A \sin B \sin C)^{4/3} \ge 4\sin^2 A \sin^2 B \sin^2 C \Leftrightarrow \sin A \sin B \sin C \le \frac{3\sqrt{3} }{8} \quad (5).$$
Từ BĐT quen thuộc $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3} }{2}$ và BĐT Cauchy, $27\sin A \sin B \sin C \le (\sin A + \sin B + \sin C)^3 \Rightarrow \sin A \sin B \sin C \le \dfrac{3\sqrt{3} }{8}$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. *(Hồ Quang Vinh)*

---

### Bài T9/566
*Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn $3(4x^2 + 8xy + 3y^2 - 3x + 3)$ (1) và $5(2x^2 + 4xy + 7y^2 - 7x + 7)$ (2) đều là các số chính phương.*

**Lời giải.**

*Cách 1.* Bổ đề: Với $a, b, k$ nguyên dương, nếu $p = 4k + 3$ là số nguyên tố và $a^2 + b^2 \mathrel{\vdots} p$ thì $a \mathrel{\vdots} p$ và $b \mathrel{\vdots} p$ (chứng minh bằng định lý Fermat bé: nếu $a, b \not\mathrel{\vdots} p$ thì $a^{4k+2} + b^{4k+2} \equiv 2 \pmod{p}$, mâu thuẫn với $a^{4k+2} + b^{4k+2} \mathrel{\vdots} (a^2 + b^2) \mathrel{\vdots} p$).

Đặt $3(4x^2 + 8xy + 3y^2 - 3x + 3) = a^2$ và $5(2x^2 + 4xy + 7y^2 - 7x + 7) = b^2$ ($a, b \in \mathbb{N}$). Ta có:
$$a^2 + b^2 = 22\left[(x + y - 1)^2 + (y + 1)^2\right] \quad (*).$$
Bằng quy nạp theo $n \in \mathbb{N}$, ta chứng minh $a, b, x + y - 1, y + 1 \mathrel{\vdots} 11^n$: với $n = 0$ hiển nhiên đúng; nếu đúng với $n = k$, đặt $a = 11^k m,\ b = 11^k n,\ x + y - 1 = 11^k p,\ y + 1 = 11^k q$ thay vào (*) được $m^2 + n^2 = 22(p^2 + q^2) \Rightarrow m, n \mathrel{\vdots} 11 \Rightarrow p^2 + q^2 \mathrel{\vdots} 11 \Rightarrow p, q \mathrel{\vdots} 11$, tức $a, b, x + y - 1, y + 1 \mathrel{\vdots} 11^{k+1}$.
Điều này chỉ xảy ra khi $a = b = x + y - 1 = y + 1 = 0 \Leftrightarrow x = 2,\ y = -1$.

*Cách 2* *(theo bạn Phan Trung Hiếu, 10A1, THPT Tây Tiền Hải, Thái Bình).* Viết lại (2): $10x^2 + 5x(4y - 7) + 35y^2 + 35 = b^2 \ge 0$ (3). Xét $\Delta_x = -25(40y^2 + 56y + 7) \ge 0 \Leftrightarrow \dfrac{-14 - 3\sqrt{14} }{20} \le y \le \dfrac{-14 + 3\sqrt{14} }{20}$, do $y \in \mathbb{Z}$ nên $y = -1$. Tương tự xét (2) theo ẩn $y$: $\Delta'_y = -25(10x^2 - 49x + 49) \ge 0 \Leftrightarrow 1{,}4 \le x \le 3{,}5 \Rightarrow x \in \{2; 3\}$. Thử lại chỉ có $(x; y) = (2; -1)$ thỏa mãn. *(Trần Hữu Nam)*

---

### Bài T10/566
*Cho $(a_n)$ là dãy số xác định bởi $a_1 = 1$ và $a_{n+1} = \dfrac{(n + 1)^2}{n^2 + 2n}a_n + n^3 + 1,\ n = 1, 2, 3, \ldots$. Tìm số hạng tổng quát $a_n$ của dãy và tính $\lim_{n\to\infty} \dfrac{a_n}{n^4}$.*

**Lời giải** *(dựa trên lời giải của bạn Nguyễn Minh Hiếu, THPT Chi Lăng, Gia Lai).* Đặt $v_k = \dfrac{k + 1}{k}a_k$. Khi đó:
$$v_{k+1} = v_k + (k + 2)(k^2 - k + 1) \Rightarrow v_{k+1} - v_k = k^3 + k^2 - k + 2 \quad (1).$$
Lấy tổng với $k$ chạy từ $1$ tới $n - 1$ ở (1) và dùng các công thức tổng quen thuộc ta được:
$$v_n - v_1 = \frac{3n^4 - 2n^3 - 9n^2 + 32n - 24}{12} \Rightarrow v_n = 2 + \frac{3n^4 - 2n^3 - 9n^2 + 32n - 24}{12} = \frac{n(3n^3 - 2n^2 - 9n + 32)}{12}.$$
Suy ra $a_n = \dfrac{n^2(3n^3 - 2n^2 - 9n + 32)}{12(n + 1)}$. Từ đó:
$$\lim_{n\to\infty} \frac{a_n}{n^4} = \lim_{n\to\infty} \frac{3n^3 - 2n^2 - 9n + 32}{12n^3 + 12n^2} = \frac{3}{12} = \frac{1}{4}.$$
*(Đặng Hùng Thắng)*

---

### Bài T11/566
*Tìm hàm $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + yf(x)) + f(xy) = f(x) + f(2022y)$ (1) với mọi số thực $x, y$.*

**Lời giải.** Giả sử $f(x)$ thỏa mãn (1). Thay $y = 1$ vào (1) ta được $f(x + f(x)) = f(2022),\ \forall x \in \mathbb{R}$ (2). Thay $x = 2022$ vào (1) ta được $f(2022 + yf(2022)) = f(2022),\ \forall y \in \mathbb{R}$ (3).
- Nếu $f(2022) \ne 0$ thì từ (3) suy ra $f(x) \equiv C \in \mathbb{R},\ C \ne 0$ thỏa mãn. Mặt khác $f(x) \equiv 0$ cũng thỏa mãn nên mọi hàm hằng $f(x) \equiv c\ (c \in \mathbb{R})$ đều thỏa mãn.
- Nếu $f(2022) = 0$ và $f(x) \not\equiv 0$, xét $S = \{a: f(a) = 0\} \ne \varnothing$.
  - Nếu $\lvert S \rvert > 1$: lấy $a, b \in S$ tùy ý, thay $x = a$ vào (1) được $f(ay) = f(2022y),\ \forall y \in \mathbb{R}$ (4). Thay $x = 0$ vào (2) được $f(f(0)) = f(2022) = 0 \Rightarrow f(0) \in S$, nên $f(f(0)y) = f(2022y)$ (5). Với mọi $s \in \mathbb{R}$, $f(as) = f(bs) = f(2022s)$. Thay $x = as$ vào (1):
    $$f(as + yf(2022s)) = f(as + yf(as)) = f(as) + f(2022y) - f(asy) = f(2022s) + f(2022y) - f(2022sy).$$
    Tương tự cho $bs$, suy ra $f(as + yf(2022s)) = f(bs + yf(2022s)) = f(as + yf(2022s) + T)$ với $T = (b - a)s$. Thay $x = T$ vào (1) và dùng tính tuần hoàn chu kỳ $T$ suy ra $f(Ty) = f(0)$, tức $f(x) \equiv c$, hoặc $f(s) = 0$ với mọi $s \ne 0$ và $f(0)$ tùy ý.
  - Nếu $\lvert S \rvert = 1$ thì $S = \{2022\}$, từ (2) suy ra $x + f(x) = 2022 \Leftrightarrow f(x) = 2022 - x$ (thử lại thỏa mãn).

*Kết luận.* Bài toán có các nghiệm: (i) $f(x) \equiv c$; (ii) $f(x) = 0$ khi $x \ne 0$ và $f(0)$ tùy ý; (iii) $f(x) = 2022 - x$. *(Nguyễn Văn Mậu — Đề bài RMN Master 2019)*

---

### Bài T12/566
*Cho tam giác $ABC$, $O, I$ theo thứ tự là tâm đường tròn ngoại tiếp và nội tiếp tam giác. $K, L$ theo thứ tự là giao điểm của $IB, IC$ và $AC, AB$. $X$ là giao điểm của đường thẳng qua $K$ vuông góc với $OB$ và đường thẳng qua $L$ vuông góc với $OC$. $Y, Z$ theo thứ tự là điểm đối xứng của $X$ qua $CL, BK$. Chứng minh $OI$ đi qua trực tâm của tam giác $XYZ$.*

**Lời giải.** Ta cần hai bổ đề quen thuộc:
- *Bổ đề 1.* Trong $\triangle ABC$ với $O, I, H$ là tâm ngoại tiếp, nội tiếp, trực tâm thì $(AO, AI) \equiv -(AH, AI) \pmod{\pi}$.
- *Bổ đề 2.* Gọi $D, E, F$ là tiếp điểm của $(I)$ với $BC, CA, AB$ và $S$ là trực tâm $\triangle DEF$, khi đó $S \in OI$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-4.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/566">
</figure>

Gọi $H, S, T$ theo thứ tự là trực tâm các tam giác $ABC, DEF, XYZ$; $P, Q$ là giao điểm của $XK, XL$ với $BC$.
Vì $X, Y$ đối xứng qua $CL \equiv CI \perp DE$, suy ra $IX = IY$ và $XY \parallel DE$ (1). Tương tự $IX = IZ$ và $XZ \parallel DF$ (2).
Vì $KP \perp BO;\ KB \perp DF;\ BD = BF;\ BH \perp AC$ nên theo Bổ đề 1:
$$(KP, KB) \equiv (BO, DF) \equiv (FD, BH) \equiv (KB, AC) \pmod{\pi}.$$
Điều đó có nghĩa $KP, KA$ đối xứng qua $KB$ (3). Do $KA$ tiếp xúc $(I)$ nên $XP \equiv KP$ tiếp xúc $(I)$, và:
$$(PQ, PX) \equiv (PB, PK) \equiv -(AB, AK) \equiv -(AB, AC) \pmod{\pi}.$$
Tương tự $XQ \equiv LQ$ tiếp xúc $(I)$ và $(QP, QX) \equiv -(AC, AB) \pmod{\pi}$. Vậy $(I)$ là đường tròn nội tiếp $\triangle XPQ$ và $\triangle XPQ$ cân tại $X$, suy ra $X, I, D$ thẳng hàng.
Do $Y, E$ là ảnh của $X, D$ qua phép đối xứng trục $CL$ nên $Y, I, E$ thẳng hàng (4); tương tự $Z, I, F$ thẳng hàng (5).
Từ (1), (2), (4), (5) suy ra $\dfrac{\overline{IY} }{\overline{IE} } = \dfrac{\overline{IX} }{\overline{ID} } = \dfrac{\overline{IZ} }{\overline{IF} } = k$, nên $\triangle DEF$ là ảnh của $\triangle XYZ$ qua phép vị tự $V_I^k$. Do đó $I, T, S$ thẳng hàng. Theo Bổ đề 2 ta có $I, T, O$ thẳng hàng (đpcm). *(Nguyễn Minh Hà)*

---

### Bài L1/566
*Một vệ tinh địa tĩnh ở độ cao $36\,600\text{ km}$ so với đài phát hình trên mặt đất nằm trên đường thẳng nối vệ tinh và tâm Trái Đất. Coi Trái Đất là một hình cầu có bán kính $R = 6400\text{ km}$. Vệ tinh nhận sóng truyền hình từ đài phát rồi phát lại tức thời tín hiệu đó về Trái Đất. Biết sóng mang hình có bước sóng không đổi $\lambda = 0{,}5\text{ m}$; tốc độ truyền sóng $c = 3 \cdot 10^8\text{ m/s}$. Tính khoảng thời gian lớn nhất mà sóng truyền hình đi từ đài phát đến Trái Đất.*

**Lời giải.** Thời gian lớn nhất mà sóng truyền hình đi từ đài phát đến Trái Đất chính là thời gian sóng đi từ đài phát đến vệ tinh sau đó từ vệ tinh truyền về Trái Đất theo phương tiếp tuyến với Trái Đất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-07-5.svg' | relative_url }}" alt="Hình vẽ giải Bài L1/566">
</figure>

Khoảng cách lớn nhất đó là:
$$d = QM + 36\,600 = \sqrt{(36\,600 + 6400)^2 - 6400^2} + 36\,600 \approx 79\,121\text{ km}.$$
Khoảng thời gian lớn nhất mà sóng truyền hình đi từ đài phát đến Trái Đất là:
$$t = \frac{d}{c} = \frac{79\,121\,000}{3 \cdot 10^8} \approx 0{,}26\text{ s}.$$
*(Nguyễn Xuân Quang)*

---

### Bài L2/566
*Hiệu suất truyền tải điện năng một công suất $P$ từ máy phát điện đến nơi tiêu thụ là $35\%$. Dùng máy biến áp lí tưởng có tỉ số giữa cuộn thứ cấp và cuộn sơ cấp là $\dfrac{N_2}{N_1} = 5$ để tăng áp truyền tải. Hiệu suất truyền tải sau khi sử dụng máy biến áp là bao nhiêu?*

**Lời giải.** Theo đề bài $\dfrac{U_2}{U_1} = \dfrac{N_2}{N_1} = 5$ và:
$$\begin{cases} h_1 = 1 - H_1 = \dfrac{\mathcal{P}R}{U_1^2 \cos^2\varphi} \\ h_2 = 1 - H_2 = \dfrac{\mathcal{P}R}{U_2^2 \cos^2\varphi} \end{cases} \Rightarrow \frac{1 - H_2}{1 - H_1} = \left(\frac{U_1}{U_2}\right)^2 \Rightarrow \frac{1 - H_2}{1 - 0{,}35} = \left(\frac{1}{5}\right)^2 \Rightarrow H_2 = 0{,}974 = 97{,}4\%.$$
*(Đinh Thị Thái Quỳnh)*
