---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 332)"
slug: "10-giai-bai-ky-truoc-332"
section: "Giải bài kì trước"
author: "Ban biên tập THTT và bạn đọc"
issue: 336
month: "06"
year: 2005
magazine_pages: "16–24"
pages: "16–24"
lang: vi
permalink: /thtt/336/10-giai-bai-ky-truoc-332/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/332. (Lớp 6)

*Tìm số dư trong phép chia số nguyên $S = a^b + b^a$ cho $5$, trong đó $a = \overline{22\dots 2}$ gồm $2004$ chữ số $2$, còn $b = \overline{33\dots 3}$ gồm $2005$ chữ số $3$ (viết trong hệ thập phân).*

**Lời giải.** Dễ thấy số $a = \overline{22\dots 2}$ và $2$ có cùng số dư khi chia cho $5$ do đó $a^b$ và $2^b$ có cùng số dư khi chia cho $5$. Tương tự, $b^a$ và $3^a$ có cùng số dư khi chia cho $5$. Do đó $S = a^b + b^a$ và $2^b + 3^a$ có cùng số dư khi chia cho $5$.
Mặt khác $b = \overline{33\dots 3} = 4k + 1$ và $2^4 = 16 \equiv 1 \pmod 5$ nên $2^b = 2 \cdot 2^{4k} \equiv 2 \pmod 5$.
Tương tự $a = \overline{22\dots 2} = 4q + 2$ và $3^4 = 81 \equiv 1 \pmod 5$ nên $3^a = 9 \cdot 3^{4q} \equiv 4 \pmod 5$.
Ta được $2^b + 3^a \equiv 2 + 4 = 6 \equiv 1 \pmod 5$. Vậy $S = a^b + b^a$ khi chia cho $5$ có số dư là $1$.

**Nhận xét.** Số các chữ số $2$ trong $a$ và số chữ số $3$ trong $b$ có thể thay bằng hai số lớn hơn $1$ bất kì mà không làm thay đổi kết quả. Rất nhiều bạn có bài giải tốt từ Hà Nội, Phú Thọ, Thanh Hóa, Nghệ An, TP Hồ Chí Minh, Hải Phòng, Quảng Trị, Ninh Thuận, Khánh Hòa, Vĩnh Phúc. — **NGUYỄN ANH DŨNG**

---

### Bài T2/332. (Lớp 7)

*Cho tam giác $ABC$ có $AB = AC$. Trên đường thẳng vuông góc với $AC$ tại $C$ lấy điểm $D$ sao cho hai điểm $B, D$ nằm khác phía đối với đường thẳng $AC$. Gọi $K$ là giao điểm của đường thẳng qua $B$ vuông góc với $AB$ và đường thẳng qua trung điểm $M$ của $CD$, vuông góc với $AD$. So sánh độ dài $KB$ và $KD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/giai-t2-332-tam-giac.svg' | relative_url }}" alt="Hình minh họa bài T2/332">
</figure>

**Lời giải.** Gọi $E$ là chân đường vuông góc hạ từ $M$ xuống $AD$. Nối $AM, AK$. Áp dụng định lí Py-ta-go trong tam giác vuông và sử dụng các giả thiết $AB = AC$, $MC = MD$ ta có:
$$KB^2 = KA^2 - AB^2 = KA^2 - AC^2 = (KE^2 + AE^2) - (AM^2 - MC^2)$$
$$= (KD^2 - ED^2) + (AM^2 - ME^2) - AM^2 + MC^2 = KD^2 - MD^2 + MC^2 = KD^2.$$
Suy ra $KB = KD$.

**Nhận xét.** Điều kiện $B, D$ nằm khác phía đối với $AC$ là quá chặt chẽ; với $D$ tùy ý trên đường thẳng vuông góc với $AC$ tại $C$ ($D \notin AB$) vẫn có $KB = KD$. Các bạn có lời giải tốt đến từ Phú Thọ, Hà Nội, Thanh Hóa, Nghệ An. — **NGUYỄN XUÂN BÌNH**

---

### Bài T3/332

*Xét phương trình $x^2 - 2kxy^2 + k(y^3 - 1) = 0$, trong đó $k$ là tham số nguyên dương. Chứng minh rằng phương trình trên có nghiệm nguyên $(x, y)$ thỏa mãn $x > 0, y > 1$ khi và chỉ khi $k$ là số chính phương.*

**Lời giải.** *(Theo bạn Lê Thế Tài, 9B, THCS Từ Sơn, Bắc Ninh)*

- **Điều kiện đủ:** Giả sử $k = t^2$ với $t \in \mathbb{Z}^+$. Lúc đó PT trở thành $x^2 - 2t^2 xy^2 + t^2 y^3 - t^2 = 0 \Leftrightarrow x^2 - t^2 + t^2 y^2(y - 2x) = 0$. PT này có nghiệm $x = t, y = 2t$ (với $t \ge 1$ thì $x > 0, y = 2t > 1$).
- **Điều kiện cần:** Giả sử PT có nghiệm nguyên $(x, y)$ với $x > 0, y > 1$. Lúc đó PT ẩn $x$ có biệt số $\Delta' = k^2 y^4 - k(y^3 - 1)$, hay $\Delta = 4k^2 y^4 - 4k(y^3 - 1)$ phải là số chính phương. Ta có:
$$\Delta - (2ky^2 - y - 1)^2 = (y^2 + 1)(4k - 1) - 2y > (y - 1)^2 > 0$$
$$(2ky^2 - y + 1)^2 - \Delta = 4k(y^2 - 1) + (y - 1)^2 = (y - 1)(4ky + y + 4k - 1) > 0.$$
Do đó nếu $\Delta$ là số chính phương thì $\Delta = (2ky^2 - y)^2 \Rightarrow 4k^2 y^4 - 4ky^3 + 4k = 4k^2 y^4 - 4ky^3 + y^2 \Rightarrow 4k = y^2 \Rightarrow y = 2a$ và $k = a^2$ là số chính phương.

**Nhận xét.** Bài này tương tự bài T9/THCS trong THTT số 329 (11.2004). Các bạn có lời giải tốt đến từ Bắc Ninh, Nam Định, Thanh Hóa. — **VIỆT HẢI**

---

### Bài T4/332

*Giải phương trình $\sqrt{x - \sqrt{x - \sqrt{x - \sqrt{x - 5}}}} = 5 \quad (1)$.*

**Lời giải.** Điều kiện $x \ge 5$. Đặt $\sqrt{x - \sqrt{x - 5}} = t$ ($x \ge t \ge 0$) thì (1) trở thành $\sqrt{x - \sqrt{x - t}} = 5$.
- Nếu $t < 5 \Rightarrow x - t > x - 5 \ge 0 \Rightarrow \sqrt{x - t} > \sqrt{x - 5} \Rightarrow x - \sqrt{x - t} < x - \sqrt{x - 5} \Rightarrow \sqrt{x - \sqrt{x - t}} < \sqrt{x - \sqrt{x - 5}}$ hay $5 < t$, vô lí.
- Nếu $t > 5 \Rightarrow 0 \le x - t < x - 5 \Rightarrow \sqrt{x - \sqrt{x - t}} > \sqrt{x - \sqrt{x - 5}}$ hay $5 > t$, vô lí.

Vậy $t = 5$, do đó $\sqrt{x - \sqrt{x - 5}} = 5 \Leftrightarrow x - 25 = \sqrt{x - 5} \Leftrightarrow \begin{cases} x \ge 25 \\ x^2 - 51x + 630 = 0 \end{cases} \Leftrightarrow x = 30$.

**Nhận xét.** Bạn *Trịnh Hùng Linh* (9C, THCS Lê Thánh Tông, Thanh Hóa) tổng quát hóa: phương trình $\sqrt{x - \sqrt{x - \dots - \sqrt{x - m}}} = m$ ($n$ dấu căn, $m > 1$) có nghiệm duy nhất $x = m^2 + m$. Lưu ý với $m \le 1$ khẳng định nghiệm duy nhất không còn đúng (ví dụ $m = 1$ có hai nghiệm $x = 1, x = 2$). Các bạn có lời giải tốt đến từ Bắc Ninh, Vĩnh Phúc, Ninh Bình, Thanh Hóa, Hà Tĩnh, Bình Định. — **TRẦN HỮU NAM**

---

### Bài T5/332

*Chứng minh rằng $\sqrt{a} + \sqrt[3]{a} + \sqrt[6]{a} \le a + 2$, trong đó $a$ là số thực không âm.*

**Lời giải.** Đặt $u = \sqrt[6]{a}$, ta có $u \ge 0$ và bất đẳng thức cần chứng minh tương đương với $u^3 + u^2 + u \le u^6 + 2$ hay $A = u^6 - u^3 - u^2 - u + 2 \ge 0$. Ta có:
$$A = (u^6 - 2u^3 + 1) + u(u^2 - 2u + 1) + (u^2 - 2u + 1) = (u^3 - 1)^2 + u(u - 1)^2 + (u - 1)^2 \ge 0.$$
Đẳng thức xảy ra khi $u = 1 \Leftrightarrow a = 1$.

**Nhận xét.** Tòa soạn nhận được trên 200 lời giải đúng; đa số dùng bất đẳng thức Cô-si. Các bạn có lời giải ngắn gọn đến từ Nam Định, Tuyên Quang, Quảng Trị, Quảng Ngãi, Hưng Yên, Hà Tĩnh, Nghệ An, Hà Nội, Hải Dương, TP Hồ Chí Minh, Gia Lai, Hà Tây, Bắc Ninh, Quảng Bình, Khánh Hòa, Vĩnh Phúc, Phú Thọ, Thanh Hóa. — **PHAN DOÃN THOẠI**

---

### Bài T6/332

*Cho tam giác $ABC$ có $\widehat{A} \ge \widehat{B} \ge \widehat{C}$. Gọi $h_a, h_b, h_c$ lần lượt là chiều cao xuất phát từ đỉnh $A, B, C$ của $\triangle ABC$. Chứng minh rằng:*
$$\frac{h_a^2}{h_b^2} + \frac{h_b^2}{h_c^2} + \frac{h_c^2}{h_a^2} \ge \frac{h_a}{h_b} + \frac{h_b}{h_c} + \frac{h_c}{h_a}.$$

**Lời giải.** *(Của nhiều bạn)* Áp dụng BĐT Cô-si cho ba số dương:
$$\frac{h_a}{h_b} + \frac{h_b}{h_c} + \frac{h_c}{h_a} \ge 3\sqrt[3]{\frac{h_a}{h_b}\cdot\frac{h_b}{h_c}\cdot\frac{h_c}{h_a}} = 3 \Rightarrow \frac{h_a}{h_b} + \frac{h_b}{h_c} + \frac{h_c}{h_a} - 3 \ge 0. \tag{1}$$
Mặt khác $\left(\dfrac{h_a}{h_b} - 1\right)^2 \ge 0$, $\left(\dfrac{h_b}{h_c} - 1\right)^2 \ge 0$, $\left(\dfrac{h_c}{h_a} - 1\right)^2 \ge 0$. Cộng từng vế bốn bất đẳng thức trên ta thu được:
$$\frac{h_a^2}{h_b^2} + \frac{h_b^2}{h_c^2} + \frac{h_c^2}{h_a^2} \ge \frac{h_a}{h_b} + \frac{h_b}{h_c} + \frac{h_c}{h_a}.$$
Đẳng thức xảy ra khi và chỉ khi $h_a = h_b = h_c$ hay $\triangle ABC$ đều.

**Nhận xét.** Giả thiết $\widehat{A} \ge \widehat{B} \ge \widehat{C}$ là thừa. Bạn *Nguyễn Tiến Thanh* (9C, THCS Nguyễn Quang Bích, Phú Thọ) chứng minh tổng quát $\sum_{i=1}^n \left(\frac{a_i}{a_{i+1}}\right)^k \ge \sum_{i=1}^n \frac{a_i}{a_{i+1}}$ ($k \ge 1$). Các bạn có lời giải tốt đến từ Hà Nội, Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hà Tây, Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Đăk Lăk, Gia Lai, TP Hồ Chí Minh. — **HỒ QUANG VINH**

---

### Bài T7/332

*Cho hình bình hành $ABCD$ với $AB < BC$. Phân giác góc $BAD$ cắt $BC$ tại điểm $E$. Hai đường trung trực của $BD$ và $CE$ cắt nhau tại điểm $O$. Đường thẳng qua $C$ song song với $BD$ cắt đường tròn tâm $O$ bán kính $OC$ tại $F$. Tính góc $AFC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/giai-t7-332-hinh-binh-hanh.svg' | relative_url }}" alt="Hình minh họa bài T7/332">
</figure>

**Lời giải.** $AC$ cắt $BD$ tại $I$. Gọi $K$ là giao của $IO$ và $CF$. Do $FC \parallel BD$ nên $OI \perp FC$, suy ra $KC = KF$. Mà $I$ là trung điểm của $AC$ (cũng là trung điểm $BD$). Vậy $IK$ là đường trung bình của $\triangle ACF$ hay $IK \parallel AF$. Từ đó $\widehat{AFC} = 90^\circ$.

**Nhận xét.** Trong bài toán trên $E$ có thể là điểm tùy ý khác $C$ trên đường thẳng $BC$, và kết quả vẫn đúng khi $O$ là điểm bất kì trên đường trung trực của $BD$. Các bạn giải tốt bài này đến từ Điện Biên, Hưng Yên, Hải Dương, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Thừa Thiên – Huế. — **VŨ KIM THỦY**

---

### Bài T8/332

*Chứng minh rằng đa thức $P(x) = x^4 - 2003x^3 + (2004 + a)x^2 - 2005x + a$, với $a$ là tham số nguyên, có nhiều nhất là một nghiệm nguyên và không có nghiệm bội (bội lớn hơn $1$).*

**Lời giải.** *(Của bạn Nguyễn Tường Huân, 11, THPT chuyên Lê Quý Đôn, Đà Nẵng)*

- Nếu $x_0$ là nghiệm nguyên của $P(x)$ thì $x_0$ chẵn. Thật vậy, $0 = P(x_0) = x_0^3(x_0 - 2003) + 2004x_0^2 + (x_0^2 + 1)a - 2005x_0$. Nếu $x_0$ lẻ thì vế phải lẻ, vô lí.
- Giả sử $P(x)$ có hai nghiệm nguyên $x_1 \ne x_2$. Khi đó:
$$0 = \frac{P(x_1) - P(x_2)}{x_1 - x_2} = (x_1^3 + x_1^2 x_2 + x_1 x_2^2 + x_2^3) - 2003(x_1^2 + x_1 x_2 + x_2^2) + (2004 + a)(x_1 + x_2) - 2005.$$
Do $x_1, x_2$ chẵn nên vế phải là số lẻ, mâu thuẫn.
- Giả sử $x_0$ là nghiệm bội. Khi đó $0 = P'(x_0) = 4x_0^3 - 6009x_0^2 + 2(2004 + a)x_0 - 2005$. Vì $x_0$ chẵn nên vế phải là số lẻ, mâu thuẫn. Bài toán được giải xong.

**Nhận xét.** Rất nhiều bạn tham gia và đều giải đúng, tiêu biểu đến từ TP Hồ Chí Minh, Cần Thơ, Thừa Thiên – Huế, Hà Tây, Hưng Yên, Bình Định, Quảng Ngãi, Hà Tĩnh, Nghệ An, Vĩnh Long. — **ĐẶNG HÙNG THẮNG**

---

### Bài T9/332

*Chứng minh rằng $(x^2 + 3)(y^2 + 3)(z^2 + 3) \ge \dfrac{4}{27}(3xy + 3yz + 3zx + xyz)^2 \quad (1)$ trong đó $x, y, z$ là các số thực.*

**Lời giải.** *(Của Lê Công Truyền, 11A1, THPT chuyên Vĩnh Phúc và một số bạn khác)*

Viết BĐT (1) dưới dạng:
$$27(x^2y^2z^2 + 3(x^2y^2 + y^2z^2 + z^2x^2) + 9(x^2 + y^2 + z^2) + 27) \ge 4(9(xy + yz + zx)^2 + 6xyz(xy + yz + zx) + x^2y^2z^2)$$
Đặt $a = x + y + z$, $b = xy + yz + zx$, $c = xyz$, BĐT trở thành:
$$243a^2 + 45b^2 + 23c^2 - 24bc - 162ca - 486b + 27^2 \ge 0$$
$$\Leftrightarrow 11(3a - c)^2 + 12(b - c)^2 + (b - 27)^2 + 144(a^2 - 3b) + 32(b^2 - 3ca) \ge 0. \tag{4}$$
Vì $a^2 - 3b = \frac{1}{2}[(x-y)^2 + (y-z)^2 + (z-x)^2] \ge 0$ và $b^2 - 3ca = \frac{1}{2}[(xy-yz)^2 + (yz-zx)^2 + (zx-xy)^2] \ge 0$ nên (4) đúng. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 3$.

**Nhận xét.** Một số bạn chuyển (1) về dạng $(a^2 + 3)(b^2 + 3)(c^2 + 3) \ge 4(a + b + c + 1)^2$ với $a = 3/x, b = 3/y, c = 3/z$, hoặc giải bằng lượng giác. Các bạn giải đúng tiêu biểu đến từ Đà Nẵng, Nghệ An, Hải Dương, Hà Tây, Thanh Hóa. — **NGUYỄN VĂN MẬU**

---

### Bài T10/332

*Tìm tất cả các hàm số $f(x)$ xác định trên khoảng $(0, +\infty)$, có đạo hàm tại $x = 1$ và thỏa mãn điều kiện $f(xy) = \sqrt{x}f(y) + \sqrt{y}f(x)$ với mọi số thực dương $x, y$.*

**Lời giải.** Trước hết chứng minh **Bổ đề:** Nếu $\varphi: \mathbb{R} \to \mathbb{R}$ liên tục tại một điểm $x_0$ và cộng tính ($\varphi(x + y) = \varphi(x) + \varphi(y)$) thì $\varphi(x) = ax$ với $a = \varphi(1)$.
*Chứng minh bổ đề:* Với mọi $r \in \mathbb{Q}$ ta có $\varphi(r) = ar$. Với mọi $x \in \mathbb{R}$, lấy dãy hữu tỉ $r_n \to x$, khi đó $x - r_n + x_0 \to x_0$ nên $\varphi(x - r_n + x_0) \to \varphi(x_0)$. Mặt khác $\varphi(x - r_n + x_0) = \varphi(x) - ar_n + \varphi(x_0) \to \varphi(x) - ax + \varphi(x_0)$, suy ra $\varphi(x) = ax$.

Áp dụng: Đặt $g(x) = \dfrac{f(x)}{\sqrt{x}}$ và $\varphi(x) = g(e^x)$. Khi đó:
$$g(xy) = g(x) + g(y)\; \forall x, y > 0 \Leftrightarrow \varphi(u + v) = \varphi(u) + \varphi(v)\; \forall u, v \in \mathbb{R}.$$
Vì $f(x)$ khả vi tại $x = 1 \Rightarrow f(x)$ liên tục tại $x = 1 \Rightarrow \varphi(x)$ liên tục tại $x = 0$. Theo bổ đề, $\varphi(x) = ax$ ($a \in \mathbb{R}$) $\Leftrightarrow g(x) = a\ln x \Leftrightarrow f(x) = a\sqrt{x}\ln x$. Thử lại thấy thỏa mãn.

**Nhận xét.** Bài toán phương trình hàm cơ bản, đơn giản; nhiều bạn lớp 10 có lời giải tốt đến từ Vĩnh Phúc, Hải Dương, Nam Định, Thanh Hóa. — **NGUYỄN MINH ĐỨC**

---

### Bài T11/332

*Cho đa giác đều $n$ cạnh $A_1 A_2 \dots A_n$ nội tiếp đường tròn có bán kính bằng $1$. Lấy điểm $M$ trên cung nhỏ $\widehat{A_1 A_n}$. Chứng minh rằng:*
1. $MA_1 + MA_3 + \dots + MA_{n-2} + MA_n < \dfrac{n}{\sqrt{2}}$ nếu $n$ lẻ.
2. $MA_1 + MA_3 + \dots + MA_{n-3} + MA_{n-1} \le \dfrac{n}{\sqrt{2}}$ nếu $n$ chẵn. Đẳng thức xảy ra khi nào?

**Lời giải.** *(Của bạn Phạm Khắc Thanh, 10B1, THPT Triệu Sơn I, Thanh Hóa)*

- **Bổ đề 1.** Đa giác đều $A_1 A_2 \dots A_{2m+1}$ nội tiếp $(O)$, $M \in \widehat{A_1 A_{2m+1}}$ nhỏ thì $\sum_{k=1}^{m+1} MA_{2k-1} = \sum_{k=1}^{m} MA_{2k}$.
  *(Chứng minh: $OM^2 = OA_i^2 = (\overrightarrow{OM} + \overrightarrow{MA_i})^2 \Rightarrow MA_i + 2\overrightarrow{OM}\cdot\dfrac{\overrightarrow{MA_i}}{MA_i} = 0$, kết hợp $\sum_{k=1}^{m+1}\dfrac{\overrightarrow{MA_{2k-1}}}{MA_{2k-1}} - \sum_{k=1}^{m}\dfrac{\overrightarrow{MA_{2k}}}{MA_{2k}} = \vec{0}$.)*
- **Bổ đề 2.** Đa giác đều $A_1 \dots A_n$ nội tiếp $(O, R)$, $M \in (O)$ thì $\sum_{k=1}^{n} MA_k^2 = 2nR^2$.
  *(Chứng minh: $\sum (\overrightarrow{MO} + \overrightarrow{OA_k})^2 = 2nR^2 + 2\overrightarrow{MO}\cdot\sum \overrightarrow{OA_k} = 2nR^2$.)*

Áp dụng với $R = 1$:
- a) Với $n$ lẻ: $2(MA_1 + MA_3 + \dots + MA_n) = \sum_{k=1}^{n} MA_k \le \sqrt{n\sum_{k=1}^{n} MA_k^2} = \sqrt{2}n \Rightarrow MA_1 + MA_3 + \dots + MA_n \le \dfrac{n}{\sqrt{2}}$. Dễ thấy đẳng thức không xảy ra (do các $MA_k$ không thể cùng bằng nhau), nên dấu $<$ đúng.
- b) Với $n$ chẵn: $A_1 A_3 \dots A_{n-1}$ là đa giác đều $n/2$ cạnh, nên
$$MA_1 + MA_3 + \dots + MA_{n-1} \le \sqrt{\frac{n}{2}\left(MA_1^2 + MA_3^2 + \dots + MA_{n-1}^2\right)} = \sqrt{\frac{n}{2}\cdot 2\cdot\frac{n}{2}R^2} = \frac{n}{\sqrt{2}}.$$
Đẳng thức xảy ra $\Leftrightarrow n = 4$ và $M \equiv A_4$ (hoặc $MA_1 = MA_3$, với $M$ trên cung nhỏ $A_1 A_4$ thì $M$ là điểm chính giữa cung, khi $n=4$ hai đỉnh $A_1, A_3$ đối xứng qua tâm nên $M$ là điểm chính giữa cung $A_1 A_3$... tức $M \equiv A_4$).

**Nhận xét.** Khá nhiều bạn tham gia và đều cho lời giải đúng đến từ Khánh Hòa, Bà Rịa – Vũng Tàu, Hà Tĩnh, Hưng Yên, Nghệ An, Vĩnh Phúc, Cần Thơ. — **NGUYỄN MINH HÀ**

---

### Bài T12/332

*Gọi điểm $O$ là trọng tâm của tam giác đều $ABC$ và $d$ là đường thẳng vuông góc với mặt phẳng $(ABC)$ tại điểm $O$. Với mỗi điểm $S$ (khác $O$) trên $d$ ta có hình chóp $SABC$. Gọi $\alpha$ là góc giữa mặt bên và mặt đáy, $\beta$ là góc giữa hai mặt bên kề nhau. Chứng minh rằng đại lượng $F(\alpha, \beta) = \operatorname{tg}^2\alpha\left(3\operatorname{tg}^2\dfrac{\beta}{2} - 1\right)$ không phụ thuộc vào vị trí của điểm $S$ trên đường thẳng $d$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/giai-t12-332-hinh-chop.svg' | relative_url }}" alt="Hình chóp tam giác đều S.ABC Bài T12/332">
</figure>

**Lời giải.** *(Dựa theo Vũ Mạnh Tuấn, 12 Toán, THPT chuyên Hưng Yên)*

Gọi $D$ là trung điểm cạnh đáy $BC$ và $E$ là hình chiếu của $D$ trên cạnh bên $SA$. Vì $SABC$ là hình chóp tam giác đều nên $\text{mp}(SAD)$ là mặt phẳng trung trực của $BC$ và $(BCE) \perp SA$ tại $E$. Suy ra $BE = CE$, $\widehat{SDA} = \alpha$, $\widehat{BEC} = \beta$, $\widehat{BED} = \widehat{DEC} = \beta/2$. Đặt $\widehat{SAD} = \gamma$, ta có:
$$\operatorname{tg}\alpha = \frac{OS}{OD} = 2\frac{OS}{OA} = 2\operatorname{tg}\gamma, \qquad \operatorname{tg}\frac{\beta}{2} = \frac{DC}{DE} = \frac{BC}{2AD\sin\gamma} = \frac{1}{\sqrt{3}\sin\gamma}.$$
Khử $\gamma$ ta thu được:
$$F(\alpha, \beta) = \operatorname{tg}^2\alpha\left(3\operatorname{tg}^2\frac{\beta}{2} - 1\right) = 4\operatorname{tg}^2\gamma\left(\frac{1}{\sin^2\gamma} - 1\right) = 4 \quad (\text{không đổi}).$$

**Nhận xét.** Tổng quát cho hình chóp $n$-giác đều, bạn *Thời Thanh Tân* (Quảng Ngãi) thu được $F(\alpha, \beta) = \operatorname{tg}^2\alpha\left(\operatorname{tg}^2\frac{180^\circ}{n}\operatorname{tg}^2\frac{\beta}{2} - 1\right) = \sec^2\frac{180^\circ}{n}$, và hai bạn *Phạm Văn Dương* (Hải Dương), *Nguyễn Tuấn Hưng* (Hải Phòng) lập được hệ thức rất đẹp $\cos(\beta/2) = \sin\dfrac{180^\circ}{n}\sin\alpha$. Các bạn có lời giải gọn gàng khác đến từ Bắc Giang, Thanh Hóa, Nghệ An, Bà Rịa – Vũng Tàu. — **NGUYỄN ĐĂNG PHẤT**

---

### Bài L1/332

*Vòng tròn nặng $M$ được lồng vào một vành tròn $C$ bán kính $R$ đặt cố định nằm ngang và $M$ có vận tốc ban đầu $\vec{V}_0$ hướng theo tiếp tuyến của vành tròn. Cho hệ số ma sát giữa hai vật là $k$. Tìm quãng đường mà vòng đi được cho đến khi dừng hẳn. Áp dụng bằng số: $R = 0,3\text{ m}$, $V_0 = 2\text{ m/s}$, $k = 0,3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/giai-l1-332-vanh-tron.svg' | relative_url }}" alt="Phân tích lực tác dụng lên vòng M Bài L1/332">
</figure>

**Lời giải.** Tại thời điểm $t$, các lực tác dụng lên vòng là trọng lực $\vec{P}$, lực ma sát $\vec{F}_{ms}$ ngược chiều $\vec{v}$ và phản lực $\vec{N} = \vec{N}_1 + \vec{N}_2$ ($N_1 = mg$, $N_2 = \dfrac{mv^2}{R}$). Áp dụng định luật Newton:
$$m\frac{dv}{dt} = -F_{ms} = -k\sqrt{N_1^2 + N_2^2} = -km\sqrt{g^2 + \frac{v^4}{R^2}}.$$
Dùng $\dfrac{dv}{dt} = v\dfrac{dv}{ds}$, ta có $v\dfrac{dv}{ds} = -k\sqrt{g^2 + \dfrac{v^4}{R^2}} \Rightarrow \displaystyle\int_{v_0}^{0}\frac{d(v^2)}{\sqrt{g^2 R^2 + v^4}} = -\frac{2k}{R}\int_0^s ds$, suy ra:
$$s = \frac{R}{2k}\ln\left(\frac{v_0^2 + \sqrt{v_0^4 + g^2 R^2}}{gR}\right).$$
Thay số ta được $s \approx 0,55\text{ m}$.

**Nhận xét.** Các bạn có lời giải và đáp số đúng đến từ Quảng Ngãi, Vĩnh Phúc, Bắc Ninh, Thái Nguyên, Nghệ An, Hải Dương. — **MAI ANH**

---

### Bài L2/332

*Cho mạch điện như hình vẽ: Khóa $K$ đóng trong thời gian $T$ rồi ngắt.*
a) *Sau bao lâu kể từ khi ngắt $K$, dòng điện qua cuộn cảm đạt giá trị cực đại, biết giá trị cực đại đó gấp $2$ lần cường độ dòng điện lúc bắt đầu ngắt khóa $K$?*
b) *Vẽ đồ thị sự phụ thuộc cường độ dòng điện qua cuộn cảm theo thời gian. Lấy thời điểm $t = 0$ là lúc ngắt $K$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/giai-l2-332-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/332">
</figure>

**Lời giải.**
a) Trong thời gian $T$ ($K$ đóng), dòng điện qua cuộn cảm $L$ tăng tuyến tính và lúc ngắt $K$ đạt $I_0$, nên $E = \dfrac{I_0 L}{T} \quad (1)$. Lúc $t = 0$, $i_L = I_0$, điện tích tụ $q_0 = EC$, $u_{AB} > 0$ nên điốt $D$ đóng; trong mạch $LC$ xảy ra dao động điện từ với $\omega = \dfrac{1}{\sqrt{LC}}$:
$$q = Q_0\sin(\omega t + \varphi), \qquad i_L = -q' = -\omega Q_0\cos(\omega t + \varphi)$$
với $\omega Q_0 = 2I_0$. Tại $t = 0$: $q = Q_0\sin\varphi = EC > 0$ và $i_L = I_0 = -2I_0\cos\varphi \Rightarrow \varphi = \dfrac{2\pi}{3} \quad (2)$.
Mặt khác lúc $i_L$ đạt cực đại: $i_{L\max} = 2I_0 = -2I_0\cos\left(\omega t_1 + \dfrac{2\pi}{3}\right) \Rightarrow \omega t_1 + \dfrac{2\pi}{3} = \pi \Rightarrow t_1 = \dfrac{\pi}{3\omega} = \dfrac{\pi}{3}\sqrt{LC} \quad (3)$.
Từ (1) và (3) (với $Q_0\sin\frac{2\pi}{3} = EC \Rightarrow \frac{2I_0}{\omega}\frac{\sqrt{3}}{2} = \frac{I_0 L}{T}C \Rightarrow \sqrt{LC} = \sqrt{3}T$) tìm được $t_1 = \dfrac{\pi\sqrt{3}}{3}T$.

b) Khi $t \ge \dfrac{\pi\sqrt{3}}{3}T$ thì $q = 0, u_{AB} = 0$: điốt mở, dòng điện có trị số không đổi $2I_0$ chạy qua điốt và cuộn cảm. Đồ thị $i_L(t)$ có dạng như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/giai-l2-332-do-thi.svg' | relative_url }}" alt="Đồ thị cường độ dòng điện i_L(t) theo thời gian">
</figure>

**Nhận xét.** Các bạn có lời giải và đáp số đúng đến từ Bắc Ninh, Vĩnh Phúc, Phú Thọ, Bắc Giang, Hải Phòng, Thái Nguyên, Tiền Giang, Hải Dương, Quảng Ngãi, Hà Tĩnh. — **MAI ANH**
