---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 429)"
slug: "09-giai-bai-ky-truoc-429"
section: "Giải bài kì trước"
author: "Các cộng tác viên TH&TT"
issue: 433
month: "7"
year: 2013
magazine_pages: "18–28"
pages: "18–28"
lang: vi
permalink: /thtt/433/09-giai-bai-ky-truoc-429/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước số 429">
</figure>

### ★ Bài T1/429.
*Tìm độ dài cạnh hình vuông. Biết rằng nó là số nguyên; diện tích của hình vuông là số nguyên có $4$ chữ số, trong đó các chữ số hàng đơn vị, hàng chục và hàng trăm giống nhau.*

**Lời giải.** Theo giả thiết diện tích hình vuông cạnh $x$ là số (viết trong hệ thập phân) có dạng $\overline{accc} = x^2$ với $a \ne 0$. Chữ số tận cùng $c$ của số chính phương chỉ có thể là $0, 1, 4, 5, 6, 9$ (*).

Ta xét chữ số $c$ lẻ hoặc chẵn:

a) Nếu $c$ là chữ số lẻ thì $x$ là số lẻ, nên $\overline{accc} = x^2 = (2k+1)^2 = 4k(k+1) + 1$.
Vì $\overline{accc} = 100\overline{ac} + \overline{cc}$ nên chỉ cần xét $\overline{cc} = 11c = 8c + 3c$. Số này chia cho $4$ phải dư $1$ nên $c$ chia cho $4$ dư $3$, tức là $c$ bằng $3$ hoặc $7$, nhưng theo (*) điều này không xảy ra.

b) Nếu $c$ là chữ số chẵn thì $x$ là số chẵn nên $\overline{accc} = x^2 = (2k)^2 = 4k^2$.
Từ đó $\overline{cc} = 11c$ phải chia hết cho $4$, suy ra $c$ bằng $0$ hoặc $4$ (theo (*) $c$ không thể là $8$).
- Với $c = 0$ thì $\overline{a000} = 10^2 \cdot 2 \cdot 5 \cdot a = x^2$, nhưng không có chữ số $a$ nào thỏa mãn điều này.
- Với $c = 4$ ta có $\overline{a444} = x^2$.
Nếu $x$ chia hết cho $3$ thì $x^2$ chia hết cho $9$, suy ra $a + 12$ phải chia hết cho $9$, do đó $a = 6$, nhưng số $6444 = 6^2 \cdot 179$ không là số chính phương.
Nếu $x$ không chia hết cho $3$ thì $x^2$ chia $3$ dư $1$, do đó $a$ chỉ có thể là $1, 4, 7$. Các số $4444$ và $7444$ không là số chính phương, còn lại $1444 = 38^2$.

Vậy cạnh hình vuông bằng $38$ (đơn vị dài). $\blacksquare$

**➤ Nhận xét.** Nhiều bạn viết dài do thử quá nhiều trường hợp. *(Tuyên dương các bạn có lời giải đúng, gọn tại Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh.)*
*VIỆT HẢI*

---

### ★ Bài T2/429.
*Tìm $a_1, a_2, a_3, a_4, a_5, a_6, a_7$ biết rằng $2a_1 = 3a_2$; $2a_3 = 3a_4$; $5a_4 = 2a_5$; $2a_5 = 5a_6$; $2a_6 = 3a_7$; $2a_7 = 3a_1$ và $a_1 + a_2 + a_3 + a_4 + a_5 + a_6 + a_7 = 400$.*

**Lời giải.** Từ $2a_7 = 3a_1$ suy ra $a_7 = \dfrac{3}{2}a_1$;
$2a_6 = 3a_7 \Rightarrow a_6 = \dfrac{3}{2}a_7 = \dfrac{3}{2} \cdot \dfrac{3}{2}a_1 = \dfrac{9}{4}a_1$;
$2a_5 = 5a_6 \Rightarrow a_5 = \dfrac{5}{2}a_6 = \dfrac{5}{2} \cdot \dfrac{9}{4}a_1 = \dfrac{45}{8}a_1$;
$5a_4 = 2a_5 \Rightarrow a_4 = \dfrac{2}{5}a_5 = \dfrac{2}{5} \cdot \dfrac{45}{8}a_1 = \dfrac{9}{4}a_1$;
$2a_3 = 3a_4 \Rightarrow a_3 = \dfrac{3}{2}a_4 = \dfrac{3}{2} \cdot \dfrac{9}{4}a_1 = \dfrac{27}{8}a_1$;
$2a_1 = 3a_2 \Rightarrow a_2 = \dfrac{2}{3}a_1$.

Từ các kết quả trên và giả thiết suy ra

$$a_1 + \frac{2}{3}a_1 + \frac{27}{8}a_1 + \frac{9}{4}a_1 + \frac{45}{8}a_1 + \frac{9}{4}a_1 + \frac{3}{2}a_1 = 400 \Leftrightarrow \frac{50}{3}a_1 = 400 \Leftrightarrow a_1 = 24.$$

Từ đó $a_2 = 16$; $a_3 = 81$; $a_4 = 54$; $a_5 = 135$; $a_6 = 54$; $a_7 = 36$. $\blacksquare$

**➤ Nhận xét.** Nhiều bạn tham gia giải và tìm ra kết quả đúng. Ngoài cách giải trên đây, một số bạn còn dùng phương pháp quy đồng mẫu số và áp dụng tính chất của dãy tỉ số bằng nhau. *(Tuyên dương các bạn có lời giải ngắn gọn, rõ ràng tại Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Ngãi, TP. Hồ Chí Minh.)*
*NGUYỄN XUÂN BÌNH*

---

### ★ Bài T3/429.
*Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn phương trình*

$$x^2(x^2 + y^2) = y^{p+1} \tag{*}$$

*trong đó $p$ là số nguyên tố.*

**Lời giải.** Đặt $x^2 = t$, $t \ge 0$. Khi đó (*) có dạng $t^2 + y^2 t - y^{p+1} = 0 \Rightarrow \Delta_t = y^4 + 4y^{p+1}$.

- Nếu $p = 2$ thì $\Delta_t = y^4 + 4y^3 = y^2 \cdot y(y+4)$.
$x \in \mathbb{Z} \Rightarrow t \in \mathbb{Z} \Rightarrow \Delta_t$ phải là số chính phương $\Rightarrow y(y+4) = a^2$ ($a \in \mathbb{Z}$) $\Leftrightarrow y^2 + 4y - a^2 = 0 \Leftrightarrow (y+2-a)(y+2+a) = 4$.
Do $(y+2-a) - (y+2+a) = -2a \;\vdots\; 2$ nên $y+2-a$ và $y+2+a$ có cùng tính chẵn lẻ. Do đó ta có

$$\left[\begin{aligned} &y+2-a = y+2+a = 2 \\ &y+2-a = y+2+a = -2 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &y = a = 0 \\ &y = -4; a = 0. \end{aligned}\right.$$

Với $y = 0$, thì $t = 0$ suy ra $x = 0$. Với $y = -4$ thì $t = -8$ (không thỏa mãn $t \ge 0$).

- Nếu $p \ge 3$, đặt $p = 2n+1$, $n \in \mathbb{N}, n \ge 1$. Khi đó $\Delta_t = y^4 + 4y^{2n+2} = y^4(1 + 4y^{2n-2})$.
Để $\Delta_t$ là số chính phương thì $1 + 4y^{2n-2} = m^2$ ($m \in \mathbb{Z}$) $\Leftrightarrow (m - 2y^{n-1})(m + 2y^{n-1}) = 1$.
Vì $m - 2y^{n-1}$ và $m + 2y^{n-1}$ cùng tính chẵn lẻ nên

$$\left[\begin{aligned} &m - 2y^{n-1} = m + 2y^{n-1} = 1 \\ &m - 2y^{n-1} = m + 2y^{n-1} = -1 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &y = 0; m = 1 \\ &y = 0; m = -1. \end{aligned}\right.$$

Với $y = 0$ ta tìm được $x = 0$. Vậy cặp số nguyên $(x; y)$ thỏa mãn phương trình (*) là $(0; 0)$. $\blacksquare$

**➤ Nhận xét.** Đây là bài toán khá hay về phương trình nghiệm nguyên, điểm mấu chốt của bài toán là biết vận dụng tính chất của lũy thừa bậc chẵn. *(Tuyên dương các bạn tại Vĩnh Phúc, Phú Thọ.)*
*TRẦN HỮU NAM*

---

### ★ Bài T4/429.
*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = xy + yz + zx - xyz$, trong đó $x, y, z$ là các số thực không âm thỏa mãn điều kiện $x^2 + y^2 + z^2 = 3$.*

**Lời giải.** Do vai trò của $x, y, z$ là như nhau, nên không mất tính tổng quát ta có thể giả sử $x \ge y \ge z \ge 0$. Khi đó $3 = x^2 + y^2 + z^2 \ge 3z^2 \Rightarrow z^2 \le 1 \Rightarrow 0 \le z \le 1$.

Suy ra $P = xy(1-z) + yz + zx \ge 0$. $P = 0$ chẳng hạn khi $x = \sqrt{3}; y = z = 0$. Vậy giá trị nhỏ nhất của $P$ là $0$.

Mặt khác $P = xy(1-z) + z(y+x)$. Áp dụng BĐT Cauchy cho hai số không âm, ta có

$$xy \le \frac{x^2+y^2}{2} = \frac{3-z^2}{2}; \qquad x + y = x \cdot 1 + y \cdot 1 \le \frac{x^2+1}{2} + \frac{y^2+1}{2} = \frac{5-z^2}{2}.$$

Do đó

$$P \le \frac{(3-z^2)(1-z)}{2} + \frac{z(5-z^2)}{2} = \frac{3 - z^2 + 2z}{2} = \frac{4 - (z-1)^2}{2} \le 2.$$

$P = 2$ chẳng hạn khi $x = y = z = 1$. Vậy giá trị lớn nhất của $P$ là $2$. $\blacksquare$

**➤ Nhận xét.** 1) Việc tìm giá trị lớn nhất của $P$ có thể làm cách khác như sau: Trong ba số $x-1, y-1$ và $z-1$ luôn có hai số không âm hoặc không dương nên tích của hai số đó không âm. Chẳng hạn $(x-1)(y-1) \ge 0$, mà $z \ge 0$ nên $(x-1)(y-1)z \ge 0 \Leftrightarrow xyz \ge xz + yz - z$. Suy ra $P \le xy + yz + zx - (xz + yz - z) = xy + z \le \dfrac{x^2+y^2}{2} + \dfrac{z^2+1}{2} = \dfrac{x^2+y^2+z^2+1}{2} = 2$. $P = 2$ tại $x = y = z = 1$.
2) Một số bạn đã sử dụng BĐT Cauchy cho ba số hoặc BĐT Schur (mà không chứng minh) là vượt quá chương trình của cấp THCS. *(Tuyên dương các bạn tại Phú Thọ, Hà Nam, Nghệ An, Thanh Hóa, Quảng Ngãi, TP. Hồ Chí Minh.)*
*PHẠM THỊ BẠCH NGỌC*

---

### ★ Bài T5/429.
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có các góc $\widehat{BAC} = 70^\circ$ và $\widehat{ACB} = 50^\circ$. Trên $(O)$ ta lấy năm điểm $M, N, P, Q$ và $R$ sao cho $PA = AB = BR$, $QB = BC = CM$ và $NC = CA = AN$. Gọi $S$ là giao điểm của dây cung $NQ$ và đường kính $PP'$ của $(O)$. Chứng minh rằng $\triangle NRS \sim \triangle NQR$.*

**Lời giải.** *(Theo bạn Phan Đức Nhật Minh, 9A, THCS TTr Sông Thao, Cẩm Khê, Phú Thọ).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-09-t5-429.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/429">
</figure>

Trong lời giải này, khi viết $\text{sđ}\;\widehat{XY}$ được hiểu là $\text{sđ}\;\widehat{XY} < 180^\circ$.

Từ giả thiết $\widehat{BAC} = 70^\circ$, $\widehat{ACB} = 50^\circ$ ta có $\text{sđ}\;\widehat{BC} = 140^\circ$; $\text{sđ}\;\widehat{AB} = 100^\circ$; $\text{sđ}\;\widehat{AC} = 120^\circ$.

Do $PA = AB = BR$ nên $\text{sđ}\;\widehat{PA} = \text{sđ}\;\widehat{AB} = \text{sđ}\;\widehat{BR} = 100^\circ$; từ $QB = BC = CM$, suy ra $\text{sđ}\;\widehat{QB} = \text{sđ}\;\widehat{BC} = \text{sđ}\;\widehat{CM} = 140^\circ$; từ $NC = CA = AN$, suy ra $\text{sđ}\;\widehat{NC} = \text{sđ}\;\widehat{CA} = \text{sđ}\;\widehat{AN} = 120^\circ$.

Do đó $\text{sđ}\;\widehat{CR} = \text{sđ}\;\widehat{BC} - \text{sđ}\;\widehat{BR} = 40^\circ$, suy ra $\text{sđ}\;\widehat{NR} = \text{sđ}\;\widehat{CN} - \text{sđ}\;\widehat{CR} = 80^\circ$.
$\text{sđ}\;\widehat{QR} = 360^\circ - \text{sđ}\;\widehat{QB} - \text{sđ}\;\widehat{BR} = 120^\circ$.
$\text{sđ}\;\widehat{PR} = 360^\circ - \text{sđ}\;\widehat{AP} - \text{sđ}\;\widehat{AB} - \text{sđ}\;\widehat{BR} = 60^\circ$.
Suy ra $\text{sđ}\;\widehat{PQ} = \text{sđ}\;\widehat{QR} - \text{sđ}\;\widehat{PR} = 60^\circ$.

Vì vậy $\widehat{PQ} = \widehat{PR} \Rightarrow PQ = PR$. Từ đó dễ thấy $QR \perp PP'$, suy ra $SQ = SR$, hay tam giác $SQR$ cân tại $S$. Vậy nên $\widehat{QSR} = 180^\circ - 2\widehat{NQR} = 180^\circ - \text{sđ}\;\widehat{NR} = 100^\circ$.

Mặt khác $\widehat{QSR} = \widehat{SNR} + \widehat{SRN} = \dfrac{1}{2}\text{sđ}\;\widehat{QR} + \widehat{SRN} = 60^\circ + \widehat{SRN} \Rightarrow \widehat{SRN} = 40^\circ$.

Suy ra $\widehat{SRN} = \widehat{RQN} = 40^\circ$. Từ đó $\triangle NRS \sim \triangle NQR$ (g.g). $\blacksquare$

**➤ Nhận xét.** Số lời giải gửi về Tòa soạn không nhiều. *(Ngoài bạn Minh, tuyên dương các bạn tại Vĩnh Phúc, Phú Thọ, Thanh Hóa, Nghệ An.)*
*HỒ QUANG VINH*

---

### ★ Bài T6/429.
*Giải phương trình $x^3 - 3x = \sqrt{x+2}$.*

**Lời giải.** Điều kiện $x \ge -2$.

Nếu $x > 2$ ta có $x^3 - 3x = x + x(x^2-4) = x + x(x-2)(x+2) > x > \sqrt{x+2}$ nên khi $x > 2$ phương trình đã cho vô nghiệm.

Vậy $-2 \le x \le 2$. Đặt $x = 2\cos\alpha$, với $0 \le \alpha \le \pi$. Khi đó phương trình đã cho trở thành

$$8\cos^3\alpha - 6\cos\alpha = \sqrt{2 + 2\cos\alpha} \Leftrightarrow 2\cos 3\alpha = 2\left|\cos\frac{\alpha}{2}\right|. \tag{*}$$

Do $0 \le \alpha \le \pi$, nên $\cos\dfrac{\alpha}{2} \ge 0$, từ (*) ta suy ra

$$\cos 3\alpha = \cos\frac{\alpha}{2} \Leftrightarrow \left[\begin{aligned} &3\alpha = \frac{\alpha}{2} + k2\pi \\ &3\alpha = -\frac{\alpha}{2} + k2\pi \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &\alpha = \frac{k4\pi}{5} \\ &\alpha = \frac{k4\pi}{7} \end{aligned}\right. \quad (k \in \mathbb{Z}).$$

Do $0 \le \alpha \le \pi$, nên từ trên ta suy ra $\alpha = 0$; $\alpha = \dfrac{4\pi}{5}$; $\alpha = \dfrac{4\pi}{7}$.

Vậy phương trình đã cho có ba nghiệm là $x = 2$; $x = 2\cos\dfrac{4\pi}{5}$; $x = 2\cos\dfrac{4\pi}{7}$. $\blacksquare$

**➤ Nhận xét.** Các lời giải đúng phần lớn đều đi theo hướng tương tự như trên. *(Tuyên dương các bạn có lời giải tốt trên cả nước.)*
*TẠ NGỌC TRÍ*

---

### ★ Bài T7/429.
*Tính các góc của tam giác $ABC$ sao cho biểu thức $T = -3\tan\dfrac{C}{2} + 4(\sin^2 A - \sin^2 B)$ đạt giá trị lớn nhất.*

**Lời giải.** Từ $2\sin^2 A = 1 - \cos 2A$; $2\sin^2 B = 1 - \cos 2B$ và lưu ý rằng $\sin(A+B) = \sin C > 0$; $\sin(A-B) \le 1$; ta có

$$4(\sin^2 A - \sin^2 B) = 2(\cos 2B - \cos 2A) = 4\sin(A+B)\sin(A-B) = 4\sin C \sin(A-B) \le 4\sin C.$$

Đẳng thức xảy ra khi và chỉ khi $\sin(A-B) = 1$. Do đó

$$T = -3\tan\frac{C}{2} + 4(\sin^2 A - \sin^2 B) \le -3\tan\frac{C}{2} + 4\sin C. \tag{1}$$

Đặt $t = \tan\dfrac{C}{2}$, ta có $t > 0$; $\sin C = \dfrac{2t}{1+t^2}$ (2). Từ (1) và (2) suy ra $T \le -3t + \dfrac{8t}{1+t^2}$.

Xét hàm số $f(t) = -3t + \dfrac{8t}{1+t^2}$, $t \in (0; +\infty)$;

$$f'(t) = -3 + \frac{8(1-t^2)}{(1+t^2)^2} = \frac{(1-3t^2)(t^2+5)}{(1+t^2)^2}; \qquad f'(t) = 0 \Leftrightarrow t = \frac{1}{\sqrt{3}} \;(t > 0).$$

| $t$ | $0$ | | $\frac{1}{\sqrt{3}}$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $f'(t)$ | | $+$ | $0$ | $-$ | |
| $f(t)$ | $0$ | $\nearrow$ | $\sqrt{3}$ | $\searrow$ | $-\infty$ |

Từ bảng biến thiên suy ra $T \le \sqrt{3}$. $T = \sqrt{3} \Leftrightarrow t = \dfrac{1}{\sqrt{3}}$, do đó

$$\begin{cases} \sin(A-B) = 1 \\ \tan\dfrac{C}{2} = \dfrac{1}{\sqrt{3}} \end{cases} \Leftrightarrow \begin{cases} A - B = 90^\circ \\ \dfrac{C}{2} = 30^\circ \end{cases} \Leftrightarrow \begin{cases} A = 105^\circ \\ B = 15^\circ \\ C = 60^\circ. \end{cases}$$

Vậy $\max T = \sqrt{3}$, khi $A = 105^\circ; B = 15^\circ; C = 60^\circ$. $\blacksquare$

**➤ Nhận xét.** Hầu hết các bạn giải bài toán theo cách trên. *(Tuyên dương các bạn có lời giải tốt.)*
*NGUYỄN ANH DŨNG*

---

### ★ Bài T8/429.
*Cho hình chóp $S.ABC$ có $SA, SB, SC$ đôi một vuông góc với nhau, $SA = a, SB = b, SC = c$. Gọi $H$ là hình chiếu vuông góc của $S$ lên mặt phẳng $ABC$. Chứng minh rằng*

$$aS_{HBC} + bS_{HAC} + cS_{HAB} \le \frac{abc\sqrt{3}}{2}.$$

**Lời giải.** Gọi $M$ là giao điểm của $AH$ với $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-09-t8-429.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/429">
</figure>

Ta có $SH \perp (ABC)$ nên $SH \perp BC$, $SA \perp (SBC)$ nên $SA \perp BC$. Suy ra $BC \perp (SAH)$, dẫn đến $BC \perp AM$, $BC \perp SM$. Khi đó, theo định lí hình chiếu,

$$\frac{S_{HBC}}{S_{SBC}} = \cos\widehat{SMH} = \sin\widehat{SAH} = \frac{SH}{SA}.$$

Tương tự có $\dfrac{S_{HCA}}{S_{SCA}} = \dfrac{SH}{SB}$; $\dfrac{S_{HAB}}{S_{SAB}} = \dfrac{SH}{SC}$. Suy ra

$$aS_{HBC} + bS_{HAC} + cS_{HAB} = \frac{abc}{2}\left(\frac{SH}{SA} + \frac{SH}{SB} + \frac{SH}{SC}\right). \tag{1}$$

Mặt khác, theo BĐT Bunyakovsky có

$$\left(\frac{SH}{SA} + \frac{SH}{SB} + \frac{SH}{SC}\right)^2 \le 3\left(\frac{SH^2}{SA^2} + \frac{SH^2}{SB^2} + \frac{SH^2}{SC^2}\right) = 3.$$

Suy ra $\dfrac{SH}{SA} + \dfrac{SH}{SB} + \dfrac{SH}{SC} \le \sqrt{3}$ (2). Từ (1) và (2) suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

*NGUYỄN THANH HỒNG*

---

### ★ Bài T9/429.
*Cho $p$ là số nguyên tố lẻ và hai số nguyên dương $x, y$ thay đổi thỏa mãn $\sqrt{x} + \sqrt{y} \le \sqrt{2p}$. Tìm giá trị nhỏ nhất của biểu thức $A = \sqrt{2p} - \sqrt{x} - \sqrt{y}$.*

**Lời giải.** *(Theo bạn Nguyễn Hải Linh Chi, 11 Toán 1, THPT chuyên Thái Bình, Thái Bình).*

Từ điều kiện suy ra $A \ge 0$. Nếu $A = 0$ thì $y = (\sqrt{2p} - \sqrt{x})^2 = 2p + x - 2\sqrt{2px}$ nên $2px$ là số chính phương. Ta có $2px = k^2$ ($k \in \mathbb{N}$) $\Rightarrow k \;\vdots\; p$, $k \;\vdots\; 2$ tức là $k = 2pt$ ($t \in \mathbb{N}$). Suy ra $x = 2pt^2 \Rightarrow x \ge 2p$. Điều này không xảy ra vì $x < 2p$.

Vậy $A > 0$, suy ra $\sqrt{x} + \sqrt{y} < \sqrt{2p}$.

Gọi $z$ là số nguyên dương nhỏ nhất lớn hơn $2\sqrt{xy}$ (tức là $z = [2\sqrt{xy}] + 1$). Ta có:
- $z^2 > 4xy \Rightarrow z^2 - 1 \ge 4xy \Rightarrow 2\sqrt{xy} \le \sqrt{z^2 - 1}$ (1)
- $2\sqrt{xy} + x + y = (\sqrt{x} + \sqrt{y})^2 < 2p \Rightarrow x + y < 2p - 2\sqrt{xy} < 2p - z$ (do định nghĩa của $z$) (2)
- $4\sqrt{xy} \le (\sqrt{x} + \sqrt{y})^2 < 2p \Rightarrow 2\sqrt{xy} < p \Rightarrow z \le p$ (do định nghĩa của $z$) (3)

Từ (1), (2) và (3) ta có

$$\begin{aligned}
(\sqrt{x}+\sqrt{y})^2 &= x + y + 2\sqrt{xy} \le 2p - z + \sqrt{z^2-1} = 2p - (z - \sqrt{z^2-1}) \\
&= 2p - \frac{1}{z + \sqrt{z^2-1}} \le 2p - \frac{1}{p + \sqrt{p^2-1}} = 2p - (p - \sqrt{p^2-1}) \\
&= p + \sqrt{p^2-1} = \left(\sqrt{\frac{p-1}{2}} + \sqrt{\frac{p+1}{2}}\right)^2.
\end{aligned}$$

$\Rightarrow \sqrt{x} + \sqrt{y} \le \sqrt{\dfrac{p-1}{2}} + \sqrt{\dfrac{p+1}{2}}$. Do đó $A \ge \sqrt{2p} - \sqrt{\dfrac{p-1}{2}} - \sqrt{\dfrac{p+1}{2}}$.

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} z^2 - 1 = 4xy \\ z = 2p - x - y \\ z = p \end{cases} \Leftrightarrow \begin{cases} 4xy = p^2 - 1 \\ x + y = p \\ z = p \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{p-1}{2} \\ y = \dfrac{p+1}{2} \end{cases} \quad (\text{hoặc hoán vị}).$$

Vậy $\min A = \sqrt{2p} - \sqrt{\dfrac{p-1}{2}} - \sqrt{\dfrac{p+1}{2}}$. $\blacksquare$

*ĐẶNG HÙNG THẮNG*

---

### ★ Bài T10/429.
*Tồn tại hay không hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn điều kiện*

$$f(mf(n)) = n + f(2013m), \quad \forall m, n \in \mathbb{N}^* \tag{1}$$

**Lời giải.** Trước hết, ta chứng minh nếu $f$ thỏa mãn (1) thì $f$ là đơn ánh trong $\mathbb{N}^*$. Thật vậy, nếu $f(n_1) = f(n_2)$ với $n_1, n_2 \in \mathbb{N}^*$ thì từ (1) ta có $f(mf(n_1)) = f(mf(n_2)), \forall m \in \mathbb{N}^*$ hay $n_1 + f(2013m) = n_2 + f(2013m) \Leftrightarrow n_1 = n_2$.

Trong (1) cho $m = 2013$ ta được $f(2013f(n)) = n + f(2013^2)$ với $\forall n \in \mathbb{N}^*$.

Tiếp theo, trong (1) thay $m$ bởi $f(m)$ ta nhận được

$$f(f(m)f(n)) = n + f(2013f(m)) = n + m + f(2013^2) = f(2013f(m+n)), \quad \forall m, n \in \mathbb{N}^*.$$

Từ tính đơn ánh của $f$ suy ra $f(m)f(n) = 2013f(m+n)$, $\forall m, n \in \mathbb{N}^*$.

Do đó $f(1)f(n) = 2013f(n+1)$, $\forall n \in \mathbb{N}^*$ hay $f(n+1) = \dfrac{f(1)}{2013}f(n) = \dots = \left(\dfrac{f(1)}{2013}\right)^n f(1)$, $n \in \mathbb{N}^*$.

Suy ra $f(n) = 2013 a^n$, trong đó $a = \dfrac{f(1)}{2013}$.

Thử lại, ta thấy hàm số dạng này không thỏa mãn (1). Vậy không tồn tại hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn điều kiện (1). $\blacksquare$

*NGUYỄN VĂN MẬU*

---

### ★ Bài T11/429.
*Cho $a, b, c$ là các số thực không âm thỏa mãn $\max\{a, b, c\} \le 4\min\{a, b, c\}$. Chứng minh rằng*

$$2(a+b+c)(ab+bc+ca)^2 \ge 9abc(a^2+b^2+c^2+ab+bc+ca).$$

**Lời giải.** Ta có

$$\begin{aligned}
&2(a+b+c)(ab+bc+ca)^2 - 9abc(a^2+b^2+c^2+ab+bc+ca) \\
&= 2(ab+bc+ca)((a+b+c)(ab+bc+ca) - 9abc) - 9abc(a^2+b^2+c^2-ab-bc-ca) \\
&= 2(ab+bc+ca)(a(b-c)^2 + b(c-a)^2 + c(a-b)^2) - \frac{9}{2}abc((a-b)^2 + (b-c)^2 + (c-a)^2) \\
&= \frac{1}{2}\big(S_a(b-c)^2 + S_b(c-a)^2 + S_c(a-b)^2\big),
\end{aligned}$$

trong đó $S_a = 4(ab+bc+ca)a - 9abc$; $S_b = 4(ab+bc+ca)b - 9abc$; $S_c = 4(ab+bc+ca)c - 9abc$.

Do vai trò của $a, b, c$ trong bài toán như nhau, không mất tính tổng quát ta giả sử $c \le b \le a$. Theo giả thiết thì $a \le 4c$.

Ta có $S_c \le S_b \le S_a$, $S_b = b(c(4b-a) + 4a(b-c)) \ge 0$ và

$$S_b + S_c = 4ab^2 + 4b^2c + 4bc^2 + 4c^2a - 10abc = 4a(b-c)^2 + 2bc(2b+2c-a) \ge 0.$$

Bởi vậy

$$\begin{aligned}
S_a(b-c)^2 + S_b(c-a)^2 + S_c(a-b)^2
&= S_a(b-c)^2 + S_b((a-b)+(b-c))^2 + S_c(a-b)^2 \\
&= (S_a + S_b)(b-c)^2 + 2S_b(a-b)(b-c) + (S_b + S_c)(a-b)^2 \ge 0.
\end{aligned}$$

Bất đẳng thức đã cho được chứng minh. Đẳng thức xảy ra khi và chỉ khi hoặc $a = b = c$ hoặc $b = c = \dfrac{a}{4}$ và các hoán vị. $\blacksquare$

*NGUYỄN MINH ĐỨC*

---

### ★ Bài T12/429.
*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$; $I$ là tâm đường tròn nội tiếp. $AI, BI, CI$ theo thứ tự lại cắt $(O)$ tại $A_1, B_1, C_1$. $A_1C_1, A_1B_1$ theo thứ tự cắt $BC$ tại $M, N$. $B_1A_1, B_1C_1$ theo thứ tự cắt $CA$ tại $P, Q$. $C_1B_1, C_1A_1$ theo thứ tự cắt $AB$ tại $R, S$. Chứng minh rằng $S_{MNPQRS} \le \dfrac{2}{3}S_{A_1B_1C_1}$.*

**Lời giải.** Ta thấy bài trên là trường hợp đặc biệt của bài toán sau.

**Bài T12'.** *Cho tam giác $ABC$ và điểm $I = \left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$ ($0 < \alpha, \beta, \gamma < \dfrac{1}{2}$; $\sum \alpha = 1$). Các cặp điểm $M, N$; $P, Q$; $R, S$ theo thứ tự thuộc các cạnh $BC, CA, AB$ sao cho $SP, NR, QM$ cùng đi qua $I$ và theo thứ tự song song với $BC, CA, AB$. Các đường thẳng $SM, NP, QR$ theo thứ tự cắt các đường thẳng $NP, QR, SM$ tại $A_1, B_1, C_1$. Chứng minh rằng $S_{MNPQRS} \le \dfrac{2}{3}S_{A_1B_1C_1}$.*

*Chú ý.* Kí hiệu $\left[\dfrac{A_1}{\alpha_1}, \dfrac{A_2}{\alpha_2}, \dots, \dfrac{A_n}{\alpha_n}\right]$ là tâm tỉ cự của hệ điểm $A_1, A_2, \dots, A_n$ với các trọng lượng tương ứng là $\alpha_1, \alpha_2, \dots, \alpha_n$.

Để giải bài T12', ta cần có hai bổ đề.

**Bổ đề 1.** *Cho tam giác $ABC$ và điểm $I = \left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$ ($\sum \alpha = 1$). $X = AI \cap BC$. Khi đó $\dfrac{\overline{IX}}{\overline{IA}} = -\dfrac{\alpha}{1-\alpha}$; $\dfrac{\overline{XI}}{\overline{XA}} = \alpha$.*

*Chứng minh.* Qua phép chiếu song song phương $BC$ xuống đường thẳng $AI$, ta có $I = \left[\dfrac{A}{\alpha}, \dfrac{X}{\beta}, \dfrac{X}{\gamma}\right] = \left[\dfrac{A}{\alpha}, \dfrac{X}{\beta+\gamma}\right] = \left[\dfrac{A}{\alpha}, \dfrac{X}{1-\alpha}\right]$. Do đó $\dfrac{\overline{IX}}{\overline{IA}} = -\dfrac{\alpha}{1-\alpha}$; $\dfrac{\overline{XI}}{\overline{XA}} = \dfrac{-\overline{IX}}{\overline{IA}-\overline{IX}} = \dfrac{\alpha}{1-\alpha+\alpha} = \alpha$.

**Bổ đề 2.** *Nếu $0 < \alpha, \beta, \gamma < \dfrac{1}{2}$; $\sum \alpha = 1$ thì $\sum \dfrac{\alpha^3}{1-2\alpha} \ge \dfrac{1}{2}(1 - \sum \beta\gamma)$.*

*Chứng minh.* Theo BĐT Cauchy–Schwarz và BĐT Cauchy, có

$$\begin{aligned}
\sum \frac{\alpha^3}{1-2\alpha} &= \frac{(\sum \alpha - 2\sum \alpha^2)\left(\sum \dfrac{\alpha^4}{\alpha - 2\alpha^2}\right)}{\sum \alpha - 2\sum \alpha^2} \ge \frac{(\sum \alpha^2)^2}{1 - 2\sum \alpha^2} \\
&= \frac{(\sum \alpha^2)^2}{1 - 2\sum \alpha^2} + (1 - 2\sum \alpha^2) - (1 - 2\sum \alpha^2) \\
&\ge 2\sqrt{\frac{(\sum \alpha^2)^2}{1 - 2\sum \alpha^2} \cdot (1 - 2\sum \alpha^2)} - (1 - 2\sum \alpha^2) = 4\sum \alpha^2 - 1 \\
&= \frac{1}{2}(8\sum \alpha^2 - 2) = \frac{1}{2}\left(8\sum \alpha^2 - \frac{3}{2} - \frac{1}{2}(\sum \alpha)^2\right) \\
&= \frac{1}{2}\left(\frac{15}{2}\sum \alpha^2 - \frac{3}{2} - \sum \beta\gamma\right) \ge \frac{1}{2}\left(\frac{5}{2}(\sum \alpha)^2 - \frac{3}{2} - \sum \beta\gamma\right) = \frac{1}{2}(1 - \sum \beta\gamma).
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $\alpha = \beta = \gamma$.

**Trở lại giải bài toán T12'.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-09-t12-429.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/429">
</figure>

Không mất tính tổng quát giả sử tam giác $ABC$ có hướng dương. Đặt $X = AI \cap BC$. Vì $SI // MX$ nên theo định lí Thales $\dfrac{\overline{MA_1}}{\overline{MS}} = \dfrac{\overline{XA_1}}{\overline{XI}}$ (1).

Vì các tam giác $ASP$ và $IMN$ có các cạnh tương ứng song song và $A_1 = SM \cap PN$, nên phép vị tự tâm $A_1$ tỉ số $\dfrac{\overline{MN}}{\overline{SP}} = \dfrac{\alpha}{\beta+\gamma} = \dfrac{\alpha}{1-\alpha}$ biến $A$ thành $I$. Theo Bổ đề 1, suy ra $\dfrac{\overline{A_1I}}{\overline{A_1A}} = \dfrac{\alpha}{1-\alpha} = -\dfrac{\overline{IX}}{\overline{IA}} = \dfrac{\overline{IX}}{\overline{AI}}$.

Do đó $\dfrac{\overline{A_1X}}{\overline{A_1I}} = \dfrac{\overline{A_1I} + \overline{IX}}{\overline{A_1A} + \overline{AI}} = \dfrac{\alpha}{1-\alpha}$. Suy ra $\dfrac{\overline{XA_1}}{\overline{XI}} = -\dfrac{\overline{A_1X}}{\overline{A_1I} - \overline{A_1X}} = -\dfrac{\alpha}{1-2\alpha}$ (2).

Từ (1) và (2) suy ra $\overline{MA_1} = -\dfrac{\alpha}{1-2\alpha} \cdot \overline{MS}$ (3). Vì $\alpha < \dfrac{1}{2}$ nên $-\dfrac{\alpha}{1-2\alpha} < 0$ (4).

Từ (3) và (4) suy ra $A_1$ thuộc tia đối của tia $MS$. Tương tự $C_1$ thuộc tia đối của tia $SM$. Vậy $S, M$ thuộc đoạn $A_1C_1$. Tương tự $N, P$ thuộc đoạn $A_1B_1$ và $Q, R$ thuộc đoạn $B_1C_1$. Vậy lục giác $MNPQRS$ nằm trong tam giác $A_1B_1C_1$ (5).

Tương tự với (3), ta có $\overline{NA_1} = -\dfrac{\alpha}{1-2\alpha} \cdot \overline{NP}$ (6). Từ (3) và (6), theo định lí Thales, chú ý đến Bổ đề 1, suy ra

$$\begin{cases} \overrightarrow{MA_1} = -\dfrac{\alpha}{1-2\alpha}(\overrightarrow{BS} - \overrightarrow{BM}) = -\dfrac{\alpha}{1-2\alpha}(\alpha\overrightarrow{BA} - \gamma\overrightarrow{BC}) \\ \overrightarrow{NA_1} = -\dfrac{\alpha}{1-2\alpha}(\overrightarrow{CP} - \overrightarrow{CN}) = -\dfrac{\alpha}{1-2\alpha}(\alpha\overrightarrow{CA} - \beta\overrightarrow{CB}). \end{cases}$$

Kết hợp với tam giác $A_1NM$ có hướng dương, ta có

$$\begin{aligned}
S_{A_1NM} &= S[A_1NM] = \frac{1}{2} \cdot \frac{\alpha^2}{(1-2\alpha)^2}(\alpha\overrightarrow{CA} - \beta\overrightarrow{CB}) \wedge (\alpha\overrightarrow{BA} - \gamma\overrightarrow{BC}) \\
&= \frac{1}{2} \cdot \frac{\alpha^2}{(1-2\alpha)^2}(\alpha^2\overrightarrow{CA}\wedge\overrightarrow{BA} - \alpha\beta\overrightarrow{CB}\wedge\overrightarrow{BA} - \alpha\gamma\overrightarrow{CA}\wedge\overrightarrow{BC}) \\
&= \frac{1}{2} \cdot \frac{\alpha^3}{(1-2\alpha)^2}(-\alpha + \beta + \gamma) \cdot 2S[ABC] = \frac{\alpha^3}{1-2\alpha} S_{ABC}.
\end{aligned}$$

Tương tự ta cũng có $\sum S_{A_1NM} = \left(\sum \dfrac{\alpha^3}{1-2\alpha}\right) S_{ABC}$ (7).

Lại theo định lí Thales và chú ý đến Bổ đề 1, ta có $\overrightarrow{AR} = \beta\overrightarrow{AB}$; $\overrightarrow{AQ} = \gamma\overrightarrow{AC}$. Suy ra $S_{ARQ} = \beta\gamma S_{ABC}$, tương tự $\sum S_{ARQ} = (\sum \beta\gamma)S_{ABC}$. Do đó $S_{MNPQRS} = (1 - \sum \beta\gamma)S_{ABC}$ (8).

Từ (7) và (8), theo Bổ đề 2, suy ra $\sum S_{A_1NM} \ge \dfrac{1}{2}S_{MNPQRS}$. Từ (5) ta thấy $S_{A_1B_1C_1} = S_{MNPQRS} + \sum S_{A_1NM} \ge \dfrac{3}{2}S_{MNPQRS}$, nghĩa là $S_{MNPQRS} \le \dfrac{2}{3}S_{A_1B_1C_1}$. Đẳng thức xảy ra $\Leftrightarrow \alpha = \beta = \gamma$ hay $I$ là trọng tâm của tam giác $ABC$. $\blacksquare$

**➤ Nhận xét.** 1) Nhiều bạn nhận thấy rằng bài toán T12/429 chính là một phần của bài toán T12/423.
2) Tác giả phép chứng minh Bổ đề 2 là Nguyễn Sơn Hà, giáo viên Trường THPT chuyên ĐHSP Hà Nội.
3) Dễ dàng chứng minh $1 \ge 3\sum \beta\gamma$, từ đó suy ra $S_{MNPQRS} \ge \dfrac{2}{3}S_{ABC}$.
4) Có 15 bạn tham gia giải bài toán này và cùng cho lời giải đúng.
*NGUYỄN MINH HÀ*

---

### ★ Bài L1/429.
*Một con lắc lò xo có độ cứng $k$, được đặt thẳng đứng. Vật treo khối lượng $m$, có dạng hình cầu, bán kính $R$. Chọn gốc $O$ tại vị trí cân bằng. Ở hai phía của vật, người ta đặt một nguồn sáng $S$ và màn chắn $\Delta$. Nguồn sáng tạo bóng của vật ở trên màn chắn. Cho biết $S$ cách $O$ một khoảng $l$ ($l > R$), $O$ cách $\Delta$ một khoảng $d$. Kích thích cho con lắc dao động điều hòa.*
a) *Tính độ dài bóng của vật theo li độ $x$.*
b) *Cho $k = 100\text{ N/m}$, $m = 1\text{ kg}$, $l = d = 3\text{ cm}$, $R = 1\text{ cm}$. Tại vị trí vật có vận tốc $v = 4\sqrt{10}\text{ cm/s}$ thì bóng có chiều dài $l_b = \dfrac{3\sqrt{17}}{2}\text{ cm}$. Tính biên độ dao động của vật.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-09-l1-429-a.svg' | relative_url }}" alt="Hình vẽ vị trí cân bằng Bài L1/429">
</figure>

**Lời giải.** a) Khi vật ở li độ $x$ thì bóng của nó có chiều dài $S_1 S_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-09-l1-429-b.svg' | relative_url }}" alt="Hình vẽ sơ đồ tạo bóng Bài L1/429">
</figure>

Từ hình vẽ ta có

$$S_1 S_2 = S'S_1 - S'S_2 = (l+d)\big(\tan(\alpha+\beta) - \tan(\beta-\alpha)\big) = 2(l+d)\frac{\sin 2\alpha}{\cos 2\alpha + \cos 2\beta}.$$

Cũng từ hình vẽ dễ dàng tính được

$$\sin\alpha = \frac{R}{\sqrt{l^2+x^2}}; \quad \cos\alpha = \sqrt{\frac{l^2+x^2-R^2}{l^2+x^2}}; \quad \sin\beta = \frac{x}{\sqrt{l^2+x^2}}; \quad \cos\beta = \frac{l}{\sqrt{l^2+x^2}}.$$

Thay vào trên ta tính được

$$S_1 S_2 = \frac{2(l+d)R\sqrt{l^2+x^2-R^2}}{l^2 - R^2}. \tag{1}$$

b) Tại vị trí bóng có chiều dài $S_1 S_2 = \dfrac{3\sqrt{17}}{2}\text{ cm}$, thay vào (1) ta tìm được $x^2 = 9$.

Áp dụng định luật bảo toàn năng lượng $\dfrac{kA^2}{2} = \dfrac{mv^2}{2} + \dfrac{kx^2}{2} \Rightarrow A = \sqrt{\dfrac{mv^2 + kx^2}{k}}$.

Thay số ta được $A \approx 3,26\text{ cm}$. $\blacksquare$

*NGUYỄN XUÂN QUANG*

---

### ★ Bài L2/429.
*Một mol khí lí tưởng đơn nguyên tử được dùng làm chất công tác của một động cơ theo chu trình như hình vẽ. Giả thiết rằng $p = 2p_0$, $V = 2V_0$, $p_0 = 1,01 \cdot 10^5\text{ Pa}$, $V_0 = 0,0225\text{ m}^3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-09-l2-429.svg' | relative_url }}" alt="Đồ thị p-V chu trình abcda Bài L2/429">
</figure>

a) *Tính công thực hiện trong một chu trình.*
b) *Xác định nhiệt lượng hệ nhận được trong một chu trình ứng với thời kì giãn $abc$.*
c) *Tính hiệu suất của động cơ.*
d) *Hiệu suất Carnot của một động cơ hoạt động giữa hai nhiệt độ cao nhất và thấp nhất của chu trình bằng bao nhiêu? So sánh nó với hiệu suất tính ở câu c.*

**Lời giải.** a) Công thực hiện trong một chu trình bằng diện tích giới hạn trên đồ thị $p$–$V$:

$$A = (p - p_0)(V - V_0) = p_0 V_0 \quad (\text{do } p = 2p_0, V = 2V_0).$$

b) Quá trình $ab$ là quá trình tăng đẳng tích, nhiệt lượng hệ nhận được

$$Q_{ab} = \frac{3}{2}(RT_b - RT_a) = \frac{3}{2}(p_b V_b - p_a V_a) = \frac{3}{2}(pV_0 - p_0 V_0) = \frac{3}{2}p_0 V_0.$$

Quá trình $bc$ là quá trình giãn đẳng áp, nhiệt lượng hệ nhận được

$$Q_{bc} = \frac{5}{2}(RT_c - RT_b) = \frac{5}{2}(p_c V_c - p_b V_b) = \frac{5}{2}(pV - pV_0) = 5p_0 V_0.$$

Nhiệt lượng tổng cộng hệ nhận được trong một chu trình là $Q = Q_{ab} + Q_{bc} = \dfrac{13}{2}p_0 V_0$.

c) Hiệu suất của động cơ: $H = \dfrac{A}{Q} = \dfrac{p_0 V_0}{\dfrac{13}{2}p_0 V_0} = \dfrac{2}{13}$.

d) Trong chu trình $abcda$, nhiệt độ cao nhất là $T_c$ và nhiệt độ thấp nhất là $T_a$. Hiệu suất chu trình Carnot tương ứng với hai nhiệt độ đó là $H_c = 1 - \dfrac{T_a}{T_c} = \dfrac{3}{4} \Rightarrow H_c = 75\%$.

So sánh ta thấy $H_c > H$. $\blacksquare$

*ĐẶNG THANH HẢI*
