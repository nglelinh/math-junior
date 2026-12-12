---
layout: thtt_article
title: "Giải bài kỳ trước (Số 528)"
issue: 532
order: 6
section: "Giải bài kỳ trước"
authors: "Ban biên tập & Cộng tác viên THTT"
pages: "23–31"
permalink: /thtt/532/giai-bai-ky-truoc-528/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/532/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước" loading="lazy">
</figure>

## Bài T1/528

*Cho $A$ là số tự nhiên chỉ có hai ước số nguyên tố lẻ là $p$ và $q$ (bản in số 528 thiếu từ "lẻ"). Gọi $S$ là tổng tất cả các ước số dương của $A$. Chứng minh rằng $S < 2A$.*

**Lời giải.** Số $A$ có dạng $A = p^m q^n$ với $p, q$ là hai số nguyên tố lẻ phân biệt và $m \ge 1,\ n \ge 1$. Giả sử $p \ge 3,\ q \ge 5$ (nếu $p \ge 5,\ q \ge 3$ thì chỉ việc đổi kí hiệu $p$ với $q$).

Tổng tất cả các ước số dương của $A = p^m q^n$ là:
$$
\begin{aligned}
S &= (1 + p + p^2 + \cdots + p^m) + (1 + p + p^2 + \cdots + p^m)q + \cdots + (1 + p + p^2 + \cdots + p^m)q^n \\
&= (1 + p + p^2 + \cdots + p^m)(1 + q + q^2 + \cdots + q^n) = \frac{p^{m+1} - 1}{p - 1}\cdot \frac{q^{n+1} - 1}{q - 1}.
\end{aligned}
$$
Xét hiệu số:
$$U = 2A - S = 2p^m q^n - \frac{1}{(p - 1)(q - 1)}(p^{m+1} - 1)(q^{n+1} - 1) = \frac{1}{(p - 1)(q - 1)}V$$
với $V = 2p^m q^n (p - 1)(q - 1) - (p^{m+1} - 1)(q^{n+1} - 1)$. Ta biến đổi:
$$
\begin{aligned}
V &= 2p^{m+1}q^{n+1} - 2p^{m+1}q^n - 2p^m q^{n+1} + 2p^m q^n - p^{m+1}q^{n+1} + p^{m+1} + q^{n+1} - 1 \\
&= p^m q^n(pq - 2p - 2q + 2) + p^{m+1} + q^{n+1} - 1 \\
&= p^m q^n\bigl[(p - 2)(q - 2) - 2\bigr] + p^{m+1} + q^{n+1} - 1.
\end{aligned}
$$
Với $p \ge 3,\ q \ge 5$ thì $(p - 2)(q - 2) - 2 \ge 1 > 0$ nên $V > 0$. Từ đó và từ $(p - 1)(q - 1) > 0$ nên $U = 2A - S > 0$, tức là $S < 2A$.

*Nhận xét (Nguyễn Việt Hải):* Tất cả các bạn gửi bài giải đều chỉ xét $A = pq$ vì chưa hiểu kĩ đề bài.

## Bài T2/528

*Gọi $a_n$ là số nguyên gần $\sqrt{n}$ nhất ($n \in \mathbb{N}^*$), ví dụ: $\sqrt{1} = 1 = a_1;\ \sqrt{2} \approx 1{,}4 \Rightarrow a_2 = 1;\ \sqrt{3} \approx 1{,}7 \Rightarrow a_3 = 2; \ldots$ Hãy tính*
$$\frac{1}{a_1} + \frac{1}{a_2} + \cdots + \frac{1}{a_{2020}} + \frac{1}{a_{2021}}.$$

**Lời giải.** Xét một số tự nhiên $x$, số các số $n$ thỏa $a_n = x$ là các số thỏa mãn bất phương trình
$$x - \frac{1}{2} < \sqrt{n} < x + \frac{1}{2}.$$
Ta có một cách tương đương là $x^2 - x + \frac{1}{4} < n < x^2 + x + \frac{1}{4}$, chỉ có đúng $2x$ số (là các số từ $x^2 - x + 1$ đến $x^2 + x$). Có $44^2 + 44 = 1936 + 44 = 1980 < 2021$. Từ $1981$ đến $2021$ có $41$ số, và các số $n$ này thỏa mãn $45^2 - 45 + \frac{1}{4} < n < 45^2 + 45 + \frac{1}{4}$ cho nên đều có giá trị $a_n$ bằng $45$. Vậy
$$\sum_{n=1}^{2021} \frac{1}{a_n} = \sum_{n=1}^{1980} \frac{1}{a_n} + \sum_{n=1981}^{2021} \frac{1}{a_n} = \sum_{i=1}^{44} \frac{2i}{i} + \sum_{i=1981}^{2021} \frac{1}{45} = 88 + \frac{41}{45}.$$

*Nhận xét (Vũ Đình Hòa):* Không có bạn nào gửi bài có đáp số đúng.

## Bài T3/528

*Tìm tất cả các bộ bốn số nguyên dương $(x, y, z, t)$ thỏa mãn:*
$$\begin{cases} x + y + z + t = 54 \\ \dfrac{xz}{(x + y)(z + t)} = \dfrac{23}{104} \\ x > z,\ x + y > z + t. \end{cases}$$

**Lời giải.** Vì $(x, y, z, t)$ là bộ bốn số nguyên dương và $\frac{xz}{(x + y)(z + t)} = \frac{23}{104},\ (23; 104) = 1$ nên tồn tại số nguyên dương $a$ thỏa mãn
$$\begin{cases} xz = 23a \\ (x + y)(z + t) = 104a. \end{cases}$$
Vì $\begin{cases} x + y + z + t = 54 \\ (x + y)(z + t) = 104a \end{cases}$ nên $x + y,\ z + t$ là các nghiệm nguyên dương của phương trình bậc hai $u^2 - 54u + 104a = 0$ với $\Delta' = 27^2 - 104a$ là số chính phương. Từ $\Delta' = 27^2 - 104a \ge 0 \Rightarrow a \le \frac{729}{104}$. Vì $a$ là số nguyên dương nên $a \in \{1, 2, 3, 4, 5, 6, 7\}$.

- Với $a = 1$: phương trình $u^2 - 54u + 104 = 0$ có hai nghiệm $u = 2,\ u = 52$. Vì $x + y > z + t$ nên $\begin{cases} x + y = 52 \\ z + t = 2. \end{cases}$ Lại có $\begin{cases} xz = 23 \\ x > z \\ z + t = 2 \end{cases}$ suy ra $x = 23,\ z = t = 1,\ y = 52 - 23 = 29$. Ta được $(x, y, z, t) = (23, 29, 1, 1)$ thỏa mãn.
- Với $a \in \{2, 3, 4, 5, 6\}$: $\Delta' = 27^2 - 104a$ không phải là số chính phương.
- Với $a = 7$: phương trình $u^2 - 54u + 104\cdot 7 = 0$ có hai nghiệm $u = 26,\ u = 28$. Vì $x + y > z + t$ nên $\begin{cases} x + y = 28 \\ z + t = 26. \end{cases}$ Lại có $\begin{cases} xz = 23\cdot 7 \\ x > z \end{cases}$ suy ra $(x, z) = (23, 7)$ hoặc $(x, z) = (161, 1)$. Vì $x < 54$ nên $x = 23,\ z = 7$, suy ra $(x, y, z, t) = (23, 5, 7, 19)$ thỏa mãn.

Vậy có hai bộ số $(x, y, z, t)$ thỏa mãn bài toán là $(23, 29, 1, 1)$ và $(23, 5, 7, 19)$.

*Nhận xét (Nguyễn Anh Dũng):* Các bạn có bài giải tốt: Nguyễn Ngọc Diệp (Điện Biên), Trần Minh Hoàng (Hà Tĩnh), Lê Tuấn Nghĩa (Hưng Yên).

## Bài T4/528

*Cho tam giác nhọn $ABC$ ($CA < CB$), có trực tâm $H$. Gọi $D$ là giao điểm thứ hai của $BC$ với đường tròn ngoại tiếp tam giác $ABH$ ($D$ khác $B$). Gọi $P$ là giao điểm của $DH$ với $AC$. Gọi $M$ là giao điểm thứ hai của $AH$ với đường tròn ngoại tiếp tam giác $APD$ ($M$ khác $A$) và $N$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $ABC$ với đường tròn ngoại tiếp tam giác $APD$ ($N$ khác $A$). Chứng minh ba điểm $C, M, N$ thẳng hàng.*

**Lời giải. Cách 1.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-06-t4-c1.svg' | relative_url }}" alt="Hình vẽ Bài T4/528 Cách 1" loading="lazy">
</figure>

Vì tứ giác $AHDB$ nội tiếp, ta có $\widehat{HDC} = \widehat{HAB} = \widehat{HCD}$. Suy ra $AH$ là trung trực của $CD$. Do đó $AM$ là tia phân giác của góc $\widehat{PAD}$, nên $MP = MD$. Kết hợp với tứ giác $APMD$ nội tiếp và tính chất trực tâm ta có:
$$\widehat{MDP} = \widehat{MPD} = \widehat{MAD} = \widehat{MAC} = \widehat{HBC}.$$
Lại có $\widehat{ADH} = \widehat{ABH}$, suy ra:
$$\widehat{ANM} = \widehat{ADM} = \widehat{ADP} + \widehat{PDM} = \widehat{ABH} + \widehat{HBC} = \widehat{ABC} = \widehat{ANC}.$$
Do đó $\widehat{ANM} = \widehat{ANC}$, dẫn tới $C, M, N$ thẳng hàng.

**Cách 2.** Kí hiệu $(APD)$ là đường tròn ngoại tiếp tam giác $APD$. Gọi $L$ là giao điểm thứ hai của $AB$ với đường tròn $(APD)$, $E$ là chân đường cao đỉnh $B$ của tam giác $ABC$. Các tứ giác $AHDB$ và $APDL$ nội tiếp, ta có:
$$\widehat{DLA} = \widehat{DPE},\qquad \widehat{DAB} = \widehat{DHB} = \widehat{PHE}.$$
Suy ra $\widehat{DLA} + \widehat{DAL} = \widehat{HPE} + \widehat{PHE} = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-06-t4-c2.svg' | relative_url }}" alt="Hình vẽ Bài T4/528 Cách 2" loading="lazy">
</figure>

Do đó $\widehat{ADL} = 90^\circ \Rightarrow \widehat{AML} = \widehat{ADL} = 90^\circ$. Từ $AM \perp ML,\ AM \perp BC$, suy ra $ML \parallel BC$ (1).

Mặt khác, tứ giác $AMLN$ và $ANBC$ nội tiếp nên $\widehat{LMN} = \widehat{LAN} = \widehat{BAN} = \widehat{BCN}$ (2). Từ (1) và (2) suy ra $C, M, N$ thẳng hàng.

*Nhận xét (Nguyễn Thanh Hồng):* Các bạn có lời giải tốt: Trần Minh Hoàng (Hà Tĩnh), Nguyễn Văn Khiêm (Hưng Yên), Lê Hồ Trọng Tín (Sóc Trăng).

## Bài T5/528

*Với $a, b, c$ là các số thực dương thỏa mãn $4b^2 + c^2 = ac$, tìm giá trị nhỏ nhất của biểu thức $P = \frac{2a}{a + 2b} + \frac{b}{b + c} + \frac{c}{c + a}$.*

**Lời giải. Cách 1.** Đặt $2b = x,\ c = y,\ \frac{a}{2} = z$ ($x, y, z$ là các số dương). Khi đó từ $4b^2 + c^2 = ac$ suy ra $x^2 + y^2 = 2yz$. Ta có:
$$P = \frac{4z}{2z + x} + \frac{x}{x + 2y} + \frac{y}{y + 2z} = \frac{4z}{2z + x} + \frac{x^2}{x^2 + 2xy} + \frac{y^2}{y^2 + 2yz} \quad (1).$$
Áp dụng BĐT Schwarz $\frac{a^2}{x} + \frac{b^2}{y} \ge \frac{(a + b)^2}{x + y}$ với $x, y > 0$, ta có:
$$\frac{x^2}{x^2 + 2xy} + \frac{y^2}{y^2 + 2yz} \ge \frac{(x + y)^2}{x^2 + y^2 + 2xy + 2yz} = \frac{(x + y)^2}{4yz + 2xy} \ge \frac{4xy}{4yz + 2xy} = \frac{2x}{2z + x} \quad (2)$$
(vì $(x + y)^2 = x^2 + y^2 + 2xy \ge 2xy + 2xy = 4xy$). Từ (1) và (2) suy ra
$$P \ge \frac{4z}{2z + x} + \frac{2x}{2z + x} = \frac{2(2z + x)}{2z + x} = 2.$$
Dấu bằng xảy ra $\Leftrightarrow \begin{cases} \frac{x}{x^2 + 2xy} = \frac{y}{y^2 + 2yz} \\ x = y \\ x^2 + y^2 = 2yz \end{cases} \Leftrightarrow x = y = z \Rightarrow a = 4b = 2c$. Vậy $\min P = 2$ khi $a = 4b = 2c$.

**Cách 2.** Trước hết ta chứng minh BĐT: Với $xy \ge 1$, ta có $\frac{1}{1 + x^2} + \frac{1}{1 + y^2} \ge \frac{2}{1 + xy}$ (*). Thật vậy, xét hiệu:
$$\frac{1}{1 + x^2} + \frac{1}{1 + y^2} - \frac{2}{1 + xy} = \frac{x(y - x)}{(1 + x^2)(1 + xy)} + \frac{y(x - y)}{(1 + y^2)(1 + xy)} = \frac{(x - y)^2(xy - 1)}{(1 + x^2)(1 + y^2)(1 + xy)} \ge 0.$$
Trở lại bài toán, đặt $x^2 = \frac{c}{b};\ y^2 = \frac{a}{c}$ thì $xy = \sqrt{\frac{a}{b}}$. Ta có $ac = 4b^2 + c^2 \ge 2\sqrt{4b^2 c^2} = 4bc \Rightarrow \frac{a}{b} \ge 4 > 1$, do đó $xy > 1$. Áp dụng BĐT (*), ta có:
$$\frac{b}{b + c} + \frac{c}{c + a} = \frac{1}{1 + x^2} + \frac{1}{1 + y^2} \ge \frac{2}{1 + xy} = \frac{2}{1 + \sqrt{\frac{a}{b}}}.$$
Đặt $t = \sqrt{\frac{a}{b}}$ ($t \ge 2$). Ta có:
$$P \ge \frac{2t^2}{t^2 + 2} + \frac{2}{1 + t} = \frac{2t^2}{t^2 + 2} + \frac{4}{2 + 2t} \ge \frac{2t^2}{t^2 + 2} + \frac{4}{2 + t^2} = 2 \quad (\text{do } t \ge 2 \text{ nên } t^2 \ge 2t).$$
Vậy $\min P = 2$ khi $a = 4b = 2c$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương các bạn có lời giải tốt: Đỗ Ngọc Tiến (Phú Thọ), Đào Quang Anh (Hà Nội), Nguyễn Văn Khiêm (Hưng Yên), Nguyễn Tấn Phúc (Vĩnh Long), Lê Hồ Trọng Tín (Sóc Trăng).

## Bài T6/528

*Giải phương trình*
$$\sin 3x - \cos 3x + \sin x + \cos x = \frac{1}{\sin 3x + \cos x} - \frac{1}{\cos 3x - \sin x} \quad (1).$$

**Lời giải 1** *(của các bạn Nguyễn Thị Phương Thảo, Cao Thị Tường Vy và nhiều bạn khác).* Đặt $a = \sin 3x + \cos x;\ b = \cos 3x - \sin x$. ĐK để PT (1) có nghĩa là $\begin{cases} a = \sin 3x + \cos x \ne 0 \\ b = \cos 3x - \sin x \ne 0 \end{cases}$ (*). Với ĐK (*) thì (1) viết dưới dạng:
$$a - b = \frac{1}{a} - \frac{1}{b} \Leftrightarrow (a - b)\left(1 + \frac{1}{ab}\right) = 0 \Leftrightarrow a = b \ne 0 \text{ hoặc } ab + 1 = 0.$$
- **TH1:** $a = b \ne 0$. Ta có:
$$\sin 3x + \cos x = \cos 3x - \sin x \Leftrightarrow 2\sin 2x\cos x = -2\sin 2x\sin x \Leftrightarrow \sin 2x \cdot \sin\!\left(x + \frac{\pi}{4}\right) = 0.$$
  + $\sin 2x = 0 \Leftrightarrow x = \frac{k\pi}{2}$: thỏa mãn (*).
  + $\sin\!\left(x + \frac{\pi}{4}\right) = 0 \Leftrightarrow x = -\frac{\pi}{4} + k\pi$: không thỏa mãn (*).
- **TH2:** $ab + 1 = 0$. Ta có:
$$
\begin{aligned}
ab + 1 &= (\sin 3x + \cos x)(\cos 3x - \sin x) + 1 = \frac{1}{2}\sin 6x + \cos 4x - \frac{1}{2}\sin 2x + 1 \\
&= \frac{1}{2}(3\sin 2x - 4\sin^3 2x) + (1 - 2\sin^2 2x) - \frac{1}{2}\sin 2x + 1 = -2\sin^3 2x - 2\sin^2 2x + \sin 2x + 2 = 0.
\end{aligned}
$$
  Đặt $t = \sin 2x,\ -1 \le t \le 1$. Giải PT $-2t^3 - 2t^2 + t + 2 = 0$ (3) trên máy tính Casio fx-580 ta được một nghiệm thực $t_1 \approx 0{,}8756$ thỏa mãn $-1 \le t \le 1$ và hai nghiệm phức $t_{2,3} \approx -0{,}93 \pm 0{,}51i$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-06-t6-h1.svg' | relative_url }}" alt="Hình 1: Đồ thị hàm bậc ba y = -2t³ - 2t² + t + 2" loading="lazy">
  <figcaption>Hình 1</figcaption>
</figure>

  Ta có $\sin 2x = t_1 \approx 0{,}87556 \Leftrightarrow x = \frac{1}{2}\arcsin t_1 + k\pi$ hoặc $x = \frac{\pi}{2} - \frac{1}{2}\arcsin t_1 + k\pi$ (thỏa mãn ĐK (*)).

  *Đáp số:* PT (1) có ba họ nghiệm $x = \frac{k\pi}{2};\ x = \frac{1}{2}\arcsin t_1 + k\pi;\ x = \frac{\pi}{2} - \frac{1}{2}\arcsin t_1 + k\pi,\ k \in \mathbb{Z}$.

**"Lời giải 2" (sai lầm cần tránh).** Viết (1) thành $f(\sin 3x + \cos x) = f(\cos 3x - \sin x)$ với $f(t) = t - \frac{1}{t}$, rồi suy ra $\sin 3x + \cos x = \cos 3x - \sin x \Leftrightarrow x = \frac{k\pi}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-06-t6-h2.svg' | relative_url }}" alt="Hình 2: Đồ thị hàm số f(t) = t - 1/t" loading="lazy">
  <figcaption>Hình 2</figcaption>
</figure>

*Nhận xét (Tạ Duy Phượng):* Cách giải 2 làm mất hai họ nghiệm vì hàm $f(t) = t - \frac{1}{t}$ chỉ đồng biến trên **từng khoảng xác định** $(-\infty; 0)$ và $(0; +\infty)$, không đồng biến trên cả $\mathbb{R}\setminus\{0\}$; ở hai họ nghiệm bị mất thì $t_1 = \sin 3x + \cos x > 0$ còn $t_2 = \cos 3x - \sin x < 0$. Tuyên dương 10 bạn có lời giải đúng theo cách 1 (Bắc Ninh, Bình Định, Đồng Tháp, Hưng Yên, Nghệ An, Thừa Thiên Huế, Vĩnh Phúc).

## Bài T7/528

*Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 \ge 2(ab + bc + ca)$. Tìm giá trị nhỏ nhất của biểu thức $P = a + b + c + \frac{8}{abc}$.*

**Lời giải.** Không mất tính tổng quát, giả sử $a \ge b \ge c$. Từ giả thiết ta có:
$$(a^2 + 2ab + b^2) - 2c(a + b) + c^2 \ge 4ab \Rightarrow (a + b - c)^2 \ge 4ab.$$
Để ý rằng $a \ge b \ge c > 0$ nên $a + b - c > 0$. Áp dụng BĐT Cauchy cho 4 số dương ta có:
$$P = a + b + c + \frac{8}{abc} = \frac{a + b - c}{2} + \frac{a + b - c}{2} + 2c + \frac{8}{abc} \ge 4\sqrt[4]{\left(\frac{a + b - c}{2}\right)^2 \cdot 2c \cdot \frac{8}{abc}} = 4\sqrt[4]{\frac{4(a + b - c)^2}{ab}} \ge 4\sqrt[4]{16} = 8.$$
Đẳng thức xảy ra $\Leftrightarrow \begin{cases} \frac{a + b - c}{2} = 2c = \frac{8}{abc} \\ (a + b - c)^2 = 4ab \end{cases} \Leftrightarrow a = 4,\ b = c = 1$. Khi đó $P = 8$. Vậy $\min P = 8$.

*Nhận xét (Trần Hữu Nam):* Đây là bài toán chứng minh bất đẳng thức cơ bản, tất cả các bạn gửi lời giải về Tòa soạn đều có lời giải đúng (tuyên dương 12 bạn từ Hưng Yên, Vĩnh Phúc, Bắc Ninh, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Bình Định, Lâm Đồng).

## Bài T8/528

*Cho hai đường tròn $(O; R)$ và $(O'; R')$ ($R > R'$) tiếp xúc trong với nhau tại $A$ và $M$ là điểm trên $(O'; R')$ ($M \ne A$). Tiếp tuyến tại $M$ của $(O'; R')$ cắt $(O; R)$ tại $P, Q$. Đường tròn ngoại tiếp tam giác $O'PQ$ cắt $(O'; R')$ tại $B, C$. Chứng minh rằng tứ giác $ABMC$ là tứ giác điều hòa (tứ giác nội tiếp có tích các cặp cạnh đối bằng nhau).*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-06-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/528" loading="lazy">
</figure>

Kẻ tiếp tuyến chung tại $A$ của đường tròn $(O)$ và đường tròn $(O')$. Tiếp tuyến chung này cắt đường thẳng $PQ$ tại $D$. Khi đó $DA$ là trục đẳng phương của $(O)$ và $(O')$; $PQ$ là trục đẳng phương của $(O)$ và đường tròn $(O'PQ)$; $BC$ là trục đẳng phương của $(O')$ và đường tròn $(O'PQ)$. Từ đó $DA, PQ, BC$ đồng quy (tại $D$) hay ba điểm $D, B, C$ thẳng hàng. Mặt khác:
$$\triangle DMB \sim \triangle DCM\text{ (g.g)} \Rightarrow \frac{MB}{MC} = \frac{DB}{DM};\qquad \triangle DAB \sim \triangle DCA\text{ (g.g)} \Rightarrow \frac{AB}{AC} = \frac{DB}{DA}.$$
Từ đó chú ý rằng $DM = DA$, ta thấy $\frac{MB}{MC} = \frac{AB}{AC}$. Kết hợp với $ABMC$ là tứ giác nội tiếp, chúng ta kết luận rằng $ABMC$ là tứ giác điều hòa.

*Nhận xét (Hồ Quang Vinh):* Tất cả các bài giải gửi về Tòa soạn đều đúng (tuyên dương 15 bạn từ Vĩnh Phúc, Hưng Yên, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Lâm Đồng, Phú Yên, Bình Định, Bà Rịa – Vũng Tàu, Tiền Giang, Sóc Trăng, TP. Hồ Chí Minh).

## Bài T9/528

*Cho tam giác $ABC$. Chứng minh rằng với các số thực dương $x, y, z$ ta luôn có:*
$$\frac{x}{y + z}(1 + \cos A) + \frac{y}{z + x}(1 + \cos B) + \frac{z}{x + y}(1 + \cos C) \ge \frac{\sqrt{3}}{2}(\sin A + \sin B + \sin C).$$

**Lời giải.** Ta có:
$$\sin A + \sin B + \sin C = 2\sin\frac{A + B}{2}\cos\frac{A - B}{2} + 2\sin\frac{C}{2}\cos\frac{C}{2} = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.$$
Do đó:
$$\frac{1 + \cos A}{\sin A + \sin B + \sin C} = \frac{2\cos^2\frac{A}{2}}{4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}} = \frac{\sin\frac{B + C}{2}}{2\cos\frac{B}{2}\cos\frac{C}{2}} = \frac{q + r}{2}$$
(trong đó $p = \tan\frac{A}{2},\ q = \tan\frac{B}{2},\ r = \tan\frac{C}{2} > 0$, thỏa mãn $pq + qr + rp = 1$). Tương tự $\frac{1 + \cos B}{\sin A + \sin B + \sin C} = \frac{r + p}{2}$ và $\frac{1 + \cos C}{\sin A + \sin B + \sin C} = \frac{p + q}{2}$.

Bởi vậy BĐT cần chứng minh tương đương với:
$$\frac{x}{y + z}(q + r) + \frac{y}{z + x}(r + p) + \frac{z}{x + y}(p + q) \ge \sqrt{3}$$
$$\Leftrightarrow \left(\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y}\right)(p + q + r) \ge \frac{xp}{y + z} + \frac{yq}{z + x} + \frac{zr}{x + y} + \sqrt{3} \quad (1).$$
Hai lần áp dụng BĐT Bunyakovsky ta có:
$$
\begin{aligned}
\frac{xp}{y + z} + \frac{yq}{z + x} + \frac{zr}{x + y} + \sqrt{3} &\le \sqrt{\left[\left(\frac{x}{y + z}\right)^2 + \left(\frac{y}{z + x}\right)^2 + \left(\frac{z}{x + y}\right)^2\right](p^2 + q^2 + r^2)} + \sqrt{\frac{3}{2}}\cdot\sqrt{2(pq + qr + rp)} \\
&\le \sqrt{\left[\left(\frac{x}{y + z}\right)^2 + \left(\frac{y}{z + x}\right)^2 + \left(\frac{z}{x + y}\right)^2 + \frac{3}{2}\right]\bigl[p^2 + q^2 + r^2 + 2(pq + qr + rp)\bigr]} \\
&\le \left(\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y}\right)(p + q + r) \quad (2),
\end{aligned}
$$
vì
$$\left(\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y}\right)^2 - \left[\left(\frac{x}{y + z}\right)^2 + \left(\frac{y}{z + x}\right)^2 + \left(\frac{z}{x + y}\right)^2 + \frac{3}{2}\right] = \frac{F}{2(x + y)(y + z)(z + x)},$$
trong đó
$$F = 4\bigl[xy(x + y) + yz(y + z) + zx(z + x)\bigr] - 3(x + y)(y + z)(z + x) = z(x - y)^2 + x(y - z)^2 + y(z - x)^2 \ge 0.$$
Từ (1) và (2) suy ra khẳng định của bài toán. Đẳng thức xảy ra $\Leftrightarrow x = y = z$ và $ABC$ là tam giác đều.

*Nhận xét (Nguyễn Minh Đức):* Chỉ có 1 bạn gửi lời giải đúng: Lê Huỳnh Nhật Nguyệt (10T, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp).

## Bài T10/528

*Cho hai hộp, mỗi hộp chứa các viên bi trắng và đen. Tổng số các viên bi trong hai hộp là $25$. Từ mỗi hộp, lấy ra ngẫu nhiên $1$ viên bi. Tìm xác suất để $2$ viên bi lấy ra khác màu nếu biết hộp nào nhiều bi hơn thì số bi đen nhiều hơn và xác suất để hai viên lấy ra cùng màu đen là $0{,}42$.*

**Lời giải** *(của tác giả đề toán).* Gọi số bi trong hộp thứ nhất và thứ hai tương ứng là $m_1$ và $m_2$. Số bi đen trong hộp thứ nhất và thứ hai tương ứng là $k_1$ và $k_2$. Không mất tổng quát giả sử $m_1 \le m_2$. Ta có:
$$P(\text{2 bi đen}) = \frac{k_1}{m_1}\cdot \frac{k_2}{m_2} = 0{,}42 = \frac{21}{50} \Rightarrow 21m_1 m_2 = 50 k_1 k_2 \Rightarrow m_1 m_2 \vdots 5.$$
Do $m_1 + m_2 = 25$ nên $m_1 \vdots 5,\ m_2 \vdots 5$. Xảy ra hai trường hợp:
a) *Trường hợp 1:* $m_1 = 5,\ m_2 = 20$. Suy ra $k_1 k_2 = 42$. Vì $k_1 \le 5,\ k_2 \le 20$ nên $k_1 = 3,\ k_2 = 14$. Số bi trắng tương ứng là $2$ và $6$. Do đó $P(\text{2 bi trắng}) = \frac{2}{5}\cdot \frac{6}{20} = 0{,}12$, suy ra $P(\text{2 bi khác màu}) = 1 - 0{,}42 - 0{,}12 = 0{,}46$.
b) *Trường hợp 2:* $m_1 = 10,\ m_2 = 15$. Suy ra $k_1 k_2 = 63 \Rightarrow k_1 = 7,\ k_2 = 9$. Do đó $P(\text{2 bi trắng}) = \frac{3}{10}\cdot \frac{6}{15} = 0{,}12$, suy ra $P(\text{2 bi khác màu}) = 1 - 0{,}42 - 0{,}12 = 0{,}46$.

*Kết luận:* Xác suất để hai viên bi lấy ra khác màu là $0{,}46$.

*Nhận xét (Đặng Hùng Thắng):* Có 3 bạn giải đúng: Phan Vĩnh Tiến (Phú Yên), Trần Văn Quân (Hưng Yên), Trần Ánh Dương (Vĩnh Phúc).

## Bài T11/528

*Tìm hàm số $f : \mathbb{R} \to (0; +\infty)$ thỏa mãn*
$$\frac{1}{2015} \le \left(\frac{f(x)}{f(r)}\right)^{\frac{1}{(x - r)^2}} \le 2015,\quad \forall x \in \mathbb{R},\ \forall r \in \mathbb{Q},\ x \ne r \quad (1).$$

**Lời giải** *(theo đa số các bạn).* Giả sử $f(x)$ là nghiệm của bài toán thì:
$$(1) \Leftrightarrow 2015^{-(x - r)^2} \le \frac{f(x)}{f(r)} \le 2015^{(x - r)^2} \Leftrightarrow \left\lvert \log_{2015} f(x) - \log_{2015} f(r) \right\rvert \le (x - r)^2,$$
hay $\lvert g(x) - g(r) \rvert \le (x - r)^2,\ \forall x \in \mathbb{R},\ \forall r \in \mathbb{Q},\ x \ne r$ (2), trong đó $g(x) = \log_{2015} f(x)$.

Xét cặp số thực $x, y$ ($x < y$) tùy ý và số hữu tỷ $r \in (x, y)$, ta có:
$$2(x - y)^2 - (x - r)^2 - (y - r)^2 = (x - r)(x + r - 2y) + (y - r)(y + r - 2x) > 0.$$
Kết hợp với (2) ta được:
$$0 \le \lvert g(x) - g(y) \rvert \le \lvert g(x) - g(r) \rvert + \lvert g(r) - g(y) \rvert \le (x - r)^2 + (r - y)^2 < 2(x - y)^2 \quad (3).$$
Suy ra $\lim_{x \to t} g(x) = g(t),\ \forall t \in \mathbb{R}$ nên $g(t)$ liên tục trên $\mathbb{R}$. Từ (3), với mỗi $t \in \mathbb{R}$ và $x \ne t$:
$$\left\lvert \frac{g(x) - g(t)}{x - t} \right\rvert < 2\lvert x - t \rvert \Rightarrow \lim_{x \to t} \left\lvert \frac{g(x) - g(t)}{x - t} \right\rvert = 0 \Leftrightarrow g'(t) = 0,\ \forall t \in \mathbb{R}.$$
Vậy $g(t)$ là hàm hằng nên $f(t) = 2015^{g(t)}$ là hàm hằng dương. Thử lại thấy thỏa mãn.

*Kết luận:* Nghiệm của bài toán là $f(t) = C,\ C > 0$.

*Nhận xét (Nguyễn Văn Mậu):* Có 2 bạn giải đúng: Trần Gia Huy (Quảng Nam), Trần Văn Quân (Hưng Yên).

## Bài T12/528

*Cho tam giác $ABC$, dựng ra phía ngoài tam giác đó các tam giác $BCP, ACQ, ABR$ và $BAS$ đôi một đồng dạng với nhau. Gọi $K, L$ lần lượt là trung điểm của $BC, CA$. Chứng minh rằng hai tam giác $RPK$ và $SQL$ có cùng diện tích.*

**Lời giải.** Để biểu thị hai tam giác $ABC, XYZ$ đồng dạng và cùng hướng, ta viết $\triangle ABC \simeq \triangle XYZ$; để biểu thị hai tam giác $ABC, XYZ$ bằng nhau và ngược hướng, ta viết $\triangle ABC \equiv \triangle XYZ$. Gọi $M$ là trung điểm của $AB$; $I, J$ theo thứ tự là điểm đối xứng của $P, Q$ qua $K, L$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-06-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/528" loading="lazy">
</figure>

Dễ thấy:
- $\triangle ASB \simeq \triangle AJC \Rightarrow \triangle ASJ \simeq \triangle ABC \Rightarrow \triangle ASJ \simeq \triangle AML \Rightarrow \triangle ASM \simeq \triangle AJL$.
- $\triangle BAR \simeq \triangle BIC \Rightarrow \triangle BRI \simeq \triangle BAC \Rightarrow \triangle BRI \simeq \triangle BMK \Rightarrow \triangle BRM \simeq \triangle BIK$.

Chú ý rằng $\triangle ASM \equiv \triangle BRM$ và $M, K, L$ theo thứ tự là trung điểm của $AB, BC, CA$, ta có:
$$\frac{JS}{IR}\cdot \frac{JL}{IK} = \frac{JS}{AS}\cdot \frac{BR}{IR}\cdot \frac{JL}{AL}\cdot \frac{BK}{IK}\cdot \frac{AL}{BK} = \frac{CB}{AB}\cdot \frac{BA}{CA}\cdot \frac{SM}{AM}\cdot \frac{BM}{RM}\cdot \frac{AC}{BC} = 1;$$
$$
\begin{aligned}
(\overrightarrow{JL}, \overrightarrow{JS}) &\equiv (\overrightarrow{JL}, \overrightarrow{JA}) + (\overrightarrow{JA}, \overrightarrow{JS}) \equiv (\overrightarrow{SM}, \overrightarrow{SA}) + (\overrightarrow{CA}, \overrightarrow{CB}) \pmod{\pi} \\
&\equiv -(\overrightarrow{RM}, \overrightarrow{RB}) - (\overrightarrow{CB}, \overrightarrow{CA}) \equiv -(\overrightarrow{IK}, \overrightarrow{IB}) - (\overrightarrow{IB}, \overrightarrow{IR}) \equiv -(\overrightarrow{IK}, \overrightarrow{IR}) \pmod{\pi}.
\end{aligned}
$$
Do đó:
$$S_{SLQ} = S_{SLJ} = \frac{1}{2}JS\cdot JL\sin\widehat{SJL} = \frac{1}{2}IR\cdot IK\sin\widehat{RIK} = S_{RKI} = S_{RKP}.$$

*Nhận xét (Nguyễn Minh Hà):* Có 2 bạn tham gia giải đúng: Trần Văn Quân (Hưng Yên), Thái Quang Phát (TP. Hồ Chí Minh). Các tam giác $JLS$ và $IKR$ đồng dạng ngược hướng.

## Bài L1/528

*Cho $M, N$ là hai điểm trên một mặt nước phẳng lặng cách nhau $20\text{ cm}$. Tại điểm $O$ trên đường thẳng $MN$ và nằm ngoài đoạn $MN$, người ta đặt nguồn dao động theo phương vuông góc với mặt nước với phương trình $u = 5\cos\omega t$ (cm), tạo ra sóng trên mặt nước với bước sóng $\lambda = 15\text{ cm}$. Xác định khoảng cách xa nhất và gần nhất giữa hai phần tử môi trường tại $M$ và $N$ khi có sóng truyền qua.*

**Lời giải.** Khoảng cách ngắn nhất giữa $M$ và $N$ là $l_{\min} = MN = 20\text{ cm}$.

Giả sử sóng truyền qua $M$ rồi đến $N$, thì dao động tại $M$ sớm pha hơn dao động tại $N$ là $\Delta\varphi = \frac{2\pi(MN)}{\lambda} = \frac{8\pi}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-06-l1.svg' | relative_url }}" alt="Sơ đồ khoảng cách giữa hai phần tử M và N (Bài L1/528)" loading="lazy">
</figure>

Chọn gốc thời gian để phương trình dao động tại $M$ là $u_1 = 5\cos\omega t$ (cm) thì tại $N$ là $u_2 = 5\cos\!\left(\omega t - \frac{8\pi}{3}\right)$ (cm). Độ lệch li độ của hai phần tử tại $M$ và $N$:
$$\Delta u = u_2 - u_1 = 5\cos\!\left(\omega t - \frac{8\pi}{3}\right) - 5\cos\omega t = 5\sqrt{3}\cos\!\left(\omega t - \frac{5\pi}{3}\right)\text{ (cm)} \Rightarrow \Delta u_{\max} = 5\sqrt{3}\text{ cm}.$$
Khoảng cách xa nhất giữa hai phần tử tại $M$ và $N$:
$$l_{\max} = \sqrt{(O_1O_2)^2 + (\Delta u_{\max})^2} = \sqrt{20^2 + (5\sqrt{3})^2} = 5\sqrt{19}\text{ (cm)}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng các bạn giải đúng: Hồ Phạm Phú An, Huỳnh Hữu Hậu, Nguyễn Trường Duy (Đồng Tháp); Nguyễn Thị Mỹ Lệ (Thừa Thiên Huế).

## Bài L2/528

*Trên đoạn mạch điện xoay chiều có bốn điểm theo đúng thứ tự $A, M, N$ và $B$. Giữa hai điểm $A$ và $M$ chỉ có điện trở thuần, giữa hai điểm $M$ và $N$ chỉ có cuộn dây, giữa hai điểm $N$ và $B$ chỉ có tụ điện. Đặt vào hai đầu đoạn mạch một điện áp xoay chiều $175\text{ V} - 50\text{ Hz}$ thì điện áp hiệu dụng trên đoạn $AM$ là $25\text{ V}$, trên đoạn $MN$ là $25\text{ V}$ và trên đoạn $NB$ là $175\text{ V}$. Xác định hệ số công suất của toàn mạch.*

**Lời giải.** Nếu cuộn dây thuần cảm thì $U_{AB}^2 = U_{AM}^2 + (U_{MN} - U_{NB})^2$. Thay số đề bài cho hệ thức trên không thỏa mãn nên cuộn dây có điện trở thuần $r$. Do $U_{AM} = U_{MN}$ nên $Z_L^2 + r^2 = R^2$ (1). Lại có $U_{AB} = U_{NB} = 7U_{AM}$ nên ta có $Z_C^2 = R^2 + (Z_L - Z_C)^2 = 49R^2$ (2).

Từ (1) và (2) ta tìm được $r = \frac{24}{25}R;\ Z_L = \frac{7}{25}R$. Do đó
$$\cos\varphi = \frac{R + r}{Z} = \frac{\frac{49}{25}R}{7R} = 0{,}28.$$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn có lời giải đúng: Hồ Phạm Phú An, Huỳnh Hữu Hậu, Nguyễn Trường Thọ, Nguyễn Trường Duy (Đồng Tháp); Nguyễn Thị Mỹ Lệ (Thừa Thiên Huế).
