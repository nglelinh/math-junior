---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/111 – Bài 10/111)"
slug: "03-giai-bai-ky-truoc-111"
section: "Giải bài kỳ trước"
issue: 114
month: "5–6"
year: 1980
magazine_pages: "7–10"
lang: vi
permalink: /thtt/114/03-giai-bai-ky-truoc-111/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

### Bài 1/111

*Hãy xét xem trong dãy số $\{a_n\}$ với*

$$
a_n = 2^{2^{2^{\cdot^{\cdot^{2}}}}} + 5 \quad \text{($n$ con số $2$)}
$$

*có bao nhiêu số là số nguyên tố.*

**Lời giải.** Ta có $a_1 = 2 + 5 = 7$ là số nguyên tố. Với $n \ge 2$ thì

$$
a_n = 2^{2k} + 5 = 4^k + 5 = (3 + 1)^k + 5 = 3m + 6 \equiv 0 \pmod{3}.
$$

Vậy dãy $\{a_n\}$ có số $a_1 = 7$ là số nguyên tố duy nhất.

### Bài 2/111

*Tìm hai số chính phương khác nhau $\overline{a_1a_2a_3a_4}$ và $\overline{b_1b_2b_3b_4}$ thỏa mãn điều kiện*

$$
a_1 - b_1 = a_2 - b_2 = a_3 - b_3 = a_4 - b_4.
$$

**Lời giải** *(của Nguyễn Thị Huyền Hương – Trường cấp 2 Xuân Song, Nghi Xuân, Nghệ Tĩnh và một số bạn khác).*

Không mất tính tổng quát, giả sử $\overline{a_1a_2a_3a_4} > \overline{b_1b_2b_3b_4}$.

Đặt $\overline{a_1a_2a_3a_4} = a^2$, $\overline{b_1b_2b_3b_4} = b^2$, $a_1 - b_1 = a_2 - b_2 = a_3 - b_3 = a_4 - b_4 = c$. Khi đó ta có

$$
100 > a > b \ge 32
$$

và

$$
\overline{a_1a_2a_3a_4} - \overline{b_1b_2b_3b_4} = a^2 - b^2 = 1111c
$$

hay

$$
(a - b)(a + b) = 1111c = 11 \cdot 101 \cdot c.
$$

Vì $11$ và $101$ là hai số nguyên tố và vì $a + b < 200$, $a - b < 100$, nên chỉ xảy ra trường hợp

$$
\begin{cases}
a + b = 101, \\
a - b = 11c
\end{cases}
$$

(trường hợp $a + b = 11c$ chỉ thích hợp với $c = 1$ nên cũng nằm trong trường hợp này).

Từ hệ trên suy ra

$$
a = (101 + 11c)/2, \qquad b = (101 - 11c)/2.
$$

Từ điều kiện $b \ge 32$ suy ra $c \le 3$ và do $a + b = 101$ là một số lẻ nên $c$ là một số lẻ. Vậy chỉ có thể $c = 1$ và $c = 3$.

Khi đó $a = 56, b = 45$ và $a = 67, b = 34$.

Các số chính phương cần tìm là:

$$
(3136 \text{ và } 2025), \qquad (4489 \text{ và } 1156).
$$

*L.H.*

### Bài 3/111

*Giả sử $AD, BE, CF$ là các phân giác trong của tam giác $ABC$ và $M, N, P$ tương ứng là các điểm giữa của chúng. Chứng minh rằng diện tích tam giác $MNP$ bằng $1/4$ diện tích tam giác $DEF$.*

**Lời giải** *(của nhiều bạn).* Gọi $A', B', C'$ lần lượt là trung điểm các cạnh $BC, CA, AB$ và $O$ là tâm đường tròn nội tiếp tam giác $ABC$. Dễ thấy $M, N, P$ nằm tương ứng trên $B'C', C'A', A'B'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/figures/fig-03-b3.svg' | relative_url }}" alt="Hình vẽ Bài 3/111: Tam giác ABC, các phân giác AD, BE, CF, trung điểm cạnh A', B', C' và tam giác MNP">
  <figcaption>Hình vẽ Bài 3/111</figcaption>
</figure>

Dùng $S$ để ký hiệu diện tích tam giác ghi ở chỉ số, ta có:

$$
S_{MB'P} = MB' \cdot PB' \cdot \sin B' / 2.
$$

Vì $MB' = DC/2$, $PB' = AF/2$, $\widehat{B'} = \widehat{B}$, nên

$$
\begin{aligned}
S_{MB'P} &= DC \cdot AF \cdot \sin B / 8 \\
&= (BC - BD)(AB - BF)\sin B / 8 \\
&= (BC \cdot AB + BD \cdot BF - BC \cdot BF - BD \cdot AB)\sin B / 8 \\
&= (S_{ABC} + S_{BDF} - S_{BCF} - S_{ABD})/4 \\
&= (S_{OAC} - S_{OFD})/4. \tag{1}
\end{aligned}
$$

Tương tự ta có:

$$
\begin{aligned}
S_{MC'N} &= (S_{OAB} - S_{ODE})/4, \tag{2} \\
S_{NA'P} &= (S_{OBC} - S_{OEF})/4. \tag{3}
\end{aligned}
$$

Từ (1), (2), (3) ta có:

$$
S_{MB'P} + S_{MC'N} + S_{NA'P} = (S_{ABC} - S_{DEF})/4
$$

hay

$$
S_{ABC}/4 - (S_{MB'P} + S_{MC'N} + S_{NA'P}) = S_{DEF}/4. \tag{4}
$$

Vì $S_{ABC}/4 = S_{A'B'C'}$, nên vế trái của (4) bằng $S_{MNP}$, tức là $S_{MNP} = S_{DEF}/4$ (đ.p.c.m.).

*Nhận xét:* Qua cách giải trên ta nhận thấy rằng kết luận vẫn đúng nếu các đường $AD, BE, CF$ là ba đường đồng qui tại một điểm bất kỳ trong tam giác chứ không nhất thiết phải là ba đường phân giác.

*L.H.*

### Bài 4/111

*Chứng minh rằng với mọi giá trị dương của $a$ và $b$, ta luôn có bất đẳng thức*

$$
(1 + a + b)(ab + a + b) \ge 9ab.
$$

**Lời giải.** Áp dụng bất đẳng thức Cô-si ta có

$$
\begin{aligned}
1 + a + b &\ge 3\sqrt[3]{ab}, \tag{1} \\
ab + a + b &\ge 3\sqrt[3]{a^2b^2}. \tag{2}
\end{aligned}
$$

Nhân (1) với (2) vế với vế ta được

$$
(1 + a + b)(ab + a + b) \ge 3\sqrt[3]{ab} \cdot 3\sqrt[3]{a^2b^2} = 9ab.
$$

### Bài 5/111

*Tính giá trị của biểu thức*

$$
\begin{aligned}
A &= (\sin x + \sin 2x + \sin 4x)^5 - (\sin x + \sin 2x - \sin 4x)^5 \\
  &\quad - (\sin 2x + \sin 4x - \sin x)^5 - (\sin 4x + \sin x - \sin 2x)^5
\end{aligned}
$$

*với $x = 20^\circ$.*

**Lời giải** *(của Nguyễn Ngọc Khánh – 9C Đoàn Kết, Hà Nội).*

Vì $x = 20^\circ$ nên

$$
\sin x + \sin 2x = 2\sin(3x/2)\cos(x/2) = \cos(x/2) = \sin 4x.
$$

Vậy $A$ trở thành

$$
\begin{aligned}
A &= 2^5\left[(\sin x + \sin 2x)^5 - \sin^5 2x - \sin^5 x\right] \\
  &= 2^5 \cdot 5\left[\sin x \sin 2x (\sin^3 x + \sin^3 2x) + 2\sin^2 x \sin^2 2x (\sin x + \sin 2x)\right] \\
  &= 2^5 \cdot 5 \sin x \sin 2x (\sin x + \sin 2x)\left(\sin^2 x + \sin x \sin 2x + \sin^2 2x\right) \\
  &= 2^5 \cdot 5 \sin x \sin 2x \cos(x/2)\left[\cos^2(x/2) - \sin x \sin 2x\right].
\end{aligned}
$$

Mặt khác cũng vì $x = 20^\circ$ nên

$$
\sin x \sin 2x = (\cos x - 1/2)/2,
$$

$$
\cos x \cos(x/2) = \left[\cos(x/2) + \sqrt{3}/2\right]/2.
$$

Do đó

$$
\begin{aligned}
A &= 2^4 \cdot 5 (\cos x - 1/2)\cos(x/2)\left[\cos^2(x/2) - \cos(x)/2 + 1/4\right] \\
  &= 2^4 \cdot 5 (\cos x - 1/2)\cos(x/2) \cdot (3/4) \\
  &= 2^2 \cdot 3 \cdot 5 \left[\cos(x/2)/2 + \sqrt{3}/4 - \cos(x/2)/2\right] \\
  &= 3 \cdot 5 \cdot \sqrt{3} = 15\sqrt{3}.
\end{aligned}
$$

### Bài 6/111

*Từ một tam giác $T_0$ người ta dựng nên một dãy vô hạn những tam giác $T_0, T_1, T_2, \dots$ theo qui tắc sau: Các đỉnh của tam giác $T_{i+1}$ là các tiếp điểm của các cạnh của tam giác $T_i$ với đường tròn nội tiếp của tam giác đó ($i = 0, 1, 2, \dots$). Chứng minh bất đẳng thức*

$$
p_0 \ge \sum_{i=1}^{\infty} p_i \tag{1}
$$

*trong đó $p_i$ là nửa chu vi tam giác $T_i$ ($i = 0, 1, \dots$). Tam giác $T_0$ phải thỏa mãn điều kiện gì để ở (1) có đẳng thức?*

**Lời giải.** Trước hết ta thấy rằng nếu $A, B, C$ là các góc của một tam giác thì

$$
\sin A + \sin B + \sin C \le 3\sin 60^\circ = \frac{3\sqrt{3}}{2} = \frac{3\operatorname{tg} 60^\circ}{2} \le \frac{\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C}{2},
$$

tức là

$$
2(\sin A + \sin B + \sin C) \le \operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C.
$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ là tam giác đều.

Mặt khác ta có

$$
\widehat{A_0 O B_1} = \widehat{A_0 B_1 C_1} = \widehat{B_1 A_1 C_1},
$$

do đó

$$
A_0 B_1 = OB_1 \operatorname{tg} \widehat{A_0 O B_1} = r \operatorname{tg} A_1,
$$

với $r$ là bán kính đường tròn nội tiếp tam giác $T_0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/figures/fig-03-b6.svg' | relative_url }}" alt="Hình vẽ Bài 6/111: Tam giác A0B0C0 với đường tròn nội tiếp tâm O và tam giác tiếp điểm A1B1C1">
  <figcaption>Hình vẽ Bài 6/111</figcaption>
</figure>

Ta có

$$
\begin{aligned}
p_0 &= A_0 B_1 + B_0 C_1 + C_0 A_1 = r(\operatorname{tg} A_1 + \operatorname{tg} B_1 + \operatorname{tg} C_1), \\
2p_1 &= B_1 C_1 + C_1 A_1 + A_1 B_1 = 2r(\sin A_1 + \sin B_1 + \sin C_1).
\end{aligned}
$$

Nhưng theo bất đẳng thức trên ta có

$$
2(\sin A_1 + \sin B_1 + \sin C_1) \le \operatorname{tg} A_1 + \operatorname{tg} B_1 + \operatorname{tg} C_1.
$$

Từ đó suy ra $2p_1 \le p_0$. Tương tự ta có $2p_{i+1} \le p_i$ ($i$ là số nguyên không âm). Từ đó suy ra $p_i \le p_0 / 2^i$. Do đó

$$
p_1 + p_2 + \dots + p_n + \dots \le \frac{p_0}{2} + \frac{p_0}{2^2} + \dots + \frac{p_0}{2^n} + \dots = \frac{p_0/2}{1 - 1/2} = p_0,
$$

tức là $\displaystyle \sum_{i=1}^{\infty} p_i \le p_0$.

Đẳng thức xảy ra khi và chỉ khi tất cả các tam giác $T_i$ đều là tam giác đều; điều này xảy ra khi và chỉ khi tam giác $T_0$ là tam giác đều.

### Bài 7/111

*Các đường chéo của tứ giác nội tiếp $ABCD$ cắt nhau ở $M$. Cho biết bán kính các đường tròn ngoại tiếp của các tam giác $MAB, MBC, MCD$ và $MDA$, hãy tính bán kính của đường tròn ngoại tiếp tứ giác $ABCD$.*

**Lời giải.** Đặt $AB = a, BC = b, CD = c, DA = d$, $\widehat{AMB} = \alpha$, $\widehat{ABM} = \varphi$. Gọi $R_1, R_2, R_3, R_4, R$ theo thứ tự là bán kính các đường tròn ngoại tiếp các tam giác $MAB, MBC, MCD, MDA$ và tứ giác $ABCD$. Ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/figures/fig-03-b7.svg' | relative_url }}" alt="Hình vẽ Bài 7/111: Tứ giác nội tiếp ABCD có hai đường chéo cắt nhau tại M">
  <figcaption>Hình vẽ Bài 7/111</figcaption>
</figure>

$$
\frac{a}{R_1} = \frac{b}{R_2} = \frac{c}{R_3} = \frac{d}{R_4} = 2\sin\alpha.
$$

Mặt khác,

$$
MA = 2R_1 \sin\varphi = 2R_1 \cdot \frac{d}{2R} = \frac{R_1 d}{R}.
$$

Nhưng vì $d = 2R_4 \sin\alpha$ nên ta có:

$$
MA = \frac{2R_1 R_4 \sin\alpha}{R}.
$$

Tương tự:

$$
MC = \frac{2R_2 R_3 \sin\alpha}{R}.
$$

Từ đó:

$$
AC = MA + MC = \frac{(R_1 R_4 + R_2 R_3) \cdot 2\sin\alpha}{R}.
$$

Tương tự:

$$
BD = \frac{(R_1 R_2 + R_3 R_4) \cdot 2\sin\alpha}{R}.
$$

Theo định lý Ptôlêmê: $AC \cdot BD = ac + bd$, tức là

$$
\frac{(R_1 R_2 + R_3 R_4)(R_1 R_4 + R_2 R_3) \cdot 4\sin^2\alpha}{R^2} = (R_1 R_3 + R_2 R_4) \cdot 4\sin^2\alpha.
$$

Từ đó rút ra:

$$
R = \sqrt{\frac{(R_1 R_2 + R_3 R_4)(R_1 R_4 + R_2 R_3)}{R_1 R_3 + R_2 R_4}}.
$$

### Bài 8/111

*Cho hai hàm số $f(x)$ và $g(x)$ xác định với mọi giá trị của $x$, thỏa mãn điều kiện tồn tại số thực $a$ sao cho*

$$
f(x + a) = f(x) + g(x)
$$

*và*

$$
g(x + na) = \begin{cases} g(x) & \text{nếu } n \text{ chẵn,} \\ -g(x) & \text{nếu } n \text{ lẻ,} \end{cases}
$$

*và $f(x) = 1$ nếu $0 \le x \le a$. Chứng minh rằng nếu $|g(x)| \le 1$ thì*

$$
0 \le f(x) \le 2. \tag{1}
$$

**Lời giải** *(của Nguyễn Thị Huyền Hương – Nghi Xuân, Nghệ Tĩnh).* Ta có:

$$
f(x + 2a) = f[(x + a) + a] = f(x + a) + g(x + a).
$$

Mà $f(x + a) = f(x) + g(x)$, $g(x + a) = -g(x)$ nên

$$
f(x + 2a) = f(x).
$$

Vậy $f(x)$ là hàm số tuần hoàn có chu kỳ $2a$. Ta chỉ cần chứng minh bất đẳng thức (1) trong khoảng $0 \le x \le 2a$.

Trong khoảng $0 \le x \le a$, theo giả thiết $f(x) = 1$ nên (1) được thỏa mãn.

Với $a < x \le 2a$, đặt $y = x - a$, ta có:

$$
f(x) = f(y + a) = f(y) + g(y) = 1 + g(y).
$$

Vì $|g(y)| \le 1$ nên trong khoảng này

$$
0 \le f(x) \le 2.
$$

Bất đẳng thức (1) được chứng minh.

*(Các bạn: Nguyễn Văn Nhạc – 11CT Bùi Thị Xuân, TP. Hồ Chí Minh; Nguyễn Hoài Nam – 10A Hoàn Kiếm, Hà Nội; Hoàng Minh Quốc – 12C Bùi Thị Xuân, TP. Hồ Chí Minh; và Đặng Tất Thành – phường 18, quận 3, TP. Hồ Chí Minh có lời giải tương tự.)*

### Bài 9/111

*Cho hình vuông có cạnh bằng $8$ được chia thành $64$ ô vuông đơn vị. Có một loạt các vết cắt làm cho không có một ô vuông nào nguyên vẹn nhưng có ít nhất một đỉnh của hình vuông không có vết cắt nào đi qua, chia hình vuông thành một số chẵn các tam giác bằng nhau. Hỏi số tam giác đó ít nhất là bao nhiêu?*

**Lời giải.** Gọi $A$ là một đỉnh hình vuông không có vết cắt đi qua; thế thì phải có một trong các tam giác bằng nhau là tam giác vuông đỉnh $A$, ta gọi là tam giác $T$. Vì cạnh huyền của tam giác $T$ cắt ô vuông đơn vị có đỉnh $A$ nên bao giờ cũng dựng được một tam giác $AEF$ có $E$ và $F$ nằm trên hai cạnh của hình vuông kề với đỉnh $A$ và cạnh huyền $EF$ đi qua nút $L$ như hình vẽ chứa trọn trong nó tam giác $T$. Như vậy diện tích tam giác $T$, tức là diện tích mỗi tam giác được tạo thành do các vết cắt, bao giờ cũng nhỏ hơn diện tích tam giác $AEF$ lớn nhất có thể có.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/figures/fig-03-b9.svg' | relative_url }}" alt="Hình vẽ Bài 9/111: Lưới 8x8 với đỉnh A, D và tam giác AEF có cạnh huyền đi qua nút L">
  <figcaption>Hình vẽ Bài 9/111</figcaption>
</figure>

Ta tính diện tích tam giác $AEF$ lớn nhất. Về mặt diện tích thì vai trò của $E$ và $F$ hoàn toàn như nhau nên không mất tổng quát có thể giả sử $AF \ge AE$; ta dễ dàng chứng minh được $AEF$ có diện tích lớn nhất khi $F \equiv D$ và diện tích đó bằng $32/7$.

Như vậy diện tích mỗi tam giác do các vết cắt tạo thành nhỏ hơn $32/7$; do đó số tam giác phải lớn hơn $64 : (32/7) = 14$. Vì số tam giác chẵn nên số tam giác ít nhất là $16$.

Ta chỉ ra cách cắt tạo thành $16$ tam giác. Đó là cách cắt tạo thành các tam giác vuông có các cạnh góc vuông bằng $1$ và $8$.

*(Các bạn: Vũ Đức Vinh và Vũ Anh Tuấn – 12C Lê Quí Đôn, TP. Hồ Chí Minh; Nguyễn Hoài Nam – 10D Hoàn Kiếm, Hà Nội có lời giải tốt.)*

*L.H.*

### Bài 10/111

*Cho biết:*

$$
\begin{aligned}
x_1^{a_{11}} + x_2^{a_{12}} + \dots + x_n^{a_{1n}} &= y_1, \\
x_1^{a_{21}} + x_2^{a_{22}} + \dots + x_n^{a_{2n}} &= y_2, \\
&\;\;\vdots \\
x_1^{a_{n1}} + x_2^{a_{n2}} + \dots + x_n^{a_{nn}} &= y_n,
\end{aligned}
$$

*trong đó $x_i > 0$ ($i = 1, 2, \dots, n$) và $a_{1k} + a_{2k} + \dots + a_{nk} = 0$ ($k = 1, 2, \dots, n$). Chứng minh rằng*

$$
y_1^{1979} + y_2^{1979} + \dots + y_n^{1979} \ge n^{1980}.
$$

**Lời giải.** Áp dụng bất đẳng thức Cô-si cho các số dương $x_1^{a_{k1}}, x_2^{a_{k2}}, \dots, x_n^{a_{kn}}$; $k = 1, 2, \dots, n$, ta có

$$
\begin{aligned}
y_1 &\ge n\left(x_1^{a_{11}} \dots x_n^{a_{1n}}\right)^{1/n}, \\
y_2 &\ge n\left(x_1^{a_{21}} \dots x_n^{a_{2n}}\right)^{1/n}, \\
&\;\;\vdots \\
y_n &\ge n\left(x_1^{a_{n1}} \dots x_n^{a_{nn}}\right)^{1/n}.
\end{aligned}
$$

Như vậy

$$
\begin{aligned}
y_1^{1979} + y_2^{1979} + \dots + y_n^{1979}
&\ge n^{1979}\left[\left(x_1^{a_{11}} \dots x_n^{a_{1n}}\right)^{1979/n} + \dots + \left(x_1^{a_{n1}} \dots x_n^{a_{nn}}\right)^{1979/n}\right] \\
&\ge n^{1979} \cdot n \left(x_1^{\sum a_{i1}} \dots x_n^{\sum a_{in}}\right)^{1979/n^2}
\end{aligned}
$$

(do áp dụng bất đẳng thức Cô-si cho các số dương $\left(x_1^{a_{i1}} \dots x_n^{a_{in}}\right)^{1979/n}$, $i = 1, 2, \dots, n$; dấu $\sum$ lấy $i$ từ $1$ đến $n$).

Theo giả thiết $\displaystyle \sum_{i=1}^n a_{ik} = 0$ ($k = 1, 2, \dots, n$), nên

$$
y_1^{1979} + y_2^{1979} + \dots + y_n^{1979} \ge n^{1979} \cdot n = n^{1980}.
$$
