---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 370)"
slug: "09-giai-bai-ky-truoc-370"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 374
month: "08"
year: 2008
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/374/09-giai-bai-ky-truoc-370/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/370

*Chứng minh rằng*

$$\frac{3}{2} + \frac{7}{4} + \frac{11}{8} + \frac{15}{16} + \dots + \frac{4n - 1}{2^n} < 7$$

*với mọi số nguyên dương $n$.*

**Lời giải.** Với mỗi $m \ge 2$, biến đổi ta được

$$\frac{4m - 1}{2^m} = \frac{4m + 3}{2^{m-1}} - \frac{4m + 7}{2^m}.$$

Áp dụng hệ thức trên với mỗi $m$ bằng $2, 3, \dots, n$, ta có

$$S = \frac{3}{2} + \frac{7}{4} + \frac{11}{8} + \dots + \frac{4(n - 1) - 1}{2^{n-1}} + \frac{4n - 1}{2^n}$$

$$= \frac{3}{2} + \left(\frac{11}{2} - \frac{15}{2^2}\right) + \left(\frac{15}{2^2} - \frac{19}{2^3}\right) + \dots + \left(\frac{4n - 1}{2^{n-2}} - \frac{4n + 3}{2^{n-1}}\right) + \left(\frac{4n + 3}{2^{n-1}} - \frac{4n + 7}{2^n}\right) = 7 - \frac{4n + 7}{2^n}.$$

Vậy $S < 7$ với mọi số nguyên dương $n$. $\square$

*Nhận xét (Việt Hải):* Một số bạn tính $S = 2S - S$ nên biến đổi dài hơn cách trên. Nhiều bạn học sinh lớp 6 từ Vĩnh Phúc, Bắc Ninh, Bắc Giang, Thanh Hóa, Hà Tĩnh, Đắk Lắk, TP. Hồ Chí Minh gửi lời giải gọn.

---

### Bài T2/370

*Cho tam giác $ABC$ vuông tại $A$ có $AB = 5\text{ cm}$, $IC = 6\text{ cm}$ với $I$ là giao điểm của các đường phân giác trong. Tính độ dài cạnh $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/09-t2-370.svg' | relative_url }}" alt="Hình vẽ giải bài T2/370">
  <figcaption>Minh họa bài T2/370</figcaption>
</figure>

**Lời giải.** Dễ dàng chứng minh được $\widehat{BIC} = 135^\circ$. Kẻ $CH \perp BI$ ($H$ thuộc đường thẳng $BI$), gọi $D$ là giao điểm của $AB$ và $CH$.

Tam giác $BCD$ cân tại $B$, suy ra $HC = HD$, $BC = BD$.

Tam giác $IHC$ vuông cân tại $H$, suy ra $HC = \dfrac{IC}{\sqrt{2}} = \dfrac{6}{\sqrt{2}} \Rightarrow CD = 2CH = \dfrac{12}{\sqrt{2}} = 6\sqrt{2}$. Đặt $BC = x$ thì $AD = BD - BA = x - 5$.

Áp dụng định lí Pythagore cho tam giác vuông $ABC$ và $ADC$ ta có

$$AD^2 + AC^2 = DC^2 \Rightarrow (x - 5)^2 + (x^2 - 25) = 72 \Rightarrow x^2 - 5x - 36 = 0 \Rightarrow x = 9.$$

Vậy $BC = 9\text{ cm}$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Ngoài cách giải trên, một số bạn còn kẻ các đoạn thẳng vuông góc từ điểm $I$ xuống các cạnh của $\triangle ABC$ (ba đoạn thẳng này bằng nhau) rồi đưa đến việc giải hệ phương trình hai ẩn. Nhiều bạn từ Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Trị, Khánh Hòa, Bạc Liêu có lời giải tốt.

---

### Bài T3/370

*Tìm tất cả bộ ba số nguyên dương $x, y, z$ thỏa mãn điều kiện*

$$5xyz = x + 5y + 7z + 10. \qquad (1)$$

**Lời giải** *(theo bạn Nguyễn Hữu Ánh, 8I, THCS Thành Cổ, Quảng Trị).*

- Với $x = 1$ thì $(1)$ trở thành:

  $$5yz = 5y + 7z + 11 \Leftrightarrow (5y - 7)(z - 1) = 18. \qquad (2)$$

  Vì $x, y, z$ nguyên dương và $5y - 7$ chia cho $5$ dư $3$, nên

  $$(2) \Leftrightarrow \left[\begin{array}{l} 5y - 7 = 3;\; z - 1 = 6 \\ 5y - 7 = 18;\; z - 1 = 1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} y = 2,\; z = 7 \\ y = 5,\; z = 2. \end{array}\right.$$

- Với $x \ge 2$, ta thấy $(1) \Leftrightarrow 5y + 7z + 10 = x(5yz - 1) \ge 2(5yz - 1)$. Dẫn đến

  $$10yz - 5y - 7z - 12 \le 0 \Leftrightarrow (10y - 7)(2z - 1) \le 31. \qquad (3)$$

  Suy ra $y \le 3$.
  - Khi $y = 1$, từ $(1)$ có $5xz = x + 7z + 15 \Leftrightarrow (5x - 7)(5z - 1) = 82$. Dễ thấy phương trình này không có nghiệm nguyên dương $x, z$.
  - Khi $y = 2$, từ $(3)$ suy ra $z = 1$, thay vào $(1)$ ta tìm được $x = 3$.
  - Khi $y = 3$, từ $(3)$ suy ra $z = 1$, thay vào $(1)$ ta được $x = \dfrac{32}{14} \notin \mathbb{Z}^+$ (loại).

Vậy các bộ ba số nguyên dương $(x; y; z)$ cần tìm là: $(1; 2; 7)$, $(1; 5; 2)$, $(3; 2; 1)$. $\square$

*Nhận xét (Trần Hữu Nam):* Một số bạn nhầm khi cho rằng vai trò của $x, y, z$ trong $(1)$ bình đẳng nên giả thiết $1 \le x \le y \le z$ dẫn tới tìm thiếu nghiệm. Nhiều bạn ở Bắc Ninh, Vĩnh Phúc, Hải Dương, Hà Nam, Thanh Hóa, Phú Yên có lời giải hay và gọn.

---

### Bài T4/370

*Giải phương trình*

$$x^4 - 2x^2 - 16x + 1 = 0. \qquad (1)$$

**Lời giải.** Biến đổi PT $(1)$ về dạng

$$(x^4 + 6x^2 + 9) - (8x^2 + 16x + 8) = 0 \Leftrightarrow (x^2 + 3)^2 - 8(x + 1)^2 = 0$$

$$\Leftrightarrow \left(x^2 + 2\sqrt{2}x + 3 + 2\sqrt{2}\right)\left(x^2 - 2\sqrt{2}x + 3 - 2\sqrt{2}\right) = 0.$$

Nhận thấy $x^2 + 2\sqrt{2}x + 3 + 2\sqrt{2} = (x + \sqrt{2})^2 + 1 + 2\sqrt{2} > 0$ với mọi $x$ nên

$$x^2 - 2\sqrt{2}x + 3 - 2\sqrt{2} = 0. \qquad (2)$$

Giải phương trình $(2)$ tìm được $x_{1,2} = \sqrt{2} \pm \sqrt{2\sqrt{2} - 1}$.

Vậy tập nghiệm của PT $(1)$ là $\left\{\sqrt{2} \pm \sqrt{2\sqrt{2} - 1}\right\}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Có thể biến đổi PT $(1)$ về dạng $(x^2 - 1)^2 = 16x$ rồi nhận xét $x \ge 0$ để chuyển về giải $x^2 - 4\sqrt{x} - 1 = 0$ hoặc $x^2 + 4\sqrt{x} - 1 = 0$. Rất nhiều bạn học sinh THCS trên cả nước giải tốt bài này.

---

### Bài T5/370

*Cho tam giác nhọn $ABC$ có các đường cao $AA', BB', CC'$ cắt nhau tại $H$. Gọi $A_1, B_1, C_1$ lần lượt là trực tâm của các tam giác $AB'C', BC'A', CA'B'$. Biết $H$ là tâm đường tròn nội tiếp tam giác $A_1 B_1 C_1$, chứng minh rằng tam giác $ABC$ là tam giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/09-t5-370.svg' | relative_url }}" alt="Hình vẽ giải bài T5/370">
  <figcaption>Minh họa bài T5/370</figcaption>
</figure>

**Lời giải.** Vì $H$ là trực tâm của tam giác $ABC$ nên các tứ giác $BA'HC'$, $CA'HB'$, $BCB'C'$ nội tiếp. Từ đó $\widehat{C'A'H} = \widehat{C'BH} = \widehat{HCB'} = \widehat{HA'B'}$, hay $A'H$ là phân giác của góc $\widehat{C'A'B'}$. Tương tự $B'H$ là phân giác của góc $\widehat{A'B'C'}$. Do đó $H$ là tâm đường tròn nội tiếp tam giác $A'B'C'$.

Ta có $C'A_1 \parallel HB'$ (vì cùng vuông góc với $AC$) và $B'A_1 \parallel HC'$ (vì cùng vuông góc với $AB$) nên $A_1 B'HC'$ là hình bình hành.

Tương tự $C'HA'B_1$ là hình bình hành. Từ đó $A_1 B'A'B_1$ là hình bình hành (vì $A_1 B'$ và $A'B_1$ cùng song song và bằng $C'H$). Do đó $A_1 B_1 \parallel A'B'$ $(1)$. Tương tự cũng có $B_1 C_1 \parallel B'C'$ $(2)$.

Gọi $K, L$ theo thứ tự là giao điểm của $A_1 B_1$ và $B'C'$; $B_1 C_1$ và $A'B'$. Từ $(1)$ và $(2)$ ta có $B'KB_1 L$ là hình bình hành. Trong hình bình hành $B'KB_1 L$, các đường phân giác của các góc $B'$ và $B_1$ hoặc song song hoặc trùng nhau, nhưng chúng có điểm chung là $H$ (do $H$ là tâm đường tròn nội tiếp của cả hai tam giác $A'B'C'$ và $A_1 B_1 C_1$) nên chúng trùng nhau. Suy ra $B', H, B_1$ thẳng hàng.

Do $BB'$ vuông góc với cả $AC$ và $A'C'$, nên $AC \parallel A'C'$. Kết hợp với tứ giác $AC'A'C$ nội tiếp, ta thấy $\widehat{BAC} = \widehat{BC'A'} = \widehat{BCA}$. Tương tự có $\widehat{ABC} = \widehat{ACB}$. Vậy $ABC$ là tam giác đều. $\square$

*Nhận xét (Phan Thị Minh Nguyệt):* Có thể chứng minh $B', H, B_1$ thẳng hàng bằng cách chỉ ra $H$ là tâm đường tròn nội tiếp của hai tam giác bằng nhau $A'B'C'$ và $A_1 B_1 C_1$, do đó $HA_1 = HA'$, $HB_1 = HB'$, kết hợp $A'A_1$ và $B'B_1$ cắt nhau tại trung điểm mỗi đường (cách của bạn La Hồng Quân, 9B, THCS Nguyễn Chích, Đông Sơn, Thanh Hóa).

---

### Bài T6/370

*Cho tam giác $ABC$ có $AB = BC = a$ và $\widehat{ABC} = 140^\circ$. Gọi $AN$ là phân giác trong và $AH$ là đường cao của tam giác đó. Chứng minh rằng $2BH \cdot CN = a^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/09-t6-370.svg' | relative_url }}" alt="Hình vẽ giải bài T6/370">
  <figcaption>Minh họa bài T6/370</figcaption>
</figure>

**Lời giải** *(theo đa số các bạn).* Từ giả thiết bài ra ta có $\widehat{HAB} = 50^\circ$, $\widehat{ACB} = 20^\circ$. Do đó, xét tam giác vuông $ABH$ ta thấy $BH = AB \cdot \sin\widehat{HAB} = a\sin 50^\circ$. Sử dụng tính chất đường phân giác và định lí sin trong tam giác $ABC$ ta thu được

$$\frac{CN}{BN} = \frac{AC}{AB} = \frac{\sin\widehat{ABC}}{\sin\widehat{ACB}} = \frac{\sin 140^\circ}{\sin 20^\circ} = \frac{\sin 40^\circ}{\sin 20^\circ}.$$

Từ đó $\dfrac{CN}{CN + BN} = \dfrac{\sin 40^\circ}{\sin 40^\circ + \sin 20^\circ}$, suy ra $CN = \dfrac{a\sin 40^\circ}{\sin 40^\circ + \sin 20^\circ}$.

Vậy

$$2BH \cdot CN = \frac{2a^2\sin 50^\circ\sin 40^\circ}{\sin 40^\circ + \sin 20^\circ} = \frac{2a^2\cos 40^\circ\sin 40^\circ}{\sin 40^\circ + \sin 20^\circ} = \frac{a^2\sin 80^\circ}{2\sin 30^\circ\cos 10^\circ} = a^2. \quad \square$$

*Nhận xét (Hồ Quang Vinh):* Rất nhiều bạn tham gia giải đề toán này và tất cả đều giải đúng. Một số bạn sử dụng phương pháp tọa độ cũng đi đến hệ thức cần chứng minh.

---

### Bài T7/370

*Tìm giá trị nhỏ nhất của hàm số*

$$f(x) = \left(32x^5 - 40x^3 + 10x - 1\right)^{2006} + \left(16x^3 - 12x + \sqrt{5} - 1\right)^{2008}.$$

**Lời giải.** Nhận thấy $f(x) \ge 0$, $\forall x \in \mathbb{R}$. Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} 32x^5 - 40x^3 + 10x - 1 = 0 \\ 16x^3 - 12x + \sqrt{5} - 1 = 0. \end{cases}$$

Hệ phương trình trên có thể biến đổi như sau:

$$\begin{cases} 2x^2(16x^3 - 12x) - (16x^3 - 12x) - 2x - 1 = 0 \\ 16x^3 - 12x = 1 - \sqrt{5} \end{cases} \Leftrightarrow \begin{cases} 2(\sqrt{5} - 1)x^2 + 2x - \sqrt{5} + 2 = 0 \\ 16x^3 - 12x = 1 - \sqrt{5} \end{cases}$$

$$\Leftrightarrow \begin{cases} 8x^2 + 2(\sqrt{5} + 1)x + \sqrt{5} - 3 = 0 \\ \left(2x - \dfrac{\sqrt{5} + 1}{2}\right)\left(8x^2 + 2(\sqrt{5} + 1)x + \sqrt{5} - 3\right) = 0 \end{cases} \Leftrightarrow 8x^2 + 2(\sqrt{5} + 1)x + \sqrt{5} - 3 = 0.$$

Giải phương trình trên, ta được

$$x = \frac{-\sqrt{5} - 1 - \sqrt{30 - 6\sqrt{5}}}{8} \quad \text{hoặc} \quad x = \frac{-\sqrt{5} - 1 + \sqrt{30 - 6\sqrt{5}}}{8}.$$

Vậy $\min f(x) = 0$ khi $x = \dfrac{-\sqrt{5} - 1 - \sqrt{30 - 6\sqrt{5}}}{8}$ hoặc $x = \dfrac{-\sqrt{5} - 1 + \sqrt{30 - 6\sqrt{5}}}{8}$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Có thể giải hệ phương trình bằng cách lượng giác hóa: chứng tỏ hệ vô nghiệm khi $|x| > 1$; với $|x| \le 1$ đặt $x = \sin t$, ta được $\sin 3t = \dfrac{\sqrt{5} - 1}{4} = \sin\dfrac{\pi}{10}$ và $\sin 5t = \dfrac{1}{2}$, từ đó tìm được $f(x) = 0 \Leftrightarrow x = \sin\dfrac{\pi}{30}$ hoặc $x = -\sin\dfrac{11\pi}{30}$.

---

### Bài T8/370

*Chứng minh rằng phương trình $A\cdot a^x + B\cdot b^x = A + B$ $(1)$ (với $a > 1$, $0 < b < 1$, $A, B \in \mathbb{R}$, $A^2 + B^2 \ne 0$) có nhiều nhất hai nghiệm.*

**Lời giải.**
- Trường hợp $A = B = 0$ thì phương trình đã cho nghiệm đúng với mọi $x \in \mathbb{R}$.
- Trường hợp $A^2 + B^2 \ne 0$. Không giảm tính tổng quát có thể giả sử $A \ne 0$. Ta có $(1) \Leftrightarrow A\cdot a^x + B\cdot b^x - A - B = 0$. Đặt $f(x) = Aa^x + Bb^x - A - B$.

  Giả sử phương trình $(1)$ có ba nghiệm phân biệt, theo hệ quả của định lí Rolle suy ra phương trình $f'(x) = 0$ có ít nhất hai nghiệm phân biệt $(*)$.

  Mặt khác $f'(x) = A\ln a \cdot a^x + B\ln b \cdot b^x$;

  $$f'(x) = 0 \Leftrightarrow \left(\frac{a}{b}\right)^x = -\frac{B\ln b}{A\ln a} \qquad (\text{do } A \ne 0). \qquad (2)$$

  - Nếu $A\cdot B > 0$ thì $-\dfrac{B\ln b}{A\ln a} > 0$, suy ra phương trình $(2)$ có nghiệm duy nhất $x = \log_{\frac{a}{b}}\left(-\dfrac{B\ln b}{A\ln a}\right)$.
  - Nếu $A\cdot B \le 0$ thì $-\dfrac{B\ln b}{A\ln a} \le 0$, suy ra phương trình $(2)$ vô nghiệm.

  Vậy phương trình $f'(x) = 0$ có nhiều nhất một nghiệm, mâu thuẫn với $(*)$. Do đó phương trình $f(x) = 0$ có nhiều nhất hai nghiệm (đpcm). $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Bài toán cần có thêm giả thiết $A$ và $B$ không đồng thời bằng $0$. Nhiều bạn từ Vĩnh Phúc, Bắc Giang, Hà Nội, Hà Tây, Bình Định, Bà Rịa – Vũng Tàu có lời giải tốt.

---

### Bài T9/370

*Cho $a_1 = \dfrac{1}{2}$ và với mỗi số tự nhiên $n$ lớn hơn $1$ ta đặt*

$$a_n = \frac{1}{d_1 + 1} + \frac{1}{d_2 + 1} + \dots + \frac{1}{d_k + 1}$$

*trong đó $d_1, d_2, \dots, d_k$ là tất cả các ước số dương phân biệt của $n$. Chứng minh rằng*

$$n - \ln n < a_1 + a_2 + \dots + a_n < n.$$

**Lời giải** *(theo bạn Đào Phúc Quang Trí, 11 Toán, THPT chuyên Thăng Long, Lâm Đồng).*

Mỗi lần xuất hiện số hạng $\dfrac{1}{d + 1}$ tương ứng với mỗi bội số $m \in \{1, 2, \dots, n\}$ của $d$. Vì trong tập $\{1, 2, \dots, n\}$ có đúng $\left[\dfrac{n}{d}\right]$ bội số của $d$ nên phân số $\dfrac{1}{d + 1}$ xuất hiện $\left[\dfrac{n}{d}\right]$ lần. Thành thử

$$S_n = a_1 + a_2 + \dots + a_n = \sum_{k=1}^{n}\left[\frac{n}{k}\right]\frac{1}{k + 1}. \qquad (1)$$

- Ta có $\left[\dfrac{n}{k}\right] \le \dfrac{n}{k}$ nên

  $$S_n \le \sum_{k=1}^{n}\frac{n}{k}\cdot\frac{1}{k + 1} = \sum_{k=1}^{n}\frac{n}{k(k + 1)} = n\sum_{k=1}^{n}\left(\frac{1}{k} - \frac{1}{k + 1}\right) < n.$$

- Ta có $a_1 + a_2 = \dfrac{4}{3} > 2 - \ln 2$ nên BĐT $n - \ln n < S_n$ $(2)$ đúng với $n = 2$. Ta chứng minh $(2)$ đúng với $n > 2$. Ta có

  $$\left[\frac{n}{k}\right] > \frac{n}{k} - 1 \Rightarrow \left[\frac{n}{k}\right]k > n - k \Rightarrow \left[\frac{n}{k}\right]k \ge n - k + 1 \Rightarrow \left[\frac{n}{k}\right] \ge \frac{n + 1}{k} - 1.$$

  Vậy

  $$S_n \ge \sum_{k=1}^{n}\left(\frac{n + 1}{k} - 1\right)\frac{1}{k + 1} = n - \sum_{k=1}^{n}\frac{1}{k + 1}.$$

  Thành thử $(2)$ được chứng minh nếu ta chứng minh được

  $$\sum_{k=1}^{n}\frac{1}{k + 1} < \ln n. \qquad (3)$$

  Theo định lí Lagrange tồn tại $c$ với $k < c < k + 1$ sao cho

  $$\ln(k + 1) - \ln k = \frac{1}{c} > \frac{1}{k + 1} > \frac{1}{k + 2}. \qquad (4)$$

  Lấy tổng của $(4)$ từ $k = 3$ đến $n - 1$ ta được

  $$\ln n - \ln 3 > \frac{1}{5} + \frac{1}{6} + \dots + \frac{1}{n + 1}. \qquad (5)$$

  Vì $\ln 3 > \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4}$ nên từ $(5)$ suy ra $\ln n > \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n + 1} = \sum\limits_{k=1}^{n}\dfrac{1}{k + 1}$. Bất đẳng thức $(3)$ được chứng minh. $\square$

*Nhận xét (Đặng Hùng Thắng):* Các bạn Lưu Xuân Khôi (Thái Nguyên), Trần Quang Sự (Vĩnh Phúc), Đinh Quang Lộc, Nguyễn Thái Hoàn (Thanh Hóa), Võ Thành Văn (Thừa Thiên – Huế), Nguyễn Huỳnh Hạc (TP. Hồ Chí Minh) có lời giải tốt.

---

### Bài T10/370

*Cho $n$ số $a_1, a_2, \dots, a_n$ thuộc đoạn $[-1; 2]$ và có tổng bằng $0$. Đặt*

$$U_k = \frac{a_k\sqrt{4k - 1}}{(4k - 3)(4k + 1)} \quad \text{với } k = 1, 2, \dots, n.$$

*Chứng minh rằng $|U_1 + U_2 + \dots + U_n| < \dfrac{\sqrt{n}}{2}$.*

**Lời giải.** Theo bất đẳng thức Bunyakovski:

$$(U_1 + U_2 + \dots + U_n)^2 = \left(\sum_{k=1}^{n}\frac{a_k\sqrt{4k - 1}}{(4k - 3)(4k + 1)}\right)^2 \le \left(\sum_{k=1}^{n} a_k^2\right)\left(\sum_{k=1}^{n}\frac{4k - 1}{(4k - 3)^2(4k + 1)^2}\right). \qquad (1)$$

Vì $a_k \in [-1; 2]$ nên $(a_k + 1)(a_k - 2) \le 0$. Suy ra $a_k^2 \le a_k + 2$. Do đó

$$\sum_{k=1}^{n} a_k^2 \le \sum_{k=1}^{n}(a_k + 2) = 2n. \qquad (2)$$

Với mỗi $k = 1, 2, \dots, n$, ta có

$$\frac{4k - 1}{(4k - 3)^2(4k + 1)^2} = \frac{1}{8}\cdot\frac{(4k + 1)^2 - (4k - 3)^2}{(4k - 3)^2(4k + 1)^2} = \frac{1}{8(4k - 3)^2} - \frac{1}{8(4k + 1)^2}.$$

Bởi vậy

$$\sum_{k=1}^{n}\frac{4k - 1}{(4k - 3)^2(4k + 1)^2} = \frac{1}{8}\sum_{k=1}^{n}\left(\frac{1}{(4k - 3)^2} - \frac{1}{(4(k + 1) - 3)^2}\right) = \frac{1}{8}\left(1 - \frac{1}{(4n + 1)^2}\right) < \frac{1}{8}. \qquad (3)$$

Từ $(1)$, $(2)$ và $(3)$ ta suy ra $(U_1 + U_2 + \dots + U_n)^2 < 2n \cdot \dfrac{1}{8} = \dfrac{n}{4}$, tức là $|U_1 + U_2 + \dots + U_n| < \dfrac{\sqrt{n}}{2}$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Bài toán bất đẳng thức trên thuộc dạng cơ bản, không quá khó. Rất nhiều bạn học sinh lớp 10 trên cả nước có lời giải tốt.

---

### Bài T11/370

*Xác định hàm số $f : \mathbb{R} \to \mathbb{R}$ sao cho*

$$f(x + y) = x^2 f\left(\frac{1}{x}\right) + y^2 f\left(\frac{1}{y}\right) \quad \text{với mọi } x, y \in \mathbb{R}^*. \qquad (1)$$

**Lời giải.**

**Cách 1** *(theo đa số các bạn).* Thay $y = x$ trong $(1)$ ta thu được $f(2x) = 2x^2 f\left(\dfrac{1}{x}\right)$, $\forall x \in \mathbb{R}^*$, suy ra

$$f(x + y) = \frac{f(2x) + f(2y)}{2}, \quad \forall x, y \in \mathbb{R}^*. \qquad (2)$$

Từ $(2)$ ta thu được

$$f(x + y + z) = \frac{f(4x) + f(4y) + 2f(2z)}{2}, \quad \forall x, y, z \in \mathbb{R}^* \qquad (3)$$

và

$$f(x + y + z) = \frac{f(4x) + f(4z) + 2f(2y)}{2}. \qquad (4)$$

Từ $(3)$ và $(4)$ suy ra $f(4y) - 2f(2y) = f(4z) - 2f(2z)$, $\forall y, z \in \mathbb{R}^*$, hay $f(2x) - 2f(x) = c$, $c = \text{const}$, $\forall x \in \mathbb{R}^*$.

Mặt khác, thay $x = y = 1$ vào $(1)$, ta thu được $f(2) = 2f(1)$ nên $c = 0$ hay $f(2x) = 2f(x)$, $\forall x \in \mathbb{R}^*$. Kết hợp với $(2)$, ta có

$$f(x + y) = f(x) + f(y), \quad \forall x, y \in \mathbb{R}^*. \qquad (5)$$

Mặt khác, theo $(1)$ thì

$$f\left(\frac{1}{xy}\right) = f\left(\frac{1}{x(x + y)} + \frac{1}{y(x + y)}\right) = \frac{f(x^2 + xy)}{x^2(x + y)^2} + \frac{f(y^2 + xy)}{y^2(x + y)^2}, \quad \forall x, y \in \mathbb{R}^*,\; x + y \ne 0. \qquad (6)$$

Từ $(5)$ và $(6)$ ta thấy

$$f\left(\frac{1}{xy}\right) = \frac{y^2(f(x^2) + f(xy)) + x^2(f(y^2) + f(xy))}{x^2 y^2 (x + y)^2}.$$

Suy ra $f(xy) = x^2 y^2 f\left(\dfrac{1}{xy}\right) = \dfrac{y^2(f(x^2) + f(xy)) + x^2(f(y^2) + f(xy))}{(x + y)^2}$, hay

$$2xy f(xy) = y^2 f(x^2) + x^2 f(y^2), \quad \forall x, y \in \mathbb{R}^*. \qquad (7)$$

Chọn $y = 1$, ta thu được $f(x^2) = 2x f(x) - x^2 f(1)$, $\forall x \in \mathbb{R}^*$. Kết hợp với $(7)$ ta nhận được hệ thức

$$2xy f(xy) = 2xy\bigl(y f(x) + x f(y)\bigr) - 2x^2 y^2 f(1), \quad \forall x, y \in \mathbb{R}^*,$$

hay $f(xy) = y f(x) + x f(y) - xy f(1)$, $\forall x, y \in \mathbb{R}^*$.

Chọn $x, y$ sao cho $xy = 1$, ta thu được $f(1) = \dfrac{f(x)}{x} + x f\left(\dfrac{1}{x}\right) - f(1) = \dfrac{f(x)}{x} + x\dfrac{f(x)}{x^2} - f(1)$, hay $f(x) = ax$, $\forall x \in \mathbb{R}^*$, với $a = f(1)$, và $f(0) = f(x - x) = x^2 f\left(\dfrac{1}{x}\right) + x^2 f\left(-\dfrac{1}{x}\right) = ax - ax = 0$.

Vậy nên $f(x) = ax$, $\forall x \in \mathbb{R}$. Thử lại, ta thấy hàm số này thỏa mãn bài ra với mọi $a \in \mathbb{R}$ cho trước.

**Cách 2** *(theo bạn Lưu Xuân Khôi, 11T, THPT chuyên Thái Nguyên).*

Thay $y = x$ trong $(1)$ ta được $f(2x) = 2x^2 f\left(\dfrac{1}{x}\right)$, $\forall x \in \mathbb{R}^*$.

Thay $y = -x$ trong $(1)$ ta được $f(0) = x^2\left(f\left(\dfrac{1}{x}\right) + f\left(-\dfrac{1}{x}\right)\right)$, $\forall x \in \mathbb{R}^*$, suy ra $2f(0) = f(2x) + f(-2x)$, $\forall x \in \mathbb{R}^*$ $(2)$.

Ta tính $f\left(\dfrac{x + 1}{x}\right)$ bằng hai cách:

$$f\left(\frac{x + 1}{x}\right) = f\left(\frac{1}{x} + 1\right) = \frac{1}{x^2}f(x) + f(1), \quad \forall x \in \mathbb{R}^*; \qquad (3)$$

$$f\left(\frac{x + 1}{x}\right) = 2\left(\frac{x + 1}{2x}\right)^2 f\left(\frac{2x}{x + 1}\right) = \frac{(x + 1)^2}{2x^2} f\left(2 - \frac{2}{x + 1}\right)$$

$$= \frac{(x + 1)^2}{2x^2}\left(4f\left(\frac{1}{2}\right) + \frac{4}{(x + 1)^2} f\left(-\frac{x + 1}{2}\right)\right) = \frac{(x + 1)^2}{2x^2}\left(4f\left(\frac{1}{2}\right) + \frac{4}{(x + 1)^2}\left(2f(0) - f\left(\frac{x + 1}{2}\right)\right)\right)$$

$$= \frac{(x + 1)^2}{2x^2}\left(4f\left(\frac{1}{2}\right) + \frac{4}{(x + 1)^2}\left(2f(0) - \frac{1}{2}(f(x) + f(1))\right)\right). \qquad (4)$$

Từ $(3)$ và $(4)$ suy ra

$$2f(x) = x^2\left(2f\left(\frac{1}{2}\right) - f(1)\right) + 4xf\left(\frac{1}{2}\right) + 2f\left(\frac{1}{2}\right) + 4f(0) - f(1).$$

Thay $x = 1$ vào đẳng thức trên ta được $f(1) = 2f\left(\dfrac{1}{2}\right) + f(0)$, suy ra

$$2f(x) = -x^2 f(0) + 4xf\left(\frac{1}{2}\right) + 3f(0).$$

Thay $x = \dfrac{1}{2}$, ta thu được $f(0) = 0$ và $f(x) = cx$ với $c$ là hằng số tùy ý. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Đây là đề toán về phương trình hàm quen biết nhưng không thuộc dạng toán cơ bản vì không tìm nghiệm trong lớp hàm liên tục. Các bạn Khổng Hoàng Thao (Vĩnh Phúc), Trần Thế Khải (Hà Nội), Phạm Việt Cường, Lê Văn Tấn Quyến (Đà Nẵng), Huỳnh Minh Tuấn (Vĩnh Long) có lời giải đúng.

---

### Bài T12/370

*Lấy điểm $P$ trên mặt cầu nội tiếp tứ diện $ABCD$. Gọi $G_a, G_b, G_c, G_d$ theo thứ tự là trọng tâm các tứ diện $PBCD, PCDA, PDAB, PABC$. Chứng minh rằng các đường thẳng $AG_a, BG_b, CG_c, DG_d$ đồng quy tại một điểm và tìm quỹ tích điểm đó khi $P$ di chuyển trên mặt cầu nội tiếp tứ diện $ABCD$.*

**Lời giải.**
- Lấy điểm $Q$ sao cho

  $$\overrightarrow{QA} + \overrightarrow{QB} + \overrightarrow{QC} + \overrightarrow{QD} + \overrightarrow{QP} = \vec{0}. \qquad (1)$$

  (Chú ý: điểm $Q$ tồn tại và duy nhất). Vì $G_a$ là trọng tâm tứ diện $PBCD$, nên từ $(1)$ suy ra $\overrightarrow{QA} + 4\overrightarrow{QG_a} = \vec{0} \Rightarrow Q \in AG_a$. Tương tự $Q \in BG_b$, $Q \in CG_c$, $Q \in DG_d$. Vậy $AG_a, BG_b, CG_c, DG_d$ đồng quy tại điểm $Q$.

- Gọi $G$ là trọng tâm tứ diện $ABCD$. Từ $(1)$ có

  $$4\overrightarrow{QG} + \overrightarrow{QP} = \vec{0} \Rightarrow 5\overrightarrow{QG} + \overrightarrow{GP} = \vec{0} \Rightarrow \overrightarrow{GQ} = \frac{1}{5}\overrightarrow{GP}.$$

  Do đó phép vị tự $V_G^{\frac{1}{5}} : P \to Q$. Từ đó, với chú ý rằng $P$ chuyển động trên mặt cầu $(I)$ nội tiếp tứ diện $ABCD$, ta có quỹ tích điểm $Q$ là mặt cầu $\{Q\} = V_G^{\frac{1}{5}}((I))$. $\square$

*Nhận xét (Nguyễn Minh Hà):* Các bạn Vũ Thanh Tú (Hải Dương), Nguyễn Văn Pha (Thái Bình), Lê Xuân Thắng (Thanh Hóa), Dương Văn An (Bà Rịa – Vũng Tàu), Huỳnh Minh Tuấn (Vĩnh Long) có lời giải đúng.

---

### Bài L1/370

*Xe buýt và xe đạp chạy cùng chiều trên cùng một đường thẳng với vận tốc không đổi thứ tự là $63\text{ km/h}$ và $33\text{ km/h}$. Một xe tải chạy trên đường thẳng khác với vận tốc không đổi là $52\text{ km/h}$. Khoảng cách từ xe tải đến xe buýt luôn luôn bằng khoảng cách từ xe tải đến xe đạp. Tìm vận tốc của xe tải đối với xe buýt.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/09-l1-370.svg' | relative_url }}" alt="Hình vẽ giải bài L1/370">
  <figcaption>Minh họa bài L1/370</figcaption>
</figure>

**Lời giải.** Xe buýt $(A)$, xe đạp $(B)$ và xe tải $(C)$ khi chuyển động luôn tạo thành một tam giác cân với đỉnh là $C$. Chọn hệ trục tọa độ như hình vẽ:
- Với xe buýt $A$: $\begin{cases} x_A = x_{0A} + v_A t \\ y_A = 0. \end{cases}$
- Với xe đạp $B$: $\begin{cases} x_B = x_{0B} + v_B t \\ y_B = 0. \end{cases}$
- Với xe tải $C$: $\begin{cases} x_C = \dfrac{x_{0A} + x_{0B}}{2} + \dfrac{v_A + v_B}{2}t \\ y_C = y_{0C} + v_{Cy} t. \end{cases}$

Ta có $v_C^2 = \left(\dfrac{v_A + v_B}{2}\right)^2 + v_{Cy}^2 \Rightarrow v_{Cy} = \sqrt{v_C^2 - \dfrac{(v_A + v_B)^2}{4}}$.

Kí hiệu $\vec{U}$ là vận tốc tương đối của $(C)$ đối với $(A)$, ta có: $\vec{U} = \vec{v}_C - \vec{v}_A$. Chiếu lên hai trục tọa độ ta được:

$$U_x = v_{Cx} - v_{Ax} = \frac{v_A + v_B}{2} - v_A = \frac{v_B - v_A}{2}; \qquad U_y = v_{Cy} = \sqrt{v_C^2 - \frac{(v_A + v_B)^2}{4}}.$$

Do vậy $U^2 = U_x^2 + U_y^2 = v_C^2 - v_A v_B \Rightarrow U = \sqrt{v_C^2 - v_A v_B}$.

Thay số, ta được $U = \sqrt{52^2 - 63 \cdot 33} = 25\text{ km/h}$. $\square$

*Nhận xét (Nguyễn Xuân Quang):* Rất nhiều bạn tham gia giải bài này và tất cả đều giải đúng.

---

### Bài L2/370

*Trên một giá đỡ $G$ có một vật khối lượng $m = 0{,}1\text{ kg}$ gắn vào một lò xo có khối lượng không đáng kể và có độ cứng $k = 20\text{ N/m}$ (Hình 1). Lúc đầu lò xo chưa biến dạng. Cho giá đỡ $G$ rơi xuống từ nghỉ với gia tốc $a = 2\text{ m/s}^2$. Lấy $g = 10\text{ m/s}^2$ và bỏ qua lực cản của không khí.*

*1) Hỏi sau bao lâu giá đỡ rời khỏi vật?*

*2) Tính biên độ dao động của vật khi vật rời khỏi giá đỡ.*

*3) Tìm phương trình chuyển động của vật sau khi vật rời khỏi giá đỡ. Lấy gốc tính thời gian là lúc vật rời giá đỡ với chiều dương hướng xuống dưới.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/09-l2-370-1.svg' | relative_url }}" alt="Bài L2/370 — Vật m gắn lò xo trên giá đỡ G">
  <figcaption>Hình 1: Bố trí thí nghiệm bài L2/370</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/09-l2-370-2.svg' | relative_url }}" alt="Bài L2/370 — Phân tích lực tác dụng lên vật m">
  <figcaption>Hình 2: Các lực tác dụng lên vật m</figcaption>
</figure>

**Lời giải.**

1) Khi vật chưa rời khỏi giá đỡ thì theo định luật II Newton ta có

$$P - F_{\text{đh}} - N = ma. \qquad (1)$$

Khi vật bắt đầu rời khỏi giá đỡ thì phản lực $N = 0$, vậy phương trình $(1)$ trở thành:

$$P - F_{\text{đh}} = ma \qquad (2)$$

(ở đây $F_{\text{đh}} = kx$ $(3)$; $x$ là độ giãn của lò xo). Từ $(2)$ và $(3)$ suy ra

$$x = \frac{m(g - a)}{k} = \frac{0{,}1(10 - 2)}{20} = 0{,}04\text{ m}.$$

Thời gian từ lúc giá đỡ bắt đầu rơi xuống cho đến khi giá đỡ rời khỏi vật là:

$$t = \sqrt{\frac{2x}{a}} = \sqrt{\frac{2(g - a)m}{ak}} = \sqrt{\frac{2(10 - 2)\cdot 0{,}1}{2\cdot 20}} = 0{,}2\text{ s}.$$

2) Vận tốc của vật ngay sau khi rời khỏi giá đỡ là: $v = at = 2 \cdot 0{,}2 = 0{,}4\text{ m/s}$.

Chọn gốc tọa độ ở vị trí cân bằng của vật. Tại vị trí cân bằng thì lực đàn hồi cân bằng với trọng lực của vật, ta có

$$kx_0 = mg \Rightarrow x_0 = \frac{mg}{k} = \frac{0{,}1 \cdot 10}{20} = 0{,}05\text{ m}.$$

Vị trí của vật khi rời khỏi giá đỡ là: $\Delta x = x - x_0 = 0{,}04 - 0{,}05 = -0{,}01\text{ m}$.

Biên độ của vật khi rời khỏi giá đỡ là:

$$A = \sqrt{\Delta x^2 + \frac{v^2}{\omega^2}}, \quad \text{ở đây } \omega = \sqrt{\frac{k}{m}} = 10\sqrt{2}\text{ rad/s}.$$

Thay số ta được $A = 0{,}03\text{ m} = 3\text{ cm}$.

3) Phương trình dao động của vật có dạng $x = A\sin(\omega t + \varphi)$ với $A = 3\text{ cm}$, $\omega = 10\sqrt{2}\text{ rad/s}$. Tại $t = 0$, $x = -1\text{ cm}$, vận tốc của vật $v > 0$, nên $\sin\varphi = -\dfrac{1}{3}$, $\cos\varphi > 0$, suy ra $\varphi \approx -0{,}34\text{ rad}$.

Vậy $x = 3\sin\left(10\sqrt{2}\,t - 0{,}34\right)\text{ cm}$. $\square$

*Nhận xét (Nguyễn Văn Thuận):* Nhiều bạn học sinh THPT tại Vĩnh Phúc, Hà Tây, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An có lời giải tốt.

---

### Đọc lại cho đúng

Trong bài *Sử dụng tính chất của các phần tử thuộc đoạn $[0; 1]$, $[-1; 1]$ để giải toán* có một số lỗi. Xin sửa lại như sau:
- Trang 8, cột trái 3↑, đọc lại là: *"Vậy $A$ đạt GTLN là $k^2$ khi $x = y = z = \pm\sqrt{\dfrac{k}{3}}$."*
- Trang 10, cột phải 13↓, bỏ câu: *"hoặc $(x; y; z; t) = \left(-\dfrac{9}{5}; -\dfrac{12}{5}; -\dfrac{16}{5}; -\dfrac{12}{5}\right)$."*

Thành thật xin lỗi tác giả và bạn đọc. *(THTT)*

### Sách sắp phát hành: Tuyển chọn theo chuyên đề Toán học & Tuổi trẻ — Quyển 4

Đây là cuốn sách tiếp theo (Quyển 4) thuộc bộ sách *Tuyển chọn theo Chuyên đề Toán học và Tuổi trẻ* bao gồm các bài viết được chọn lọc trên tạp chí THTT. Sách dày khoảng 200 trang, khổ $19 \times 26{,}5\text{ cm}$, giá bìa $38.500\text{ đồng}$, phát hành vào cuối tháng 8 năm 2008. Liên hệ: Tạp chí Toán học và Tuổi trẻ, 187B Giảng Võ, Hà Nội (ĐT–Fax: 04.5121606, Email: `tapchitoanhoc_tuoitre@yahoo.com.vn`).
