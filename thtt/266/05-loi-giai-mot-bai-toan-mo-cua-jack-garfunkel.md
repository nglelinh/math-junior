---
layout: thtt_article
title: "Lời giải một bài toán mở của Jack Garfunkel"
slug: "05-loi-giai-mot-bai-toan-mo-cua-jack-garfunkel"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Minh Hà (GV trường ĐHSP – ĐHQG Hà Nội)"
issue: 266
month: "08"
year: 1999
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/266/05-loi-giai-mot-bai-toan-mo-cua-jack-garfunkel/
---

Nhà Toán học Mĩ Jack Garfunkel là một người rất quan tâm tới toán sơ cấp, đặc biệt là các bất đẳng thức hình học. Ông là tác giả của nhiều bất đẳng thức hình học khó và sâu sắc. Nhiều bất đẳng thức hình học do ông đặt ra cho đến nay vẫn chưa được chứng minh. Bài viết này xin đưa ra và chứng minh một bất đẳng thức như vậy:

**Bài toán.** Cho tam giác $ABC$ với trọng tâm $G$, đường tròn nội tiếp $(I)$. Các đoạn thẳng $IA, IB, IC$ cắt $(I)$ tại $U, V, W$. Các đoạn thẳng $GA, GB, GC$ cắt $(I)$ tại $D, E, F$. Chứng minh rằng:
$$p(UVW) \le p(DEF),$$
ở đây $p(\cdot)$ kí hiệu chu vi tam giác.

Bài toán trên được nhà xuất bản MathPro Press liệt vào danh sách những bài toán mở (chưa có lời giải) và được giới thiệu trong cuốn *"Index to mathematical problems 1980–1984"* (trang 469). Ta sẽ chứng minh bài toán trên thông qua ba bổ đề.

## Các bổ đề

**Bổ đề 1.** Nếu trọng tâm $G$ của tam giác $ABC$ nằm trong đường tròn nội tiếp $(I)$ thì
$$\max\{a^2, b^2, c^2\} < 4\min\{bc, ca, ab\}.$$
Phép chứng minh bổ đề 1 đã được giới thiệu trong tạp chí *Toán học và Tuổi trẻ* số 262 (4/1999).

**Bổ đề 2.** Cho tam giác $ABC$. Đường tròn nội tiếp $(I)$ tiếp xúc với cạnh $BC$ tại $X$. Gọi $Y$ là điểm đối xứng của $X$ qua $I$. Đoạn thẳng $AI$ cắt $(I)$ tại $Z$. Trung tuyến $AM$ cắt cung nhỏ $YZ$ của $(I)$ tại $T$. Nếu $a^2 < 4bc$ thì $TZ \le TY$. Đẳng thức xảy ra khi và chỉ khi $b = c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-05-garfunkel-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 2 bài toán Jack Garfunkel">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.*

- Nếu $b = c$ thì $Y \equiv Z \equiv T \implies TZ = TY$.
- Nếu $b > c$ (Hình 1) thì dễ thấy $\angle YIZ = \dfrac{B - C}{2}$. Gọi $N$ là trung điểm của cung nhỏ $YZ$. Ta có:
$$\begin{aligned}
\overrightarrow{AN} &= \overrightarrow{AI} + \overrightarrow{IN} = \overrightarrow{AI} + \frac{1}{2\cos\frac{B-C}{4}}\big(\overrightarrow{IZ} + \overrightarrow{IY}\big) \\
&= \overrightarrow{AI} + \frac{1}{2\cos\frac{B-C}{4}}\left(\sin\frac{A}{2}\,\overrightarrow{IA} - \overrightarrow{IA} - \overrightarrow{AX}\right) \\
&= \left(1 - \frac{\sin\frac{A}{2} - 1}{2\cos\frac{B-C}{4}}\right)\overrightarrow{AI} - \frac{1}{2\cos\frac{B-C}{4}}\overrightarrow{AX} \\
&= \left(1 - \frac{\sin\frac{A}{2} - 1}{2\cos\frac{B-C}{4}}\right)\left(\frac{b}{a+b+c}\overrightarrow{AB} + \frac{c}{a+b+c}\overrightarrow{AC}\right) - \frac{1}{2\cos\frac{B-C}{4}}\left(\frac{p-c}{a}\overrightarrow{AB} + \frac{p-b}{a}\overrightarrow{AC}\right) \\
&= \left[\left(1 - \frac{\sin\frac{A}{2} - 1}{2\cos\frac{B-C}{4}}\right)\frac{b}{a+b+c} - \frac{1}{2\cos\frac{B-C}{4}}\frac{p-c}{a}\right]\overrightarrow{AB} \\
&\quad + \left[\left(1 - \frac{\sin\frac{A}{2} - 1}{2\cos\frac{B-C}{4}}\right)\frac{c}{a+b+c} - \frac{1}{2\cos\frac{B-C}{4}}\frac{p-b}{a}\right]\overrightarrow{AC}.
\end{aligned}$$

Do đó: $ZT < YT \iff ZT < ZN$
$$\begin{aligned}
&\iff \left(1 - \frac{\sin\frac{A}{2} - 1}{2\cos\frac{B-C}{4}}\right)\frac{b}{a+b+c} - \frac{1}{2\cos\frac{B-C}{4}}\frac{p-c}{a} < \left(1 - \frac{\sin\frac{A}{2} - 1}{2\cos\frac{B-C}{4}}\right)\frac{c}{a+b+c} - \frac{1}{2\cos\frac{B-C}{4}}\frac{p-b}{a} \\
&\iff \left(1 - \frac{\sin\frac{A}{2} - 1}{2\cos\frac{B-C}{4}}\right)\frac{b-c}{a+b+c} < \frac{1}{2\cos\frac{B-C}{4}}\frac{b-c}{a} \\
&\iff 1 - \frac{\sin\frac{A}{2} - 1}{2\cos\frac{B-C}{4}} < \frac{a+b+c}{2a\cos\frac{B-C}{4}} \\
&\iff 2\cos\frac{B-C}{4} - \sin\frac{A}{2} + 1 < \frac{a+b+c}{a} = 1 + \frac{b+c}{a} \\
&\iff 2\cos\frac{B-C}{4} - \sin\frac{A}{2} < \frac{2\sin\frac{B+C}{2}\cos\frac{B-C}{2}}{2\sin\frac{A}{2}\cos\frac{A}{2}} = \frac{\cos\frac{B-C}{2}}{\sin\frac{A}{2}} \\
&\iff 2\cos\frac{B-C}{4} < \sin\frac{A}{2} + \frac{\cos\frac{B-C}{2}}{\sin\frac{A}{2}} \\
&\iff 4\cos^2\frac{B-C}{4} < \sin^2\frac{A}{2} + 2\cos\frac{B-C}{2} + \frac{\cos^2\frac{B-C}{2}}{\sin^2\frac{A}{2}} \\
&\iff 2\left(1 + \cos\frac{B-C}{2}\right) < \sin^2\frac{A}{2} + 2\cos\frac{B-C}{2} + \frac{\cos^2\frac{B-C}{2}}{\sin^2\frac{A}{2}} \\
&\iff 1 - \sin^2\frac{A}{2} < \frac{\cos^2\frac{B-C}{2}}{\sin^2\frac{A}{2}} - 1 \\
&\iff \sin^2\frac{A}{2}\cos^2\frac{A}{2} < \cos^2\frac{B-C}{2} - \cos^2\frac{B+C}{2} \\
&\iff \frac{\sin^2 A}{4} < \frac{1 + \cos(B-C)}{2} - \frac{1 + \cos(B+C)}{2} \\
&\iff \sin^2 A < 2\big[\cos(B-C) - \cos(B+C)\big] \\
&\iff \sin^2 A < 4\sin B \sin C \iff a^2 < 4bc.
\end{aligned}$$
Theo giả thiết $a^2 < 4bc$. Do đó $TZ < TY$.

- Nếu $b < c$ thì tương tự như vậy ta cũng có $TZ < TY$. Bổ đề 2 đã được chứng minh.

**Bổ đề 3.** Cho ngũ giác $XYZTU$ nội tiếp. Khi đó:
$$p(XYT) \ge \min\{p(XYZ),\, p(XYU)\} \quad \text{(Hình 2).}$$
Nếu $p(XYZ) < p(XYU)$ thì đẳng thức xảy ra khi và chỉ khi $T \equiv Z$. Nếu $p(XYZ) > p(XYU)$ thì đẳng thức xảy ra khi và chỉ khi $T \equiv U$. Nếu $p(XYZ) = p(XYU)$ thì đẳng thức xảy ra khi và chỉ khi $T \equiv Z$ hoặc $T \equiv U$.

Việc chứng minh bổ đề 3 là dễ dàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-05-garfunkel-2.svg' | relative_url }}" alt="Hình 2 — Ngũ giác nội tiếp XYZTU trong Bổ đề 3">
  <figcaption>Hình 2</figcaption>
</figure>

## Chứng minh bài toán

Nhờ các bổ đề 1, 2, 3, ta chứng minh bất đẳng thức $p(UVW) \le p(DEF)$ như sau:

Không mất tính tổng quát giả sử $A \ge B \ge C$. Gọi $X, Y, Z$ là tiếp điểm của $(I)$ với các cạnh $BC, CA, AB$. Gọi $M, N, P$ là các điểm đối xứng của $X, Y, Z$ qua $I$. Gọi $S, T, R$ là điểm chính giữa của các cung nhỏ $UM, VN, WP$. Với giả thiết $A \ge B \ge C$, các điểm $U, V, W, M, N, P$ được sắp đặt trên $(I)$ như trong Hình 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/figures/fig-05-garfunkel-3.svg' | relative_url }}" alt="Hình 3 — Sắp đặt các điểm trên đường tròn nội tiếp (I)">
  <figcaption>Hình 3</figcaption>
</figure>

Vì $G$ nằm trong $(I)$ nên theo bổ đề 1 ta có: $a^2 < 4bc$; $b^2 < 4ca$; $c^2 < 4ab$. Theo bổ đề 2, các điểm $D, E, F$ thuộc các cung nhỏ $US, VT, WR$. Theo bổ đề 3:
$$p(DEF) \ge \min\big\{p(UVW);\, p(SVW);\, p(UTW);\, p(UVR);\, p(STR);\, p(UTR);\, p(SVR);\, p(STW)\big\}. \quad (*)$$

Ta có:
$$\begin{cases}
\angle VIW = 90^\circ + \dfrac{A}{2} \\
\angle WIU = 90^\circ + \dfrac{B}{2} \\
\angle UIV = 90^\circ + \dfrac{C}{2}
\end{cases}
\implies
\begin{cases}
\angle VUW = 45^\circ + \dfrac{A}{4} \\
\angle WVU = 45^\circ + \dfrac{B}{4} \\
\angle UWV = 45^\circ + \dfrac{C}{4}.
\end{cases}$$
Do đó, theo định lí hàm số sin:
$$p(UVW) = 2r \sum_{i} \sin\left(45^\circ + \frac{A_i}{4}\right) \quad \text{với } A_1 = A,\; A_2 = B,\; A_3 = C.$$

Ta có:
$$\begin{cases}
\angle TIR = 90^\circ + \dfrac{B+C}{4} \\
\angle RIS = 90^\circ + \dfrac{C+A}{4} \\
\angle SIT = 90^\circ + \dfrac{A+B}{4}
\end{cases}
\implies
\begin{cases}
\angle TSR = 45^\circ + \dfrac{B+C}{8} \\
\angle RTS = 45^\circ + \dfrac{C+A}{8} \\
\angle SRT = 45^\circ + \dfrac{A+B}{8}.
\end{cases}$$
Do đó, theo định lí hàm số sin:
$$p(STR) = 2r \sum_{i} \sin\left(45^\circ + \frac{\pi - A_i}{8}\right).$$
Hiển nhiên là (do tính lõm của hàm $\sin$ trên $(0, \pi)$):
$$\sum_{i} \sin\left(45^\circ + \frac{A_i}{4}\right) \le \sum_{i} \sin\left(45^\circ + \frac{\pi - A_i}{8}\right).$$
Từ đó suy ra:
$$p(UVW) \le p(STR). \tag{1}$$

Ta có:
$$\begin{cases}
\angle UIT = 90^\circ + \dfrac{A+C}{4} \\
\angle SIR = 90^\circ + \dfrac{A+C}{4}
\end{cases}
\implies \triangle UTR = \triangle SRT.$$
Tương tự: $\triangle VRS = \triangle TSR$; $\triangle WST = \triangle RST$. Suy ra:
$$p(UTR) = p(SVR) = p(STW) = p(STR). \tag{2}$$

Ta có:
$$\begin{cases}
\angle SIV = 90^\circ + \dfrac{B+C}{4} \\
\angle SIW = 90^\circ + \dfrac{B+C}{4}
\end{cases}
\implies \triangle SVW \text{ cân và } SV = SW \implies p(SVW) \ge p(UVW).$$
Tương tự: $p(UTW) \ge p(UVW)$; $p(UVR) \ge p(UVW)$. Suy ra:
$$\min\{p(SVW);\, p(UTW);\, p(UVR)\} \ge p(UVW). \tag{3}$$

Từ (1), (2), (3), ta có:
$$\min\{p(UVW);\, p(SVW);\, p(UTW);\, p(UVR);\, p(STR);\, p(UTR);\, p(SVR);\, p(STW)\} = p(UVW). \quad (**)$$
Từ $(*)$ và $(**)$ ta có: $p(UVW) \le p(DEF)$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

## Một số bất đẳng thức hình học khác của Jack Garfunkel

Để kết thúc, xin giới thiệu với bạn đọc một loạt các bất đẳng thức hình học được đặt ra bởi Jack Garfunkel:

**Bài toán 1.** Cho tam giác $ABC$. Chứng minh rằng:
$$m_a + l_b + h_c \le \frac{\sqrt{3}}{2}(a + b + c).$$

**Bài toán 2.** Cho tam giác $ABC$. $M$ là một điểm trong tam giác. $MA, MB, MC$ theo thứ tự cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Gọi $A_2, B_2, C_2$ theo thứ tự là hình chiếu của $M$ trên $BC, CA, AB$. Chứng minh rằng:
$$p(A_1 B_1 C_1) \ge p(A_2 B_2 C_2).$$

**Bài toán 3.** Cho tam giác $ABC$. Chứng minh rằng:
$$\frac{h_b}{m_c} + \frac{h_c}{m_a} + \frac{h_a}{m_b} \le 3.$$

**Bài toán 4.** Cho tam giác nhọn $ABC$ với các đường cao $AH, BI, CK$ và các trung tuyến $AL, BM, CN$. Gọi $P = AM \cap BI$, $Q = BM \cap CK$, $R = CN \cap AH$. Chứng minh rằng:
$$\frac{AP}{PL} + \frac{BQ}{QM} + \frac{CR}{RN} \ge 6.$$

Các bài toán 1, 2, 3 đều rất khó và cùng được giải bởi nhà toán học người Mĩ C. S. Gardner. Bài toán 4 không phải là bài toán mở nhưng bản thân tôi không hề biết lời giải của nó. Rất mong các bạn cùng quan tâm tới việc giải bài toán này.
