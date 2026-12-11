---
layout: thtt_article
title: "Giải toán hình không gian bằng phương pháp phương trình đường và mặt"
slug: "06-giai-toan-hinh-khong-gian-bang-phuong-phap-phuong-trinh-duong-va-mat"
section: "Dành cho các bạn đang chuẩn bị thi vào Đại học"
author: "Vũ Đình Hoàng (Hà Nội)"
issue: 245
month: "11"
year: 1997
magazine_pages: "15–16, Bìa 3–4"
pages: "15–16, Bìa 3–4"
lang: vi
permalink: /thtt/245/06-giai-toan-hinh-khong-gian-bang-phuong-phap-phuong-trinh-duong-va-mat/
---

## I. Một số kiến thức cơ bản

### 1. Liên quan giữa cặp vectơ chỉ phương và pháp vectơ của mặt phẳng $(\alpha)$

Giả sử $\overrightarrow{a_1} = (x_1, y_1, z_1)$, $\overrightarrow{a_2} = (x_2, y_2, z_2)$ là cặp vectơ chỉ phương và $\vec{n} = (A, B, C)$ là pháp vectơ của $(\alpha)$. Thế thì:
$$A = \begin{vmatrix} y_1 & z_1 \\ y_2 & z_2 \end{vmatrix}, \quad B = \begin{vmatrix} z_1 & x_1 \\ z_2 & x_2 \end{vmatrix}, \quad C = \begin{vmatrix} x_1 & y_1 \\ x_2 & y_2 \end{vmatrix} \qquad (1)$$
(chú ý là $\overrightarrow{a_1}, \overrightarrow{a_2}$ và $\vec{n} \neq \vec{0}$).

### 2. Điều kiện để hai điểm khác phía đối với một mặt phẳng $(\alpha)$

**Định lí.** Cho $(\alpha)$ có phương trình $Ax + By + Cz + D = 0$ ($A^2 + B^2 + C^2 \neq 0$). Điều kiện cần và đủ để hai điểm $M(x_1, y_1, z_1)$ và $N(x_2, y_2, z_2)$ ở khác phía đối với mặt phẳng $(\alpha)$ là:
$$f(M)\cdot f(N) < 0 \qquad (2)$$
(trong đó $f(M) = Ax_1 + By_1 + Cz_1 + D$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-06-h1-hai-diem-khac-phia.svg' | relative_url }}" alt="Hình 1: Mặt phẳng (alpha) cắt đoạn MN tại I">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Giả sử $(\alpha)$ cắt đoạn $MN$ tại $I(x_0, y_0, z_0)$, suy ra $\overrightarrow{IM} = k\overrightarrow{IN}$ ($k < 0$).

Ta có $\overrightarrow{IM} = (x_1 - x_0, y_1 - y_0, z_1 - z_0)$, $\overrightarrow{IN} = (x_2 - x_0, y_2 - y_0, z_2 - z_0)$. Vậy:
$$\begin{cases} x_1 - x_0 = k(x_2 - x_0) \\ y_1 - y_0 = k(y_2 - y_0) \\ z_1 - z_0 = k(z_2 - z_0) \end{cases} \iff \begin{cases} (k - 1)x_0 = kx_2 - x_1 \\ (k - 1)y_0 = ky_2 - y_1 \\ (k - 1)z_0 = kz_2 - z_1 \end{cases}$$

Nhân cả hai vế của các đẳng thức trên lần lượt với $A, B, C$ ta được:
$$\begin{cases} A(k - 1)x_0 = Akx_2 - Ax_1 & (a) \\ B(k - 1)y_0 = Bky_2 - By_1 & (b) \\ C(k - 1)z_0 = Ckz_2 - Cz_1 & (c) \end{cases}$$

Cộng vế với vế của $(a), (b), (c)$ và cộng thêm vào cả hai vế của đẳng thức thu được với $D(k - 1)$, ta được:
$$(k - 1)(Ax_0 + By_0 + Cz_0 + D) = k(Ax_2 + By_2 + Cz_2 + D) - (Ax_1 + By_1 + Cz_1 + D)$$
hay $f(M) = kf(N) \Rightarrow f(M)\cdot f(N) = k[f(N)]^2 < 0$.

Đảo lại nếu hai điểm $M, N$ thỏa mãn $(2)$ thì ta dễ dàng suy ra $M, N$ ở khác phía đối với $(\alpha)$.

## II. Các bài toán

### Bài toán 1 *(dựa theo đề thi vô địch toán quốc tế lần 1)*

**Đề bài.** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh bằng $1$. $M, N, I$ di động trên $AA', BC, C'D'$ sao cho $A'M = BN = C'I = a$ ($0 \le a \le 1$).
1. $(\alpha)$ là mặt phẳng qua $M, N, I$. Chứng minh rằng $(\alpha)$ luôn tự song song.
2. Tính $d(A, (\alpha))$ (khoảng cách từ $A$ đến $(\alpha)$) theo $a$.
3. Tính diện tích tam giác $MNI$ theo $a$ và xác định $M$ để diện tích đó nhỏ nhất.
4. Chứng minh rằng trọng tâm $G$ của tam giác $MNI$ thuộc một đường cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-06-h2-lap-phuong-1.svg' | relative_url }}" alt="Hình 2: Hình lập phương ABCD.A'B'C'D' với hệ tọa độ gốc A và tam giác MNI">
  <figcaption>Hình 2 (H.2)</figcaption>
</figure>

**Giải.** Chọn hệ tọa độ như hình bên (H.2): $A(0, 0, 0)$, $B(1, 0, 0)$, $D(0, 1, 0)$, $A'(0, 0, 1)$.

1) Ta dễ dàng suy ra:
$$C(1, 1, 0), \quad B'(1, 0, 1), \quad C'(1, 1, 1), \quad D'(0, 1, 1),$$
$$M(0, 0, 1 - a), \quad I(1 - a, 1, 1), \quad N(1, a, 0).$$

Để chứng minh $(\alpha)$ tự song song ta chỉ cần chứng minh pháp vectơ của $(\alpha)$ là xác định (không phụ thuộc $a$). Thật vậy, $\overrightarrow{MN} = (1, a, a - 1)$ và $\overrightarrow{MI} = (1 - a, 1, a)$ là cặp vectơ chỉ phương của $(\alpha)$ thì pháp vectơ là:
$$\vec{n} = \left(\begin{vmatrix} a & a - 1 \\ 1 & a \end{vmatrix},\; \begin{vmatrix} a - 1 & 1 \\ a & 1 - a \end{vmatrix},\; \begin{vmatrix} 1 & a \\ 1 - a & 1 \end{vmatrix}\right) = (a^2 - a + 1)(1, -1, 1).$$
Vì $a^2 - a + 1 > 0$, ta có thể chọn vectơ $\overrightarrow{n_1} = (1, -1, 1)$ là pháp vectơ cố định của $(\alpha)$ (đpcm).

2) Trước hết lập phương trình $(\alpha)$ biết pháp vectơ $\overrightarrow{n_1} = (1, -1, 1)$ và qua điểm $M(0, 0, 1 - a)$ là:
$$(x - 0) - (y - 0) + [z - (1 - a)] = 0 \iff x - y + z + a - 1 = 0.$$
Vậy:
$$d(A, (\alpha)) = \frac{|a - 1|}{\sqrt{1^2 + (-1)^2 + 1^2}} = \frac{1 - a}{\sqrt{3}}.$$

3) Ta có công thức diện tích tam giác:
$$S_{\triangle ABC} = \frac{1}{2}\sqrt{AB^2\cdot AC^2 - (\overrightarrow{AB}\cdot\overrightarrow{AC})^2}.$$
Vậy:
$$S_{\triangle MNI} = \frac{1}{2}\sqrt{MN^2\cdot MI^2 - (\overrightarrow{MN}\cdot\overrightarrow{MI})^2}. \qquad (3)$$
Ta tính:
$$MN^2 = 1^2 + a^2 + (a - 1)^2 = 2(a^2 - a + 1) \qquad (4)$$
$$MI^2 = (1 - a)^2 + 1^2 + a^2 = 2(a^2 - a + 1) \qquad (5)$$
$$\overrightarrow{MN}\cdot\overrightarrow{MI} = (1 - a) + a + a(a - 1) = a^2 - a + 1. \qquad (6)$$
Thay $(4), (5), (6)$ vào $(3)$ ta được:
$$S_{\triangle MNI} = S = \frac{\sqrt{3}}{2}(a^2 - a + 1).$$
Rõ ràng $S$ nhỏ nhất khi và chỉ khi $a^2 - a + 1 = \left(a - \dfrac{1}{2}\right)^2 + \dfrac{3}{4}$ nhỏ nhất $\iff a = \dfrac{1}{2}$, tức là $M$ là trung điểm $AA'$.

4) Gọi $G(x, y, z)$ là trọng tâm của tam giác $MNI$, thế thì:
$$x = \frac{2 - a}{3}, \quad y = \frac{a + 1}{3}, \quad z = \frac{2 - a}{3} \implies \overrightarrow{DG} = \left(\frac{2 - a}{3}, \frac{a - 2}{3}, \frac{2 - a}{3}\right) = \frac{2 - a}{3}(1, -1, 1).$$
Mặt khác $\overrightarrow{DB'} = (1, -1, 1) \Rightarrow G \in DB'$ cố định.

### Bài toán 2

**Đề bài.** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Lấy $M$ thuộc đoạn $AD'$, $N$ thuộc đoạn $BD$ với $AM = DN = x$ ($0 < x < a\sqrt{2}$).
1. Chứng minh rằng $x = \dfrac{a\sqrt{2}}{3}$ thì đoạn $MN$ ngắn nhất.
2. Khi đoạn $MN$ ngắn nhất hãy chứng minh:
   a) $MN$ là đoạn vuông góc chung của $AD'$ và $DB$.
   b) $MN \parallel A'C$.
3. Chứng minh rằng khi $x$ thay đổi thì $MN$ luôn song song với mặt phẳng $(A'BCD')$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-06-h3-lap-phuong-2.svg' | relative_url }}" alt="Hình 3: Hình lập phương ABCD.A'B'C'D' với M thuộc AD' và N thuộc BD">
  <figcaption>Hình 3 (H.3)</figcaption>
</figure>

**Giải.** Chọn hệ tọa độ như hình vẽ (H.3): $A(0, 0, 0)$, $B(a, 0, 0)$, $C(a, a, 0)$, $D(0, a, 0)$, $A'(0, 0, a)$, $B'(a, 0, a)$, $C'(a, a, a)$, $D'(0, a, a)$.

Suy ra $M\left(0, \dfrac{x}{\sqrt{2}}, \dfrac{x}{\sqrt{2}}\right)$, $N\left(\dfrac{x}{\sqrt{2}}, a - \dfrac{x}{\sqrt{2}}, 0\right)$ và:
$$\overrightarrow{MN} = \left(\frac{x}{\sqrt{2}},\; a - x\sqrt{2},\; -\frac{x}{\sqrt{2}}\right).$$

1) Theo đầu bài ta cần tìm $\min |\overrightarrow{MN}|$. Ta có:
$$MN^2 = \frac{x^2}{2} + (a - x\sqrt{2})^2 + \frac{x^2}{2} = 3x^2 - 2\sqrt{2}\,ax + a^2 = 3\left[\left(x - \frac{a\sqrt{2}}{3}\right)^2 + \frac{a^2}{9}\right] \implies \text{đpcm}.$$
*(Lưu ý: $3 \cdot \frac{a^2}{9} = \frac{a^2}{3}$; bản in gốc in nhầm hệ số $\frac{7a^2}{9}$ nhưng giá trị đạt cực tiểu vẫn đúng tại $x = \frac{a\sqrt{2}}{3}$).*

2) $MN$ ngắn nhất lúc đó $x = \dfrac{a\sqrt{2}}{3}$, nên $\overrightarrow{MN} = \dfrac{a}{3}(1, 1, -1)$.
   - a) $MN$ là đoạn vuông góc chung của $AD'$ và $DB$ khi $MN \perp AD'$ và $MN \perp DB$ (tức $\overrightarrow{MN}\cdot\overrightarrow{AD'} = 0$ và $\overrightarrow{MN}\cdot\overrightarrow{DB} = 0$). Ta có $\overrightarrow{AD'} = (0, a, a)$, $\overrightarrow{DB} = (a, -a, 0)$. Như vậy:
     $$\overrightarrow{MN}\cdot\overrightarrow{AD'} = \frac{a}{3}(0 + a - a) = 0 \quad \text{và} \quad \overrightarrow{MN}\cdot\overrightarrow{DB} = \frac{a}{3}(a - a + 0) = 0 \implies \text{đpcm}.$$
   - b) Ta có $\overrightarrow{A'C} = (a, a, -a) = a(1, 1, -1)$. Rõ ràng $\overrightarrow{A'C}$ cộng tuyến với vectơ $\overrightarrow{MN} \implies MN \parallel A'C$ (đpcm).

3) Để chứng minh $MN \parallel (A'BCD')$ chỉ cần chứng minh $\overrightarrow{MN}$ vuông góc với pháp vectơ của $(A'BCD')$ (tức $\overrightarrow{MN}$ là vectơ chỉ phương của $(A'BCD')$) và $M \notin (A'BCD')$. Pháp vectơ của mặt phẳng $(A'BCD')$ là $\overrightarrow{AB'} = (a, 0, a)$. Với mọi $x \in (0, a\sqrt{2})$ ta có:
$$\overrightarrow{MN}\cdot\overrightarrow{AB'} = \frac{x}{\sqrt{2}}\cdot a + (a - x\sqrt{2})\cdot 0 + \left(-\frac{x}{\sqrt{2}}\right)\cdot a = 0$$
suy ra $\overrightarrow{MN}$ song song với giá mặt phẳng $(A'BCD')$ $(7)$. Mặt khác, $M \in AD'$ (với $0 < x < a\sqrt{2}$) mà $AD'$ chỉ chung với $(A'BCD')$ điểm $D'$ nên $M \notin (A'BCD')$ $(8)$. Từ $(7)$ và $(8)$ suy ra $MN \parallel (A'BCD')$.

### Bài toán 3

**Đề bài.** Cho hình lăng trụ đứng $ABC.A_1B_1C_1$ (đáy là tam giác đều) cạnh đáy bằng $a$, đường cao bằng $h$. $M \in AB_1$ của mặt $ABB_1A_1$ sao cho $AM : MB_1 = 5 : 4$. $(\alpha)$ là mặt phẳng qua $M$ và song song với $A_1C$ và $BC_1$.
1. Tính khoảng cách và góc giữa $AC, BC_1$.
2. Xác định thiết diện do $(\alpha)$ cắt lăng trụ.
3. $(\alpha)$ chia $CC_1$ theo tỉ số nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-06-h4-lang-tru.svg' | relative_url }}" alt="Hình 4: Lăng trụ đứng ABC.A1B1C1 với hệ tọa độ gốc A, các điểm M trên AB1 và I trên CC1">
  <figcaption>Hình 4 (H.4)</figcaption>
</figure>

**Giải.** Chọn hệ tọa độ như (H.4): trục tung chứa tia $AC$, gốc $A(0, 0, 0)$, $C(0, a, 0)$, $A_1(0, 0, h)$, $C_1(0, a, h)$, suy ra $B\left(\dfrac{a\sqrt{3}}{2}, \dfrac{a}{2}, 0\right)$ và $B_1\left(\dfrac{a\sqrt{3}}{2}, \dfrac{a}{2}, h\right)$.

1) Khoảng cách giữa $AC$ và $BC_1$ chính là khoảng cách giữa $AC$ và mặt phẳng $(\beta)$ chứa $BC_1$ và song song với $AC$. Ta lập phương trình mặt phẳng $(\beta)$: rõ ràng $\overrightarrow{BC_1} = \left(-\dfrac{a\sqrt{3}}{2}, \dfrac{a}{2}, h\right) = -\dfrac{1}{2}(a\sqrt{3}, -a, -2h)$ và $\overrightarrow{A_1C_1} = (0, a, 0)$ là cặp vectơ chỉ phương của $(\beta)$, suy ra pháp vectơ của $(\beta)$ là:
$$\overrightarrow{n_\beta} = \left(\begin{vmatrix} \dfrac{a}{2} & h \\ a & 0 \end{vmatrix},\; \begin{vmatrix} h & -\dfrac{a\sqrt{3}}{2} \\ 0 & 0 \end{vmatrix},\; \begin{vmatrix} -\dfrac{a\sqrt{3}}{2} & \dfrac{a}{2} \\ 0 & a \end{vmatrix}\right) = \left(-ah, 0, -\frac{a^2\sqrt{3}}{2}\right) = -\frac{a}{2}(2h, 0, a\sqrt{3}).$$

Từ đó mặt phẳng $(\beta)$ có pháp vectơ $\overrightarrow{n_1} = (2h, 0, a\sqrt{3})$ và qua điểm $C_1(0, a, h)$ (hoặc $A_1(0, 0, h)$) có phương trình là:
$$2h(x - 0) + 0(y - 0) + a\sqrt{3}(z - h) = 0 \iff 2hx + a\sqrt{3}z - ah\sqrt{3} = 0.$$

Như vậy ta được:
$$d(AC, BC_1) = d(A, (\beta)) = \frac{|-ah\sqrt{3}|}{\sqrt{4h^2 + 3a^2}} = \frac{ah\sqrt{3}}{\sqrt{4h^2 + 3a^2}}.$$

Để tính góc giữa hai đường thẳng $AC, BC_1$, trước hết ta tính góc giữa hai vectơ $\overrightarrow{AC}$ và $\overrightarrow{BC_1}$. Ta có $\overrightarrow{AC} = (0, a, 0)$ và $\overrightarrow{BC_1} = \left(-\dfrac{a\sqrt{3}}{2}, \dfrac{a}{2}, h\right)$, suy ra:
$$\overrightarrow{AC}\cdot\overrightarrow{BC_1} = \frac{a^2}{2}, \quad AC = a, \quad BC_1^2 = \frac{3a^2}{4} + \frac{a^2}{4} + h^2 = a^2 + h^2 \implies BC_1 = \sqrt{a^2 + h^2}.$$
Từ đó suy ra:
$$\cos(\overrightarrow{AC}, \overrightarrow{BC_1}) = \frac{a}{2\sqrt{a^2 + h^2}} > 0 \implies \cos(AC, BC_1) = \frac{a}{2\sqrt{a^2 + h^2}}.$$

2) & 3) Nếu ta xác định được giao điểm của $(\alpha)$ với $CC_1$ thì ta dễ dàng vẽ được thiết diện tạo bởi $(\alpha)$ và lăng trụ, cho nên ta làm câu 3 trước.

Giả sử $(\alpha)$ cắt $CC_1$ tại $I$. Trước hết cần xét xem $(\alpha)$ chia trong hay chia ngoài đoạn $CC_1$. Muốn vậy cần lập phương trình $(\alpha)$. Cặp vectơ chỉ phương của mặt $(\alpha)$ là $\overrightarrow{BC_1} = \left(-\dfrac{a\sqrt{3}}{2}, \dfrac{a}{2}, h\right)$ và $\overrightarrow{CA_1} = (0, -a, h)$, suy ra pháp vectơ:
$$\overrightarrow{n_\alpha} = \frac{a}{2}\left(3h, \sqrt{3}h, \sqrt{3}a\right) = \frac{a\sqrt{3}}{2}(\sqrt{3}h, h, a).$$
Khi đó phương trình mặt $(\alpha)$ nhận $\vec{n} = (\sqrt{3}h, h, a)$ làm pháp vectơ và qua $M$ có dạng:
$$\sqrt{3}hx + hy + az + D = 0. \qquad (9)$$

Theo giả thiết ta có $AM : MB_1 = 5 : 4 \Rightarrow AM : AB_1 = 5 : 9 \Rightarrow \overrightarrow{AM} = \dfrac{5}{9}\overrightarrow{AB_1}$, nên:
$$M\left(\frac{5a\sqrt{3}}{18}, \frac{5a}{18}, \frac{5h}{9}\right).$$
Thay tọa độ điểm $M$ vào $(9)$ ta được $D = -\dfrac{5}{3}ah$. Vậy phương trình mặt $(\alpha)$ là:
$$3\sqrt{3}hx + 3hy + 3az - 5ah = 0. \qquad (10)$$

Bây giờ ta kiểm tra $(\alpha)$ chia trong hay chia ngoài đoạn $CC_1$ bằng cách xét xem $C(0, a, 0)$ và $C_1(0, a, h)$ ở cùng phía hay khác phía mặt $(\alpha)$. Thật vậy:
$$f(C) = 3ah - 5ah = -2ah < 0, \qquad f(C_1) = 3ah + 3ah - 5ah = ah > 0$$
$$\implies f(C)\cdot f(C_1) = -2a^2h^2 < 0 \iff I \text{ là điểm chia trong đoạn } CC_1.$$

Để tìm $I$, ta viết phương trình tham số của đường thẳng $CC_1$, có vectơ chỉ phương $\overrightarrow{CC_1} = (0, 0, h)$ và qua điểm $C(0, a, 0)$:
$$\begin{cases} x = 0 \\ y = a \\ z = ht \end{cases} \qquad (11)$$
Thay $(11)$ vào $(10)$ ta tìm được $t = \dfrac{2}{3} \Rightarrow z = \dfrac{2}{3}h$. Vậy giao điểm $I$ của $(\alpha)$ và $CC_1$ là $I\left(0, a, \dfrac{2h}{3}\right)$ (tức $(\alpha)$ chia trong đoạn $CC_1$ theo tỉ số $\dfrac{IC}{IC_1} = 2$).

### Bài toán 4

Để củng cố phương pháp phương trình đường và mặt, chúng ta có thể làm thêm bài toán sau:

**Đề bài.** Cho hình vuông $ABCD$ cạnh $a$. Các nửa đường thẳng $Bm, Dn$ vuông góc với $(ABCD)$ và ở về cùng một phía với mặt phẳng ấy. Lấy $M \in Bm, N \in Dn$. Đặt $BM = x, DN = y$.
1. Tính thể tích tứ diện $ACMN$ theo $a, x, y$.
2. Tìm hệ thức giữa $x, y$ để $(ACM) \perp (ACN)$.
3. $x, y$ thỏa mãn (2). $HK$ là đường vuông góc chung của $AC$ và $MN$ ($H \in AC$). Chứng minh $H$ cố định và $HK$ không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-06-h5-tu-dien-acmn.svg' | relative_url }}" alt="Hình 5: Hình vuông ABCD, hai tia Bm, Dn vuông góc đáy, tứ diện ACMN và đoạn vuông góc chung HK">
  <figcaption>Hình 5 (H.5)</figcaption>
</figure>

**Giải.** Để khỏi lẫn trong bài toán ta đặt $BM = b, DN = c$. Chọn hệ tọa độ như (H.5): $B(0, 0, 0)$, $A(a, 0, 0)$, $D(a, a, 0)$, $C(0, a, 0)$, $M(0, 0, b)$, $N(a, a, c)$.

1) Ta có $V_{ACMN} = \dfrac{1}{3}d(M, (ANC))\cdot S_{\triangle ANC}$.

Tính $S_{\triangle ANC} = \dfrac{1}{2}\sqrt{AN^2\cdot AC^2 - (\overrightarrow{AN}\cdot\overrightarrow{AC})^2}$. Với $\overrightarrow{AN} = (0, a, c) \Rightarrow AN^2 = a^2 + c^2$, $\overrightarrow{AC} = (-a, a, 0) \Rightarrow AC^2 = 2a^2$ và $\overrightarrow{AN}\cdot\overrightarrow{AC} = a^2$, ta được:
$$S_{\triangle ANC} = \frac{1}{2}\sqrt{2a^2(a^2 + c^2) - a^4} = \frac{1}{2}a\sqrt{a^2 + 2c^2}.$$

Phương trình mặt phẳng $(ANC)$ là:
$$cx + cy - az - ac = 0.$$

Vậy khoảng cách từ $M(0, 0, b)$ đến $(ANC)$ là:
$$d(M, (ANC)) = \frac{|-ab - ac|}{\sqrt{c^2 + c^2 + a^2}} = \frac{a(b + c)}{\sqrt{a^2 + 2c^2}}.$$
Suy ra:
$$V_{ACMN} = \frac{1}{3}\cdot\frac{a(b + c)}{\sqrt{a^2 + 2c^2}}\cdot\frac{1}{2}a\sqrt{a^2 + 2c^2} = \frac{a^2(b + c)}{6} = \frac{a^2(x + y)}{6}.$$

2) Gọi $\overrightarrow{n_1}, \overrightarrow{n_2}$ là pháp vectơ của $(ANC)$ và $(AMC)$. Rõ ràng $(ANC) \perp (AMC) \iff \overrightarrow{n_1}\cdot\overrightarrow{n_2} = 0$.

Theo trên $\overrightarrow{n_1} = (c, c, -a)$ và tương tự $\overrightarrow{n_2} = (b, b, a)$ (vì $(AMC)$ có phương trình $bx + by + az - ab = 0$). Do đó:
$$\overrightarrow{n_1}\cdot\overrightarrow{n_2} = bc + bc - a^2 = 0 \iff a^2 = 2bc \iff 2xy = a^2.$$
*(Lưu ý: bản in gốc ghi nhầm $bc + bc - a^2 = 0 \Leftrightarrow a^2 = bc$; đúng phải là $a^2 = 2bc$, tức $2xy = a^2$).*

3) Các bạn tự làm tương tự. Nhiều bài toán hình không gian có thể giải được theo phương pháp trên.
