---
layout: thtt_article
title: "Giải các bài toán kỳ trước (Bài 1/159 – Bài 12/159)"
slug: "03-giai-bai-ky-truoc-159"
section: "Giải bài kỳ trước"
issue: 162
month: "7–8"
year: 1988
magazine_pages: "5–8"
lang: vi
permalink: /thtt/162/03-giai-bai-ky-truoc-159/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 162, tr. 5)</figcaption>
</figure>

## Lớp cuối cấp PTCS

### Bài 1/159

**Đề bài.** Tìm nghiệm nguyên dương của phương trình

$$x^2 + (x + y)^2 = (x + 9)^2. \qquad (1)$$

**Lời giải.**

$$\begin{aligned}
(1) &\iff x^2 + 2xy + y^2 - 18x - 81 = 0 \\
&\iff x^2 + 2(y - 9)x + y^2 - 81 = 0 \\
&\iff (x + y - 9)^2 = 9(18 - 2y).
\end{aligned}$$

Vì $x, y$ nguyên và $9 = 3^2$ nên cần phải có $18 - 2y$ là một bình phương của một số nguyên. Hơn nữa $y > 0$ nên $18 - 2y < 18$, ngoài ra $18 - 2y$ lại là bình phương của một số chẵn (vì nó chẵn) nên chỉ có thể lấy các giá trị $0, 4, 16$. Giải ra chỉ có $2$ nghiệm $y_1 = 7; x_1 = 8$ và $y_2 = 1; x_2 = 20$ là thích hợp. Thử lại thấy đúng.

*Chú ý.* Việc thử lại là nhất thiết vì từ sau phương trình cuối cùng ở trên ta chỉ nêu được các điều kiện cần mà chưa nêu được điều kiện đủ.

*Nhận xét.* Các bạn đều giải đúng nhưng chưa ngắn gọn. Một số (không ít) bạn lấy thừa nghiệm, một số khác dùng ký hiệu không chuẩn xác, chẳng hạn $\{x; y\} = \{8; 7\}$ (do tính không thứ tự của các phần tử của một tập hợp nên kí hiệu này có nghĩa là: $x = 8; y = 7$ hoặc $x = 7; y = 8$). Muốn biểu thị chuẩn xác phải dùng cặp có thứ tự: $(x; y) = (8; 7)$.

*Đ.V.*

### Bài 2/159

**Đề bài.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và đường kính $DE$ vuông góc với $BC$. Gọi $D_1E_1$ và $D_2E_2$ là hình chiếu vuông góc của $DE$ trên $AB$ và $AC$.

1. Chứng minh $D_1E_1 = AC$ và $D_2E_2 = AB$.
2. Chứng minh $D_1D_2 \perp E_1E_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-03-bai2.svg' | relative_url }}" alt="Bài 2/159: Đường tròn (O), tam giác ABC, đường kính DE vuông góc BC và các hình chiếu">
  <figcaption>Hình minh họa Bài 2/159</figcaption>
</figure>

**Lời giải** *(của Phan Trọng Sơn, 10T, PTTH Lam Sơn, Thanh Hóa).* Không mất tính tổng quát giả sử $AC > AB$.

1. Từ giả thiết suy ra $AE$ là phân giác của $\widehat{BAC}$. Suy ra $AE_1 = AE_2$. Vì $\widehat{DAE} = 90^\circ$ nên $AD$ là phân giác ngoài của $\widehat{BAC}$. Vậy cũng có $AD_1 = AD_2$. Các tam giác vuông $EE_1B, EE_2C$ bằng nhau (vì có $EE_1 = EE_2$, $EB = EC$) suy ra $BE_1 = CE_2$.

Hạ $OK \perp AB$ thì $OK$ là đường trung bình của hình thang $DD_1E_1E$. Suy ra $KD_1 = KE_1$. Từ đó $AD_1 = BE_1$.

Ta có:

$$\begin{aligned}
D_1E_1 &= AD_1 + AE_1 = BE_1 + AE_2 = CE_2 + AE_2 = AC, \\
D_2E_2 &= AE_2 - AD_2 = AE_1 - AD_1 = AE_1 - BE_1 = AB.
\end{aligned}$$

2. Các tứ giác $AE_1EE_2$, $AD_1DD_2$ nội tiếp đường tròn nên $\widehat{AD_1D_2} = \widehat{ADD_2}$ và $\widehat{EE_1E_2} = \widehat{EAE_2}$, mà $\widehat{ADD_2} = \widehat{EAE_2}$ (cạnh tương ứng vuông góc) nên $\widehat{AD_1D_2} = \widehat{EE_1E_2}$. Từ đó do $AD_1 \perp EE_1$ suy ra $D_1D_2 \perp E_1E_2$ (đpcm).

*Đ.V.*

### Bài 3/159

**Đề bài.** Tìm tất cả các số tự nhiên $x, y$ để $2^x + 5^y$ là một số chính phương.

**Lời giải** *(của Trần Công Tâm, lớp 9/1, trường Phạm Văn Chí, Q.6, TP. Hồ Chí Minh).*

Trước hết ta nhận thấy $2^x + 5^y = k^2 \quad (1)$ thì $k$ là một số lẻ và không chia hết cho $5$.

1. *Xét trường hợp $y = 0$:* Khi đó có $2^x + 1 = k^2$ hay

$$2^x + 1 = (2m + 1)^2 \iff 2^x = 4m(m + 1). \qquad (2)$$

Để cho vế phải của $(2)$ là một lũy thừa của $2$ thì phải có $m = 1$. Từ đó suy ra $x = 3$ và $k = 3$. Vậy cặp số $(x = 3, y = 0)$ nghiệm đúng $(1)$.

2. *Xét trường hợp $y \neq 0$:* Do $(1)$ và $k$ là số lẻ suy ra rằng $k^2 \equiv \pm 1 \pmod{5}$. Từ đó $2^x \equiv \pm 1 \pmod{5}$. Vậy ta thấy $x$ là số chẵn. Đặt $x = 2n$ ($n \in \mathbb{N}$). Khi đó từ $(1)$ có:

$$5^y = (k + 2^n)(k - 2^n). \qquad (3)$$

Vì vế phải của $(3)$ cũng phải là một lũy thừa của $5$ nên ta phải có:

$$\begin{cases} k + 2^n = 5^a \\ k - 2^n = 5^b \end{cases} \qquad \text{với } a + b = y \text{ và } a > b,$$

hay $2^{n+1} = 5^a - 5^b = 5^b(5^{a-b} - 1)$.

Từ đó suy ra $5^b = 1$ hay $b = 0$ và $a = y$. Vậy ta có:

$$2^{n+1} = 5^y - 1. \qquad (4)$$

Nếu $y$ chẵn $y = 2t$, $t \in \mathbb{N}$ ta có:

$$2^{n+1} = 5^{2t} - 1 = 25^t - 1 = (25 - 1)(25^{t-1} + 25^{t-2} + \dots + 1).$$

Nhưng $2^{n+1} \not\vdots 3$: vô lý. Vậy $y$ phải là số lẻ. Khi đó:

$$2^{n+1} = 5^y - 1 = 4(5^{y-1} + 5^{y-2} + \dots + 1). \qquad (5)$$

Nếu $y > 1$, phần trong ngoặc của $(5)$ là tổng một số lẻ các số lẻ sẽ là một số lẻ, dẫn đến vô lý. Vậy $y$ chỉ có thể bằng $1$. Khi đó $n = 1$. Suy ra $x = 2$.

Tóm lại hai cặp số $(x = 3, y = 0)$ và $(x = 2, y = 1)$ sẽ đảm bảo $2^x + 5^y$ là một số chính phương.

*Nhận xét.* Rất nhiều bạn chỉ tìm được cặp số $(x = 2, y = 1)$. Các bạn: Võ Văn Khang lớp 11H trường PTTH Pleiku 1; Đỗ Đình Thảo lớp 11B trường PTTH Hoài Ân – Nghĩa Bình; Nguyễn Anh Duy, lớp 10CT, PTTH Quảng Nam – Đà Nẵng; Võ Đức Khánh, 10CT, PTTH Lê Hồng Phong, TP. Hồ Chí Minh; Phan Công Thức, 10CT, PTTH Lê Hồng Phong, TP. Hồ Chí Minh đã có lời giải tốt.

*L.T.H.*

## Các lớp PTTH

### Bài 4/159

**Đề bài.** Chứng minh rằng với mọi số tự nhiên $k$ ($k \geqslant 2$) có tồn tại một số vô tỷ $r$ sao cho với mọi số tự nhiên $m$ ta có $[r^m] \equiv -1 \pmod{k}$.

**Lời giải** *(của bạn Hà Huy Minh $A_0 11$, CT ĐHTH Hà Nội; Võ Đức Khánh 10CT PTTH Lê Hồng Phong TP. Hồ Chí Minh).*

Xét phương trình $x^2 - 2kx + k = 0$. Phương trình này có hai nghiệm:

$$r = k + \sqrt{k(k - 1)}, \qquad s = k - \sqrt{k(k - 1)}.$$

Vì $k < r$ và $rs = k$ nên $0 < s < 1$. Ta chứng minh $r$ chính là số cần tìm:

- $r$ là số vô tỷ: thật vậy nếu $r$ hữu tỷ thì $\sqrt{k(k - 1)}$ hữu tỷ, do đó $k(k - 1)$ chính phương. Điều này vô lý vì $(k - 1)^2 < k(k - 1) < k^2$.
- Với mỗi $m \in \mathbb{N}$ đặt $S_m = r^m + s^m$. Bằng quy nạp dễ thấy $S_{m+2} = S_{m+1} \cdot 2k - S_m k$. Vì $S_1, S_2$ nguyên dương, chia hết cho $k$ nên $S_m$ nguyên dương và chia hết cho $k$ với mọi $m$.

Mặt khác $r^m + s^m + 1 \geqslant [r^m] + s^m + 1 > [r^m] + 1$ và $r^m + s^m - 1 < [r^m] + s^m < [r^m] + 1$ (vì $0 < s < 1$). Vậy

$$S_m = r^m + s^m = [r^m] + 1.$$

Do $S_m = [r^m] + 1 \equiv 0 \pmod{k} \iff [r^m] \equiv -1 \pmod{k}$.

*Nhận xét.* Tất cả các bạn tham gia giải đều làm đúng và theo phương pháp nói trên. Có bạn sử dụng nhị thức Niutơn để chứng minh $S_m \vdots k$.

*Đ.H.T.*

### Bài 5/159

**Đề bài.** Chứng minh rằng với mọi $a, b, c$ dương ta có:

$$\frac{1}{4a} + \frac{1}{4b} + \frac{1}{4c} \geqslant \frac{1}{2a + b + c} + \frac{1}{a + 2b + c} + \frac{1}{a + b + 2c}.$$

**Lời giải** *(của bạn Ngô Văn Minh, $A_0 11$, ĐHTH Hà Nội).*

Trước tiên ta cần chứng minh bất đẳng thức sau: với mọi $x, y > 0$ ta có

$$\frac{1}{x + y} \leqslant \frac{1}{4x} + \frac{1}{4y}, \qquad (1)$$

dấu bằng xảy ra khi $x = y$.

Thật vậy $(1)$ tương đương với $(x + y)^2 \geqslant 4xy \iff (x - y)^2 \geqslant 0$, điều này đúng và dấu «$=$» xảy ra khi $x = y$.

Áp dụng $(1)$ ta được:

$$\frac{1}{2a + b + c} \leqslant \frac{1}{8a} + \frac{1}{4(b + c)} \leqslant \frac{1}{8a} + \frac{1}{16b} + \frac{1}{16c}.$$

Tương tự ta có:

$$\begin{aligned}
\frac{1}{a + 2b + c} &\leqslant \frac{1}{16a} + \frac{1}{8b} + \frac{1}{16c}, \\
\frac{1}{a + b + 2c} &\leqslant \frac{1}{16a} + \frac{1}{16b} + \frac{1}{8c}.
\end{aligned}$$

Cộng vế với vế ba bất đẳng thức trên ta được:

$$\frac{1}{2a + b + c} + \frac{1}{a + 2b + c} + \frac{1}{a + b + 2c} \leqslant \frac{1}{4a} + \frac{1}{4b} + \frac{1}{4c}. \qquad \text{(đ.p.c.m.)}$$

*L.T.H.*

### Bài 6/159

**Đề bài.** Giả sử phương trình sau có nghiệm:

$$x^4 + ax^3 + bx^2 + cx + 1 = 0.$$

Chứng minh rằng $a^2 + b^2 + c^2 \geqslant \dfrac{4}{3}$.

**Lời giải** *(của bạn Phan Công Thức 10CT Lê Hồng Phong, TP. Hồ Chí Minh và Đoàn Ngọc Hoàn 10CT Lam Sơn Thanh Hóa).*

Gọi $x_0$ là nghiệm của phương trình. Ta có

$$ax_0^3 + bx_0^2 + cx_0 = -1 - x_0^4.$$

Áp dụng bất đẳng thức Bunhiacôpski ta có:

$$(a^2 + b^2 + c^2)(x_0^6 + x_0^4 + x_0^2) \geqslant (ax_0^3 + bx_0^2 + cx_0)^2 = (1 + x_0^4)^2,$$

suy ra

$$a^2 + b^2 + c^2 \geqslant \frac{(1 + x_0^4)^2}{x_0^6 + x_0^4 + x_0^2}.$$

Ta chứng minh

$$\frac{(1 + x_0^4)^2}{x_0^6 + x_0^4 + x_0^2} \geqslant \frac{4}{3}. \qquad (1)$$

Biến đổi ta dẫn đến $(1)$ tương đương với

$$(x_0^2 - 1)^2 (3x_0^4 + 2x_0^2 + 3) \geqslant 0. \qquad (2)$$

$(2)$ đúng, vậy $(1)$ đúng. Từ đó suy ra $a^2 + b^2 + c^2 \geqslant \dfrac{4}{3}$.

Dấu bằng xảy ra khi $a = b = c = \dfrac{2}{3}$ (với $x_0 = -1$ là nghiệm) hoặc $a = b = c = -\dfrac{2}{3}$ (với $x_0 = 1$ là nghiệm).

*Nhận xét.* Các bạn tham gia giải bài này đều làm đúng. Một số bạn quên không chỉ ra trường hợp dấu bằng xảy ra khi nào.

*Đ.H.T.*

### Bài 7/159

**Đề bài.** Cho $f(x)$ là hàm số xác định với mọi $x$ là số nguyên, không âm và nhận các giá trị là những số thực không âm. Hàm $f(x)$ thỏa mãn các điều kiện:

1. $f(x) = 0$ khi và chỉ khi $x = 0$;
2. Với $x, y$ nguyên, không âm thì: $f(xy) = f(x) \cdot f(y)$ và $f(x + y) \leqslant f(x) + f(y)$.

Gọi $n_0$ là số nguyên dương bé nhất trong các số $N$ thỏa mãn tính chất $f(N) > 1$.

Chứng minh rằng: với mọi số nguyên dương $n$ bất kỳ ta đều có bất đẳng thức sau:

$$f(n) < \frac{f(n_0)^{1 + [\log_{n_0} n]}}{f(n_0) - 1}.$$

Trong đó $[\;]$ chỉ phần nguyên của số viết trong dấu ngoặc.

**Lời giải** *(của các bạn $A_0$, CT ĐHTH – Hà Nội).*

Theo bài ra có $f(x) > 0$, $\forall x > 0$ và $f(t) \leqslant 1$, $\forall 0 < t < n_0$ (ở đây $n_0 \neq 1$ để $\log_{n_0} n$ có nghĩa).

Biểu diễn $n$ ($n \in \mathbb{N}$ tùy ý) ra cơ số $n_0$:

$$n = x_k n_0^k + x_{k-1} n_0^{k-1} + \dots + x_0 \qquad (k \geqslant 0,\; 0 \leqslant x_i < n_0).$$

- Nếu $k = 0$ thì $n = x_0 < n_0$, suy ra:

$$f(n) \leqslant 1 < \frac{f(n_0)}{f(n_0) - 1} = \frac{f(n_0)^{1 + [\log_{n_0} n]}}{f(n_0) - 1}.$$

- Nếu $k > 0$ thì:

$$\begin{aligned}
f(n) &= f(x_k n_0^k + x_{k-1} n_0^{k-1} + \dots + x_0) \\
&\leqslant f(x_0) + f(x_1 n_0^1) + \dots + f(x_k n_0^k) \\
&= f(x_0) + f(x_1) f(n_0) + \dots + f(x_k) f(n_0)^k \qquad \text{(do (1) và (2))} \\
&\leqslant 1 + f(n_0) + \dots + f(n_0)^k \\
&< \frac{f(n_0)^{k+1}}{f(n_0) - 1} = \frac{f(n_0)^{1 + [\log_{n_0} n]}}{f(n_0) - 1}. \qquad \text{(đpcm)}
\end{aligned}$$

*Nhận xét.* Các bạn tham gia giải đều giải tốt bài này.

*V.Đ.H.*

### Bài 8/159

**Đề bài.** Chứng minh đẳng thức

$$\frac{1}{\cos^4\frac{\pi}{7}} + \frac{1}{\cos^4\frac{2\pi}{7}} + \frac{1}{\cos^4\frac{3\pi}{7}} = 416.$$

**Lời giải** *(của Nguyễn Hải Châu, 12B PTTH Quang Trung, Qui Nhơn, Nghĩa Bình).*

Ta có $\dfrac{\pi}{7}, \dfrac{2\pi}{7}, \dfrac{3\pi}{7}$ là các nghiệm của phương trình:

$$\begin{aligned}
\cos^2 4x &= \cos^2 3x \\
\iff (8\cos^4 x - 8\cos^2 x + 1)^2 &= (4\cos^3 x - 3\cos x)^2 \\
\iff (8\cos^4 x - 8\cos^2 x + 1)^2 &= \cos^2 x (4\cos^2 x - 3)^2.
\end{aligned}$$

Đặt $y = \cos^2 x > 0$, phương trình trên trở thành:

$$\begin{aligned}
(8y^2 - 8y + 1)^2 &= y(4y - 3)^2 \\
\iff 64y^4 - 144y^3 + 104y^2 - 25y + 1 &= 0 \\
\iff 64(y - 1)\left(y^3 - \frac{5}{4}y^2 + \frac{3}{8}y - \frac{1}{64}\right) &= 0.
\end{aligned}$$

Vì $\cos^2\dfrac{\pi}{7}, \cos^2\dfrac{2\pi}{7}, \cos^2\dfrac{3\pi}{7} \neq 1$ nên chúng chính là $3$ nghiệm khác nhau của phương trình:

$$y^3 - \frac{5}{4}y^2 + \frac{3}{8}y - \frac{1}{64} = 0.$$

Theo định lý Viet ta có:

$$\begin{cases}
A = \cos^2\dfrac{\pi}{7} + \cos^2\dfrac{2\pi}{7} + \cos^2\dfrac{3\pi}{7} = \dfrac{5}{4}, \\[8pt]
B = \cos^2\dfrac{\pi}{7}\cos^2\dfrac{2\pi}{7} + \cos^2\dfrac{2\pi}{7}\cos^2\dfrac{3\pi}{7} + \cos^2\dfrac{3\pi}{7}\cos^2\dfrac{\pi}{7} = \dfrac{3}{8}, \\[8pt]
C = \cos^2\dfrac{\pi}{7}\cos^2\dfrac{2\pi}{7}\cos^2\dfrac{3\pi}{7} = \dfrac{1}{64}.
\end{cases}$$

Từ đó ta có:

$$\begin{aligned}
\frac{1}{\cos^4\frac{\pi}{7}} + \frac{1}{\cos^4\frac{2\pi}{7}} + \frac{1}{\cos^4\frac{3\pi}{7}} &= \frac{\cos^4\frac{\pi}{7}\cos^4\frac{2\pi}{7} + \cos^4\frac{2\pi}{7}\cos^4\frac{3\pi}{7} + \cos^4\frac{3\pi}{7}\cos^4\frac{\pi}{7}}{\left(\cos^2\frac{\pi}{7}\cos^2\frac{2\pi}{7}\cos^2\frac{3\pi}{7}\right)^2} \\
&= \frac{B^2 - 2AC}{C^2} = \frac{\left(\frac{3}{8}\right)^2 - 2 \cdot \frac{5}{4} \cdot \frac{1}{64}}{\left(\frac{1}{64}\right)^2} = 416.
\end{aligned}$$

*Nhận xét.* Nhiều bạn khác cũng có lời giải tương tự. Riêng bạn Hà Huy Minh $A_0 11$, CT ĐHTH Hà Nội có một lời giải độc đáo.

*Đ.B.K.*

### Bài 9/159

**Đề bài.** Trong mặt phẳng cho $101$ điểm trong đó khoảng cách giữa hai điểm bất kỳ không nhỏ hơn $1$. Chứng minh rằng số các đoạn thẳng bằng $1$ không chiếm quá $6\%$ trong số các đoạn thẳng có thể có.

**Lời giải.** Gọi các điểm là $A_1, A_2, \dots, A_{101}$. Với mỗi điểm $A_i$ ($i = \overline{1, 101}$) ta có số các điểm $A_j$ ($j = \overline{1, 101}$) cách $A_i$ một khoảng bằng $1$ không quá $6$.

Thực vậy, gọi các điểm $A_j$ cách $A_i$ một khoảng bằng $1$ là $B_1, B_2, \dots, B_k$ (đánh số theo chiều kim đồng hồ), ta có:

$$\widehat{B_1 A_i B_2} + \widehat{B_2 A_i B_3} + \dots + \widehat{B_k A_i B_1} = 360^\circ, \qquad (1)$$

mặt khác do $B_l B_j \geqslant 1$ nên các góc $\widehat{B_l A_i B_{l+1}} \geqslant 60^\circ$ với mọi $l = \overline{1, k}$ ($B_{k+1} \equiv B_1$). Vậy theo $(1)$ có $k \leqslant 6$ (đạt được khi $B_1 B_2 \dots B_6$ là một lục giác đều cạnh $1$).

Từ đó, số các đoạn thẳng bằng $1$ không vượt quá $\dfrac{6 \cdot 101}{2} = 303$, mà số các đoạn thẳng có thể có là $C_{101}^2 = 5050$ nên số các đoạn thẳng bằng $1$ chiếm không quá $\dfrac{303}{5050} = 6\%$ trong số các đoạn thẳng có thể có (đpcm).

*Nhận xét.* Các bạn Hà Huy Minh, Ngô Văn Minh ($11A_0$, ĐHTH Hà Nội), Võ Văn Khang (11H, PTTH Pleiku 1), Lê Trường Lân (10CT, ĐHSP Hà Nội I) có lời giải tốt bài toán này.

*T.V.T.*

### Bài 10/159

**Đề bài.** Người ta chia các điểm trên một đường tròn thành $2$ tập hợp $A$ và $B$. Hỏi rằng có thể luôn tìm được $3$ điểm cùng một tập hợp $A$ hoặc $B$ để lập thành:

a) Một tam giác cân?  
b) Một tam giác đều, hay không?

**Lời giải.**

a) Câu trả lời là **có**. Thực vậy, nếu dựng một ngũ giác đều nội tiếp đường tròn đã cho, thì $5$ đỉnh của nó hoặc thuộc $A$ hoặc thuộc $B$. Khi đó theo nguyên tắc Điriclê thì tồn tại $3$ đỉnh của ngũ giác thuộc cùng một tập $A$ hoặc $B$ — đây là $3$ đỉnh của một tam giác cân.

b) Câu trả lời là **không**. Nếu ta đem chia đường tròn ra làm $2$ nửa bởi một đường kính, một nửa là tập hợp $A$, nửa còn lại là tập hợp $B$ thì không tìm được tam giác đều nào có đỉnh cùng thuộc một tập, vì một tam giác như vậy luôn không nhọn.

*Nhận xét.* Hầu hết các bạn gửi bài đều giải không được gọn.

*V.Đ.H.*

### Bài 11/159

**Đề bài.** Cho $\alpha, \beta, \gamma$ là các số thực dương sao cho $\alpha + \beta + \gamma < \pi$ và không có số nào vượt quá tổng của $2$ số còn lại. Chứng minh rằng với các đoạn thẳng có độ dài $\sin\alpha, \sin\beta, \sin\gamma$ người ta có thể dựng một tam giác và diện tích của nó không lớn hơn

$$\frac{1}{8}(\sin 2\alpha + \sin 2\beta + \sin 2\gamma).$$

**Lời giải** *(dựa trên lời giải của Hà Huy Minh $A_0 11$, CT ĐHTH Hà Nội và Nguyễn Tuấn Tú 11A, PTTH Trần Phú, Hải Phòng).*

Với các điều kiện của bài toán ta dựng được tứ diện $O.ABC$ có các góc ở đỉnh $O$ của các mặt bên là $2\alpha, 2\beta, 2\gamma$ và các cạnh bên $OA = OB = OC = \dfrac{1}{2}$.

Trong $\triangle$ cân $OAB$ có $AB = 2 OA \sin\dfrac{\widehat{AOB}}{2} = \sin\gamma$. Tương tự: $BC = \sin\alpha$, $CA = \sin\beta$. Vậy $\triangle ABC$ luôn dựng được có các cạnh là $\sin\alpha, \sin\beta, \sin\gamma$.

Ta có: diện tích đáy của tứ diện không vượt quá tổng diện tích các mặt xung quanh của tứ diện đó:

$$S_{ABC} < S_{OAB} + S_{OBC} + S_{OCA} = \frac{1}{8}(\sin 2\alpha + \sin 2\beta + \sin 2\gamma). \qquad \text{(đpcm)}$$

*Ghi chú.* Bài ra thiếu điều kiện «trong 3 số không có số nào vượt quá tổng của 2 số còn lại». Bạn Nguyễn Tuấn Tú 11A, PTTH Trần Phú, Hải Phòng và Phạm Xuân Du $A_0 10$, ĐHTH Hà Nội đã phát hiện ra điều đó. Chân thành cảm ơn hai bạn và xin lỗi bạn đọc (T.S).

*Đ.B.K.*

### Bài 12/159

**Đề bài.** Cho tứ diện trực tâm $ABCD$ có trực tâm nằm trong tứ diện. Tìm điểm $M$ ở trong tứ diện sao cho:

$$MA \cdot S_{BCD} + MB \cdot S_{ACD} + MC \cdot S_{ABD} + MD \cdot S_{ABC}$$

đạt giá trị nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-03-bai12.svg' | relative_url }}" alt="Bài 12/159: Tứ diện trực tâm ABCD, điểm M và các hình chiếu A1, A2, A3">
  <figcaption>Hình minh họa Bài 12/159</figcaption>
</figure>

**Lời giải.** Gọi $A_1, A_2$ là các hình chiếu vuông góc của $A, M$ lên mặt phẳng $(BCD)$. Ta có:

$$\begin{aligned}
AM + MA_2 \geqslant AA_1 &\iff AM \geqslant AA_1 - MA_2 \\
&\implies AM \cdot S_{BCD} \geqslant AA_1 \cdot S_{BCD} - MA_2 \cdot S_{BCD} \\
&\implies AM \cdot S_{BCD} \geqslant 3V_{ABCD} - 3V_{M.BCD}. \qquad (1)
\end{aligned}$$

Chứng minh tương tự ta cũng có:

$$\begin{aligned}
BM \cdot S_{ACD} &\geqslant 3V_{ABCD} - 3V_{M.ACD}, \\
CM \cdot S_{ABD} &\geqslant 3V_{ABCD} - 3V_{M.ABD}, \\
DM \cdot S_{ABC} &\geqslant 3V_{ABCD} - 3V_{M.ABC}.
\end{aligned}$$

Cộng vế với vế $4$ bất đẳng thức trên ta có:

$$\begin{aligned}
AM \cdot S_{BCD} + BM \cdot S_{ACD} + CM \cdot S_{ABD} + DM \cdot S_{ABC} &\geqslant 12V_{ABCD} - 3(V_{M.ABC} + V_{M.ACD} + V_{M.ABD} + V_{M.BCD}) \\
&= 12V_{ABCD} - 3V_{ABCD} = 9V_{ABCD}.
\end{aligned}$$

Dấu bằng xảy ra khi và chỉ khi $M$ nằm trên $4$ đường cao của tứ diện. Vậy điểm $M$ cần tìm là trực tâm của tứ diện.

*Ghi chú.* Trong đề ra thiếu các từ «nằm trong tứ diện». Thành thật xin lỗi bạn đọc (T.S).

*T.V.T.*
