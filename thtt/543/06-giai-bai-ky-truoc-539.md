---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/539 – T12/539, L1/539 – L2/539)"
slug: "06-giai-bai-ky-truoc-539"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 543
month: 9
year: 2022
magazine_pages: "23–31"
lang: vi
permalink: /thtt/543/06-giai-bai-ky-truoc-539/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/539
*Cho số $A = \overline{100\dots 02008ab}$ (có $2008$ chữ số $0$ giữa hai chữ số $1$ và $2$). Hãy tìm các chữ số $a$ và $b$ để $A$ chia hết cho $41$.*

**Lời giải.** *Nhận xét:* Ta có $10^5 - 1 = 99999 = 41 \cdot 9 \cdot 271$, hay là $10^5 = 41k + 1$ với $k = 9 \cdot 271$. Từ đó $10^{5n} = (41k + 1)^n = 41h + 1$ với $n$ là số nguyên dương tùy ý, còn $h$ là số nguyên dương. Ta dùng nhận xét trên vào các phép biến đổi dưới đây. Ta có:
$$\begin{aligned}
A &= \overline{100\dots 02008ab} = 10^{2008}\cdot 10^6 + 200800 + \overline{ab} \\
&= 10^{5\cdot 402}\cdot 10^4 + 2\cdot 10^5 + 820 - 20 + \overline{ab} \\
&= (41k + 1)^{402}\cdot 10^4 + 2(41k + 1) + 41\cdot 20 - 20 + \overline{ab} \\
&= (41g + 1)\cdot 10^4 + 41(2k + 20) - 18 + \overline{ab} \\
&= 41e + 10000 - 18 + \overline{ab} \\
&= 41e + 41\cdot 243 + 37 - 18 + \overline{ab} \\
&= 41(e + 243) + 19 + \overline{ab}
\end{aligned}$$
với các số nguyên dương $g, e$.

Để $19 + \overline{ab}$ chia hết cho $41$ thì $\overline{ab}$ chỉ có thể là $22$ hoặc $63$. Bài toán có hai đáp số: $a = 2, b = 2$ và $a = 6, b = 3$.

*Nhận xét.* Các bạn sau có lời giải đúng: **Hưng Yên:** Lê Tuấn Hiệp (6C, THCS Đoàn Thị Điểm, Yên Mỹ); **Nghệ An:** Nguyễn Thị Băng Tâm, Nguyễn Tất Hân (6C, THCS Lý Nhật Quang, Đô Lương).

*NGUYỄN VIỆT HẢI*

---

### Bài T2/539
*Nếu viết số $2108$ thành tổng của các số chính phương thì phải cần ít nhất bao nhiêu số hạng?*

**Lời giải.** *Nhận xét:* Một số chính phương chẵn thì chia hết cho $4$ (số dư là $0$), một số chính phương lẻ khi chia cho $4$ thì dư $1$ $(*)$.

Thật vậy, ta biết số chính phương là bình phương của một số tự nhiên. Nếu $a$ là số chẵn thì $a = 2k$ ($k \in \mathbb{N}$), khi đó $a^2 = 4k^2$ sẽ chia hết cho $4$. Nếu $a$ là số lẻ thì $a = 2k + 1$ ($k \in \mathbb{N}$), khi đó $a^2 = 4k(k + 1) + 1$ sẽ chia cho $4$ dư $1$ (đpcm).

Do $2108$ không là số chính phương nên khi viết $2108$ thành tổng các số chính phương thì cần ít nhất hai số hạng.

Giả sử $2108 = a^2 + b^2$ ($a, b \in \mathbb{N}$). Do $2108$ chia hết cho $4$ nên theo $(*)$ thì $a$ và $b$ phải cùng là số chẵn. Đặt $a = 2m$, $b = 2n$ ($m, n \in \mathbb{N}$), ta có:
$$2108 = 4m^2 + 4n^2 \iff 527 = m^2 + n^2.$$
Vì $527$ là số lẻ nên $m^2$ và $n^2$ khác tính chẵn lẻ, theo $(*)$ thì $m^2 + n^2$ chia cho $4$ dư $1$. Nhưng $527$ chia cho $4$ dư $3$. Điều này vô lí, nên không thể viết được $2108$ thành tổng của hai số chính phương.

Giả sử $2108 = a^2 + b^2 + c^2$ ($a, b, c \in \mathbb{N}$). Do $2108$ chia hết cho $4$ nên $a, b, c$ phải cùng là số chẵn. Đặt $a = 2m$, $b = 2n$, $c = 2p$ ($m, n, p \in \mathbb{N}$), ta có:
$$2108 = 4m^2 + 4n^2 + 4p^2 \iff 527 = m^2 + n^2 + p^2.$$
Vì $527$ chia cho $4$ dư $3$ nên $m^2, n^2$ và $p^2$ cùng là số lẻ. Đặt $m = 2x + 1$, $n = 2y + 1$, $p = 2z + 1$ ($x, y, z \in \mathbb{N}$), ta có:
$$527 = (2x + 1)^2 + (2y + 1)^2 + (2z + 1)^2 \iff 131 = x(x + 1) + y(y + 1) + z(z + 1).$$
Dễ thấy $x(x + 1)$, $y(y + 1)$, $z(z + 1)$ là các số chẵn, mà $131$ là số lẻ, điều này vô lí. Vậy không thể viết được $2108$ thành tổng của ba số chính phương.

Nhận thấy $2108 = 3^2 + 5^2 + 7^2 + 45^2$. Vậy khi viết số $2108$ thành tổng của các số chính phương thì phải cần ít nhất bốn số hạng.

*Nhận xét.* Bài này có ít bạn tham gia gửi bài. Tuyên dương các bạn sau có lời giải chặt chẽ và ngắn gọn: **Hà Nội:** Phạm Nguyễn Nam Anh (7A4, THCS Giảng Võ); **Nghệ An:** Đinh Ana (7A, THCS Lý Nhật Quang, Đô Lương).

*PHẠM THỊ BẠCH NGỌC*

---

### Bài T3/539
*Giải phương trình nghiệm nguyên $11x^2 + 2xy + 16y^2 + 4 = 7z^2$.*

**Lời giải.** Ta biến đổi phương trình thành
$$(2x - 3y)^2 + 7(x + y)^2 + 4 = 7z^2.$$
Suy ra $(2x - 3y)^2 + 4$ chia hết cho $7$. Tuy nhiên xét số dư chia cho $7$ của số dạng $a^2 + 4$ thì số dư chỉ có thể là $0^2 + 4$, $(\pm 1)^2 + 4$, $(\pm 2)^2 + 4$, $(\pm 3)^2 + 4$ là $4, 5$ hoặc $6$ mà thôi. Vậy phương trình đã cho vô nghiệm.

*Nhận xét.* Chỉ có $3$ bạn gửi lời giải đúng là: **Phú Thọ:** Trần Lan Anh (8E, THCS Nguyễn Quang Bích, Tam Nông); **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi, Nghi Xuân); **Bình Định:** Nguyễn Viết Thịnh (8A4, THCS P. Bình Định, An Nhơn).

*VŨ ĐÌNH HÒA*

---

### Bài T4/539
*Cho tam giác $ABC$ không là tam giác cân với $AB + AC = 2BC$. Vẽ đường tròn $(O)$ và đường tròn $(I)$ lần lượt là đường tròn ngoại tiếp và đường tròn nội tiếp tam giác $ABC$. Đường tròn $(I)$ tiếp xúc với cạnh $BC$ tại $D$. Tia $AI$ cắt đường tròn $(O)$ tại điểm khác là $M$. Tia $MD$ cắt đường tròn $(O)$ tại điểm khác là $E$. Tia $AE$ cắt đường thẳng $BC$ ở $K$. Chứng minh ba điểm $K, I, O$ thẳng hàng.*

**Lời giải.** Giả sử $AB < AC$, khi đó $B$ nằm giữa $K$ và $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-06-t4.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/539">
</figure>

Áp dụng định lí Ptolemy cho tứ giác nội tiếp $ABMC$ ta có:
$$AB \cdot MC + AC \cdot MB = AM \cdot BC.$$

Vì $\widehat{MAB} = \widehat{MAC}$ nên $MB = MC$. Kết hợp với giả thiết $AB + AC = 2BC$, suy ra $MA = 2MB$.

Sử dụng kết quả quen thuộc $MB = MC = MI$, suy ra $I$ là trung điểm của $MA$, dẫn đến $OI \perp AM$ $(1)$.

Lại có $\widehat{MBD} = \widehat{MEB}$, từ đó suy ra:
$$\triangle MBD \sim \triangle MEB \Rightarrow \frac{MB}{ME} = \frac{MD}{MB} \Rightarrow MI^2 = MB^2 = MD \cdot ME.$$

Từ đó $\triangle MDI \sim \triangle MIE$ (c.g.c) $\Rightarrow \widehat{MEI} = \widehat{MID}$.

Mặt khác, gọi $N$ là giao điểm của $AM$ và $BC$, ta có:
$$\widehat{MEK} = \widehat{ACM} = \frac{1}{2}(\text{sđ}\overparen{AB} + \text{sđ}\overparen{MB}) = \frac{1}{2}(\text{sđ}\overparen{AB} + \text{sđ}\overparen{MC}) = \widehat{ANB}.$$

Vậy $\widehat{KEI} = \widehat{KEM} + \widehat{MEI} = \widehat{MID} + \widehat{IND} = 90^\circ$. Do đó tứ giác $KDIE$ nội tiếp, suy ra $\widehat{KID} = \widehat{KED} = \widehat{IND}$.

Từ đó suy ra:
$$\widehat{KIN} = \widehat{KID} + \widehat{DIN} = \widehat{DIN} + \widehat{IND} = 90^\circ.$$
Vậy $KI \perp AM$ $(2)$. Từ $(1)$ và $(2)$ suy ra $K, I, O$ thẳng hàng.

*Nhận xét.* 1) Có thể sử dụng tính chất đường phân giác trong $\triangle ABC$ để chứng minh $MA = 2MB$. 2) Các bạn sau có lời giải tốt: **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi, Nghi Xuân); **Bình Định:** Nguyễn Nguyên Thịnh (9A4, THCS P. Bình Định, An Nhơn), Nguyễn Hữu Trí (10A1, THPT số 2 Phù Cát).

*NGUYỄN THANH HỒNG*

---

### Bài T5/539
*Cho $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 3$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \sqrt{x + 3} + \sqrt{y + 3} + \sqrt{z + 3} + \frac{x^2 + y^2 + z^2}{2(xy + yz + zx)}.$$

**Lời giải.** Tất cả các bất đẳng thức được dùng trong bài là bất đẳng thức Cauchy cho hai số thực dương. Ta có:
$$9 = (x + y + z)^2 = \frac{x^2 + y^2}{2} + \frac{y^2 + z^2}{2} + \frac{z^2 + x^2}{2} + 2(xy + yz + zx) \ge 3(xy + yz + zx) \Rightarrow 3 \ge xy + yz + zx.$$

Do đó:
$$P = \sqrt{x + 3} + \sqrt{y + 3} + \sqrt{z + 3} + \frac{x^2 + y^2 + z^2}{2(xy + yz + zx)} \ge \sqrt{x + 3} + \sqrt{y + 3} + \sqrt{z + 3} + \frac{1}{6}(x^2 + y^2 + z^2). \quad (1)$$

Với mọi số thực dương $a$ thì
$$2a + a^4 = 2a + (a^4 + a^2) - a^2 \ge 2a + 2a^3 - a^2 \ge 4a^2 - a^2 = 3a^2.$$

Suy ra:
$$\begin{aligned}
\sqrt{x + 3} + \frac{x^2}{6} &= \sqrt{x + 3} + \frac{(x + 3 - 3)^2}{6} = \sqrt{x + 3} + \frac{(x + 3)^2}{6} - (x + 3) + \frac{3}{2} \\
&= \left[2\frac{\sqrt{x + 3}}{2} + \left(\frac{\sqrt{x + 3}}{2}\right)^4\right] + \left(\frac{1}{6} - \frac{1}{16}\right)(x + 3)^2 - x - \frac{3}{2} \\
&\ge 3\left(\frac{\sqrt{x + 3}}{2}\right)^2 + \frac{8 - 3}{48}\left[(x + 1) + 2\right]^2 - x - \frac{3}{2} \\
&\ge \frac{3}{4}(x + 3) + \frac{5}{48}\cdot 4(x + 1)\cdot 2 - x - \frac{3}{2} = \left(\frac{3}{4} + \frac{5}{6} - 1\right)x + \frac{9}{4} + \frac{5}{6} - \frac{3}{2} = \frac{7}{12}x + \frac{19}{12}. \quad (2)
\end{aligned}$$

Tương tự: $\sqrt{y + 3} + \dfrac{y^2}{6} \ge \dfrac{7}{12}y + \dfrac{19}{12}$; $\sqrt{z + 3} + \dfrac{z^2}{6} \ge \dfrac{7}{12}z + \dfrac{19}{12}$.

Do đó từ $(1)$ ta có:
$$P \ge \frac{7}{12}(x + y + z) + 3\cdot \frac{19}{12} = \frac{7}{4} + \frac{19}{4} = \frac{13}{2}.$$
$P = \dfrac{13}{2}$ khi và chỉ khi $x = y = z = 1$. Vậy giá trị nhỏ nhất của $P$ bằng $\dfrac{13}{2}$.

*Nhận xét.* Bài toán cực trị này có mấu chốt khó khăn là thiết lập bất đẳng thức $(2)$, mặc dù chỉ sử dụng bất đẳng thức Cauchy cho hai số thực dương (và không khó để dự đoán $P$ nhỏ nhất khi $x = y = z = 1$). Các bạn sau có lời giải tốt: **Phú Thọ:** Hà Phương Anh (8A, THCS Nguyễn Quang Bích, Tam Nông); **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi, Nghi Xuân), Trần Diệu Linh (8A, THCS Nguyễn Du, TP. Hà Tĩnh).

*NGUYỄN MINH ĐỨC*

---

### Bài T6/539
*Giải hệ phương trình*
$$\begin{cases} x^2 + y^2 + y = 5 & (1) \\ x^3 + y^3 + 6xy = 8. & (2) \end{cases}$$

**Lời giải.** Phương trình $(2)$ tương đương với:
$$\begin{aligned}
(2) &\iff (x + y)^3 - 8 - 3xy(x + y) + 6xy = 0 \\
&\iff (x + y - 2)\left[(x + y)^2 + 2(x + y) + 4\right] - 3xy(x + y - 2) = 0 \\
&\iff (x + y - 2)\left[(x + y)^2 + 2(x + y) + 4 - 3xy\right] = 0 \\
&\iff \frac{1}{2}(x + y - 2)\left[2x^2 + 2y^2 - 2xy + 4x + 4y + 8\right] = 0 \\
&\iff \frac{1}{2}(x + y - 2)\left[(x - y)^2 + (x + 2)^2 + (y + 2)^2\right] = 0. \quad (3)
\end{aligned}$$

Với $(x - y)^2 + (x + 2)^2 + (y + 2)^2 = 0 \iff x = y = -2$ không thỏa mãn $(1)$. Trường hợp này bị loại.

Với $x + y - 2 = 0 \iff y = 2 - x$, thế vào $(1)$, ta được:
$$x^2 + (2 - x)^2 + 2 - x = 5 \iff 2x^2 - 5x + 1 = 0 \iff x = \frac{5 \pm \sqrt{17}}{4}.$$

Ta có: $x = \dfrac{5 - \sqrt{17}}{4} \Rightarrow y = \dfrac{3 + \sqrt{17}}{4}$; $x = \dfrac{5 + \sqrt{17}}{4} \Rightarrow y = \dfrac{3 - \sqrt{17}}{4}$.

Vậy hệ phương trình có tập hợp nghiệm là $(x; y) \in \left\{\left(\dfrac{5 - \sqrt{17}}{4}; \dfrac{3 + \sqrt{17}}{4}\right); \left(\dfrac{5 + \sqrt{17}}{4}; \dfrac{3 - \sqrt{17}}{4}\right)\right\}$.

*Nhận xét.* Nhiều bạn sử dụng hệ thức $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) = \dfrac{1}{2}(a + b + c)\left((a - b)^2 + (b - c)^2 + (c - a)^2\right)$ $(4)$. Các bạn sau có bài giải tốt: **Hưng Yên:** Phạm Thị Minh Ánh, Nguyễn Công Minh Đức, Trần Hữu Dương, Lê Tuấn Nghĩa (10 Toán 1, THPT chuyên Hưng Yên); **Sóc Trăng:** Tiết Trọng Khiêm (10A2, THPT chuyên Minh Khai); **Thừa Thiên Huế:** Nguyễn Hoàng Anh Thư (10T2), Trần Sĩ Phương (10 Toán 1, THPT chuyên Quốc học Huế); **TP. Hồ Chí Minh:** Lê Anh Khoa (10 CT, THPT Gia Định); **Phú Thọ:** Đỗ Tuấn Minh (8A, THCS Nguyễn Quang Bích); **Nghệ An:** Thái Bá Nhân (7A, THCS Lý Nhật Quang), Hoàng Anh Quân, Võ Hà Linh, Nguyễn Trọng Nhân, Hoàng Mai Linh, Hoàng Gia Huy (8A, THCS Cao Xuân Huy, Diễn Châu); **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi, Nghi Xuân).

*NGUYỄN ANH DŨNG*

---

### Bài T7/539
*Cho hai số nguyên dương $m, n$. Kí hiệu: $A = (1 + n)^n(1 + m)^m - (1 + n)^n - (1 + m)^m$ và $B = (1 + n)^m(1 + m)^n - (1 + n)^m - (1 + m)^n$. Tìm số dư khi chia $A - mnB$ cho $(mn)^2$.*

**Lời giải.** Ta thấy:
$$\begin{aligned}
(1 + n)^n &= C_n^0 + nC_n^1 + n^2 C_n^2 + \dots + n^n C_n^n = 1 + n^2 + an^2 \quad (a \in \mathbb{N}^*); \\
(1 + m)^m &= C_m^0 + mC_m^1 + m^2 C_m^2 + \dots + m^m C_m^m = 1 + m^2 + bm^2 \quad (b \in \mathbb{N}^*); \\
(1 + n)^m &= C_m^0 + nC_m^1 + n^2 C_m^2 + \dots + n^m C_m^m = 1 + cn \quad (c \in \mathbb{N}^*); \\
(1 + m)^n &= C_n^0 + mC_n^1 + m^2 C_n^2 + \dots + m^n C_n^n = 1 + dm \quad (d \in \mathbb{N}^*).
\end{aligned}$$

Do đó:
$$A + 1 = \left[(1 + n)^n - 1\right]\left[(1 + m)^m - 1\right] = (n^2 + an^2)(m^2 + bm^2) = (nm)^2(1 + a)(1 + b) \vdots (nm)^2.$$
Vậy $A$ chia cho $(nm)^2$ dư $-1$.

Tương tự:
$$B + 1 = \left[(1 + n)^m - 1\right]\left[(1 + m)^n - 1\right] = (cn)(dm) = cd\cdot mn.$$
Vậy $B$ chia cho $mn$ dư $-1$. Suy ra $A - mnB$ chia cho $(mn)^2$ dư $mn - 1$.

*Nhận xét.* Các bạn gửi lời giải bài toán này đều có kết quả đúng với cách giải tương tự như trên. Xin hoan nghênh các bạn: **Quảng Bình:** Nguyễn Thị Thu Phương, Nguyễn Trần Hoàng (11 Toán 2, THPT chuyên Võ Nguyên Giáp); **Bình Định:** Nguyễn Thạch Hậu (11A1, THPT Tây Sơn); **Bà Rịa – Vũng Tàu:** Phan Trung Kiên (12T1, THPT chuyên Lê Quý Đôn); **Bắc Ninh:** Nguyễn Thị Phương Thảo (11A1-K16, THPT Yên Phong số 2); **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi, Nghi Xuân).

*TRẦN HỮU NAM*

---

### Bài T8/539
*Trong không gian cho $5$ điểm $A, B, C, D, E$ phân biệt. Gọi $M, N, P$ lần lượt là trung điểm các đoạn thẳng nối trung điểm các cặp cạnh $BC$ và $DE$, $CD$ và $EA$, $DE$ và $AB$. Chứng minh rằng ba đường thẳng $AM, BN, CP$ đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-06-t8.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/539">
</figure>

Với năm điểm $A, B, C, D, E$ trong không gian luôn tồn tại duy nhất điểm $G$ sao cho:
$$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} + \overrightarrow{GE} = \vec{0}.$$

Từ quy tắc tam giác ta thấy:
$$\begin{aligned}
\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} + \overrightarrow{GE} = \vec{0} &\iff \overrightarrow{GA} + (\overrightarrow{GM} + \overrightarrow{MB}) + (\overrightarrow{GM} + \overrightarrow{MC}) + (\overrightarrow{GM} + \overrightarrow{MD}) + (\overrightarrow{GM} + \overrightarrow{ME}) = \vec{0} \\
&\iff \overrightarrow{GA} + 4\overrightarrow{GM} + (\overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD} + \overrightarrow{ME}) = \vec{0} \\
&\iff \overrightarrow{GA} + 4\overrightarrow{GM} = \vec{0}.
\end{aligned}$$

Hệ thức trên chứng tỏ rằng ba điểm $A, M, G$ thẳng hàng. Chứng minh tương tự ta cũng có ba điểm $B, N, G$ thẳng hàng và ba điểm $C, P, G$ thẳng hàng. Do đó ba đường thẳng $AM, BN, CP$ đồng quy tại $G$.

*Nhận xét.* Có ít bạn tham gia giải bài toán này. Các bạn học sinh sau có lời giải tốt: **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi, Nghi Xuân); **Quảng Bình:** Nguyễn Trần Hoàng (11 Toán 2, THPT chuyên Võ Nguyên Giáp); **Bình Định:** Nguyễn Hữu Trí (10A1, THPT Số 2 Phù Cát); **Bà Rịa – Vũng Tàu:** Phan Trung Kiên (12 Toán 1, THPT chuyên Lê Quý Đôn).

*HỒ QUANG VINH*

---

### Bài T9/539
*Cho tam giác $ABC$ có $AB = c$, $BC = a$, $CA = b$ và nội tiếp đường tròn tâm $O$, các đường trung tuyến $AA_1, BB_1, CC_1$ lần lượt cắt đường tròn tâm $O$ tại $A_2, B_2, C_2$. Gọi $G$ là trọng tâm tam giác $ABC$, chứng minh rằng*
$$\frac{1}{GA_2} + \frac{1}{GB_2} + \frac{1}{GC_2} \le \frac{9}{\sqrt{a^2 + b^2 + c^2}}. \quad (1)$$

**Lời giải** *(của Trần Minh Hoàng, Nguyễn Thanh Hậu và đa số các bạn khác)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-06-t9.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T9/539">
</figure>

Gọi $m_a, m_b, m_c$ là độ dài các đường trung tuyến. Trước tiên ta có Định lí Apollonius: $m_a = \dfrac{\sqrt{2(b^2 + c^2) - a^2}}{2}$ (xem thí dụ [1], Tạ Duy Phượng, Hoàng Minh Quân, *Phương trình bậc ba với các hệ thức hình học và lượng giác trong tam giác*, NXB Giáo dục Việt Nam, 2017, trang 26).

Ta có $AA_1 \cdot A_1A_2 = BA_1 \cdot A_1C = \dfrac{a^2}{4} \Rightarrow A_1A_2 = \dfrac{a^2}{4m_a}$.

Vì $GA_1 = \dfrac{1}{3}AA_1 = \dfrac{1}{3}m_a$ nên:
$$GA_2 = GA_1 + A_1A_2 = \frac{1}{3}m_a + \frac{a^2}{4m_a} = \frac{4m_a^2 + 3a^2}{12m_a} = \frac{4\left(\dfrac{2(b^2 + c^2) - a^2}{4}\right) + 3a^2}{12m_a} = \frac{a^2 + b^2 + c^2}{6m_a}.$$

Tương tự, $GB_2 = \dfrac{a^2 + b^2 + c^2}{6m_b}$; $GC_2 = \dfrac{a^2 + b^2 + c^2}{6m_c}$.

Suy ra $\dfrac{1}{GA_2} + \dfrac{1}{GB_2} + \dfrac{1}{GC_2} = \dfrac{6(m_a + m_b + m_c)}{a^2 + b^2 + c^2}$.

Vậy $(1)$ tương đương với:
$$\frac{6(m_a + m_b + m_c)}{a^2 + b^2 + c^2} \le \frac{9}{\sqrt{a^2 + b^2 + c^2}} \iff 2(m_a + m_b + m_c) \le 3\sqrt{a^2 + b^2 + c^2}$$
$$\iff \sqrt{2(b^2 + c^2) - a^2} + \sqrt{2(c^2 + a^2) - b^2} + \sqrt{2(a^2 + b^2) - c^2} \le 3\sqrt{a^2 + b^2 + c^2}. \quad (2)$$

Theo bất đẳng thức Bunyakovsky ta có:
$$\left(\sqrt{2(b^2 + c^2) - a^2} + \sqrt{2(c^2 + a^2) - b^2} + \sqrt{2(a^2 + b^2) - c^2}\right)^2$$
$$\le (1^2 + 1^2 + 1^2)\left[2(b^2 + c^2) - a^2 + 2(c^2 + a^2) - b^2 + 2(a^2 + b^2) - c^2\right] = 9(a^2 + b^2 + c^2).$$
Vậy $(2)$ đúng. Suy ra $(1)$ đúng.

**Hệ quả** *(Thi HSG Quốc gia, 1991).* $\dfrac{1}{GA_2} + \dfrac{1}{GB_2} + \dfrac{1}{GC_2} \le \sqrt{3}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$ $(3)$.

*Giải (của tác giả Phạm Duy Khánh).* Vì $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{9}{a + b + c}$ và $3(a^2 + b^2 + c^2) \ge (a + b + c)^2$ nên $\dfrac{9}{\sqrt{a^2 + b^2 + c^2}} \le \sqrt{3}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$. Do đó từ $(1)$ suy ra $(3)$.

*Nhận xét.* Các bạn gửi bài giải đúng: **Bà Rịa – Vũng Tàu:** Phan Trung Kiên (12T1, THPT chuyên Lê Quý Đôn); **Bình Định:** Lê Gia Quang, Phan Trung Trực (10T, THPT chuyên Lê Quý Đôn), Nguyễn Thanh Hậu (11A1, THPT Tây Sơn); **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi); **Hưng Yên:** Trần Hữu Dương, Nguyễn Công Minh Đức, Lê Tuấn Nghĩa (10 Toán 1, THPT chuyên Hưng Yên); **Quảng Bình:** Nguyễn Trần Hoàng, Nguyễn Thị Thu Phương (11 Toán 2, THPT chuyên Võ Nguyên Giáp); **Quảng Nam:** Trần Thanh Khoa, Nguyễn Minh Tú (10/1, THPT chuyên Lê Thánh Tông); **Thừa Thiên Huế:** Trần Thị Thanh Thư (12T1, THPT chuyên Quốc học Huế).

*TẠ DUY PHƯỢNG*

---

### Bài T10/539
*Tìm hằng số lớn nhất $m$ sao cho với mỗi số $n$ nguyên dương bất kỳ luôn có tổng các ước số nguyên tố (không nhất thiết phân biệt) của $n$ sẽ không nhỏ hơn $m\ln n$.*

**Lời giải** *(dựa trên lời giải của tác giả)*. Xét khi $n > 1$. Ta có dạng phân tích tiêu chuẩn của $n$:
$$n = \prod_{i=1}^k p_i^{\alpha_i}$$
trong đó $p_1 < p_2 < \dots < p_k$ là các số nguyên tố phân biệt. Tổng các ước nguyên tố của $n$ (không nhất thiết phân biệt) là:
$$T(n) = \sum_{i=1}^k p_i\alpha_i \quad \text{và} \quad \ln n = \sum_{i=1}^k \alpha_i \ln p_i.$$

Chú ý rằng hàm số $\dfrac{x}{\ln x}$ đồng biến trên khoảng $(e; +\infty)$, do đó:
$$\frac{3}{\ln 3} < \frac{4}{\ln 4} = \frac{2}{\ln 2} < \frac{5}{\ln 5} < \dots$$
tức là $\dfrac{p_i}{\ln p_i} \ge \dfrac{3}{\ln 3}$ với mọi số nguyên tố $p_i$.

Đặt $k_0 = \dfrac{3}{\ln 3}$. Khi đó:
$$\frac{p_i}{\ln p_i} \ge \frac{3}{\ln 3} = k_0 \Rightarrow p_i \ge k_0 \ln p_i, \forall i \ge 1 \Rightarrow T(n) \ge k_0 \sum_{i=1}^k \alpha_i \ln p_i = k_0 \ln n \text{ với mọi } n > 1.$$

Giả sử $m$ là hằng số thỏa mãn $T(n) \ge m\ln n$ với mọi $n$. Lấy $n = 3$ ta có $\dfrac{3}{\ln 3} \ge m$. Vậy hằng số $m$ lớn nhất cần tìm là $k_0 = \dfrac{3}{\ln 3}$.

*Nhận xét.* Bài này chỉ có $3$ bạn tham gia giải, trong đó duy nhất bạn Trần Minh Hoàng (9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh) có lời giải đúng tuy hơi dài.

*ĐẶNG HÙNG THẮNG*

---

### Bài T11/539
*Tìm tất cả các hàm $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn: $f(x + yf(x)) = f(x) + xf(y)$, $\forall x, y \in \mathbb{R}^+$ $(1)$.*

**Lời giải** *(dựa theo ý tưởng của bạn Lê Bá Khang, 10/1, THPT chuyên Lê Thánh Tông, Quảng Nam)*.

Giả sử có hàm số $f(x)$ thỏa mãn $(1)$. Ta chứng minh nó là hàm đồng biến (tăng thực sự) trên $\mathbb{R}^+$. Thật vậy, khi $0 < x < y$ thì
$$f(y) = f\left(x + \frac{y - x}{f(x)} f(x)\right) = f(x) + xf\left(\frac{y - x}{f(x)}\right) > f(x).$$

Thay $x = 1$ vào $(1)$, ta được:
$$f(1 + yf(1)) = f(1) + f(y), \quad \forall y \in \mathbb{R}^+. \quad (2)$$

Nếu xảy ra $f(1) \ne 1$, thì ta thay $y = \dfrac{1}{1 - f(1)}$ (khi $f(1) < 1$; với $f(1) > 1$ lý luận tương tự) vào $(2)$ ta thu được:
$$f\left(\frac{1}{1 - f(1)}\right) = f(1) + f\left(\frac{1}{1 - f(1)}\right) \iff f(1) = 0,$$
mâu thuẫn với $f(1) > 0$. Vậy $f(1) = 1$. Từ $(2)$ suy ra $f(y + 1) = f(y) + 1$, $\forall y \in \mathbb{R}^+$.

Sử dụng đẳng thức $f(1) = 1$, bằng phương pháp quy nạp, ta thu được:
$$f(t) = t, \quad \forall t \in \mathbb{N}^*. \quad (3)$$

Ứng với mỗi $n \in \mathbb{N}^*$, thay $x = n$ vào $(1)$, ta được:
$$f(n + ny) = n + nf(y), \quad \forall y \in \mathbb{R}^+. \quad (4)$$

Thay $y = \dfrac{1}{n}$ ($n \in \mathbb{N}^*$) vào $(4)$, ta thu được:
$$f(n + 1) = n + nf\left(\frac{1}{n}\right) \iff n + 1 = n + nf\left(\frac{1}{n}\right) \iff f\left(\frac{1}{n}\right) = \frac{1}{n}, \quad \forall n \in \mathbb{N}^*. \quad (5)$$

Từ $(3)$ và $(5)$ ta thu được $f\left(\dfrac{m}{n}\right) = \dfrac{m}{n}$, $\forall m, n \in \mathbb{N}^*$ $(6)$.

Ứng với mỗi $t \in \mathbb{R}^+$, chọn $2$ dãy hữu tỷ dương $\{x_k\}$ tăng có giới hạn $\lim_{k\to\infty} x_k = t$ và dãy $\{y_l\}$ giảm có giới hạn $\lim_{l\to\infty} y_l = t$: $x_k \le t \le y_l$, $\forall k, l \in \mathbb{N}$. Từ tính đồng biến của $f(t)$ trên $\mathbb{R}^+$, suy ra:
$$f(x_k) \le f(t) \le f(y_l) \iff x_k \le f(t) \le y_l, \quad \forall k, l \in \mathbb{N}.$$
Chuyển qua giới hạn, ta thu được $\lim_{k\to\infty} x_k \le f(t) \le \lim_{l\to\infty} y_l \iff f(t) = t$, $\forall t \in \mathbb{R}^+$. Thử lại ta thấy hàm số này thỏa mãn điều kiện bài ra.

*Nhận xét.* Các bạn sau đây có lời giải đúng: **Bến Tre:** Đoàn Quang Đăng (12T, THPT chuyên Bến Tre); **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi); **Quảng Bình:** Nguyễn Trần Hoàng, Nguyễn Thị Thu Phương (11T2, THPT chuyên Võ Nguyên Giáp); **Quảng Nam:** Lê Bá Khang (10/1, THPT chuyên Lê Thánh Tông).

*NGUYỄN VĂN MẬU*

---

### Bài T12/539
*Cho tam giác nhọn $ABC$ ($AB < AC$), có các đường cao $BE, CF$ cắt nhau tại $H$. $M, N$ lần lượt là trung điểm của $AH, BC$. Đường tròn đường kính $AH$ cắt $AN$ tại điểm thứ hai là $U$ khác $A$. $EF$ cắt $AH$ tại $T$. $K$ là điểm đối xứng với $U$ qua $BC$. Chứng minh $KH, NT$ cắt nhau tại một điểm thuộc đường tròn ngoại tiếp tam giác $MBC$.*

**Lời giải.** Ta cần có một bổ đề.

*Bổ đề.* Cho tam giác $ABC$, $H$ là trực tâm. $Q$ là giao điểm thứ hai của $AH$ và đường tròn ngoại tiếp tam giác $ABC$. Khi đó $H$ và $Q$ đối xứng với nhau qua $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-06-t12.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/539">
</figure>

Trở lại giải bài toán trên. Gọi $P, D$ là giao điểm của $EF, AH$ và $BC$; $I$ là giao điểm thứ hai của $PM$ và đường tròn $(MBC)$; $Q$ là giao điểm thứ hai của $AH$ và đường tròn $(ABC)$; $J$ là giao điểm của $MN$ và $EF$.

Dễ thấy các bộ bốn điểm $(B, C, E, F)$, $(E, F, H, U)$ và $(H, U, N, D)$ cùng thuộc một đường tròn và $P$ là tâm đẳng phương của ba đường tròn này. Do đó $P, H, U$ thẳng hàng. Theo bổ đề trên, $H$ và $Q$ đối xứng với nhau qua $BC$. Vậy, chú ý rằng $U$ và $K$ đối xứng với nhau qua $BC$, suy ra $P, Q, K$ thẳng hàng.

Từ đó, chú ý rằng các bộ bốn điểm $(B, C, E, F)$ và $(H, U, E, F)$ cùng thuộc một đường tròn, suy ra:
$$\overline{PQ}\cdot\overline{PK} = \overline{PH}\cdot\overline{PU} = \overline{PE}\cdot\overline{PF} = \overline{PB}\cdot\overline{PC} = \overline{PM}\cdot\overline{PI}.$$

Do đó các bộ bốn điểm $(Q, K, M, I)$ và $(H, U, M, I)$ cùng thuộc một đường tròn. Từ đó, chú ý rằng tam giác $MHU$ cân tại $M$, suy ra:
$$(IM, IH) \equiv (UM, UH) \equiv (HU, HM) \equiv (HU, HQ) \equiv (QH, QK) \equiv (QM, QK) \equiv (IM, IK) \pmod{\pi}.$$
Điều đó có nghĩa là $I, H, K$ thẳng hàng $(1)$.

Dễ thấy $(EFTP) = (CBDP) = -1$, $ME = MF$, $NE = NF$. Do đó $J$ là trung điểm của $EF$ và $MJ \equiv MN \perp EF \equiv TJ$. Từ đó, chú ý rằng $N$ là trung điểm của $BC$, theo hệ thức Maclaurin, suy ra:
$$\overline{PT}\cdot\overline{PJ} = \overline{PE}\cdot\overline{PF} = \overline{PI}\cdot\overline{PM} = \overline{PB}\cdot\overline{PC} = \overline{PD}\cdot\overline{PN}.$$

Do đó các bộ bốn điểm $(T, J, I, M)$, $(T, J, D, N)$, $(I, M, D, N)$ cùng thuộc một đường tròn. Vậy ta có:
$$(IT, IM) \equiv (JT, JM) \equiv (JM, JT) \equiv (JN, JT) \equiv (DN, DT) \equiv (DN, DM) \equiv (IN, IM) \pmod{\pi}.$$
Điều đó có nghĩa là $I, T, N$ thẳng hàng $(2)$. Từ $(1)$ và $(2)$ suy ra đpcm.

*Nhận xét.* Các bạn có lời giải đúng: **Hà Nội:** Bùi Tiến Dũng (THPT chuyên Nguyễn Huệ); **Hưng Yên:** Lê Tuấn Nghĩa, Nguyễn Văn Khiêm (10T1, THPT chuyên Hưng Yên); **Hà Tĩnh:** Trần Minh Hoàng (9E, THCS Nguyễn Trãi); **Quảng Bình:** Nguyễn Trần Hoàng (11T2, THPT chuyên Võ Nguyên Giáp); **Quảng Nam:** Huỳnh Ngọc Anh (10/1, THPT chuyên Lê Thánh Tông); **Bình Định:** Nguyễn Huy Hoàng (12T, THPT chuyên Lê Quý Đôn); **Bà Rịa – Vũng Tàu:** Phan Trung Kiên (12T1, THPT chuyên Lê Quý Đôn); **Đồng Nai:** Phí Công Tuấn (10T, THPT Lương Thế Vinh); **Sóc Trăng:** Phạm Nguyên Khang (10T2, THPT chuyên Nguyễn Thị Minh Khai).

*NGUYỄN MINH HÀ*

---

### Bài L1/539
*Một con lắc lò xo đặt trên mặt phẳng nằm ngang gồm lò xo nhẹ có độ cứng $20\text{ N/m}$ và vật nhỏ khối lượng $400\text{ g}$. Hệ số ma sát trượt giữa vật và mặt phẳng ngang là $0{,}1$. Ban đầu giữ vật ở vị trí lò xo bị dãn $6\text{ cm}$ rồi buông nhẹ để con lắc dao động tắt dần. Lấy $g = 10\text{ m/s}^2$. Kể từ lúc buông vật cho đến thời điểm tốc độ của vật bắt đầu giảm, thế năng của con lắc lò xo đã giảm một lượng bằng bao nhiêu?*

**Lời giải.** Tại $O$, $F_{\text{đh}} = F_{\text{msn}} \iff kx_0 = \mu mg \Rightarrow x_0 = \dfrac{\mu mg}{k} = \dfrac{0{,}1 \cdot 0{,}4 \cdot 10}{20} = 0{,}02\text{ m} = 2\text{ cm}$.

Ngay sau khi qua vị trí cân bằng $O$ thì tốc độ bắt đầu giảm, thế năng của con lắc lò xo giảm:
$$\Delta W_t = \frac{1}{2}kA^2 - \frac{1}{2}kx_0^2 = \frac{1}{2}\cdot 20\cdot (0{,}06)^2 - \frac{1}{2}\cdot 20\cdot (0{,}02)^2 = 0{,}032\text{ J} = 32\text{ mJ}.$$

*Nhận xét.* Rất tiếc đã không có bạn nào có câu trả lời đúng cho đề ra kì này.

*ĐINH THỊ THÁI QUỲNH*

---

### Bài L2/539
*Đặt điện áp xoay chiều $U_0 = 100\sqrt{2}\text{ V}$ không đổi vào hai đầu đoạn mạch $RLC$ nối tiếp, cuộn dây thuần cảm. Khi nối tắt tụ điện $C$ thì điện áp hiệu dụng giữa hai đầu điện trở $R$ tăng $2$ lần và dòng điện trong hai trường hợp vuông pha với nhau. Điện áp hiệu dụng giữa hai đầu điện trở khi chưa nối tắt với tụ điện là bao nhiêu?*

**Lời giải.** Ta có:
$$U'_R = 2U_R \Rightarrow I' = 2I \Rightarrow Z_2 = \frac{Z_1}{2} \Rightarrow \cos\varphi_2 = 2\cos\varphi_1. \quad (1)$$

Theo đề bài: $\varphi_1 + \varphi_2 = 90^\circ \Rightarrow \cos\varphi_2 = \sin\varphi_1$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\tan\varphi_1 = 2 \Rightarrow \cos\varphi_1 = \dfrac{1}{\sqrt{1 + \tan^2\varphi_1}} = \dfrac{1}{\sqrt{1 + 4}} = \dfrac{1}{\sqrt{5}}$;
$$U_R = IR = \frac{U}{Z_1}R = U\cos\varphi_1 = 100 \cdot \frac{1}{\sqrt{5}} \approx 44{,}7\text{ V}.$$

*Nhận xét.* Rất tiếc đã không có bạn nào có câu trả lời đúng cho đề ra kì này.

*NGUYỄN XUÂN QUANG*
