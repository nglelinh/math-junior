---
layout: thtt_article
title: "Khai thác một dạng toán về giá trị lớn nhất, giá trị nhỏ nhất của biểu thức hai biến trong phương trình, bất phương trình mũ và lôgarit trong đề thi chính thức của Bộ GD–ĐT năm 2022"
slug: "khai-thac-gtln-gtnn-bieu-thuc-hai-bien-mu-logarit"
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Hoàng Ngọc Hùng (GV THPT Kỳ Anh, Hà Tĩnh)"
issue: 546
month: 12
year: 2022
magazine_pages: "15–20, 23"
pages: "15–20, 23"
lang: vi
permalink: /thtt/546/khai-thac-gtln-gtnn-bieu-thuc-hai-bien-mu-logarit/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/photos/sec-chuan-bi-thpt.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Kỳ thi tốt nghiệp THPT Quốc gia 2022 có một bài toán liên quan đến giá trị lớn nhất và giá trị nhỏ nhất của biểu thức hai biến, đó là câu 44 ở các mã đề 101, 102, 103 và câu 45 mã đề 104. Bài toán khá quen thuộc, thú vị và sử dụng các kiến thức cơ bản về phương trình bậc hai, biến đổi lôgarit, đánh giá bất đẳng thức hoặc phương pháp hình học để giải quyết bài toán này. Qua bài viết này tác giả muốn giới thiệu thêm các bài toán tương tự và phát triển bài toán thông qua những thí dụ khác. Phương pháp nêu trên trong các bài toán có sử dụng tính đơn điệu của hàm mũ, hàm lôgarit và phương pháp hàm số.

## 1. Một số thí dụ

**Thí dụ 1** *(Câu 44 – mã đề 101 – 2022)*. Xét tất cả các số thực $x, y$ sao cho $a^{4x - \log_5 a^2} \le 25^{40 - y^2}$ với mọi số thực dương $a$. Giá trị lớn nhất của biểu thức $P = x^2 + y^2 + x - 3y$ bằng

A. $\dfrac{125}{2}$ &emsp; B. $80$ &emsp; C. $60$ &emsp; D. $20$.

**Lời giải.** Ta có:
$$a^{4x - \log_5 a^2} \le 25^{40 - y^2} \iff \log_5 a^{4x - \log_5 a^2} \le \log_5 25^{40 - y^2}$$
$$\iff (4x - 2\log_5 a)\log_5 a \le 2(40 - y^2) \iff \log_5^2 a - 2x\log_5 a + 40 - y^2 \ge 0 \quad (*).$$

Coi $(*)$ là bất phương trình bậc hai ẩn $\log_5 a$ thì để $(*)$ đúng với mọi số thực dương $a$ thì $\Delta' \le 0$
$$\iff x^2 - (40 - y^2) \le 0 \iff x^2 + y^2 \le 40 \quad (1).$$

*Cách 1 (Đại số).* Ta có:
$$(x - 3y)^2 \le (1 + 9)(x^2 + y^2) \implies (x - 3y)^2 \le 400 \implies -20 \le x - 3y \le 20.$$
Suy ra $P = x^2 + y^2 + x - 3y \le 60$. Dấu bằng xảy ra khi
$$\begin{cases} \dfrac{x}{1} = \dfrac{y}{-3} \\ x - 3y = 20 \end{cases} \iff x = 2,\; y = -6.$$

*Cách 2 (Hình học).* Xét hệ trục tọa độ $Oxy$. Tập hợp các điểm $(x; y)$ thỏa mãn $(1)$ là hình tròn $(C_1)$ tâm $O(0; 0)$, bán kính $r_1 = 2\sqrt{10}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-04-1.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 1: hình tròn C1 và đường tròn C2">
</figure>

Mặt khác $P = x^2 + y^2 + x - 3y \iff x^2 + y^2 + x - 3y - P = 0$ là phương trình đường tròn $(C_2)$ tâm $I\!\left(-\dfrac{1}{2}; \dfrac{3}{2}\right)$, bán kính $r_2 = \dfrac{1}{2}\sqrt{10 + 4P}$, $P \ge -\dfrac{5}{2}$. Để tồn tại điểm chung của đường tròn $(C_2)$ với hình tròn $(C_1)$ thì
$$r_2 \le r_1 + OI \iff \dfrac{1}{2}\sqrt{10 + 4P} \le 2\sqrt{10} + \dfrac{1}{2}\sqrt{10} \iff \sqrt{10 + 4P} \le 5\sqrt{10} \iff P \le 60.$$
Vậy $\max P = 60$. (Chọn **C**).

---

**Thí dụ 2.** Xét các số thực dương $x$ và $y$ thỏa mãn $\ln\!\left(\dfrac{1 - 2x}{x + y}\right) = 3x + y - 1$. Tính giá trị nhỏ nhất của biểu thức $g(x) = \dfrac{1}{x} + \dfrac{2}{x + y}$.

**Lời giải.** Điều kiện: $0 < x < \dfrac{1}{2}$. Ta có:
$$\ln\!\left(\dfrac{1 - 2x}{x + y}\right) = 3x + y - 1 \iff \ln(1 - 2x) + (1 - 2x) = \ln(x + y) + (x + y) \quad (1).$$

Xét hàm số $f(t) = \ln t + t$ trên khoảng $(0; +\infty)$. Ta có $f'(t) = \dfrac{1}{t} + 1 > 0$ với mọi $t > 0$, do đó hàm số $f(t)$ luôn đồng biến trên khoảng $(0; +\infty)$.

Vậy $(1) \iff 1 - 2x = x + y \iff y = 1 - 3x$. Ta có:
$$g(x) = \dfrac{1}{x} + \dfrac{2}{1 - 2x} = \dfrac{1}{x - 2x^2} \implies g'(x) = \dfrac{4x - 1}{(x - 2x^2)^2} \implies g'(x) = 0 \iff x = \dfrac{1}{4}.$$

Bảng biến thiên của $g(x)$ trên $\left(0; \dfrac{1}{2}\right)$:

| $x$ | $0$ | | $\dfrac{1}{4}$ | | $\dfrac{1}{2}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $+\infty$ | $\searrow$ | $8$ | $\nearrow$ | $+\infty$ |

Vậy GTNN của $g(x)$ là $8$ khi $x = \dfrac{1}{4},\; y = \dfrac{1}{4}$.

---

**Thí dụ 3.** Cho hai số thực dương $x, y$ thỏa mãn $3^x + 3^y = 6$. Tìm giá trị lớn nhất $\max P$ của biểu thức $P = (2x^2 + y)(2y^2 + x) + 9xy$.

**Lời giải.** Ta có:
$$6 = 3^x + 3^y \ge 2\sqrt{3^{x+y}} \iff 9 \ge 3^{x+y} \iff x + y \le 2.$$
Suy ra $xy \le \left(\dfrac{x + y}{2}\right)^2 \le 1$. Khi đó:
$$\begin{aligned}
P &= (2x^2 + y)(2y^2 + x) + 9xy = 2(x^3 + y^3) + 4x^2 y^2 + 10xy \\
  &= 2(x + y)\big[(x + y)^2 - 3xy\big] + (2xy)^2 + 10xy \\
  &\le 4(4 - 3xy) + 4x^2 y^2 + 10xy = 16 + 2x^2 y^2 + 2xy(xy - 1) \le 18 \quad (\text{do } 0 < xy \le 1).
\end{aligned}$$
Vậy $\max P = 18$ khi $\begin{cases} xy = 1 \\ x = y \end{cases} \iff x = y = 1$.

---

**Thí dụ 4.** Cho các cặp số $(x; y)$ thỏa mãn bất phương trình $\log_{x^2 + 2y^2}(2x + y) \ge 1$. Tìm giá trị lớn nhất của biểu thức $T = 2x + y$.

**Lời giải.**
- **TH1:** $x^2 + 2y^2 > 1$. Khi đó:
$$\log_{x^2 + 2y^2}(2x + y) \ge 1 \iff 2x + y \ge x^2 + 2y^2 \implies 2x + y \ge x^2 + 2y^2 > 1.$$
Áp dụng bất đẳng thức Bunyakovsky ta có:
$$(2x + y)^2 = \left(2x + \dfrac{1}{\sqrt{2}} \cdot \sqrt{2}y\right)^2 \le \left(4 + \dfrac{1}{2}\right)(x^2 + 2y^2)$$
$$\implies x^2 + 2y^2 \ge \dfrac{2(2x + y)^2}{9} \implies 2x + y \ge \dfrac{2(2x + y)^2}{9}$$
$$\iff (2x + y)\!\left(2x + y - \dfrac{9}{2}\right) \le 0 \implies 2x + y \in \left(1; \dfrac{9}{2}\right].$$
$\max T = \dfrac{9}{2}$. Dấu "$=$" xảy ra khi $x = 2,\; y = \dfrac{1}{2}$.

- **TH2:** $0 < x^2 + 2y^2 < 1$. Khi đó:
$$\log_{x^2 + 2y^2}(2x + y) \ge 1 \iff 2x + y \le x^2 + 2y^2 < 1 < \dfrac{9}{2}.$$

Từ 2 trường hợp suy ra $\max T = \dfrac{9}{2}$.

---

**Thí dụ 5.** Cho các số thực $x, y$ thỏa mãn $5 + 16 \cdot 4^{x^2 - 2y} \le \left(5 + 16^{x^2 - 2y}\right) \cdot 7^{2y - x^2 + 2}$ và $\dfrac{x^2}{2} \ge y + 1$. Gọi $M$ và $m$ lần lượt là giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = \dfrac{8x + 4y + 21}{2x + 2y + 5}$. Tính $T = M + m$.

**Lời giải.** Đặt $t = x^2 - 2y$. Ta có:
$$5 + 16 \cdot 4^t \le (5 + 4^{2t}) \cdot 7^{2 - t} \iff \dfrac{5 + 4^{t+2}}{7^{t+2}} \le \dfrac{5 + 4^{2t}}{7^{2t}} \quad (1).$$
Xét hàm số $f(u) = \dfrac{5 + 4^u}{7^u} = 5\left(\dfrac{1}{7}\right)^u + \left(\dfrac{4}{7}\right)^u$, ta có:
$$f'(u) = 5\left(\dfrac{1}{7}\right)^u \ln\dfrac{1}{7} + \left(\dfrac{4}{7}\right)^u \ln\dfrac{4}{7} < 0, \quad \forall u \in \mathbb{R}.$$
Suy ra hàm số $f(u)$ luôn nghịch biến trên $\mathbb{R}$. Khi đó $(1) \iff f(t + 2) \le f(2t) \iff t + 2 \ge 2t \iff t \le 2$.

Mặt khác $\dfrac{x^2}{2} \ge y + 1 \iff x^2 - 2y \ge 2 \iff t \ge 2$.

Suy ra $t = 2 \iff y = \dfrac{x^2 - 2}{2}$. Thay vào $P$ ta được:
$$P = \dfrac{2x^2 + 8x + 17}{x^2 + 2x + 3} \iff (2 - P)x^2 + 2(4 - P)x + 17 - 3P = 0 \quad (2).$$

Khi $P \ne 2$, vì $P$ xác định nên phương trình $(2)$ ẩn $x$ có nghiệm. Khi đó:
$$\Delta' \ge 0 \iff (4 - P)^2 - (2 - P)(17 - 3P) \ge 0 \iff -2P^2 + 15P - 18 \ge 0 \iff \dfrac{3}{2} \le P \le 6.$$
Vậy $T = M + m = 6 + \dfrac{3}{2} = \dfrac{15}{2}$.

---

**Thí dụ 6.** Tìm tập $S$ tất cả các giá trị thực của số $m$ để tồn tại duy nhất cặp số $(x; y)$ thỏa mãn
$$\log_{x^2 + y^2 + 3}(4x + 4y - 5 + m^2) \ge 1 \quad \text{và} \quad x^2 + y^2 + 2x - 4y + 1 = 0.$$

**Lời giải.** Nhận thấy $x^2 + y^2 + 3 > 1$ với mọi $x, y \in \mathbb{R}$ nên:
$$\log_{x^2 + y^2 + 3}(4x + 4y - 5 + m^2) \ge 1 \iff 4x + 4y - 5 + m^2 \ge x^2 + y^2 + 3$$
$$\iff x^2 + y^2 - 4x - 4y + 8 - m^2 \le 0 \iff (x - 2)^2 + (y - 2)^2 \le m^2 \quad (*).$$

Khi $m = 0$ thì $(*) \iff \begin{cases} x = 2 \\ y = 2 \end{cases}$. Cặp $(2; 2)$ không là nghiệm của phương trình $x^2 + y^2 + 2x - 4y + 1 = 0$.

Khi $m \ne 0$, tập hợp các điểm $(x; y)$ trên mặt phẳng tọa độ $Oxy$ thỏa mãn $(*)$ là hình tròn tâm $J(2; 2)$, bán kính là $\lvert m\rvert$. Trường hợp này, yêu cầu bài toán trở thành tìm $m$ để đường tròn tâm $I(-1; 2)$, bán kính $2$ và hình tròn tâm $J(2; 2)$, bán kính $\lvert m\rvert$ có đúng một điểm chung (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-04-2.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 6: đường tròn tâm I và hình tròn tâm J tiếp xúc nhau">
</figure>

Điều này xảy ra khi
$$\left[\begin{array}{l} \lvert m\rvert = 1 \\ \lvert m\rvert = 5 \end{array}\right. \iff \left[\begin{array}{l} m = \pm 1 \\ m = \pm 5 \end{array}\right. \quad (\text{thỏa mãn } m \ne 0).$$
Vậy $S = \{-5; -1; 1; 5\}$.

---

**Thí dụ 7.** Cho $x, y \ge 0,\; x + y > 0$ thỏa mãn:
$$2^{x^2 + y^2} + 2023^{x - y}\log_2 \dfrac{x^2 + y^2}{x + y} \le 4^{x + y} + 2023^{x - y} \quad (*).$$
Tính tổng $S$ của giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = x^2 + y^2 - 6x - 2y + 5$.

**Lời giải.** Với mỗi cặp $(x; y)$ thỏa mãn giả thiết, ta xét hàm số $f(t) = 2^t + 2023^{x - y}\log_2 t$ với $t > 0$.

Vì $f'(t) = 2^t \ln 2 + \dfrac{2023^{x - y}}{t\ln 2} > 0,\; \forall t > 0$, nên $f(t)$ đồng biến trên khoảng $(0; +\infty)$. Do đó:
$$(*) \iff 2^{x^2 + y^2} + 2023^{x - y}\log_2(x^2 + y^2) \le 2^{2(x + y)} + 2023^{x - y}\log_2\big(2(x + y)\big)$$
$$\iff f(x^2 + y^2) \le f\big(2(x + y)\big) \iff x^2 + y^2 - 2x - 2y \le 0 \iff (x - 1)^2 + (y - 1)^2 \le 2 \quad (1) \; (C_1).$$

Trên mặt phẳng tọa độ $Oxy$, tập hợp các điểm $(x; y)$ thỏa mãn $(1)$ là hình tròn $(C_1)$ có tâm $I(1; 1)$, bán kính $r = \sqrt{2}$. Lại có:
$$P = x^2 + y^2 - 6x - 2y + 5 \iff (x - 3)^2 + (y - 1)^2 = P + 5 \quad (2).$$

Do $(x - 3)^2 + (y - 1)^2 \ge 0$ nên $P + 5 \ge 0 \iff P \ge -5$. Nếu $P = -5$ thì $x = 3, y = 1$ không thỏa mãn giả thiết.

Với $P > -5$ thì $(2)$ là phương trình đường tròn $(C_2)$ có tâm $K(3; 1)$, bán kính $R = \sqrt{P + 5}$. Vì $IK = 2 > r = \sqrt{2}$ nên điểm $K(3; 1)$ nằm bên ngoài $(C_1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-04-3.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 7: hình tròn C1 tâm I và đường tròn C2 tâm K">
</figure>

Do đó $(C_1), (C_2)$ có điểm chung khi và chỉ khi
$$\lvert R - r\rvert \le IK \le R + r \iff \lvert R - \sqrt{2}\rvert \le 2 \le R + \sqrt{2}$$
$$\iff 2 - \sqrt{2} \le R \le 2 + \sqrt{2} \iff 2 - \sqrt{2} \le \sqrt{P + 5} \le 2 + \sqrt{2} \iff 1 - 4\sqrt{2} \le P \le 1 + 4\sqrt{2}.$$
Suy ra $\min P = 1 - 4\sqrt{2}$; $\max P = 1 + 4\sqrt{2}$. Vậy $S = 2$.

---

**Thí dụ 8.** Cho hai số thực $x, y$ thỏa mãn $\dfrac{1}{6}\log_{\sqrt{2}} y^3 + \dfrac{1}{2}\log_{\frac{1}{\sqrt{2}}}(x^3 + 2) \ge \log_2 \dfrac{1}{3}$. Tìm giá trị nhỏ nhất của biểu thức
$$P = \left(\dfrac{1}{e}\right)^{x^3 + x + 2 - 4y} - \dfrac{x^2 + y^2}{2} + x(y + 1) - y.$$

**Lời giải.** Điều kiện: $\begin{cases} y > 0 \\ x > -\sqrt[3]{2} \end{cases} (*)$. Khi đó:
$$\dfrac{1}{6}\log_{\sqrt{2}} y^3 + \dfrac{1}{2}\log_{\frac{1}{\sqrt{2}}}(x^3 + 2) \ge \log_2 \dfrac{1}{3} \iff \log_2 y - \log_2(x^3 + 2) \ge -\log_2 3$$
$$\iff \log_2 y + \log_2 3 \ge \log_2(x^3 + 2) \iff \log_2 3y \ge \log_2(x^3 + 2)$$
$$\iff 3y \ge x^3 + 2 \iff 3(y - x) \ge x^3 - 3x + 2 \quad (**).$$

Xét hàm số $f(x) = x^3 - 3x + 2$ xác định và liên tục trên $(-\sqrt[3]{2}; +\infty)$. Ta có:
$$f'(x) = 3x^2 - 3 = 3(x^2 - 1), \quad f'(x) = 0 \iff x^2 - 1 = 0 \iff \left[\begin{array}{l} x = 1 \\ x = -1 \end{array}\right.$$
và $f(-1) = 4$; $f(1) = 0$; $f(-\sqrt[3]{2}) = 3\sqrt[3]{2} > 0$.

Bảng biến thiên:

| $x$ | $-\sqrt[3]{2}$ | | $-1$ | | $1$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $3\sqrt[3]{2}$ | $\nearrow$ | $4$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

Do đó $\min_{(-\sqrt[3]{2}; +\infty)} f(x) = f(1) = 0$. Suy ra $3(y - x) \ge 0 \iff y - x \ge 0$. Do đó:
$$\begin{aligned}
P &= \left(\dfrac{1}{e}\right)^{x^3 + x + 2 - 4y} - \dfrac{x^2 + y^2}{2} + x(y + 1) - y \\
  &= e^{4y - x^3 - x - 2} - \dfrac{x^2 + y^2}{2} + x(y + 1) - y \\
  &= e^{y - x + 3y - (x^3 + 2)} - \dfrac{(y - x)^2}{2} - (y - x) \ge e^{y - x} - \dfrac{(y - x)^2}{2} - (y - x).
\end{aligned}$$

Xét hàm số $g(t) = e^t - \dfrac{1}{2}t^2 - t$ xác định và liên tục trên $[0; +\infty)$. Ta có $g'(t) = e^t - t - 1$ xác định và liên tục trên $[0; +\infty)$ và $g''(t) = e^t - 1 \ge e^0 - 1 = 0,\; \forall t \in [0; +\infty)$. Do đó hàm số $g'(t)$ đồng biến trên $[0; +\infty)$ với mọi $t \ge 0 \implies g'(t) \ge g'(0) = e^0 - 0 - 1 = 0$. Suy ra hàm số $g(t)$ đồng biến trên $[0; +\infty)$, khi đó ta có với mọi $t \ge 0$ thì
$$g(t) \ge g(0) = e^0 - 0 - 0 = 1.$$
Suy ra $\min_{[0; +\infty)} g(t) = g(0) = 1$. Dấu "$=$" xảy ra khi và chỉ khi
$$\begin{cases} x = y > 0 \\ 3y = x^3 + 2 \end{cases} \iff \begin{cases} x = y > 0 \\ x^3 - 3x + 2 = 0 \end{cases} \iff x = y = 1.$$

---

**Thí dụ 9.** Cho các số thực $x, y$ thỏa mãn $e^{x^2 + 2y^2} + e^{xy}(x^2 - xy + y^2 - 1) - e^{1 + xy + y^2} = 0$. Gọi $M, m$ lần lượt là GTLN, GTNN của biểu thức $P = \dfrac{1}{1 + xy}$. Tính $M - m$.

**Lời giải.** Ta có:
$$e^{x^2 + 2y^2} + e^{xy}(x^2 - xy + y^2 - 1) - e^{1 + xy + y^2} = 0$$
$$\iff e^{x^2 + 2y^2 - xy} + (x^2 - xy + y^2 - 1) - e^{1 + y^2} = 0$$
$$\iff e^{x^2 - xy + 2y^2} + x^2 - xy + 2y^2 = e^{1 + y^2} + 1 + y^2 \quad (1).$$

Xét hàm $f(t) = e^t + t,\; t \in \mathbb{R}$. Ta có $f'(t) = e^t + 1 > 0,\; \forall t \in \mathbb{R}$ nên hàm $f(t)$ đồng biến trên $\mathbb{R}$. Do đó:
$$(1) \iff f(x^2 - xy + 2y^2) = f(1 + y^2) \iff x^2 - xy + 2y^2 = 1 + y^2 \iff x^2 - xy + y^2 = 1.$$

Khi đó $\begin{cases} 1 = (x - y)^2 + xy \ge xy \\ 1 = (x + y)^2 - 3xy \ge -3xy \end{cases}$. Suy ra $-\dfrac{1}{3} \le xy \le 1$. Do đó:
$$\dfrac{1}{1 + 1} \le P = \dfrac{1}{1 + xy} \le \dfrac{1}{1 - \dfrac{1}{3}} \iff \dfrac{1}{2} \le P = \dfrac{1}{1 + xy} \le \dfrac{3}{2}.$$

Suy ra $M = \dfrac{3}{2}$, dấu "$=$" xảy ra khi
$$\begin{cases} x + y = 0 \\ xy = -\dfrac{1}{3} \end{cases} \iff \left[\begin{array}{l} x = \dfrac{1}{\sqrt{3}},\; y = -\dfrac{1}{\sqrt{3}} \\ x = -\dfrac{1}{\sqrt{3}},\; y = \dfrac{1}{\sqrt{3}} \end{array}\right.,$$
và $m = \dfrac{1}{2}$, dấu "$=$" xảy ra khi
$$\begin{cases} x - y = 0 \\ xy = 1 \end{cases} \iff \left[\begin{array}{l} x = 1,\; y = 1 \\ x = -1,\; y = -1 \end{array}\right..$$
Vậy $M - m = 1$.

---

**Thí dụ 10.** Cho $a, b$ là hai số thực thay đổi thỏa mãn $1 < a \le b \le 2$. Biết giá trị nhỏ nhất của biểu thức $P = 2\log_a(b^2 + 4b - 4) + \log_{\frac{b}{a}}^2 a$ là $m + 3\sqrt[3]{n}$ với $m, n$ là các số nguyên dương. Tính $S = 2022m + 2023n$.

**Lời giải.** Ta có:
$$1 < b \le 2 \implies \begin{cases} b - 1 > 0 \\ b^2 - 4 \le 0 \end{cases} \implies (b - 1)(b^2 - 4) \le 0 \implies b^3 - b^2 - 4b + 4 \le 0 \implies b^2 + 4b - 4 \ge b^3.$$
Mà $a > 1$ nên $\log_a(b^2 + 4b - 4) \ge \log_a b^3$. Do đó:
$$P \ge 2\log_a b^3 + \log_{\frac{b}{a}}^2 a = 6\log_a b + \dfrac{1}{(\log_a b - 1)^2}.$$

Đặt $t = \log_a b$, từ điều kiện $\begin{cases} 1 < a \le b \le 2 \\ \dfrac{b}{a} \ne 1 \end{cases} \implies t > 1$. Khi đó:
$$P \ge 6t + \dfrac{1}{(t - 1)^2} = 3(t - 1) + 3(t - 1) + \dfrac{1}{(t - 1)^2} + 6 \ge 3\sqrt[3]{9} + 6.$$
Dấu "$=$" xảy ra khi $3(t - 1) = \dfrac{1}{(t - 1)^2} \iff (t - 1)^3 = \dfrac{1}{3} \iff t = 1 + \sqrt[3]{\dfrac{1}{3}}$.

Suy ra $m = 6;\; n = 9$. Vậy $S = 30339$.

---

**Thí dụ 11.** Cho bốn số thực dương $a, b, c, d$ lớn hơn $1$ thay đổi thỏa mãn $a + b + c + d = 2023$. Gọi $x_1, x_2$ là hai nghiệm của phương trình
$$(\log_a x)(\log_b x) - (1 + 2\log_a b + 3\log_a c + 5\log_a d)\log_b x - \log_b a^{2022} = 0.$$
Tìm giá trị biểu thức $S = a + 2b + 3c + 5d$ khi $x_1 x_2$ đạt giá trị lớn nhất.

**Lời giải.** Ta có:
$$(\log_a x)(\log_b x) - (1 + 2\log_a b + 3\log_a c + 5\log_a d)\log_b x - \log_b a^{2022} = 0$$
$$\iff \log_a b \cdot (\log_b x)^2 - (1 + 2\log_a b + 3\log_a c + 5\log_a d)\log_b x - \log_b a^{2022} = 0 \quad (1).$$

Đặt $\log_b x = t$, phương trình $(1)$ có dạng:
$$\log_a b \cdot t^2 - (1 + 2\log_a b + 3\log_a c + 5\log_a d)t - \log_b a^{2022} = 0 \quad (2).$$
Ta có:
$$\Delta = (1 + 2\log_a b + 3\log_a c + 5\log_a d)^2 + 4\log_a b \cdot \log_b a^{2022} = (1 + 2\log_a b + 3\log_a c + 5\log_a d)^2 + 4 \cdot 2022 > 0.$$
Phương trình $(2)$ luôn có hai nghiệm phân biệt $\begin{cases} t_1 = \log_b x_1 \\ t_2 = \log_b x_2 \end{cases}$
$$\implies t_1 + t_2 = \log_b(x_1 x_2) = \dfrac{1 + 2\log_a b + 3\log_a c + 5\log_a d}{\log_a b}$$
$$\iff \log_b(x_1 x_2) = \log_b a \cdot (1 + 2\log_a b + 3\log_a c + 5\log_a d) = \log_b a + 2 + 3\log_b c + 5\log_b d$$
$$\iff \log_b(x_1 x_2) = \log_b(a b^2 c^3 d^5) \iff x_1 x_2 = a b^2 c^3 d^5 = 2^2 \cdot 3^3 \cdot 5^5 \left(a \cdot \dfrac{b}{2} \cdot \dfrac{b}{2} \cdot \dfrac{c}{3} \cdot \dfrac{c}{3} \cdot \dfrac{c}{3} \cdot \dfrac{d}{5} \cdot \dfrac{d}{5} \cdot \dfrac{d}{5} \cdot \dfrac{d}{5} \cdot \dfrac{d}{5}\right).$$

Áp dụng bất đẳng thức AM–GM cho $11$ số dương:
$$x_1 x_2 \le 337500 \left(\dfrac{a + b + c + d}{11}\right)^{11} = 337500 \left(\dfrac{2023}{11}\right)^{11}.$$

Vậy $x_1 x_2$ đạt giá trị lớn nhất bằng $337500\left(\dfrac{2023}{11}\right)^{11}$ khi và chỉ khi
$$\begin{cases} a = \dfrac{b}{2} = \dfrac{c}{3} = \dfrac{d}{5} \\ a + b + c + d = 2023 \end{cases} \iff \begin{cases} a = \dfrac{2023}{11} \\ b = 2 \cdot \dfrac{2023}{11} \\ c = 3 \cdot \dfrac{2023}{11} \\ d = 5 \cdot \dfrac{2023}{11} \end{cases} \implies a + 2b + 3c + 5d = \dfrac{78897}{11}.$$

## 2. Bài tập đề nghị

**Bài 1** *(Câu 44 – Mã đề 103 – Đề chính thức của Bộ GD&ĐT năm 2022)*. Xét tất cả số thực $x, y$ sao cho $27^{5 - y^2} \ge a^{6x - \log_3 a^3}$ với mọi số thực dương $a$. Giá trị nhỏ nhất của biểu thức $P = x^2 + y^2 - 4x + 8y$ bằng

A. $-15$ &emsp; B. $25$ &emsp; C. $-5$ &emsp; D. $-20$.

**Bài 2.** Cho $x, y, z$ là ba số thực thỏa mãn $x + y + z = 0$. Tìm giá trị nhỏ nhất của biểu thức $P = \sqrt{2 + 4^x} + \sqrt{2 + 4^y} + \sqrt{2 + 4^z}$.

A. $3\sqrt{3}$ &emsp; B. $3\sqrt{2}$ &emsp; C. $9\sqrt{3}$ &emsp; D. $9\sqrt{2}$.

**Bài 3.** Cho $a, b, c$ là các số thực lớn hơn $1$. Tìm giá trị nhỏ nhất $P_{\min}$ của biểu thức:
$$P = \dfrac{4}{\log_{\sqrt{bc}} a} + \dfrac{1}{\log_{ac} \sqrt{b}} + \dfrac{8}{3\log_{ab} \sqrt[3]{c}}.$$

A. $P_{\min} = 20$ &emsp; B. $P_{\min} = 10$ &emsp; C. $P_{\min} = 18$ &emsp; D. $P_{\min} = 12$.

**Bài 4.** Cho hai số thực dương $a, b$ thỏa mãn hệ thức $2\log_2 a - \log_2 b \le \log_2(a + 6b)$. Tìm giá trị lớn nhất $P_{\max}$ của biểu thức $P = \dfrac{ab - b^2}{a^2 - 2ab + 2b^2}$.

A. $P_{\max} = \dfrac{2}{3}$ &emsp; B. $P_{\max} = 0$ &emsp; C. $P_{\max} = \dfrac{1}{2}$ &emsp; D. $P_{\max} = \dfrac{2}{5}$.

**Bài 5.** Xét các số nguyên dương $a, b$ sao cho phương trình $a\ln^2 x + b\ln x + 5 = 0$ có hai nghiệm phân biệt $x_1, x_2$ và phương trình $5\log^2 x + b\log x + a = 0$ có hai nghiệm phân biệt $x_3, x_4$ thỏa mãn $x_1 x_2 > x_3 x_4$. Tìm giá trị nhỏ nhất của $S = 2a + 3b$.

A. $S_{\min} = 33$ &emsp; B. $S_{\min} = 30$ &emsp; C. $S_{\min} = 17$ &emsp; D. $S_{\min} = 25$.

**Bài 6.** Cho hai số thực $a, b > 0$ thỏa mãn $\log_2(2a + 1) + \log_2(3b + 1) - 6 \ge 0$. Giá trị nhỏ nhất của biểu thức $2a + 3b$ là

A. $12$ &emsp; B. $14$ &emsp; C. $16$ &emsp; D. $8$.

**Bài 7.** Cho các số thực $a > \dfrac{1}{3},\; b > 1$. Khi biểu thức $\log_{3a} b + \log_b(a^4 - 9a^2 + 81)$ đạt giá trị nhỏ nhất thì tổng $a + b$ bằng

A. $9 + 2^{\sqrt{3}}$ &emsp; B. $3 + 9^{\sqrt{2}}$ &emsp; C. $3 + 3\sqrt{2}$ &emsp; D. $2 + 9\sqrt{2}$.

**Bài 8.** Có bao nhiêu giá trị nguyên thuộc khoảng $(-9; 9)$ của tham số $m$ để bất phương trình $3\log x \le 2\log\!\left(m\sqrt{x - x^2} - (1 - x)\sqrt{1 - x}\right)$ có nghiệm thực?

A. $6$ &emsp; B. $7$ &emsp; C. $10$ &emsp; D. $11$.

**Bài 9.** Cho hai số thực dương $x, y$ thỏa mãn $2^{\ln\left(\frac{x+y}{2}\right)} \cdot 5^{\ln(x+y)} = 2^{\ln 5}$. Giá trị nhỏ nhất của biểu thức $P = (x + 1)\ln x + (y + 1)\ln y$ với $\dfrac{1}{2} \le x \le \dfrac{3}{2}$ và $\dfrac{1}{2} \le y \le \dfrac{3}{2}$ là $m$, khi đó $m$ thuộc khoảng nào sau đây?

A. $m \in \left(-\dfrac{1}{2}; 0\right)$ &emsp; B. $m \in (0; 1)$ &emsp; C. $m \in (1; 2)$ &emsp; D. $m \in (2; 4)$.

**Bài 10.** Cho các số thực $x, y$ thỏa mãn $5 + 16 \cdot 4^{x^2 - 2y} = (5 + 16^{x^2 - 2y}) \cdot 7^{2y - x^2 + 2}$. Gọi $M$ và $m$ lần lượt là giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = \dfrac{10x + 6y + 26}{2x + 2y + 5}$. Tính $T = M + m$.

A. $T = \dfrac{21}{2}$ &emsp; B. $T = 10$ &emsp; C. $T = 15$ &emsp; D. $T = \dfrac{19}{2}$.

### Đáp án bài tập đề nghị

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| A | A | A | C | B | B | B | B | A | D |
