---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 471 & T11/470)"
slug: 10-giai-bai-ky-truoc-471
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 475
month: "01"
year: 2017
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/475/10-giai-bai-ky-truoc-471/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/471
Cho các số nguyên $a, b, c$ thỏa mãn $a \cdot b \cdot c = 2015^{2016}$. Tìm số dư của phép chia tổng $19a^2 + 5b^2 + 1890c^2$ cho $24$.

**Lời giải.** Số $2015^{2016}$ là số lẻ mà $a, b, c$ là ước của $2015^{2016}$ nên $a, b, c$ đều lẻ. Đặt $a = 2k + 1$ thì $a^2 - 1 = (a - 1)(a + 1) = 4k(k + 1) \;\vdots\; 8$. Tương tự $b^2 - 1 \;\vdots\; 8$ và $c^2 - 1 \;\vdots\; 8$ (1).

Vì tổng chữ số của $2015$ là $8 \not\vdots 3$ nên $2015^{2016} \not\vdots 3$, suy ra $a, b, c \not\vdots 3$. Với $a = 3k + 1$ hoặc $a = 3k + 2$ đều có $a^2 - 1 = (a - 1)(a + 1) \;\vdots\; 3$. Tương tự $b^2 - 1 \;\vdots\; 3$ và $c^2 - 1 \;\vdots\; 3$ (2).

Từ (1) và (2), do $(3, 8) = 1$ suy ra $a^2 - 1$, $b^2 - 1$, $c^2 - 1$ đều chia hết cho $24$ (3).

Khi đó $19a^2 + 5b^2 + 1890c^2 = 19(a^2 - 1) + 5(b^2 - 1) + 1890(c^2 - 1) + 1914$, nên số dư khi chia cho $24$ bằng số dư của $1914$ chia cho $24$, tức bằng $18$. $\square$

*Nhận xét (Việt Hải):* Mấu chốt là kết quả (3). Nhiều bạn ở Phú Thọ, Hà Nội, Nghệ An đã giải tốt bài toán này.

## Bài T2/471
Chứng minh rằng nếu $a^2 + ab + b^2$ chia hết cho $10$ thì $a^3 - b^3$ chia hết cho $1000$ ($a, b \in \mathbb{Z}$).

**Lời giải.** Vì $a^2 + ab + b^2 \;\vdots\; 10$ nên $(a - b)(a^2 + ab + b^2) = a^3 - b^3 \;\vdots\; 10$, suy ra $a^3$ và $b^3$ có chữ số tận cùng giống nhau (1).

Xét chữ số tận cùng từ $0$ đến $9$ và lập phương tương ứng, ta thấy hai số nguyên có chữ số tận cùng khác nhau thì lập phương của chúng cũng có chữ số tận cùng khác nhau. Do đó từ (1) suy ra $a$ và $b$ có cùng chữ số tận cùng, kéo theo $a^2, ab, b^2$ có cùng chữ số tận cùng. Mà $a^2 + ab + b^2$ tận cùng là $0$ nên $a^2, ab, b^2$ đều tận cùng là $0$, suy ra $a$ và $b$ cùng tận cùng là $0$. Vậy $a^3$ và $b^3$ đều chia hết cho $1000$, nên $a^3 - b^3 \;\vdots\; 1000$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Cách khác của nhiều bạn: do $a^2 + ab + b^2 \;\vdots\; 2$ nên $a, b$ cùng chẵn; lại viết $4(a^2 + ab + b^2) = (2a + b)^2 + 3b^2 \;\vdots\; 5$ mà số chính phương chia $5$ chỉ dư $0, 1, 4$ nên suy ra $5 \mid b$ và $5 \mid a$, do đó $10 \mid a, b$. Tuyên dương các bạn có lời giải tốt từ Phú Thọ, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Ngãi.

## Bài T3/471
Giải phương trình:
$$\sqrt{2x - 2} + \sqrt[3]{x - 2} = \frac{9 - x}{\sqrt[3]{8x - 16}}.$$

**Lời giải.** Điều kiện: $\begin{cases} 2x - 2 \ge 0 \\ 8x - 16 \neq 0 \end{cases} \iff \begin{cases} x \ge 1 \\ x \neq 2. \end{cases}$

**Cách 1.** Đặt $a = \sqrt{2x - 2} \ge 0$, $b = \sqrt[3]{x - 2} \neq 0$. Ta có $a^2 = 2x - 2 = 2(x - 2) + 2 = 2b^3 + 2$ (1). Phương trình trở thành:
$$\sqrt{2x - 2} + \sqrt[3]{x - 2} = \frac{16 - (2x - 2)}{4\sqrt[3]{x - 2}} \iff a + b = \frac{16 - a^2}{4b} \iff (a + 2b)^2 = 16 \iff \left[\begin{array}{l} a = 4 - 2b \\ a = -4 - 2b. \end{array}\right.$$
- Nếu $a = -4 - 2b$: do $a \ge 0$ nên $b \le -2$, nhưng từ (1) có $2b^3 = a^2 - 2 \ge -2 \Rightarrow b \ge -1$ (mâu thuẫn).
- Vậy $a = 4 - 2b$. Thay vào (1): $(4 - 2b)^2 = 2b^3 + 2 \iff (b - 1)(b^2 - b + 7) = 0$. Do $b^2 - b + 7 = \left(b - \dfrac{1}{2}\right)^2 + \dfrac{27}{4} > 0$ nên $b = 1 \Rightarrow a = 2 \Rightarrow x = 3$ (thỏa mãn ĐK).

**Cách 2.**
- Với $x = 3$: $\text{VT} = 2 + 1 = 3$, $\text{VP} = \dfrac{6}{2} = 3$, nên $x = 3$ là nghiệm.
- Với $x > 3$: $\text{VT} > 2 + 1 = 3$ và $\text{VP} < \dfrac{6}{2} = 3 \Rightarrow \text{VT} > \text{VP}$.
- Với $2 < x < 3$: $\text{VT} < 2 + 1 = 3$ và $\text{VP} > 3 \Rightarrow \text{VT} < \text{VP}$.
- Với $1 \le x < 2$: $\sqrt{2x - 2} \ge 0$, $\sqrt[3]{x - 2} \ge -1 \Rightarrow \text{VT} > -1$; trong khi $9 - x > 7$ và $-2 \le \sqrt[3]{8x - 16} < 0 \Rightarrow \text{VP} < -\dfrac{7}{2} < -1 \Rightarrow \text{VT} > \text{VP}$.

Vậy phương trình có nghiệm duy nhất $x = 3$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Lưu ý không quên điều kiện $x \neq 2$ và cần tách riêng hai khoảng $1 \le x < 2$ và $2 < x < 3$ khi dùng Cách 2. Tuyên dương các bạn giải tốt ở Nghệ An, Phú Thọ, TP. Hồ Chí Minh, Quảng Trị, Phú Yên.

## Bài T4/471
Cho $\triangle ABC$. Bên ngoài tam giác vẽ các tam giác đều $ABD$ và $ACE$. Gọi $O$ là tâm của tam giác đều $ACE$. Trên tia đối của tia $OE$ lấy điểm $F$ sao cho $OF = OE$. Chứng minh rằng $DF = BO$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-09-t4-471.svg' | relative_url }}" alt="Hình vẽ giải bài T4/471">
  <figcaption>Hình vẽ lời giải bài T4/471</figcaption>
</figure>

**Lời giải.** *(Theo đa số các bạn)* Vì $OE = OF = OA$ và $\widehat{AOF} = 60^\circ$ nên tam giác $AOF$ đều $\Rightarrow AO = AF$.

Mặt khác, do $\widehat{DAB} = \widehat{FAO} = 60^\circ$ nên:
$$\widehat{DAF} = \widehat{DAB} + \widehat{BAF} = \widehat{BAF} + \widehat{FAO} = \widehat{BAO}.$$
Suy ra $\triangle DAF = \triangle BAO$ (c.g.c), do đó $DF = BO$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Đông đảo bạn đọc ở Hà Tĩnh, Nghệ An, Vĩnh Phúc, Phú Thọ, Bình Thuận, Quảng Ngãi, Hải Dương trình bày lời giải chính xác.

## Bài T5/471
Cho tam thức $f(x) = 20x^2 - 11x + 2016$. Chứng minh rằng tồn tại số nguyên $\alpha$ sao cho $f(\alpha) \;\vdots\; 2^{20^{11^{1960}}}$.

**Lời giải.**
**Cách 1.** Chứng minh bằng quy nạp mệnh đề tổng quát: *Với mọi số nguyên dương $n$, tồn tại số nguyên $\alpha_n$ sao cho $f(\alpha_n) \;\vdots\; 2^n$ $(*)$.*
- Với $n = 1$, chọn $\alpha_1 = 2$ thì $f(2) \;\vdots\; 2^1$.
- Giả sử đúng với $n = k$: tồn tại $\alpha_k \in \mathbb{Z}$ sao cho $\beta = f(\alpha_k) \;\vdots\; 2^k$. Chọn $\alpha_{k+1} = \alpha_k + \beta$, ta có:
  $$f(\alpha_{k+1}) = f(\alpha_k + \beta) = \beta + 40\alpha_k\beta + 20\beta^2 - 11\beta = 10\beta(2\beta + 4\alpha_k - 1) \;\vdots\; 2^{k+1}.$$
Vậy $(*)$ đúng với mọi $n \ge 1$, suy ra đpcm.

**Cách 2.** *(Nguyễn Đăng Nhật Minh, 8C2, THCS Archimedes, Hà Nội)* Chứng minh kết quả mạnh hơn: *Với mọi số nguyên dương chẵn $n$, tồn tại $\alpha \in \mathbb{Z}$ sao cho $f(\alpha) \;\vdots\; n$ $(**)$.*

Xét $n$ số $f(1), f(2), \dots, f(n)$. Giả sử có hai số $f(a), f(b)$ ($a > b$, $a, b \in \{1, \dots, n\}$) cùng số dư khi chia cho $n$. Khi đó:
$$f(a) - f(b) = (a - b)[20(a + b) - 11] \;\vdots\; n.$$
Vì $n$ chẵn mà $20(a + b) - 11$ lẻ nên $a - b \;\vdots\; n$? *(Chính xác hơn với $n = 2^m$, do $20(a + b) - 11$ lẻ nên nguyên tố cùng nhau với $2^m$, suy ra $a - b \;\vdots\; 2^m \Rightarrow a - b \ge n$, mâu thuẫn vì $1 \le a - b \le n - 1$.)* Do đó $f(1), \dots, f(n)$ tạo thành hệ thặng dư đầy đủ theo modulo $n$, nên tồn tại $\alpha$ sao cho $f(\alpha) \;\vdots\; n$. Áp dụng cho $n = 2^{20^{11^{1960}}}$ được đpcm. $\square$

*Nhận xét (Trần Hữu Nam):* Ngoài bạn Nhật Minh, bạn Nguyễn Đình Tuấn (THCS Lý Nhật Quang, Nghệ An) cũng chứng minh $(*)$ bằng quy nạp.

## Bài T6/471
Giải phương trình:
$$\frac{\log_2 x}{x^4 - 10x^2 + 26} = \frac{5 - x^2}{\log_2^2 x + 1}.$$

**Lời giải.** ĐK: $x > 0$. Phương trình tương đương với:
$$\log_2 x(\log_2^2 x + 1) = (5 - x^2)\big((5 - x^2)^2 + 1\big) \iff \log_2^3 x + \log_2 x = (5 - x^2)^3 + (5 - x^2). \qquad (1)$$
Xét $f(t) = t^3 + t$ trên $\mathbb{R}$, có $f'(t) = 3t^2 + 1 > 0$ nên $f$ đồng biến trên $\mathbb{R}$. Từ (1) suy ra:
$$\log_2 x = 5 - x^2 \iff x^2 + \log_2 x - 5 = 0. \qquad (2)$$
Xét $g(x) = x^2 + \log_2 x - 5$ trên $(0; +\infty)$, có $g'(x) = 2x + \dfrac{1}{x\ln 2} > 0$, nên $g$ đồng biến. Do $g(2) = 0$ nên $x = 2$ là nghiệm duy nhất (thỏa mãn ĐK). $\square$

*Nhận xét (Nguyễn Anh Dũng):* Có thể phân tích $(a - b)(a^2 + ab + b^2 + 1) = 0$ với $a = \log_2 x,\; b = 5 - x^2$. Tuyên dương nhiều bạn giải tốt ở Hưng Yên, Hà Nam, Long An, Quảng Nam, Nam Định, Vĩnh Phúc, Hà Tĩnh, Quảng Ngãi, Tiền Giang, Sóc Trăng, Lâm Đồng.

## Bài T7/471
Cho các số thực dương $x, y$ thỏa mãn $(\sqrt{x} + 1)(2\sqrt{y} + 4) + y \ge 13$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{x^4}{y} + \dfrac{y^3}{x} + y$.

**Lời giải.** Áp dụng BĐT Cauchy:
$$13 \le (\sqrt{x} + 1)(2\sqrt{y} + 4) + y = 2\sqrt{xy} + 2\sqrt{y} + 4\sqrt{x} + 4 + y \le (x + y) + (y + 1) + 2(x + 1) + 4 + y$$
$$\Rightarrow 6 \le 3(x + y) \Rightarrow x + y \ge 2.$$
Lại có:
$$P = \left(\frac{x^4}{y} + y\right) + \left(\frac{y^3}{x} + x + 1\right) - x - 1 \ge 2\sqrt{\frac{x^4}{y} \cdot y} + 3\sqrt[3]{\frac{y^3}{x} \cdot x \cdot 1} - x - 1$$
$$= 2x^2 + 3y - x - 1 = 2(x^2 + 1) + 3y - x - 3 \ge 4x + 3y - x - 3 = 3(x + y) - 3 \ge 3 \cdot 2 - 3 = 3.$$
Vậy $\min P = 3$, đạt được khi $x = y = 1$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Bài toán cơ bản; nhiều học sinh lớp 9, lớp 10 từ Bắc Ninh, Hưng Yên, Nam Định, Nghệ An, Thanh Hóa, Hà Tĩnh, Quảng Nam, TP. HCM, Phú Yên, Vĩnh Long giải đúng.

## Bài T8/471
Cho tam giác nhọn $ABC$. Chứng minh rằng:
$$\sqrt[3]{\cot A + \cot B} \ge \frac{16}{3}\cot A \cot B \cot C.$$

**Lời giải.** Dùng đẳng thức $\cot A \cot B + \cot B \cot C + \cot C \cot A = 1$. Đặt $x = \cot A > 0$, $y = \cot B > 0$ thì $\cot C = \dfrac{1 - xy}{x + y} > 0 \Rightarrow 1 - xy > 0$.

Bất đẳng thức cần chứng minh tương đương với:
$$\sqrt[3]{x + y} \ge \frac{16}{3}xy \cdot \frac{1 - xy}{x + y} \iff 3^3(x + y)^4 \ge 16^3 x^3 y^3 (1 - xy)^3. \qquad (*)$$
Áp dụng BĐT Cauchy cho $2$ số rồi cho $4$ số dương:
$$3^3(x + y)^4 \ge 3^3 \cdot 16x^2y^2 = \frac{1}{3} \cdot 16x^2y^2\big[3xy + (1 - xy) + (1 - xy) + (1 - xy)\big]^4 \ge \frac{1}{3} \cdot 16x^2y^2 \cdot 4^4 \cdot 3xy(1 - xy)^3 = 16^3 x^3 y^3 (1 - xy)^3.$$
Vậy $(*)$ đúng. Đẳng thức xảy ra khi và chỉ khi $x = y$ và $3xy = 1 - xy \iff x = y = \dfrac{1}{2}$, tức $\cot A = \cot B = \dfrac{1}{2}$ và $\cot C = \dfrac{3}{4}$. $\square$

*Nhận xét (Hồ Quang Vinh):* Tuyên dương các bạn giải đúng ở Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Quảng Trị, Thừa Thiên Huế, Tiền Giang, Vĩnh Long.

## Bài T9/471
Cho ba số thực dương $a, b, c$ sao cho $a + b + c = abc$. Chứng minh bất đẳng thức:
$$\sqrt{(1 + a^2)(1 + b^2)} + \sqrt{(1 + b^2)(1 + c^2)} + \sqrt{(1 + c^2)(1 + a^2)} - \sqrt{(1 + a^2)(1 + b^2)(1 + c^2)} \ge 4.$$

**Lời giải.** *(Trần Minh Hiếu, 11T2, THPT chuyên Lê Hồng Phong, Nam Định)*
Ta có đồng nhất thức:
$$(1 + a^2)(1 + b^2)(1 + c^2) = (ab + bc + ca - 1)^2 + (a + b + c - abc)^2.$$
Do $a + b + c = abc$ nên $(1 + a^2)(1 + b^2)(1 + c^2) = (ab + bc + ca - 1)^2$ (1).
Mặt khác $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9 \Rightarrow ab + bc + ca \ge 9 \Rightarrow ab + bc + ca - 1 > 0$. Do đó từ (1):
$$\sqrt{(1 + a^2)(1 + b^2)(1 + c^2)} = ab + bc + ca - 1.$$
BĐT cần chứng minh trở thành:
$$\sqrt{(1 + a^2)(1 + b^2)} + \sqrt{(1 + b^2)(1 + c^2)} + \sqrt{(1 + c^2)(1 + a^2)} \ge ab + bc + ca + 3. \qquad (2)$$
Vì $(1 + a^2)(1 + b^2) = (ab + 1)^2 + (a - b)^2 \ge (ab + 1)^2 \Rightarrow \sqrt{(1 + a^2)(1 + b^2)} \ge ab + 1$. Tương tự cho hai căn còn lại rồi cộng vế theo vế thu được (2). Đẳng thức xảy ra khi $a = b = c = \sqrt{3}$. $\square$

*Nhận xét (Đặng Hùng Thắng):* Bạn Tống Ngọc Trung (THPT chuyên Quốc Học Huế) có lời giải tương tự. Tuyên dương các bạn ở Hà Tĩnh, Hưng Yên, Quảng Nam, TP. HCM, Quảng Bình, Hà Nội, Vĩnh Long.

## Bài T10/471
Một trung tâm mở ra $7$ lớp học hè. Mỗi học sinh tham gia ít nhất một lớp; mỗi lớp có đúng $40$ học sinh; hai lớp bất kỳ có không quá $9$ học sinh học chung. Chứng minh trung tâm có ít nhất $120$ học sinh.

**Lời giải.** Gọi $n$ là số học sinh và $a_j$ là số lớp học sinh thứ $j$ tham gia. Lập bảng $7 \times n$, đánh dấu $\times$ vào ô $(i, j)$ nếu học sinh $j$ học lớp $i$. Tổng số dấu $\times$ là $a_1 + a_2 + \dots + a_n = 7 \cdot 40 = 280$.

Đếm số cặp $(\times, \times)$ cùng cột bằng hai cách:
- Theo cột: $S = \sum_{j=1}^n C_{a_j}^2 = \dfrac{1}{2}\sum_{j=1}^n a_j^2 - \dfrac{1}{2}\sum_{j=1}^n a_j \ge \dfrac{280^2}{2n} - 140$ $(*)$.
- Theo cặp hàng: mỗi cặp trong $C_7^2 = 21$ cặp hàng có tối đa $9$ cột cùng đánh dấu, nên $S \le 9 C_7^2$.

Từ $(*)$ suy ra $9 C_7^2 \ge \dfrac{280^2}{2n} - 140 \implies n \ge \dfrac{280^2}{2(9 C_7^2 + 140)} = \dfrac{78400}{658} > 119$. Vậy $n \ge 120$. $\square$

*Nhận xét (Vũ Đình Hòa):* Nhiều bạn đọc từ Sóc Trăng, Quảng Nam, Vĩnh Phúc, Long An, Nam Định, Thanh Hóa, Nghệ An, Quảng Trị, Quảng Bình, Hà Tĩnh giải đúng.

## Bài T11/470
Tìm tất cả các hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn:
$$f(xy) = f\left(\frac{x^2 + y^2}{2}\right) + (x - y)^2, \quad \forall x, y \in \mathbb{R}. \qquad (1)$$

**Lời giải.** *(Theo đa số các bạn)* Đặt $f(0) = c$.
- Thay $y = 0$ vào (1): $f(0) = f\left(\dfrac{x^2}{2}\right) + x^2,\; \forall x \in \mathbb{R} \implies f(t) = -2t + c,\; \forall t \ge 0$ (2).
- Thay $y = 1$ vào (1): $f(x) = f\left(\dfrac{x^2 + 1}{2}\right) + (x - 1)^2,\; \forall x \in \mathbb{R}$ (3).

Vì $\dfrac{x^2 + 1}{2} > 0$, kết hợp (2) và (3):
$$f(x) = -2 \cdot \frac{x^2 + 1}{2} + c + (x - 1)^2 = c - 2x, \quad \forall x \in \mathbb{R}.$$
Thử lại thấy $f(x) = c - 2x$ thỏa mãn (1) với mọi hằng số $c \in \mathbb{R}$. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Lời giải trên không cần dùng giả thiết liên tục của $f$. Rất nhiều bạn đọc trên cả nước giải chính xác bài này.

## Bài T12/471
Cho $\triangle ABC$, $I$ là tâm đường tròn nội tiếp. Đường thẳng $\Delta$ đi qua $I$ và vuông góc với $AI$. Các điểm $E, F \in \Delta$ sao cho $\widehat{EBA} = \widehat{FCA} = 90^\circ$. Các điểm $M, N \in BC$ sao cho $ME \parallel NF \parallel AI$. Chứng minh các đường tròn ngoại tiếp $\triangle ABC$ và $\triangle AMN$ tiếp xúc với nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-10-t12-471.svg' | relative_url }}" alt="Hình vẽ giải bài T12/471">
  <figcaption>Hình vẽ lời giải bài T12/471</figcaption>
</figure>

**Lời giải.** *Bổ đề:* Với $M, N \in BC$, đường tròn ngoại tiếp $\triangle ABC$ và $\triangle AMN$ tiếp xúc nhau khi và chỉ khi $\widehat{MAB} = \widehat{NAC}$ (chứng minh đơn giản).

Bỏ qua trường hợp tầm thường $AB = AC$. Gọi $I_b, I_c$ là tâm bàng tiếp đối diện $B, C$ của $\triangle ABC$; $S = BC \cap I_b I_c$.

Dễ thấy $A, B, I, I_c$ thuộc đường tròn đường kính $II_c$. Vì $\widehat{AIE} = \widehat{ABE} = 90^\circ$ nên $A, B, I, E$ thuộc đường tròn đường kính $AE$. Do đó $AIEI_c$ là hình chữ nhật, suy ra $\widehat{MI_c S} = 90^\circ$ và $\widehat{AI_c E} = 90^\circ$ (1).

Tương tự $\widehat{NI_b S} = 90^\circ$ và $\widehat{AI_b F} = 90^\circ$ (2).

Vì $IA, BI_b, CI_c$ đồng quy tại $I$ nên $(ASI_b I_c) = -1$. Do $I_c M \parallel I_b N$ nên:
$$\frac{MI_c}{NI_b} = \frac{SI_c}{SI_b} = \frac{AI_c}{AI_b}. \qquad (3)$$
Từ (1), (2), (3) suy ra hai tam giác vuông $AMI_c$ và $ANI_b$ đồng dạng $\Rightarrow \widehat{MAI_c} = \widehat{NAI_b}$. Kết hợp $\widehat{BAI_c} = \widehat{CAI_b}$ suy ra $\widehat{MAB} = \widehat{NAC}$. Theo bổ đề, $(ABC)$ và $(AMN)$ tiếp xúc nhau. $\square$

*Nhận xét (Nguyễn Minh Hà):* Bài toán hay và khá khó; tuyên dương các bạn có lời giải tốt từ Sơn La, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên Huế, Quảng Nam, Long An, Sóc Trăng.

## Bài L1/471
Một cột chiều dài $AB = 1{,}0\text{ m}$ nặng $P = 500\text{ N}$ đặt thẳng đứng trên mặt đất nằm ngang ráp ($\mu = 0{,}4$). Đầu $A$ neo chặt vào đất bằng dây thép không đáng kể nghiêng góc $\alpha = 37^\circ$ so với cột. Lực nằm ngang $\vec{F}$ ($F > 0$) tác dụng vào điểm $C$ trên cột.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-11-l1-471.svg' | relative_url }}" alt="Hình vẽ giải bài L1/471">
  <figcaption>Mô hình cột $AB$ neo dây thép nghiêng góc $\alpha = 37^\circ$</figcaption>
</figure>

a) $C$ là trung điểm $AB$. Tính $F_{\max}$ để đầu $B$ chưa trượt.
b) Với $n = \dfrac{AB}{AC} \ge 1$, chứng minh nếu $C$ đủ thấp ($n$ đủ bé) thì dù $F$ lớn đến mấy đầu $B$ cũng không trượt. Tìm $n$ và $BC$ ứng với độ cao giới hạn ấy.
c) Cho $n = 2{,}5;\; F = 900\text{ N}$. Tính lực căng dây $T$ (lấy $\cos 37^\circ \approx 0{,}8;\; \sin 37^\circ \approx 0{,}6$).

**Lời giải.**
a) Lực ma sát nghỉ cực đại tại $B$: $F_{\text{ms}} = \mu(P + T\cos\alpha) = 200 + 0{,}32T$ (1).
Cân bằng mômen quanh $A$: $F_{\max} = n F_{\text{ms}}$ (2).
Cân bằng lực theo phương ngang: $F_{\max} = F_{\text{ms}} + T\sin\alpha$ (3).
Với $n = 2$, giải hệ (1)–(3) được $F_{\max} = 856\text{ N}$; $F_{\text{ms}} = 428\text{ N}$; $T = 714\text{ N}$.

b) Từ (1)–(3) rút ra $F_{\max} = \dfrac{120n}{0{,}92 - 0{,}32n}$. Để $F_{\max} \to +\infty$ thì $n = \dfrac{0{,}92}{0{,}32} = 2{,}875$, ứng với $BC = 0{,}65\text{ m}$.

c) Với $n = 2{,}5 < 2{,}875$, cân bằng mômen quanh trục qua $B$:
$$F \cdot \frac{2}{3}AB = T \cdot AB \cdot \sin\alpha \implies T = 1000\text{ N}. \quad \square$$

*Nhận xét (Nguyễn Xuân Quang):* Đề đã đính chính "n đủ bé", "C đủ thấp", "$n = 2{,}5$". Rất tiếc không có bạn nào gửi lời giải.

## Bài L2/471
Chứng minh rằng vận tốc của hạt phôtôn trong chân không và trong mọi môi trường đều bằng $c = 3 \cdot 10^8\text{ m/s}$.

**Lời giải.** Khối lượng tương đối tính $m = \dfrac{m_0}{\sqrt{1 - v^2/c^2}}$ (1). Năng lượng phôtôn $E = hf$ (2), đồng thời $E = mc^2$ (3), nên $m = \dfrac{hf}{c^2} \neq 0$ (4). Do khối lượng nghỉ của phôtôn $m_0 = 0$ (5), từ (1), (4), (5) có:
$$m = \frac{0}{\sqrt{1 - v^2/c^2}} \neq 0. \qquad (6)$$
Để (6) nghiệm đúng bắt buộc $v = c$. $\square$

*Nhận xét (Đinh Thị Thái Quỳnh):* Rất tiếc không có bạn nào gửi lời giải đúng.
