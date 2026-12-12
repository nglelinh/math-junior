---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi lớp 9, TP. Quảng Ngãi, năm học 2023–2024"
slug: "huong-dan-giai-de-thi-chon-hsg-lop-9-tp-quang-ngai-2023-2024"
section: "Đề thi và lời giải"
author: "Trương Quang An (Phòng GD&ĐT TX. Hồng Lĩnh, Hà Tĩnh) giới thiệu"
issue: 571
month: 1
year: 2025
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/571/huong-dan-giai-de-thi-chon-hsg-lop-9-tp-quang-ngai-2023-2024/
---

**Bài 1.**
1) *Tìm tất cả các số có hai chữ số $\overline{ab}$ sao cho $\dfrac{ab}{|a - b|}$ là số nguyên tố.*
2) *Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn*
$$y^2 + 2xy - 5x - 6 = 0.$$
3) *Cho $a, b, c$ là các số nguyên thỏa mãn $a + b = c^3 - 2024c$. Chứng minh rằng $a^3 + b^3 + c^3$ chia hết cho $6$.*

**Lời giải.**

1) Vì $a, b$ có vai trò như nhau nên ta giả sử $a > b$.

Vì $\dfrac{ab}{|a - b|} = p$ với $p$ là số nguyên tố $(*)$, suy ra $ab \mathrel{\vdots} p \Rightarrow a \mathrel{\vdots} p$ hoặc $b \mathrel{\vdots} p$, do đó $p$ là số nguyên tố có một chữ số $\Rightarrow p \in \{2, 3, 5, 7\}$.

Từ $(*)$ ta có: $ab = ap - bp \Rightarrow (a + p)(p - b) = p^2$
$$\iff \begin{cases} a + p = p^2 \\ p - b = 1 \end{cases} \iff \begin{cases} a = p^2 - p \\ b = p - 1. \end{cases}$$

- Với $p = 2$ ta có $\overline{ab} = 21$ hoặc $\overline{ab} = 12$.
- Với $p = 3$ ta có $\overline{ab} = 62$ hoặc $\overline{ab} = 26$.
- Với $p = 5$ và $p = 7$ ta có $a$ là số có $2$ chữ số (loại).

Vậy các số $\overline{ab}$ cần tìm là $12, 21, 26, 62$.

2) Ta có: $y^2 + 2xy - 5x - 6 = 0$
$$\iff x^2 + 2xy + y^2 = x^2 + 5x + 6 \iff (x + y)^2 = (x + 2)(x + 3).$$

Vì vế trái là số chính phương; vế phải là tích của $2$ số nguyên liên tiếp nên phải có một thừa số bằng $0$:
$$\Rightarrow \left[\begin{array}{l} x + 2 = 0 \\ x + 3 = 0 \end{array}\right. \iff \left[\begin{array}{l} x = -2 \\ x = -3. \end{array}\right.$$

Với $x = -2 \Rightarrow y = 2$; với $x = -3 \Rightarrow y = 3$. Vậy có $2$ cặp số nguyên $(x; y)$ cần tìm là $(-2; 2)$ và $(-3; 3)$.

3) Ta có: $a + b = c^3 - 2024c \iff a + b + c = c^3 - 2024c + c \iff a + b + c = (c^3 - c) - 2024c + 2c$.

Vậy $a + b + c = (c^3 - c) - 2022c = (c - 1)c(c + 1) - 2022c \mathrel{\vdots} 6$.

Xét hiệu:
$$a^3 + b^3 + c^3 - (a + b + c) = (a^3 - a) + (b^3 - b) + (c^3 - c) = (a - 1)a(a + 1) + (b - 1)b(b + 1) + (c - 1)c(c + 1) \mathrel{\vdots} 6.$$

Mà $a + b + c \mathrel{\vdots} 6$ nên $a^3 + b^3 + c^3 \mathrel{\vdots} 6$.

**Bài 2.**
1) *Cho biểu thức:*
$$P = \left(\frac{1}{2\sqrt{x} - 1} + \frac{2}{1 - 4x}\right) \cdot \frac{6\sqrt{x} - 9x - 1}{1 - 3\sqrt{x} } \quad \text{với } x \ge 0;\ x \ne \frac{1}{4};\ x \ne \frac{1}{9}.$$
a) *Rút gọn biểu thức $P$.*
b) *Tìm tất cả các giá trị nguyên của $x$ để biểu thức $P$ nhận giá trị nguyên.*
2) *Cho biết $a = \dfrac{1 - \sqrt{2} }{2}$. Chứng minh rằng:*
$$\sqrt{16a^8 - 51a} > \pi \quad (\pi \text{ là số pi}).$$

**Lời giải.**

1) a) Ta có:
$$P = \left(\frac{1}{2\sqrt{x} - 1} + \frac{2}{1 - 4x}\right) \cdot \frac{6\sqrt{x} - 9x - 1}{1 - 3\sqrt{x} } = \left[\frac{1}{2\sqrt{x} - 1} - \frac{2}{(2\sqrt{x} + 1)(2\sqrt{x} - 1)}\right] \cdot \frac{9x - 6\sqrt{x} + 1}{3\sqrt{x} - 1}$$
$$= \frac{2\sqrt{x} + 1 - 2}{(2\sqrt{x} + 1)(2\sqrt{x} - 1)} \cdot \frac{(3\sqrt{x} - 1)^2}{3\sqrt{x} - 1} = \frac{1}{2\sqrt{x} + 1} \cdot (3\sqrt{x} - 1) = \frac{3\sqrt{x} - 1}{2\sqrt{x} + 1}.$$

Vậy $P = \dfrac{3\sqrt{x} - 1}{2\sqrt{x} + 1}$ với $x \ge 0;\ x \ne \dfrac{1}{4};\ x \ne \dfrac{1}{9}$.

b) Xét $2P = \dfrac{6\sqrt{x} - 2}{2\sqrt{x} + 1} = \dfrac{3(2\sqrt{x} + 1) - 5}{2\sqrt{x} + 1} = 3 - \dfrac{5}{2\sqrt{x} + 1}$.

Với $x \in \mathbb{Z}$ và $x \ge 0;\ x \ne \dfrac{1}{4};\ x \ne \dfrac{1}{9}$ thì:
$$P \in \mathbb{Z} \iff 2P = 3 - \frac{5}{2\sqrt{x} + 1} \text{ là số nguyên chẵn} \iff \frac{5}{2\sqrt{x} + 1} \text{ là số nguyên lẻ} \iff 2\sqrt{x} + 1 \in \{1; 5\}.$$
- $2\sqrt{x} + 1 = 1 \iff x = 0$ (thỏa mãn ĐK).
- $2\sqrt{x} + 1 = 5 \iff x = 4$ (thỏa mãn ĐK).

Vậy $x \in \{0; 4\}$ là các giá trị cần tìm.

2) Ta có: $a = \dfrac{1 - \sqrt{2} }{2} \Rightarrow 2a = 1 - \sqrt{2} \Rightarrow 1 - 2a = \sqrt{2} \Rightarrow 4a^2 = 4a + 1 \Rightarrow 16a^4 = 24a + 5$
$$\Rightarrow 256a^8 = 816a + 169 \Rightarrow 16a^8 - 51a = \frac{169}{16} \Rightarrow \sqrt{16a^8 - 51a} = \frac{13}{4}.$$

Vì $\dfrac{13}{4} = 3,25$ và $\pi = 3,1416\dots$ nên $\dfrac{13}{4} > \pi$. Vậy $\sqrt{16a^8 - 51a} > \pi$.

**Bài 3.**
1) *Giải phương trình $x^2 + 2022x - 2021 = 2\sqrt{2024x - 2023}$.*
2) *Giải hệ phương trình*
$$\begin{cases} x^2 + y^2 + 2y = 4 \\ 2x + y + xy = 4. \end{cases}$$

**Lời giải.**

1) ĐK: $x \ge \dfrac{2023}{2024}$. Phương trình đã cho tương đương với:
$$x^2 - 2x + 1 + 2024x - 2023 - 2\sqrt{2024x - 2023} + 1 = 0$$
$$\iff (x - 1)^2 + \left(\sqrt{2024x - 2023} - 1\right)^2 = 0 \iff \begin{cases} x - 1 = 0 \\ \sqrt{2024x - 2023} - 1 = 0 \end{cases} \iff x = 1 \text{ (thỏa mãn ĐK).}$$

Vậy $x = 1$ là nghiệm của phương trình đã cho.

2) Ta có:
$$\begin{cases} x^2 + y^2 + 2y = 4 \\ 2x + y + xy = 4 \end{cases} \iff \begin{cases} x^2 + y^2 + 2y = 4 \\ 4x + 2y + 2xy = 8. \end{cases}$$

Cộng vế với vế hai phương trình ta thu được:
$$(x + y)^2 + 4(x + y) - 12 = 0 \iff \left[\begin{array}{l} x + y = 2 \\ x + y = -6. \end{array}\right.$$

- Giải hệ $\begin{cases} x + y = 2 \\ 2x + y + xy = 4 \end{cases} \iff \begin{cases} x + y = 2 \\ x + x(2 - x) = 2 \end{cases} \iff \left[\begin{array}{l} x = 1 \Rightarrow y = 1 \\ x = 2 \Rightarrow y = 0. \end{array}\right.$
- Giải hệ $\begin{cases} x + y = -6 \\ 2x + y + xy = 4 \end{cases} \iff \begin{cases} x + y = -6 \\ x + x(-6 - x) = 10 \end{cases}$ (vô nghiệm).

Vậy hệ phương trình có nghiệm $(x; y) \in \{(1; 1), (2; 0)\}$.

**Bài 4.**
1) *Cho tam giác $ABC$ nhọn có ba đường cao $AA', BB', CC'$. Trên $BB'$ lấy $M$, trên $CC'$ lấy $N$ sao cho góc $\widehat{AMC}$ và góc $\widehat{ANB}$ là góc vuông. Chứng minh tam giác $AB'B$ đồng dạng với tam giác $AC'C$ và $AM = AN$.*
2) *Cho đường tròn $(O; R)$, đường kính $BC = 2R$ và điểm $A$ di động trên đường tròn đó (với $A$ khác $B$ và $A$ khác $C$). Kẻ đường cao $AH = h$ của $\triangle ABC$ và bán kính $OK$ vuông góc với $BC$ ($K$ khác phía đối với $A$, có bờ là $BC$).*
a) *Tìm độ dài $h$ để diện tích của $\triangle AHK$ đạt giá trị lớn nhất.*
b) *Chứng minh rằng khi $A$ di chuyển trên đường tròn $(O; R)$ thì tổng $AH^2 + HK^2$ luôn không đổi.*
c) *Tính số đo góc $\widehat{ABC}$ của $\triangle ABC$ khi $5AH^2 = 3HK^2$.*

**Lời giải.**

1) Xét tam giác $AB'B$ và tam giác $AC'C$ có: góc $A$ chung, $\widehat{B'} = \widehat{C'} = 90^\circ$. Suy ra tam giác $AB'B$ đồng dạng với tam giác $AC'C$ (g.g).

Xét $\triangle AMC$ vuông tại $M$ với đường cao $MB'$ có: $AM^2 = AB' \cdot AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Bài 4.1 đề thi HSG Toán 9 TP. Quảng Ngãi 2023–2024">
</figure>

Xét $\triangle ANB$ vuông tại $N$ với đường cao $NC'$ có: $AN^2 = AC' \cdot AB$.

Do $\triangle AB'B \sim \triangle AC'C$ nên ta có $AB' \cdot AC = AC' \cdot AB$. Do đó $AM = AN$.

2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Bài 4.2 đề thi HSG Toán 9 TP. Quảng Ngãi 2023–2024">
</figure>

a) Ta có $OK \perp BC,\ AH \perp BC \Rightarrow AH \parallel OK$. Suy ra $S_{AHO} = S_{AHK}$. Mà $\triangle AOH$ vuông tại $H$ nên:
$$AH^2 + HO^2 = OA^2 \Rightarrow HO^2 = R^2 - h^2 \Rightarrow OH = \sqrt{R^2 - h^2}.$$

Lại có $S_{AHO} = \dfrac{1}{2} AH \cdot OH = \dfrac{1}{2} h\sqrt{R^2 - h^2}$, nên $S_{AHK} = \dfrac{1}{2} h\sqrt{R^2 - h^2}$.

Áp dụng BĐT Cauchy cho hai số dương $h$ và $\sqrt{R^2 - h^2}$ ta có:
$$S_{AHK} = \frac{1}{2} h\sqrt{R^2 - h^2} \le \frac{1}{2} \cdot \frac{h^2 + R^2 - h^2}{2} = \frac{1}{4} R^2 \text{ (không đổi).}$$

Dấu "=" xảy ra khi và chỉ khi $\begin{cases} h > 0 \\ h^2 = R^2 - h^2 \end{cases} \iff h = \dfrac{\sqrt{2} }{2} R$.

Vậy diện tích tam giác $AHK$ đạt giá trị lớn nhất là $\dfrac{R^2}{4}$ khi $h = \dfrac{\sqrt{2} }{2} R$.

b) Ta có $\triangle OHK$ vuông tại $O$. Suy ra $HK^2 = R^2 + OH^2$, mà $AH^2 = R^2 - OH^2$ do đó:
$$AH^2 + HK^2 = R^2 + OH^2 + R^2 - OH^2 = 2R^2 \text{ (không đổi).}$$

c) Ta có $KH^2 = \dfrac{5}{3} AH^2$, mà $AH^2 + HK^2 = 2R^2 \Rightarrow AH^2 + \dfrac{5}{3} AH^2 = 2R^2$, suy ra:
$$AH^2 = 2R^2 : \frac{8}{3} \Rightarrow AH = \frac{R\sqrt{3} }{2}.$$

Vì $\triangle OHA$ vuông tại $H$ nên ta có $AH = \dfrac{R\sqrt{3} }{2} = \dfrac{OA\sqrt{3} }{2}$. Suy ra $\triangle OHA$ là nửa tam giác đều với $\widehat{AOH} = 60^\circ$.
- Nếu $H$ thuộc đoạn $OB$, mà $\triangle OAB$ cân tại $O$ có $\widehat{AOB} = 60^\circ$, do đó $\triangle OAB$ là tam giác đều, nên $\widehat{ABC} = 60^\circ$.
- Nếu $H$ thuộc đoạn $OC$, suy ra $\widehat{ACB} = 60^\circ \Rightarrow \widehat{ABC} = 90^\circ - \widehat{ACB} = 30^\circ$.

Vậy $\widehat{ABC} = 60^\circ$ hoặc $\widehat{ABC} = 30^\circ$.

**Bài 5.** *Tại một góc khu vườn hình chữ nhật, có một cây ăn trái ở vị trí $M$, khoảng cách từ cây đến hai cạnh lần lượt là $5$ mét và $12$ mét. Người ta làm hàng rào ngăn cách để làm khu chăn nuôi (phần tô đậm), hàng rào là đoạn thẳng đi qua cây ăn trái và hai đầu đoạn thẳng ở hai cạnh của khu vườn. Hỏi diện tích nhỏ nhất có thể làm khu chăn nuôi là bao nhiêu?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-02-3.svg' | relative_url }}" alt="Hình vẽ đề Bài 5 khu vườn hình chữ nhật">
</figure>

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-02-4.svg' | relative_url }}" alt="Hình vẽ lời giải Bài 5 khu vườn hình chữ nhật">
</figure>

Đặt $CK = x$ ($x > 0$). $\triangle MKC$ và $\triangle BHM$ đồng dạng nên:
$$\frac{CK}{MH} = \frac{MK}{BH} \iff \frac{x}{5} = \frac{12}{BH} \iff BH = \frac{60}{x}.$$

Vậy $AC = x + 5$ (mét) và $AB = \dfrac{60}{x} + 12$ (mét). Diện tích của khu chăn nuôi là:
$$S_{ABC} = \frac{1}{2} AC \cdot AB = \frac{1}{2} (x + 5) \cdot \left(\frac{60}{x} + 12\right) = \frac{1}{2}\left(60 + 12x + \frac{300}{x} + 60\right) = 6x + \frac{150}{x} + 60.$$

Ta có $6x + \dfrac{150}{x} \ge 2\sqrt{6x \cdot \dfrac{150}{x} } = 60$ (BĐT Cauchy).

Dấu "=" xảy ra khi $6x = \dfrac{150}{x} \iff x^2 = 25 \iff x = 5$.

Do đó $S_{ABC} = 6x + \dfrac{150}{x} + 60 \ge 60 + 60 = 120$.

Suy ra diện tích nhỏ nhất có thể làm khu chăn nuôi là $120\ (\text{m}^2)$ đạt được khi $x = 5\text{ m}$.
