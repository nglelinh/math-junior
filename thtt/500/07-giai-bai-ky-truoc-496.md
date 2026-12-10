---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/496 – T12/496, L1/496 – L2/496)"
slug: "07-giai-bai-ky-truoc-496"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 500
month: 2
year: 2019
magazine_pages: "20–29"
lang: vi
permalink: /thtt/500/07-giai-bai-ky-truoc-496/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/496
*Tìm số gồm ba chữ số sao cho số đó bằng $9$ lần tổng bình phương các chữ số của nó.*

**Lời giải.** Gọi số cần tìm là $\overline{abc} = 9(a^2 + b^2 + c^2)$ với $1 \le a \le 9$ và $0 \le b, c \le 9$. $(1)$

Do $\overline{abc}$ chia hết cho $9$ thì $a + b + c$ cũng chia hết cho $9$, đặt $a + b + c = 9s$ thì:
$$100a + 10b + c = 90a + 10(a + b + c) - 9c = 90a + 90s - 9c.$$
Từ đó và $(1)$ có $90a + 90s - 9c = 9(a^2 + b^2 + c^2)$, tức là $10a + 10s - c = a^2 + b^2 + c^2$. $(2)$
Do $a, b, c$ là các chữ số thì chỉ xảy ra $s \in \{1, 2, 3\}$.

1. Giả sử $a + b + c = 27 = 9\cdot 3$ ($s = 3$): khi đó $a = b = c = 9$, không thỏa mãn $(2)$.
2. Giả sử $a + b + c = 18 = 9\cdot 2$ ($s = 2$): ta có $a^2 + b^2 + 2ab = (18 - c)^2 = 18^2 - 36c + c^2$. Thay vào $(2)$ được $10a + 2ab = 304 - 35c + 2c^2$, suy ra $c = 2e$ ($0 \le e \le 4$) và:
$$a(5 + b) = 152 + e(4e - 35). \quad (3)$$
Kiểm tra lần lượt $e \in \{0, 1, 2, 3, 4\}$ đều không thỏa mãn.
3. Giả sử $a + b + c = 9$ ($s = 1$): ta có $a^2 + b^2 + 2ab = (9 - c)^2 = 81 - 18c + c^2$. Thay vào $(2)$ được $10a + 2ab = 71 - 17c + 2c^2$, suy ra $c = 2e + 1$ ($0 \le e \le 3$) và:
$$a(5 + b) = 28 + e(4e - 13). \quad (4)$$
- Với $e = 0, 1, 3$: không có nghiệm thỏa mãn.
- Với $e = 2, c = 5, a + b = 4$: $(4)$ trở thành $a(5 + b) = 18$, cho nghiệm $a = 3, b = 1, c = 5$.

Vậy bài toán chỉ có một đáp số là $315 = 9(3^2 + 1^2 + 5^2)$.

> *Nhận xét.* Nhiều bạn nhầm với bài toán "bằng $9$ lần bình phương của tổng các chữ số" (vô nghiệm). Các bạn có lời giải tốt: Hoàng Xuân Tú (6A, THCS Tô Hoàng, Hà Nội); Lê Tuấn Nghĩa (6, THCS Đoàn Thị Điểm, Hưng Yên).

*NGUYỄN VIỆT HẢI*

---

### Bài T2/496
*Cho tam giác $ABC$ có $\widehat{B} = 45^\circ$, $\widehat{C} = 30^\circ$. Bên ngoài tam giác $ABC$ lấy điểm $D$ sao cho $\widehat{DBC} = \widehat{DCB} = 15^\circ$. Chứng minh rằng tam giác $ABD$ đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/496">
</figure>

**Lời giải.** Lấy $M \in AC$ sao cho $\widehat{ABM} = 30^\circ$ thì $\widehat{AMB} = 180^\circ - 30^\circ - 105^\circ = 45^\circ$.
Vẽ $AH \perp BC$ tại $H$, $AK \perp BM$ tại $K$.
- $\triangle AHC$ vuông có $\widehat{ACH} = 30^\circ \Rightarrow AC = 2AH$.
- $\triangle AHB$ vuông cân tại $H \Rightarrow AC = \sqrt{2}AB$.
- $\triangle AKB$ vuông có $\widehat{ABK} = 30^\circ \Rightarrow AB = 2AK \Rightarrow AC = 2\sqrt{2}AK$.
- $\triangle AKM$ vuông cân tại $K \Rightarrow AK = \dfrac{AM}{\sqrt{2}} \Rightarrow AC = 2AM \Rightarrow MA = MC$.

Gọi $K' = AD \cap BM$. Ta có $MK' \parallel CD$ (do $\widehat{AMB} = \widehat{ACD} = 45^\circ$). Mà $MC = MA$ nên $K'A = K'D$. Lại có $\widehat{ABK'} = \widehat{DBK'} = 30^\circ$, do đó $\triangle ABD$ cân tại $B$ và có $\widehat{ABD} = 60^\circ$ nên $\triangle ABD$ đều.

> *Nhận xét.* Các bạn có lời giải tốt: Hoàng Thế Hiếu, Hoàng Nguyễn Mai Lương, Thái Trần Thảo Trang, Nguyễn Công An, Thái Huyền Trang, Trần Hồng Minh, Nguyễn Thị Khánh Linh, Nguyễn Tất Tú, Phạm Trọng Toàn, Phạm Ngọc Trinh (Nghệ An); Nguyễn Hoàng Hưng, Đỗ Thị Như Nguyệt, Nguyễn Trần Phương Mai (Quảng Ngãi); Nguyễn Vũ Nhật Minh, Chử Lê Phương Linh (Phú Thọ); Tạ Kim Nam Tuấn (Vĩnh Phúc); Nguyễn Đức Minh, Hoàng Xuân Tú (Hà Nội).

*NGUYỄN THỊ TRƯỜNG*

---

### Bài T3/496
*Cho $x, y, z$ là ba số không âm. Chứng minh rằng:*
$$\bigl[(x + y)(y + z)(z + x)\bigr]^2 \ge xyz(2x + y + z)(2y + z + x)(2z + x + y). \quad (*)$$

**Lời giải.**
- Nếu $xyz = 0$ thì $(*)$ hiển nhiên đúng, đẳng thức xảy ra khi $(x, y, z) \in \{(0, 0, k), (0, k, 0), (k, 0, 0)\}$ ($k \ge 0$).
- Nếu $x, y, z > 0$, chia hai vế cho $(xyz)^4$ và đặt $a = \dfrac{1}{x}, b = \dfrac{1}{y}, c = \dfrac{1}{z}$, $m = ab + bc + ca > 0$, bất đẳng thức trở thành:
$$(a^2 + m)(b^2 + m)(c^2 + m) \ge (ab + m)(bc + m)(ca + m).$$
Theo BĐT Bunyakovsky, $(ab + m)^2 \le (a^2 + m)(b^2 + m)$, $(bc + m)^2 \le (b^2 + m)(c^2 + m)$, $(ca + m)^2 \le (c^2 + m)(a^2 + m)$. Nhân theo vế ba BĐT dương này ta được điều phải chứng minh. Đẳng thức xảy ra khi $x = y = z$ hoặc có hai số bằng $0$.

> *Nhận xét.* Tuyên dương các bạn có lời giải đúng: Lê Ngọc Tùng (Hà Nội); Lê Danh Vinh (Bắc Ninh); Lê Đức Anh (Thanh Hóa); Đặng Đình Văn (Bình Phước).

*PHẠM THỊ BẠCH NGỌC*

---

### Bài T4/496
*Cho nửa đường tròn $(O; R)$ đường kính $AB$ và tiếp tuyến $Ax$. Trên $Ax$ lấy $AK = R$. Đường tròn tâm $K$ bán kính $R$ cắt $KB$ ở $I$, đường tròn tâm $B$ bán kính $BI$ cắt $(O)$ ở $E$. Tia $BE$ cắt $Ax$ ở $C$. Chứng minh rằng đường trung trực của $BC$ là tiếp tuyến của $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/496">
</figure>

**Lời giải.** Gọi $P$ là trung điểm của $BC$; trung trực của $BC$ cắt $AB$ tại $Q$; $T$ là hình chiếu của $O$ trên $PQ$. Ta có $BK = R\sqrt{5}$, suy ra $BI = BE = (\sqrt{5} - 1)R$.
Trong $\triangle ABC$ vuông tại $A$ có $AE \perp BC$, nên:
$$BC = \frac{AB^2}{BE} = \frac{4R^2}{(\sqrt{5} - 1)R} = R(\sqrt{5} + 1) \implies BP = \frac{\sqrt{5} + 1}{2}R.$$
Lại có $PO \parallel AC \Rightarrow PO \perp AB$. Trong $\triangle PQB$ vuông tại $P$:
$$BQ = \frac{BP^2}{BO} = \frac{(\sqrt{5} + 1)^2}{4}R \implies QO = BQ - BO = \frac{\sqrt{5} + 1}{2}R.$$
Theo định lí Thales ($OT \parallel BP$): $OT = \dfrac{BP \cdot QO}{QB} = R$. Vậy $PQ$ tiếp xúc với $(O)$ tại $T$.

> *Nhận xét.* Các bạn có lời giải tốt: Lê Văn Quang Trung (Nghệ An); Lê Ngọc Tùng (Hà Nội); Nguyễn Thị Ngọc Ánh, Nguyễn Vũ Quỳnh Mai, Nguyễn Thị Vân Anh, Nguyễn Thị Oanh, Nguyễn Vũ Ngọc Linh, Hoàng Lê Quỳnh Anh (Vĩnh Phúc).

*NGUYỄN THANH HỒNG*

---

### Bài T5/496
*Giải hệ phương trình:*
$$\begin{cases} x^2(y - 2x^2 y) + y\sqrt{(xy + 1)(3 - xy)} = y^5 \\ x^3(1 - x^2) + x\left(\dfrac{1}{2} + \sqrt{\dfrac{1}{4} + (x^2 - y^2)^2}\right) = x^2 y^2. \end{cases}$$

**Lời giải.** Xét $x \ne 0; y \ne 0$, ĐK: $-1 \le xy \le 3$. Hệ tương đương với:
$$\begin{cases} \sqrt{4 - (1 - xy)^2} = y^4 + 2x^4 - x^2 \\ -2x^2 + 2x^4 - 1 - \sqrt{1 + 4(x^2 - y^2)^2} = -2xy^2 \end{cases}$$
Cộng theo vế ta được:
$$\sqrt{4 - (1 - xy)^2} = \sqrt{1 + 4(x^2 - y^2)^2} + (x - y^2)^2 + 1.$$
Vì $\text{VT} \le 2 \le \text{VP}$ nên dấu "$=$" xảy ra $\iff 1 - xy = 0,\; x^2 - y^2 = 0,\; x - y^2 = 0 \iff x = y = 1$.

> *Nhận xét.* Hai bạn có bài giải tốt (xét cả trường hợp $y = 0, x \ne 0$): Lê Ngọc Tùng (Hà Nội); Trương Ngọc Tâm (Thanh Hóa).

*NGUYỄN ANH DŨNG*

---

### Bài T6/496
*Giải hệ phương trình sau trên tập số thực:*
$$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{xyz} \\ x + y + z = xyz + \dfrac{8}{27}(x + y + z)^3. \end{cases}$$

**Lời giải.** Điều kiện $x, y, z \ne 0$. Từ phương trình đầu suy ra $xy + yz + zx = 1$. $(1)$
Khi đó $x + y + z - xyz = (x + y)(y + z)(z + x)$, nên phương trình thứ hai trở thành:
$$(x + y)(y + z)(z + x) = \frac{8}{27}(x + y + z)^3.$$
Lại có $x^2 + 1 = (x + y)(x + z)$, $y^2 + 1 = (y + x)(y + z)$, $z^2 + 1 = (z + x)(z + y)$, nên:
$$(x^2 + 1)(y^2 + 1)(z^2 + 1) = \frac{8^2}{27^2}(x^2 + y^2 + z^2 + 2)^3 \le \frac{1}{27}(x^2 + y^2 + z^2 + 3)^3.$$
Suy ra $x^2 + y^2 + z^2 \le 1 = xy + yz + zx \iff x = y = z$. Thay vào $(1)$ được $x = y = z = \pm\dfrac{1}{\sqrt{3}}$.

> *Nhận xét.* Các bạn có lời giải đúng: Bùi Tuấn Dũng, Lê Đình Trí Tuệ (Hà Tĩnh); Lê Chí Cường (Quảng Trị); Trần Đoàn Minh Tuệ, Nguyễn Phúc Thịnh (TP. HCM); Nguyễn Ngọc Nhân (Bình Định); Nguyễn Hữu Tuấn Nam (Bắc Ninh); Phan Quí Lộc (Long An); Hoàng Bảo Minh Châu (Huế); Đoàn Phú Thành (Hưng Yên); Vương Chí Quốc (Trà Vinh); Hoàng Tùng (Hà Nội).

*VŨ ĐÌNH HÒA*

---

### Bài T7/496
*Giải phương trình: $\log_2 x = \log_{5 - x} 3$.*

**Lời giải.** ĐK: $0 < x < 5,\; x \ne 4$. Đặt $t = \log_2 x \ne 0$, ta có $3^{\frac{1}{t}} + 2^t - 5 = 0$. $(1)$
Nếu $t < 0$ thì $\text{VT}(1) < -3 < 0$, nên $t > 0$.
Xét $f(t) = 3^{\frac{1}{t}} + 2^t - 5$ trên $(0; +\infty)$, ta có $f''(t) > 0 \;\forall t > 0$. Theo hệ quả định lý Rolle, $f(t) = 0$ có tối đa $2$ nghiệm trên $(0; +\infty)$. Nhẩm được $t = 1$ và $t = \log_2 3$, suy ra phương trình có hai nghiệm $x = 2$ và $x = 3$.

> *Nhận xét.* Các bạn có lời giải đúng và ngắn gọn: Đoàn Phú Thành (Hưng Yên); Vũ Minh Đức (Nam Định); Hoàng Tùng (Hà Nội); Lê Thị Minh Thùy, Hồ Ngọc Hùng, Nguyễn Đức Phát, Nguyễn Nhật Minh, Đoàn Thị Kim Anh, Lê Thị Thúy Nga, Võ Thị Hải Yến, Lê Thị Thu Sương, Lê Như Minh, Nguyễn Đình Thông, Trần Thị Mỹ Linh (Huế); Nguyễn Ngọc Nhân, Võ Thị Ánh Thu (Bình Định); Nguyễn Danh Lân (Đà Nẵng); Lê Ngô Nhật Huy (Bến Tre); Nguyễn Ngọc Hữu Ân, Nguyễn Phúc Thịnh (TP. HCM); Trần Vĩnh Phú (Sóc Trăng); Phan Quý Lộc (Long An).

*TRẦN HỮU NAM*

---

### Bài T8/496
*Chứng minh tổng bình phương khoảng cách từ trung điểm một cạnh của tam giác đến trực tâm và tâm đường tròn ngoại tiếp tam giác đó không phụ thuộc vào việc chọn trung điểm của cạnh nào trong tam giác.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/496">
</figure>

**Lời giải.** *(Theo bạn Nguyễn Nhật Hào, 11T, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp).*
Xét $\triangle ABC$ nội tiếp $(O; R)$; $D, E, F$ lần lượt là trung điểm $BC, CA, AB$; $H$ là trực tâm, $O'$ là tâm đường tròn Euler của $\triangle ABC$. Ta có $O'$ là trung điểm $OH$ và bán kính $(O')$ bằng $\dfrac{R}{2}$. Áp dụng công thức đường trung tuyến cho $\triangle DOH, \triangle EOH, \triangle FOH$:
$$\frac{R^2}{4} = DO'^2 = \frac{DO^2 + DH^2}{2} - \frac{OH^2}{4}, \quad \text{tương tự cho } E, F.$$
Suy ra:
$$DO^2 + DH^2 = EO^2 + EH^2 = FO^2 + FH^2 = \frac{OH^2 + R^2}{2} = 5R^2 - \frac{1}{2}(a^2 + b^2 + c^2) \quad (\text{không đổi}).$$

> *Nhận xét.* Các bạn có lời giải đúng: Hoàng Tùng (Hà Nội); Nguyễn Ngọc Khánh (Bắc Ninh); Hà Minh Đức (Hải Dương); Bùi Văn Quyền (Hưng Yên); Nguyễn Quốc Hiệu (Nam Định); Nguyễn Trọng Tân, Đỗ Cao Bách Tùng (Thanh Hóa); Nguyễn Đăng Đức (Nghệ An); Bùi Minh Quân, Bùi Tuấn Dũng, Trịnh Hoàng Anh, Lê Đình Trí Tuệ (Hà Tĩnh); Đinh Đoàn Xuân Phương (Quảng Bình); Hoàng Bảo Minh Châu, Nguyễn Nhật Minh, Lê Thị Thái (Huế); Nguyễn Danh Lân (Đà Nẵng); Trần Thu Hương (Quảng Nam); Võ Ngọc Vân Anh, Nguyễn Trúc Như Bình, Nguyễn Thị Mỹ Ngọc (Đồng Tháp); Phan Quí Lộc (Long An); Nguyễn Phúc Thịnh, Trần Đoàn Minh Tuệ (TP. HCM).

*HỒ QUANG VINH*

---

### Bài T9/496
*Với $k$ là số nguyên dương cho trước, ta ký hiệu bình phương của tổng các chữ số của nó là $f_1(k)$. Đặt $f_{n+1}(k) = f_1(f_n(k))$ ($n = 1, 2, \dots$). Hãy tính $f_{2018}(2^{1990})$.*

**Lời giải.** *(Của bạn Nguyễn Ngọc Nhân, 10A2, THPT Phù Cát, Bình Định).*
Ký hiệu $S(k)$ là tổng các chữ số của $k$. Ta có $S(k) \equiv k \pmod 9$ và nếu $k < 10^m$ thì $S(k) \le 9m$.
Đặt $N_0 = 2^{1990}$, $N_n = f_n(N_0) = [S(N_{n-1})]^2$.
Ta có $2^6 \equiv 1 \pmod 9 \Rightarrow N_0 \equiv 2^4 \equiv 7 \pmod 9$.
Vì $N_0 < 2^{2100} < 10^{700}$ nên $S(N_0) \le 6300 < 10^4 \Rightarrow N_1 < 10^8 \Rightarrow S(N_1) < 72$.
Lại có $N_1 \equiv 7^2 \equiv 4 \pmod 9 \Rightarrow S(N_1) \le 67 \Rightarrow N_2 \le 67^2 = 4489 \Rightarrow S(N_2) \le 30$.
Vì $N_2 \equiv 4^2 \equiv 7 \pmod 9$ nên $S(N_2) \in \{7, 16, 25\}$.
Kiểm tra cả ba trường hợp đều dẫn tới $N_4 = 169, N_5 = 256, N_6 = 169, \dots$
Vậy $N_{2018} = 169$.

> *Nhận xét.* Ngoài bạn Nhân có $4$ bạn có lời giải đúng: Nguyễn Danh Lân (Đà Nẵng); Nguyễn Phúc Thịnh, Nguyễn Lê Hoàng Duy (TP. HCM); Đoàn Phú Thành (Hưng Yên).

*ĐẶNG HÙNG THẮNG*

---

### Bài T10/496
*Cho dãy số $(x_n)$ ($n \in \mathbb{N}^*$) được xác định bởi $x_1 = 0$, $x_{n+1} = \left(\dfrac{1}{4}\right)^{x_n}$, $\forall n \in \mathbb{N}^*$. Chứng minh $(x_n)$ có giới hạn hữu hạn và tìm $\lim\limits_{n \to +\infty} x_n$.*

**Lời giải.** Đặt $a = \dfrac{1}{4}$, $f(x) = a^x$, $g(x) = a^x - x$ trên $[0; 1]$. Phương trình $g(x) = 0$ có nghiệm duy nhất $c = \dfrac{1}{2} \in (0; 1)$.
Vì $f$ giảm nên bằng quy nạp ta có:
$$x_1 = 0 < x_3 = a < x_5 < \dots < c < \dots < x_6 < x_4 < x_2 = 1.$$
Do đó tồn tại $p = \lim x_{2n-1} \le c \le q = \lim x_{2n}$, với $q = f(p)$ và $p = f(q) \Rightarrow p + f(p) = q + f(q)$.
Xét $h(x) = x + a^x$ trên $(a, 1)$: $h'(x) = 1 + a^x \ln a > 1 + a^a \ln a = 1 - \dfrac{\ln 4}{\sqrt{2}} > 0$, nên $h$ đồng biến trên $(a, 1)$. Suy ra $p = q = c = \dfrac{1}{2}$. Vậy $\lim\limits_{n \to +\infty} x_n = \dfrac{1}{2}$.

> *Nhận xét.* Hai bạn có lời giải đúng: Dương Hải Đăng (Đồng Nai); Đoàn Phú Thành (Hưng Yên).

*NGUYỄN MINH ĐỨC*

---

### Bài T11/496
*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn: $f(x)f(y) - \dfrac{4}{9}xy = f(x + y)$, $\forall x, y \in \mathbb{R}$. $(1)$*

**Lời giải.** Cho $x = y = 0 \Rightarrow f^2(0) = f(0) \Rightarrow f(0) \in \{0; 1\}$.
- Nếu $f(0) = 0$: cho $y = 0 \Rightarrow f(x) \equiv 0$, thay lại vào $(1)$ vô lí.
- Nếu $f(0) = 1$: cho $x = \dfrac{3}{2}, y = -\dfrac{3}{2} \Rightarrow f\left(\dfrac{3}{2}\right)f\left(-\dfrac{3}{2}\right) = 0$.
  - Nếu $f\left(\dfrac{3}{2}\right) = 0$: cho $y = \dfrac{3}{2} \Rightarrow f\left(x + \dfrac{3}{2}\right) = -\dfrac{2}{3}x \Rightarrow f(x) = -\dfrac{2}{3}x + 1$.
  - Nếu $f\left(-\dfrac{3}{2}\right) = 0$: cho $y = -\dfrac{3}{2} \Rightarrow f\left(x - \dfrac{3}{2}\right) = \dfrac{2}{3}x \Rightarrow f(x) = \dfrac{2}{3}x + 1$.
Thử lại cả hai hàm số đều thỏa mãn. Vậy $f(x) = \pm\dfrac{2}{3}x + 1$.

> *Nhận xét.* Rất nhiều bạn gửi lời giải đúng: Nguyễn Ngọc Khánh (Bắc Ninh); Nguyễn Danh Lân (Đà Nẵng); Dương Hải Đăng (Đồng Nai); Ngô Bạch Phương, Huỳnh Tấn Phúc, Nguyễn Nhật Hào (Đồng Tháp); Ngô Bảo An (Hà Nội); Nguyễn Hữu An, Nguyễn Lê Hoàng Duy, Nguyễn Phúc Thịnh (TP. HCM); Nguyễn Đặng Khánh Toàn, Lê Thị Minh Thùy, Nguyễn Thị Bảo Ngọc, Hồ Ngọc Hùng, Nguyễn Đức Phát, Nguyễn Lê Hoàn Phương, Trương Tiến Dũng, Nguyễn Anh Tuấn (Huế); Đoàn Phú Thành, Bùi Văn Quyền (Hưng Yên); Phan Quí Lộc (Long An); Vũ Minh Đức, Nguyễn Quốc Hiệu (Nam Định); Hà Thanh Thuyết (Phú Yên); Phan Quang Đạt (Thái Nguyên); Đỗ Cao Bách Tùng (Thanh Hóa); Đặng Thành Đạt, Đỗ Ngọc Ánh (Trà Vinh); Tô Lê Hiền Uyên (Vĩnh Long).

*NGUYỄN VĂN MẬU*

---

### Bài T12/496
*Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. $AC$ giao $BD$ tại $E$, $AD$ giao $BC$ tại $F$. Gọi $(O_1)$ là đường tròn tiếp xúc với các tia $EA, EB$ và tiếp xúc với $(O)$; $(O_2)$ là đường tròn tiếp xúc với các tia $FA, FB$ và tiếp xúc ngoài với $(O)$ tại một điểm trên cung $AB$ không chứa $C, D$. Chứng minh rằng giao điểm của hai tiếp tuyến chung ngoài của $(O_1)$ và $(O_2)$ nằm trên $(O)$.*

**Lời giải.** Ta sử dụng các bổ đề sau:

- **Bổ đề 1.** *Cho $(O)$ và $A, B \in (O)$. Đường tròn $(O')$ tiếp xúc trong với $(O)$ tại $M$ và tiếp xúc với $AB$ tại $N$. $P$ là giao điểm thứ hai của $MN$ và $(O)$. Khi đó $PA = PB = \sqrt{PM \cdot PN}$.*

- **Bổ đề 2.** *Tứ giác $ABCD$ nội tiếp $(O)$. Đường tròn $(E)$ tiếp xúc với $AC, BD$ tại $M, N$ và tiếp xúc trong với $(O)$ tại $T$ thuộc cung $\widehat{CD}$ không chứa $A, B$. Khi đó $MN$ đi qua tâm nội tiếp $I_1, I_2$ của $\triangle ACD, \triangle BCD$ và $(TCM)$ đi qua $I_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-07-t12-h1.svg' | relative_url }}" alt="Hình h.1 Bài T12/496">
  <figcaption>(h.1)</figcaption>
</figure>

- **Bổ đề 3.** *Tứ giác $ABCD$ nội tiếp $(O)$. Đường tròn $(F)$ tiếp xúc với $AD, BC$ tại $P, Q$ và tiếp xúc trong với $(O)$ tại $T'$ thuộc cung $\widehat{CD}$ không chứa $A, B$. Khi đó $PQ$ đi qua $I_1, I_2$ và $(T'DQ)$ đi qua $I_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-07-t12-h2.svg' | relative_url }}" alt="Hình h.2 Bài T12/496">
  <figcaption>(h.2)</figcaption>
</figure>

- **Bổ đề 4.** *Trong điều kiện bổ đề 2 và 3, ta có $T \equiv T'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-07-t12-h3.svg' | relative_url }}" alt="Hình h.3 Bài T12/496">
  <figcaption>(h.3)</figcaption>
</figure>

- **Bổ đề 5 (Định lí Monge – d'Alembert).** *Tâm vị tự ngoài của ba cặp đường tròn $(O_2), (O_3)$; $(O_3), (O_1)$; $(O_1), (O_2)$ thẳng hàng.*

**Chứng minh bài toán chính:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-07-t12-h4.svg' | relative_url }}" alt="Hình h.4 Bài T12/496">
  <figcaption>(h.4)</figcaption>
</figure>

Gọi $(O_3)$ là đường tròn tiếp xúc với $EC, ED$ và tiếp xúc trong với cung $\widehat{CD}$ không chứa $A, B$; $T_1, T_2, T_3$ là tiếp điểm của $(O_1), (O_2), (O_3)$ với $(O)$. Theo bổ đề 4, tồn tại $(O_4), (O_6)$ tiếp xúc $AD, BC$ và tiếp xúc trong với $(O)$ tại $T_1, T_3$; tồn tại $(O_5)$ tiếp xúc $AC, BD$ và tiếp xúc ngoài với $(O)$ tại $T_2$.
Áp dụng bổ đề 5 cho các bộ ba đường tròn:
- $(O_6), (O_4), (O) \Rightarrow F, T_1, T_3$ thẳng hàng.
- $(O_3), (O_2), (O) \Rightarrow E, T_2, T_3$ thẳng hàng.
- $(O_2), (O_4), (O_1) \Rightarrow$ tâm vị tự ngoài của $(O_1), (O_2)$ thuộc $FT_1$.
- $(O_1), (O_5), (O_2) \Rightarrow$ tâm vị tự ngoài của $(O_1), (O_2)$ thuộc $ET_2$.
Vậy tâm vị tự ngoài của $(O_1), (O_2)$ chính là $T_3 \in (O)$.

> *Nhận xét.* $7$ bạn tham gia giải: Nguyễn Ngọc Khánh (Bắc Ninh); Chu Thị Thanh (Vĩnh Phúc); Đỗ Nguyễn An Huy (Quảng Trị); Phan Phước Minh, Đỗ Trung Thái (Huế); Nguyễn Phúc Thịnh (TP. HCM); Lê Xuân Hoàng (Hà Nội).

*NGUYỄN MINH HÀ*

---

### Bài L1/496
*Cho ba điểm $A, B, C$ thẳng hàng, theo thứ tự xa dần nguồn âm. Mức cường độ âm tại $A, B, C$ lần lượt là $40\text{ dB}$, $35{,}9\text{ dB}$ và $30\text{ dB}$. Xác định khoảng cách giữa $B$ và $C$.*

**Lời giải.** Ta có:
$$L_A - L_B = 10\lg\frac{I_A}{I_B} = 20\lg\frac{R_B}{R_A} = 20\lg\frac{R_A + 30}{R_A} \Rightarrow R_A \approx 49{,}73\text{ m},\; R_B \approx 79{,}73\text{ m}.$$
$$L_A - L_C = 20\lg\frac{R_C}{R_A} \Rightarrow R_C \approx 157{,}26\text{ m} \Rightarrow BC = R_C - R_B \approx 77{,}53\text{ m}.$$

> *Nhận xét.* Hoàng Bảo Minh Châu, Phan Nhật Tiến, Hà Phương Hoàng Mai (Huế).

*NGUYỄN XUÂN QUANG*

---

### Bài L2/496
*Đoạn mạch $AB$ gồm biến trở, cuộn cảm thuần và tụ điện mắc nối tiếp, $u = U\sqrt{2}\cos\omega t\text{ (V)}$. Khi $R = R_0$ công suất đạt cực đại $\mathscr{P}_m$. Khi $R = R_1$ hoặc $R = R_2$ công suất bằng nhau bằng $120\text{ W}$ với hệ số công suất $k_1 = 0{,}6$, $k_2 = 0{,}8$. Xác định $\mathscr{P}_m$.*

**Lời giải.** Ta có $R_0 = |Z_L - Z_C|$, $\mathscr{P}_m = \dfrac{U^2}{2R_0}$, và $R_1 + R_2 = \dfrac{U^2}{\mathscr{P}}$, $R_1 R_2 = R_0^2$.
Suy ra:
$$\frac{\mathscr{P}_m}{\mathscr{P}} = \frac{R_1 + R_2}{2R_0} = \frac{1}{2}\left(\frac{k_1}{\sqrt{1 - k_1^2}} + \frac{k_2}{\sqrt{1 - k_2^2}}\right) = \frac{25}{24} \Rightarrow \mathscr{P}_m = 125\text{ W}.$$

> *Nhận xét.* Lê Ngọc Minh Nhật, Trần Huy Quý, Lê Như Minh (Huế).

*ĐINH THỊ THÁI QUỲNH*
