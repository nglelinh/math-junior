---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10 Trường THPT chuyên Hà Tĩnh, năm học 2020–2021"
slug: "02-huong-dan-giai-de-thi-chuyen-ha-tinh-2020-2021"
section: "Hướng dẫn giải đề thi"
author: "Lê Bá Hoàng (Phòng GD&ĐT TX. Hồng Lĩnh, Hà Tĩnh) giới thiệu"
issue: 520
month: 10
year: 2020
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/520/02-huong-dan-giai-de-thi-chuyen-ha-tinh-2020-2021/
---

**Câu 1.**

**Cách 1.** Từ
$$\begin{cases} ax+by=c \\ bx+cy=a \\ cx+ay=b \end{cases} \Rightarrow (a+b+c)(x+y) = a+b+c$$
$$\Leftrightarrow a+b+c = 0 \quad \text{hoặc} \quad x+y = 1.$$

- Nếu $a+b+c = 0 \Rightarrow a+b = -c \Rightarrow (a+b)^3 = (-c)^3$
$$\Leftrightarrow a^3+b^3+3ab(a+b) = -c^3 \Rightarrow a^3+b^3-3abc = -c^3 \Leftrightarrow a^3+b^3+c^3 = 3abc$$
$$\Rightarrow \frac{a^2}{bc} + \frac{b^2}{ac} + \frac{c^2}{ab} = 3.$$

- Nếu $x+y = 1$, từ hệ
$$\begin{cases} ax+by = c & (1) \\ bx+cy = a & (2) \\ cx+ay = b & (3) \end{cases}$$
lấy PT(1) cộng với PT(2) vế theo vế ta có:
$$ax + b(x+y) + cy = a+c \Rightarrow ax+b+cy = a+c$$
$$\Rightarrow ax+b+c(1-x) = a+c \Rightarrow x(a-c) = a-b \quad (*).$$

  - Nếu $a-b = 0 \Leftrightarrow a = b$, từ $(*)$ suy ra $\left[\begin{aligned} a-c &= 0 \\ x &= 0 \end{aligned}\right.$.
    - Xét $a-c = 0 \Leftrightarrow a = c$, do đó $a = b = c \ne 0 \Rightarrow \dfrac{a^2}{bc}+\dfrac{b^2}{ac}+\dfrac{c^2}{ab} = 3$.
    - Xét $x = 0$ suy ra $y = 1$ nên thay vào hệ ta suy ra: $a = b = c \ne 0 \Rightarrow \dfrac{a^2}{bc}+\dfrac{b^2}{ac}+\dfrac{c^2}{ab} = 3$.
  - Nếu $a-b \ne 0$, từ $(*)$ ta suy ra $\left[\begin{aligned} a-c &\ne 0 \\ x &\ne 0 \end{aligned}\right.$, do đó $x = \dfrac{a-b}{a-c}$. Tương tự ta cũng có $x = \dfrac{b-c}{b-a}$. Do đó:
$$x = \frac{a-b}{a-c} = \frac{b-c}{b-a} = \frac{c-a}{c-b} \Rightarrow x^3 = \left(\frac{a-b}{a-c}\right)\left(\frac{b-c}{b-a}\right)\left(\frac{c-a}{c-b}\right) = -1 \Rightarrow x = -1 \Rightarrow a=b=c \quad (\text{vô lí vì } a-b \ne 0).$$

Vậy $\dfrac{a^2}{bc} + \dfrac{b^2}{ac} + \dfrac{c^2}{ab} = 3$.

**Cách 2.** Ta có:
$$a^3+b^3+c^3 = a^2(bx+cy) + b^2(cx+ay) + c^2(ax+by) = ab(ax+by) + bc(bx+cy) + ac(cx+ay) = 3abc,$$
suy ra $\dfrac{a^2}{bc} + \dfrac{b^2}{ca} + \dfrac{c^2}{ab} = 3$.

---

**Câu 2.**

a) Cộng theo vế của hệ ta suy ra:
$$x^4 - 2x^2(y-1) + y^2 - 2y = 3 \Leftrightarrow x^4 - 2x^2(y-1) + (y-1)^2 = 4 \Leftrightarrow \left[x^2-(y-1)\right]^2 = 4$$
$$\Leftrightarrow \left[\begin{aligned} x^2-(y-1) &= 2 \\ x^2-(y-1) &= -2 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x^2 &= y+1 \\ x^2 &= y-3 \end{aligned}\right.$$

- Với $x^2 = y+1 \; (\Rightarrow y \ge -1)$ thay vào PT thứ 2 ta được:
$$2(y+1) + y^2 - 2y = 2 \Leftrightarrow y^2 = 0 \Leftrightarrow y = 0.$$
Với $y = 0 \Rightarrow x^2 = 1 \Leftrightarrow \left[\begin{aligned} x &= 1 \\ x &= -1 \end{aligned}\right.$.

- Với $x^2 = y-3 \; (\Rightarrow y \ge 3)$, tương tự thay vào PT thứ 2 suy ra:
$$2(y-3) + y^2 - 2y = 2 \Leftrightarrow y^2 = 8 \Leftrightarrow y = 2\sqrt{2} \quad (\text{chú ý } 2\sqrt{2} < 3, \text{ bản in ghi } y = 2\sqrt{2} \Rightarrow x = \pm\sqrt{2\sqrt{2}-3}).$$

Vậy theo bản in, nghiệm $(x, y)$ của hệ đã cho là:
$$(-1; 0), \; (1; 0), \; \left(-\sqrt{2\sqrt{2}-3}; 2\sqrt{2}\right), \; \left(\sqrt{2\sqrt{2}-3}; 2\sqrt{2}\right).$$

b) ĐK: $x \ge -2$. Khi đó PT đã cho tương đương với:
$$x^2 - 3x + 2(x-2)\sqrt{x+2} = 3 \Leftrightarrow (x-2)^2 + 2(x-2)\sqrt{x+2} + x + 2 = 9$$
$$\Leftrightarrow \left[x-2+\sqrt{x+2}\right]^2 = 9 \Leftrightarrow \left[\begin{aligned} x-2+\sqrt{x+2} &= 3 \\ x-2+\sqrt{x+2} &= -3 \end{aligned}\right.$$

- Với $x-2+\sqrt{x+2} = 3 \Leftrightarrow (x+2)+\sqrt{x+2}-7 = 0$
$$\Leftrightarrow \left[\begin{aligned} \sqrt{x+2} &= \frac{-1+\sqrt{29}}{2} \\ \sqrt{x+2} &= \frac{-1-\sqrt{29}}{2} < 0 \; (\text{loại}) \end{aligned}\right. \Leftrightarrow x = \frac{11-\sqrt{29}}{2}.$$

- Với $x-2+\sqrt{x+2} = -3 \Leftrightarrow (x+2)+\sqrt{x+2}-1 = 0$
$$\Leftrightarrow \left[\begin{aligned} \sqrt{x+2} &= \frac{-1+\sqrt{5}}{2} \\ \sqrt{x+2} &= \frac{-1-\sqrt{5}}{2} < 0 \; (\text{loại}) \end{aligned}\right. \Leftrightarrow x = \frac{-1-\sqrt{5}}{2}.$$

Vậy phương trình đã cho có tập nghiệm:
$$S = \left\{\frac{11-\sqrt{29}}{2};\; \frac{-1-\sqrt{5}}{2}\right\}.$$

---

**Câu 3.**

a) Giả sử tồn tại số nguyên dương $n$ sao cho các số $2n+2021$ và $3n+2020$ là các số chính phương. Khi đó, tồn tại các số nguyên dương $a, b$ thỏa mãn:
$$\begin{cases} 2n+2021 = a^2 & (1) \\ 3n+2020 = b^2 & (2) \end{cases}$$

Từ (1) ta suy ra $a^2$ là số chính phương lẻ nên $a$ là số nguyên dương lẻ, đặt $a = 2a_1+1 \; (a_1 \in \mathbb{N})$, thay vào (1) rút gọn, ta có:
$$2n+2020 = 4a_1^2+4a_1 = 4a_1(a_1+1) \;\vdots\; 8 \quad (*) \Rightarrow 2n \;\vdots\; 4 \Rightarrow n \;\vdots\; 2.$$
Do $n \;\vdots\; 2 \Rightarrow 3n+2020 \;\vdots\; 2$, từ (2) ta suy ra:
$$b^2 \;\vdots\; 2 \Rightarrow b \;\vdots\; 2 \Rightarrow b^2 \;\vdots\; 4,$$
mà $2020 \;\vdots\; 4$, do đó $3n \;\vdots\; 4 \Rightarrow n \;\vdots\; 4$ (vì $(3, 4) = 1$), suy ra $2n \;\vdots\; 8$, mà $4a_1(a_1+1) \;\vdots\; 8$ nên từ $2n+2020 = 4a_1^2+4a_1 = 4a_1(a_1+1) \;\vdots\; 8$ suy ra $2020 \;\vdots\; 8$, vô lí.

Vậy không tồn tại số nguyên $n$ thỏa mãn đề bài.

b) Từ bài ra ta suy ra:
$$x^2 - 2 \;\vdots\; xy+2 \Rightarrow y(x^2-2) \;\vdots\; xy+2 \Rightarrow x(xy+2) - y(x^2-2) \;\vdots\; xy+2$$
$$\Rightarrow 2(x+y) \;\vdots\; xy+2 \Rightarrow 2(x+y) = k(xy+2) \quad (1).$$
Do $x, y$ là các số nguyên dương nên ta sẽ chứng minh $k = 1, 2, 3$. Thật vậy, nếu $k \ge 4 \Rightarrow k(xy+2) \ge 4(xy+2) = 2xy+2xy+8 \ge 2x+2y+8 > 2x+2y$, vô lí.

- Nếu $k = 1$, từ (1) ta suy ra:
$$2x+2y = xy+2 \Leftrightarrow xy-2x-2y+4 = 2 \Rightarrow (x-2)(y-2) = 2 \Rightarrow (x, y) \in \{(4; 3), (3; 4)\}.$$
Thử lại ta được $(x, y) = (4; 3)$.
- Nếu $k = 2$, từ (1) ta suy ra:
$$x+y = xy+2 \Leftrightarrow xy-x-y+1 = -1 \Leftrightarrow (x-1)(y-1) = -1,$$
vô lí vì $x, y$ nguyên dương.
- Nếu $k = 3$, từ (1) ta suy ra:
$$2(x+y) = 3xy+6 \Leftrightarrow 3xy-2x-2y+6 = 0 \Leftrightarrow (3x-2)(3y-2)+14 = 0,$$
vô lí vì $x, y$ là các số nguyên dương.

Vậy $(x, y) = (4; 3)$.

---

**Câu 4.**

a)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art02-fig1-cau4a.svg' | relative_url }}" alt="Hình vẽ Câu 4a đề thi chuyên Hà Tĩnh 2020-2021">
</figure>

Kẻ $OH \perp CD, \; O'I \perp CD, \; O'K \perp OH$.

Dễ thấy: $CD = 2HI = 2O'K \le 2O'O$.

Vậy $CD$ lớn nhất bằng $2OO'$ khi $d \parallel OO'$.

b)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/figures/art02-fig2-cau4b.svg' | relative_url }}" alt="Hình vẽ Câu 4b đề thi chuyên Hà Tĩnh 2020-2021">
</figure>

Kẻ đường kính $AE$ của đường tròn $(O)$ và đường kính $AF$ của đường tròn $(O')$ thì $E, F$ là các điểm cố định.

Gọi $I$ là trung điểm của $EF$ suy ra $I$ cố định và từ giả thiết ta suy ra tứ giác $AOIO'$ là hình bình hành nên
$$O'I = AO = OM, \qquad O'N = O'A = OI \quad (1).$$
$AO \parallel O'I, \; AO' \parallel OI$ nên $\widehat{O_3} = \widehat{O'_3}$ (cùng bằng góc $\widehat{EAF}$). Theo giả thiết:
$$\widehat{AOM} = \widehat{AO'N} \quad \text{hay} \quad \widehat{O_1} = \widehat{O'_1} \Rightarrow \widehat{O_2} = \widehat{O'_2}.$$
Từ đó: $\widehat{O_2} + \widehat{O_3} = \widehat{O'_2} + \widehat{O'_3}$ hay $\widehat{MOI} = \widehat{NO'I}$ $(2)$.

Từ (1) và (2) suy ra: $\triangle MOI = \triangle IO'N$ (c.g.c), do đó $IM = IN$ hay đường trung trực của $MN$ đi qua điểm $I$ cố định.

Do $M$ là điểm di chuyển từ điểm $A$, ngược chiều kim đồng hồ trên đường tròn $(O)$, $N$ là điểm di chuyển từ điểm $A$, cùng chiều kim đồng hồ trên đường tròn $(O')$ nên khi $M$ trùng $E$, $N$ trùng $F$ thì $MN$ trùng $EF$ nên trung trực của $MN$ đi qua $I$ cố định.

---

**Câu 5.** Trước hết ta chứng minh BĐT
$$\frac{1}{A^2} + \frac{1}{B^2} \ge \frac{8}{(A+B)^2} \quad (*) \qquad (\text{với } A, B \text{ là các số thực dương}).$$
Ta có:
$$\frac{A^2+B^2}{A^2B^2} \ge \frac{8}{(A+B)^2} \Leftrightarrow (A^2+B^2)(A+B)^2 \ge 8A^2B^2.$$
BĐT này luôn đúng vì $A^2+B^2 \ge 2AB > 0$ và $(A+B)^2 \ge 4AB > 0$.

Từ giả thiết $z > 0$, đặt $x = a, \; y = b, \; z = \dfrac{1}{2c}$. Từ $x^2z^2+y^2z^2+1 \le 3z$ suy ra:
$$a^2+b^2 \le 6c-4c^2 \Leftrightarrow a^2+b^2+c^2 \le 6c-3c^2 = 3\left[1-(c-1)^2\right] \le 3.$$
Áp dụng BĐT Bunyakovsky ta có:
$$(a+b+c)^2 \le 3(a^2+b^2+c^2) \le 9 \Rightarrow a+b+c \le 3 \Rightarrow 0 < a+b+c+5 \le 8$$
$$\Rightarrow \frac{1}{(a+b+c+5)^2} \ge \frac{1}{64} \quad (**).$$

Ta có:
$$\begin{aligned}
P &= \frac{1}{(x+1)^2} + \frac{8}{(y+3)^2} + \frac{4z^2}{(1+2z)^2} \\
&= \frac{1}{(x+1)^2} + \frac{1}{\left(1+\dfrac{1}{2z}\right)^2} + \frac{8}{(y+3)^2} \\
&= \frac{1}{(a+1)^2} + \frac{1}{(c+1)^2} + \frac{8}{(b+3)^2} \\
&= \left[\frac{1}{(a+1)^2} + \frac{1}{(c+1)^2}\right] + \frac{8}{(b+3)^2} \\
&\ge \frac{8}{(a+c+2)^2} + \frac{8}{(b+3)^2} \qquad (\text{do } (*)) \\
&= 8\left[\frac{1}{(a+c+2)^2} + \frac{1}{(b+3)^2}\right] \\
&\ge \frac{64}{(a+c+2+b+3)^2} \qquad (\text{do } (*)) \\
&\ge 1 \qquad (\text{do } (**)).
\end{aligned}$$
Dấu "$=$" xảy ra khi $a = b = c = 1$, tức là $\begin{cases} x = y = 1 \\ z = \dfrac{1}{2} \end{cases}$.

Vậy giá trị nhỏ nhất của $P$ là $1$.
