---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh lớp 10 chuyên Trường THPT Lê Hồng Phong TP Hồ Chí Minh năm học 2005–2006 môn Toán"
slug: "05-huong-dan-giai-de-thi-lop-10-chuyen-le-hong-phong-2005-2006"
section: "Hướng dẫn giải đề thi"
author: "Nguyễn Đức Tấn"
issue: 340
month: "10"
year: 2005
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/340/05-huong-dan-giai-de-thi-lop-10-chuyen-le-hong-phong-2005-2006/
---

*(Đề thi đã đăng trên THTT số 339, tháng 9/2005)*

## Vòng I

**Câu 1.**

a) Ta có biệt thức $\Delta' = (3 - 2m)^2 - 4(m^2 - 3m + 2) = 1 > 0$, nên PT đã cho có hai nghiệm phân biệt $x_1, x_2$ với mọi giá trị của tham số $m$.

b) Theo công thức Vi-ét:

$$x_1 x_2 = \frac{m^2 - 3m + 2}{4} = \frac{1}{4}\left(m - \frac{3}{2}\right)^2 - \frac{1}{16} \ge -\frac{1}{16}.$$

Đẳng thức xảy ra khi và chỉ khi $m = \dfrac{3}{2}$. Vậy giá trị nhỏ nhất của $x_1 x_2$ là $-\dfrac{1}{16}$ đạt được khi $m = \dfrac{3}{2}$.

**Câu 2.**

a) Hệ đã cho tương đương với $\begin{cases} (x + y)^2 = 4xy + 4 \\ x + y = 6 \end{cases} \Leftrightarrow \begin{cases} x + y = 6 \\ xy = 8. \end{cases}$ Giải hệ này ta được hai nghiệm $(x, y)$ là $(4, 2)$ và $(2, 4)$.

b) Điều kiện $x \ne -5$. Khi đó:

$$x^2 + \frac{25x^2}{(x + 5)^2} = 11 \Leftrightarrow \left(x - \frac{5x}{x + 5}\right)^2 + 10\left(\frac{x^2}{x + 5}\right) = 11 \Leftrightarrow \left(\frac{x^2}{x + 5}\right)^2 + 10\left(\frac{x^2}{x + 5}\right) = 11.$$

Đặt $y = \dfrac{x^2}{x + 5}$ $(1)$, PT trở thành $y^2 + 10y - 11 = 0 \Rightarrow y_1 = 1, y_2 = -11$.

- Với $y = -11$: $(1)$ vô nghiệm.
- Với $y = 1$: $x^2 - x - 5 = 0 \Leftrightarrow x_{1,2} = \dfrac{1 \pm \sqrt{21}}{2}$ (thử lại đều thỏa mãn).

**Câu 3.**

a) Áp dụng BĐT Cô-si cho hai số dương:

$$\sqrt{\frac{c(a - c)}{ab}} + \sqrt{\frac{c(b - c)}{ab}} = \sqrt{\frac{c}{b}\left(\frac{a - c}{a}\right)} + \sqrt{\frac{c}{a}\left(\frac{b - c}{b}\right)} \le \frac{1}{2}\left(\frac{c}{b} + \frac{a - c}{a}\right) + \frac{1}{2}\left(\frac{c}{a} + \frac{b - c}{b}\right) = 1 \Rightarrow \text{đpcm}.$$

Đẳng thức xảy ra khi và chỉ khi $a = \dfrac{bc}{b - c}$.

b) Áp dụng BĐT Cô-si cho hai số dương:

$$2\sqrt{\sqrt{a}\cdot\sqrt{b}} \le \sqrt{a} + \sqrt{b} \Rightarrow 2\sqrt{\sqrt{a}\cdot\sqrt{b}} \cdot \frac{\sqrt{\sqrt{a}\cdot\sqrt{b}}}{\sqrt{a} + \sqrt{b}} \le (\sqrt{a} + \sqrt{b}) \cdot \frac{\sqrt{\sqrt{a}\cdot\sqrt{b}}}{\sqrt{a} + \sqrt{b}} \Rightarrow \frac{2\sqrt{ab}}{\sqrt{a} + \sqrt{b}} \le \sqrt[4]{ab}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b$.

**Câu 4.** Gọi số chính phương có 4 chữ số cần tìm là $\overline{abcd} = n^2$ ($a \ne 0, n \in \mathbb{N}^*, n < 100$). Khi tăng mỗi chữ số thêm $1$ ta được $\overline{(a+1)(b+1)(c+1)(d+1)} = m^2$ ($m \in \mathbb{N}^*, m < 100, 2 \le m + n < 200$). Xét hiệu:

$$m^2 - n^2 = 1111 \Leftrightarrow (m - n)(m + n) = 1111 = 1 \cdot 1111 = 11 \cdot 101.$$

Chỉ xảy ra $m - n = 11$ và $m + n = 101$, suy ra $m = 56, n = 45$. Vậy $\overline{abcd} = 45^2 = 2025$ (và $2025 + 1111 = 3136 = 56^2$).

**Câu 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/lhp-cau-5.svg' | relative_url }}" alt="Hình vẽ lời giải Câu 5 đề thi Lê Hồng Phong 2005–2006">
  <figcaption>Hình vẽ Câu 5</figcaption>
</figure>

a) Dựng tia tiếp tuyến $Cx$ với đường tròn $(O)$, khi đó $\widehat{BAC} = \widehat{BCx}$ (cùng chắn cung $BmC$). Mặt khác $\widehat{BAC} = \widehat{MNC}$ (cùng bù với $\widehat{MNB}$) suy ra $\widehat{MNC} = \widehat{BCx}$, từ đó $MN \parallel Cx$. Vì $Cx \perp OC$ nên $MN \perp OC$.

b) Ta thấy $\triangle CMN \sim \triangle CBA \Rightarrow \dfrac{MN}{AB} = \dfrac{CN}{AC} = \dfrac{1}{\sqrt{2}}$ (vì $\triangle ANC$ vuông cân tại $N$) $\Rightarrow MN = \dfrac{AB}{\sqrt{2}}$.

**Câu 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/lhp-cau-6.svg' | relative_url }}" alt="Hình vẽ lời giải Câu 6 đề thi Lê Hồng Phong 2005–2006">
  <figcaption>Hình vẽ Câu 6</figcaption>
</figure>

a) Bốn điểm $A, H, M, K$ cùng nằm trên đường tròn đường kính $AM$. Ta có các góc nội tiếp bằng nhau: $\widehat{MBC} = \widehat{MAC} = \widehat{MHK}$, $\widehat{MCB} = \widehat{MAB} = \widehat{MKH}$, nên $\triangle MBC \sim \triangle MHK$.

b) Từ $\triangle MBC \sim \triangle MHK$ suy ra $\dfrac{BC}{HK} = \dfrac{MB}{MH} \ge 1$ (do $MB \ge MH$), hay $HK \le BC$. Đẳng thức xảy ra khi và chỉ khi $H \equiv B \Leftrightarrow \widehat{ABM} = 90^\circ \Leftrightarrow AM$ là đường kính của $(O)$. Vậy $HK$ lớn nhất khi $M$ đối xứng với $A$ qua $O$.

## Vòng II

**Câu 7.**

a) Giả sử $x_0$ là nghiệm chung của hai PT: $x_0^2 + x_0 + m = 0$ $(1)$ và $x_0^2 + mx_0 + 1 = 0$. Trừ vế theo vế được $(1 - m)(x_0 - 1) = 0$.

- Với $m = 1$: cả hai PT là $x^2 + x + 1 = 0$, vô nghiệm.
- Với $x_0 = 1$: từ $(1)$ có $m = -2$; khi đó PT thứ nhất có nghiệm $1$ và $-2$, PT thứ hai có nghiệm kép $1$. Kết luận $m = -2$.

b) Ta có biệt thức:

$$\Delta = (b^2 + c^2 - a^2)^2 - 4b^2 c^2 = \left[(b + c)^2 - a^2\right]\left[(b - c)^2 - a^2\right] = (b + c + a)(b + c - a)(b - c + a)(b - c - a) < 0$$

(do $a, b, c$ là ba cạnh của một tam giác) $\Rightarrow$ PT vô nghiệm.

**Câu 8.**

a) Hệ tương đương với $\begin{cases} (x - y)(x^2 + xy + y^2 - 3) = 0 \\ x + y = -1. \end{cases}$ Tách thành hai hệ:

- Hệ (I): $x - y = 0, x + y = -1 \Rightarrow (x, y) = \left(-\dfrac{1}{2}, -\dfrac{1}{2}\right)$.
- Hệ (II): $x^2 + xy + y^2 - 3 = 0, y = -1 - x \Rightarrow x^2 + x - 2 = 0 \Rightarrow (x, y) \in \{(1, -2); (-2, 1)\}$.

b) Nhận thấy $x = 0$ không phải nghiệm. Chia tử và mẫu mỗi phân thức cho $x$:

$$\frac{2}{3x + \dfrac{2}{x} - 5} + \frac{13}{3x + \dfrac{2}{x} + 1} = 6.$$

Đặt $y = 3x + \dfrac{2}{x} - 5$, ta có $\dfrac{2}{y} + \dfrac{13}{y + 6} = 6 \Leftrightarrow 2y^2 + 7y - 4 = 0 \Leftrightarrow y_1 = \dfrac{1}{2}, y_2 = -4$.

- Với $y = \dfrac{1}{2}$: $6x^2 - 11x + 4 = 0 \Leftrightarrow x_1 = \dfrac{4}{3}, x_2 = \dfrac{1}{2}$.
- Với $y = -4$: $3x^2 - x + 2 = 0$ (vô nghiệm).

**Câu 9.**

a) $2(a^4 + b^4) \ge ab^3 + a^3b + 2a^2b^2 \Leftrightarrow 4(a^4 + b^4) \ge 2ab^3 + 2a^3b + 4a^2b^2 \Leftrightarrow (b^2 - ab)^2 + (a^2 - ab)^2 + 3(a^2 - b^2)^2 \ge 0$ (luôn đúng).

b) Với $a > b > 0$, bình phương hai vế dương:

$$\sqrt{a^2 - b^2} + \sqrt{2ab - b^2} > a \Leftrightarrow (a^2 - b^2) + (2ab - b^2) + 2\sqrt{(a^2 - b^2)(2ab - b^2)} > a^2$$

$$\Leftrightarrow 2b(a - b) + 2\sqrt{(a^2 - b^2)(2ab - b^2)} > 0 \quad \text{(luôn đúng)}.$$

**Câu 10.** Gọi số cần tìm là $\overline{ab}$ ($a, b \ne 0$). Từ $\overline{ab} = m \cdot ab \Rightarrow 10a + b = mab \Rightarrow b = a(mb - 10) \Rightarrow b \vdots a$. Đặt $b = na$ ($n \le 9$). Ta có $na = a(mna - 10) \Leftrightarrow n(ma - 1) = 10 \Rightarrow n \in \{1, 2, 5\}$.

- $n = 1 \Rightarrow ma = 11 \Rightarrow a = b = 1$ (số $11$).
- $n = 2 \Rightarrow ma = 6 \Rightarrow a \in \{1, 2, 3\}$, tương ứng $b \in \{2, 4, 6\}$ (các số $12, 24, 36$).
- $n = 5 \Rightarrow ma = 3 \Rightarrow a = 1, b = 5$ (số $15$).

Thử lại được các số cần tìm là: $11, 12, 15, 24, 36$.

**Câu 11.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/lhp-cau-11.svg' | relative_url }}" alt="Hình vẽ lời giải Câu 11 đề thi Lê Hồng Phong 2005–2006">
  <figcaption>Hình vẽ Câu 11</figcaption>
</figure>

a) Ta có $\widehat{BAN} = \widehat{DNA}$ (so le trong) mà $\widehat{BAN} = \widehat{DAN}$ (gt) $\Rightarrow \widehat{DAN} = \widehat{DNA} \Rightarrow \triangle DAN$ cân tại $D \Rightarrow DN = AD = BC$. Nhận thấy $\triangle CMN$ cân tại $C$ nên $CM = CN$, kết hợp với $KM = KN$ dẫn đến $CK \perp MN$.

b) Xét $\triangle KBC$ và $\triangle KDN$ có $BC = DN, KC = KN, \widehat{KCB} = \widehat{KND} (= \widehat{KMC}) \Rightarrow \triangle KBC = \triangle KDN \Rightarrow \widehat{KBC} = \widehat{KDC}$, hay tứ giác $BKCD$ nội tiếp (đpcm).

**Câu 12.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/lhp-cau-12.svg' | relative_url }}" alt="Hình vẽ lời giải Câu 12 đề thi Lê Hồng Phong 2005–2006">
  <figcaption>Hình vẽ Câu 12</figcaption>
</figure>

Trên tia đối của tia $AC$ đặt $AB_1 = AB$, lúc đó $\widehat{BAC} = 2\widehat{BB_1C}$, mà $\widehat{BAC} = 2\widehat{ABC} \Rightarrow \widehat{BB_1C} = \widehat{ABC}$, suy ra $\triangle BB_1C \sim \triangle ABC$. Từ đó $\dfrac{B_1C}{BC} = \dfrac{BC}{AC}$ hay $BC^2 = AC(AB + AC)$.

*NGUYỄN ĐỨC TẤN (TP Hồ Chí Minh)*
