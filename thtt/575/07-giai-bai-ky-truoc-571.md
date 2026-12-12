---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 571 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-571"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 575
month: 5
year: 2025
magazine_pages: "28–37"
pages: "28–37"
lang: vi
permalink: /thtt/575/giai-bai-ky-truoc-571/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/571

*Đề bài:* Cho $x, y$ là các số nguyên dương thỏa mãn $x^2 + y^2 - x$ chia hết cho $xy$. Chứng minh $x$ là số chính phương.

**Lời giải.** Đặt $a = (x, y)$, suy ra $x = am$, $y = an$ với $a, m, n \in \mathbb{N}^*$ và $(m, n) = 1$. Theo giả thiết:

$$x^2 + y^2 - x = a^2 m^2 + a^2 n^2 - am = a(am^2 + an^2 - m)$$

chia hết cho $xy = a^2 mn$, nên $am^2 + an^2 - m \mathrel{\vdots} amn$, hay $am^2 + an^2 - m = amnk$ ($*$) với $k \in \mathbb{N}^*$.

Từ ($*$) suy ra $m = a(m^2 + n^2 - mnk)$, nên $a \mid m$; đặt $m = at$ ($t \in \mathbb{N}^*$).

Lại từ ($*$): $an^2 = amnk - am^2 + m = m(ank - am + 1)$, nên $m \mid an^2$. Vì $(m, n) = 1$ nên $m = at \mid a \Rightarrow t = 1 \Rightarrow m = a$. Lúc đó $x = am = a^2$ là số chính phương.

*Nhận xét (Nguyễn Việt Hải):* Cần tránh ngộ nhận "chia hết cho $x$ và chia hết cho $y$ thì chia hết cho $xy$" khi $(x, y) \ne 1$. Tuyên dương các bạn Vũ Nhật Thành (Vĩnh Phúc), Nguyễn Phương Hoa (Hà Nội), Đinh Trí Dũng và Bùi Hữu Anh Quân (Nghệ An).

## Bài T2/571

*Đề bài:* Ngày thứ $300$ trong năm $N$ là thứ Ba. Ngày thứ $200$ của năm $N + 1$ cũng là thứ Ba. Hỏi ngày thứ $100$ của năm $N - 1$ là thứ mấy?

**Lời giải.** Từ ngày thứ $300$ năm $N$ đến hết năm $N$ còn $65$ ngày (năm thường) hoặc $66$ ngày (năm nhuận). Do đó từ ngày thứ $300$ năm $N$ đến ngày thứ $200$ năm $N + 1$ có $265$ hoặc $266$ ngày. Vì cả hai đều là thứ Ba nên khoảng cách chia hết cho $7$. Ta thấy $266 \mathrel{\vdots} 7$, suy ra năm $N$ là năm nhuận.

Do đó năm $N - 1$ không phải năm nhuận ($365$ ngày), từ ngày thứ $100$ năm $N - 1$ đến hết năm $N - 1$ còn $265$ ngày. Vậy giữa ngày thứ $100$ năm $N - 1$ và ngày thứ $300$ năm $N$ có $265 + 300 = 565$ ngày.

Vì $565 \equiv 5 \pmod{7}$, ngày thứ $100$ của năm $N - 1$ đứng trước thứ Ba đúng $5$ ngày trong tuần, tức là **thứ Năm**.

*Nhận xét (Trần Thị Kim Thanh):* Nhiều bạn giải đúng; một số bạn tính đúng $565$ ngày nhưng suy ngược nhầm ra Chủ Nhật. Tuyên dương các bạn có lời giải tốt từ Nghệ An, Vĩnh Phúc, Long An và Cộng hòa Áo.

## Bài T3/571

*Đề bài:* Tìm tất cả các số nguyên dương $n$ sao cho $\left[\sqrt{n^2 - 1} + \sqrt{n^2 + 1}\right] = \left[\sqrt{n} + \sqrt{n + 1}\right]$ (1).

**Lời giải (theo Nguyễn Nhật Huy và nhiều bạn).**

- Với $n = 1$: $\text{VT} = [\sqrt{2}] = 1 \ne 2 = [\sqrt{1} + \sqrt{2}] = \text{VP}$.
- Với $n = 2$: $\text{VT} = [\sqrt{3} + \sqrt{5}] = [3{,}96] = 3 = [\sqrt{2} + \sqrt{3}] = \text{VP}$ (thỏa mãn).
- Với $n \ge 3$: $\sqrt{n^2 - 1} = \sqrt{(n - 1)(n + 1)} \ge \sqrt{2(n + 1)} > \sqrt{n + 1}$, và $\sqrt{n^2 + 1} - \sqrt{n} > n - \sqrt{n} = \sqrt{n}(\sqrt{n} - 1) \ge \sqrt{3}(\sqrt{3} - 1) \approx 1{,}26 > 1$, nên $\sqrt{n^2 + 1} > \sqrt{n} + 1$. Cộng lại:

$$\sqrt{n^2 - 1} + \sqrt{n^2 + 1} > \sqrt{n} + \sqrt{n + 1} + 1 \Rightarrow \left[\sqrt{n^2 - 1} + \sqrt{n^2 + 1}\right] > \left[\sqrt{n} + \sqrt{n + 1}\right].$$

*Đáp số:* Duy nhất $n = 2$.

*Nhận xét (Tạ Duy Phượng):* Tuyên dương các bạn có lời giải tốt từ Cộng hòa Áo, Hà Nội, Nghệ An, Vĩnh Phúc. Tham khảo thêm các bài toán phần nguyên liên quan: $[\sqrt{4n + 1}] = [\sqrt{4n + 2}]$ (Abel 1995–1996); $[\sqrt{n} + \sqrt{n + 1}] = [\sqrt{4n + 2}]$ (Áo 1974); $[\sqrt{n} + \sqrt{n + 1}] = [\sqrt{4n + 1}] = [\sqrt{4n + 2}] = [\sqrt{4n + 3}]$ (Canada 1987); $[\sqrt{n} + \sqrt{n + 1} + \sqrt{n + 2}] = [\sqrt{9n + 8}]$ (Iran 1996).

## Bài T4/571

*Đề bài:* Cho tam giác $ABC$ vuông tại $A$. $M$ là điểm trên cạnh $AB$. Qua $M$ kẻ đường thẳng song song với $BC$ cắt cạnh $AC$ tại $Q$. Gọi $N, P$ lần lượt là hình chiếu vuông góc của $M, Q$ trên $BC$. Tìm vị trí của $M$ để $MNPQ$ là hình vuông.

**Lời giải (dựa theo Nguyễn Thành Nam, 8A1, THCS Linh Đàm, Hà Nội).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T4/571 — Hình vuông MNPQ nội tiếp tam giác vuông ABC">
</figure>

Giả sử $MNPQ$ là hình vuông, khi đó $MN = MQ$. Kẻ đường cao $AH$ của $\triangle ABC$. Theo hệ quả định lí Thales:

$$\frac{MN}{AH} = \frac{BM}{BA}; \quad \frac{MQ}{BC} = \frac{AM}{AB}.$$

Do $MN = MQ$ nên $\dfrac{AH \cdot BM}{BA} = \dfrac{BC \cdot AM}{AB} \Leftrightarrow \dfrac{AH}{BC} = \dfrac{MA}{MB}$ (1).

- *Cách 1 (tỉ số):* Đặt $BC = a, AC = b, AB = c$. Ta có $AH = \dfrac{bc}{a}$ nên $\dfrac{MA}{MB} = \dfrac{bc}{a^2}$. Vậy $M$ chia đoạn $AB$ theo tỉ số $k = \dfrac{bc}{a^2}$.
- *Cách 2 (dựng hình):* Trên tia đối của tia $HA$ lấy điểm $D$ sao cho $HD = BC$. Khi đó $\dfrac{MA}{MB} = \dfrac{HA}{HD} \Rightarrow MH \parallel BD$. Vậy dựng $D$ trên tia đối tia $HA$ với $HD = BC$, rồi qua $H$ kẻ đường thẳng song song với $BD$ cắt $AB$ tại $M$.

*Nhận xét (Nguyễn Thanh Hồng):* Ngoài bạn Nam, bạn Phạm Nguyễn Nguyệt Minh (Nghệ An) cũng có lời giải đúng.

## Bài T5/571

*Đề bài:* Giải phương trình $x\sqrt{x + 7} + \sqrt{9 - x} = 4\sqrt{x^2 + 1}$.

**Lời giải.** Điều kiện: $-7 \le x \le 9$. Vì $\text{VP} = 4\sqrt{x^2 + 1} > 0$ nên $\text{VT} > 0$. Áp dụng bất đẳng thức Bunyakovsky:

$$0 < x\sqrt{x + 7} + 1 \cdot \sqrt{9 - x} \le \sqrt{x^2 + 1}\sqrt{(x + 7) + (9 - x)} = 4\sqrt{x^2 + 1}.$$

Đẳng thức xảy ra khi và chỉ khi:

$$x\sqrt{9 - x} = \sqrt{x + 7} \Leftrightarrow \begin{cases} x \ge 0 \\ x^2(9 - x) = x + 7 \end{cases} \Leftrightarrow \begin{cases} x \ge 0 \\ x^3 - 9x^2 + x + 7 = 0. \end{cases}$$

Ta có $x^3 - 9x^2 + x + 7 = (x - 1)(x^2 - 8x - 7) = 0 \Leftrightarrow x = 1$ hoặc $x = 4 + \sqrt{23}$ (loại $x = 4 - \sqrt{23} < 0$).

Vậy tập nghiệm là $\{1; 4 + \sqrt{23}\}$.

*Nhận xét (Nguyễn Anh Dũng):* Có thể bình phương hai vế biến đổi tương đương về $(x\sqrt{9 - x} - \sqrt{x + 7})^2 = 0$. Một số bạn quên kiểm tra điều kiện nên lấy thừa nghiệm $4 - \sqrt{23} < 0$. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Nghệ An, Hải Phòng, Phú Thọ, Sóc Trăng, Thái Bình và Cộng hòa Áo.

## Bài T6/571

*Đề bài:* Giải hệ phương trình:

$$\begin{cases}
(x - 7)\sqrt{x^2 + y^2} = 5x + y & (1) \\
(y - 4)\sqrt{x^2 + y^2} = -x + 5y & (2)
\end{cases}$$

**Lời giải.**

- Với $x^2 + y^2 = 0 \Leftrightarrow x = y = 0$: thử lại thỏa mãn hệ.
- Với $x^2 + y^2 > 0$: Thử $x = 7$ vào (1) được $y = -35$ (không thỏa (2)); thử $y = 4$ vào (2) được $x = 20$ (không thỏa (1)). Vậy $x \ne 7$ và $y \ne 4$.

Từ (1) và (2) suy ra $\dfrac{5x + y}{x - 7} = \dfrac{-x + 5y}{y - 4} \Leftrightarrow x^2 + y^2 = 27x - 31y$ (3).

Mặt khác, bình phương hai vế của (1) và (2) rồi cộng lại:

$$(x^2 + y^2)\left[(x - 7)^2 + (y - 4)^2\right] = (5x + y)^2 + (-x + 5y)^2 = 26(x^2 + y^2)$$

$$\Leftrightarrow x^2 + y^2 - 14x - 8y = -39 \quad (4).$$

Thay (3) vào (4) được $27x - 31y - 14x - 8y = -39 \Leftrightarrow x = 3y - 3$ (5).

Thay (5) vào (3): $(3y - 3)^2 + y^2 = 27(3y - 3) - 31y \Leftrightarrow 5y^2 - 34y + 45 = 0 \Leftrightarrow y = 5$ hoặc $y = \dfrac{9}{5}$.

- $y = 5 \Rightarrow x = 12$: thử lại thỏa mãn hệ.
- $y = \dfrac{9}{5} \Rightarrow x = \dfrac{12}{5}$: thử lại không thỏa mãn hệ.

Vậy hệ có hai nghiệm $(0; 0)$ và $(12; 5)$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Cần xét điều kiện $x - 7 \ne 0, y - 4 \ne 0$ trước khi chia. Tuyên dương các bạn có lời giải chặt chẽ từ Hà Nội, Nghệ An, Long An, TP. Hồ Chí Minh, Đồng Tháp, Kiên Giang và Lâm Đồng.

## Bài T7/571

*Đề bài:* Cho $x, y$ là các số thực dương thỏa mãn $3x^2 + 4y^2 + 4xy - 9x - 10y + 8 = 0$. Tìm giá trị nhỏ nhất của $P = \dfrac{7x + 11y + 13}{2x + 3y + 5}$.

**Lời giải.** Ta viết lại giả thiết:

$$(x + 2y)^2 - 5(x + 2y) + 6 = -2(x - 1)^2 \le 0 \Rightarrow 2 \le x + 2y \le 3 \Rightarrow x + 2y - 2 \ge 0.$$

Suy ra:

$$P = \frac{3(2x + 3y + 5) + x + 2y - 2}{2x + 3y + 5} = 3 + \frac{x + 2y - 2}{2x + 3y + 5} \ge 3.$$

Dấu "=" xảy ra khi $x - 1 = 0$ và $x + 2y - 2 = 0 \Leftrightarrow x = 1, y = \dfrac{1}{2}$. Vậy $\min P = 3$.

*Nhận xét (Trần Hữu Nam):* Tuyên dương các bạn có lời giải tốt từ Hưng Yên, Hà Nội, Kiên Giang, TP. Hồ Chí Minh và Nghệ An.

## Bài T8/571

*Đề bài:* Cho hình chóp $O.ABC$ có tam giác $OBC$ đều cạnh $a$, $OA \perp (OBC)$, $OA = a$. $I$ là trung điểm $BC$, $M$ là điểm thay đổi trên đoạn thẳng $AI$. Gọi $d_1, d_2, d_3$ lần lượt là khoảng cách từ $M$ đến các đường thẳng $OA, OB, OC$. Tìm giá trị nhỏ nhất của $T = 3d_1^2 + 2d_2^2 + 2d_3^2$ theo $a$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art07-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T8/571 — Hình chóp O.ABC với tam giác OBC đều và OA vuông góc (OBC)">
</figure>

Gọi $\alpha, \beta, \gamma$ là các góc tạo bởi $OM$ với $OA, OB, OC$. Ta có $\overrightarrow{OM} = (1 - k)\overrightarrow{OA} + \dfrac{k}{2}(\overrightarrow{OB} + \overrightarrow{OC})$ ($0 \le k \le 1$). Với $\overrightarrow{OA}\cdot\overrightarrow{OB} = \overrightarrow{OA}\cdot\overrightarrow{OC} = 0$ và $\overrightarrow{OB}\cdot\overrightarrow{OC} = \dfrac{a^2}{2}$, tính được:

$$\cos\alpha = \frac{1 - k}{\sqrt{(1 - k)^2 + \frac{3k^2}{4}}}, \quad \cos\beta = \cos\gamma = \frac{\frac{3k}{4}}{\sqrt{(1 - k)^2 + \frac{3k^2}{4}}}.$$

Suy ra $3\cos^2\alpha + 2\cos^2\beta + 2\cos^2\gamma = 3$. Vì $d_1^2 = OM^2\sin^2\alpha$, $d_2^2 = OM^2\sin^2\beta$, $d_3^2 = OM^2\sin^2\gamma$, nên:

$$T = \left(3\sin^2\alpha + 2\sin^2\beta + 2\sin^2\gamma\right)OM^2 = \left[7 - (3\cos^2\alpha + 2\cos^2\beta + 2\cos^2\gamma)\right]OM^2 = 4OM^2 \ge 4OH^2,$$

với $H$ là hình chiếu vuông góc của $O$ lên $AI$. Trong $\triangle OAI$ vuông tại $O$:

$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OI^2} = \frac{1}{a^2} + \frac{4}{3a^2} = \frac{7}{3a^2} \Rightarrow OH^2 = \frac{3a^2}{7}.$$

Do đó $\min T = 4OH^2 = \dfrac{12a^2}{7}$ khi $M \equiv H$.

*Nhận xét (Như Hoàng):* Không có bạn nào giải đúng bài này.

## Bài T9/571

*Đề bài:* Giải phương trình $\sqrt{8x^2 - 3x + 2025} - \sqrt{27x^2 - 2x + 2025} + \sqrt{26x^2 - 3x + 2025} = \sqrt{7x^2 - 4x + 2025}$.

**Lời giải.** Đặt $a = \sqrt{8x^2 - 3x + 2025}$, $b = \sqrt{27x^2 - 2x + 2025}$, $c = \sqrt{26x^2 - 3x + 2025}$. Nhận xét $a^2 - b^2 + c^2 = 7x^2 - 4x + 2025$. Phương trình trở thành:

$$a - b + c = \sqrt{a^2 - b^2 + c^2} \Rightarrow (a - b + c)^2 = a^2 - b^2 + c^2 \Leftrightarrow 2(b - a)(b - c) = 0.$$

- TH1: $b = a \Leftrightarrow 19x^2 + x = 0 \Leftrightarrow x = 0$ hoặc $x = -\dfrac{1}{19}$ (thỏa mãn).
- TH2: $b = c \Leftrightarrow x^2 + x = 0 \Leftrightarrow x = 0$ hoặc $x = -1$ (thỏa mãn).

Vậy tập nghiệm là $S = \left\{0; -1; -\dfrac{1}{19}\right\}$.

*Nhận xét (Hoàng Ngọc Minh):* Rất nhiều bạn trên cả nước gửi lời giải đúng.

## Bài T10/571

*Đề bài:* Cho $f(x) = 3x^4 - 7x^3 + ax^2 + bx + c$ là đa thức hệ số thực có bốn nghiệm thực trong khoảng $(0; 2)$. Chứng minh rằng:

$$(2a + b - 14)^2 + (b + c + 2)^2 \ge 9\left(\frac{13}{12}\right)^8 \quad (1).$$

**Lời giải (dựa trên đáp án của tác giả).** Với đơn vị ảo $i$ ($i^2 = -1$), ta có:

$$f(1 + i) = 3(1 + i)^4 - 7(1 + i)^3 + a(1 + i)^2 + b(1 + i) + c = (b + c + 2) + (2a + b - 14)i$$

$$\Rightarrow \lvert f(1 + i) \rvert^2 = (2a + b - 14)^2 + (b + c + 2)^2.$$

Gọi $x_1, x_2, x_3, x_4 \in (0; 2)$ là bốn nghiệm của $f(x)$, thì $f(1 + i) = 3\prod_{k=1}^4 (1 + i - x_k)$, nên $\lvert f(1 + i) \rvert^2 = 9\prod_{k=1}^4 \left[(1 - x_k)^2 + 1\right]$.

Đặt $X_k = 1 - x_k \in (-1; 1)$. Bất đẳng thức (1) tương đương với:

$$\sum_{k=1}^4 \ln(1 + X_k^2) \ge 8\ln\frac{13}{12}.$$

Xét $g(X) = \ln(1 + X^2)$ trên $(-1; 1)$, có $g''(X) = \dfrac{2(1 - X^2)}{(1 + X^2)^2} > 0$, nên $g$ lồi trên $(-1; 1)$. Theo định lí Viète, $\sum_{k=1}^4 x_k = \dfrac{7}{3} \Rightarrow \sum_{k=1}^4 X_k = \dfrac{5}{3}$, nên $\dfrac{1}{4}\sum_{k=1}^4 X_k = \dfrac{5}{12}$. Áp dụng bất đẳng thức Jensen:

$$\sum_{k=1}^4 g(X_k) \ge 4g\left(\frac{5}{12}\right) = 4\ln\left(1 + \frac{25}{144}\right) = 4\ln\frac{169}{144} = 8\ln\frac{13}{12}.$$

*Nhận xét (Đặng Hùng Thắng):* Đây là bài toán khó, không có bạn nào tham gia giải.

## Bài T11/571

*Đề bài:* Tìm tất cả các hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x) = f\left(\dfrac{x^2 + 6x - 2}{4}\right) - x^2 - 2x + 2$ với mọi $x \in \mathbb{R}$ (1).

**Lời giải.** Viết lại (1) dưới dạng $f(x) - 4x = f\left(\dfrac{x^2 + 6x - 2}{4}\right) - 4 \cdot \dfrac{x^2 + 6x - 2}{4}$. Đặt $g(x) = f(x) - 4x$ và $h(x) = g(x - 3)$ (liên tục trên $\mathbb{R}$), ta thu được:

$$h(x) = h\left(\frac{x^2 + 1}{4}\right), \quad \forall x \in \mathbb{R} \quad (3).$$

Do $h$ là hàm chẵn, chỉ cần xét trên $[0; +\infty)$. Phương trình $x = \dfrac{x^2 + 1}{4}$ có hai nghiệm $a_1 = 2 - \sqrt{3}$ và $a_2 = 2 + \sqrt{3}$.

- Với $a \in [0; a_1)$ hoặc $a \in (a_1; a_2)$: xét dãy $x_1 = a$, $x_{n+1} = \dfrac{x_n^2 + 1}{4}$. Dãy đơn điệu (tăng nếu $a < a_1$, giảm nếu $a \in (a_1; a_2)$) và hội tụ về $a_1$. Do $h$ liên tục và $h(a) = h(x_n)$ nên $h(a) = h(a_1)$.
- Với $a > a_2$: xét dãy $y_1 = a$, $y_{n+1} = \sqrt{4y_n - 1}$. Dãy giảm, bị chặn dưới bởi $a_2$ nên hội tụ về $a_2$, suy ra $h(a) = h(a_2)$.
- Chọn $z_n = a_2 - \dfrac{1}{n^2} \in (0; a_2)$ có $\lim z_n = a_2$, suy ra $h(a_1) = \lim h(z_n) = h(a_2)$.

Vậy $h(x) = c$ (hằng số) với mọi $x \in \mathbb{R}$, suy ra $f(x) = 4x + c$ ($\forall x \in \mathbb{R}$). Thử lại thỏa mãn.

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương bạn Huỳnh Nguyễn Lê Minh (9A7, THCS Phan Chu Trinh, Đà Lạt, Lâm Đồng) có lời giải đúng.

## Bài T12/571

*Đề bài:* Cho tam giác $ABC$ nội tiếp đường tròn $\omega$ có trực tâm $H$. $MN$ và $PQ$ là hai dây cung của $\omega$ vuông góc nhau tại $S$. Giao điểm hai đường thẳng Simson ứng với $M, N$ là $K$; ứng với $P, Q$ là $L$. Chứng minh $HKSL$ là hình bình hành.

**Lời giải (Nguyễn Minh Hà).** Kí hiệu $s_X$ là đường thẳng Simson của $X \in (O)$. Dùng bốn bổ đề:

1. $(s_M, s_N) \equiv \dfrac{1}{2}(\overrightarrow{ON}, \overrightarrow{OM}) \pmod{\pi}$.
2. $s_P$ đi qua trung điểm của $HP$.
3. Với $P$ thuộc đường tròn đường kính $MN$, hai đường thẳng $m, n$ qua $M, N$ song song $s_M, s_N$, và $m', n'$ là ảnh đối xứng của $m, n$ qua $PM, PN$ thì $R = m' \cap n' \in (O)$. Thật vậy:

$$(RM, RN) \equiv (m', PM) + (PM, PN) + (PN, n') \equiv (PM, m) + (PN, PM) + (n, PN) \equiv (n, m) \equiv \frac{1}{2}(\overrightarrow{OM}, \overrightarrow{ON}) \pmod{\pi}.$$

4. Tích hai phép đối xứng trục có hai trục vuông góc là phép đối xứng tâm tại giao điểm hai trục.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art07-fig03.svg' | relative_url }}" alt="Hình vẽ Bài T12/571 — Hình bình hành HKSL từ các đường thẳng Simson">
</figure>

Gọi $T$ là trung điểm $SH$; $K', L'$ là ảnh đối xứng của $H$ qua $K, L$; $R_1, R_2$ là ảnh đối xứng của $K', L'$ qua $MN, PQ$. Theo bổ đề 2, $K'M \parallel s_M$, $K'N \parallel s_N$, nên $R_1 M, R_1 N$ đối xứng với $K'M, K'N$ qua $SM, SN$. Theo bổ đề 1, $(R_1 M, R_1 N) \equiv -(s_M, s_N) \equiv \dfrac{1}{2}(\overrightarrow{OM}, \overrightarrow{ON}) \pmod{\pi}$, suy ra $R_1 \in (O)$. Tương tự $R_2 \in (O)$. Vì $S$ nằm trên đường tròn đường kính $NP$ nên theo bổ đề 3, $R_1 \equiv R_2 \equiv R$.

Do $MN \perp PQ$, theo bổ đề 4: $L' = \mathbb{R}_{PQ}(R) = (\mathbb{R}_{PQ} \circ \mathbb{R}_{MN})(K') = \mathbb{S}_S(K')$. Kết hợp $L, K, T$ lần lượt là trung điểm $HL', HK', HS$ suy ra $T$ là trung điểm $LK$, nên $HKSL$ là hình bình hành.

*Nhận xét:* Bài toán khó, không có bạn nào giải.

## Bài L1/571

*(Bản in ghi nhầm số hiệu thành Bài L12/571)*

*Đề bài:* Một bình cách nhiệt có dây đốt công suất không đổi chứa $2\text{ kg}$ nước đá ($c_d = 2000\text{ J/kg}\cdot\text{K}$) và $2\text{ kg}$ chất rắn $X$ ($c = 10000\text{ J/kg}\cdot\text{K}$) ở $-40^\circ\text{C}$. Từ đồ thị nhiệt độ theo thời gian ($AB$: từ $-40^\circ\text{C}$ lên $-20^\circ\text{C}$ trong $T_1 = 3$ phút; $BC$: giữ nguyên $-20^\circ\text{C}$ trong $T_2 = 5$ phút; $CD$: từ $-20^\circ\text{C}$ lên $0^\circ\text{C}$ trong $T_3 = 4$ phút), hãy xác định nhiệt nóng chảy $\lambda$ và nhiệt dung riêng trạng thái lỏng $c_x$ của chất $X$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art07-fig04.svg' | relative_url }}" alt="Đồ thị nhiệt độ theo thời gian Bài L1/571">
</figure>

**Lời giải (Đinh Thị Thái Quỳnh).** Với $m = 2\text{ kg}$, $\Delta t_1 = \Delta t_2 = 20^\circ\text{C}$, công suất dây đốt là $N$:

- Đoạn $AB$: $(c_d + c)m\Delta t_1 = N T_1$ (1).
- Đoạn $BC$: $\lambda m = N T_2$ (2).
- Đoạn $CD$: $(c_d + c_x)m\Delta t_2 = N T_3$ (3).

Từ (1) và (2): $\lambda = \dfrac{(c + c_d)\Delta t_1 T_2}{T_1} = 4 \cdot 10^5\text{ J/kg}$.

Từ (1) và (3): $c_x = \dfrac{(c_d + c)\Delta t_1 T_3}{\Delta t_2 T_1} - c_d = 14 \cdot 10^3\text{ J/kg}\cdot\text{K}$.

*Nhận xét:* Hoan nghênh bạn Lê Khánh Duy (10E5, TH-THCS-THPT Lê Thánh Tông, TP. Hồ Chí Minh) giải đúng.

## Bài L2/571

*(Bản in ghi nhầm số hiệu thành Bài L12/571)*

*Đề bài:* Truyền tải điện năng qua đường dây có tổng điện trở $R = 40\;\Omega$, hệ số công suất $k = 1$, hiệu suất $H = 98\%$, công suất nơi tiêu thụ $\mathcal{P}_{\text{tt}} = 196\text{ kW}$. Tính điện áp hiệu dụng $U$ đưa lên đường dây.

**Lời giải (Nguyễn Xuân Quang).**

$$\mathcal{P} = \frac{\mathcal{P}_{\text{tt}}}{H} = \frac{196}{0{,}98} = 200\text{ kW}; \quad \Delta\mathcal{P} = (1 - H)\mathcal{P} = 4\text{ kW}.$$

Từ $\Delta\mathcal{P} = \dfrac{\mathcal{P}^2}{U^2}R \Rightarrow U^2 = \dfrac{\mathcal{P}^2 R}{\Delta\mathcal{P}} = \dfrac{(200 \cdot 10^3)^2 \cdot 40}{4 \cdot 10^3} \Rightarrow U = 20\,000\text{ V} = 20\text{ kV}$.

*Nhận xét:* Hoan nghênh các bạn Nguyễn Tất Hoàng Anh, Nguyễn Tuấn Khải (Nghệ An), Lê Khánh Duy (TP. Hồ Chí Minh) và Trần Thảo Quyên (Đồng Tháp) có lời giải đúng.
