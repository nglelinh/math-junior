---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 302)"
slug: "09-giai-bai-ky-truoc-302"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 306
month: "12"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/306/09-giai-bai-ky-truoc-302/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/302

*Chứng minh rằng nếu $a, b, c$ là các số nguyên khác $0$ thỏa mãn $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} = 3$ thì tích $abc$ là lập phương của một số nguyên.*

**Lời giải** *(Võ Sỹ Bắc, 9/4, THCS Nguyễn Bỉnh Khiêm, Biên Hòa, Đồng Nai và Ngô Vĩnh Thái, 8A1, THCS Giấy Phong Châu, Phú Thọ)*.
Đặt $x^3 = \dfrac{a}{b}$, $y^3 = \dfrac{b}{c}$, $z^3 = \dfrac{c}{a}$. Từ giả thiết có $x^3 + y^3 + z^3 - 3xyz = 0$, hay:
$$(x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) = 0.$$
1. Nếu $x^2 + y^2 + z^2 - xy - yz - zx = 0 \Rightarrow x = y = z \Rightarrow a = b = c$, nên $abc = a^3$.
2. Nếu $x + y + z = 0$, tức $\sqrt[3]{\dfrac{a}{b}} + \sqrt[3]{\dfrac{b}{c}} + \sqrt[3]{\dfrac{c}{a}} = 0$. Nhân hai vế lần lượt với $\sqrt[3]{b^2 c}$ và $\sqrt[3]{ac^2}$ thu được hệ:
   $$\begin{cases} \sqrt[3]{abc} + b + \dfrac{1}{a}\sqrt[3]{a^2 b^2 c^2} = 0 \\ \dfrac{1}{b}\sqrt[3]{a^2 b^2 c^2} + \sqrt[3]{abc} + c = 0. \end{cases}$$
   Khử $\sqrt[3]{a^2 b^2 c^2}$ ta được $(a - b)\sqrt[3]{abc} = b(c - a)$. Vì $x + y + z = 0$ nên $a \ne b$, suy ra:
   $$abc = \left(\frac{b(c - a)}{a - b}\right)^3.$$
   Vì $abc$ là số nguyên và là lập phương của một số hữu tỉ, nên $abc$ là lập phương của một số nguyên.

*Nhận xét (Nguyễn Huy Đoan):* Trong gần 70 bài gửi về chỉ có 9 bài đúng; lỗi phổ biến là giả sử sai $a \le b \le c$ hoặc dùng Cô-si cho số chưa chắc không âm.

---

## Bài T2/302

*Giải phương trình $(2001 - x)^4 + (2003 - x)^4 = 2000 \qquad (1)$.*

**Lời giải.** Đặt $y = 2002 - x$, phương trình trở thành:
$$(y - 1)^4 + (y + 1)^4 = 2000 \iff y^4 + 6y^2 - 999 = 0.$$
Đặt $t = y^2 > 0$, giải $t^2 + 6t - 999 = 0$ được $t = 12\sqrt{7} - 3$. Vậy phương trình $(1)$ có hai nghiệm:
$$x_1 = 2002 + \sqrt{12\sqrt{7} - 3}, \qquad x_2 = 2002 - \sqrt{12\sqrt{7} - 3}.$$

*Nhận xét (Việt Hải):* Tổng quát với $(x + a)^4 + (x + b)^4 = c$, đặt $y = x + \dfrac{a + b}{2}$ đưa về phương trình trùng phương $16y^4 + 24(a - b)^2 y^2 + (a - b)^4 - 8c = 0$.

---

## Bài T3/302

*Chứng minh rằng với mọi $x, y, z > 0$ và $m, n \in \mathbb{N}^*$, ta có:*
$$\frac{x^{m+n}}{y^m} + \frac{y^{m+n}}{z^m} + \frac{z^{m+n}}{x^m} \ge x^n + y^n + z^n.$$

**Lời giải** *(Lưu Thị Thu Trang, 9A, THCS Yên Phong, Bắc Ninh)*.
Đặt $a = x^{m+n}, b = y^{m+n}, c = z^{m+n}$, $u = \dfrac{1}{x^m}, v = \dfrac{1}{y^m}, t = \dfrac{1}{z^m}$. Không mất tổng quát, giả sử $x = \max\{x, y, z\}$, khi đó $a \ge b, a \ge c$ và $u \le v, u \le t \Rightarrow (a - c)(v - u) \ge 0 \;(1)$.

Bất đẳng thức cần chứng minh tương đương:
$$av + bt + cu - au - bv - ct \ge 0 \iff (a - c)(v - u) + (b - c)(t - v) \ge 0 \qquad (2).$$
- Nếu $y \ge z > 0$ thì $b \ge c$ và $v \le t \Rightarrow (b - c)(t - v) \ge 0 \;(3)$.
- Nếu $z > y > 0$ thì $b < c$ và $v > t \Rightarrow (b - c)(t - v) > 0$, $(3)$ vẫn đúng.

Cộng $(1)$ và $(3)$ suy ra $(2)$. Đẳng thức xảy ra khi và chỉ khi $x = y = z$.

*(Vũ Đình Hòa)*

---

## Bài T4/302

*Gọi $AD, BE, CF$ là các đường phân giác của tam giác $ABC$ vuông tại $A$. $AD$ cắt $EF$ tại $K$. Đường thẳng qua $K$ song song với $BC$ cắt $AB, AC$ tại $M, N$. Chứng minh $MN \ge \dfrac{2 - \sqrt{2}}{2}(AB + AC)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-12-bai-t4-302.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/302">
  <figcaption>Hình vẽ minh họa Bài T4/302.</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, AC = b, AB = c$. Ta có $a^2 = b^2 + c^2 \ge \dfrac{1}{2}(b + c)^2 \Rightarrow \dfrac{b + c}{a} \le \sqrt{2} \;(1)$.

Vì $CF$ và $BE$ là phân giác nên:
$$AF = \frac{bc}{a + b}, \qquad AE = \frac{bc}{a + c} \qquad (2).$$
Xét diện tích $\triangle ABD + \triangle ADC = \triangle ABC$ ta được $AD = \dfrac{\sqrt{2}\,bc}{b + c}$. Tương tự trong $\triangle AEF$:
$$AK = \frac{\sqrt{2}\,AE \cdot AF}{AE + AF} = \frac{\sqrt{2}\,bc}{2a + b + c}.$$
Do $MN \parallel BC$:
$$\frac{MN}{a} = \frac{AK}{AD} = \frac{b + c}{2a + b + c} \implies MN = (b + c)\cdot \frac{1}{2 + \dfrac{b + c}{a}} \ge \frac{b + c}{2 + \sqrt{2}} = \frac{2 - \sqrt{2}}{2}(AB + AC).$$
Đẳng thức xảy ra khi $\triangle ABC$ vuông cân tại $A$.

*(VKT)*

---

## Bài T5/302

*Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác. Các điểm $A_1 \in BC, B_1 \in CA, C_1 \in AB$ thỏa $A_1B_1 \parallel AM$, $B_1C_1 \parallel BM$, $C_1A_1 \parallel CM$. Chứng minh $S(A_1B_1C_1) \le \dfrac{1}{3}S(ABC)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-13-bai-t5-302.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/302">
  <figcaption>Hình vẽ minh họa Bài T5/302.</figcaption>
</figure>

**Lời giải.** Vì $MB \parallel B_1C_1$ nên $S(BB_1C_1) = S(MB_1C_1)$, suy ra:
$$\frac{AB_1}{AC} = \frac{S(AB_1B)}{S(ACB)} = \frac{S(AB_1C_1) + S(BB_1C_1)}{S(ABC)} = \frac{S(AB_1MC_1)}{S(ABC)} \qquad (1).$$
Tương tự cho $\dfrac{BC_1}{BA}$ và $\dfrac{CA_1}{CB}$, cộng lại ta được:
$$\frac{AB_1}{AC} + \frac{BC_1}{BA} + \frac{CA_1}{CB} = 1 \qquad (*).$$
Mặt khác:
$$\frac{S(MB_1C_1)}{S(ABC)} = \frac{S(BB_1C_1)}{S(ABC)} = \frac{BC_1}{BA}\cdot\frac{AB_1}{AC}.$$
Viết tương tự cho $S(MC_1A_1)$ và $S(MA_1B_1)$ rồi cộng ba đẳng thức:
$$\frac{S(A_1B_1C_1)}{S(ABC)} = \frac{BC_1}{BA}\cdot\frac{AB_1}{AC} + \frac{CA_1}{CB}\cdot\frac{BC_1}{BA} + \frac{AB_1}{AC}\cdot\frac{CA_1}{CB} \le \frac{1}{3}\left(\frac{AB_1}{AC} + \frac{BC_1}{BA} + \frac{CA_1}{CB}\right)^2 = \frac{1}{3}.$$
Đẳng thức xảy ra khi và chỉ khi $M$ là trọng tâm $\triangle ABC$.

*(Nguyễn Minh Hà)*

---

## Bài T6/302

*Xét hàm $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ thỏa: (1) $f(n + 1) \in \{f(n) - 1,\; 4f(n) - 1\}$ với mọi $n \ge 1$; (2) $f$ là song ánh trên $\mathbb{Z}^+$. Tính $f(2002)$.*

**Lời giải** *(Vũ Nhật Huy, 12A1, THPT chuyên Vĩnh Phúc)*.
Nhận xét:
- (a) Nếu $f(n + 1) > f(n)$ thì $f(k) > f(n)\;\forall k \ge n + 1$.
- (b) $f(n + 1) = f(n) - 1$ nếu $f(n) - 1 \notin \{f(1), \dots, f(n)\}$, ngược lại $f(n + 1) = 4f(n) - 1$.
- (c) Nếu $f(1) \ne 1$, tồn tại $a$ sao cho $f(a) = 1 \Rightarrow f(a + 1) = 3 \Rightarrow f(a - 1) = 2 \Rightarrow a = 2 \Rightarrow f(1) = 2$. Vậy $f(1) \in \{1, 2\}$.

- **Trường hợp 1 ($f(1) = 1$):** Quy nạp chứng minh $f(2^n + k) = 2^{n+1} - (k + 1)$ với $0 \le k \le 2^n - 1$. Thay $2002 = 2^{10} + 978$ được $f(2002) = 2048 - 979 = 1069$.
- **Trường hợp 2 ($f(1) = 2$):** Tương tự chứng minh $f(4^n + k) = 3 \cdot 4^n - (k + 1)$ với $0 \le k \le 2 \cdot 4^n - 1$ và $f(4^n + k) = 6 \cdot 4^n - (k + 1)$ với $2 \cdot 4^n \le k \le 3 \cdot 4^n - 1$. Suy ra $f(2002) = 2093$.

Vậy $f(2002) = 1069$ hoặc $f(2002) = 2093$.

*(Đặng Hùng Thắng)*

---

## Bài T7/302

*Chứng minh $\dfrac{x^m y^n}{z^n} + \dfrac{y^m z^n}{x^n} + \dfrac{z^m x^n}{y^n} \ge x^m + y^m + z^m$ với $x \ge y \ge z > 0$ và $m \ge n > 0$.*

**Lời giải** *(Nguyễn Xuân Trường, 9A, THCS Giấy Phong Châu, Phú Thọ)*.
Xét hiệu:
$$H = \frac{x^m(y^n - z^n)}{z^n} + \frac{y^m(z^n - x^n)}{x^n} + \frac{z^m(x^n - y^n)}{y^n}.$$
Do $x \ge y \ge z > 0$ và $m \ge n > 0$:
$$y^n H \ge x^m(y^n - z^n) + y^m(z^n - x^n) + z^m(x^n - y^n) = (x^m - y^m)(y^n - z^n) - (x^n - y^n)(y^m - z^m) = K \qquad (1).$$
Nếu $(x - y)(y - z) = 0$ thì $K = 0 \Rightarrow H \ge 0$. Nếu $x > y > z$:
$$\frac{x^m - y^m}{y^m - z^m} \ge \frac{x^n y^{m-n} - y^m}{y^m - z^n y^{m-n}} = \frac{x^n - y^n}{y^n - z^n} \implies K \ge 0 \implies H \ge 0.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z$.

*(Nguyễn Minh Đức)*

---

## Bài T8/302

*Chứng minh $\displaystyle\sum_{i=k}^n \frac{1}{C_i^k} = 1 + \frac{1}{k - 1} - \frac{C_{n-1}^{k-1}}{C_{n-1}^{k-2} \cdot C_n^k}$ với $n \ge k \ge 2$.*

**Lời giải.** Với mọi $j > k$, kiểm tra trực tiếp:
$$\frac{1}{j C_{j-1}^k} - \frac{1}{(j + 1) C_j^k} = \frac{k!(j - k - 1)!}{(j + 1)!}\big[(j + 1) - (j - k)\big] = \frac{(k + 1)!(j - k - 1)!}{(j + 1)!} = \frac{1}{(j + 1)C_j^{k+1}}.$$
Cộng theo $j$ từ $k + 1$ đến $n + 1$ thu được:
$$\sum_{j=k+1}^{n+1} \frac{1}{(j + 1)C_j^{k+1}} = \frac{1}{k + 1} - \frac{1}{(n + 2)C_{n+1}^k}.$$
Vì $(k + 2)C_{j+1}^{k+2} = (j + 1)C_j^{k+1}$, nhân hai vế với $k + 2$ ta được:
$$\sum_{j=k+1}^{n+1} \frac{1}{C_{j+1}^{k+2}} = \frac{k + 2}{k + 1} - \frac{k + 2}{(n + 2)C_{n+1}^k} = 1 + \frac{1}{k + 1} - \frac{C_{n+1}^{k+1}}{C_{n+1}^k \cdot C_{n+2}^{k+2}}.$$
Đổi chỉ số $m = k + 2$, $p = n + 2$ ($p \ge m \ge 2$) ta thu được đúng đẳng thức cần chứng minh.

*(Quang Phúc)*

---

## Bài T9/302

*Cho tam giác nhọn $ABC$. Các đường cao $AA_1, BB_1, CC_1$ cắt đường tròn ngoại tiếp lần thứ hai tại $A_2, B_2, C_2$. Chứng minh:*
$$\frac{4\sqrt{3}}{3}(A_1B_1 + B_1C_1 + C_1A_1) \le AA_2 + BB_2 + CC_2 \le \frac{2\sqrt{3}}{3}(AB + BC + CA) \qquad (*).$$

**Lời giải.** Ta có $AA_2 = 2R\cos(B - C)$, $BB_2 = 2R\cos(C - A)$, $CC_2 = 2R\cos(A - B)$ và $B_1C_1 = R\sin 2A$, $C_1A_1 = R\sin 2B$, $A_1B_1 = R\sin 2C$. Bất đẳng thức $(*)$ trở thành:
$$\frac{4}{\sqrt{3}}S_{ABC} \le \frac{1}{2}(ab + bc + ca) - R(R + r) \le \frac{R}{\sqrt{3}}(a + b + c) \qquad (**).$$
Sử dụng các kết quả chuẩn của tam giác nhọn: $R \ge 2r$, $a^2 + b^2 + c^2 \le 9R^2$, $2(ab + bc + ca) = a^2 + b^2 + c^2 + 4r(r + 4R)$ và $a^2 + b^2 + c^2 \ge 4(R + r)^2$ (chứng minh nhờ Cô-si trên $2\cos A\cos B \le \frac{1}{2}(\sin 2A\cot B + \sin 2B\cot A)$), ta có:
- *Vế trái:* $16p^2 \le 3(5R + 2r)^2 \Rightarrow \dfrac{4pr}{\sqrt{3}} \le 2r^2 + 5Rr \le \dfrac{1}{2}(ab + bc + ca) - R(R + r)$.
- *Vế phải:* Từ $R \ge \dfrac{a + b + c}{3\sqrt{3}}$ và $ab + bc + ca \le \dfrac{9R^2}{2} + 2r(r + 4R) \le 6R^2 + 6Rr$, suy ra $\dfrac{1}{2}(ab + bc + ca) - R(R + r) \le \dfrac{R}{\sqrt{3}}(a + b + c)$.

Đẳng thức xảy ra ở cả hai vế khi và chỉ khi $\triangle ABC$ đều.

*(Hồ Quang Vinh)*

---

## Bài T10/302

*Gọi $V, r, R$ là thể tích, bán kính mặt cầu nội tiếp và ngoại tiếp tứ diện $ABCD$. Chứng minh $\dfrac{r}{R} \ge \dfrac{24V^2}{AB \cdot AC \cdot AD \cdot BC \cdot BD \cdot CD}$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Kí hiệu $a = BC, a' = DA, b = CA, b' = DB, c = AB, c' = DC$ và $S_a, S_b, S_c, S_d$ là diện tích bốn mặt.
- **Bổ đề 1:** Với mọi tam giác cạnh $a, b, c$ diện tích $S$, từ $a^2 + b^2 + c^2 \le 9R^2$ và $abc = 4RS$ suy ra $S \le \dfrac{3abc}{4\sqrt{a^2 + b^2 + c^2}}$ (đẳng thức khi tam giác đều).
- **Bổ đề 2:** Bằng công thức Hê-rông cho bốn mặt, ta có:
  $$4(S_a^2 + S_b^2 + S_c^2 + S_d^2) \le a^2a'^2 + b^2b'^2 + c^2c'^2.$$
  Áp dụng Bu-nhi-a-cốp-xki suy ra $S_a + S_b + S_c + S_d \le \sqrt{a^2a'^2 + b^2b'^2 + c^2c'^2}$ (đẳng thức khi tứ diện đều).
- **Bổ đề 3 (Công thức Crelle):** Tồn tại tam giác $(\mathscr{T})$ cạnh $aa', bb', cc'$ có diện tích $\Sigma = 6VR$.

Áp dụng Bổ đề 1 cho tam giác $(\mathscr{T})$ kết hợp Bổ đề 2 và công thức $3V = r(S_a + S_b + S_c + S_d)$, ta thu được ngay:
$$\frac{r}{R} \ge \frac{24V^2}{aa'bb'cc'}.$$
Đẳng thức xảy ra khi và chỉ khi $ABCD$ là tứ diện đều.

*(Nguyễn Đăng Phất)*

---

## Bài L1/302

*Trên mặt bàn ngang có chiếc nêm khối lượng $M$, mặt cắt tam giác $ABC$ vuông tại $B$, góc $\widehat{BAC} = \theta$, chiều cao từ $B$ xuống sàn là $h$. Tại $A$ đặt vật $m$, truyền vận tốc $v_0$ dọc theo $AB$. Bỏ qua mọi ma sát. Tìm điều kiện $v_0$ để vật vượt qua đỉnh $B$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-14-bai-l1-302.svg' | relative_url }}" alt="Hình vẽ giải Bài L1/302">
  <figcaption>Hình vẽ minh họa Bài L1/302.</figcaption>
</figure>

**Lời giải.** Xét vận tốc tới hạn $v_{0\min}$ để vật vừa tới đỉnh $B$ thì đứng yên so với nêm (cùng vận tốc ngang $u$). Bảo toàn động lượng theo phương ngang và bảo toàn cơ năng:
$$m v_{0\min}\cos\theta = (m + M)u, \qquad \frac{m v_{0\min}^2}{2} = \frac{(m + M)u^2}{2} + mgh.$$
Khử $u$ thu được:
$$v_{0\min} = \sqrt{\frac{2gh(m + M)}{M + m\sin^2\theta}}.$$
Vậy để vật vượt qua đỉnh $B$, cần $v_0 > \sqrt{\dfrac{2gh(m + M)}{M + m\sin^2\theta}}$.

*(Mai Anh)*

---

## Bài L2/302

*Hai thanh ray đồng chất tiết diện $S$, chiều dài $2L$, điện trở suất $\rho$, đặt nằm ngang song song cách nhau $l$, hai đầu nối với hai nguồn giống nhau suất điện động $E$ (điện trở trong không đáng kể). Thanh kim loại khối lượng $m$, chiều dài $l$, điện trở $R$ trượt không ma sát trên hai ray trong từ trường đều $\vec{B}$ thẳng đứng. Dịch thanh khỏi vị trí cân bằng một đoạn nhỏ song song hai ray. Chứng minh thanh dao động điều hòa và tìm chu kì $T$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-15-bai-l2-302.svg' | relative_url }}" alt="Hình vẽ giải Bài L2/302">
  <figcaption>Hình vẽ minh họa Bài L2/302.</figcaption>
</figure>

**Lời giải.** Ở vị trí cân bằng, lực từ bằng $0 \Rightarrow I_2 = 0$, nên vị trí cân bằng là trung điểm $O$ của hai ray. Khi thanh lệch đoạn nhỏ $|x| \ll L$, áp dụng định luật Kirchhoff cho hai vòng mạch:
$$I_1 + I_2 = I_3, \qquad \frac{2I_1 \rho}{S}(L + |x|) - I_2 R = E, \qquad \frac{2I_3 \rho}{S}(L - |x|) + I_2 R = E.$$
Giải hệ và bỏ qua $x^2 \ll L^2$:
$$I_2 = \frac{E|x|}{\dfrac{\rho}{S}(L^2 - x^2) + RL} \approx \frac{E|x|}{L\left(\dfrac{\rho}{S}L + R\right)}.$$
Lực từ kéo thanh về $O$ có độ lớn $F = I_2 B l$, nên phương trình động lực học là:
$$mx'' = -\frac{EBl}{L\left(\dfrac{\rho}{S}L + R\right)}x \implies x'' + \omega^2 x = 0.$$
Vậy thanh dao động điều hòa với chu kì:
$$T = 2\pi\sqrt{\frac{mL\left(\dfrac{\rho}{S}L + R\right)}{EBl}}.$$

*(Mai Anh)*
