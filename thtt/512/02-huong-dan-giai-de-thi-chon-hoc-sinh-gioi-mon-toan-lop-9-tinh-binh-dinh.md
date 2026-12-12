---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi môn Toán lớp 9 tỉnh Bình Định năm học 2018 – 2019"
slug: 02-huong-dan-giai-de-thi-chon-hoc-sinh-gioi-mon-toan-lop-9-tinh-binh-dinh
section: "Hướng dẫn giải đề thi"
author: "Bùi Văn Chi (21/2 Lê Hồng Phong, TP. Quy Nhơn, Bình Định)"
issue: 512
month: "02"
year: 2020
magazine_pages: "4–7"
pages: [6, 7, 8, 9]
lang: vi
permalink: /thtt/512/02-huong-dan-giai-de-thi-chon-hoc-sinh-gioi-mon-toan-lop-9-tinh-binh-dinh/
---

**Bài 1.**
1) Ta có $x = \sqrt[3]{3 + 2\sqrt{2}} + \sqrt[3]{3 - 2\sqrt{2}} \Leftrightarrow x^3 = 6 + 3\sqrt[3]{9 - 8}\,x \Leftrightarrow x^3 = 6 + 3x$.

Tương tự $y = \sqrt[3]{17 + 12\sqrt{2}} + \sqrt[3]{17 - 12\sqrt{2}} \Leftrightarrow y^3 = 34 + 3\sqrt[3]{289 - 288}\,y \Leftrightarrow y^3 = 34 + 3y$.

Do đó $A = x^3 + y^3 - 3(x + y) = (6 + 3x) + (34 + 3y) - 3(x + y) = 40$. Vậy $A = 40$.

2) Kí hiệu PT $(x^2 + mx + n)(x^2 + nx + m) = 0$ (1). Ta có $\dfrac{1}{m} + \dfrac{1}{n} = \dfrac{1}{2} \Leftrightarrow 2(m + n) = mn$ ($m, n \ne 0$).

PT (1) tương đương với $x^2 + mx + n = 0$ (a) hoặc $x^2 + nx + m = 0$ (b). Với (a) ta có $\Delta_1 = m^2 - 4n$; với (b) ta có $\Delta_2 = n^2 - 4m$. Xét tổng:

$$\Delta_1 + \Delta_2 = (m^2 + n^2) - 4(m + n) = (m^2 + n^2) - 2mn = (m - n)^2 \ge 0.$$

Suy ra ít nhất một trong hai số $\Delta_1 \ge 0$ hoặc $\Delta_2 \ge 0$, do đó phương trình (1) luôn có nghiệm.

**Bài 2.**
1) ĐK: $x \ge 0$. Từ phương trình (1) ta có $(x^2 - 1) + y(x + 1) = 0 \Leftrightarrow (x + 1)(x - 1 + y) = 0 \Leftrightarrow x = -1$ (loại) hoặc $y = 1 - x$.

Thay $y = 1 - x$ vào PT (2): $\sqrt{x} - \sqrt[3]{1 - x} + 4x - 5 = 0 \Leftrightarrow \sqrt{x} - 1 + \sqrt[3]{x - 1} + 4(x - 1) = 0$ (3).

Đặt $t = \sqrt[6]{x}$ ($t \ge 0$) $\Leftrightarrow x = t^6$, PT (3) trở thành:

$$t^3 - 1 + \sqrt[3]{t^6 - 1} + 4(t^6 - 1) = 0 \Leftrightarrow \sqrt[3]{t^3 - 1}\left[\sqrt[3]{(t^3 - 1)^2} + \sqrt[3]{t^3 + 1} + 4(t^3 + 1)\sqrt[3]{(t^3 - 1)^2}\right] = 0.$$

Vì thừa số trong ngoặc vuông lớn hơn $0$ nên $\sqrt[3]{t^3 - 1} = 0 \Leftrightarrow t = 1 \Rightarrow x = 1, y = 0$. Vậy hệ có nghiệm duy nhất $(x; y) = (1; 0)$.

2) Biến đổi PT: $2xy^2 + x + y + 1 - x^2 - 2y^2 - xy = 0 \Leftrightarrow (x - 1)[y(2y - 1) - (x + 1)] + x = 0$ $(*)$.

Vì $x, y \in \mathbb{Z}$ nên từ $(*)$ suy ra $x \ne 1$ và $x \;\vdots\; (x - 1) \Rightarrow 1 \;\vdots\; (x - 1) \Leftrightarrow x - 1 \in \{-1; 1\} \Leftrightarrow x \in \{0; 2\}$.
- Với $x = 0$: $2y^2 - y - 1 = 0 \Leftrightarrow y = 1$ (chọn) hoặc $y = -\dfrac{1}{2}$ (loại).
- Với $x = 2$: $2y^2 - y - 1 = 0 \Leftrightarrow y = 1$ (chọn) hoặc $y = -\dfrac{1}{2}$ (loại).

Vậy PT có hai nghiệm nguyên: $(x = 0, y = 1)$ và $(x = 2, y = 1)$.

**Bài 3.**
1) Vì số điểm đã cho là hữu hạn nên tồn tại hai điểm $A, B$ có khoảng cách lớn nhất ($AB = \max$). Trong các điểm còn lại, gọi $C$ là điểm có khoảng cách đến $AB$ lớn nhất ($CH = \max$). Khi đó $\triangle ABC$ có diện tích lớn nhất và không lớn hơn $1$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-01-binh-dinh-b3.svg' | relative_url }}" alt="Tam giác DEF chia thành 4 tam giác bằng nhau diện tích không quá 1">
<figcaption>Hình vẽ Bài 3.1.</figcaption>
</figure>

Qua các đỉnh của $\triangle ABC$, vẽ các đường thẳng song song với các cạnh đối diện cắt nhau tại $D, E, F$. Khi đó $\triangle DEF$ được chia thành $4$ tam giác bằng nhau cùng có diện tích không lớn hơn $1$, và toàn bộ $8073$ điểm đều nằm trong hoặc trên cạnh $\triangle DEF$. Ta có $8073 : 4 = 2018$ (dư $1$) nên theo nguyên lý Dirichlet tồn tại $2019$ điểm nằm trong hoặc trên cạnh của một trong $4$ tam giác $EAB, ABC, DBC, FAC$.

2) Ta cần chứng minh $2a\sqrt{b^3 + 1} + 2b\sqrt{c^3 + 1} + 2c\sqrt{a^3 + 1} \le 10$ (1). Áp dụng BĐT Cauchy:

$$2\sqrt{b^3 + 1} = 2\sqrt{(b + 1)(b^2 - b + 1)} \le (b + 1) + (b^2 - b + 1) = b^2 + 2.$$

Tương tự cho hai số hạng còn lại, suy ra:

$$2a\sqrt{b^3 + 1} + 2b\sqrt{c^3 + 1} + 2c\sqrt{a^3 + 1} \le a(b^2 + 2) + b(c^2 + 2) + c(a^2 + 2) = ab^2 + bc^2 + ca^2 + 6.$$

Ta chỉ cần chứng minh $ab^2 + bc^2 + ca^2 \le 4$ (2). Không mất tính tổng quát giả sử $a = \max\{a, b, c\}$.
- Nếu $a \ge b \ge c \ge 0$: từ $a(c - b)(b - a) \ge 0$ suy ra $ab^2 + a^2c + bc^2 \le abc + a^2b + bc^2 \le b(a + c)^2 = 4b\left(\dfrac{a + c}{2}\right)^2 \le 4\left(\dfrac{a + b + c}{3}\right)^3 = 4$.
- Nếu $a \ge c \ge b \ge 0$: từ $b(a - c)(c - b) \ge 0$ suy ra $ab^2 + bc^2 + ca^2 \le c(a + b)^2 = 4c\left(\dfrac{a + b}{2}\right)^2 \le 4\left(\dfrac{a + b + c}{3}\right)^3 = 4$.

BĐT (2) được chứng minh, suy ra đpcm (dấu "$=$" không xảy ra).

**Bài 4.**
1)

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-02-binh-dinh-b4-1.svg' | relative_url }}" alt="Tam giác vuông cân ABC và các điểm D, M, N, P, H, I cho Bài 4.1">
<figcaption>Hình vẽ Bài 4.1.</figcaption>
</figure>

a) Vì $\triangle ABC$ vuông cân tại $A$ nên $AD$ là phân giác và đường cao, suy ra $APMN$ là hình vuông ($AN = AP = MN = MP$, $BN = CP$). Do đó $\triangle BDN = \triangle CDP$ (c.g.c) $\Rightarrow \widehat{BND} = \widehat{CPD}$ (1). Tứ giác $BNMD$ nội tiếp nên $\widehat{BND} = \widehat{BMD}$ (2). Gọi $O$ là tâm hình vuông $APMN$; vì $\widehat{NHP} = 90^\circ$ nên $A, P, H, M, N$ cùng thuộc đường tròn tâm $O$ đường kính $AM$, suy ra $\widehat{MHA} = 90^\circ$ hay $AH \perp MH$ $(*)$ và $\widehat{CPD} = \widehat{AMH}$ (3). Từ (1), (2), (3) suy ra $\widehat{BMD} = \widehat{AMH}$, kết hợp $\widehat{AMH} + \widehat{DMH} = 180^\circ$ suy ra $B, M, H$ thẳng hàng $(**)$. Từ $(*)$ và $(**)$ suy ra $AH \perp BH$.

b) Ta có $IB \parallel AD \perp BC \Rightarrow IB \perp BC$, suy ra $\widehat{IBA} = 45^\circ$, nên $BA$ là trung trực của $DI$, dẫn đến $\triangle NID$ cân tại $N$ $\Rightarrow \widehat{NID} = \widehat{NDI}$ (1). Lại có $MN \parallel ID \Rightarrow \widehat{MND} = \widehat{NDI}$ (2), $\triangle MND = \triangle MPD \Rightarrow \widehat{MND} = \widehat{MPD}$ (3), và $\widehat{MPD} = \widehat{MNH}$ (4). Suy ra $\widehat{NID} = \widehat{NDI} = \widehat{MND} = \widehat{MNH}$, do đó $\widehat{MNH} + \widehat{MND} + \widehat{IND} = 180^\circ$, tức $H, N, I$ thẳng hàng.

2)

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-03-binh-dinh-b4-2.svg' | relative_url }}" alt="Tam giác nhọn ABC nội tiếp (O) và đường kính AD cho Bài 4.2">
<figcaption>Hình vẽ Bài 4.2.</figcaption>
</figure>

Vẽ đường kính $AD$ của $(O)$. Kẻ $BE, CF \perp AD$. Đặt $AB = c, AC = b$. Ta có $HB = c \cos B$, $HC = b \cos C \Rightarrow \dfrac{HB}{HC} = \dfrac{c \cos B}{b \cos C}$ (1).

Vì $BE \parallel CF$ nên $\dfrac{MB}{MC} = \dfrac{BE}{CF}$ (2). Ta có $\widehat{ABE} = \widehat{ADB} = \widehat{ACB}$ và $\widehat{ACF} = \widehat{ABC}$, suy ra $BE = c \cos C$, $CF = b \cos B \Rightarrow \dfrac{BE}{CF} = \dfrac{c \cos C}{b \cos B}$ (3).

Từ (1), (2), (3) và BĐT Cauchy cho hai số dương $\cos B, \cos C$:

$$\frac{HB}{HC} + \frac{MB}{MC} = \frac{c}{b}\left(\frac{\cos B}{\cos C} + \frac{\cos C}{\cos B}\right) \ge 2 \cdot \frac{c}{b} = 2 \cdot \frac{AB}{AC}.$$

Dấu "$=$" xảy ra khi $\cos C = \cos B \Leftrightarrow \triangle ABC$ cân tại $A$.
