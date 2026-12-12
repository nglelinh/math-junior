---
layout: thtt_article
title: "Giải bài kỳ trước (Số 500)"
slug: giai-bai-ky-truoc-500
section: Giải bài kỳ trước
author: Nhiều tác giả
issue: 504
month: "06"
year: 2019
magazine_pages: "19–27"
pages: [21, 22, 23, 24, 25, 26, 27, 28, 29]
lang: vi
permalink: /thtt/504/giai-bai-ky-truoc-500/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu đề mục Giải bài kỳ trước">
</figure>

## Bài T1/500

**Đề bài.** Tìm các giá trị nguyên của $x$ thỏa mãn $(x - 2018)^3 + (x - 2019)^3 = 2020 - x$.

**Lời giải.** Đặt $x - 2018 = a$ với $a$ là số nguyên thì $x - 2019 = a - 1$ và $x - 2020 = a - 2$.

Từ đó $(x - 2018)^3 + (x - 2019)^3 = 2020 - x$ trở thành $a - 2 + a^3 + (a - 1)^3 = 0$, hay là
$$a - 1 + a^3 - 1 + (a - 1)^3 = 0 \quad (*)$$

Xét ba trường hợp sau:
1. Nếu $a > 1$ thì $a - 1 > 0,\; a^3 - 1 > 0$ và $(a - 1)^3 > 0$, suy ra $a - 1 + a^3 - 1 + (a - 1)^3 > 0$, không thỏa mãn $(*)$.
2. Nếu $a < 1$ thì $a - 1 < 0,\; a^3 - 1 < 0$ và $(a - 1)^3 < 0$, suy ra $a - 1 + a^3 - 1 + (a - 1)^3 < 0$, không thỏa mãn $(*)$.
3. Nếu $a = 1$ thì $a - 1 + a^3 - 1 + (a - 1)^3 = 0$, thỏa mãn $(*)$. Lúc đó $x - 2018 = a = 1$.

Số $x = 2019$ là số duy nhất thỏa mãn đề bài. $\square$

*Nhận xét.* Cách giải trực tiếp là xét ba trường hợp: $x = 2019,\; x \ge 2020,\; x \le 2018$ và so sánh hai vế của hệ thức ở đề bài tương tự như trên. *(Nhiều bạn đọc ở Phú Thọ, Hà Nội, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Sóc Trăng gửi lời giải đúng.)*

*NGUYỄN VIỆT HẢI*

## Bài T2/500

**Đề bài.** Xét $2019$ số tự nhiên dạng $x_n = 2^{2^n} + 1;\; n = 1, 2, \dots, 2019$. Chứng minh rằng:
$$\frac{1}{x_1} + \frac{2}{x_2} + \frac{2^2}{x_3} + \dots + \frac{2^{2018}}{x_{2019}} < \frac{1}{3}.$$

**Lời giải.** Đặt $y_n = 2^{2^n} - 1;\; n = 1, 2, \dots, 2019$. Với mỗi $n = 1, 2, \dots, 2019$ ta có:
$$\frac{1}{y_n} - \frac{2}{y_{n+1}} = \frac{1}{2^{2^n} - 1} - \frac{2}{2^{2^{n+1}} - 1} = \frac{(2^{2^n})^2 - 2 \cdot 2^{2^n} + 1}{(2^{2^n} - 1)(2^{2^{n+1}} - 1)} = \frac{(2^{2^n} - 1)^2}{(2^{2^n} - 1)(2^{2^{n+1}} - 1)} = \frac{2^{2^n} - 1}{(2^{2^n})^2 - 1} = \frac{1}{2^{2^n} + 1} = \frac{1}{x_n}.$$

Do đó
$$\frac{1}{x_1} = \frac{1}{y_1} - \frac{2}{y_2}; \quad \frac{2}{x_2} = \frac{2}{y_2} - \frac{2^2}{y_3}; \quad \dots; \quad \frac{2^{2018}}{x_{2019}} = \frac{2^{2018}}{y_{2019}} - \frac{2^{2019}}{y_{2020}}.$$

Vậy
$$\frac{1}{x_1} + \frac{2}{x_2} + \frac{2^2}{x_3} + \dots + \frac{2^{2018}}{x_{2019}} = \frac{1}{y_1} - \frac{2^{2019}}{y_{2020}} < \frac{1}{y_1} = \frac{1}{3}.$$

*(Chúc mừng các bạn đọc ở Quảng Ngãi, Hà Nội, Vĩnh Phúc, Sóc Trăng, Nghệ An có lời giải đúng.)*

*NGUYỄN THỊ TRƯỜNG*

## Bài T3/500

**Đề bài.** Cho $0 < x < y \le z \le 2$ và $3x + 2y + z = 9$. Tìm giá trị lớn nhất của biểu thức $A = 3x^2 + 2y^2 + z^2$.

**Lời giải.**

*Cách 1.* Từ giả thiết $0 < x < y \le z \le 2$ và $3x + 2y + z = 9$ suy ra
$$3x = 9 - 2y - z \ge 9 - 2 \cdot 2 - 2 = 3 \Rightarrow x \ge 1.$$
Do đó $1 \le x < y \le z \le 2$. Từ đó ta có
$$\begin{cases} (x - 1)(x - 2) \le 0 \\ (y - 1)(y - 2) \le 0 \\ (z - 1)(z - 2) \le 0 \end{cases} \Leftrightarrow \begin{cases} x^2 \le 3x - 2 \\ y^2 \le 3y - 2 \\ z^2 \le 3z - 2 \end{cases} \Leftrightarrow \begin{cases} 3x^2 \le 9x - 6 & (1) \\ 2y^2 \le 6y - 4 & (2) \\ z^2 \le 3z - 2 & (3) \end{cases}$$

Cộng theo vế của $(1), (2)$ và $(3)$ ta có
$$A = 3x^2 + 2y^2 + z^2 \le 9x - 6 + 6y - 4 + 3z - 2 = 3(3x + 2y + z) - 12 = 3 \cdot 9 - 12 = 15.$$
Do đó $A \le 15$. Dấu "$=$" xảy ra khi $x = 1,\; y = 2,\; z = 2$. Vậy giá trị lớn nhất của biểu thức $A$ là $15$.

*Cách 2.* Ta có $0 < x < y \le z \le 2$ và $3x + 2y + z = 9$ suy ra $3x^2 + x(2y + z) = 9x$; $2y(y - x) \le 4(y - x)$; $z(z - x) \le 2(z - x)$ (các đẳng thức đồng thời xảy ra khi $y = z = 2$). Từ đó
$$3x^2 + x(2y + z) + 2y(y - x) + z(z - x) \le 9x + 4(y - x) + 2(z - x)$$
nên $A = 3x^2 + 2y^2 + z^2 \le 3x + 4y + 2z$.

Áp dụng bất đẳng thức Bunyakovsky, ta có
$$A^2 \le (\sqrt{3} \cdot \sqrt{3}x + 2\sqrt{2} \cdot \sqrt{2}y + 2z)^2 \le \left[(\sqrt{3})^2 + (2\sqrt{2})^2 + 2^2\right](3x^2 + 2y^2 + z^2) = 15A.$$
Do đó $A \le 15$. Dấu "$=$" xảy ra khi $x = 1,\; y = z = 2$. Vậy giá trị lớn nhất của biểu thức $A$ là $15$. $\square$

*PHẠM THỊ BẠCH NGỌC*

## Bài T4/500

**Đề bài.** Cho tam giác $ABC$ có $AB < BC$. Trên cạnh $BC$ lấy điểm $D$ sao cho $CD = AB$. Qua $D$ kẻ đường thẳng song song với $AC$, đường thẳng này cắt tia phân giác của góc $\widehat{ABC}$ tại $I$. Từ $I$ kẻ $IH$ vuông góc với cạnh $BC$ tại $H$. Từ $H$ kẻ $HE$ vuông góc với $AB$ tại $E$ và kẻ $HF$ vuông góc với $AD$ tại $F$. Chứng minh $\widehat{AEI} = \widehat{AFI}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-18-t4-500.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/500">
  <figcaption>Hình vẽ minh họa Bài T4/500</figcaption>
</figure>

**Lời giải.** Gọi $M$ là giao điểm của $AI$ và $BC$. Áp dụng tính chất đường phân giác và định lý Thales ta có
$$\frac{BM}{BA} = \frac{IM}{IA} = \frac{DM}{DC}.$$
Kết hợp với giả thiết $DC = AB$, suy ra $M$ là trung điểm của $BD$. Qua $I$ kẻ đường thẳng song song với $BC$, cắt $AB$ và $AD$ lần lượt tại $P, Q$. Ta có $HI \perp PQ$.

Theo hệ quả của định lí Thales, $\dfrac{MB}{MD} = \dfrac{IP}{IQ} = 1$ nên $I$ là trung điểm của $PQ$.

Suy ra $\triangle PHQ$ cân tại $H$, ta có $\widehat{PHI} = \widehat{QHI}$ $(1)$.

Vì $\widehat{HIQ} = \widehat{HFQ} = 90^\circ$ nên tứ giác $HFQI$ nội tiếp, suy ra $\widehat{AFI} = \widehat{QHI}$ $(2)$.

Tương tự, $\widehat{HIP} = \widehat{HEP} = 90^\circ$ nên tứ giác $HEPI$ nội tiếp, suy ra $\widehat{AEI} = \widehat{PHI}$ $(3)$.

Từ $(1), (2)$ và $(3)$ suy ra $\widehat{AEI} = \widehat{AFI}$. $\square$

*Nhận xét.* Chỉ có hai bạn có lời giải tốt, đó là bạn *Nguyễn Văn Chung* và bạn *Trương Công Cảnh*, 8A, THCS Lý Nhật Quang, Đô Lương, Nghệ An.

*NGUYỄN THANH HỒNG*

## Bài T5/500

**Đề bài.** Giải hệ phương trình
$$\begin{cases} xy(x + y) - x(y - 1) - \dfrac{3}{8}(y^2 + 1) = 0 \\ xy^2 + x - y = 0 \end{cases}.$$

**Lời giải.** Hệ phương trình có thể viết thành:
$$\begin{cases} x(y^2 + 1) + x^2 y - xy - \dfrac{3}{8}(y^2 + 1) = 0 & (1) \\ x(y^2 + 1) = y & (2) \end{cases}$$
Từ $(2)$ có $x = 0 \Leftrightarrow y = 0$, không thỏa mãn $(1)$. Do đó $x \ne 0;\; y \ne 0$. Từ $(2) \Rightarrow y^2 + 1 = \dfrac{y}{x}$. Thay vào $(1)$, ta được
$$y + x^2 y - xy - \frac{3y}{8x} = 0 \Leftrightarrow y(8x^3 - 8x^2 + 8x - 3) = 0 \Leftrightarrow 8x^3 - 8x^2 + 8x - 3 = 0$$
$$\Leftrightarrow (2x - 1)(4x^2 - 2x + 3) = 0 \Leftrightarrow x = \frac{1}{2}$$
(phương trình $4x^2 - 2x + 3 = 0$ vô nghiệm). Thay $x = \dfrac{1}{2}$ vào $(2)$, ta được $\dfrac{1}{2}(y^2 + 1) = y \Leftrightarrow y^2 - 2y + 1 = 0 \Leftrightarrow y = 1$.

Thử lại, ta thấy $x = \dfrac{1}{2};\; y = 1$ thỏa mãn các phương trình trong hệ. Vậy hệ phương trình đã cho có nghiệm duy nhất $(x; y) = \left(\dfrac{1}{2}; 1\right)$. $\square$

*NGUYỄN ANH DŨNG*

## Bài T6/500

**Đề bài.** Tìm nghiệm $x \in [-1; 0]$ của phương trình $\sqrt{x + 1} + \sqrt[3]{x^2 + 1} = 2$.

**Lời giải.** *(Dựa trên ý tưởng của nhiều bạn.)* Áp dụng bất đẳng thức Cauchy, ta có
$$\sqrt{x + 1} = \sqrt{1 \cdot (x + 1)} \le \frac{(x + 1) + 1}{2}, \qquad \sqrt[3]{x^2 + 1} = \sqrt[3]{(x^2 + 1) \cdot 1 \cdot 1} \le \frac{(x^2 + 1) + 1 + 1}{3}.$$
Cộng theo vế, ta có:
$$\sqrt{x + 1} + \sqrt[3]{x^2 + 1} \le \frac{x(x + 1)}{3} + \frac{x}{6} + 2.$$
Do $x \in [-1; 0]$, cho nên $\dfrac{x(x + 1)}{3} + \dfrac{x}{6} + 2 \le 2$ với đẳng thức xảy ra chỉ khi $x = 0$. Như vậy, phương trình $\sqrt{x + 1} + \sqrt[3]{x^2 + 1} = 2$ chỉ có nghiệm duy nhất $x = 0$. $\square$

*(Tất cả các bạn gửi lời giải từ Bắc Ninh, Bến Tre, Bình Định, Cần Thơ, Đà Nẵng, Đồng Nai, Đồng Tháp, Hà Nam, Hà Nội, Hà Tĩnh, Long An, Nam Định, Nghệ An, Phú Thọ, Phú Yên, Quảng Bình, Quảng Trị, Sóc Trăng, Thanh Hóa, Thừa Thiên Huế, Vĩnh Long đều giải đúng bài toán này.)*

*VŨ ĐÌNH HÒA*

## Bài T7/500

**Đề bài.** Giải phương trình
$$(2 + \sqrt{3})^{|\sin x|} + \left(\frac{\sqrt{2} + \sqrt{6}}{2}\right)^{|\cos x|} = \frac{2 + \sqrt{2} + \sqrt{6}}{2}.$$

**Lời giải.** Để cho gọn ta đặt $a = \dfrac{\sqrt{2} + \sqrt{6}}{2}$. Ta có
$$a^2 = \frac{2 + 6 + 2\sqrt{12}}{4} = 2 + \sqrt{3}, \qquad 1 < 2 + \sqrt{3} < 4 \Rightarrow 1 < a < 2.$$
Phương trình đã cho tương đương với $a^{2|\sin x|} + a^{|\cos x|} = 1 + a$.

Giả sử $x$ là một nghiệm của phương trình. Nhận xét:
$$1 + a = a^{2|\sin x|} + a^{|\cos x|} \ge a^{2\sin^2 x} + a^{\cos^2 x} \quad (\text{do } a > 1,\; |\sin x| \le 1,\; |\cos x| \le 1)$$
$$= a^{2t} + a^{1 - t} \quad (\text{trong đó kí hiệu } t = \sin^2 x,\; 0 \le t \le 1)$$
$$\Rightarrow a^t + a^{t+1} \ge a^{3t} + a \Rightarrow 0 \ge a^{3t} - a^t - a^{t+1} + a = a^t(a^t - 1)(a^t + 1) - a(a^t - 1) = (a^t - 1)(a^{2t} + a^t - a)$$
$$\Rightarrow 0 \ge a^t - 1 \quad (\text{do } a^{2t} + a^t \ge 1 + 1 = 2 > a) \Rightarrow t = 0 \quad (\text{vì } t \ge 0,\; a > 1) \Rightarrow \sin x = 0 \Rightarrow x = k\pi\; (k \in \mathbb{Z}).$$

Thử lại các số trên là nghiệm của phương trình. Vậy tất cả các nghiệm của phương trình là $x = k\pi\; (k \in \mathbb{Z})$. $\square$

*NGUYỄN MINH ĐỨC*

## Bài T8/500

**Đề bài.** Cho tam giác $ABC$ với độ dài các đường cao là $h_a, h_b, h_c$; $a, b, c$ lần lượt là độ dài các cạnh $BC, CA, AB$. Chứng minh rằng
$$\frac{a}{h_a} + \frac{b}{h_b} + \frac{c}{h_c} \ge 2\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right).$$

**Lời giải.** Gọi $R, S$ theo thứ tự là bán kính đường tròn ngoại tiếp, diện tích của tam giác $ABC$. Từ định lý hàm số sin, định lý hàm số côsin và công thức Héron ta có
$$2\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right) = \frac{\sin A}{\cos^2\frac{A}{2}} + \frac{\sin B}{\cos^2\frac{B}{2}} + \frac{\sin C}{\cos^2\frac{C}{2}} = \frac{a}{R(1 + \cos A)} + \frac{b}{R(1 + \cos B)} + \frac{c}{R(1 + \cos C)}$$
$$= \frac{2abc}{R\left[(b + c)^2 - a^2\right]} + \frac{2abc}{R\left[(a + c)^2 - b^2\right]} + \frac{2abc}{R\left[(a + b)^2 - c^2\right]}$$
$$= \frac{1}{2S}\left[\frac{16S^2}{(b + c - a)(b + c + a)} + \frac{16S^2}{(a + c - b)(a + c + b)} + \frac{16S^2}{(a + b - c)(a + b + c)}\right]$$
$$= \frac{1}{2S}\left[(a + b - c)(a + c - b) + (b + c - a)(b + a - c) + (c + a - b)(c + b - a)\right]$$
$$= \frac{1}{2S}\left[a^2 + b^2 + c^2 - (b - c)^2 - (c - a)^2 - (a - b)^2\right] \le \frac{a^2}{2S} + \frac{b^2}{2S} + \frac{c^2}{2S} = \frac{a}{h_a} + \frac{b}{h_b} + \frac{c}{h_c}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$, hay $\triangle ABC$ đều. $\square$

*HỒ QUANG VINH*

## Bài T9/500

**Đề bài.** Tìm tất cả các số nguyên dương $n$ thỏa mãn: $3n = 2S^3(n) + 7S^2(n) + 16$, trong đó $S(n)$ là tổng các chữ số của $n$.

**Lời giải.** *(Dựa trên ý của bạn Nguyễn Danh Lân, 12A2, THPT chuyên Lê Quý Đôn, Đà Nẵng.)*

Trước hết dễ thấy $n \equiv S(n) \pmod 9$ $(1)$; và $n \ge 10^{k-1}$ $(2)$; $S(n) \le 9k$ $(3)$ ở đó $k$ là số các chữ số của $n$, $n = \overline{a_1 \dots a_k}$.

Ta có $3n = 2S^3(n) + 7S^2(n) + 16$ $(4)$
$$\Rightarrow 3S(n) \equiv 2S^3(n) + 7S^2(n) + 16 \pmod 9 \Rightarrow 2S^3(n) - 2S^2(n) - 3S(n) - 2 \equiv 0 \pmod 9$$
$$\Rightarrow [S(n) - 2][2S^2(n) + 2S(n) + 1] \equiv 0 \pmod 9.$$

Ta có $2S^2(n) + 2S(n) + 1 \not\equiv 0 \pmod 3$ (bằng cách thử $S(n) \equiv 0, 1, 2 \pmod 3$). Do đó $S(n) \equiv 2 \pmod 9$.

Từ $(2)$ và $(3)$ ta có
$$3 \cdot 10^{k-1} \le 2(9k)^3 + 7(9k)^2 + 16 \le 2 \cdot 9^3 k^3 + 7 \cdot 9^2 k^3 + 16k^3 = 2041k^3 \Rightarrow \frac{10^{k-1}}{k^3} \le \frac{2041}{3}. \quad (5)$$

Đặt $\varphi_k = \dfrac{10^{k-1}}{k^3}$ ($k \ge 1$). Dễ thấy $\varphi_k$ là dãy tăng. Thật vậy:
$$\frac{\varphi_{k+1}}{\varphi_k} = \frac{10k^3}{(k + 1)^3} = \frac{k^3 + 3k^3 + 3k^3 + 3k^3}{(k + 1)^3} > \frac{k^3 + 3k^2 + 3k + 1}{(k + 1)^3} = 1.$$
Mà $\varphi_7 = \dfrac{10^6}{7^3} > \dfrac{2041}{3}$, nên $\varphi_k > \dfrac{2041}{3}$ với $k \ge 7$.

Từ $(5)$ suy ra $k \le 6 \Rightarrow S(n) \le 9k \le 54$, mà $S(n) \equiv 2 \pmod 9$ nên $S(n) \in \{2, 11, 20, 29, 38, 47\}$.

- Với $S(n) = 2 \Rightarrow 3n = 2 \cdot 2^3 + 7 \cdot 2^2 + 16 = 60 \Rightarrow n = 20$ và $S(20) = 2$. Vậy $n = 20$ thỏa mãn đề bài.
- Với $S(n) = 11 \Rightarrow 3n = 2 \cdot 11^3 + 7 \cdot 11^2 + 16 \Rightarrow n = 1175$, $S(n) = 14$, loại.
- Tương tự với $S(n) \in \{20, 29, 38, 47\}$ ta đều không có $n$ thỏa mãn.

Vậy $n = 20$ là giá trị duy nhất cần tìm. $\square$

*ĐẶNG HÙNG THẮNG*

## Bài T10/500

**Đề bài.** Cho $0 < \lambda < 1$ và $2019$ số thực dương $x_1, x_2, \dots, x_{2019}$ sao cho $\sum_{i=1}^{2019} x_i = 2019$. Chứng minh rằng:
$$673 \le \sum_{i=1}^{2019} f\left(\frac{2019 - \lambda x_i}{2019 - \lambda}\right) \le \sum_{i=1}^{2019} f(x_i), \quad \text{với } f(x) = \frac{1}{x^2 + x + 1}.$$

**Lời giải.** Không mất tính tổng quát, ta giả sử $x_1 \ge x_2 \ge \dots \ge x_{2019}$. Khi đó:
$$\frac{2019 - \lambda x_{2019}}{2019 - \lambda} \ge \frac{2019 - \lambda x_{2018}}{2019 - \lambda} \ge \dots \ge \frac{2019 - \lambda x_1}{2019 - \lambda}.$$
Dễ thấy $\sum_{i=1}^{2019} \dfrac{2019 - \lambda x_i}{2019 - \lambda} = 2019 = \sum_{i=1}^{2019} x_i$. Hơn nữa, ta chứng minh được $y = f(x) = \dfrac{1}{x^2 + x + 1}$ là hàm lồi trên $(0; +\infty)$. Vậy nên:

- Áp dụng BĐT Jensen, ta được:
$$\sum_{i=1}^{2019} f\left(\frac{2019 - \lambda x_i}{2019 - \lambda}\right) \ge 2019 f\left(\frac{\sum_{i=1}^{2019} \frac{2019 - \lambda x_i}{2019 - \lambda}}{2019}\right) = 2019 f(1) = 673.$$
Đẳng thức xảy ra khi $x_1 = x_2 = \dots = x_{2019} = 1$.

- Vì $y = f(x) = \dfrac{1}{x^2 + x + 1}$ là hàm lồi nên $f(x) - f(y) \ge (x - y)f'(y),\; \forall x, y > 0$ (chứng minh trực tiếp bằng định lý Lagrange trên các khoảng giữa $x$ và $y$).

Ta đặt $y_i = \dfrac{2019 - \lambda x_{2020 - i}}{2019 - \lambda},\; \forall i = 1, 2, \dots, 2019$. Áp dụng tính chất trên kết hợp với phép nhóm Abel, ta có:
$$\sum_{i=1}^{2019} f(x_i) - \sum_{i=1}^{2019} f\left(\frac{2019 - \lambda x_i}{2019 - \lambda}\right) = \sum_{i=1}^{2019} [f(x_i) - f(y_i)] \ge \sum_{i=1}^{2019} (x_i - y_i)f'(y_i)$$
$$= (x_1 - y_1)[f'(y_1) - f'(y_2)] + \dots + \left(\sum_{i=1}^{2018}(x_i - y_i)\right)[f'(y_{2018}) - f'(y_{2019})] + \left(\sum_{i=1}^{2019}(x_i - y_i)\right)f'(y_{2019}).$$

Hiển nhiên $f'(y_i) - f'(y_{i+1}) \ge 0$ và $\sum_{i=1}^{2019}(x_i - y_i) = 0$. Như vậy, bài toán sẽ được chứng minh nếu ta chứng minh được:
$$\sum_{i=1}^k x_i \ge \sum_{i=1}^k y_i,\; \forall k = 1, 2, \dots, 2018 \Leftrightarrow (2019 - \lambda)\sum_{i=1}^k x_i + \lambda\sum_{i=1}^k x_{2020 - i} \ge 2019k \quad (*).$$

Ta có:
$$(2019 - \lambda)\sum_{i=1}^k x_i + \lambda\sum_{i=1}^k x_{2020 - i} = \lambda\left[(2019 - k)x_1 + \sum_{i=1}^k x_{2020 - i}\right] + (2019 - \lambda)\sum_{i=2}^k x_i + (2019 - \lambda - 2019\lambda + k\lambda)x_1$$
$$\ge \lambda\sum_{i=1}^{2019} x_i + (2019 - \lambda)\sum_{i=2}^k x_i + (2019 - \lambda - 2019\lambda + k\lambda)x_1. \quad (1)$$

Mặt khác, vì
$$2018\sum_{i=2}^k x_i - (k - 1)\sum_{i=2}^{2019} x_i = (2019 - k)\sum_{i=2}^k x_i - (k - 1)\sum_{i=k+1}^{2019} x_i \ge (k - 1)(2019 - k)(x_k - x_{k+1}) \ge 0$$
nên $\sum_{i=2}^k x_i \ge \dfrac{k - 1}{2018}\sum_{i=2}^{2019} x_i,\; \forall k = 1, 2, \dots, 2018$.

Thay vào $(1)$ ta được:
$$(2019 - \lambda)\sum_{i=1}^k x_i + \lambda\sum_{i=1}^k x_{2020 - i} \ge \lambda\sum_{i=1}^{2019} x_i + \frac{(2019 - \lambda)(k - 1)}{2018}\sum_{i=1}^{2019} x_i + \frac{2019(2019 - k)(1 - \lambda)}{2018}x_1$$
$$\ge \left[\lambda + \frac{(2019 - \lambda)(k - 1)}{2018} + \frac{(2019 - k)(1 - \lambda)}{2018}\right]\sum_{i=1}^{2019} x_i = 2019k.$$

Vậy BĐT $(*)$ được chứng minh. Đẳng thức xảy ra khi $x_1 = x_2 = \dots = x_{2019} = 1$. Bài toán được giải quyết. $\square$

*Nhận xét.* Hàm $y = f(x)$ có thể thay bằng một hàm lồi tùy ý trên miền số thực dương; đây là một kiểu làm chặt cho BĐT Jensen. Chẳng hạn, chọn $\lambda = \dfrac{1}{2}$ với $3$ biến $x, y, z > 0,\; x + y + z = 3$ ta có:
$$\frac{1}{x^2 + x + 1} + \frac{1}{y^2 + y + 1} + \frac{1}{z^2 + z + 1} \ge 25\left(\frac{1}{x^2 - 17x + 91} + \frac{1}{y^2 - 17y + 91} + \frac{1}{z^2 - 17z + 91}\right).$$
Chỉ có một bạn giải được bài này, đó là bạn *Nguyễn Ngọc Nhân*, 10A2, THPT số 2 Phù Cát, Bình Định.

*TRẦN HỮU NAM*

## Bài T11/500

**Đề bài.** Cho các dãy số $(x_n), (y_n)$ được xác định bởi
$$\begin{cases} x_{n+1} = \sqrt{1 - y_n^2} \\ y_{n+1} = \dfrac{1}{\sqrt{21}}\sqrt{9 - 5x_n^2},\; n \in \mathbb{N}^* \\ x_1 \in \left[\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right],\; y_1 \in \left[\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right] \end{cases}.$$
Chứng minh rằng các dãy số $(x_n), (y_n)$ hội tụ và tìm $\lim x_n,\; \lim y_n$.

**Lời giải.** *(Theo đa số các bạn.)* Vì $y_1 \in \left[\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right]$ và $x_2 = \sqrt{1 - y_1^2}$ nên $x_2 \in \left[\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right]$.

Ta xét hai dãy $(x_{2k+1})$ và $(x_{2k})$ với $x_1, x_2 \in \left[\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right]$ và
$$x_{2k+1} = \sqrt{1 - y_{2k}^2} = \sqrt{1 - \frac{9 - 5x_{2k-1}^2}{21}} = \sqrt{\frac{12 + 5x_{2k-1}^2}{21}},\; k \in \mathbb{N}^*.$$

Ta chứng minh $x_{2k+1} \le \dfrac{\sqrt{3}}{2},\; \forall k \in \mathbb{N}^*$. Thật vậy, giả sử khẳng định đúng tới $x_{2k-1}$ tức là $x_{2k-1} \le \dfrac{\sqrt{3}}{2}$. Khi đó:
$$x_{2k+1} = \sqrt{\frac{12 + 5x_{2k-1}^2}{21}} \le \sqrt{\frac{12 + 5 \cdot \frac{3}{4}}{21}} = \frac{\sqrt{3}}{2}.$$

Tiếp theo, ta chứng minh $(x_{2k+1})$ là dãy tăng. Thật vậy, ta có:
$$x_{2k-1} \le x_{2k+1} \Leftrightarrow x_{2k-1} \le \sqrt{\frac{12 + 5x_{2k-1}^2}{21}} \Leftrightarrow x_{2k-1} \le \frac{\sqrt{3}}{2}.$$

Dãy $x_{2k+1}$ tăng và bị chặn trên nên có giới hạn hữu hạn $L$ với $0 < L \le \dfrac{\sqrt{3}}{2}$. Chuyển qua giới hạn hệ thức $x_{2k+1} = \sqrt{\dfrac{12 + 5x_{2k-1}^2}{21}}$ ta được $L = \sqrt{\dfrac{12 + 5L^2}{21}} \Leftrightarrow L = \dfrac{\sqrt{3}}{2}$.

Tương tự, dãy $(x_{2k})$ với $x_2 \in \left[\dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right]$ và $x_{2k+2} = \sqrt{\dfrac{12 + 5x_{2k}^2}{21}}$ cũng hội tụ về $\dfrac{\sqrt{3}}{2}$. Do đó $\lim_{n\to+\infty} x_n = \dfrac{\sqrt{3}}{2}$.

Mặt khác, theo giả thiết thì $y_{n+1} = \dfrac{1}{\sqrt{21}}\sqrt{9 - 5x_n^2}$. Chuyển qua giới hạn ta thu được $\lim_{n\to+\infty} y_n = \dfrac{1}{2}$. $\square$

*Nhận xét.* Ta cũng có thể mô tả trực tiếp dưới dạng tường minh: từ giả thiết suy ra $x_{n+2}^2 = \dfrac{4}{7} + \dfrac{5}{21}x_n^2$ nên $x_n^2 = \left(\dfrac{5}{21}\right)^{\frac{n}{2}} u_n + \dfrac{3}{4}$ với dãy $(u_n)$ tuần hoàn chu kỳ $2$, suy ra ngay $\lim_{n\to+\infty} x_n = \dfrac{\sqrt{3}}{2}$.

*NGUYỄN VĂN MẬU*

## Bài T12/500

**Đề bài.** Cho hình chóp $S.ABC$ có $\widehat{ASB} = 60^\circ,\; \widehat{BSC} = 90^\circ,\; \widehat{CSA} = 120^\circ$; $SA = 2,\; SB = 9,\; SC = 4$. Gọi $X$ là tập các giá trị của $d$ sao cho tồn tại điểm $M$ trong không gian mà khoảng cách từ $M$ tới các mặt phẳng $(SBC), (SCA), (SAB), (ABC)$ có giá trị lần lượt là $\sqrt{3}d,\; \dfrac{d}{2},\; d,\; d$. Tìm số phần tử của $X$ và giá trị lớn nhất mà $d$ có thể nhận được.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-19-t12-500.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/500">
  <figcaption>Hình chóp $S.A'BC'$ minh họa Bài T12/500</figcaption>
</figure>

**Lời giải.** Trên các tia $SA, SC$ theo thứ tự lấy các điểm $A', C'$ sao cho $SA' = SC' = SB = 9$. Gọi $H$ là hình chiếu của $S$ trên mặt phẳng $(A'BC')$. Vì $SA' = SC' = SB$ nên $HA' = HB = HC'$ $(1)$.

Dễ thấy $BC' = 9\sqrt{2};\; C'A' = 9\sqrt{3};\; A'B = 9$. Do đó, theo định lí Pythagoras, tam giác $A'BC'$ vuông tại $B$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $H$ là trung điểm của $A'C'$. Dễ thấy $S_{A'BC'} = \dfrac{81}{2}\sqrt{2};\; SH = \dfrac{9}{2}$. Do đó $V_{SA'BC'} = \dfrac{243}{4}\sqrt{2}$.

Vậy $V_{SABC} = \dfrac{SA}{SA'} \cdot \dfrac{SC}{SC'} V_{SA'BC'} = 6\sqrt{2}$.

Dễ thấy $S_{SBC} = 18;\; S_{SCA} = 2\sqrt{3};\; S_{SAB} = \dfrac{9}{2}\sqrt{3}$. Dễ thấy $BC = \sqrt{97};\; CA = 2\sqrt{7};\; AB = \sqrt{67}$.

Xét $\triangle ABC$ có:
$$\cos A = \frac{-1}{2\sqrt{469}} \Rightarrow \sin^2 A = \frac{1875}{1876} \Rightarrow \sin A = \frac{\sqrt{1875}}{\sqrt{1876}} = \frac{25\sqrt{3}}{2\sqrt{469}}$$
$$\Rightarrow S_{ABC} = \frac{1}{2}bc\sin A = \frac{1}{2} \cdot 2\sqrt{469} \cdot \frac{25\sqrt{3}}{2\sqrt{469}} = \frac{25\sqrt{3}}{2}.$$

Với mỗi điểm $M$ trong không gian ta định nghĩa số $\varepsilon_{(M, A)}$ như sau:
- $\varepsilon_{(M, A)} = 1$ nếu $M$ và $A$ cùng nằm về một phía của mặt phẳng $(SBC)$;
- $\varepsilon_{(M, A)} = -1$ nếu $M$ và $A$ nằm về hai phía của mặt phẳng $(SBC)$.

Định nghĩa tương tự, ta có $\varepsilon_{(M, B)},\; \varepsilon_{(M, C)},\; \varepsilon_{(M, S)}$. Vậy các điều kiện sau tương đương:
1. $d$ thỏa mãn điều kiện của đề bài.
2. Tồn tại điểm $M$ trong không gian sao cho khoảng cách từ $M$ tới các mặt phẳng $(SBC), (SCA), (SAB), (ABC)$ theo thứ tự bằng $\sqrt{3}d,\; \dfrac{1}{2}d,\; d,\; d$.
3. Tồn tại điểm $M$ trong không gian sao cho
$$\varepsilon_{(M, A)}\frac{1}{3}\sqrt{3}d \cdot S_{\triangle SBC} + \varepsilon_{(M, B)}\frac{1}{3}\cdot\frac{d}{2}S_{\triangle SCA} + \varepsilon_{(M, C)}\frac{1}{3}d \cdot S_{\triangle SAB} + \varepsilon_{(M, S)}\frac{1}{3}d \cdot S_{\triangle ABC} = V_{SABC}.$$
4. Tồn tại điểm $M$ trong không gian sao cho
$$\left(\varepsilon_{(M, A)}\sqrt{3} \cdot 18 + \varepsilon_{(M, B)}\frac{1}{2} \cdot 2\sqrt{3} + \varepsilon_{(M, C)}\frac{9}{2}\sqrt{3} + \varepsilon_{(M, S)}\frac{25}{2}\sqrt{3}\right)d = 3 \cdot 6\sqrt{2}.$$
5. Tồn tại điểm $M$ trong không gian sao cho $\left(\varepsilon_{(M, A)}36 + \varepsilon_{(M, B)}2 + \varepsilon_{(M, C)}9 + \varepsilon_{(M, S)}25\right)d = 12\sqrt{6}$.
6. $d = \dfrac{12\sqrt{6}}{\varepsilon_{(M, A)}36 + \varepsilon_{(M, B)}2 + \varepsilon_{(M, C)}9 + \varepsilon_{(M, S)}25}$.
7. $d \in \left\{\dfrac{12\sqrt{6}}{4};\; \dfrac{12\sqrt{6}}{18};\; \dfrac{12\sqrt{6}}{22};\; \dfrac{12\sqrt{6}}{50};\; \dfrac{12\sqrt{6}}{54};\; \dfrac{12\sqrt{6}}{68};\; \dfrac{12\sqrt{6}}{72}\right\}$.
8. $d \in \left\{3\sqrt{6};\; \dfrac{2\sqrt{6}}{3};\; \dfrac{6\sqrt{6}}{11};\; \dfrac{6\sqrt{6}}{25};\; \dfrac{2\sqrt{6}}{9};\; \dfrac{3\sqrt{6}}{17};\; \dfrac{\sqrt{6}}{6}\right\}$.

Vậy có $7$ giá trị của $d$ thỏa mãn điều kiện của đề bài và $\max d = 3\sqrt{6}$. $\square$

*NGUYỄN MINH HÀ*

## Bài L1/500

**Đề bài.** Trên một sợi dây $OB$ căng ngang, hai đầu cố định đang có sóng dừng với tần số $f$ xác định. Gọi $M, N$ và $P$ là ba điểm trên dây có vị trí cân bằng cách $B$ lần lượt là $4\text{ cm}$, $6\text{ cm}$ và $38\text{ cm}$. Hình vẽ mô tả hình dạng sợi dây tại thời điểm $t_1$ (đường $1$) và $t_2 = t_1 + \dfrac{11}{12\pi}$ (đường $2$). Tại thời điểm $t_1$, li độ của phần tử dây ở $N$ bằng biên độ của phần tử dây ở $M$ và tốc độ của phần tử dây ở $M$ là $60\text{ cm/s}$. Tại thời điểm $t_2$, vận tốc của phần tử dây ở $P$ là bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-20-l1-500.svg' | relative_url }}" alt="Đồ thị sóng dừng và vòng tròn lượng giác Bài L1/500">
  <figcaption>Hình dạng sóng dừng và giản đồ vòng tròn Bài L1/500</figcaption>
</figure>

**Lời giải.** Từ đồ thị: $\begin{cases} \lambda = 24\text{ cm} \\ u_M \text{ đang tăng} \Rightarrow v_M > 0 \end{cases}$.

Biên độ của các điểm $M, N$ và $P$:
$$A_N = A\left|\sin\frac{2\pi BN}{\lambda}\right| = A\left|\sin\frac{2\pi \cdot 6}{24}\right| = A, \quad A_M = A\left|\sin\frac{2\pi BM}{\lambda}\right| = A\frac{\sqrt{3}}{2}, \quad A_P = A\left|\sin\frac{2\pi BP}{\lambda}\right| = \frac{A}{2}.$$

Hai điểm $M, N$ cùng bó sóng nên cùng pha. Điểm $P$ thuộc bó sóng thứ $4$, kể từ bó sóng chứa $M$, suy ra $P$ ngược pha với $M$. Ta có:
$$\begin{cases} \dfrac{u_M}{u_N} = \dfrac{A_M}{A_N} = \dfrac{\sqrt{3}}{2} \Rightarrow u_M = \dfrac{\sqrt{3}}{2}u_N \\[8pt] \dfrac{v_P}{v_M} = -\dfrac{v_{P(\max)}}{v_{M(\max)}} = -\dfrac{A_P}{A_M} = -\dfrac{1}{\sqrt{3}} \Rightarrow v_P = -\dfrac{v_M}{\sqrt{3}} \end{cases}.$$

Tại thời điểm $t_1$: $u_M = \dfrac{\sqrt{3}}{2}u_N = A_M\dfrac{\sqrt{3}}{2} \Rightarrow v_M = \dfrac{v_{M(\max)}}{2} = 60 \Rightarrow v_{M(\max)} = 120\text{ cm/s}$.

Tại thời điểm $t_2$: $v_{M(t_2)} = v_{M(\max)} \cdot \dfrac{\sqrt{3}}{2} = 60\sqrt{3}\text{ cm/s} \Rightarrow v_{P(t_2)} = -\dfrac{v_M}{\sqrt{3}} = -\dfrac{60\sqrt{3}}{\sqrt{3}} = -60\text{ cm/s}$. $\square$

*ĐINH THỊ THÁI QUỲNH*

## Bài L2/500

**Đề bài.** Cho mạch điện như hình a. Điện áp xoay chiều ổn định giữa hai đầu $A$ và $B$ là $u = 100\sqrt{6}\cos(\omega t + \varphi)$. Khi $K$ mở và $K$ đóng, đồ thị cường độ dòng điện qua mạch theo thời gian tương ứng là $i_m$ và $i_d$ được biểu diễn như hình b. Điện trở các dây nối không đáng kể. Điện áp hiệu dụng giữa hai đầu điện trở $R$ khi $K$ mở bằng bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/figures/hinh-21-l2-500.svg' | relative_url }}" alt="Sơ đồ mạch RLC và đồ thị cường độ dòng điện Bài L2/500">
  <figcaption>Sơ đồ mạch điện (hình a) và đồ thị $i_m, i_d$ (hình b) — Bài L2/500</figcaption>
</figure>

**Lời giải.** $U_0 = 150\sqrt{3}\text{ (V)}$ *(theo nguồn in; với $U_0 = 100\sqrt{6}\text{ V}$)*, $I_{0d} = 3\text{ (A)}$ suy ra
$$Z_d = \frac{100\sqrt{6}}{2} = \sqrt{R^2 + (Z_L - Z_C)^2}. \quad (1)$$
$I_{0m} = \sqrt{3}\text{ (A)}$ suy ra $Z_m = 100\sqrt{2} = \sqrt{R^2 + Z_C^2}$ $(2)$.

Từ đồ thị ta thấy $i_m$ và $i_d$ vuông pha nhau nên:
$$-\frac{Z_C}{R} \cdot \frac{Z_L - Z_C}{R} = -1. \quad (3)$$
Từ $(1), (2)$ và $(3)$ ta tìm được $R = 50\sqrt{2}\;(\Omega)$.

Do đó: $U_{Rm} = \dfrac{I_{0m}}{\sqrt{2}} \cdot R = 50\sqrt{3}\text{ (V)}$. $\square$

*NGUYỄN XUÂN QUANG*
