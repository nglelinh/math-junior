---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi lớp 9 tỉnh Quảng Ngãi, năm học 2022–2023"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-quang-ngai-2022-2023"
section: "Hướng dẫn giải đề thi"
author: "Trương Quang An (giới thiệu)"
issue: 551
month: 5
year: 2023
magazine_pages: "10–13, 14"
pages: "10–14"
lang: vi
permalink: /thtt/551/02-huong-dan-giai-de-thi-hsg-lop-9-quang-ngai-2022-2023/
---

**Bài 1.**
1) *Tìm số nguyên tố $p$ sao cho $p + 10$ và $p + 14$ là các số nguyên tố.*
2) *Tìm tất cả các nghiệm nguyên $x, y$ của phương trình $x^2 + xy - 2x - 3y - 4 = 0$.*
3) *Cho ba số $a, b, c \in \mathbb{Z}$ thỏa mãn $a + b + c = 2022^{2023}$. Chứng minh $a^3 + b^3 + c^3$ chia hết cho $6$.*

**Lời giải.**

1)
- Với $p = 2$ thì $p + 10 = 12$ là hợp số.
- Với $p = 3$ thì $p + 10 = 13$ và $p + 14 = 17$ là các số nguyên tố.
- Với $p > 3$ mà $p$ là số nguyên tố nên $p$ có dạng $p = 3k + 1$ hoặc $p = 3k + 2\ (k \in \mathbb{N}^*)$.
  - Nếu $p = 3k + 1$ thì $p + 14 = 3(k + 5) \;\vdots\; 3$ là hợp số.
  - Nếu $p = 3k + 2$ thì $p + 10 = 3(k + 4) \;\vdots\; 3$ là hợp số.

Vậy $p = 3$ thì $p + 10$ và $p + 14$ là các số nguyên tố.

2) Ta có:
$$x^2 + xy - 2x - 3y - 4 = 0 \Leftrightarrow x^2 - 3x + xy - 3y + x - 3 = 1 \Leftrightarrow x(x - 3) + y(x - 3) + x - 3 = 1 \Leftrightarrow (x - 3)(x + y + 1) = 1.$$

Ta có các trường hợp sau:
- TH1: $\begin{cases} x - 3 = 1 \\ x + y + 1 = 1 \end{cases} \Leftrightarrow \begin{cases} x = 4 \\ y = -4. \end{cases}$
- TH2: $\begin{cases} x - 3 = -1 \\ x + y + 1 = -1 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ y = -4. \end{cases}$

Vậy nghiệm nguyên của phương trình là $(x; y) \in \{ (4; -4), (2; -4) \}$.

3) Ta có:
$$a^3 + b^3 + c^3 = (a^3 - a) + (b^3 - b) + (c^3 - c) + (a + b + c).$$
Vì $a^3 - a = (a - 1)a(a + 1) \;\vdots\; 6$ (tích ba số nguyên liên tiếp nên chia hết cho $6$). Tương tự: $b^3 - b \;\vdots\; 6$, $c^3 - c \;\vdots\; 6$.
Và có $2022 \;\vdots\; 6 \Rightarrow a + b + c = 2022^{2023} \;\vdots\; 6$.
Vậy $a^3 + b^3 + c^3 \;\vdots\; 6$.

**Bài 2.**
1) *Cho biểu thức*
$$M = \left(1 - \frac{2\sqrt{x} }{x + 1}\right) : \left(\frac{1}{1 + \sqrt{x} } - \frac{2\sqrt{x} }{x\sqrt{x} + \sqrt{x} + x + 1}\right), \quad \text{với } x \ge 0.$$
*Rút gọn biểu thức $M$ và tính giá trị của biểu thức $M$ khi $x = 2023 - 2\sqrt{2022}$.*

2) *Cho ba số dương $x, y, z$ thỏa mãn $x + y + z = 1$. Tìm giá trị lớn nhất của biểu thức:*
$$P = \frac{x}{x + 1} + \frac{y}{y + 1} + \frac{z}{z + 1}.$$

**Lời giải.**

1) Với điều kiện $x \ge 0$, ta có:
$$M = \left(1 - \frac{2\sqrt{x} }{x + 1}\right) : \left(\frac{1}{1 + \sqrt{x} } - \frac{2\sqrt{x} }{(x + 1)(1 + \sqrt{x})}\right) = \frac{x - 2\sqrt{x} + 1}{x + 1} : \frac{x + 1 - 2\sqrt{x} }{(x + 1)(1 + \sqrt{x})}$$
$$= \frac{(\sqrt{x} - 1)^2}{x + 1} \cdot \frac{(x + 1)(1 + \sqrt{x})}{(\sqrt{x} - 1)^2} = 1 + \sqrt{x} \quad (x \neq 1).$$

Khi $x = 2023 - 2\sqrt{2022} = (\sqrt{2022} - 1)^2$ thì:
$$M = 1 + \sqrt{(\sqrt{2022} - 1)^2} = \sqrt{2022}.$$

2) Ta có $\dfrac{x}{x + 1} = 1 - \dfrac{1}{x + 1}$, $\dfrac{y}{y + 1} = 1 - \dfrac{1}{y + 1}$, $\dfrac{z}{z + 1} = 1 - \dfrac{1}{z + 1}$, nên:
$$P = 3 - \left(\frac{1}{x + 1} + \frac{1}{y + 1} + \frac{1}{z + 1}\right) \quad (*).$$

Áp dụng bất đẳng thức Cauchy với $3$ số dương $a, b, c$ và $\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}$ ta có:
$$a + b + c \ge 3\sqrt[3]{abc}; \qquad \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge 3\sqrt[3]{\frac{1}{abc} }.$$
Nhân từng vế hai bất đẳng thức trên ta được:
$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 9 \Rightarrow \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{9}{a + b + c}.$$
Dấu "=" xảy ra khi $a = b = c$.

Áp dụng bất đẳng thức trên vào $(*)$ ta được:
$$P \le 3 - \frac{9}{x + 1 + y + 1 + z + 1} = 3 - \frac{9}{4} = \frac{3}{4}.$$
Dấu "=" xảy ra khi $\begin{cases} x + y + z = 1 \\ x + 1 = y + 1 = z + 1 \end{cases} \Leftrightarrow x = y = z = \dfrac{1}{3}$.

Vậy $\max P = \dfrac{3}{4}$ khi $x = y = z = \dfrac{1}{3}$.

**Bài 3.**
1) *Giải phương trình* $\sqrt{x + 3} + 2x\sqrt{x + 1} = 2x + \sqrt{x^2 + 4x + 3}$.
2) *Giải hệ phương trình*
$$\begin{cases} x^2 + x + \dfrac{1}{y}\left(1 + \dfrac{1}{y}\right) = 4 \\ x^3 + \dfrac{x}{y^2} + \dfrac{x^2}{y} + \dfrac{1}{y^3} = 4. \end{cases}$$

**Lời giải.**

1) Điều kiện: $\begin{cases} x + 3 \ge 0 \\ x + 1 \ge 0 \\ x^2 + 4x + 3 \ge 0 \end{cases} \Leftrightarrow x \ge -1$.

Ta có:
$$\sqrt{x + 3} + 2x\sqrt{x + 1} = 2x + \sqrt{(x + 3)(x + 1)} \Leftrightarrow (\sqrt{x + 3} - 2x)(\sqrt{x + 1} - 1) = 0 \Leftrightarrow \left[\begin{array}{l} \sqrt{x + 3} = 2x \quad (1) \\ \sqrt{x + 1} = 1 \quad (2). \end{array}\right.$$

- $(1) \Leftrightarrow \begin{cases} 2x \ge 0 \\ 4x^2 - x - 3 = 0 \end{cases} \Leftrightarrow \begin{cases} x \ge 0 \\ (x - 1)(4x + 3) = 0 \end{cases} \Leftrightarrow x = 1$ (thỏa mãn).
- $(2) \Leftrightarrow x = 0$ (thỏa mãn).

Vậy tập nghiệm của phương trình là $S = \{ 0; 1 \}$.

2) Điều kiện: $y \neq 0$. Hệ phương trình tương đương với:
$$\begin{cases} x^2 + \dfrac{1}{y^2} + x + \dfrac{1}{y} = 4 \\ x^3 + \dfrac{1}{y^3} + \dfrac{x}{y}\left(x + \dfrac{1}{y}\right) = 4. \end{cases}$$

Đặt $\begin{cases} u = x + \dfrac{1}{y} \\ v = \dfrac{x}{y} \end{cases}$, ta được hệ phương trình:
$$\begin{cases} u^2 + u - 2v = 4 \\ u^3 - 2uv = 4 \end{cases} \Leftrightarrow \begin{cases} u^2 - 2v = 4 - u \\ u(u^2 - 2v) = 4 \end{cases} \Leftrightarrow \begin{cases} u^2 - 2v = 4 - u \\ u^2 - 4u + 4 = 0 \end{cases} \Leftrightarrow \begin{cases} u = 2 \\ v = 1. \end{cases}$$

Với $\begin{cases} u = 2 \\ v = 1 \end{cases}$ ta được $\begin{cases} x + \dfrac{1}{y} = 2 \\ \dfrac{x}{y} = 1 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 1 \end{cases}$ (thỏa mãn điều kiện).

Vậy nghiệm $(x; y)$ của hệ phương trình là $(1; 1)$.

**Bài 4.**
1) *Một học sinh có tấm bìa hình vuông $ABCD$ cạnh $20\text{ cm}$. Em muốn cắt tấm bìa này thành bốn hình tam giác vuông bằng nhau và phần còn lại là hình vuông $MNPQ$ thỏa mãn $M, N, P, Q$ lần lượt thuộc các cạnh $AB, BC, CD, DA$. Hãy xác định vị trí các điểm $M, N, P, Q$ để diện tích hình vuông $MNPQ$ là nhỏ nhất.*

2) *Cho đường tròn tâm $O$ đường kính $AB = 2R$. Điểm $M$ di động trên đoạn $OA$ ($M$ khác $A$), vẽ đường tròn tâm $K$ đường kính $MB$. Gọi $I$ là trung điểm của đoạn $MA$, đường thẳng đi qua $I$ vuông góc với $AB$ cắt đường tròn $(O)$ tại $C$ và $D$. Đường thẳng $CB$ cắt đường tròn $(K)$ tại $P$.*
- a) *Chứng minh rằng ba điểm $P, M, D$ thẳng hàng.*
- b) *Chứng minh rằng $PI$ là tiếp tuyến của đường tròn $(K)$.*
- c) *Tìm vị trí của $M$ trên đoạn $OA$ để diện tích tam giác $IPK$ lớn nhất.*

**Lời giải.**

1) Lấy các điểm $M \in AB,\ N \in BC,\ P \in CD,\ Q \in DA$ sao cho $AM = BN = CP = DQ \Rightarrow BM = CN = DP = AQ$.
Suy ra $\triangle BMN = \triangle CNP = \triangle DPQ = \triangle AQM$ (c.g.c), suy ra $MN = NP = PQ = QM$ và $\widehat{NMB} = \widehat{MQA} \Rightarrow \widehat{NMB} + \widehat{QMA} = 90^\circ \Rightarrow \widehat{NMQ} = 90^\circ$. Do đó tứ giác $MNPQ$ là hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-02-1.svg' | relative_url }}" alt="Hình vuông ABCD và hình vuông nội tiếp MNPQ">
</figure>

Diện tích $MNPQ$ nhỏ nhất khi diện tích các tam giác vuông là lớn nhất. Đặt $AM = x$ thì $MB = AQ = 20 - x$.
Ta có $S_{AMQ} = \dfrac{1}{2}AQ \cdot AM$. $S_{AMQ}$ lớn nhất $\Leftrightarrow AQ \cdot AM$ lớn nhất. Mà $AQ + AM = 20\text{ (cm)}$ không đổi nên $AQ \cdot AM$ lớn nhất $\Leftrightarrow AQ = AM \Leftrightarrow x = 20 - x \Leftrightarrow x = 10$.

Vậy chọn $M, N, P, Q$ lần lượt là trung điểm các cạnh $AB, BC, CD, DA$ ta được diện tích hình vuông $MNPQ$ nhỏ nhất.

2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-02-2.svg' | relative_url }}" alt="Đường tròn (O) đường kính AB và đường tròn (K) đường kính MB">
</figure>

a) Ta có $\widehat{MPB} = \widehat{ACB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn). Từ đó $PM \parallel AC$ (1).
Đường kính $AB \perp CD$ nên $I$ là trung điểm của $CD$. Mà $I$ là trung điểm của $AM$ nên tứ giác $ADMC$ là hình thoi. Vậy $DM \parallel AC$ (2).
Từ (1) và (2) suy ra $P, M, D$ thẳng hàng.

b) Ta có $\widehat{CBA} = \widehat{CDP}$ (cùng phụ với $\widehat{DCB}$). Do tam giác $PKB$ cân tại $K$ nên $\widehat{CBA} = \widehat{KPB}$.
Ta lại có $\widehat{CDP} = \widehat{IPD}$ (do tam giác $IPD$ cân tại $I$).
Suy ra $\widehat{IPD} = \widehat{KPB}$, mà $\widehat{DPB} = 90^\circ$, suy ra $\widehat{IPK} = 90^\circ$ nên $IP \perp KP$ hay $PI$ là tiếp tuyến của $(K)$.

c) Vì $KM = \dfrac{1}{2}MB$ và $IM = \dfrac{1}{2}AM$ nên $IK = \dfrac{1}{2}AB = R$.
Áp dụng định lý Pythagore ta có $PI^2 + PK^2 = IK^2 = R^2$ (không đổi).
Mặt khác $4S^2 = PI^2 \cdot PK^2$ ($S$ là diện tích của tam giác $IKP$). Do đó diện tích tam giác $IPK$ lớn nhất khi:
$$PI = PK = R\sqrt{\frac{1}{2} }.$$
Mà $BM = 2PK \Rightarrow BM = \sqrt{2}R$. Vậy $M$ cách $B$ một khoảng bằng $\sqrt{2}R$ thì diện tích tam giác $IPK$ lớn nhất.

**Bài 5.** *Người ta làm một cái hộp có đáy là hình vuông để đựng được $5$ cái bánh hình tròn có đường kính $6\text{ cm}$, sao cho không có bất kì hai cái bánh nào được chồng lên nhau. Hãy tính cạnh nhỏ nhất của cái hộp.*

**Lời giải.**

Giả sử đáy của hộp bánh là hình vuông $ABCD$. Gọi $O$ là tâm hình vuông $ABCD$ cạnh là $a > 6$ chứa $5$ cái bánh hình tròn bán kính bằng $3\text{ cm}$ sao cho không có bất kì hai cái bánh nào trong chúng có điểm trong chung.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-02-3.svg' | relative_url }}" alt="Xếp 5 hình tròn đường kính 6cm trong hình vuông ABCD">
</figure>

Suy ra tâm của năm hình tròn này nằm trong hoặc trên cạnh hình vuông $MNPQ$ tâm $O$ có cạnh là $(a - 6)$ ($M \in OA,\ N \in OB,\ MN \parallel AB$ và $MN$ cách $AB$ một khoảng $3\text{ cm}$). Các đường trung bình của hình vuông $MNPQ$ chia hình vuông này thành $4$ hình vuông nhỏ bằng nhau.

Theo nguyên lí Dirichlet tồn tại một hình vuông nhỏ chứa ít nhất hai trong năm tâm của $5$ cái bánh hình tròn nói trên, chẳng hạn đó là $O_1$ và $O_2$.

Do $5$ cái bánh hình tròn này không có hai cái bánh nào có điểm trong chung nên $O_1O_2 \ge 6$ (1).

Mặt khác $O_1O_2$ cũng nằm trong hoặc trên cạnh hình vuông nhỏ có cạnh là $\dfrac{a - 6}{2}$ nên:
$$O_1O_2 \le OM = \frac{a - 6}{2}\sqrt{2} \quad (2)$$
(trong đó $\dfrac{a - 6}{2}\sqrt{2}$ là đường chéo hình vuông nhỏ).

Từ (1), (2) suy ra:
$$\frac{a - 6}{2}\sqrt{2} \ge 6 \Leftrightarrow a \ge 6\sqrt{2} + 6.$$

Vậy cạnh nhỏ nhất của hộp bánh hình vuông $ABCD$ là $6\sqrt{2} + 6\text{ (cm)}$.

*(TRƯƠNG QUANG AN — Xã Nghĩa Thắng, huyện Tư Nghĩa, Quảng Ngãi giới thiệu)*
