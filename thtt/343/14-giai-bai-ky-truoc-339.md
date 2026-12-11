---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 339)"
slug: "14-giai-bai-ky-truoc-339"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 343
month: "01"
year: 2006
magazine_pages: "18–27, tiếp tr. 5"
pages: "18–27, tiếp tr. 5"
lang: vi
permalink: /thtt/343/14-giai-bai-ky-truoc-339/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/339 (Lớp 6)

*Số $5^{50}$ viết trong hệ thập phân có bao nhiêu chữ số?*

**Lời giải.** *(Của các bạn trường THCS Hai Bà Trưng, TX Phúc Yên, Vĩnh Phúc).*

*Nhận xét.* Số $a$ có $n$ chữ số khi và chỉ khi $10^{n-1} \le a < 10^n$.

**Cách 1.** Ta thấy:

$$5^{50} = 5^{35} \cdot 5^{15} = 5^{35} \cdot (5^3)^5 = 5^{35} \cdot 125^5 \qquad (1)$$

$$10^{35} = 5^{35} \cdot 2^{35} = 5^{35} \cdot (2^7)^5 = 5^{35} \cdot 128^5 \qquad (2)$$

Từ (1), (2) suy ra $5^{50} < 10^{35}$. Mặt khác:

$$5^{50} = 5^{34} \cdot 5^{16} = 5^{34} \cdot (5^4)^4 = 5^{34} \cdot 625^4 \qquad (3)$$

$$10^{34} = 5^{34} \cdot 2^{34} = 5^{34} \cdot (2^9)^3 \cdot 2^7 = 5^{34} \cdot 512^3 \cdot 128 \qquad (4)$$

Từ (3), (4) suy ra $10^{34} < 5^{50}$. Vậy $10^{34} < 5^{50} < 10^{35}$ nên $5^{50}$ có $35$ chữ số.

**Cách 2.** Giả sử $5^{50}$ có $m$ chữ số và $2^{50}$ có $n$ chữ số. Ta có $10^{m-1} < 5^{50} < 10^m$ và $10^{n-1} < 2^{50} < 10^n$. Nhân hai bất đẳng thức:

$$10^{m+n-2} < 5^{50} \cdot 2^{50} < 10^{m+n} \Rightarrow m + n - 2 < 50 < m + n \Rightarrow 50 < m + n < 52 \Rightarrow m + n = 51 \qquad (5).$$

Mặt khác, từ $2^{50} = (2^{10})^5 = 1024^5$ và $10^{15} = (10^3)^5 = 1000^5$ suy ra $10^{15} < 2^{50}$. Lại có $2^{50} = (2^8)^6 \cdot 4 = 256^6 \cdot 4$ và $300^6 = (3^2)^3 \cdot 10^{12} < 10^3 \cdot 10^{12} = 10^{15}$, suy ra $2^{50} < 10^{15} \cdot 4 < 10^{16}$. Vậy $10^{15} < 2^{50} < 10^{16}$ nên $2^{50}$ có $16$ chữ số (6).

Từ (5), (6) suy ra $m = 51 - 16 = 35$, nghĩa là $5^{50}$ có $35$ chữ số.

*Nhận xét.* Một số bạn tính toán đến số quá lớn hoặc dùng lũy thừa số thập phân nên phức tạp hơn hai cách trên. Nhiều bạn ở Vĩnh Phúc, Hà Nội, Quảng Ninh, Thanh Hóa, Hải Dương, Quảng Ngãi, Bình Định có lời giải đúng và gọn. *(Việt Hải)*

---

### Bài T2/339 (Lớp 7)

*Tìm giá trị nhỏ nhất của các phân số có dạng $\dfrac{ab}{ac + bd}$, trong đó $a, b, c, d$ là các số nguyên dương thỏa mãn điều kiện $a + b = c + d = 2006$.*

**Lời giải.** Đặt $M = \dfrac{ab}{ac + bd} \Rightarrow \dfrac{1}{M} = \dfrac{ac + bd}{ab} = \dfrac{c}{b} + \dfrac{d}{a}$.

*Nhận xét:* $M$ đạt giá trị nhỏ nhất khi $\dfrac{1}{M}$ đạt giá trị lớn nhất (vì $M > 0$). Ta có $a + b = c + d = 2006$ nên $1 \le a, b, c, d \le 2005$.

Trong hai phân số $\dfrac{c}{b}$ và $\dfrac{d}{a}$ bao giờ cũng có một phân số không vượt quá $1$ (vì nếu $\dfrac{c}{b} > 1$ và $\dfrac{d}{a} > 1$ thì $c + d > a + b$). Giả sử $\dfrac{c}{b} \le 1$.

- Nếu $d \le 2004$ thì $\dfrac{d}{a} \le 2004$ (vì $a \ge 1$). Khi đó:

$$\frac{1}{M} = \frac{c}{b} + \frac{d}{a} \le 1 + 2004 = 2005 \qquad (1).$$

- Nếu $d = 2005$ thì $c = 1$. Khi đó $\dfrac{1}{M} = \dfrac{1}{b} + \dfrac{2005}{a}$.
  - Với $a > 1$ ta có $\dfrac{1}{M} \le 1 + \dfrac{2005}{2} < 1005$ (2).
  - Với $a = 1$ thì $b = 2005$, ta có:

$$\frac{1}{M} = \frac{1}{2005} + \frac{2005}{1} = \frac{2005^2 + 1}{2005} = \frac{4020026}{2005} \qquad (3).$$

Từ (1), (2), (3) suy ra giá trị nhỏ nhất của $M$ là $\dfrac{2005}{4020026}$, đạt được khi $a = c = 1, b = d = 2005$ hoặc $a = c = 2005, b = d = 1$.

*Nhận xét.* 1) Một số bạn đặt $a = 1 + m, b = 2005 - m$ ($0 \le m \le 2004$), $c = 1 + n, d = 2005 - n$ ($0 \le n \le 2004$), rồi chứng minh $ab = 2005 + m(2004 - m) \ge 2005$ và $ac + bd = 1 + 2005^2 - m(2004 - n) - n(2004 - m) \le 1 + 2005^2$, suy ra $M \ge \dfrac{2005}{2005^2 + 1}$.  
2) Bạn Nguyễn Hoàng Hải (9A3, THCS Lâm Thao, Phú Thọ) nêu và chứng minh bài toán tổng quát: Với $a + b = c + d = m + 1$ ($m \in \mathbb{N}^*$), giá trị nhỏ nhất của $\dfrac{ab}{ac + bd}$ là $\dfrac{m}{m^2 + 1}$. Nhiều bạn ở Vĩnh Phúc, Thanh Hóa, Nghệ An, Nam Định, Khánh Hòa có lời giải tốt. *(Nguyễn Xuân Bình)*

### Bài T3/339

*Phương trình $x^{2005} + y^{2005} = 2007^{2005}$ có nghiệm nguyên dương không?*

**Lời giải.** Giả sử $x, y$ là hai số nguyên dương thỏa mãn:

$$x^{2005} + y^{2005} = 2007^{2005} \qquad (1).$$

Vai trò $x, y$ như nhau nên giả sử $1 \le x \le y < 2007$. Vì $y \in \mathbb{Z}$ nên $y + 1 \le 2007$. Do đó:

$$2007^{2005} \ge (y + 1)^{2005} = y^{2005} + 2005 y^{2004} + \ldots + 2005y + 1 > y^{2005} + 2005y^{2004}.$$

Suy ra $x^{2005} + y^{2005} > y^{2005} + 2005y^{2004} \Rightarrow x^{2005} > 2005y^{2004} \ge 2005x^{2004} \Rightarrow x > 2005$.

Ta được $2005 < x \le y < 2007$. Vì $x, y \in \mathbb{Z}$ nên $x = y = 2006$. Khi đó vế trái của (1) chẵn còn vế phải lẻ, mâu thuẫn. Vậy phương trình không có nghiệm nguyên dương.

*Nhận xét.* 1) Bài giải dùng khai triển nhị thức Newton $(a+b)^n = \sum_{k=0}^n \binom{n}{k} a^k b^{n-k}$, hoặc chứng minh bằng quy nạp bất đẳng thức $(a + 1)^n > a^n + na^{n-1}$ với $a > 0, n > 1$. 2) Đây là trường hợp đặc biệt của định lí lớn Fermat (do Andrew Wiles chứng minh năm 1993). Đông đảo học sinh trên cả nước có lời giải tốt. *(Nguyễn Anh Dũng)*

### Bài T4/339

*Giải phương trình*

$$2\sqrt[4]{27x^2 + 24x + \frac{28}{3}} = 1 + \sqrt{\frac{27}{2}x + 6}.$$

**Lời giải.** Viết lại phương trình dưới dạng:

$$2\sqrt[4]{\frac{(9x + 4)^2}{3} + 4} = 1 + \sqrt{\frac{3(9x + 4)}{2}} \qquad (1).$$

Điều kiện: $x \ge -\dfrac{4}{9}$ (*). Đặt $9x + 4 = y \ge 0$. Khi đó (1) trở thành:

$$2\sqrt[4]{\frac{y^2}{3} + 4} = 1 + \sqrt{\frac{3y}{2}} \Leftrightarrow 4\sqrt{\frac{y^2}{3} + 4} = 1 + \frac{3y}{2} + \sqrt{6y}.$$

Theo bất đẳng thức Cauchy: $\sqrt{6y} \le \dfrac{6 + y}{2}$. Do đó:

$$4\sqrt{\frac{y^2}{3} + 4} \le 2y + 4 \Leftrightarrow 4\left(\frac{y^2}{3} + 4\right) \le (y + 2)^2 \Leftrightarrow \frac{(y - 6)^2}{3} \le 0 \Leftrightarrow y = 6.$$

Từ đó $x = \dfrac{y - 4}{9} = \dfrac{2}{9}$ thỏa mãn (*). Vậy phương trình có nghiệm duy nhất $x = \dfrac{2}{9}$.

*Nhận xét.* Nhiều bạn dùng BĐT Cauchy hoặc Bunhiacôpxki cho lời giải rất gọn. Các bạn có lời giải tốt đến từ Hải Dương, Phú Thọ, Vĩnh Phúc, Hà Tây, Thái Bình, Thanh Hóa, Nghệ An. *(Trần Hữu Nam)*

### Bài T5/339

*Cho các số thực dương $x_1, x_2, x_3, x_4, x_5$ thỏa mãn điều kiện $x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 = 2005$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{1}{1 + x_1x_2} + \frac{1}{1 + x_2x_3} + \frac{1}{1 + x_3x_4} + \frac{1}{1 + x_4x_5} + \frac{1}{1 + x_5x_1}.$$

**Lời giải.** Áp dụng BĐT Cauchy cho hai số dương $\dfrac{1}{1 + x_1x_2}$ và $\dfrac{1 + x_1x_2}{402^2}$, ta có:

$$\frac{1}{1 + x_1x_2} + \frac{1 + x_1x_2}{402^2} \ge 2\sqrt{\frac{1 + x_1x_2}{(1 + x_1x_2)\cdot 402^2}} = \frac{1}{201}.$$

Đẳng thức xảy ra khi $x_1x_2 = 401$. Viết tương tự cho bốn phân thức còn lại rồi cộng theo vế:

$$P + \frac{5 + x_1x_2 + x_2x_3 + x_3x_4 + x_4x_5 + x_5x_1}{402^2} \ge \frac{5}{201} \qquad (1).$$

Áp dụng BĐT $ab \le \dfrac{a^2 + b^2}{2}$, ta có:

$$x_1x_2 + x_2x_3 + x_3x_4 + x_4x_5 + x_5x_1 \le x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 = 2005 \qquad (2).$$

Từ (1) và (2) suy ra:

$$P + \frac{5 + 2005}{402^2} \ge \frac{5}{201} \Leftrightarrow P \ge \frac{5}{402}.$$

Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = x_3 = x_4 = x_5 = \sqrt{401}$. Vậy $\min P = \dfrac{5}{402}$.

*Nhận xét.* Một số bạn nêu bài toán tổng quát: Với $x_1^2 + \ldots + x_n^2 = k$ ($k > 0, n > 1$) và $a, b > 0$, biểu thức $P = \sum_{\text{cyc}} \dfrac{a}{b + x_ix_{i+1}}$ đạt giá trị nhỏ nhất bằng $\dfrac{an^2}{bn + k}$ khi $x_1 = \ldots = x_n = \dfrac{\sqrt{kn}}{n}$. Đông đảo bạn đọc toàn quốc có lời giải tốt. *(Phạm Thị Bạch Ngọc)*

### Bài T6/339

*Cho hình chữ nhật $ABCD$. Đường thẳng vuông góc với $AC$ tại $C$ cắt các đường thẳng $AB, AD$ lần lượt tại $E, F$. Chứng minh rằng*

$$BE\sqrt{CF} + DF\sqrt{CE} = AC\sqrt{EF}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/giai-t6-339.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/339">
  <figcaption>Hình vẽ Bài T6/339</figcaption>
</figure>

**Lời giải.** Theo định lí Talet ta có $\dfrac{BE}{AE} = \dfrac{CE}{EF}$ và $\dfrac{DF}{AF} = \dfrac{CF}{EF}$. Cộng từng vế hai đẳng thức trên được:

$$\frac{BE}{AE} + \frac{DF}{AF} = 1.$$

Nhân cả hai vế với $AE \cdot AF$ được $BE \cdot AF + DF \cdot AE = AE \cdot AF = AC \cdot EF$ (bằng $2$ lần diện tích $\triangle AEF$).

Vì $AF = \sqrt{CF \cdot EF}$ và $AE = \sqrt{CE \cdot EF}$ (hệ thức lượng trong tam giác vuông $AEF$), suy ra:

$$BE\sqrt{CF \cdot EF} + DF\sqrt{CE \cdot EF} = AC \cdot EF \iff BE\sqrt{CF} + DF\sqrt{CE} = AC\sqrt{EF}.$$

*Nhận xét.* Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Hải Dương, Hưng Yên, Hà Tây, Hà Nam, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Thừa Thiên – Huế, Đăk Lăk, Đồng Tháp giải tốt bài này. *(Vũ Kim Thủy)*

### Bài T7/339

*Cho tam giác $ABC$ ngoại tiếp đường tròn tâm $I$. Gọi $m_a, m_b, m_c$ lần lượt là các trung tuyến xuất phát từ các đỉnh $A, B, C$. Chứng minh rằng*

$$\frac{IA^2}{m_a^2} + \frac{IB^2}{m_b^2} + \frac{IC^2}{m_c^2} \le \frac{4}{3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/giai-t7-339.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/339">
  <figcaption>Hình vẽ Bài T7/339</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, AC = b, AB = c$. Gọi $S, p, r$ lần lượt là diện tích, nửa chu vi, bán kính đường tròn nội tiếp $\triangle ABC$. Giả sử $F$ là tiếp điểm của $(I)$ với cạnh $AB$. Áp dụng định lí Pythagore cho tam giác vuông $AFI$:

$$IA^2 = FI^2 + AF^2 = r^2 + (p - a)^2 = \frac{S^2}{p^2} + (p - a)^2 = \frac{bc(p - a)}{p}.$$

Mặt khác:

$$m_a^2 = \frac{2(b^2 + c^2) - a^2}{4} \ge \frac{(b + c)^2 - a^2}{4} = p(p - a).$$

Suy ra $\dfrac{IA^2}{m_a^2} \le \dfrac{bc}{p^2}$. Tương tự $\dfrac{IB^2}{m_b^2} \le \dfrac{ac}{p^2}$ và $\dfrac{IC^2}{m_c^2} \le \dfrac{ab}{p^2}$. Từ đó:

$$\frac{IA^2}{m_a^2} + \frac{IB^2}{m_b^2} + \frac{IC^2}{m_c^2} \le \frac{4(ab + bc + ca)}{(a + b + c)^2}.$$

Sử dụng BĐT quen thuộc $3(ab + bc + ca) \le (a + b + c)^2$, dẫn đến:

$$\frac{IA^2}{m_a^2} + \frac{IB^2}{m_b^2} + \frac{IC^2}{m_c^2} \le \frac{4}{3} \quad (\text{đpcm}).$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$, hay $\triangle ABC$ đều.

*Nhận xét.* Với độ dài đường phân giác trong $d_a = \dfrac{2}{b+c}\sqrt{bcp(p-a)}$ và $d_a^2 \le p(p-a)$, ta có chuỗi BĐT đẹp:

$$\frac{IA^2}{m_a^2} + \frac{IB^2}{m_b^2} + \frac{IC^2}{m_c^2} \le \frac{ab + bc + ca}{p^2} \le \frac{IA^2}{d_a^2} + \frac{IB^2}{d_b^2} + \frac{IC^2}{d_c^2}.$$

Có ít bạn tham gia giải bài này; các bạn giải đúng gồm đại diện từ Phú Thọ, Hà Tây, Hải Dương, Thanh Hóa, Nghệ An, Đăk Lăk. *(Hồ Quang Vinh)*

### Bài T8/339

*Giả sử $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng giá trị nhỏ nhất của biểu thức $P = x^2 + uy^2 + vz^2$ bằng $2t$, trong đó $t$ là nghiệm của phương trình $2x^3 + (u + v + 1)x^2 - uv = 0$ trong khoảng $(0; \sqrt{uv})$. Tìm các số nguyên tố $u, v$ để $2t$ là số hữu tỉ.*

**Lời giải.** *(Dựa trên lời giải của bạn Nguyễn Lưu Bách, 10A1 Toán, ĐHKHTN – ĐHQG Hà Nội và Vũ Văn Quang, 12A1, THPT chuyên Vĩnh Phúc).*

a) Xét hàm số $f(x) = 2x^3 + (u + v + 1)x^2 - uv$ với các số dương $u, v$. Ta có $f'(x) = 6x^2 + 2(u + v + 1)x \ge 0$ nên $f(x)$ đồng biến trên $(0; +\infty)$. Lại có $f(0) = -uv < 0$, $f(\sqrt{uv}) = 2uv\sqrt{uv} + uv(u + v) > 0$ nên $f(x) = 0$ có đúng 1 nghiệm $t \in (0; \sqrt{uv})$. Ta có:

$$P - 2t = x^2 + uy^2 + vz^2 - 2t(xy + yz + zx) = [x - t(y + z)]^2 + (u - t^2)\left[y - \frac{t(t+1)}{u - t^2}z\right]^2 + z^2\cdot\frac{2t^3 + (u + v + 1)t^2 - uv}{u - t^2}$$

$$= [x - t(y + z)]^2 + (u - t^2)\left[y - \frac{t(t+1)}{u - t^2}z\right]^2 \ge 0.$$

Đẳng thức xảy ra khi $x = t(y + z)$ và $y = \dfrac{t(t+1)}{u - t^2}z$. Đặt $a = \dfrac{t(t+1)}{u - t^2}$. Vì $f(\sqrt{u}) = 2u\sqrt{u} + u^2 + u > 0$ nên $u - t^2 > 0 \Rightarrow a > 0$. Khi đó $x = ty + tz = (at + t)z = bz$ (với $b = t(a + 1) > 0$). Chọn $z = \dfrac{1}{\sqrt{ab + a + b}}$, $y = \dfrac{a}{\sqrt{ab + a + b}}$, $x = \dfrac{b}{\sqrt{ab + a + b}}$ thì $xy + yz + zx = 1$ và $P = 2t$. Vậy $\min P = 2t$.

b) Giả sử $u \ge v$. Đặt $t = \dfrac{p}{q}$ ($p, q \in \mathbb{N}^*, (p, q) = 1$). Vì $t$ là nghiệm của $f(x)$ nên $uv \vdots p$, $2 \vdots q$. Mặt khác $f\left(\dfrac{u}{2}\right) > \dfrac{u + v + 1}{4}u^2 - uv > 0$ do đó $t < \dfrac{u}{2}$. Vậy $t \in \left\{\dfrac{1}{2}, 1, \dfrac{v}{2}, v\right\}$.

- Nếu $t = \dfrac{1}{2}$ thì $4uv = u + v + 2 \le 3u$: vô lí.
- Nếu $t = 1$ thì $uv = u + v + 3 \Rightarrow (u - 1)(v - 1) = 4 \Rightarrow u = 5, v = 2$ hoặc $u = 3, v = 3$.
- Nếu $t = \dfrac{v}{2}$ thì $4u = v(2v + u + 1) \Rightarrow u = \dfrac{2v + u + 1}{4}v > v$ thì $4 \vdots v \Rightarrow v = 2 \Rightarrow u = 5$.
- Nếu $t = v$ thì $u = v(2v^2 + u + v + 1) \Rightarrow u \vdots v \Rightarrow u = v \Rightarrow 2v^2 + 2v + 1 = 1$: vô lí.

Vậy các cặp $(u, v)$ thỏa mãn đề bài là $(u, v) = (5; 2); (2; 5); (3; 3)$.

*Nhận xét.* Nhiều bạn quên chỉ ra bộ $(x, y, z)$ đạt dấu bằng. Các bạn có lời giải tốt đến từ Hà Tĩnh, Vĩnh Phúc, Hải Dương, Vĩnh Long, Hưng Yên, Hà Tây, Nam Định. *(Đặng Hùng Thắng)*

### Bài T9/339

*Xét dãy số $(x_n)$ ($n = 1, 2, 3, \ldots$) được xác định bởi $x_n = a_n^{a_n}$, trong đó $a_n = \dfrac{(2n)!}{(n!)^2 \cdot 2^{2n}}$ với mọi $n = 1, 2, 3, \ldots$ Chứng minh rằng dãy $(x_n)$ có giới hạn khi $n$ dần tới vô hạn và tìm giới hạn đó.*

**Lời giải.** *(Của bạn Trần Mỹ Linh, 10T, THPT chuyên Bạc Liêu).*

Ta có:

$$a_n = \frac{(2n)!}{(n!)^2 \cdot 2^{2n}} = \frac{1 \cdot 2 \cdot 3 \cdots (2n)}{(2 \cdot 4 \cdot 6 \cdots (2n))^2} = \frac{1 \cdot 3 \cdot 5 \cdots (2n - 1)}{2 \cdot 4 \cdot 6 \cdots (2n)}.$$

Nên:

$$a_n^2 = \frac{1^2 \cdot 3^2 \cdot 5^2 \cdots (2n - 1)^2}{2^2 \cdot 4^2 \cdot 6^2 \cdots (2n)^2} < \frac{1^2 \cdot 3^2 \cdot 5^2 \cdots (2n - 1)^2}{(2^2 - 1)(4^2 - 1)(6^2 - 1)\cdots((2n)^2 - 1)} = \frac{1^2 \cdot 3^2 \cdot 5^2 \cdots (2n - 1)^2}{1 \cdot 3 \cdot 3 \cdot 5 \cdot 5 \cdot 7 \cdots (2n - 1)(2n + 1)} = \frac{1}{2n + 1}.$$

Do đó $0 < a_n < \dfrac{1}{\sqrt{2n + 1}}$. Dùng định lí kẹp suy ra $\lim_{n \to +\infty} a_n = 0$ (1).

Tiếp theo ta chứng minh $\lim_{x \to 0^+} x^x = 1$. Với $0 < x < 1$, đặt $\left[\dfrac{1}{x}\right] = m$. Ta có $m \le \dfrac{1}{x} < m + 1$, suy ra $\dfrac{1}{m + 1} < x \le \dfrac{1}{m}$. Do đó $\dfrac{1}{\sqrt[m]{m + 1}} < x^x$ (2).

Theo BĐT Cauchy cho $m$ số gồm $(m - 2)$ số $1$ và hai số $\sqrt{m + 1}$:

$$\underbrace{1 + 1 + \ldots + 1}_{(m - 2)\text{ số } 1} + \sqrt{m + 1} + \sqrt{m + 1} \ge m\sqrt[m]{1 \cdot 1 \cdots 1 \cdot \sqrt{m + 1} \cdot \sqrt{m + 1}} = m\sqrt[m]{m + 1}.$$

Do đó $\dfrac{1}{\sqrt[m]{m + 1}} \ge \dfrac{m}{m - 2 + 2\sqrt{m + 1}}$ (3). Từ (2) và (3) suy ra $x^x > \dfrac{m}{m - 2 + 2\sqrt{m + 1}}$. Chú ý $0 < x < 1$ nên $x^x < 1$ và $\lim_{m \to +\infty} \dfrac{m}{m - 2 + 2\sqrt{m + 1}} = 1$. Theo định lí kẹp ta có $\lim_{x \to 0^+} x^x = 1$ (4).

Kết hợp (1) và (4) ta nhận được $\lim_{n \to +\infty} a_n^{a_n} = 1$.

*Nhận xét.* Hầu hết các bạn dùng quy tắc L'Hospital ở chương trình đại học; học sinh THPT phải phát biểu và chứng minh lại khi sử dụng. *(Nguyễn Minh Đức)*

### Bài T10/339

*Cho số thực $a \in (0; 1)$. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ liên tục tại $x = 0$ và thỏa mãn điều kiện sau với mọi $x \in \mathbb{R}$:*

$$f(x) - 2f(ax) + f(a^2x) = x^2 \qquad (1).$$

**Lời giải.** *(Của đa số các bạn).*

Từ (1), lần lượt thay $x$ bởi $ax, a^2x, \ldots, a^nx$ ta nhận được:

$$f(x) - 2f(ax) + f(a^2x) = x^2,$$

$$f(ax) - 2f(a^2x) + f(a^3x) = a^2x^2, \quad \ldots, \quad f(a^nx) - 2f(a^{n+1}x) + f(a^{n+2}x) = a^{2n}x^2.$$

Cộng theo vế các đẳng thức trên và sử dụng $a \in (0, 1)$, ta thu được:

$$f(x) - f(ax) + f(a^{n+1}x) - f(a^{n+2}x) = \frac{1 - a^{2(n+1)}}{1 - a^2} x^2 \qquad (2).$$

Vì $f$ liên tục tại $0$ và $a \in (0, 1)$ nên $\lim_{n \to \infty} f(a^{n+1}x) = \lim_{n \to \infty} f(a^{n+2}x) = f(0)$ (hiệu triệt tiêu; bản in viết $\lim = 0$ ứng với giả thiết chuẩn hóa $f(0) = 0$) và $\lim_{n \to \infty} \dfrac{1 - a^{2(n+1)}}{1 - a^2} = \dfrac{1}{1 - a^2}$. Do đó từ (2) suy ra:

$$f(x) - f(ax) = \frac{x^2}{1 - a^2}, \quad \forall x \in \mathbb{R} \qquad (3).$$

Tiếp tục thay $x$ bởi $ax, a^2x, \ldots, a^nx$ trong (3) rồi cộng theo vế:

$$f(x) - f(a^{n+1}x) = \frac{1 - a^{2(n+1)}}{(1 - a^2)^2} x^2.$$

Chuyển qua giới hạn khi $n \to +\infty$, đặt $b = f(0) \in \mathbb{R}$, ta thu được:

$$f(x) = \frac{x^2}{(1 - a^2)^2} + b \quad (b \in \mathbb{R}).$$

Thử lại thấy hàm số thỏa mãn điều kiện bài ra.

*Nhận xét.* Rất nhiều bạn trên cả nước tham gia giải bài này và có lời giải ngắn gọn. *(Nguyễn Văn Mậu)*

### Bài T11/339

*Trong mặt phẳng cho đường tròn tâm $O$ bán kính $r$. Lấy điểm $P$ cố định nằm bên trong đường tròn với $OP = d > 0$. Hai dây cung $AB$ và $CD$ đi qua điểm $P$ tạo thành một góc $\alpha$ không đổi ($0^\circ < \alpha \le 90^\circ$). Tính giá trị lớn nhất và giá trị nhỏ nhất của tổng $AB + CD$ khi hai dây $AB, CD$ thay đổi và xác định vị trí của các dây $AB, CD$ đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/giai-t11-339.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T11/339">
  <figcaption>Hình vẽ Bài T11/339</figcaption>
</figure>

**Lời giải.** Tìm giá trị nhỏ nhất của $AB + CD$ là bài toán khó, chưa có lời giải. Sau đây là cách tìm giá trị lớn nhất của $AB + CD$.

Gọi $H, K$ lần lượt là hình chiếu của $O$ trên $AB, CD$. Gọi $I$ là trung điểm của $OP$ và $M$ là hình chiếu của $I$ trên $HK$. Dễ thấy:

$$\begin{cases} IO = IP = IH = IK = \dfrac{d}{2} \\ \widehat{HIK} = 2\alpha \end{cases} \Rightarrow \begin{cases} IM = IH\cos\alpha = \dfrac{d}{2}\cos\alpha \\ HK = OP\sin\alpha = d\sin\alpha \end{cases} \qquad (1).$$

Theo công thức độ dài đường trung tuyến:

$$4PM^2 = 2(PH^2 + PK^2) - HK^2 \Rightarrow PH^2 + PK^2 = \frac{4PM^2 + HK^2}{2} \le \frac{4(IP + IM)^2 + HK^2}{2} \qquad (2).$$

Từ (1) và (2) suy ra:

$$PH^2 + PK^2 \le \frac{4\left(\dfrac{d}{2} + \dfrac{d}{2}\cos\alpha\right)^2 + d^2\sin^2\alpha}{2} = \frac{d^2\left((1 + \cos\alpha)^2 + \sin^2\alpha\right)}{2} = 2d^2\cos^2\frac{\alpha}{2} \qquad (3).$$

Sử dụng định lí Pythagore ta có:

$$(AB + CD)^2 \le 2(AB^2 + CD^2) = 8(AH^2 + CK^2) = 8\left((OA^2 - OH^2) + (OC^2 - OK^2)\right)$$

$$= 8(2r^2 - OH^2 - OK^2) = 8\left(2r^2 - (OP^2 - PH^2) - (OP^2 - PK^2)\right) = 8\left(2r^2 - 2d^2 + (PH^2 + PK^2)\right)$$

$$\le 8\left(2r^2 - 2d^2 + 2d^2\cos^2\frac{\alpha}{2}\right) = 16\left(r^2 - d^2\sin^2\frac{\alpha}{2}\right).$$

Suy ra $AB + CD \le 4\sqrt{r^2 - d^2\sin^2\dfrac{\alpha}{2}}$. Đẳng thức xảy ra $\Leftrightarrow AB = CD$ và $I$ thuộc đoạn $PM$, hay $PO$ là phân giác của góc nhọn tạo bởi hai đường thẳng $AB, CD$.

*Nhận xét.* Một số bạn giải khá phức tạp bằng lượng giác. Các bạn có lời giải tương đối tốt đến từ Thanh Hóa, Vĩnh Phúc, Hải Dương, Hà Tây, Phú Yên. *(Nguyễn Minh Hà)*

### Bài T12/339

*Cho tứ diện $PABC$ trong đó $PA, PB, PC$ vuông góc với nhau từng đôi một. Gọi $S = S_{ABC}$, $S_1 = S_{PAB}$, $S_2 = S_{PBC}$, $S_3 = S_{PAC}$. Chứng minh rằng*

$$\frac{S_1^2}{S^2 + S_1^2} + \frac{S_2^2}{S^2 + S_2^2} + \frac{S_3^2}{S^2 + S_3^2} \le \frac{3}{4} \qquad (1).$$

**Lời giải.** Trước hết dễ dàng thiết lập được hệ thức tương tự định lí Pythagore cho tứ diện vuông:

$$S^2 = S_1^2 + S_2^2 + S_3^2 \qquad (*)$$

(có thể chứng minh bằng thể tích $3V = aS_1 = bS_2 = cS_3 = hS$ kết hợp $\dfrac{1}{h^2} = \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}$).

Áp dụng BĐT $\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)(x + y + z) \ge 9$ cho ba số dương $S^2 + S_i^2$ ($i = 1, 2, 3$) và dùng (*), ta được:

$$\sum_{i=1}^3 \frac{1}{S^2 + S_i^2} \ge \frac{9}{4S^2} \qquad (2).$$

Thay $\dfrac{S^2}{S^2 + S_i^2} = 1 - \dfrac{S_i^2}{S^2 + S_i^2}$ vào (2) ta thu được BĐT (1). Đẳng thức xảy ra khi và chỉ khi $S_1 = S_2 = S_3 \Leftrightarrow PA = PB = PC$, tức $PABC$ là tứ diện vuông cân ở $P$.

*Nhận xét.* Nhiều bạn trên cả nước có lời giải gọn gàng. *(Nguyễn Đăng Phất)*

### Bài L1/339

*Một con lắc lò xo, gồm lò xo có độ cứng $k = 50\,\text{N/m}$ và vật nặng $M = 500\,\text{g}$, dao động điều hòa với biên độ $A_0$ dọc theo trục $Ox$ trên mặt phẳng nằm ngang. Hệ đang dao động thì một vật $m = \dfrac{500}{3}\,\text{g}$ bắn vào $M$ theo phương nằm ngang với vận tốc $v_0 = 1\,\text{m/s}$. Giả thiết va chạm là hoàn toàn đàn hồi và xảy ra vào thời điểm lò xo có chiều dài nhỏ nhất. Sau khi va chạm vật $M$ dao động điều hòa làm cho lò xo có chiều dài cực đại và cực tiểu lần lượt là $l_{\max} = 100\,\text{cm}$ và $l_{\min} = 80\,\text{cm}$. Cho $g = 10\,\text{m/s}^2$.*
1) *Tìm vận tốc của các vật ngay sau va chạm.*
2) *Xác định biên độ dao động trước va chạm.*

**Lời giải.**

1) Tại thời điểm va chạm, lò xo có chiều dài nhỏ nhất nên vận tốc vật $M$ ngay trước va chạm bằng $0$ và li độ là $x = +A_0$. Gọi $V, v$ là vận tốc của $M$ và $m$ ngay sau va chạm (chọn chiều dương theo $\overrightarrow{v_0}$). Vì va chạm hoàn toàn đàn hồi nên theo bảo toàn động lượng và động năng:

$$mv_0 = mv + MV; \qquad \frac{mv_0^2}{2} = \frac{mv^2}{2} + \frac{MV^2}{2}.$$

Giải hệ và thay số ta được $V = 0{,}5\,\text{m/s}$ và $v = -0{,}5\,\text{m/s}$ (vật $m$ bật trở lại).

2) Ngay sau va chạm vật $M$ có li độ $x = +A_0$ và vận tốc $V = 0{,}5\,\text{m/s}$ nên cơ năng lúc đó là:

$$E_0 = \frac{kA_0^2}{2} + \frac{MV^2}{2} = 25A_0^2 + 0{,}0625\text{ (J)}.$$

Sau va chạm biên độ dao động là $A = \dfrac{l_{\max} - l_{\min}}{2} = 0{,}1\,\text{m}$, nên cơ năng toàn phần là $E = \dfrac{kA^2}{2} = 0{,}25\,\text{J}$. Từ $E_0 = E$ tìm được $A_0 = 0{,}05\sqrt{3}\,\text{m} = 5\sqrt{3}\,\text{cm} \approx 8{,}67\,\text{cm}$.

*Nhận xét.* Nhiều bạn ở Vĩnh Phúc, Bắc Ninh, Bình Định, Nghệ An, Hà Nội, Yên Bái, Khánh Hòa, Quảng Ngãi, Tuyên Quang, Thanh Hóa có lời giải đúng. *(Mai Anh)*

### Bài L2/339

*Cho mạch điện như hình vẽ, $U_{AB} = 12\,\text{V}$. Công suất tiêu thụ của các đèn $Đ_1, Đ_2, Đ_3, Đ_4, Đ_5$ lần lượt là $P_1 = 4\,\text{W}$; $P_2 = 16\,\text{W}$; $P_3 = 4\,\text{W}$; $P_4 = 10\,\text{W}$; $P_5 = 1\,\text{W}$. Công suất tiêu thụ trên biến trở $R_b$ là $1\,\text{W}$. Dòng điện có chiều như hình vẽ.*
a) *Xác định điện trở của các đèn và điện trở phần biến trở tham gia vào mạch điện.*
b) *Khi điện trở phần biến trở tham gia vào mạch điện thay đổi thì độ sáng của các đèn thay đổi thế nào? Giả sử khi đó các đèn và biến trở không bị hỏng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/giai-l2-339.svg' | relative_url }}" alt="Hình vẽ mạch điện Bài L2/339">
  <figcaption>Mạch điện Bài L2/339</figcaption>
</figure>

**Lời giải.**

a) Công suất toàn mạch là $P = P_1 + P_2 + P_3 + P_4 + P_5 + P_b = 36\,\text{W}$. Dòng điện mạch chính: $I = \dfrac{P}{U_{AB}} = \dfrac{36}{12} = 3\,\text{A}$.

Theo sơ đồ:

$$I_1 + I_3 = 3 \Rightarrow \frac{P_1}{U_1} + \frac{P_3}{U_3} = 3 \iff \frac{4}{U_1} + \frac{4}{U_3} = 3 \qquad (1)$$

$$I_2 + I_4 = 3 \Rightarrow \frac{P_2}{U_2} + \frac{P_4}{U_4} = 3 \iff \frac{16}{12 - U_1} + \frac{10}{12 - U_3} = 3 \qquad (2).$$

Từ (1) và (2) suy ra $4U_1 + 4U_3 = 3U_1U_3$ (3) và $26U_1 + 20U_3 - 120 = 3U_1U_3$ (4). Khử $U_3$ thu được $33U_1^2 - 192U_1 + 240 = 0$ (5), có hai nghiệm $U_1 = 4\,\text{V}$ và $U_1 = \dfrac{20}{11}\,\text{V}$. Loại $U_1 = \dfrac{20}{11}\,\text{V}$ vì khi đó $U_{NM} = U_1 - U_3 = -\dfrac{35}{11}\,\text{V} < 0$ (ngược chiều dòng điện).

Với $U_1 = 4\,\text{V}$, tính được $U_3 = 2\,\text{V}$, $U_2 = 8\,\text{V}$, $U_4 = 10\,\text{V}$, $U_{NM} = 2\,\text{V}$. Từ đó $I_1 = 1\,\text{A}$, $I_2 = 2\,\text{A}$, $I_3 = 2\,\text{A}$, $I_4 = 1\,\text{A}$, $I_5 = I_{NM} = \dfrac{P_{NM}}{U_{NM}} = 1\,\text{A}$.

Do đó: $R_1 = 4\,\Omega$; $R_2 = 4\,\Omega$; $R_3 = 1\,\Omega$; $R_4 = 10\,\Omega$; $R_5 = 1\,\Omega$; $R_b = 1\,\Omega$.

b) Gọi điện trở đoạn $NM$ là $x = R_b + R_5$. Từ hệ phương trình nút:

$$\begin{cases} I_1 + I_5 = I_2 \\ I_5 + I_4 = I_3 \end{cases} \Rightarrow \begin{cases} \dfrac{U_1}{4} + \dfrac{U_1 - U_3}{x} = \dfrac{12 - U_1}{4} \\ \dfrac{U_1 - U_3}{x} + \dfrac{12 - U_3}{10} = \dfrac{U_3}{1} \end{cases} \iff \begin{cases} (2 + x)U_1 - 2U_3 = 6x \\ -10U_1 + (10 + 11x)U_3 = 12x. \end{cases}$$

Giải hệ thu được:

$$U_1 = \frac{66x + 84}{11x + 32} = \frac{1}{\dfrac{11}{66} + \dfrac{18}{66x + 84}} \qquad (6)$$

$$U_3 = \frac{12x + 84}{11x + 32} = \frac{1}{\dfrac{11}{12} - \dfrac{45}{12x + 84}} \qquad (7)$$

$$U_2 = 12 - U_1 \quad (8); \qquad U_4 = 12 - U_3 \quad (9); \qquad I_{NM} = \frac{U_1 - U_3}{x} = \frac{54}{11x + 32} \quad (10).$$

Từ (6), (7), (8), (9), (10), ta nhận thấy khi $x$ tăng (tức là $R_b$ tăng) thì độ sáng của các đèn $Đ_1, Đ_4$ tăng, còn độ sáng của các đèn $Đ_2, Đ_3, Đ_5$ giảm.

*Nhận xét.* Nhiều bạn ở Vĩnh Phúc, Bắc Ninh, Khánh Hòa, Bình Định, Thanh Hóa, Đăk Lăk, Thái Bình, Nghệ An, Hưng Yên có lời giải tốt. *(Nguyễn Văn Thuận)*
