---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/190 – Bài T10/190 và L1/190 – L2/190)"
slug: "05-giai-bai-ky-truoc-190"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 195
month: "9"
year: 1993
magazine_pages: "9–13, 15"
pages: "9–13, 15"
lang: vi
permalink: /thtt/195/05-giai-bai-ky-truoc-190/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước — THTT Số 195">
</figure>

### Bài T1/190

**Đề bài:** Tìm ba chữ số cuối cùng của số

$$A = 1993^{1994^{1995^{\dots^{2000}}}}.$$

**Lời giải:** Đặt $B = 1996^{1997^{\dots^{2000}}}$, ta có $C = 1995^B = 10m + 5$ ($m \in \mathbb{Z}^+$). Đặt tiếp $D = 1994^C = 1994^{10m} \cdot 1994^5$, ta có $1994^5 \equiv 24 \pmod{100}$; $1994^{10} = (1994^5)^2 \equiv 24^2 \equiv 76 \pmod{100}$ và $1994^{10m} \equiv 76^m \equiv 76 \pmod{100}$.

Suy ra $D = 1994^C \equiv 76 \cdot 24 \equiv 24 \pmod{100}$ hay $D = 20n + 4$ ($n \in \mathbb{Z}^+$). Do đó

$$A = 1993^D = 1993^{20n} \cdot 1993^4 \qquad (1).$$

Ta lại có $1993^4 \equiv 401 \pmod{1000}$, $1993^{20} \equiv 1 \pmod{1000}$ và $1993^{20n} \equiv 1 \pmod{1000}$. Thay vào $(1)$, ta có $A \equiv 1 \cdot 401 \equiv 401 \pmod{1000}$.

Vậy ba chữ số cuối của số $A$ là $401$.

*Nhận xét (Đặng Viễn):* Nhiều bạn gửi lời giải về tòa soạn và hầu hết đều giải đúng; các bạn có lời giải tốt đến từ các trường PTTH Lam Sơn (Thanh Hóa), Phan Bội Châu (Nghệ An), chuyên Cấp I–II Quảng Trị, Nguyễn Du (Hà Tây).

---

### Bài T2/190

**Đề bài:** Cho $a, b, c$ là các số không âm. Chứng minh rằng:

$$a^3 + b^3 + c^3 - 3abc \ge a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \qquad (1)$$

$$4(a^3 + b^3 + c^3) \ge 9abc + (a + b - c)^3 + (a + c - b)^3 + (b + c - a)^3 \qquad (2).$$

**Lời giải** *(của Phạm Mạnh Quang, 9T3 Lam Sơn, Thanh Hóa và Nguyễn Thái Hà, 9M Mari Quyri, Hà Nội)*:

Phá ngoặc và chuyển vế của $(1)$ ta thấy:

$$(1) \iff a^3 + b^3 + c^3 + 3abc - a^2 b - a b^2 - a^2 c - a c^2 - b^2 c - b c^2 \ge 0 \qquad (3).$$

Đặt $x = b + c - a$, $y = a - b + c$, $z = a + b - c$, áp dụng hằng đẳng thức $(x + y + z)^3 = x^3 + y^3 + z^3 + 3(x + y)(y + z)(z + x)$ ta có:

$$(a + b + c)^3 = (b + c - a)^3 + (a - b + c)^3 + (a + b - c)^3 + 24abc.$$

Vậy $(2) \iff 4(a^3 + b^3 + c^3) \ge 9abc + (a + b + c)^3 - 24abc$. Sau khi phá ngoặc và chuyển vế ta cũng có $(2) \iff (3)$.

Từ đó ta thấy $(1)$ và $(2)$ là tương đương. Ta chỉ cần chứng minh một trong hai bất đẳng thức này.

Ta sẽ chứng minh $(1) \iff abc \ge (a + b - c)(b + c - a)(a + c - b)\; (4)$.

Thật vậy, ta có:

$$\begin{aligned}
(1) &\iff abc \ge a(b - c)^2 + b(c - a)^2 + c(a - b)^2 - a^3 - b^3 - c^3 + 4abc \\
&\iff abc \ge (c^2 a + c^2 b - c^3) - (a^3 + a^2 b - a^2 c) - (b^2 a + b^3 - b^2 c) + (2a^2 b + 2a b^2 - 2abc) \\
&\iff abc \ge (a + b - c)\bigl[(ab + ac - a^2) + (bc + c^2 - ac) - (b^2 + bc - ab)\bigr] \\
&\iff abc \ge (a + b - c)(b + c - a)(a + c - b) \qquad (4).
\end{aligned}$$

Ta chứng minh bất đẳng thức $(4)$ là đúng. Vì tổng của hai trong ba số bất kì $x, y, z$ đều là các số không âm nên chỉ có thể xảy ra hai trường hợp:

- **a)** Cả ba số $x, y, z$ đều không âm. Khi đó ta có:
  $$\begin{aligned}
  a^2 &\ge a^2 - (b - c)^2 = (a - b + c)(a + b - c) \\
  b^2 &\ge b^2 - (a - c)^2 = (b - a + c)(b + a - c) \\
  c^2 &\ge c^2 - (a - b)^2 = (c - a + b)(c + a - b).
  \end{aligned}$$
  Nhân vế với vế ba bất đẳng thức này rồi khai căn ta có đpcm.
- **b)** Chỉ có một trong ba số $x, y, z$ là âm. Trong trường hợp này bất đẳng thức $(4)$ hiển nhiên đúng (vì vế phải của $(4)$ là một số âm, còn vế trái không âm).

Dấu bằng xảy ra khi $a = b = c$ hoặc một trong ba số bằng không, hai số còn lại bằng nhau. Vậy $(1)$ và $(2)$ được chứng minh.

*Nhận xét (Tố Nguyên):* Rất nhiều bạn giải được bài này; các lời giải tốt tiêu biểu đến từ Ninh Bình, Hải Phòng, Bắc Thái và Thanh Hóa.

---

### Bài T3/190

**Đề bài:** Trong mặt phẳng của tam giác $ABC$ lấy $BC, CA$ và $AB$ làm cạnh dựng ra phía ngoài tam giác ba hình vuông. Gọi $A', B'$ và $C'$ theo thứ tự là tâm của ba hình vuông đó. Chứng minh rằng:

- **a)** Từ ba đoạn thẳng $AA', BB'$ và $CC'$ ta dựng được một tam giác nào đó.
- **b)** Hai tam giác $ABC$ và $A'B'C'$ có trọng tâm trùng nhau.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-07-t3-190-a.svg' | relative_url }}" alt="Minh họa Bài T3/190 câu a">
  <figcaption>Hình vẽ câu a — Bài T3/190</figcaption>
</figure>

**a)** Dựng $D, E$ là các đỉnh kề $C$ của hai hình vuông trên cạnh $BC, CA$. Ta có $DC = CB$, $\widehat{ACD} = \widehat{ECB} = \widehat{ACB} + 90^\circ$, $CA = CE$ nên $\triangle ACD = \triangle ECB$. Rút ra:

$$AD = BE \qquad (1).$$

Gọi $O$ là trung điểm $AB$. Dễ thấy $OB' \parallel \dfrac{1}{2} BE\; (2)$ và $OA' \parallel \dfrac{1}{2} AD\; (3)$. Từ $(1), (2)$ và $(3)$ suy ra $OB' = OA'\; (4)$.

Mặt khác từ $\triangle ACD = \triangle ECB$ suy ra $\widehat{ACB} + \widehat{CBE} + \widehat{CAD} = 90^\circ \Rightarrow \widehat{ABI} + \widehat{BAI} = 90^\circ$ (với $I = AD \cap BE$), hay $AD \perp BE$. Do đó $\widehat{B'OA'} = 90^\circ$.

Từ đó ta có $\widehat{C'OB'} = \widehat{AOA'} = \widehat{AOB'} + 90^\circ\; (5)$. Mặt khác $OA = OC'\; (6)$.

Từ $(4), (5), (6)$ cho ta $\triangle C'OB' = \triangle AOA'$. Do vậy $AA' = B'C'$. Tương tự $BB' = A'C'$, $CC' = A'B'$. Vậy từ $3$ đoạn $AA', BB', CC'$ ta dựng được một tam giác bằng $\triangle A'B'C'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-08-t3-190-b.svg' | relative_url }}" alt="Minh họa Bài T3/190 câu b">
  <figcaption>Hình vẽ câu b — Bài T3/190</figcaption>
</figure>

**b)** Gọi $F, K$ lần lượt là trung điểm của $B'C'$ và $AA'$. Nối $A'$ với $F$ và $C$ với $O$ cắt nhau tại $G$. Từ $\triangle C'OB' = \triangle AOA'$ suy ra $2$ trung tuyến tương ứng $OF, OK$ bằng nhau.

Mặt khác $OK \parallel \dfrac{1}{2} BA'$ (tính chất đường trung bình). Từ $\widehat{B'OA'} = 90^\circ$ và $\widehat{FOB'} = \widehat{KOA'}$ (do $\triangle FOB' = \triangle KOA'$) suy ra $\widehat{FOK} = 90^\circ$.

Lại có $BA' = A'C$ và $BA' \perp A'C$ nên $OF \parallel \dfrac{1}{2} A'C$. Từ đó:

$$\frac{GO}{GC} = \frac{GF}{GA'} = \frac{1}{2}.$$

Điều này chứng tỏ $G$ vừa là trọng tâm $\triangle ABC$ vừa là trọng tâm $\triangle A'B'C'$.

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn học sinh lớp 7–10 từ Bắc Thái, Vĩnh Phú, Hà Nội, Hải Phòng, Thanh Hóa, Hà Tĩnh, Nghệ An, Quảng Bình, Quảng Trị, Quảng Ngãi, Bình Định, Khánh Hòa, Vĩnh Long đã gửi lời giải tốt.

---

### Bài T4/190

**Đề bài:** Chứng minh rằng số nguyên dương $n$ là lũy thừa của một số nguyên tố lẻ khi và chỉ khi $n - 1$ là số nhỏ nhất trong các số nguyên dương $k$ thỏa mãn: $k(k + 1)$ chia hết cho $2n$.

**Lời giải** *(của các bạn Nguyễn Văn Nam, Lê Anh Vũ, Nguyễn Thái Hà, Mai Quang Trí, Phạm Lê Sơn và nhiều bạn ở Lam Sơn, Thanh Hóa)*:

Giả sử $n = p^m$ với $p$ là số nguyên tố lẻ. Dễ thấy với $k = n - 1$ thì

$$\frac{k(k + 1)}{2n} = \frac{n - 1}{2} \in \mathbb{Z}\quad (\text{vì } n \text{ lẻ}).$$

Nếu $k$ là số nguyên dương bất kì sao cho $k(k + 1) \mathrel{\vdots} 2n$ thì hoặc $k \mathrel{\vdots} p^m$ hoặc $k + 1 \mathrel{\vdots} p^m$. Trong cả hai trường hợp ta đều có $k \ge p^m - 1 = n - 1$.

Ngược lại, giả sử $k = n - 1$ là số nhỏ nhất để $k(k + 1)$ chia hết cho $2n$. Dễ thấy $n$ là số lẻ. Gọi $p$ là một ước nguyên tố lẻ của $n$. Ta có $n = p^m q$ ở đó $(p, q) = 1$. Xét $p^m$ số $q, 2q, \dots, p^m q$. Trong các số này không có hai số đồng dư với nhau theo $\bmod p^m$ vì $(p, q) = 1$. Vậy tồn tại $1 \le l \le p^m$ để $lq \equiv -1 \pmod{p^m}$.

Khi đó $lq(lq + 1)$ chia hết cho $p^m q = n$. Mặt khác $lq(lq + 1) \mathrel{\vdots} 2$ do đó $lq(lq + 1) \mathrel{\vdots} 2p^m q = 2n$. Suy ra $lq \ge n - 1$. Mặt khác $lq \ne n - 1$? Không, $lq < n$ vì $n \equiv 0 \pmod{p^m}$ còn $lq \equiv -1 \pmod{p^m}$, do vậy $lq \le n - 1$. Suy ra $lq = n - 1$.

Vì $q \mid n$ và $q \mid (n - 1)$ nên $q = 1$. Vậy $n = p^m$.

*Nhận xét (Đặng Hùng Thắng):* Bài này được nhiều bạn lớp 9 tham gia giải và giải đúng. Bạn Trịnh Đăng Giang (10T Lam Sơn, Thanh Hóa) có nhận xét đúng là trong đề bài cần bổ sung giả thiết $k$ nguyên dương cho hoàn toàn chính xác.

---

### Bài T5/190

**Đề bài:** Cho $f(x)$ là một đa thức với hệ số hữu tỉ, $\alpha$ là một số thực sao cho $\alpha^3 - \alpha = (f(\alpha))^3 - f(\alpha) = 33^{1992}\; (*)$. Chứng minh rằng $(f^{(n)}(\alpha))^3 - f^{(n)}(\alpha) = 33^{1992}$, trong đó $f^{(n)}(x) = f(f(\dots f(x)))$, $n$ là số nguyên dương.

**Lời giải:**

**Cách 1:** Từ $(*)$ có $\alpha^3 - \alpha > 0 \iff \alpha > 1$ hoặc $-1 < \alpha < 0$. Tuy nhiên, với $-1 < \alpha < 0$ ta có $\alpha^3 - \alpha = |\alpha|^3 + |\alpha| < 2$ (thực ra $|\alpha^3 - \alpha| < 2$), mâu thuẫn với $(*)$. Như vậy $\alpha > 1\; (1)$. Một cách tương tự ta cũng có $f(\alpha) > 1\; (2)$. Do đó:

$$\alpha^3 - \alpha = (f(\alpha))^3 - f(\alpha) \iff (f(\alpha) - \alpha)\bigl((f(\alpha))^2 + \alpha f(\alpha) + \alpha^2 - 1\bigr) = 0 \iff f(\alpha) = \alpha$$

(vì $(f(\alpha))^2 + \alpha f(\alpha) + \alpha^2 - 1 > 0$ do $(1)$ và $(2)$). Suy ra $f^{(n)}(\alpha) = \alpha\; \forall n \in \mathbb{N}^*$. Từ đây ta được đpcm.

**Cách 2:** Xét phương trình $x^3 - x = 33^{1992}\; (3)$. Từ $(*)$ dễ thấy $\alpha$ và $f(\alpha)$ là các nghiệm thực của $(3)$. Xét hàm số $g(x) = x^3 - x$. Có $g'(x) = 3x^2 - 1$. Từ đó ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-09-t5-190-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số g(x) = x^3 - x">
  <figcaption>Bảng biến thiên của hàm số $g(x) = x^3 - x$</figcaption>
</figure>

Suy ra $(3)$ có đúng một nghiệm thực (vì $33^{1992} > \dfrac{2}{3\sqrt{3}}$). Do đó $f(\alpha) = \alpha$. Suy ra $f^{(n)}(\alpha) = \alpha\; \forall n \in \mathbb{N}^*$, và từ đây ta có đpcm.

*Nhận xét (Nguyễn Khắc Minh):* Một số bạn nhận xét đúng rằng kết quả vẫn giữ nguyên khi $f(x)$ là đa thức hệ số thực; hơn thế, bạn Phùng Sơn Lâm (11T Phan Bội Châu, Nghệ An) còn chỉ ra số $33^{1992}$ có thể thay bởi mọi số thực $a$ thỏa mãn $|a| > \dfrac{2}{3\sqrt{3}}$. Rất nhiều học sinh trên cả nước có lời giải xuất sắc.

---

### Bài T6/190

**Đề bài:** Giải hệ phương trình:

$$\begin{cases}
x + y + z = 0 & (1) \\
x^2 + y^2 + z^2 = 10 & (2) \\
x^7 + y^7 + z^7 = 350 & (3).
\end{cases}$$

**Lời giải** *(của nhiều bạn)*:

Bình phương hai vế của $(1)$, rồi trừ vế theo vế cho $(2)$ ta được $xy + yz + zx = -5$.

Mặt khác, từ $(1)$ có $z = -(x + y)\; (4)$. Thay $(4)$ vào $(3)$ ta được:

$$\begin{aligned}
x^7 + y^7 - (x + y)^7 &= 350 \\
\iff -(7x^6 y + 21x^5 y^2 + 35x^4 y^3 + 35x^3 y^4 + 21x^2 y^5 + 7x y^6) &= 350 \\
\iff -xy(x + y)(x^4 + 2x^3 y + 3x^2 y^2 + 2xy^3 + y^4) &= 50 \\
\iff -xy(x + y)(x^2 + xy + y^2)^2 &= 50 \qquad (5).
\end{aligned}$$

Thay $(4)$ vào $(2)$ ta có $x^2 + y^2 + (x + y)^2 = 10 \iff x^2 + xy + y^2 = 5\; (6)$.

Thay $(4)$ và $(6)$ vào $(5)$ ta có $xyz \cdot 25 = 50 \iff xyz = 2$.

Như vậy hệ phương trình đã cho tương đương với hệ:

$$\begin{cases}
x + y + z = 0 \\
xy + yz + zx = -5 \\
xyz = 2.
\end{cases}$$

Do đó $x, y, z$ là ba nghiệm của phương trình (ẩn $t$): $t^3 - 5t - 2 = 0\; (7)$.

Mà $(7) \iff (t + 2)(t^2 - 2t - 1) = 0 \iff \left[\begin{aligned} t &= -2 \\ t &= 1 - \sqrt{2} \\ t &= 1 + \sqrt{2}. \end{aligned}\right.$

Vậy hệ đã cho có tất cả $6$ nghiệm là tất cả các hoán vị của $\bigl(-2;\, 1 - \sqrt{2};\, 1 + \sqrt{2}\bigr)$.

*Nhận xét (Nguyễn Khắc Minh):* Tòa soạn nhận được lời giải của $112$ bạn học sinh (trong đó có $23$ bạn bậc PTCS) từ nhiều trường trên cả nước; hầu hết giải đúng nhưng không ít lời giải còn quá rườm rà.

---

### Bài T7/190

**Đề bài:** Cho $\alpha_1, \alpha_2, \dots, \alpha_n \in \left[-\dfrac{\pi}{2};\, \dfrac{\pi}{2}\right]$. Chứng minh rằng:

$$\frac{\cos \alpha_1}{\cos \alpha_2 + \cos \alpha_3 + \dots + \cos \alpha_n + 1} + \frac{\cos \alpha_2}{\cos \alpha_1 + \cos \alpha_3 + \dots + \cos \alpha_n + 1} + \dots + \frac{\cos \alpha_n}{\cos \alpha_1 + \cos \alpha_2 + \dots + \cos \alpha_{n-1} + 1} + 2^n \sin^2 \frac{\alpha_1}{2} \sin^2 \frac{\alpha_2}{2} \cdots \sin^2 \frac{\alpha_n}{2} \le 1.$$

*(Chú thích biên tập: Bản in gốc trên trang 11 có lỗi sắp chữ ở phân số đầu và phân số thứ hai; biểu thức trên đã được chuẩn hóa theo đúng tổng đối xứng tuần hoàn của bài toán.)*

**Lời giải** *(của bạn Phùng Sơn Lâm, 11T Phan Bội Châu, Nghệ An)*:

Ta viết:

$$2^n \sin^2 \frac{\alpha_1}{2} \sin^2 \frac{\alpha_2}{2} \cdots \sin^2 \frac{\alpha_n}{2} = (1 - \cos \alpha_1)(1 - \cos \alpha_2)\cdots(1 - \cos \alpha_n).$$

Đặt $\cos \alpha_i = a_i \in [0, 1]$ với $i = 1, 2, \dots, n$. Bất đẳng thức cần chứng minh trở thành bất đẳng thức ở bài T5/184.

*Nhận xét (Lê Thống Nhất):*
1. Nhiều bạn cũng có nhận xét quy về bài T5/184 như bạn Phùng Sơn Lâm; các bạn khác giải trực tiếp bằng quy nạp theo $n$, bất đẳng thức Cô-si hoặc dùng đạo hàm.
2. Tuy nhiên nhiều bạn chỉ ra sai trường hợp đẳng thức. Kết quả đúng là bất đẳng thức trở thành đẳng thức trong $2$ trường hợp:
   - Có $n - 1$ số nhận giá trị $-\dfrac{\pi}{2}$ hoặc $\dfrac{\pi}{2}$ và số còn lại tùy ý thuộc $\left[-\dfrac{\pi}{2};\, \dfrac{\pi}{2}\right]$;
   - Các số nhận giá trị trong tập hợp $\left\{-\dfrac{\pi}{2};\, 0;\, \dfrac{\pi}{2}\right\}$.

---

### Bài T8/190

**Đề bài:** Tìm tất cả các hàm số $\varphi(x)$ xác định và tăng trên $\mathbb{R}_+$ thỏa mãn $\varphi(x + 1) = \varphi(x) + 2^{-x}$ với mọi $x \in \mathbb{R}_+$.

**Lời giải** *(dựa trên cách giải của bạn Mai Tuấn Anh, 11A chuyên Thái Bình và Nguyễn Thanh Hải, 11CT Quảng Bình)*:

Dễ kiểm tra rằng hàm $g(x) = -2^{1-x}$ thỏa mãn điều kiện $g(x + 1) = g(x) + 2^{-x}$. Từ đó nếu đặt $f(x) = \varphi(x) - g(x)$ ta thu được

$$f(x) = f(x + 1)\quad \forall x \in \mathbb{R}_+ \qquad (1).$$

Theo giả thiết $\varphi(x)$ tăng trên $\mathbb{R}_+$ nên tồn tại $\lim\limits_{x \to \infty} \varphi(x) = a$ ($a$ có thể bằng $+\infty$). Do đó

$$\lim_{x \to \infty} f(x) = \lim_{x \to \infty} \varphi(x) - \lim_{x \to \infty} g(x) = a \quad \left(\text{do } \lim_{x \to \infty} g(x) = 0\right).$$

Cố định $\alpha \in \mathbb{R}_+$. Từ điều kiện $f(x) = f(x + 1)\; \forall x \in \mathbb{R}_+$ suy ra $f(\alpha) = f(\alpha + n)$ với mọi $n \in \mathbb{N}^*$. Do đó $f(\alpha) = \lim\limits_{n \to \infty} f(\alpha + n) = \lim\limits_{x \to \infty} f(x) = a$. Vì $\alpha$ là tùy ý nên $f(x) = a$ với mọi $x$ (suy ra $a$ hữu hạn).

Vậy $\varphi(x) = g(x) + f(x) = -2^{1-x} + a$, ở đó $a$ là một hằng số. Thử lại ta thấy $\varphi$ nghiệm đúng phương trình hàm và đồng biến trên $\mathbb{R}_+$.

*Nhận xét (Đặng Hùng Thắng):* Bài này ít bạn tham gia giải; một số bạn giải sai hoặc lí luận chưa chặt. Các bạn Trần Minh Nghĩa (Thanh Hóa), Tô Huy Quỳnh (Thái Bình), Dương Phan Quang (Nghệ An) có lời giải tương đối tốt.

---

### Bài T9/190

**Đề bài:** Giả sử $AA_1, BB_1, CC_1$ là các đường phân giác trong của tam giác $ABC$. Chứng minh rằng tam giác $ABC$ đều khi và chỉ khi $\overrightarrow{AA_1} + \overrightarrow{BB_1} + \overrightarrow{CC_1} = \vec{0}$. Kết luận còn đúng không nếu $AA_1, BB_1, CC_1$ là các đường cao của tam giác?

**Lời giải** *(Lê Tuấn Anh, lớp 10A ĐHTH Hà Nội)*:

Ta chứng minh bài toán tổng quát: *«Cho tam giác $ABC$ và $M$ trong mặt phẳng tam giác sao cho $AM$ cắt $BC$ tại $A_1$, $BM$ cắt $AC$ tại $B_1$, $MC$ cắt $AB$ tại $C_1$ thì $\overrightarrow{AA_1} + \overrightarrow{BB_1} + \overrightarrow{CC_1} = \vec{0}$ là điều kiện cần và đủ để $M$ là trọng tâm $G$ của tam giác $ABC$»*.

Thật vậy:

$$\begin{aligned}
\overrightarrow{AA_1} + \overrightarrow{BB_1} + \overrightarrow{CC_1} = \vec{0}
&\iff \overrightarrow{AM} + \overrightarrow{MA_1} + \overrightarrow{BM} + \overrightarrow{MB_1} + \overrightarrow{CM} + \overrightarrow{MC_1} = \vec{0} \\
&\iff \overrightarrow{AC_1} + \overrightarrow{BA_1} + \overrightarrow{CB_1} = \vec{0} \qquad (*).
\end{aligned}$$

*(Ta tách $\overrightarrow{AA_1} = \overrightarrow{AB} + \overrightarrow{BA_1}$, tương tự rồi cộng lại và dùng $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec{0}$ để thu trực tiếp $(*)$.)*

Ta có $\overrightarrow{AC_1} = \dfrac{\overline{AC_1}}{\overline{AB}}\,\overrightarrow{AB}$, $\overrightarrow{BA_1} = \dfrac{\overline{BA_1}}{\overline{BC}}\,\overrightarrow{BC}$, $\overrightarrow{CB_1} = \dfrac{\overline{CB_1}}{\overline{CA}}\,\overrightarrow{CA}$. Do đó:

$$(*) \iff \frac{\overline{AC_1}}{\overline{AB}}\,\overrightarrow{AB} + \frac{\overline{BA_1}}{\overline{BC}}\,\overrightarrow{BC} + \frac{\overline{CB_1}}{\overline{CA}}\,\overrightarrow{CA} = \vec{0} \qquad (**).$$

Mà $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec{0}$ nên:

$$(**) \iff \frac{\overline{AC_1}}{\overline{AB}} = \frac{\overline{BA_1}}{\overline{BC}} = \frac{\overline{CB_1}}{\overline{CA}} \iff \frac{\overline{AC_1}}{\overline{BC_1}} = \frac{\overline{BA_1}}{\overline{CA_1}} = \frac{\overline{CB_1}}{\overline{AB_1}} \qquad (***).$$

Do $AA_1, BB_1, CC_1$ đồng quy tại $M$ nên theo định lí Xê-va (Ceva) ta có:

$$\frac{\overline{AC_1}}{\overline{BC_1}} \times \frac{\overline{BA_1}}{\overline{CA_1}} \times \frac{\overline{CB_1}}{\overline{AB_1}} = -1.$$

Kết hợp với $(***)$ suy ra:

$$\frac{\overline{AC_1}}{\overline{BC_1}} = \frac{\overline{BA_1}}{\overline{CA_1}} = \frac{\overline{CB_1}}{\overline{AB_1}} = -1$$

$\iff A_1, B_1, C_1$ lần lượt là trung điểm các cạnh $BC, CA, AB \iff M$ là trọng tâm tam giác $ABC$.

**Áp dụng:**
- Nếu $AA_1, BB_1, CC_1$ là các đường phân giác trong (hoặc các đường cao) của tam giác mà $\overrightarrow{AA_1} + \overrightarrow{BB_1} + \overrightarrow{CC_1} = \vec{0}$ thì $AA_1, BB_1, CC_1$ lại là các đường trung tuyến nên tam giác $ABC$ đều.
- Ngược lại, nếu tam giác $ABC$ đều thì tâm đường tròn nội tiếp (hoặc trực tâm) trùng với trọng tâm tam giác nên $\overrightarrow{AA_1} + \overrightarrow{BB_1} + \overrightarrow{CC_1} = \vec{0}$. Bài toán giải quyết xong.

*Nhận xét (Lê Thống Nhất):* Nhiều bạn nhận xét tương tự bạn Lê Tuấn Anh hoặc chứng minh trực tiếp bằng tính chất đường phân giác, diện tích và hệ thức lượng giác. Một số bạn kết luận sai hoặc không chứng minh trường hợp đường cao.

---

### Bài T10/190

**Đề bài:** Cho tứ diện $ABCD$. Chứng minh rằng:

$$(AC + BD)^2 + (AD + BC)^2 > (AB + CD)^2.$$

**Lời giải** *(dựa theo lời giải của bạn Nguyễn Thái Hà, 9M PTNK Mari Quyri, Hà Nội)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-10-t10-190.svg' | relative_url }}" alt="Minh họa Bài T10/190">
  <figcaption>Tứ diện $ABCD$ và hình bình hành $MNPQ$</figcaption>
</figure>

Gọi $O, M, N, P, Q$ theo thứ tự là trung điểm của các cạnh $CD, AC, CB, BD, DA$. Ta có $MNPQ$ là hình bình hành và điểm $O$ không nằm trên mặt phẳng $(MNPQ)$. Từ đó ta có:

$$(MO + OP)^2 + (NO + OQ)^2 > MP^2 + NQ^2 = 2(PQ^2 + QM^2) \ge (PQ + QM)^2.$$

Vậy:

$$(MO + OP)^2 + (NO + OQ)^2 > (PQ + QM)^2$$

hay

$$\left(\frac{1}{2} AD + \frac{1}{2} BC\right)^2 + \left(\frac{1}{2} BD + \frac{1}{2} AC\right)^2 > \left(\frac{1}{2} AB + \frac{1}{2} CD\right)^2$$

hay $(AD + BC)^2 + (BD + AC)^2 > (AB + CD)^2$ (đpcm).

*Nhận xét (Đặng Viễn):* Các bạn đều giải đúng; các lời giải tốt tiêu biểu là của Nguyễn Thái Hà (Hà Nội), Mai Quang Trí (Bình Định), Nguyễn Hoàng Hải (Tiền Giang), Trần Thị Hạnh (Hải Hưng).

---

### Bài L1/190

**Đề bài:** Cho biết vị trí của vật $S$, ảnh $S'$ và tiêu điểm $F$ trên quang trục chính $MN$ của một gương cầu như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-11-l1-190-a.svg' | relative_url }}" alt="Quang trục chính MN với các điểm S, S', F">
  <figcaption>Vị trí $S, S', F$ trên quang trục chính $MN$</figcaption>
</figure>

1. Hãy chứng minh công thức $SF \times S'F = f^2$, trong đó $f$ là tiêu cự gương cầu.
2. Dùng phép dựng hình để xác định đỉnh, quang tâm và nêu tính chất của gương, của vật và của ảnh.
3. Xét trường hợp $F$ ở trong khoảng $SS'$.

**Lời giải:**

**1.** Có nhiều cách chứng minh công thức $SF \times S'F = f^2$, bằng cách vẽ ảnh của một vật rồi xét các tam giác đồng dạng, giống như khi tìm công thức gương cầu. Để có thể áp dụng được công thức trong mọi trường hợp, trước hết chứng minh công thức $\overline{SF} \cdot \overline{S'F} = f^2$, trong đó $\overline{SF}$ và $\overline{S'F}$ là các độ dài đại số trên trục $MN$.

Để chứng minh công thức $\overline{SF} \cdot \overline{S'F} = f^2$, trước hết chứng minh $S, S', O, C$ là hàng điểm điều hòa ($O$ là đỉnh gương, còn $C$ là tâm gương), từ đó suy ra $\dfrac{\overline{SO}}{\overline{SC}} = -\dfrac{\overline{S'O}}{\overline{S'C}}$; biết $\overline{SO} = \overline{FO} - \overline{FS}$, $\overline{SC} = \overline{FC} - \overline{FS}$, $\overline{S'O} = \overline{FO} - \overline{FS'}$, $\overline{S'C} = \overline{FC} - \overline{FS'}$, thay vào hệ thức trên suy ra công thức cần chứng minh. Cũng có thể dựa vào công thức gương cầu $\dfrac{1}{\overline{OF}} = \dfrac{1}{\overline{OS}} + \dfrac{1}{\overline{OS'}}$ và biết $\overline{SF} = \overline{OF} - \overline{OS}$, $\overline{S'F} = \overline{OF} - \overline{OS'}$ suy ra công thức cần chứng minh (lưu ý rằng $\overline{SF} \cdot \overline{S'F} = \overline{FS} \cdot \overline{FS'}$).

**2.** Để dựng đỉnh gương $O$, ta phải dựng một đoạn thẳng ($OF = |f|$) có độ dài bằng trung bình nhân của $FS$ và $FS'$. Lấy điểm $S_1$ là điểm đối xứng của $S'$ qua $F$. Dựng nửa đường tròn đường kính $SS_1$ và qua $F$ kẻ đường thẳng vuông góc với $MN$ cắt nửa đường tròn tại $I$, khi đó $IF$ chính là đoạn trung bình nhân cần dựng.

Dựng đường tròn $(F, FI)$ cắt $MN$ ở hai điểm $O_1$ và $O_2$. Bài toán có $2$ nghiệm hình: $O \equiv O_1 \Rightarrow C \equiv O_2$ và $O \equiv O_2 \Rightarrow C \equiv O_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-12-l1-190-b.svg' | relative_url }}" alt="Phép dựng hình xác định đỉnh gương O1, O2">
  <figcaption>Cách dựng đoạn trung bình nhân $FI$ và hai nghiệm hình $O_1, O_2$</figcaption>
</figure>

- **a)** Nếu coi điểm $S$ là vật thật, ta có $2$ trường hợp:
  - Nếu $O \equiv O_1$: ta có gương cầu lồi và $S'$ là ảnh ảo.
  - Nếu $O \equiv O_2$: ta có gương cầu lõm và $S'$ là ảnh thật.
- **b)** Nếu $S$ là vật ảo, ta có $2$ trường hợp:
  - Nếu $O \equiv O_1$: ta có gương cầu lõm và $S'$ là ảnh thật.
  - Nếu $O \equiv O_2$: ta có gương cầu lồi và $S'$ là ảnh ảo.

**3.** Xét trường hợp $F$ ở trong khoảng $SS'$: dựa vào công thức đã chứng minh $\overline{SF} \cdot \overline{S'F} = f^2 > 0$, ta thấy bài toán không có nghiệm (vì khi đó $\overline{SF} \cdot \overline{S'F} < 0$). Cũng có thể lập luận cụ thể dựa vào tính chất gương cầu.

*Nhận xét (O.K.):* Có $13$ em gửi bài, trong đó $6$ em giải đúng, tiêu biểu từ TP. Hồ Chí Minh, Hải Hưng và Thái Bình.

---

### Bài L2/190

**Đề bài:** Một giọt nước mưa nhỏ rời khỏi đám mây trong thời tiết không có gió ở độ cao lớn. Tại thời điểm gia tốc của giọt mưa bằng $7{,}5\text{ m/s}^2$ thì vận tốc của nó bằng $20\text{ m/s}$. Đến gần mặt đất, nó rơi với vận tốc không đổi và rơi vào tấm kính bên của một ôtô tạo thành một vết nghiêng $30^\circ$ so với phương thẳng đứng. Người lái xe có bị phạt vì chạy nhanh quá hay không nếu tốc độ cho phép là $60\text{ km/h}$? Cho biết lực cản không khí tỉ lệ với bình phương của vận tốc và $g = 10\text{ m/s}^2$.

**Lời giải:**

Áp dụng định luật II Niu-tơn ta có:

$$a = \frac{P - F_c}{m} = \frac{mg - k v^2}{m} = g - \frac{k}{m} v^2 \qquad (1).$$

Tại thời điểm $t = t_1$ thì $a = 7{,}5\text{ m/s}^2$ và $v = 20\text{ m/s}$. Thay vào $(1)$ ta được:

$$7{,}5 = g - k \cdot \frac{400}{m} \implies k = \frac{m(g - 7{,}5)}{400}.$$

Tại thời điểm $t = t_2$ (rơi đều gần mặt đất) thì $a = 0$; thay vào $(1)$ ta lại được:

$$k v^2 = mg \implies v^2 = \frac{mg}{k} = \frac{mg \cdot 400}{m(g - 7{,}5)} = \frac{400g}{g - 7{,}5} = \frac{400 \cdot 10}{10 - 7{,}5} = 1600 \implies v = 40\text{ m/s}.$$

Như vậy vận tốc của giọt mưa lúc sắp chạm vào tấm kính ôtô là $40\text{ m/s}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-13-l2-190.svg' | relative_url }}" alt="Tam giác vận tốc giọt mưa và ôtô">
  <figcaption>Sơ đồ cộng vận tốc $\vec{v}_{13} = \vec{v}_{12} + \vec{v}_{23}$</figcaption>
</figure>

Khi giọt mưa rơi vào tấm kính, áp dụng công thức cộng vận tốc $\vec{v}_{13} = \vec{v}_{12} + \vec{v}_{23}$ với giọt mưa là vật $1$, ôtô là vật $2$, và mặt đất là vật $3$. Từ hình vẽ ta suy ra:

$$v_{23} = v_{13} \tan 30^\circ = \frac{40}{\sqrt{3}} \approx 23\text{ m/s}.$$

Như vậy vận tốc ôtô lúc đó bằng $23\text{ m/s}$ hay khoảng $82\text{ km/h}$, nghĩa là đã vượt quá tốc độ cho phép ($60\text{ km/h}$) và người lái xe ôtô sẽ bị phạt.

*Nhận xét (M.T.):* Có $44$ em gửi lời giải, trong đó $28$ lời giải tốt đến từ nhiều trường chuyên và PTTH trên toàn quốc.
