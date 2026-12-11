---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 398)"
slug: "11-giai-bai-ky-truoc-398"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Hồ Quang Vinh, Nguyễn Thanh Hồng, Nguyễn Anh Dũng, Phan Thị Minh Nguyệt, Đặng Hùng Thắng, Nguyễn Minh Đức, Nguyễn Văn Mậu, Nguyễn Minh Hà, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 402
month: "12"
year: 2010
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/402/11-giai-bai-ky-truoc-398/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/398
*Cho số nguyên dương $n$ sao cho $2^n$ và $5^n$ có chữ số đầu tiên giống nhau. Chứng tỏ rằng số tạo bởi hai số $2^n$ và $5^n$ viết liền nhau có $n + 1$ chữ số, trong đó có ít nhất hai chữ số $3$.*

**Lời giải.** Giả sử $2^n$ có $k$ chữ số, $5^n$ có $h$ chữ số và chữ số đầu tiên của cả hai là $a$ ($1 \le a \le 9$). Do $2^n, 5^n$ không chia hết cho $10$ nên

$$a\cdot 10^{k-1} < 2^n < (a + 1)\cdot 10^{k-1}; \qquad a\cdot 10^{h-1} < 5^n < (a + 1)\cdot 10^{h-1}.$$

Nhân theo vế được $a^2\cdot 10^{k+h-2} < 10^n < (a + 1)^2\cdot 10^{k+h-2}$ $(*)$. Vì $1 \le a < 10$ nên $10^{k+h-2} < 10^n < 10^{k+h} \Rightarrow n = k + h - 1 \Leftrightarrow k + h = n + 1$, tức là viết liền $2^n$ và $5^n$ được số có $n + 1$ chữ số. Thay vào $(*)$ thu được $a^2 < 10 < (a + 1)^2 \Rightarrow a = 3$ (tồn tại $n = 5$ với $2^5 = 32, 5^5 = 3125$). Vậy số ghép có ít nhất hai chữ số $3$. $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải tốt ở Hà Nội và Nghệ An. *(Việt Hải)*

---

### Bài T2/398
*Cho tam giác $ABC$ cân tại $A$. Trên đường trung tuyến $BD$ lấy điểm $E$ sao cho $\widehat{DAE} = \widehat{ABD}$. Chứng minh $\widehat{DAE} = \widehat{ECB}$.*

**Lời giải.** Hạ $AF, CG \perp BD$ và $CH \perp AE$ (Hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/11-t2-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T2/398">
  <figcaption>Hình vẽ Bài T2/398</figcaption>
</figure>

Ta có $\triangle ABF = \triangle CAH$ (cạnh huyền – góc nhọn) $\Rightarrow AF = CH$; $\triangle ADF = \triangle CDG$ (cạnh huyền – góc nhọn) $\Rightarrow AF = CG$. Suy ra $CH = CG \Rightarrow \widehat{CEH} = \widehat{CEG}$. Theo tính chất góc ngoài tam giác:

$$\widehat{EBC} + \widehat{ECB} = \widehat{EAC} + \widehat{ECA} = \widehat{EBA} + \widehat{ECA}. \quad (1)$$

Mặt khác $\widehat{EBA} + \widehat{EBC} = \widehat{ECB} + \widehat{ECA}$ (2). Lấy (1) trừ (2) vế theo vế thu được $\widehat{ECB} - \widehat{EBA} = \widehat{EBA} - \widehat{ECB} \Rightarrow \widehat{EBA} = \widehat{ECB}$, tức $\widehat{DAE} = \widehat{ECB}$. $\square$

*Nhận xét:* Khen ngợi các bạn lớp 6–7 giải bằng kiến thức chuẩn ở Vĩnh Phúc, Nghệ An, Quảng Ngãi, Bình Định. *(Nguyễn Xuân Bình)*

---

### Bài T3/398
*Tìm nghiệm nguyên dương của phương trình $x(x + 2y)^3 - y(y + 2x)^3 = 27$ (1).*

**Lời giải.** Khai triển và thu gọn vế trái:

$$\text{(1)} \Leftrightarrow x^4 - y^4 + 6xy(x^2 - y^2) - 8xy(x^2 - y^2) = 27 \Leftrightarrow (x^2 - y^2)(x^2 - 2xy + y^2) = 27 \Leftrightarrow (x + y)(x - y)^3 = 27.$$

Vì $x, y \in \mathbb{N}^*$ nên $x + y > 1$ và $0 < (x - y)^3 < 27$, suy ra $(x - y)^3 = 1$ và $x + y = 27 \Leftrightarrow (x; y) = (14; 13)$. $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải ngắn gọn ở Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hà Nội, Nghệ An, Thanh Hóa, Hà Tĩnh. *(Trần Hữu Nam)*

---

### Bài T4/398
*Tính giá trị biểu thức $P = \sqrt{12\sqrt[3]{2} - 15} + 2\sqrt{3\sqrt[3]{4} - 3}$.*

**Lời giải.**

**Cách 1.** Nhân hai vế với $\sqrt[3]{2} + 1$:

$$\begin{aligned}
(\sqrt[3]{2} + 1)P &= \sqrt{(12\sqrt[3]{2} - 15)(\sqrt[3]{4} + 2\sqrt[3]{2} + 1)} + 2\sqrt{3(\sqrt[3]{4} - 1)(\sqrt[3]{16} + \sqrt[3]{4} + 1)} \\
&= \sqrt{9 + 9\sqrt[3]{4} - 18\sqrt[3]{2}} + 2\sqrt{3\cdot 3} = 3(\sqrt[3]{2} - 1) + 6 = 3(\sqrt[3]{2} + 1).
\end{aligned}$$

Suy ra $P = 3$.

**Cách 2.** Đặt $a = \sqrt[3]{2}$ ($a^3 = 2$). Ta có $P^2 = 12a^2 + 12a - 27 + 12\sqrt{(4a - 5)(a^2 - 1)}$. Vì $(4a - 5)(a^2 - 1) = (a^2 + a - 3)^2$ và $a^2 + a - 3 < 0$ nên $P^2 = 12a^2 + 12a - 27 + 12(3 - a - a^2) = 9 \Rightarrow P = 3$. $\square$

*Nhận xét:* Tuyên dương các bạn giải chặt chẽ ở Nghệ An, Thanh Hóa, Bắc Ninh, Bắc Giang, Hà Tĩnh, Hà Nội. *(Phạm Thị Bạch Ngọc)*

---

### Bài T5/398
*Cho $\triangle ABC$ có $\widehat{ACB} = 70^\circ, \widehat{ABC} = 50^\circ$. Gọi $D, E$ là trung điểm $BC, AD$; dựng $EF \perp BC$ ($F \in BC$). Lấy $M \in EF$; $N, P$ là hình chiếu của $M$ lên $AC, AB$. Biết $N, E, P$ thẳng hàng, tính $\widehat{MAB}$.*

**Lời giải.** Gọi $B_1, C_1$ là trung điểm $AC, AB$ (Hình vẽ). Do $E$ là trung điểm $AD$ nên $B_1, E, C_1$ thẳng hàng và $E$ là trung điểm $B_1 C_1$. Vì $EF \perp BC \parallel B_1 C_1$ nên $ME \perp B_1 C_1$, do đó $\triangle MB_1 C_1$ cân tại $M \Rightarrow \widehat{MC_1 E} = \widehat{MB_1 E}$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/11-t5-hinh.svg' | relative_url }}" alt="Hình vẽ Bài T5/398">
  <figcaption>Hình vẽ Bài T5/398</figcaption>
</figure>

Tứ giác $MNB_1 E$ nội tiếp $\Rightarrow \widehat{MB_1 E} = \widehat{MNE}$ (2); tứ giác $MEPC_1$ nội tiếp $\Rightarrow \widehat{MC_1 E} = \widehat{MPE}$ (3). Kết hợp $N, E, P$ thẳng hàng suy ra $\triangle MNP$ cân tại $M \Rightarrow MN = MP$, tức $M$ nằm trên phân giác trong góc $\widehat{BAC}$. Vậy $\widehat{MAB} = \dfrac{180^\circ - (70^\circ + 50^\circ)}{2} = 30^\circ$. $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải đúng ở Bắc Ninh và Nghệ An. *(Hồ Quang Vinh)*

---

### Bài T6/398
*Tìm giá trị nhỏ nhất của $T = 3\sqrt{1 + 2x^2} + 2\sqrt{40 + 9y^2}$ với $x, y \ge 0$ và $x + y = 1$.*

**Lời giải.**

**Cách 1 (BĐT Bunyakovsky).** Ta có $(1 + 2x^2)\left(1 + \dfrac{2}{9}\right) \ge \left(1 + \dfrac{2}{3}x\right)^2 \Rightarrow 3\sqrt{1 + 2x^2} \ge \dfrac{3\sqrt{11}}{11}(3 + 2x)$ (dấu bằng khi $x = \dfrac{1}{3}$); tương tự $(40 + 9y^2)(40 + 4) \ge (40 + 6y)^2 \Rightarrow 2\sqrt{40 + 9y^2} \ge \dfrac{\sqrt{11}}{11}(40 + 6y)$ (dấu bằng khi $y = \dfrac{2}{3}$). Cộng lại:

$$T \ge \frac{\sqrt{11}}{11}\big(49 + 6(x + y)\big) = 5\sqrt{11}.$$

**Cách 2 (Vectơ — theo bạn Vũ Huy Hoàng, Thái Bình).** Dùng BĐT Minkowski $|\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}|$:

$$T = \sqrt{9 + 9x^2 + 9x^2} + \sqrt{144 + 16 + 36y^2} \ge \sqrt{225 + (3x + 4)^2 + (3x + 6y)^2} \ge \sqrt{225 + \frac{(6x + 6y + 4)^2}{2}} = 5\sqrt{11}.$$

Đẳng thức xảy ra khi và chỉ khi $x = \dfrac{1}{3}, y = \dfrac{2}{3}$. $\square$

*Nhận xét:* Cách 2 cho thấy không cần giả thiết $x, y \ge 0$. Khen ngợi nhiều bạn giải tốt ở Bắc Ninh, Phú Thọ, Vĩnh Phúc, Hải Dương, Hà Nội, Thái Bình, Nam Định, Nghệ An, Kiên Giang, Quảng Trị, Đồng Nai. *(Nguyễn Thanh Hồng)*

---

### Bài T7/398
*Cho tam giác nhọn $ABC$. Chứng minh rằng*

$$\frac{\cos A}{\cos\dfrac{B}{2}\cos\dfrac{C}{2}} + \frac{\cos B}{\cos\dfrac{C}{2}\cos\dfrac{A}{2}} + \frac{\cos C}{\cos\dfrac{A}{2}\cos\dfrac{B}{2}} \ge 2.$$

**Lời giải.** BĐT tương đương với

$$\cos A\cos\frac{A}{2} + \cos B\cos\frac{B}{2} + \cos C\cos\frac{C}{2} \ge 2\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}. \quad (1)$$

Ta có $\cos\dfrac{A}{2} = \sin\dfrac{B + C}{2} \ge \sin\dfrac{B + C}{2}\cos\dfrac{B - C}{2} = \dfrac{1}{2}(\sin B + \sin C)$. Do $\cos A > 0$ nên $\cos A\cos\dfrac{A}{2} \ge \dfrac{1}{2}\cos A(\sin B + \sin C)$. Viết hai BĐT tương tự rồi cộng lại:

$$\text{VT}(1) \ge \frac{1}{2}\big(\sin(A + B) + \sin(B + C) + \sin(C + A)\big) = \frac{1}{2}(\sin A + \sin B + \sin C) = 2\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.$$

Dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét:* Tuyên dương các bạn giải tốt ở Vĩnh Phúc, Phú Thọ, Hải Dương, Hà Tĩnh, Quảng Ngãi, Bến Tre. *(Nguyễn Anh Dũng)*

---

### Bài T8/398
*Cho $\triangle ABC$. Một đường thẳng cắt $BC, CA, AB$ tại $A', B', C'$. Gọi $A'', B'', C''$ lần lượt là điểm đối xứng của $A'$ qua $A$, $B'$ qua $B$, $C'$ qua $C$. Chứng minh $S_{A''B''C''} = 6S_{ABC}$.*

**Lời giải.** Tổng quát với $\overrightarrow{AA'} = k\overrightarrow{AA''}$, $\overrightarrow{BB'} = k\overrightarrow{BB''}$, $\overrightarrow{CC'} = k\overrightarrow{CC''}$ ($k \ne 0$), ta chứng minh công thức tích có hướng:

$$k^2\big[\overrightarrow{A''B''}, \overrightarrow{A''C''}\big] = \big[\overrightarrow{A'B'}, \overrightarrow{A'C'}\big] + (k - 1)(k - 2)\big[\overrightarrow{AB}, \overrightarrow{AC}\big]. \quad (1)$$

Thật vậy, $k\overrightarrow{A''B''} = \overrightarrow{A'B'} + (k - 1)\overrightarrow{AB}$ và $k\overrightarrow{A''C''} = \overrightarrow{A'C'} + (k - 1)\overrightarrow{AC}$. Khai triển tích có hướng và sử dụng

$$\big[\overrightarrow{AB}, \overrightarrow{A'C'}\big] + \big[\overrightarrow{A'B'}, \overrightarrow{AC}\big] = \frac{\overline{A'B}}{\overline{BC}}\big[\overrightarrow{AB}, \overrightarrow{BC}\big] + \frac{\overline{A'C}}{\overline{BC}}\big[\overrightarrow{BC}, \overrightarrow{AC}\big] = -\big[\overrightarrow{AB}, \overrightarrow{AC}\big]$$

ta thu được (1). Áp dụng (1) với $k = -1$ và $A', B', C'$ thẳng hàng ($\big[\overrightarrow{A'B'}, \overrightarrow{A'C'}\big] = 0$) suy ra $\big[\overrightarrow{A''B''}, \overrightarrow{A''C''}\big] = 6\big[\overrightarrow{AB}, \overrightarrow{AC}\big] \Rightarrow S_{A''B''C''} = 6S_{ABC}$. $\square$

*Nhận xét:* Từ (1) còn suy ra tính chất đường thẳng Gauss ($k = \dfrac{1}{2}$) và bài toán VMO 1980 ($k = 2$). Tuyên dương các bạn ở Nghệ An, Hà Nam, Quảng Ninh, Hà Tĩnh, Nam Định, Hải Dương, Phú Thọ, Bình Định. *(Phan Thị Minh Nguyệt)*

---

### Bài T9/398
*Tô màu tất cả các số nguyên dương bằng hai màu trắng và đen sao cho tổng hai số khác màu có màu đen và có vô hạn số trắng. Gọi $q$ là số nguyên dương nhỏ nhất lớn hơn $1$ được tô màu đen. Chứng minh $q$ là số nguyên tố.*

**Lời giải.** *(Theo bạn Lê Văn Tú, 10A1, THPT chuyên Vĩnh Phúc).*

- Nếu $1$ tô trắng: từ $q$ tô đen suy ra $q + 1, q + 2, \dots$ đều tô đen, trái với giả thiết có vô hạn số trắng. Vậy $1$ phải tô đen.
- Nếu $q = 2$ hoặc $q = 3$ thì $q$ nguyên tố. Giả sử $q > 3$: khi đó $q - 2 \in \mathbb{N}^*$, $1 < q - 2 < q$ nên $q - 2$ tô trắng, suy ra $(q - 2) + 1 = q - 1$ tô đen (vì $1$ đen), mâu thuẫn tính nhỏ nhất của $q$ (do $1 < q - 1 < q$). Vậy $q \in \{2, 3\}$ nên $q$ là số nguyên tố. $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải tốt ở Hải Dương, Nam Định, Thanh Hóa, Nghệ An, Bến Tre, Quảng Nam, Phú Yên. *(Đặng Hùng Thắng)*

---

### Bài T10/398
*Tìm tất cả các hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn $f(f^2(m) + 2f^2(n)) = m^2 + 2n^2$ với mọi $m, n \in \mathbb{N}^*$.*

**Lời giải.** Dễ thấy $f$ đơn ánh. Đặt $a = f(1)$, cho $m = n = 1$ được $f(3a^2) = 3$.
- Từ $(5a^2)^2 + 2(a^2)^2 = 27a^4 = (3a^2)^2 + 2(3a^2)^2$, áp dụng phương trình hàm suy ra $f^2(5a^2) + 2f^2(a^2) = f(27) \dots$ chính xác là $f(f^2(5a^2) + 2f^2(a^2)) = 27a^4 = f(f^2(3a^2) + 2f^2(3a^2)) = f(27) \Rightarrow f^2(5a^2) + 2f^2(a^2) = 27$. Do $x^2 + 2y^2 = 27$ chỉ có nghiệm $(3; 3)$ và $(5; 1)$ mà $f$ đơn ánh nên $f(5a^2) = 5$, $f(a^2) = 1$.
- Từ $(5a^2)^2 + 2(2a^2)^2 = (a^2)^2 + 2(4a^2)^2$ suy ra $f^2(4a^2) - f^2(2a^2) = 12 \Rightarrow f(4a^2) = 4, f(2a^2) = 2$.
- Với mọi $m \in \mathbb{N}^*$, từ $(m + 4)^2 + 2(m + 1)^2 = m^2 + 2(m + 3)^2$, bằng quy nạp thu được $f(ka^2) = k, \forall k \in \mathbb{N}^*$.
- Cho $k = a$: $f(a^3) = a = f(1) \Rightarrow a^3 = 1 \Rightarrow a = 1$. Vậy $f(k) = k$ ($\forall k \in \mathbb{N}^*$). $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải đúng ở Hải Phòng, Vĩnh Phúc, Hà Nam, Thanh Hóa, Nghệ An, Bình Định, Bến Tre. *(Nguyễn Minh Đức)*

---

### Bài T11/398
*Xét dãy $(x_n)$ với $x_1 = a \in \mathbb{R}$ và $x_{n+1} = 2x_n^3 - 5x_n^2 + 4x_n$. Tìm $a$ để $(x_n)$ có giới hạn hữu hạn và tìm giới hạn đó.*

**Lời giải.** Đặt $f(t) = 2t^3 - 5t^2 + 4t$. Ta có $f'(t) = 6\left(t - \dfrac{2}{3}\right)(t - 1)$ và $f(t) - t = t(t - 1)(2t - 3)$. Lập bảng biến thiên suy ra các khoảng bất biến $(-\infty; 0)$, $\left(0; \dfrac{3}{2}\right)$ và $\left(\dfrac{3}{2}; +\infty\right)$:
- Nếu $a < 0$: $(x_n)$ giảm, không có giới hạn hữu hạn.
- Nếu $a = 0$: dãy hằng $\lim x_n = 0$.
- Nếu $a > \dfrac{3}{2}$: $(x_n)$ tăng, không có giới hạn hữu hạn.
- Nếu $a = \dfrac{3}{2}$: dãy hằng $\lim x_n = \dfrac{3}{2}$.
- Nếu $0 < a < \dfrac{3}{2}$: mọi $x_n \in \left(0; \dfrac{3}{2}\right)$ và $|x_{n+1} - 1| = (x_n - 1)^2 |2x_n - 1|$. Do $0 < x_n < \dfrac{3}{2}$ nên $(x_n)$ hội tụ về $1$ với mọi $a \in \left(0; \dfrac{3}{2}\right)$ *(lưu ý bản in gốc ở dòng kết luận ghi nhầm chia khoảng $1 < a \le \frac{3}{2}$ thành $\lim x_n = \frac{3}{2}$, trong khi phần chứng minh ngay phía trên đã chỉ ra đúng $\lim x_n = 1$ với mọi $0 < a < \frac{3}{2}$ và $\lim x_n = \frac{3}{2}$ chỉ khi $a = \frac{3}{2}$)*. $\square$

*Nhận xét:* Bài toán tương tự đề thi HSG Quốc gia năm 2005; có trên 50 bạn giải đúng. *(Nguyễn Văn Mậu)*

---

### Bài T12/398
*Cho tứ diện $ABCD$. Tìm tập hợp điểm $P$ nằm trong tứ diện sao cho $xd_A + yd_B + zd_C + td_D = c$ ($x, y, z, t, c > 0$ cho trước; $d_A, d_B, d_C, d_D$ là khoảng cách từ $P$ tới bốn mặt đối diện).*

**Lời giải.** Dùng bổ đề: tập hợp điểm $P$ thỏa mãn $\overrightarrow{OP}\cdot\vec{u} = k$ ($\vec{u} \ne \vec{0}$) là một mặt phẳng vuông góc với $\vec{u}$.

Gọi $I$ là tâm mặt cầu nội tiếp tứ diện (bán kính $r$); $X, Y, Z, T$ là hình chiếu của $I$ lên $(BCD), (CDA), (DAB), (ABC)$; $P_A, P_B, P_C, P_D$ là hình chiếu của $P$ lên bốn mặt đó. Vì $\overrightarrow{IX}$ cùng hướng $\overrightarrow{PP_A}$, ta có $d_A = PP_A = \dfrac{1}{r}\overrightarrow{IX}\cdot\overrightarrow{PP_A} = \dfrac{1}{r}\overrightarrow{IX}\cdot(\overrightarrow{PI} + \overrightarrow{IP_A}) = \dfrac{1}{r}\overrightarrow{IX}\cdot\overrightarrow{PI} + r$. Tương tự cho ba mặt còn lại, cộng theo hệ số $x, y, z, t$:

$$xd_A + yd_B + zd_C + td_D = c \iff \overrightarrow{IP}\cdot(x\overrightarrow{IX} + y\overrightarrow{IY} + z\overrightarrow{IZ} + t\overrightarrow{IT}) = r\big((x + y + z + t)r - c\big).$$

Do đó tập hợp điểm $P$ là giao của mặt phẳng $(\alpha)$ xác định bởi đẳng thức vectơ trên với miền trong của tứ diện $ABCD$. $\square$

*Nhận xét:* Tuyên dương hai bạn có lời giải tốt: Võ Văn Huy (Phú Yên) và Nguyễn Hồng Sơn (Quảng Nam). *(Nguyễn Minh Hà)*

---

### Bài L1/398
*Một tia sáng chiếu lên bản mặt song song bề dày $a = 2\text{ cm}$ dưới góc tới $\alpha = 30^\circ$. Xác định góc ló và độ dịch chuyển ngang nếu:*
*a) Chiết suất không đổi $n = 1{,}5$.*
*b) Chiết suất thay đổi theo phương pháp tuyến $n = 1 + \dfrac{y}{a}$.*

**Lời giải.**

a) (Hình 1) Theo định luật khúc xạ: $\sin\alpha = n\sin\beta = \sin\alpha' \Rightarrow \alpha' = \alpha = 30^\circ$ (tia ló song song tia tới), và $\sin\beta = \dfrac{1}{3} \Rightarrow \beta \approx 19^\circ 47'$. Độ dịch chuyển ngang:

$$OH = OI\sin(\alpha - \beta) = a\frac{\sin(\alpha - \beta)}{\cos\beta} \approx 0{,}38\text{ cm}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/11-l1-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài L1/398">
  <figcaption>Hình 1 (L1/398)</figcaption>
</figure>

b) Chia bản mặt thành các lớp mỏng bề dày $dy$ (Hình 2). Định luật khúc xạ cho $n_i\sin\alpha_i = \sin\alpha = \sin\alpha' \Rightarrow \alpha' = 30^\circ$ và $\sin\alpha_i = \dfrac{a\sin\alpha}{a + y}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/11-l1-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài L1/398">
  <figcaption>Hình 2 (L1/398)</figcaption>
</figure>

Ta có $dx = \tan\alpha_i\,dy = \dfrac{dy}{\sqrt{\left(\frac{a + y}{a\sin\alpha}\right)^2 - 1}}$, tích phân từ $y = 0$ đến $y = a$:

$$KI = x_I = a\sin\alpha \left.\ln\left(\frac{a + y}{a\sin\alpha} + \sqrt{\left(\frac{a + y}{a\sin\alpha}\right)^2 - 1}\right)\right|_0^a \approx 0{,}75\text{ cm}.$$

Với $\tan\beta = \dfrac{KI}{a} = \dfrac{3}{8}$, độ dịch chuyển ngang $OH = a\dfrac{\sin(\alpha - \beta)}{\cos\beta} \approx 0{,}35\text{ cm}$. $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải đúng ở Thái Nguyên và Thanh Hóa. *(Nguyễn Xuân Quang)*

---

### Bài L2/398
*Hai thí nghiệm va chạm đàn hồi trên mặt băng nằm ngang nhẵn giữa hai trái banh khúc côn cầu khối lượng $m_1, m_2$ như hình vẽ cho kết quả $v'_2 = v''_2$. Tìm tỉ số $\dfrac{m_2}{m_1}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/figures/11-l2-hinh.svg' | relative_url }}" alt="Hình vẽ Bài L2/398">
  <figcaption>Hình vẽ Bài L2/398</figcaption>
</figure>

**Lời giải.** Chọn chiều dương theo chiều $\vec{v}_0$. Bảo toàn động lượng và động năng:
- Thí nghiệm 1: $m_1 v_0 = m_2 v'_2$ (1) và $\dfrac{1}{2}m_1 v_0^2 = \dfrac{1}{2}m_2 v_2'^2$ (2).
- Thí nghiệm 2: $m_2 v_0 = m_2 v''_2 + m_1 v''_1$ (3) và $\dfrac{1}{2}m_2 v_0^2 = \dfrac{1}{2}m_2 v_2''^2 + \dfrac{1}{2}m_1 v_1''^2$ (4).

Vì $v'_2 = v''_2$, từ (1) và (3) suy ra $v''_1 = \dfrac{(m_2 - m_1)v_0}{m_1}$ (5); từ (2) và (4) suy ra $v_1''^2 = \dfrac{(m_2 - m_1)v_0^2}{m_1}$ (6). Từ (5) và (6) tìm được $m_2 = 2m_1$, hay $\dfrac{m_2}{m_1} = 2$. $\square$

*Nhận xét:* Tuyên dương các bạn có lời giải tốt ở Thái Nguyên, Bắc Ninh, Hà Nội, Hà Nam, Nghệ An, Cần Thơ, Bến Tre. *(Nguyễn Văn Thuận)*
