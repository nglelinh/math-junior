---
layout: thtt_article
title: "Sử dụng tỉ số lượng giác để chứng minh bất đẳng thức và tìm cực trị"
slug: 01-su-dung-ti-so-luong-giac-de-chung-minh-bat-dang-thuc-va-tim-cuc-tri
section: "Dành cho Trung học Cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Ranh, Khánh Hòa)"
issue: 513
month: "03"
year: 2020
magazine_pages: "1–3"
pages: [3, 4, 5]
lang: vi
permalink: /thtt/513/01-su-dung-ti-so-luong-giac-de-chung-minh-bat-dang-thuc-va-tim-cuc-tri/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

## 1. Kiến thức cần nhớ

Với $0^\circ < a < 90^\circ$ thì:

- $0 < \sin a < 1$, $0 < \cos a < 1$.
- $\tan a = \dfrac{\sin a}{\cos a}$; $\cot a = \dfrac{\cos a}{\sin a}$; $\tan a \cdot \cot a = 1$.
- $\sin^2 a + \cos^2 a = 1$.
- $\sin a = \cos(90^\circ - a)$; $\sin 60^\circ = \cos 30^\circ = \dfrac{\sqrt{3}}{2}$.
- $\sin 30^\circ = \cos 60^\circ = \dfrac{1}{2}$; $\sin 45^\circ = \cos 45^\circ = \dfrac{\sqrt{2}}{2}$.
- $\sin a \cdot \cos a \le \dfrac{\sin^2 a + \cos^2 a}{2} = \dfrac{1}{2}$.

## 2. Một số bài toán

**Bài toán 1.** *Cho $0 < x, y < 1$. Chứng minh rằng:*

$$x + y + x\sqrt{1 - y^2} + y\sqrt{1 - x^2} \le \frac{3\sqrt{3}}{2}.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Vì $0 < x, y < 1$ nên có thể đặt $x = \sin a$, $y = \sin b$ (với $0 < a, b < 90^\circ$). Từ đó

$$\begin{aligned}
P &= x + y + x\sqrt{1 - y^2} + y\sqrt{1 - x^2} \\
  &= \sin a + \sin b + \sin a \cos b + \sin b \cos a \\
\Rightarrow \sqrt{3}P &= 2 \cdot \frac{\sqrt{3}}{2}\sin a + 2 \cdot \frac{\sqrt{3}}{2}\sin b + \sin a(\sqrt{3}\cos b) + \sin b(\sqrt{3}\cos a) \\
  &\le \left(\frac{3}{4} + \sin^2 a\right) + \left(\frac{3}{4} + \sin^2 b\right) + \frac{1}{2}(\sin^2 a + 3\cos^2 b) + \frac{1}{2}(\sin^2 b + 3\cos^2 a) \\
  &= \frac{3}{2} + \frac{3}{2}(\sin^2 a + \cos^2 a) + \frac{3}{2}(\sin^2 b + \cos^2 b) \\
  &= \frac{3}{2} + \frac{3}{2} + \frac{3}{2} = \frac{9}{2} \Rightarrow P \le \frac{3\sqrt{3}}{2}.
\end{aligned}$$

Đẳng thức xảy ra

$$\Leftrightarrow \begin{cases} \sin a = \sin b = \dfrac{\sqrt{3}}{2} \\ \sin a = \sqrt{3}\cos b \\ \sin b = \sqrt{3}\cos a \end{cases} \Leftrightarrow a = b = 60^\circ \Leftrightarrow x = y = \frac{\sqrt{3}}{2}.$$

**Bài toán 2.** *Cho $0 < x < 2$ và $0 \le y \le 3$ thỏa mãn $\sqrt{\sqrt{3}x} + \sqrt{y(3 - y)} = x \ (*)$. Tìm giá trị lớn nhất của biểu thức $A = 6\sqrt{4 - x^2} + 3x^2 + 4y - \dfrac{2}{3}y^2$.*

**Lời giải.** Từ $0 < x < 2$, ta có thể đặt $x = 2\sin a$ (với $0 < a < 90^\circ$). Từ đó

$$\begin{aligned}
A &= 6\sqrt{4(1 - \sin^2 a)} + 12\sin^2 a + 4y - \frac{2}{3}y^2 \\
  &= 12\cos a + 12(1 - \cos^2 a) - \frac{2}{3}(y - 3)^2 + 6 \\
  &= -12\left(\cos^2 a - \cos a + \frac{1}{4}\right) - \frac{2}{3}(y - 3)^2 + 21 \\
  &= -12\left(\cos a - \frac{1}{2}\right)^2 - \frac{2}{3}(y - 3)^2 + 21 \le 21.
\end{aligned}$$

Đẳng thức xảy ra

$$\Leftrightarrow \begin{cases} \cos a = \dfrac{1}{2} \\ y = 3 \end{cases} \Leftrightarrow \begin{cases} a = 60^\circ \\ y = 3 \end{cases} \Leftrightarrow \begin{cases} x = 2\sin 60^\circ \\ y = 3 \end{cases} \Leftrightarrow \begin{cases} x = \sqrt{3} \\ y = 3 \end{cases}$$

thỏa mãn điều kiện của $x, y$ và $(*)$.

Vậy giá trị lớn nhất của $A$ là $21$ tại $x = \sqrt{3}$, $y = 3$.

**Bài toán 3.** *Cho $x, y > 0$ thỏa mãn $x + y = 1$. Chứng minh rằng $\dfrac{x}{\sqrt{1 - x}} + \dfrac{y}{\sqrt{1 - y}} \ge \sqrt{2}$.*

**Lời giải.** Từ $x, y > 0$ và $x + y = 1$, ta có thể đặt $\sin^2 a = x$, $\cos^2 a = y$ (với $0 < a < 90^\circ$). Khi đó:

$$\begin{aligned}
S &= \frac{x}{\sqrt{1 - x}} + \frac{y}{\sqrt{1 - y}} = \frac{\sin^2 a}{\cos a} + \frac{\cos^2 a}{\sin a} \\
  &= \frac{1 - \cos^2 a}{\cos a} + \frac{1 - \sin^2 a}{\sin a} = \left(\frac{1}{\sin a} + \frac{1}{\cos a}\right) - (\sin a + \cos a).
\end{aligned}$$

Ta có: $\sin a + \cos a \le \sqrt{2(\sin^2 a + \cos^2 a)} = \sqrt{2}$;

$$(\sin a + \cos a)\left(\frac{1}{\sin a} + \frac{1}{\cos a}\right) \ge 4 \Rightarrow \frac{1}{\sin a} + \frac{1}{\cos a} \ge \frac{4}{\sqrt{2}} = 2\sqrt{2}.$$

Do đó: $S \ge 2\sqrt{2} - \sqrt{2} = \sqrt{2}$. Đẳng thức xảy ra $\Leftrightarrow \sin a = \cos a \Leftrightarrow x = y = \dfrac{1}{2}$.

**Bài toán 4.** *Cho $\sqrt{x(1 - y)} + \sqrt{y(1 - x)} = 1 \ (0 < x, y < 1)$. Tìm giá trị nhỏ nhất của $A = x^2\sqrt{x} + xy(\sqrt{x} + \sqrt{y}) + y^2\sqrt{y}$.*

**Lời giải.** Ta có:

$$\begin{aligned}
1 &= \left(\sqrt{x}\cdot\sqrt{1 - y} + \sqrt{y}\cdot\sqrt{1 - x}\right)^2 \le (x + y)(1 - y + 1 - x) \\
  &\Rightarrow (x + y)^2 - 2(x + y) + 1 \le 0 \Leftrightarrow (x + y - 1)^2 \le 0 \Rightarrow x + y = 1.
\end{aligned}$$

Đặt $\sin^2 a = x$, $\cos^2 a = y$ (với $0 < a < 90^\circ$). Khi đó

$$\begin{aligned}
A &= \sin^5 a + \sin^2 a \cos^2 a(\sin a + \cos a) + \cos^5 a \\
  &= \sin^3 a(\sin^2 a + \cos^2 a) + \cos^3 a(\sin^2 a + \cos^2 a) = \sin^3 a + \cos^3 a.
\end{aligned}$$

Ta có: $\sin a + \cos a \le \sqrt{2(\sin^2 a + \cos^2 a)} = \sqrt{2}$;

$$\sin a \cos a \le \frac{1}{2}(\sin^2 a + \cos^2 a) = \frac{1}{2} \Rightarrow 2\sin^2 a \cos^2 a \le \sin a \cos a;$$

$$\begin{aligned}
1 &= (\sin^2 a + \cos^2 a)^2 = \sin^4 a + 2\sin^2 a \cos^2 a + \cos^4 a \\
  &\le \sin^4 a + \sin a \cos a + \cos^4 a \\
  &= \sin^4 a + \sin a \cos a(\sin^2 a + \cos^2 a) + \cos^4 a \\
  &= \sin^3 a(\sin a + \cos a) + \cos^3 a(\sin a + \cos a) = (\sin a + \cos a)(\sin^3 a + \cos^3 a) \\
&\Rightarrow A = \sin^3 a + \cos^3 a \ge \frac{1}{\sqrt{2}}.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow \sin a = \cos a \Leftrightarrow x = y = \dfrac{1}{2}$.

Vậy giá trị nhỏ nhất của $A$ bằng $\dfrac{1}{\sqrt{2}}$ tại $x = y = \dfrac{1}{2}$.

**Bài toán 5.** *Cho $0 < x, y < 1$ và $x\sqrt{1 - y^2} + y\sqrt{1 - x^2} = 1$. Chứng minh rằng:*

$$x\sqrt{1 - x^2} + y\sqrt{1 - y^2} \le 1.$$

**Lời giải.** Ta có:

$$\begin{aligned}
1 &= \left(x\sqrt{1 - y^2} + y\sqrt{1 - x^2}\right)^2 \le (x^2 + y^2)(1 - y^2 + 1 - x^2) \\
  &= 2(x^2 + y^2) - (x^2 + y^2)^2 \Rightarrow (x^2 + y^2 - 1)^2 \le 0 \Rightarrow x^2 + y^2 = 1.
\end{aligned}$$

Đặt $x = \sin a$, $y = \cos a$ (với $0 < a < 90^\circ$). Khi đó:

$$x\sqrt{1 - x^2} + y\sqrt{1 - y^2} = \sin a \cos a + \cos a \sin a = 2\sin a \cos a \le \sin^2 a + \cos^2 a = 1.$$

Đẳng thức xảy ra $\Leftrightarrow \sin a = \cos a \Leftrightarrow x = y = \dfrac{\sqrt{2}}{2}$.

**Bài toán 6.** *Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Tìm giá trị nhỏ nhất của biểu thức*

$$X = \frac{BC}{BA} + \frac{CA}{CH} + \frac{BC}{AH}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/figures/fig-01-bai6.svg' | relative_url }}" alt="Tam giác ABC vuông tại A, đường cao AH">
</figure>

**Lời giải.** Ta có:

$$\begin{aligned}
X &= \frac{BC}{BA} + \frac{AC}{CH} + \frac{AC}{AH} \cdot \frac{BC}{AC} \\
  &= \frac{1}{\sin C} + \frac{1}{\cos C} + \frac{1}{\sin C} \cdot \frac{1}{\cos C} = \frac{\cos C + \sin C + 1}{\sin C \cos C}.
\end{aligned}$$

$$\begin{aligned}
2\sin C \cos C &= (\sin C + \cos C)^2 - (\sin^2 C + \cos^2 C) \\
  &= (\sin C + \cos C)^2 - 1 = (\sin C + \cos C + 1)(\sin C + \cos C - 1).
\end{aligned}$$

Do đó: $X = \dfrac{\sin C + \cos C + 1}{\sin C \cos C} = \dfrac{2}{\sin C + \cos C - 1}$.

$(\sin C + \cos C)^2 \le 2(\sin^2 C + \cos^2 C) = 2 \Rightarrow 0 < \sin C + \cos C \le \sqrt{2} \Rightarrow X \ge \dfrac{2}{\sqrt{2} - 1} = 2(\sqrt{2} + 1)$.

Đẳng thức xảy ra khi $\sin C = \cos C \Leftrightarrow \widehat{C} = 45^\circ \Leftrightarrow AB = AC$. Vậy giá trị nhỏ nhất của $X$ là $2(\sqrt{2} + 1)$ khi tam giác $ABC$ vuông cân tại $A$.

**Bài toán 7.** *Cho hình thang $ABCD$ vuông tại $A$ và $B$, $E$ là điểm cố định trên cạnh $AB$ ($E \ne A, E \ne B$), $M$ và $N$ lần lượt thay đổi trên tia $AD$ và $BC$ sao cho $\widehat{MEN} = 90^\circ$. Tìm vị trí của điểm $M$ trên $AD$ và điểm $N$ trên $BC$ sao cho diện tích tam giác $MEN$ nhỏ nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/figures/fig-01-bai7.svg' | relative_url }}" alt="Hình thang vuông ABCD với tam giác vuông MEN">
</figure>

**Lời giải.** Đặt $\widehat{MEA} = \widehat{ENB} = \alpha$ (do cùng phụ với $\widehat{NEB}$).

$$S_{MEN} = \frac{1}{2}EM \cdot EN = \frac{1}{2} \cdot \frac{EA}{\cos \alpha} \cdot \frac{EB}{\sin \alpha} \ge \frac{EA \cdot EB}{\sin^2 \alpha + \cos^2 \alpha} = EA \cdot EB.$$

Đẳng thức xảy ra $\Leftrightarrow \sin \alpha = \cos \alpha \Leftrightarrow \alpha = 45^\circ \Leftrightarrow AM = AE$ và $BN = BE$. Vậy giá trị nhỏ nhất của $S_{MEN}$ bằng $EA \cdot EB$ khi $AM = AE$ và $BN = BE$.

**Bài toán 8.** *Cho hình vuông $ABCD$ cạnh $a$, điểm $M$ di động trên tia $BC$ ($M \ne B$). Hai tia $AM$ và $DC$ cắt nhau tại $N$. Xác định vị trí của điểm $M$ để $AM \cdot AN$ nhỏ nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/figures/fig-01-bai8.svg' | relative_url }}" alt="Hình vuông ABCD với cát tuyến AMN">
</figure>

**Lời giải.** Đặt $\widehat{BAM} = \widehat{AND} = \alpha$ ($AB \parallel DC$). Khi đó:

$$AM \cdot AN = \frac{AB}{\cos \alpha} \cdot \frac{AD}{\sin \alpha} \ge \frac{a^2}{\frac{1}{2}(\sin^2 \alpha + \cos^2 \alpha)} = 2a^2.$$

Đẳng thức xảy ra $\Leftrightarrow \sin \alpha = \cos \alpha \Leftrightarrow \alpha = 45^\circ \Leftrightarrow M \equiv N \equiv C$. Vậy $AM \cdot AN$ nhỏ nhất bằng $2a^2$ khi $M \equiv C$.

**Bài toán 9.** *Xét tam giác $ABC$ cân tại $A$ thay đổi, nội tiếp đường tròn $(O; R)$ cho trước. Kẻ $BH \perp AC$ tại $H$. Chứng minh rằng $BH \le \dfrac{8R\sqrt{3}}{9}$. Khi nào đẳng thức xảy ra?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/figures/fig-01-bai9.svg' | relative_url }}" alt="Tam giác cân ABC nội tiếp đường tròn (O; R), đường kính AD, đường cao BH">
</figure>

**Lời giải.** Kẻ đường kính $AD$ thì do $AB = AC$ nên $AD \perp BC$ tại $I$, $IB = IC$ và $\widehat{IAC} = \dfrac{\widehat{BAC}}{2} = \alpha$,

$$\begin{aligned}
BH &= BC \cdot \sin\widehat{BCH} = 2IC \cdot \cos\alpha \\
   &= 2AC \cdot \sin\alpha \cos\alpha \\
   &= 2AD \cdot \cos\alpha \sin\alpha \cos\alpha \\
   &= 4R \cos^2\alpha \sin\alpha.
\end{aligned}$$

Mặt khác

$$1 = \sin^2\alpha + \cos^2\alpha = \sin^2\alpha + \frac{1}{2}\cos^2\alpha + \frac{1}{2}\cos^2\alpha \ge 3\sqrt[3]{\frac{1}{4}\sin^2\alpha \cos^4\alpha}$$

$\Rightarrow \sin\alpha \cos^2\alpha \le \dfrac{2\sqrt{3}}{9}$, từ đó $BH \le \dfrac{8R\sqrt{3}}{9}$. Đẳng thức xảy ra khi $\sin\alpha = \dfrac{\sqrt{2}}{2}\cos\alpha$ hay $\tan\dfrac{\widehat{BAC}}{2} = \dfrac{\sqrt{2}}{2}$.

## Bài tập tự luyện

1. Cho $x > 0, y > 0$ và $x + y = 1$. Chứng minh rằng $8(x^4 + y^4) + \dfrac{1}{xy} \ge 5$.
2. Cho tam giác $ABC$ vuông tại $A$. Chứng minh rằng:
   a) $\dfrac{3AB + 4AC}{BC} \le 5$;
   b) $\dfrac{AB^4 + AC^4}{AB \cdot AC \cdot BC^2} \ge 1$;
   c) $\left(\dfrac{AB^2}{BC^2} + \dfrac{BC^2}{AB^2}\right)^2 + \left(\dfrac{AC^2}{BC^2} + \dfrac{BC^2}{AC^2}\right)^2 \ge \dfrac{25}{2}$;
   d) $\dfrac{AB^8 + AC^8}{BC^8} + \dfrac{BC^{16}}{AB^8 \cdot AC^8} - \dfrac{AB^8 \cdot AC^8}{BC^{16}} \ge \dfrac{65567}{256}$.
3. Cho biết, kiến thức được mở rộng với $0^\circ \le \alpha \le 90^\circ$ thì $0 \le \sin\alpha \le 1$, $0 \le \cos\alpha \le 1$, $0 = \sin 0^\circ = \cos 90^\circ$, $\sin 90^\circ = \cos 0^\circ = 1$. Hãy tìm giá trị lớn nhất của $A = 4x + y^2 + 2\sqrt{4 - y^2}$ với $0 \le x \le 1$, $0 \le y \le 2$ và $2\sqrt{1 - x} + \sqrt{4 - 2} + \sqrt{x} = y$. *(Chú thích bản in: $\sqrt{4 - 2}$ có thể là $\sqrt{4 - y^2}$).*
4. Cho tam giác $ABC$ có $\widehat{BAC} = 120^\circ$, $AB = c$, $AC = b$, đường cao $AH$. Chứng minh rằng $b \cdot HB + c \cdot HC \le \sqrt{3}bc$.
