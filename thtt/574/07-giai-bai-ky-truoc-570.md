---
layout: thtt_article
title: "Giải bài kỳ trước (T1/570 – T12/570, L1/570 – L2/570)"
slug: "07-giai-bai-ky-truoc-570"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 574
month: 4
year: 2025
magazine_pages: "24–32"
lang: vi
permalink: /thtt/574/07-giai-bai-ky-truoc-570/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/570
*Hãy tìm những năm của thế kỷ 21 mà có thể biểu diễn được dưới dạng $2^a - 3 \cdot 2^b$ trong đó $a, b$ là các số tự nhiên (chẳng hạn $2024 = 2^{11} - 3 \cdot 2^3$).*

**Lời giải.** Thế kỉ 21 bắt đầu từ năm $2001$ đến hết năm $2100$ nên cần có:
$$2001 \le 2^a - 3 \cdot 2^b \le 2100 \quad (1).$$
Từ (1) do $3 \cdot 2^b > 0$ nên $2^a \ge 2001 > 1024 = 2^{10}$, do đó $a \ge 11$ (2).

Từ (1) có $2^a \ge 3 \cdot 2^b > 2 \cdot 2^b$ nên $2^a > 2^{b+1}$, do đó $a \ge b + 2$, hay là $b \le a - 2$.

Từ (1) có $2^a \le 2100 + 3 \cdot 2^b \le 2100 + 3 \cdot 2^{a-2}$, hay là $4 \cdot 2^{a-2} \le 2100 + 3 \cdot 2^{a-2}$, nên $2^{a-2} \le 2100 < 2^{12}$, do đó $a < 14$, suy ra $a \le 13$. Kết hợp với (2) ta có:
$$11 \le a \le 13.$$

- Xét $a = 11$ và $2^{11} = 2048$, từ (1) có:
  $$2001 \le 2^{11} - 3 \cdot 2^b \le 2100 \text{ hay } 3 \cdot 2^b \le 47 < 48 \text{ nên } 2^b < 16, \text{ tức là } b \le 3.$$
  Với $b$ bằng $0; 1; 2; 3$ có bốn năm tương ứng là:
  $$2^{11} - 3 \cdot 2^0 = 2045; \quad 2^{11} - 3 \cdot 2^1 = 2042; \quad 2^{11} - 3 \cdot 2^2 = 2036; \quad 2^{11} - 3 \cdot 2^3 = 2024.$$
- Xét $a = 12$ và $2^{12} = 4096$, từ (1) có:
  $$2001 \le 2^{12} - 3 \cdot 2^b \le 2100, \text{ hay là } 1800 < 1996 \le 3 \cdot 2^b \le 2095 < 2100$$
  nên $600 < 2^b \le 700$, không có số nguyên $b$ thỏa mãn.
- Xét $a = 13$, từ (1) có $2001 \le 2^{13} - 3 \cdot 2^b \le 2100$, hay là $6090 < 6092 \le 3 \cdot 2^b \le 6191 < 6210$ nên $2030 < 2^b \le 2070$ nên $b = 11$, có một năm là:
  $$2^{13} - 3 \cdot 2^{11} = 2^{11} = 2048.$$

Các năm tìm được là $2024; 2036; 2042; 2045; 2048$.

*Nhận xét.* Một số bạn cho kết quả đúng nhưng không lập luận chặn giá trị của số mũ $a$ nên chưa khẳng định được hết nghiệm. Có 4 bạn học sinh THCS đến từ Hà Nội và Quảng Ngãi gửi lời giải đúng. *(Nguyễn Việt Hải)*

---

### Bài T2/570
*Tìm hai số hữu tỷ dương $x, y$ thỏa mãn đẳng thức:*
$$(x + 1)^2 + (y + 1)^2 = 2025 + 2(x + y).$$

**Lời giải.** Vì $x$ và $y$ là hai số hữu tỉ dương nên giả sử $x = \dfrac{a}{b}; y = \dfrac{c}{d}$ (với $a, b, c, d \in \mathbb{N}^*$, $(a, b) = 1; (c, d) = 1$). Sử dụng các tính chất quen thuộc để biến đổi đẳng thức đã cho như sau:
$$\begin{aligned}
(x + 1)^2 + (y + 1)^2 = 2025 + 2(x + y) &\Leftrightarrow x^2 + 2x + 1 + y^2 + 2y + 1 = 2025 + 2x + 2y \\
&\Leftrightarrow x^2 + y^2 = 2023 \Leftrightarrow \left(\frac{a}{b}\right)^2 + \left(\frac{c}{d}\right)^2 = 2023 \\
&\Leftrightarrow a^2d^2 + b^2c^2 = 2023b^2d^2 \quad (1).
\end{aligned}$$
Từ (1) suy ra:
$$\begin{cases} a^2d^2 + b^2c^2 \vdots b^2 \\ a^2d^2 + b^2c^2 \vdots d^2 \end{cases} \Rightarrow \begin{cases} a^2d^2 \vdots b^2 \\ b^2c^2 \vdots d^2 \end{cases} \Rightarrow \begin{cases} d^2 \vdots b^2 \\ b^2 \vdots d^2 \end{cases} \quad (\text{do } (a^2, b^2) = 1; (c^2, d^2) = 1).$$
Vì $b^2 \vdots d^2$ và $d^2 \vdots b^2$ nên $b = d$, kết hợp với (1) ta suy ra: $a^2 + c^2 = 7 \cdot 17^2 \cdot b^2$ (2).

Từ (2) suy ra: $(a^2 + c^2) \vdots 7$ (3).

Do một số chính phương khi chia cho $7$ chỉ nhận một trong các số dư là $0, 1, 2, 4$ nên để (3) xảy ra ta phải có $a^2 \vdots 7$ và $c^2 \vdots 7$. Từ đây, kết hợp $7$ là một số nguyên tố nên suy ra $a \vdots 7$ và $c \vdots 7$, dẫn đến $b \vdots 7$, trái với giả thiết $(a, b) = 1$.

Vậy không tồn tại hai số hữu tỉ dương $x$ và $y$ sao cho $(x + 1)^2 + (y + 1)^2 = 2025 + 2(x + y)$.

*Nhận xét.* Cách giải trên tương tự lời giải của bạn học sinh lớp 7 ở Vĩnh Phúc; ngoài ra còn có lời giải ngắn gọn xét tính chẵn lẻ của bạn ở Nam Định. *(Trần Thị Kim Thanh)*

---

### Bài T3/570
*Chứng minh rằng:*
$$1 \cdot 2^{3^4} + 2 \cdot 3^{4^5} + 3 \cdot 4^{5^6} + 4 \cdot 5^{6^7}$$
*chia hết cho $11$.*

**Lời giải.** Ta có: $2^{10} = 1024 \equiv 1 \pmod{11}$.
Nên $2^{3^4} = 2^{80 + 1} = 2 \cdot (2^{10})^8 \equiv 2 \pmod{11}$ (1).

Lại có: $3^5 = 243 \equiv 1 \pmod{11}$; $81 \equiv 4 \pmod{11}$ nên
$$3^{4^5} = 3^{1024} = 3^{5 \cdot 204 + 4} = 81 \cdot (3^5)^{204} \equiv 4 \pmod{11} \quad (2).$$

Ta có $4^5 = 1024 \equiv 1 \pmod{11}$ nên
$$4^{5^6} = (4^5)^{5^5} \equiv 1 \pmod{11} \quad (3).$$

Lại có $5^5 = 3125 \equiv 1 \pmod{11}$, $6^7 \equiv 1 \pmod{5}$ nên có thể đặt $6^7 = 5a + 1$ ($a \in \mathbb{N}$). Do đó:
$$5^{6^7} = 5^{5a + 1} = 5 \cdot (5^5)^a \equiv 5 \pmod{11} \quad (4).$$

Từ (1), (2), (3), (4) suy ra:
$$1 \cdot 2^{3^4} + 2 \cdot 3^{4^5} + 3 \cdot 4^{5^6} + 4 \cdot 5^{6^7} \equiv 1 \cdot 2 + 2 \cdot 4 + 3 \cdot 1 + 4 \cdot 5 \equiv 33 \equiv 0 \pmod{11}.$$
Vậy $1 \cdot 2^{3^4} + 2 \cdot 3^{4^5} + 3 \cdot 4^{5^6} + 4 \cdot 5^{6^7}$ chia hết cho $11$. Bài toán được chứng minh.

*Nhận xét.* Bài toán chủ yếu vận dụng đồng dư theo mô-đun $11$ và định lý Fermat nhỏ ($a^{p-1} \equiv 1 \pmod p$ với $p$ nguyên tố, $a \not\vdots p$). Có 8 bạn học sinh từ Hà Nội, Nghệ An và TP. Graz (Cộng hòa Áo) gửi bài giải tốt. *(Nguyễn Anh Dũng)*

---

### Bài T4/570
*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$. Các đường cao $AD$ và $CE$ của tam giác cắt nhau tại $H$. Gọi $M$ là trung điểm của $BC$. Tia $MH$ cắt đường tròn $(O)$ ở $I$. Đường tròn ngoại tiếp tam giác $BME$ cắt $AM$ ở $N$. Chứng minh $\dfrac{AI}{MI} \cdot \dfrac{AD}{MD} = \dfrac{AN}{MN}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/570">
</figure>

Do tứ giác $BMNE$ nội tiếp nên $AE \cdot AB = AN \cdot AM$.
Do tứ giác $BDHE$ nội tiếp nên $AE \cdot AB = AH \cdot AD$.
Suy ra: $AN \cdot AM = AH \cdot AD$ (1).

Từ đó ta có tứ giác $DHNM$ nội tiếp, nên $\widehat{HNM} = \widehat{HDM} = 90^\circ$.

Mặt khác, kẻ đường kính $AA'$ của đường tròn $(O)$, ta có $BHCA'$ là hình bình hành, nên $A', M, H$ thẳng hàng. Do đó $A', M, H, I$ thẳng hàng.

Từ đó, do tứ giác $AIHN$ nội tiếp ta có:
$$MH \cdot MI = MN \cdot MA \quad (2).$$

Từ (1) và (2) ta có: $\dfrac{AH \cdot AD}{MH \cdot MI} = \dfrac{AN}{MN}$ (3).

Mặt khác: $\triangle AHI \sim \triangle MHD$ (g.g) $\Rightarrow \dfrac{AH}{MH} = \dfrac{AI}{MD}$ (4).

Từ (3) và (4) suy ra: $\dfrac{AI}{MI} \cdot \dfrac{AD}{MD} = \dfrac{AN}{MN}$.

*Nhận xét.* Công cụ chính để giải bài toán này là tính chất phương tích. Có 5 bạn học sinh từ Hải Phòng, Thanh Hóa, Nghệ An và Lâm Đồng có lời giải tốt. *(Nguyễn Thanh Hồng)*

---

### Bài T5/570
*Giải phương trình*
$$x + y + x\sqrt{1 - y^2} + y\sqrt{1 - x^2} = \frac{\sqrt{3}}{2} \quad (1).$$

**Lời giải.** ĐK: $-1 \le x, y \le 1$. Với mỗi $y \in [0; 1]$, xét hàm số:
$$f(x) = x + x\sqrt{1 - y^2} + y\sqrt{1 - x^2} + y - \frac{\sqrt{3}}{2}.$$
Ta có:
$$f(-1) = -1 - \sqrt{1 - y^2} + y - \frac{\sqrt{3}}{2} = -(1 - y) - \sqrt{1 - y^2} - \frac{\sqrt{3}}{2} \le -\frac{\sqrt{3}}{2} < 0.$$
$$f(1) = 1 + \sqrt{1 - y^2} + y - \frac{\sqrt{3}}{2} > 1 - \frac{\sqrt{3}}{2} > 0.$$
Do đó: $f(-1)f(1) < 0$. Vì hàm $f(x)$ liên tục trên $[-1; 1]$ nên theo tính chất của hàm số liên tục tồn tại ít nhất một số $x_0 \in (-1; 1)$ để $f(x_0) = 0$. Do vậy $(x_0; y)$ với $y$ tùy ý thuộc $[0; 1]$ đều là các nghiệm phương trình (1).

*Nhận xét.*
1) Tính chất của hàm số liên tục đã được sử dụng trong lời giải trên. Tuy nhiên lời giải chỉ khẳng định phương trình đã cho có vô số nghiệm thuộc $[-1; 1]$ mà chưa đưa ra công thức tường minh của nghiệm.
2) Nếu vế phải của phương trình ở đề bài là $\dfrac{3\sqrt{3}}{2}$, tức là:
$$x + y + x\sqrt{1 - y^2} + y\sqrt{1 - x^2} = \frac{3\sqrt{3}}{2} \quad (2),$$
thì nghiệm của PT(2) có thể xác định cụ thể như sau:
Áp dụng BĐT $2ab \le a^2 + b^2$, ta có:
$$x = \frac{1}{\sqrt{3}} \cdot 2x \cdot \frac{\sqrt{3}}{2} \le \frac{1}{\sqrt{3}}\left[x^2 + \left(\frac{\sqrt{3}}{2}\right)^2\right] = \frac{1}{\sqrt{3}}\left(x^2 + \frac{3}{4}\right);$$
$$y = \frac{1}{\sqrt{3}} \cdot 2y \cdot \frac{\sqrt{3}}{2} \le \frac{1}{\sqrt{3}}\left[y^2 + \left(\frac{\sqrt{3}}{2}\right)^2\right] = \frac{1}{\sqrt{3}}\left(y^2 + \frac{3}{4}\right);$$
$$x\sqrt{1 - y^2} = \frac{1}{\sqrt{3}} x\sqrt{3 - 3y^2} \le \frac{1}{\sqrt{3}}\left[\frac{x^2 + (\sqrt{3 - 3y^2})^2}{2}\right] = \frac{1}{2\sqrt{3}}(x^2 + 3 - 3y^2);$$
$$y\sqrt{1 - x^2} = \frac{1}{\sqrt{3}} y\sqrt{3 - 3x^2} \le \frac{1}{\sqrt{3}}\left[\frac{y^2 + (\sqrt{3 - 3x^2})^2}{2}\right] = \frac{1}{2\sqrt{3}}(y^2 + 3 - 3x^2).$$
Cộng theo vế các BĐT trên ta được:
$$\text{VT}(2) \le \frac{1}{\sqrt{3}}\left(x^2 + y^2 + \frac{3}{2} - x^2 - y^2 + 3\right) = \frac{3\sqrt{3}}{2}.$$
Dấu đẳng thức xảy ra khi
$$\begin{cases} x = y = \dfrac{\sqrt{3}}{2} \\ x = \sqrt{3 - 3y^2} \\ y = \sqrt{3 - 3x^2} \\ -1 \le x, y \le 1 \end{cases} \Leftrightarrow x = y = \frac{\sqrt{3}}{2}.$$
Vậy PT(2) có nghiệm duy nhất $(x; y) = \left(\dfrac{\sqrt{3}}{2}; \dfrac{\sqrt{3}}{2}\right)$. Một bạn học sinh THCS ở Hà Nội có lời giải đúng cho PT(2) này. *(Trần Hữu Nam)*

---

### Bài T6/570
*Tìm tất cả các số nguyên dương $x, y$ thỏa mãn phương trình*
$$x^3 + x = y^3 + y + xy + 2005 \quad (1).$$

**Lời giải.** Ta có:
$$(1) \Leftrightarrow (x - y)^3 + 3xy(x - y) + (x - y) - xy = 2005 \quad (2).$$
Từ đây suy ra $x > y \ge 1$. Hơn nữa, nếu $x - y \ge 12$ thì $x \ge 13$ và $y \ge 1$. Khi ấy:
$$\text{VT}(2) = (x - y)(x^2 + y^2 + 1) + (x - y - 1)xy \ge 12(13^2 + 1^2 + 1) + 11 \cdot 13 \cdot 1 = 2195 > 2005.$$
Vậy chỉ cần xét $1 \le x - y \le 11$. Biến đổi (2) thành:
$$27(x - y)^3 - 1 + 27xy(3x - 3y - 1) + 9(3x - 3y - 1) = 2005 \cdot 27 - 1 - 9 = 54125 \quad (3).$$
Vì $\text{VT}(3)$ chia hết cho $3x - 3y - 1$ nên $\text{VP}(3) = 54125$ cũng chia hết cho $3x - 3y - 1$ hay $3x - 3y - 1$ là ước của $54125 = 5^3 \cdot 433$, tức là $3x - 3y - 1$ chỉ có thể bằng $5, 25, 75, 125, \dots$

Mà $3x - 3y - 1 \equiv 2 \pmod 3$ nên $3x - 3y - 1$ chỉ có thể bằng $5, 125, \dots$

Mặt khác, $1 \le x - y \le 11$ nên $2 \le 3x - 3y - 1 \le 32$. Do đó $3x - 3y - 1 = 5$ hay $x - y = 2$. Khi đó (2) trở thành:
$$2^3 + 3(y + 2)y \cdot 2 + 2 - (y + 2)y = 2005 \Leftrightarrow 5y^2 + 10y + 10 = 2005 \Leftrightarrow y^2 + 2y - 399 = 0.$$
Do $y$ nguyên dương nên $y = 19$ và $x = 21$.

**Đáp số:** $x = 21; y = 19$.

*Nhận xét.* Có hơn 20 bạn đọc trên cả nước (Hưng Yên, Kiên Giang, Long An, Lâm Đồng, Nghệ An, Phú Thọ, Quảng Bình, Sóc Trăng, Thái Bình, TP. Hồ Chí Minh, Hà Nội) gửi bài có lời giải tốt. *(Tạ Duy Phượng)*

---

### Bài T7/570
*Giải hệ phương trình*
$$\begin{cases} 6x^2y + 2y^3 + 35 = 0 \\ 5x^2 + 5y^2 + 2xy + 5x + 13y = 0 \end{cases}.$$

**Lời giải.**

*Cách 1.* Nhân hai vế của phương trình thứ hai với $3$, rồi cộng theo vế với phương trình thứ nhất ta được:
$$\begin{aligned}
&6x^2y + 2y^3 + 35 + 15x^2 + 15y^2 + 6xy + 15x + 39y = 0 \\
&\Leftrightarrow 3x^2(2y + 5) + 3x(2y + 5) + y^2(2y + 5) + 5y(2y + 5) + 7(2y + 5) = 0 \\
&\Leftrightarrow (2y + 5)(3x^2 + 3x + y^2 + 5y + 7) = 0 \\
&\Leftrightarrow (2y + 5)\left[3\left(x + \frac{1}{2}\right)^2 + \left(y + \frac{5}{2}\right)^2\right] = 0.
\end{aligned}$$
Xảy ra hai trường hợp:
a) $2y + 5 = 0 \Leftrightarrow y = -\dfrac{5}{2}$. Thay vào phương trình thứ nhất của hệ, ta được:
$$-15x^2 - \frac{125}{4} + 35 = 0 \Leftrightarrow x^2 = \frac{1}{4} \Leftrightarrow x = \frac{1}{2} \text{ hoặc } x = -\frac{1}{2}.$$
b) $3\left(x + \dfrac{1}{2}\right)^2 + \left(y + \dfrac{5}{2}\right)^2 = 0 \Leftrightarrow x + \dfrac{1}{2} = y + \dfrac{5}{2} = 0 \Leftrightarrow x = -\dfrac{1}{2}; y = -\dfrac{5}{2}$.

Vậy hệ phương trình có hai nghiệm $(x; y)$ là: $\left(\dfrac{1}{2}; -\dfrac{5}{2}\right), \left(-\dfrac{1}{2}; -\dfrac{5}{2}\right)$.

*Cách 2.* Ta có:
$$\begin{cases} 6x^2y + 2y^3 + 35 = 0 \\ 5x^2 + 5y^2 + 2xy + 5x + 13y = 0 \end{cases} \Leftrightarrow \begin{cases} (x + y)^3 - (x - y)^3 + 35 = 0 \\ 3(x + y)^2 + 2(x - y)^2 + 9(x + y) - 4(x - y) = 0 \end{cases}.$$
Đặt $u = x + y; v = x - y$, ta nhận được hệ phương trình:
$$\begin{cases} u^3 - v^3 + 35 = 0 & (*) \\ 3u^2 + 2v^2 + 9u - 4v = 0 \end{cases}.$$
Từ đó suy ra:
$$u^3 - v^3 + 35 + 3(3u^2 + 2v^2 + 9u - 4v) = 0 \Leftrightarrow (u + 3)^3 - (v - 2)^3 = 0 \Leftrightarrow u + 3 = v - 2 \Leftrightarrow v = u + 5.$$
Thay vào phương trình $(*)$, ta được:
$$u^3 - (u + 5)^3 + 35 = 0 \Leftrightarrow u^2 + 5u + 6 = 0 \Leftrightarrow u = -2 \text{ hoặc } u = -3.$$
- Với $u = -2$ thì $v = 3$. Do đó $x + y = -2; x - y = 3$. Từ đó tìm được $x = \dfrac{1}{2}; y = -\dfrac{5}{2}$.
- Với $u = -3$ thì $v = 2$. Do đó $x + y = -3; x - y = 2$. Từ đó tìm được $x = -\dfrac{1}{2}; y = -\dfrac{5}{2}$.

*Nhận xét.* Bài này có nhiều bạn tham gia gửi bài theo một trong hai cách trên; 18 bạn học sinh từ nhiều tỉnh, thành phố có lời giải tốt, chặt chẽ và ngắn gọn. *(Phạm Thị Bạch Ngọc)*

---

### Bài T8/570
*Cho tam giác $ABC$ nội tiếp đường tròn có bán kính bằng $1$ và có trọng tâm $G$. Chứng minh*
$$\frac{AB}{GC} + \frac{BC}{GA} + \frac{CA}{GB} \ge AB + BC + CA.$$

**Lời giải.** Kí hiệu $a, b, c$ tương ứng là độ dài các cạnh $BC, CA, AB$; còn $m_a, m_b, m_c$ tương ứng là độ dài các đường trung tuyến kẻ từ $A, B, C$.

Ta có: $m_a^2 = \dfrac{2(b^2 + c^2) - a^2}{4}$ nên áp dụng bất đẳng thức Cauchy ta có:
$$2(a^2 + b^2 + c^2) = 4m_a^2 + 3a^2 \ge 4\sqrt{3}a \cdot m_a.$$
Suy ra: $am_a \le \dfrac{a^2 + b^2 + c^2}{2\sqrt{3}}$.
Chứng minh tương tự, ta có:
$$bm_b \le \frac{a^2 + b^2 + c^2}{2\sqrt{3}}, \quad cm_c \le \frac{a^2 + b^2 + c^2}{2\sqrt{3}}.$$
Từ đó:
$$\frac{a}{m_a} + \frac{b}{m_b} + \frac{c}{m_c} = \frac{a^2}{am_a} + \frac{b^2}{bm_b} + \frac{c^2}{cm_c} \ge \frac{a^2 + b^2 + c^2}{\dfrac{a^2 + b^2 + c^2}{2\sqrt{3}}} = 2\sqrt{3}.$$
Chú ý là $GA = \dfrac{2}{3}m_a, GB = \dfrac{2}{3}m_b, GC = \dfrac{2}{3}m_c$ nên bất đẳng thức trên cho ta:
$$\frac{BC}{GA} + \frac{CA}{GB} + \frac{AB}{GC} \ge 3\sqrt{3}.$$
Mặt khác theo định lý hàm số sin thì
$$AB + BC + CA = 2R(\sin A + \sin B + \sin C) = 2(\sin A + \sin B + \sin C).$$
Áp dụng bất đẳng thức quen thuộc $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$, ta suy ra: $AB + BC + CA \le 3\sqrt{3}$.
Từ đây suy ra:
$$\frac{BC}{GA} + \frac{CA}{GB} + \frac{AB}{GC} \ge AB + BC + CA.$$
Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ là tam giác đều.

*Nhận xét.* Bài toán dễ, có nhiều bạn tham gia giải và đều giải đúng; 14 bạn từ Hà Nội, Hưng Yên, Kiên Giang, Long An, Nghệ An, Hải Phòng, Quảng Bình, TP. Hồ Chí Minh và Thái Bình có lời giải tốt. *(Nguyễn Tiến Lâm)*

---

### Bài T9/570
*Cho ba số $a, b, c$ lớn hơn $\dfrac{-1 + \sqrt{5}}{2}$ thỏa mãn $abc = 1$. Chứng minh*
$$\frac{1}{a^2 + a - 1} + \frac{1}{b^2 + b - 1} + \frac{1}{c^2 + c - 1} \ge 3.$$

**Lời giải.** Ta có: $a^3 - (a^2 + a - 1) = (a - 1)^2(a + 1) \ge 0$.
Do đó: $a^3 \ge a^2 + a - 1 = \left(a + \dfrac{1}{2}\right)^2 - \dfrac{5}{4} > 0$.
Suy ra: $\dfrac{1}{a^2 + a - 1} \ge \dfrac{1}{a^3}$. Tương tự ta có:
$$\frac{1}{b^2 + b - 1} \ge \frac{1}{b^3}; \quad \frac{1}{c^2 + c - 1} \ge \frac{1}{c^3}.$$
Cộng theo vế ba bất đẳng thức trên ta thu được:
$$\frac{1}{a^2 + a - 1} + \frac{1}{b^2 + b - 1} + \frac{1}{c^2 + c - 1} \ge \frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3} \quad (1).$$
Mặt khác áp dụng bất đẳng thức Cauchy ta có:
$$\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3} \ge \frac{3}{abc} = 3 \quad (2).$$
Từ (1) và (2) ta thu được bất đẳng thức cần chứng minh.

*Nhận xét.* Nhiều bạn gửi lời giải đúng theo hướng đặt $a = \dfrac{x}{y}, b = \dfrac{y}{z}, c = \dfrac{z}{x}$ hoặc đặt $x = \dfrac{1}{a}, y = \dfrac{1}{b}, z = \dfrac{1}{c}$ rồi dùng BĐT Schwarz, hoặc quy về $\sum \dfrac{1}{a^2 + a + 1} \ge 1$; tuy nhiên cần lưu ý chỉ rõ các mẫu thức dương nhờ điều kiện $a, b, c > \dfrac{-1 + \sqrt{5}}{2}$. Gần 30 bạn học sinh trên cả nước có lời giải tốt. *(Hoàng Ngọc Minh)*

---

### Bài T10/570
*Chứng minh rằng phương trình $x^3 + x + a^2 = y^2$ có ít nhất một cặp nghiệm nguyên dương $(x; y)$ với mỗi giá trị nguyên của $a$.*

**Lời giải.**
- Xét $a \ne 0$. Với $x = 8a^2(8a^4 + 1) \in \mathbb{N}^*$ ta có:
  $$\begin{aligned}
  x^3 + x + a^2 &= \left[8a^2(8a^4 + 1)\right]^3 + 8a^2(8a^4 + 1) + a^2 \\
  &= 262144a^{18} + 98304a^{14} + 12288a^{10} + 576a^6 + 9a^2 \\
  &= (512a^9 + 96a^5 + 3a)^2.
  \end{aligned}$$
  Vì $|512a^9 + 96a^5 + 3a| \in \mathbb{N}^*$ nên phương trình đã cho có nghiệm nguyên dương là:
  $$x = 8a^2(8a^4 + 1), \quad y = |512a^9 + 96a^5 + 3a|.$$
- Xét $a = 0$. Phương trình trở thành: $x^3 + x = y^2 \Leftrightarrow x(x^2 + 1) = y^2$.
  Giả sử phương trình có nghiệm nguyên dương $(x, y)$. Vì $(x, x^2 + 1) = 1$ nên ta có:
  $$x^2 + 1 = z^2, z \in \mathbb{N}^* \Leftrightarrow (z - x)(z + x) = 1 \Leftrightarrow \left[\begin{aligned} &z - x = z + x = 1 \\ &z - x = z + x = -1 \end{aligned}\right. \Rightarrow x = 0 \notin \mathbb{N}^*.$$
  Thành thử với $a = 0$ phương trình không có nghiệm nguyên dương.

*Nhận xét.* Phương trình đã cho có ít nhất một nghiệm nguyên dương $(x; y)$ với $a$ nguyên khác $0$. Rất ít bạn tham gia giải; có 2 bạn từ Quảng Bình và Long An có lời giải đúng. *(Đặng Hùng Thắng)*

---

### Bài T11/570
*Xét $2022$ số thực tùy ý $a_0, a_1, a_2, \dots, a_{2021}$ với $a_1 = a_{2020} = 0$, các số còn lại khác $0$. Chứng minh rằng với mọi số thực $k$ thì:*
$$|a_0| - |a_{2021}| \le \sum_{i=0}^{2019} |a_i - ka_{i+1} - a_{i+2}|.$$

**Lời giải.** Xét các đa thức: $P(x) := x^2 - kx - 1$ và $Q(x) := a_0 + a_1 x + a_2 x^2 + \dots + a_{2021} x^{2021}$.

Vì tam thức bậc hai $P(x)$ có hai nghiệm với tích của chúng bằng $-1$ nên có một nghiệm khác $0$ nằm trong $[-1; 1]$. Gọi nghiệm đó là $z$ thì $0 < |z| \le 1$. Sử dụng giả thiết $a_1 = a_{2020} = 0$, ta có:
$$\begin{aligned}
0 = P(z)Q(z) &= -a_0 - ka_0z + \sum_{i=0}^{2019}(a_i - ka_{i+1} - a_{i+2})z^{i+2} - ka_{2021}z^{2022} + a_{2021}z^{2023} \\
&= a_0(-1 - kz) + \sum_{i=0}^{2019}(a_i - ka_{i+1} - a_{i+2})z^{i+2} + a_{2021}z^{2021}(z^2 - kz)
\end{aligned}$$
hay
$$a_0 z^2 = \sum_{i=0}^{2019}(a_i - ka_{i+1} - a_{i+2})z^{i+2} + a_{2021}z^{2021}.$$
Tiếp theo, sử dụng tính chất của giá trị tuyệt đối, ta thu được:
$$|a_0||z^2| \le \sum_{i=0}^{2019}|a_i - ka_{i+1} - a_{i+2}||z^{i+2}| + |a_{2021}||z^{2021}| \le \sum_{i=0}^{2019}|a_i - ka_{i+1} - a_{i+2}||z^2| + |a_{2021}||z^2|$$
hay $|a_0| - |a_{2021}| \le \displaystyle\sum_{i=0}^{2019}|a_i - ka_{i+1} - a_{i+2}|$ (đpcm).

*Nhận xét.* Bài toán vẫn đúng khi thay số $2022$ bởi một số tự nhiên tùy ý lớn hơn $1$. Có 4 bạn gửi bài từ Long An, Quảng Bình và Nghệ An đều cho kết quả đúng. *(Nguyễn Văn Mậu)*

---

### Bài T12/570
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $I$ là điểm bất kỳ trong mặt phẳng chứa tam giác. Tiếp tuyến tại $B$ của $(O)$ cắt đường tròn ngoại tiếp tam giác $ABI$ tại điểm $D$; tiếp tuyến tại $C$ của đường tròn $(O)$ cắt lại đường tròn ngoại tiếp tam giác $AIC$ tại điểm $E$. Gọi $P$ là tâm đường tròn ngoại tiếp tam giác $DIE$. Chứng minh rằng điểm $P$ nằm trên đường trung trực của đoạn thẳng $BC$.*

**Lời giải.** Trong lời giải này, kí hiệu $(XYZ)$ chỉ đường tròn đi qua các điểm $X, Y, Z$.

Bỏ qua trường hợp đơn giản $BC$ đi qua $O$. Vì $BC$ không đi qua $O$ nên $BD$ và $CE$ không song song.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art07-fig02.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/570">
</figure>

Gọi $T$ là giao điểm của $BD$ và $CE$; $K, L$ theo thứ tự là tâm của các đường tròn $(ABI), (ACI)$.

Dễ thấy tứ giác $OBTC$ nội tiếp và $TO$ là phân giác trong của góc $\widehat{BTC}$ (1).

Từ (1) suy ra $TO$ là một trong hai phân giác của góc $(TD, TE)$ (2).

Từ (1), chú ý rằng $O$ là tâm đường tròn $(ABC)$; các bộ bốn điểm $(A, C, I, E)$ và $(A, B, I, D)$ cùng thuộc một đường tròn; $CE, BD$ tiếp xúc với $(O)$; $P$ là tâm của đường tròn $(IDE)$, suy ra:
$$\begin{aligned}
(TD, TE) &\equiv (TB, TC) \equiv (OB, OC) \equiv 2(AB, AC) \pmod{\pi} \\
&\equiv 2(BA, BC) + 2(CB, CA) \equiv 2(CA, CE) + 2(BD, BA) \pmod{\pi} \\
&\equiv 2(IA, IE) + 2(ID, IA) \equiv 2(ID, IE) \equiv (PD, PE) \pmod{\pi}.
\end{aligned}$$
Do đó bốn điểm $P, D, T, E$ cùng thuộc một đường tròn (3).

Kết hợp với $PD = PE$, suy ra $TP$ là một trong hai phân giác của góc $(TD, TE)$ (4).

Chú ý rằng $PK \perp ID; PL \perp IE; AB \perp OK; AC \perp OL$ và các bộ bốn điểm $(A, B, I, D), (A, C, I, E)$ cùng thuộc một đường tròn, ta có:
$$\begin{aligned}
(PK, PL) &\equiv (ID, IE) \equiv (ID, IA) + (IA, IE) \pmod{\pi} \\
&\equiv (BD, BA) + (CA, CE) \equiv (CB, CA) + (BA, BC) \pmod{\pi} \\
&\equiv (AB, AC) \equiv (OK, OL) \pmod{\pi}.
\end{aligned}$$
Do đó các điểm $P, K, L, I$ cùng thuộc một đường tròn. Từ đó, chú ý rằng $PK, PL$ theo thứ tự là phân giác trong của các góc $\widehat{IPD}, \widehat{IPE}$ và $OK \perp AB; OL \perp AC$, suy ra:
$$\begin{aligned}
(\overrightarrow{PD}, \overrightarrow{PE}) &\equiv (\overrightarrow{PD}, \overrightarrow{PI}) + (\overrightarrow{PI}, \overrightarrow{PE}) \\
&\equiv 2(PK, PI) + 2(PI, PL) \pmod{2\pi} \\
&\equiv 2(PK, PL) \equiv 2(OK, OL) \\
&\equiv 2(AB, AC) \equiv (\overrightarrow{OB}, \overrightarrow{OC}) \pmod{2\pi}.
\end{aligned}$$
Kết hợp với $\dfrac{PD}{PE} = 1 = \dfrac{OB}{OC}$, suy ra các tam giác $PDE, OBC$ đồng dạng cùng hướng (5).

Nếu $TO \perp TP$ thì, chú ý đến (5), ta có:
$$\frac{\pi}{2} \equiv (TO, TP) \equiv (TO, TC) + (TE, TP) \pmod{\pi} \equiv (BO, BC) + (DE, DP) \equiv (BO, BC) + (BC, BO) \equiv 0 \pmod{\pi},$$
mâu thuẫn.

Từ đó, chú ý đến (2) và (4), suy ra $T, O, P$ thẳng hàng. Kết hợp với $TB = TC; OB = OC$, suy ra $P$ thuộc đường trung trực của $BC$ (đpcm).

*Nhận xét.* Khá nhiều bạn tham gia giải nhưng chưa dùng góc định hướng nên lời giải phụ thuộc hình vẽ; có 4 bạn từ Phú Thọ, Thừa Thiên Huế, Sóc Trăng và Kiên Giang có lời giải tương đối tốt. *(Nguyễn Minh Hà)*

---

### Bài L1/570
*Một pit-tông cách nhiệt đặt nằm ngang, pit-tông ở vị trí chia xi lanh thành hai phần bằng nhau, chiều dài của mỗi phần là $30\text{ cm}$. Mỗi phần chứa một lượng khí như nhau ở nhiệt độ $17^\circ\text{C}$ và áp suất $2\text{ atm}$. Muốn pit-tông dịch chuyển $2\text{ cm}$ thì phải đun nóng khí ở một phần lên thêm bao nhiêu độ? Áp suất của khí khi pit-tông đã dịch chuyển là bao nhiêu?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art07-fig03.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/570">
</figure>

- Đối với phần khí bị nung nóng:
  - Trạng thái đầu: $p_1; V_1 = lS; T_1$ (1).
  - Trạng thái cuối: $p_2; V_2 = (l + \Delta l)S; T_2$ (2).
- Đối với phần khí không bị nung nóng:
  - Trạng thái đầu: $p_1; V_1 = lS; T_1$ (1).
  - Trạng thái cuối: $p'_2; V'_2 = (l - \Delta l)S; T'_2 = T_1$ (3).

Ta có: $\dfrac{p_1 V_1}{T_1} = \dfrac{p_2 V_2}{T_2} = \dfrac{p'_2 V'_2}{T_1}$.

Vì pit-tông ở trạng thái cân bằng nên: $p'_2 = p_2$. Do đó:
$$\frac{p_2 V_2}{T_2} = \frac{p_2(l + \Delta l)S}{T_2} = \frac{p_2(l - \Delta l)S}{T_1} \Rightarrow T_2 = \frac{l + \Delta l}{l - \Delta l} T_1.$$
Vậy phải đun nóng khí ở một bên lên thêm $\Delta T$ độ:
$$\Delta T = T_2 - T_1 = \frac{l + \Delta l}{l - \Delta l} T_1 - T_1 = \frac{2\Delta l}{l - \Delta l} T_1 = \frac{2 \cdot 0{,}02}{0{,}3 - 0{,}02} \cdot 290 \approx 41{,}4\text{ K}.$$
Vì $\dfrac{p_1 V_1}{T_1} = \dfrac{p_2 V_2}{T_2}$ nên:
$$p_2 = \frac{p_1 V_1 T_2}{V_2 T_1} = \frac{p_1 l S (T_1 + \Delta T)}{T_1(l + \Delta l)S} = \frac{p_1 l (T_1 + \Delta T)}{T_1(l + \Delta l)} = \frac{2 \cdot 0{,}3(290 + 41{,}4)}{290(0{,}3 + 0{,}02)} \approx 2{,}14\text{ atm}.$$

*Nhận xét.* Có 4 bạn từ Cần Thơ, Đồng Tháp và TP. Hồ Chí Minh gửi lời giải đúng. *(Đinh Thị Thái Quỳnh)*

---

### Bài L2/570
*Một trạm phát điện, có hiệu điện thế $0{,}5\text{ kV}$ truyền đi một công suất $50\text{ kW}$ trên một đường dây có điện trở tổng cộng $4\,\Omega$ tới tải tiêu thụ. Nếu trước khi đưa lên đường dây tải điện, người ta nối hai cực của máy phát điện với một máy biến thế lí tưởng có tỉ số các vòng dây của cuộn sơ cấp trên cuộn thứ cấp là $0{,}1$ để tăng áp. Hãy tính hiệu suất truyền tải và hiệu điện thế tại nơi tiêu thụ. Coi hệ số công suất của hệ thống là $k = 1$ và không thay đổi ($\mathcal{P} = kUI$).*

**Lời giải.**
Công suất hao phí trên đường dây:
$$\Delta P = RI^2 = R\frac{P^2}{U^2} = 4 \cdot \frac{(50000)^2}{(5000)^2} = 400\text{ W} = 0{,}4\text{ kW}.$$
Hiệu suất truyền tải:
$$H = \frac{P - \Delta P}{P} \cdot 100\% = \frac{50 - 0{,}4}{50} \cdot 100\% = 99{,}2\%.$$
Độ giảm thế trên đường dây bằng:
$$\Delta U = RI = R\frac{P}{U} = 4 \cdot \frac{50000}{5000} = 40\text{ V}.$$
Hiệu điện thế nơi tiêu thụ bằng:
$$U_{tt} = U - \Delta U = 4960\text{ V}.$$

*Nhận xét.* Có 2 bạn gửi bài và 1 bạn học sinh lớp 10 ở Nghệ An có lời giải đúng. *(Nguyễn Xuân Quang)*
