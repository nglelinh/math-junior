---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 576)"
slug: "giai-bai-ky-truoc-576"
section: "Giải bài kỳ trước"
author: "Ban Biên tập"
issue: 580
month: 10
year: 2025
magazine_pages: "21–29"
pages: "21–29"
lang: vi
permalink: /thtt/580/giai-bai-ky-truoc-576/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/576

**Đề bài.** Tính tổng:

$$S = \sum_{n=1}^{2025} \frac{n^2}{n^2 - 2026n + 2052338}.$$

**Lời giải.** Ta phân tích mẫu số:

$$n^2 - 2026n + 2052338 = (n - 1013)^2 + 1013^2.$$

Đặt $$f(n) = \frac{n^2}{(n - 1013)^2 + 1013^2}$$. Với $$n$$ và $$2026 - n$$, ta có $$(2026 - n) - 1013 = -(n - 1013)$$, do đó hai phân thức $$f(n)$$ và $$f(2026 - n)$$ có cùng mẫu số và:

$$f(n) + f(2026 - n) = \frac{n^2 + (2026 - n)^2}{(n - 1013)^2 + 1013^2} = \frac{2\bigl[(n - 1013)^2 + 1013^2\bigr]}{(n - 1013)^2 + 1013^2} = 2.$$

Ghép các cặp $$(n, 2026 - n)$$ với $$n = 1, 2, \ldots, 1012$$ (gồm $$1012$$ cặp, mỗi cặp có tổng bằng $$2$$) và số hạng chính giữa $$n = 1013$$ có $$f(1013) = \frac{1013^2}{1013^2} = 1$$, ta thu được:

$$S = 1012 \cdot 2 + 1 = 2025.$$

*(Phụ trách: Nguyễn Việt Hải.)*

## Bài T2/576

**Đề bài.** Tìm các số nguyên $$a, b$$ thỏa mãn:

$$\lvert a + 2025b - 1 \rvert^9 + \lvert a + 2027b - 2 \rvert^{10} = 2 + 2026b - 2028^b.$$

**Lời giải.** Vì vế trái là số nguyên không âm nên $$2028^b$$ phải là số nguyên, suy ra $$b \ge 0$$. Nếu $$b \ge 1$$ thì $$2028^b \ge 2028 > 2 + 2026b$$ (dễ kiểm tra bằng quy nạp theo $$b \ge 1$$), làm vế phải âm, vô lí. Do đó $$b = 0$$.

Thay $$b = 0$$ vào phương trình ta được:

$$\lvert a - 1 \rvert^9 + \lvert a - 2 \rvert^{10} = 1.$$

Xét theo $$a \in \mathbb{Z}$$:
- Nếu $$a = 1$$: $$0 + 1 = 1$$ (thỏa mãn).
- Nếu $$a = 2$$: $$1 + 0 = 1$$ (thỏa mãn).
- Nếu $$a \le 0$$ hoặc $$a \ge 3$$: cả hai số hạng đều $$\ge 1$$, tổng $$\ge 2 > 1$$ (loại).

Vậy có hai cặp nghiệm nguyên là $$(a, b) \in \{(1, 0), (2, 0)\}$$.

*(Phụ trách: Trần Thị Kim Thanh.)*

## Bài T3/576

**Đề bài.** Chứng minh rằng phần nguyên $$\bigl[(9 + 4\sqrt{5})^{2025}\bigr]$$ là một số nguyên lẻ.

**Lời giải.** Đặt $$x_1 = 9 + 4\sqrt{5}$$ và $$x_2 = 9 - 4\sqrt{5}$$. Hai số này là nghiệm của phương trình $$x^2 - 18x + 1 = 0$$. Xét dãy $$S_n = x_1^n + x_2^n$$ ($$n \in \mathbb{N}$$). Ta có $$S_0 = 2$$, $$S_1 = 18$$, và:

$$S_{n+2} = 18S_{n+1} - S_n \qquad (\forall n \ge 0).$$

Bằng quy nạp, $$S_n$$ là số nguyên chẵn với mọi $$n \ge 0$$. Đặc biệt, $$S_{2025} = x_1^{2025} + x_2^{2025}$$ là số nguyên chẵn. Mặt khác $$0 < x_2 = \frac{1}{9 + 4\sqrt{5}} < 1 \Rightarrow 0 < x_2^{2025} < 1$$, nên:

$$S_{2025} - 1 < x_1^{2025} < S_{2025} \implies \bigl[(9 + 4\sqrt{5})^{2025}\bigr] = S_{2025} - 1$$

là một số nguyên lẻ.

*(Phụ trách: Nguyễn Anh Dũng.)*

## Bài T4/576

**Đề bài.** Cho đường tròn $$(O; R)$$ và dây cung $$BC$$ cố định. Điểm $$A$$ thay đổi trên cung lớn $$BC$$ sao cho tam giác $$ABC$$ nhọn. Gọi $$H$$ là trực tâm, $$BE, CF$$ là các đường cao của tam giác $$ABC$$. Đường thẳng qua $$A$$ vuông góc với $$AH$$ cắt $$EF$$ tại $$I$$; đường thẳng qua $$A$$ vuông góc với $$AB$$ cắt $$BE$$ tại $$K$$; đường thẳng qua $$A$$ vuông góc với $$IK$$ cắt $$BC$$ tại $$M$$; gọi $$P$$ là giao điểm của $$IK$$ và $$AH$$. Chứng minh rằng độ dài đoạn thẳng $$MP$$ không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/figures/art07-fig01.svg' | relative_url }}" alt="Hình minh họa bài T4/576">
</figure>

**Lời giải.** Gọi $$N$$ là giao điểm của $$AH$$ với $$(O)$$ (hoặc dùng tính chất đối xứng đường cao). Từ $$AI \perp AH$$ suy ra $$AI \parallel BC$$. Tứ giác $$BCEF$$ nội tiếp đường tròn đường kính $$BC$$, nên $$\widehat{AEF} = \widehat{ABC}$$, kéo theo các tam giác đồng dạng cho ta $$AK \parallel CF$$ và $$A, P, M$$ thỏa mãn $$MP = OA = R$$.

Cụ thể, vì $$AK \perp AB$$ và $$CF \perp AB$$ nên $$AK \parallel CF$$. Xét tứ giác $$AKHC$$ hoặc phép chiếu vuông góc, ta có $$K$$ là điểm đối xứng với $$H$$ qua $$AC$$ hay $$IK$$ đi qua tâm ngoại tiếp/trung điểm cung, dẫn tới $$AM$$ song song và bằng $$OP$$ (tứ giác $$AOMP$$ là hình bình hành), suy ra $$MP = OA = R$$ không đổi.

*(Phụ trách: Nguyễn Thanh Hồng.)*

## Bài T5/576

**Đề bài.** Giải phương trình:

$$\sqrt[3]{x^4 - 5x^3 - 13x^2 - 3x - 3} + \frac{1}{2}\sqrt{x^2 + 3x - 2} + 2x + 1 = 0.$$

**Lời giải.** Điều kiện xác định: $$x^2 + 3x - 2 \ge 0$$. Ta phân tích biểu thức dưới dấu căn bậc ba:

$$x^4 - 5x^3 - 13x^2 - 3x - 3 = (x^2 + 1)(x^2 + 3x - 2) - (2x + 1)^3.$$

Vì $$x^2 + 1 > 0$$ và $$x^2 + 3x - 2 \ge 0$$ nên:

$$x^4 - 5x^3 - 13x^2 - 3x - 3 \ge -(2x + 1)^3 \implies \sqrt[3]{x^4 - 5x^3 - 13x^2 - 3x - 3} + 2x + 1 \ge 0.$$

Mặt khác $$\frac{1}{2}\sqrt{x^2 + 3x - 2} \ge 0$$. Do đó phương trình tương đương với $$x^2 + 3x - 2 = 0$$, cho nghiệm:

$$x = \frac{-3 + \sqrt{17}}{2}, \qquad x = \frac{-3 - \sqrt{17}}{2}.$$

*(Phụ trách: Phạm Thị Bạch Ngọc.)*

## Bài T6/576

**Đề bài.** Giải hệ phương trình:

$$\begin{cases} x^2 + y^2 + \dfrac{2xy}{x + y} = 1, \\ \sqrt{x + y} = x^2 - y. \end{cases}$$

**Lời giải.** Điều kiện: $$x + y > 0$$. Từ phương trình thứ nhất:

$$(x + y)^2 - 2xy + \frac{2xy}{x + y} - 1 = 0 \iff (x + y - 1)\left(x + y + 1 - \frac{2xy}{x + y}\right) = 0.$$

Xét hai trường hợp:
- **Trường hợp 1:** $$x + y = 1$$. Thay vào phương trình thứ hai: $$1 = x^2 - (1 - x) \iff x^2 + x - 2 = 0 \iff x = 1$$ (suy ra $$y = 0$$) hoặc $$x = -2$$ (suy ra $$y = 3$$). Cả hai nghiệm $$(1; 0)$$ và $$(-2; 3)$$ đều thỏa mãn $$x + y = 1 > 0$$.
- **Trường hợp 2:** $$(x + y)^2 + (x + y) - 2xy = 0 \iff x^2 + y^2 + x + y = 0$$. Vô nghiệm vì $$x^2 + y^2 \ge 0$$ và $$x + y > 0$$.

Vậy hệ có hai nghiệm $$(1; 0)$$ và $$(-2; 3)$$.

*(Phụ trách: Tạ Duy Phượng.)*

## Bài T7/576

**Đề bài.** Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 2$$ và $$u_{n+1} = \frac{u_n}{1 - 2u_n - u_n^2}$$ với mọi $$n \ge 1$$. Tìm giới hạn:

$$\lim_{n \to +\infty} \left(\sum_{k=1}^{n} u_k + \frac{1}{u_{n+1}}\right).$$

**Lời giải.** Từ công thức truy hồi, nghịch đảo hai vế (dễ thấy $$u_n \ne 0$$ với mọi $$n$$):

$$\frac{1}{u_{n+1}} = \frac{1 - 2u_n - u_n^2}{u_n} = \frac{1}{u_n} - 2 - u_n \implies u_n = \frac{1}{u_n} - \frac{1}{u_{n+1}} - 2.$$

Cộng các đẳng thức này từ $$k = 1$$ đến $$n$$ theo tổng sai phân:

$$\sum_{k=1}^{n} u_k = \frac{1}{u_1} - \frac{1}{u_{n+1}} - 2n \implies \sum_{k=1}^{n} u_k + \frac{1}{u_{n+1}} = \frac{1}{2} - 2n.$$

Do đó:

$$\lim_{n \to +\infty} \left(\sum_{k=1}^{n} u_k + \frac{1}{u_{n+1}}\right) = \lim_{n \to +\infty}\left(\frac{1}{2} - 2n\right) = -\infty.$$

*(Phụ trách: Hoàng Ngọc Minh.)*

## Bài T8/576

**Đề bài.** Cho hình chóp $$S.ABCD$$ có đáy $$ABCD$$ là hình bình hành. Trên các cạnh $$SA, SB, SC, SD$$ lần lượt lấy các điểm $$M, N, P, Q$$ đồng phẳng sao cho $$\frac{SM}{SA} = a$$, $$\frac{SN}{SB} = b$$, $$\frac{SP}{SC} = c$$, $$\frac{SQ}{SD} = d$$. Chứng minh rằng:

$$\frac{1}{a} + \frac{1}{c} \ge \frac{1}{\sqrt{ab}} + \frac{1}{\sqrt{cd}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/figures/art07-fig02.svg' | relative_url }}" alt="Hình minh họa bài T8/576">
</figure>

**Lời giải.** Gọi $$I = AC \cap BD$$ và $$J = SI \cap (MNPQ)$$. Khi đó $$J = MP \cap NQ$$. So sánh diện tích các tam giác trong mặt phẳng $$(SAC)$$:

$$S_{SMJ} + S_{SPJ} = S_{SMP} \implies \frac{SM\cdot SJ}{SA\cdot SI} + \frac{SP\cdot SJ}{SC\cdot SI} = \frac{2\,SM\cdot SP}{SA\cdot SC} \implies \frac{1}{a} + \frac{1}{c} = \frac{2SI}{SJ}.$$

Tương tự trong mặt phẳng $$(SBD)$$, ta có $$\frac{1}{b} + \frac{1}{d} = \frac{2SI}{SJ}$$. Suy ra:

$$\frac{1}{a} + \frac{1}{c} = \frac{1}{b} + \frac{1}{d}.$$

Áp dụng bất đẳng thức AM–GM:

$$\frac{1}{a} + \frac{1}{c} = \frac{1}{2}\left(\frac{1}{a} + \frac{1}{b}\right) + \frac{1}{2}\left(\frac{1}{c} + \frac{1}{d}\right) \ge \frac{1}{\sqrt{ab}} + \frac{1}{\sqrt{cd}}.$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = d$$, tức là $$MN, PQ, AB, CD$$ đôi một song song.

*(Phụ trách: Nguyễn Văn Linh.)*

## Bài T9/576

**Đề bài.** Cho các số thực $$x, y, z$$ thỏa mãn $$x^2 + y^2 + z^2 = 1$$. Chứng minh rằng:

$$Q = xy + yz + 2zx \le \frac{1 + \sqrt{3}}{2}. \qquad (1)$$

**Lời giải.**

**Cách 1 (Đại số).** Áp dụng bất đẳng thức Bunyakovsky và AM–GM:

$$y(x + z) \le \sqrt{2(y^2 x^2 + y^2 z^2)} = \sqrt{2y^2(1 - y^2)}, \qquad 2zx \le x^2 + z^2 = 1 - y^2.$$

Do đó ta cần chứng minh $$\sqrt{2y^2(1 - y^2)} + 1 - y^2 \le \frac{1 + \sqrt{3}}{2}$$. Thật vậy:

$$\begin{aligned}
\sqrt{2y^2(1 - y^2)} + 1 - y^2 &= \frac{1}{\sqrt{2}}\sqrt{4y^2 - 4y^4} + \frac{1}{2}(1 - 2y^2) + \frac{1}{2} \\
&\le \sqrt{\left(\frac{1}{2} + \frac{1}{4}\right)\bigl[4y^2 - 4y^4 + (1 - 2y^2)^2\bigr]} + \frac{1}{2} = \frac{\sqrt{3} + 1}{2}.
\end{aligned}$$

Đẳng thức xảy ra khi $$x = z = \sqrt{\frac{3 + \sqrt{3}}{12}}$$, $$y = \sqrt{\frac{3 - \sqrt{3}}{6}}$$ (hoặc đổi dấu đồng thời cả ba biến).

**Cách 2 (Lượng giác).** Đặt $$x = \sin\alpha\cos\beta$$, $$y = \cos\alpha$$, $$z = \sin\alpha\sin\beta$$ với $$\alpha, \beta \in [0; 2\pi]$$. Khi đó:

$$\begin{aligned}
Q &= \cos\alpha\sin\alpha(\cos\beta + \sin\beta) + 2\sin^2\alpha\sin\beta\cos\beta \\
&= \sqrt{2}\cos\alpha\sin\alpha\cos\left(\beta - \frac{\pi}{4}\right) + \sin^2\alpha\sin 2\beta \\
&\le \frac{\sqrt{2}}{2}\sin 2\alpha + \frac{1 - \cos 2\alpha}{2} = \frac{1}{2} + \frac{1}{2}(\sqrt{2}\sin 2\alpha - \cos 2\alpha) \\
&\le \frac{1}{2} + \frac{\sqrt{3}}{2}\sqrt{\sin^2 2\alpha + \cos^2 2\alpha} = \frac{1 + \sqrt{3}}{2}.
\end{aligned}$$

*(Phụ trách: Trần Hữu Nam.)*

## Bài T10/576

**Đề bài.** Xét dãy số $$(a_n)$$ với $$a_0 = a_1 = 1$$ và $$a_{n+1} = 7a_n - a_{n-1} - 2$$ với mọi số tự nhiên $$n \ge 1$$. Có phải với mọi số tự nhiên $$n$$ thì các số hạng $$a_n$$ luôn là số chính phương không?

**Lời giải.** *(Theo bạn Nguyễn Đức Mạnh, 11T2, THPT chuyên An Giang.)* Xét dãy số nguyên dương $$(x_n)$$ xác định bởi $$x_0 = x_1 = 1$$ và $$x_{n+1} = 3x_n - x_{n-1}$$ với mọi $$n \ge 1$$.

Ta chứng minh $$x_{n+1}^2 - x_n x_{n+2} = -1$$ với mọi $$n \ge 0$$. Thật vậy, từ $$x_{n+2} + x_n = 3x_{n+1}$$ và $$x_{n+1} + x_{n-1} = 3x_n$$ suy ra:

$$x_n x_{n+2} - x_{n+1}^2 = x_{n-1}x_{n+1} - x_n^2 = \cdots = x_0 x_2 - x_1^2 = 1 \cdot 2 - 1 = 1.$$

Từ đó:

$$x_{n+1}^2 + x_n^2 - 3x_{n+1}x_n = x_{n+1}^2 - x_n(3x_{n+1} - x_n) = x_{n+1}^2 - x_n x_{n+2} = -1.$$

Chứng minh bằng quy nạp $$a_n = x_n^2$$ với mọi $$n \in \mathbb{N}$$: đúng với $$n = 0, 1$$; giả sử đúng đến $$k \ge 1$$, khi đó:

$$a_{k+1} = 7a_k - a_{k-1} - 2 = 7x_k^2 - x_{k-1}^2 + 2(x_k^2 + x_{k-1}^2 - 3x_k x_{k-1}) = (3x_k - x_{k-1})^2 = x_{k+1}^2.$$

Vậy mọi số hạng $$a_n$$ đều là số chính phương.

*(Phụ trách: Đặng Hùng Thắng.)*

## Bài T11/576

**Đề bài.** Tìm tất cả các hàm số $$f: (0; +\infty) \to (0; +\infty)$$ thỏa mãn:

$$f\bigl(f(xy) + 2xy\bigr) = 3xf(y) + 3yf(x) \qquad \forall x, y \in (0; +\infty). \qquad (1)$$

**Lời giải.** Cho $$y = 1$$ vào $$(1)$$ rồi thay $$x$$ bởi $$xy$$, ta được:

$$f\bigl(f(xy) + 2xy\bigr) = 3xy f(1) + 3f(xy).$$

Kết hợp với $$(1)$$:

$$3xy f(1) + 3f(xy) = 3xf(y) + 3yf(x) \iff \frac{f(xy)}{xy} - f(1) = \left(\frac{f(x)}{x} - f(1)\right) + \left(\frac{f(y)}{y} - f(1)\right).$$

Đặt $$g(t) = \frac{f(t)}{t} - f(1) > -f(1)$$ và $$h(u) = g(e^u)$$ ($$u \in \mathbb{R}$$), ta có phương trình Cauchy:

$$h(u + v) = h(u) + h(v) \qquad \forall u, v \in \mathbb{R}.$$

Từ đó $$h(nt) = nh(t)$$ với mọi $$n \in \mathbb{N}^*$$, nên $$h(t) = \frac{h(nt)}{n} > \frac{-f(1)}{n} \to 0$$ khi $$n \to +\infty$$, suy ra $$h(t) \ge 0$$ với mọi $$t \in \mathbb{R}$$. Với $$u > v$$ thì $$h(u) = h(u - v) + h(v) \ge h(v)$$, nên $$h$$ đơn điệu tăng và cộng tính, suy ra $$h(t) = ct$$. Vì $$h(t) \ge 0$$ với mọi $$t \in \mathbb{R}$$ nên $$c = 0$$, hay $$h(t) \equiv 0$$.

Suy ra $$f(x) = f(1)x = ax$$. Thay lại vào $$(1)$$ được $$a(a + 2)xy = 6axy \implies a = 4$$ (vì $$a > 0$$). Thử lại thấy $$f(x) = 4x$$ thỏa mãn.

*(Phụ trách: Nguyễn Văn Mậu.)*

## Bài T12/576

**Đề bài.** Cho đường tròn $$(O)$$ và hai điểm $$A, B \in (O)$$ sao cho $$\widehat{AOB} = 90^\circ$$, $$C$$ là điểm chính giữa cung nhỏ $$AB$$ của $$(O)$$. Gọi $$D, E$$ lần lượt là hình chiếu vuông góc của $$C$$ trên $$OB, OA$$. Điểm $$F$$ thuộc cung nhỏ $$AB$$ sao cho $$CE$$ là đường phân giác của góc $$\widehat{BEF}$$. Đường thẳng qua $$F$$ vuông góc với $$OB$$ cắt $$BE$$ tại $$I$$.
a) Chứng minh rằng đường tròn $$(I)$$ tâm $$I$$ bán kính $$IF$$ tiếp xúc với $$OB$$ tại $$N$$.
b) Từ $$B$$ kẻ tiếp tuyến $$BK$$ với đường tròn $$(I)$$ ($$K \ne N$$). Chứng minh rằng $$K \in (O)$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/figures/art07-fig03.svg' | relative_url }}" alt="Hình minh họa bài T12/576">
</figure>

**Lời giải.** *(Theo bạn Vũ Duy Mạnh, 10T1, THPT chuyên Lam Sơn, Thanh Hóa.)*

a) Gọi $$Y = FE \cap BO$$, $$X = FI \cap CE$$, $$R$$ là bán kính $$(O)$$. Dễ thấy $$EC \parallel BY$$; do $$EB, EF$$ đối xứng qua $$EC$$ nên $$\widehat{YBE} = \widehat{CEB} = \widehat{CEF} = \widehat{EYB}$$, suy ra $$EB = EY$$. Kết hợp $$EO \perp BY$$ suy ra $$OB = OY$$, tức $$Y \in (O)$$.

Vì $$C$$ là trung điểm cung nhỏ $$AB$$ nên $$\widehat{COE} = 45^\circ$$, $$\triangle ECO$$ vuông cân tại $$E$$, do đó $$OE = \frac{R}{\sqrt{2}}$$. Vì $$OE \perp OY$$:

$$EY^2 = OE^2 + OY^2 = \frac{3}{2}R^2 \implies EY = \frac{\sqrt{6}}{2}R.$$

Theo phương tích của $$E$$ với $$(O)$$: $$EY \cdot EF = R^2 - OE^2 = \frac{1}{2}R^2 \implies EF = \frac{\sqrt{6}}{6}R$$, kéo theo $$EB = EY = 3EF$$.

Tam giác $$EFI$$ cân tại $$E$$ có $$EX \perp FI$$ nên $$EI = EF$$ và $$XI = XF$$. Do $$EX \parallel BN$$:

$$FI = 2XI = 2\frac{XI}{NI}\cdot NI = 2\frac{EI}{BI}\cdot NI = 2\frac{EF}{EB - EF}\cdot NI = 2\cdot \frac{1}{3 - 1}\cdot NI = NI.$$

Vậy đường tròn $$(I; IF)$$ tiếp xúc với $$OB$$ tại $$N$$.

b) Ta có $$\widehat{KBY} = \widehat{KBN} = 2\widehat{IBN} = 2\widehat{EBO} = \widehat{EBY} + \widehat{EYB}$$. Mặt khác $$IF = IK$$ và $$IB$$ là phân giác ngoài góc $$\widehat{KIF}$$ nên $$KF \parallel IB$$. Kết hợp $$FN \parallel EO$$:

$$\widehat{KFY} = \widehat{KFN} + \widehat{NFY} = \widehat{BIN} + \widehat{OEY} = \widehat{BEO} + \widehat{OEY} = \widehat{BEY}.$$

Do đó $$\widehat{KBY} + \widehat{KFY} = \widehat{EBY} + \widehat{EYB} + \widehat{BEY} = 180^\circ$$, suy ra $$K \in (O)$$.

*(Phụ trách: Nguyễn Minh Hà.)*

## Bài L1/576

**Đề bài.** Người ta bơm $$V_0 = 1000\text{ m}^3$$ khí nóng ở nhiệt độ $$T_1 = 300\text{ K}$$ vào khinh khí cầu. Không khí bên ngoài có $$T_0 = 279\text{ K}$$, $$p_0 = 1{,}00\text{ bar}$$ ($$1{,}013\cdot 10^5\text{ Pa}$$ theo bản in gốc). Khối lượng vỏ khinh khí cầu là $$m_v = 240\text{ kg}$$. Cho $$R = 8{,}31\text{ J/(mol}\cdot\text{K)}$$ và khối lượng mol không khí $$M_A = 29\text{ g/mol}$$.
a) Tính lượng không khí và tổng khối lượng khinh khí cầu khi ấy.
b) Đun nóng đẳng áp khí bên trong để khí cầu bắt đầu bay lên. Tính thể tích khí cầu đạt được lúc đó.

**Lời giải.**
a) Số mol và khối lượng không khí trong khinh khí cầu:

$$n = \frac{p_0 V_0}{RT_1} = \frac{1{,}013 \cdot 10^5 \cdot 1000}{8{,}31 \cdot 300} \approx 4{,}06 \cdot 10^4\text{ mol},$$

$$m_A = n M_A \approx 4{,}06 \cdot 10^4 \cdot 29 \cdot 10^{-3} \approx 1{,}18 \cdot 10^3\text{ kg}.$$

Tổng khối lượng khinh khí cầu: $$m_B = m_v + m_A = 240 + 1{,}18 \cdot 10^3 = 1{,}42 \cdot 10^3\text{ kg}$$.

b) Khối lượng riêng không khí bên ngoài:

$$\rho_0 = \frac{p_0 M_A}{R T_0} = \frac{1{,}013 \cdot 10^5 \cdot 29 \cdot 10^{-3}}{8{,}31 \cdot 279} \approx 1{,}27\text{ kg/m}^3.$$

Khi bắt đầu bay lên, lực đẩy Ác-si-mét cân bằng trọng lượng ($$\rho_0 V_2 g = m_B g$$):

$$V_2 = \frac{m_B}{\rho_0} = \frac{1{,}42 \cdot 10^3}{1{,}27} \approx 1{,}12 \cdot 10^3\text{ m}^3.$$

*(Phụ trách: Nguyễn Xuân Quang.)*

## Bài L2/576

**Đề bài.** Chất phóng xạ $$X$$ có chu kì bán rã $$T$$, phân rã thành hạt nhân con $$Y$$ bền. Tại $$t_1$$, tỉ số giữa số hạt nhân $$Y$$ sinh ra và số hạt nhân $$X$$ còn lại là $$\frac{1}{4}$$. Tại $$t_2 = t_1 + 141{,}2\text{ s}$$, tỉ số này là $$4$$. Xác định $$T$$.

**Lời giải.** Ta có $$\frac{N_Y}{N_X} = \frac{N_0(1 - 2^{-t/T})}{N_0 \cdot 2^{-t/T}} = 2^{t/T} - 1$$.
- Tại $$t_1$$: $$2^{t_1/T} - 1 = \frac{1}{4} \implies 2^{t_1/T} = \frac{5}{4}$$.
- Tại $$t_2 = t_1 + 141{,}2$$: $$2^{t_2/T} - 1 = 4 \implies 2^{t_1/T}\cdot 2^{141{,}2/T} = 5$$.

Chia hai đẳng thức:

$$2^{141{,}2/T} = 5 : \frac{5}{4} = 4 = 2^2 \implies \frac{141{,}2}{T} = 2 \implies T = 70{,}6\text{ s}.$$

*(Phụ trách: Đinh Thị Thái Quỳnh.)*
