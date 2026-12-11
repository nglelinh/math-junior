---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 336)"
slug: 12-giai-bai-ky-truoc-336
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 340
month: "10"
year: 2005
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/340/12-giai-bai-ky-truoc-336/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Các lớp THCS

### Bài T1/336 (Lớp 6)

**Đề bài:** Không thực hiện phép chia trực tiếp, hãy so sánh các phân số sau:

$$\frac{222221}{222222}, \qquad \frac{444443}{444445}, \qquad \frac{666664}{666667}, \qquad \frac{888885}{888889}.$$

**Lời giải:** Xét phần bù tới $1$ của mỗi phân số rồi quy đồng tử số về $12$:

$$1 - \frac{222221}{222222} = \frac{1}{222222} = \frac{12}{2666664},$$

$$1 - \frac{444443}{444445} = \frac{2}{444445} = \frac{12}{2666670},$$

$$1 - \frac{666664}{666667} = \frac{3}{666667} = \frac{12}{2666668},$$

$$1 - \frac{888885}{888889} = \frac{4}{888889} = \frac{12}{2666667}.$$

Vì $2666664 < 2666667 < 2666668 < 2666670$ nên:

$$\frac{12}{2666664} > \frac{12}{2666667} > \frac{12}{2666668} > \frac{12}{2666670}.$$

Suy ra thứ tự tăng dần của các phân số đã cho là:

$$\frac{222221}{222222} < \frac{888885}{888889} < \frac{666664}{666667} < \frac{444443}{444445}.$$

**Nhận xét:** Có thể giải bằng cách xét nghịch đảo của phần bù tới $1$. Đặt bốn phân số lần lượt là $a, b, c, d$, ta có:

$$\frac{1}{1 - a} = 222222, \quad \frac{1}{1 - b} = 222222 + \frac{1}{2}, \quad \frac{1}{1 - c} = 222222 + \frac{1}{3}, \quad \frac{1}{1 - d} = 222222 + \frac{1}{4},$$

từ đó $\frac{1}{1 - a} < \frac{1}{1 - d} < \frac{1}{1 - c} < \frac{1}{1 - b} \implies a < d < c < b$. Nhiều bạn đọc lớp 6 gửi lời giải chính xác cho bài toán này.

---

### Bài T2/336 (Lớp 7)

**Đề bài:** Cho tam giác $ABC$ có $\widehat{ACB} = 45^\circ$ và $\widehat{A}$ là góc tù. Kẻ tia $BD$ cắt tia đối của tia $CA$ tại $D$ sao cho $\widehat{CBD} = \widehat{ABC}$. Kẻ $AH \perp BD$ tại $H$. Tính $\widehat{CHD}$.

**Lời giải:** *(Theo bạn Lê Trọng Cường, lớp 7B, THCS Nguyễn Chích, Đông Sơn, Thanh Hóa)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gbkt-t2-336.svg' | relative_url }}" alt="Hình vẽ giải bài T2/336">
  <figcaption>Minh họa lời giải bài T2/336: chứng minh $HC$ là phân giác ngoài góc $H$ của $\triangle ABH$</figcaption>
</figure>

Kẻ tia $Ax$ là tia đối của tia $AB$. Do $\triangle ABH$ vuông tại $H$ nên $\widehat{HAx}$ là góc ngoài của $\triangle ABH$ tại đỉnh $A$, suy ra:

$$\widehat{HAx} = 90^\circ + \widehat{ABH} = 90^\circ + 2\widehat{B_1}$$

(với $\widehat{B_1} = \widehat{ABC} = \widehat{CBD}$).

Mặt khác, xét $\triangle ABC$, góc ngoài tại đỉnh $A$ là $\widehat{A_2} = \widehat{CAx}$ thỏa mãn:

$$\widehat{A_2} = \widehat{ACB} + \widehat{ABC} = 45^\circ + \widehat{B_1} = \frac{1}{2}\widehat{HAx}.$$

Suy ra $AC$ là tia phân giác ngoài tại đỉnh $A$ của $\triangle ABH$.

Kết hợp với $BC$ là tia phân giác trong tại đỉnh $B$ của $\triangle ABH$, ta suy ra $C$ là tâm đường tròn bàng tiếp góc $B$ của $\triangle ABH$. Do đó $HC$ là tia phân giác ngoài tại đỉnh $H$ của $\triangle ABH$.

Vì $\widehat{AHD} = 90^\circ$ (do $AH \perp BD$) nên góc ngoài tại $H$ của $\triangle ABH$ là $\widehat{AHD} = 90^\circ$, từ đó:

$$\widehat{CHD} = \frac{1}{2}\widehat{AHD} = 45^\circ.$$

**Nhận xét:** Bài toán có thể mở rộng cho trường hợp $45^\circ < \widehat{A} < 90^\circ$; khi đó $H$ nằm giữa $B$ và $D$, tương tự ta tìm được $\widehat{CHD} = 135^\circ$.

---

### Bài T3/336

**Đề bài:** Có tồn tại hay không một tam giác vuông có độ dài các cạnh là các số nguyên dương mà diện tích của nó là số chính phương?

**Lời giải:** Giả sử tồn tại một tam giác vuông có độ dài ba cạnh nguyên dương $a, b, c$ ($a$ là cạnh huyền) và diện tích $S = \frac{1}{2}bc$ là một số chính phương. Trong tất cả các tam giác vuông thỏa mãn điều kiện đó, chọn tam giác có cạnh huyền $a$ nhỏ nhất.

Khi đó $(a, b, c) = 1$ (vì nếu có ước chung $d > 1$ thì tam giác có các cạnh $\frac{a}{d}, \frac{b}{d}, \frac{c}{d}$ có diện tích $\frac{S}{d^2}$ vẫn là số chính phương mà cạnh huyền nhỏ hơn $a$, vô lí). Do bộ ba Pi-ta-go nguyên thủy, không mất tổng quát có thể viết:

$$a = m^2 + n^2, \qquad b = m^2 - n^2, \qquad c = 2mn$$

với $m, n \in \mathbb{N}^*$, $m > n$, $(m, n) = 1$ và $m, n$ khác tính chẵn lẻ.

Khi đó diện tích tam giác là:

$$S = \frac{1}{2}bc = mn(m - n)(m + n) = k^2 \quad (k \in \mathbb{N}^*).$$

Vì $(m, n) = 1$ và $m, n$ khác tính chẵn lẻ nên bốn số $m, n, m - n, m + n$ đôi một nguyên tố cùng nhau. Tích của chúng là số chính phương nên mỗi số đều là số chính phương:

$$m + n = x^2, \qquad m - n = y^2, \qquad m = z^2, \qquad n = t^2$$

với $x, y, z, t \in \mathbb{N}^*$ và $x > y$.

Từ đây ta có:

$$x^2 + y^2 = 2m = 2z^2 \implies (x + y)^2 + (x - y)^2 = 2(x^2 + y^2) = (2z)^2.$$

Do đó tồn tại một tam giác vuông khác có hai cạnh góc vuông là $x + y$, $x - y$ và cạnh huyền là $2z$. Diện tích của tam giác vuông mới này là:

$$S' = \frac{1}{2}(x + y)(x - y) = \frac{x^2 - y^2}{2} = n = t^2,$$

cũng là một số chính phương! Tuy nhiên cạnh huyền của nó là $2z = 2\sqrt{m} < m^2 + n^2 = a$ (vì $m \ge 2$ nên $m^2 + n^2 > 2\sqrt{m}$), mâu thuẫn với cách chọn $a$ nhỏ nhất.

Vậy không tồn tại tam giác vuông cạnh nguyên nào có diện tích là số chính phương.

---

### Bài T4/336

**Đề bài:** Cho các số dương $a, b, c$. Giải hệ phương trình:

$$\begin{cases} \dfrac{a}{x} - \dfrac{b}{z} = c - zx, \\[8pt] \dfrac{b}{y} - \dfrac{c}{x} = a - xy, \\[8pt] \dfrac{c}{z} - \dfrac{a}{y} = b - yz. \end{cases}$$

**Lời giải:** Điều kiện $x, y, z \ne 0$.

Nhân ba phương trình của hệ lần lượt với $c, a, b$ rồi cộng vế theo vế, ta thấy các phân thức triệt tiêu hết:

$$0 = (c^2 + a^2 + b^2) - (czx + axy + byz) \implies a^2 + b^2 + c^2 = axy + byz + czx. \tag{1}$$

Mặt khác, quy đồng các phân thức hoặc nhân ba phương trình của hệ lần lượt với $xz, xy, yz$ rồi cộng vế theo vế:

$$(az - bx) + (bx - cy) + (cy - az) = (czx + axy + byz) - (z^2x^2 + x^2y^2 + y^2z^2),$$

suy ra:

$$x^2y^2 + y^2z^2 + z^2x^2 = axy + byz + czx. \tag{2}$$

Cộng $(1)$ và $(2)$ vế theo vế rồi chuyển sang một vế, ta được:

$$(a - xy)^2 + (b - yz)^2 + (c - zx)^2 = 0.$$

Do đó:

$$\begin{cases} xy = a, \\ yz = b, \\ zx = c. \end{cases}$$

Nhân cả ba đẳng thức cho $(xyz)^2 = abc \implies xyz = \pm\sqrt{abc}$. Chia cho từng phương trình ta thu được hai nghiệm của hệ là:

$$(x, y, z) = \left(\sqrt{\frac{ac}{b}},\; \sqrt{\frac{ab}{c}},\; \sqrt{\frac{bc}{a}}\right) \quad \text{và} \quad (x, y, z) = \left(-\sqrt{\frac{ac}{b}},\; -\sqrt{\frac{ab}{c}},\; -\sqrt{\frac{bc}{a}}\right).$$

Thử lại trực tiếp thấy cả hai bộ nghiệm đều thỏa mãn hệ đã cho.

---

### Bài T5/336

**Đề bài:** Cho hai số dương $a, b$ thỏa mãn $a^2 + b^2 = 1$. Chứng minh rằng:

$$\frac{1}{a} + \frac{1}{b} - \left(\sqrt{\frac{a}{b}} - \sqrt{\frac{b}{a}}\right)^2 \ge 2\sqrt{2}.$$

**Lời giải:** Đặt $A$ là vế trái của bất đẳng thức. Khai triển bình phương và sử dụng $a^2 + b^2 = 1$:

$$A = \frac{1}{a} + \frac{1}{b} - \left(\frac{a}{b} - 2 + \frac{b}{a}\right) = \frac{1 - b}{a} + \frac{1 - a}{b} + 2 = \frac{1 + a - b}{a} + \frac{1 - a + b}{b}.$$

Vì $a^2 + b^2 = 1$ và $a, b > 0$ nên $a < 1$ và $b < 1$, suy ra $1 + a - b > 0$ và $1 - a + b > 0$. Áp dụng bất đẳng thức Cô-si cho hai số dương:

$$A \ge 2\sqrt{\frac{(1 + a - b)(1 - a + b)}{ab}} = 2\sqrt{\frac{1 - (a - b)^2}{ab}} = 2\sqrt{\frac{(a^2 + b^2) - (a^2 - 2ab + b^2)}{ab}} = 2\sqrt{\frac{2ab}{ab}} = 2\sqrt{2}.$$

Đẳng thức xảy ra khi và chỉ khi $\frac{1 + a - b}{a} = \frac{1 - a + b}{b}$ và $a^2 + b^2 = 1$, tức là $a = b = \frac{1}{\sqrt{2}}$.

---

### Bài T6/336

**Đề bài:** Cho tam giác nhọn $ABC$ có trực tâm $H$. Chứng minh rằng:

$$\frac{HA}{BC} + \frac{HB}{CA} + \frac{HC}{AB} \ge \sqrt{3}.$$

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gbkt-t6-336.svg' | relative_url }}" alt="Hình vẽ giải bài T6/336">
  <figcaption>Tam giác nhọn $ABC$ với ba đường cao $AD, BE, CF$ đồng quy tại trực tâm $H$</figcaption>
</figure>

Đặt $BC = a$, $CA = b$, $AB = c$ và $HA = x$, $HB = y$, $HC = z$. Gọi $AD, BE, CF$ là ba đường cao của tam giác nhọn $ABC$.

Vì $H$ là trực tâm của tam giác nhọn $ABC$ nên tứ giác $AEHF$ nội tiếp, suy ra $\widehat{BHC} = \widehat{EHF} = 180^\circ - \widehat{BAC}$. Do đó $\sin\widehat{BHC} = \sin A$, và ta có:

$$S_{HBC} = \frac{1}{2} HB \cdot HC \sin\widehat{BHC} = \frac{1}{2} yz \sin A, \qquad S_{ABC} = \frac{1}{2} bc \sin A \implies \frac{yz}{bc} = \frac{S_{HBC}}{S_{ABC}}.$$

Hoàn toàn tương tự:

$$\frac{zx}{ca} = \frac{S_{HCA}}{S_{ABC}}, \qquad \frac{xy}{ab} = \frac{S_{HAB}}{S_{ABC}}.$$

Cộng ba đẳng thức lại, vì $H$ nằm trong tam giác nhọn $ABC$ nên $S_{HBC} + S_{HCA} + S_{HAB} = S_{ABC}$, suy ra:

$$\frac{xy}{ab} + \frac{yz}{bc} + \frac{zx}{ca} = 1.$$

Áp dụng bất đẳng thức quen thuộc $(u + v + w)^2 \ge 3(uv + vw + wu)$ với $u = \frac{x}{a}$, $v = \frac{y}{b}$, $w = \frac{z}{c}$:

$$\left(\frac{x}{a} + \frac{y}{b} + \frac{z}{c}\right)^2 \ge 3\left(\frac{xy}{ab} + \frac{yz}{bc} + \frac{zx}{ca}\right) = 3.$$

Lấy căn bậc hai hai vế (các tỉ số đều dương) ta được:

$$\frac{HA}{BC} + \frac{HB}{CA} + \frac{HC}{AB} \ge \sqrt{3}.$$

Đẳng thức xảy ra khi và chỉ khi $\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$, tức là $\triangle ABC$ đều.

---

### Bài T7/336

**Đề bài:** Cho tam giác $ABC$ có độ dài các cạnh là $a, b, c$. Điểm $M$ nằm trong tam giác có khoảng cách đến các cạnh $BC, CA, AB$ lần lượt là $h_a, h_b, h_c$. Tìm giá trị lớn nhất của tích $h_a h_b h_c$.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gbkt-t7-336.svg' | relative_url }}" alt="Hình vẽ giải bài T7/336">
  <figcaption>Điểm $M$ nằm trong $\triangle ABC$ với các khoảng cách $h_a, h_b, h_c$ đến ba cạnh</figcaption>
</figure>

Gọi $S$ là diện tích và $p = \frac{a + b + c}{2}$ là nửa chu vi của tam giác $ABC$. Vì $M$ nằm trong tam giác nên:

$$S_{MBC} + S_{MCA} + S_{MAB} = S \implies a h_a + b h_b + c h_c = 2S.$$

Áp dụng bất đẳng thức Cô-si cho ba số dương $a h_a, b h_b, c h_c$:

$$2S = a h_a + b h_b + c h_c \ge 3\sqrt[3]{abc \cdot h_a h_b h_c}.$$

Lập phương hai vế ta suy ra:

$$h_a h_b h_c \le \frac{8S^3}{27abc} = \frac{8\big(\sqrt{p(p - a)(p - b)(p - c)}\big)^3}{27abc}.$$

Đẳng thức xảy ra khi và chỉ khi:

$$a h_a = b h_b = c h_c \iff S_{MBC} = S_{MCA} = S_{MAB} \iff M \text{ là trọng tâm của } \triangle ABC.$$

Vậy $\max(h_a h_b h_c) = \dfrac{8S^3}{27abc}$, đạt được khi $M$ là trọng tâm tam giác $ABC$.

---

## Các lớp THPT

### Bài T8/336

**Đề bài:** Cho $p$ là số nguyên tố lẻ và đa thức $Q(x) = (p - 1)x^p - x - 1$. Chứng minh rằng tồn tại vô hạn số nguyên dương $a$ sao cho $p^p \mid Q(a)$.

**Lời giải:** Xét tập hợp $A = \{1, 2, \dots, p^p\}$ gồm $p^p$ số nguyên dương liên tiếp. Ta chứng minh rằng với mọi $u, v \in A$, nếu $Q(u) \equiv Q(v) \pmod{p^p}$ thì $u = v$.

Thật vậy, giả sử $Q(u) \equiv Q(v) \pmod{p^p}$. Trước hết, xét theo mô-đun $p$: theo định lí Fermat nhỏ, $u^p \equiv u \pmod{p}$ và $v^p \equiv v \pmod{p}$, nên:

$$Q(u) = (p - 1)u^p - u - 1 \equiv -u - u - 1 = -2u - 1 \pmod{p}.$$

Tương tự $Q(v) \equiv -2v - 1 \pmod{p}$. Từ $Q(u) \equiv Q(v) \pmod{p}$ suy ra $2(u - v) \equiv 0 \pmod{p}$. Vì $p$ là số nguyên tố lẻ nên $u \equiv v \pmod{p}$.

Đặt $u = v + kp$ ($k \in \mathbb{Z}$). Khi đó:

$$Q(u) - Q(v) = (p - 1)(u^p - v^p) - (u - v) = (u - v)\Big[(p - 1)(u^{p-1} + u^{p-2}v + \dots + v^{p-1}) - 1\Big].$$

Vì $u \equiv v \pmod{p}$ nên:

$$u^{p-1} + u^{p-2}v + \dots + v^{p-1} \equiv p \cdot v^{p-1} \equiv 0 \pmod{p}.$$

Do đó biểu thức trong ngoặc vuông thỏa mãn:

$$(p - 1)(u^{p-1} + u^{p-2}v + \dots + v^{p-1}) - 1 \equiv -1 \not\equiv 0 \pmod{p},$$

tức là nó nguyên tố cùng nhau với $p$. Từ $p^p \mid (Q(u) - Q(v))$ suy ra $p^p \mid (u - v)$. Vì $u, v \in \{1, 2, \dots, p^p\}$ nên bắt buộc $u = v$.

Như vậy $p^p$ giá trị $Q(1), Q(2), \dots, Q(p^p)$ đôi một không đồng dư nhau theo mô-đun $p^p$, nên chúng lập thành một hệ thặng dư đầy đủ mô-đun $p^p$. Suy ra tồn tại duy nhất $a_0 \in \{1, 2, \dots, p^p\}$ sao cho $p^p \mid Q(a_0)$.

Với mọi $k \in \mathbb{N}$, đặt $a_k = a_0 + k p^p$, ta có $Q(a_k) \equiv Q(a_0) \equiv 0 \pmod{p^p}$. Vậy tồn tại vô hạn số nguyên dương $a$ sao cho $p^p \mid Q(a)$.

---

### Bài T9/336

**Đề bài:** Cho các số dương $a, b, c$ với $a \le 1$. Giải phương trình:

$$x^4 + 4ax^3 + 6b^2 x^2 + 4c^3 x + 1 = 0,$$

biết rằng phương trình có $4$ nghiệm thực.

**Lời giải:** Gọi $x_1, x_2, x_3, x_4$ là $4$ nghiệm thực của phương trình. Vì các hệ số $1, 4a, 6b^2, 4c^3, 1$ đều dương nên phương trình không có nghiệm không âm; do đó cả bốn nghiệm đều âm. Đặt $t_i = -x_i > 0$ ($i = 1, 2, 3, 4$).

Theo định lí Vi-ét, ta có:

$$t_1 + t_2 + t_3 + t_4 = 4a, \qquad t_1 t_2 t_3 t_4 = 1.$$

Áp dụng bất đẳng thức Cô-si cho bốn số dương $t_1, t_2, t_3, t_4$:

$$4a = t_1 + t_2 + t_3 + t_4 \ge 4\sqrt[4]{t_1 t_2 t_3 t_4} = 4 \implies a \ge 1.$$

Kết hợp với giả thiết $a \le 1$, suy ra $a = 1$ và đẳng thức trong bất đẳng thức Cô-si phải xảy ra, tức là:

$$t_1 = t_2 = t_3 = t_4 = 1 \implies x_1 = x_2 = x_3 = x_4 = -1.$$

Khi đó phương trình phải trùng với $(x + 1)^4 = x^4 + 4x^3 + 6x^2 + 4x + 1 = 0$ (tức $a = b = c = 1$). Vậy nghiệm duy nhất của phương trình là $x = -1$.

---

### Bài T10/336

**Đề bài:** Với $n \in \mathbb{N}^*$, tính tổng:

$$S = \frac{1}{2} C_{2n}^1 - \frac{1}{3} C_{2n}^2 + \frac{1}{4} C_{2n}^3 - \dots - \frac{1}{2n+1} C_{2n}^{2n}.$$

**Lời giải:** Với mọi $k \in \{2, 3, \dots, 2n + 1\}$, ta có đẳng thức tổ hợp:

$$\frac{1}{k} C_{2n}^{k-1} = \frac{1}{k} \cdot \frac{(2n)!}{(k-1)!(2n - k + 1)!} = \frac{1}{2n + 1} \cdot \frac{(2n + 1)!}{k!(2n + 1 - k)!} = \frac{1}{2n + 1} C_{2n+1}^k.$$

Thay vào biểu thức của $S$:

$$S = \sum_{k=2}^{2n+1} (-1)^k \frac{1}{k} C_{2n}^{k-1} = \frac{1}{2n + 1} \sum_{k=2}^{2n+1} (-1)^k C_{2n+1}^k.$$

Mặt khác, theo khai triển nhị thức Niu-tơn:

$$0 = (1 - 1)^{2n+1} = C_{2n+1}^0 - C_{2n+1}^1 + \sum_{k=2}^{2n+1} (-1)^k C_{2n+1}^k = 1 - (2n + 1) + \sum_{k=2}^{2n+1} (-1)^k C_{2n+1}^k.$$

Suy ra $\sum_{k=2}^{2n+1} (-1)^k C_{2n+1}^k = 2n$, và do đó:

$$S = \frac{2n}{2n + 1}.$$

*(Chú thích: Có thể tính $S$ bằng tích phân $\int_0^1 x(1 - x)^{2n}\,dx$ cho cùng kết quả $\frac{2n}{2n+1}$; trong bản in gốc dòng cuối bị lỗi in thiếu hệ số $2$ ở mẫu thành $\frac{2n}{n+1}$.)*

---

### Bài T11/336

**Đề bài:** Chứng minh rằng trong mọi tam giác $ABC$, ta đều có:

a) $\cos A + \cos B + \cos C + \cot A + \cot B + \cot C \ge \dfrac{3}{2} + \sqrt{3}$;

b) $\sqrt{3}(\cos A + \cos B + \cos C) + \cot\dfrac{A}{2} + \cot\dfrac{B}{2} + \cot\dfrac{C}{2} \ge \dfrac{9\sqrt{3}}{2}$.

**Lời giải:** *(Theo bạn Vũ Văn Quang, lớp 12A1, THPT chuyên Vĩnh Phúc)*

Nhắc lại các hệ thức lượng giác quen thuộc trong tam giác $ABC$:

$$\cos A + \cos B + \cos C = 1 + 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}, \qquad \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}.$$

**a)** Sử dụng đồng nhất thức:

$$\cot A + \cot B + \cot C = \frac{\sin A}{2\sin B\sin C} + \frac{\sin B}{2\sin C\sin A} + \frac{\sin C}{2\sin A\sin B}$$

(vì $\cot B + \cot C = \frac{\sin(B + C)}{\sin B\sin C} = \frac{\sin A}{\sin B\sin C}$, cộng ba đẳng thức tương tự rồi chia $2$).

Áp dụng bất đẳng thức Cô-si cho bốn số dương:

$$\frac{\sin A}{2\sin B\sin C} + \frac{\sin B}{2\sin C\sin A} + \frac{\sin C}{2\sin A\sin B} + \frac{8}{\sqrt{3}}\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$$

$$\ge 4\sqrt[4]{\frac{1}{8\sin A\sin B\sin C} \cdot \frac{8}{\sqrt{3}}\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} = 4\sqrt[4]{\frac{1}{8\sqrt{3}\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}}}.$$

Vì $\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \le \left(\frac{\sqrt{3}}{2}\right)^3 = \frac{3\sqrt{3}}{8}$, vế phải không nhỏ hơn:

$$4\sqrt[4]{\frac{1}{8\sqrt{3} \cdot \frac{3\sqrt{3}}{8}}} = 4\sqrt[4]{\frac{1}{9}} = \frac{4}{\sqrt{3}}.$$

Từ đó:

$$\cot A + \cot B + \cot C \ge \frac{4}{\sqrt{3}} - \frac{8}{\sqrt{3}}\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

Cộng với $\cos A + \cos B + \cos C = 1 + 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$, ta thu được:

$$\sum \cos A + \sum \cot A \ge 1 + \frac{4}{\sqrt{3}} - \left(\frac{8}{\sqrt{3}} - 4\right)\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

Do $\frac{8}{\sqrt{3}} - 4 > 0$ và $\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}$, suy ra:

$$\sum \cos A + \sum \cot A \ge 1 + \frac{4}{\sqrt{3}} - \left(\frac{8}{\sqrt{3}} - 4\right)\frac{1}{8} = \frac{3}{2} + \sqrt{3}.$$

**b)** Sử dụng các hệ thức lượng giác quen thuộc trong tam giác $ABC$ với nửa chu vi $p$, bán kính đường tròn ngoại tiếp $R$ và nội tiếp $r$:

$$\cos A + \cos B + \cos C = 1 + \frac{r}{R}, \qquad \cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2} = \frac{\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} = \frac{p}{r}.$$

Do đó:

$$\sqrt{3}\sum\cos A + \sum\cot\frac{A}{2} = \sqrt{3}\left(1 + \frac{r}{R}\right) + \frac{p}{r}.$$

Theo bất đẳng thức Gerretsen / Blundon (hoặc $p \ge 3\sqrt{3}r + \text{...}$, cụ thể $p^2 \ge 16Rr - 5r^2$ và $R \ge 2r$), ta có:

$$\frac{p}{r} \ge \sqrt{\frac{16R}{r} - 5}.$$

Đặt $t = \frac{r}{R} \in \left(0, \frac{1}{2}\right]$, cần chứng minh:

$$\sqrt{3}(1 + t) + \sqrt{\frac{16}{t} - 5} \ge \frac{9\sqrt{3}}{2} \iff \sqrt{\frac{16}{t} - 5} \ge \sqrt{3}\left(\frac{7}{2} - t\right).$$

Bình phương hai vế (đều dương vì $t \le \frac{1}{2}$):

$$\frac{16}{t} - 5 \ge 3\left(\frac{49}{4} - 7t + t^2\right) \iff 12t^3 - 84t^2 + 167t - 64 \le 0$$

$$\iff (2t - 1)(6t^2 - 39t + 64) \le 0.$$

Điều này luôn đúng vì $2t - 1 \le 0$ và $6t^2 - 39t + 64 = 6\left(t - \frac{13}{4}\right)^2 + \frac{5}{8} > 0$.

Đẳng thức ở cả hai câu a) và b) đều xảy ra khi và chỉ khi tam giác $ABC$ đều.

---

### Bài T12/336

**Đề bài:** Cho tứ diện $ABCD$ và điểm $M$ nằm trong tam giác $ABC$. Qua $M$ dựng các mặt phẳng song song với các mặt $(DBC), (DCA), (DAB)$ lần lượt cắt các cạnh $DA, DB, DC$ tại $A', B', C'$. Chứng minh rằng khi $M$ thay đổi trong tam giác $ABC$, mặt cầu ngoại tiếp tứ diện $DA'B'C'$ luôn đi qua một điểm cố định khác $D$.

**Lời giải:** Đổi tên đỉnh $D$ thành $O$ để thuận tiện (tứ diện $OABC$, $A' \in OA$, $B' \in OB$, $C' \in OC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gbkt-t12-336-h1.svg' | relative_url }}" alt="Hình 1 giải bài T12/336">
  <figcaption>Hình 1: Bổ đề về tập hợp tâm mặt cầu $(OABC)$ trên tam diện $Oxyz$</figcaption>
</figure>

**Bổ đề 1:** Cho điểm $O$ cố định, véc-tơ $\vec{a} \ne \vec{0}$ và số thực $k$. Tập hợp các điểm $M$ trong không gian thỏa mãn $\overrightarrow{OM} \cdot \vec{a} = k$ là một mặt phẳng vuông góc với giá của $\vec{a}$.

**Bổ đề 2:** Cho tam diện $Oxyz$ cố định và ba số thực $a, b, c$ không đồng thời bằng $0$. Các điểm $A \in Ox, B \in Oy, C \in Oz$ (khác $O$) thay đổi sao cho:

$$a \cdot OA + b \cdot OB + c \cdot OC = 1.$$

Khi đó tâm $I$ của mặt cầu ngoại tiếp tứ diện $OABC$ luôn nằm trên một mặt phẳng cố định $(P)$ không đi qua $O$, và mặt cầu $(OABC)$ luôn đi qua điểm cố định $N$ là điểm đối xứng của $O$ qua $(P)$.

*Chứng minh Bổ đề 2:* Gọi $\vec{e}_1, \vec{e}_2, \vec{e}_3$ lần lượt là các véc-tơ đơn vị trên các tia $Ox, Oy, Oz$. Vì $I$ là tâm mặt cầu ngoại tiếp tứ diện $OABC$ nên hình chiếu của $I$ lên $Ox, Oy, Oz$ lần lượt là trung điểm của $OA, OB, OC$. Do đó:

$$\overrightarrow{OI} \cdot \vec{e}_1 = \frac{1}{2} OA, \qquad \overrightarrow{OI} \cdot \vec{e}_2 = \frac{1}{2} OB, \qquad \overrightarrow{OI} \cdot \vec{e}_3 = \frac{1}{2} OC.$$

Nhân ba đẳng thức lần lượt với $a, b, c$ rồi cộng lại, ta thu được:

$$\overrightarrow{OI} \cdot (a\vec{e}_1 + b\vec{e}_2 + c\vec{e}_3) = \frac{1}{2}(a \cdot OA + b \cdot OB + c \cdot OC) = \frac{1}{2}.$$

Vì $\vec{e}_1, \vec{e}_2, \vec{e}_3$ không đồng phẳng và $a, b, c$ không đồng thời bằng $0$ nên véc-tơ $\vec{u} = a\vec{e}_1 + b\vec{e}_2 + c\vec{e}_3 \ne \vec{0}$ cố định. Theo Bổ đề 1, $I$ luôn thuộc mặt phẳng cố định $(P)$ xác định bởi $\overrightarrow{OI} \cdot \vec{u} = \frac{1}{2}$. Vì $\frac{1}{2} \ne 0$ nên $O \notin (P)$. Gọi $N$ là điểm đối xứng của $O$ qua $(P)$, ta có $N \ne O$ cố định và $IN = IO$ với mọi vị trí của $I \in (P)$, tức mặt cầu $(OABC)$ luôn đi qua $N$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gbkt-t12-336-h2.svg' | relative_url }}" alt="Hình 2 giải bài T12/336">
  <figcaption>Hình 2: Áp dụng bổ đề cho tứ diện $OA'B'C'$ với hệ thức $\frac{OA'}{OA} + \frac{OB'}{OB} + \frac{OC'}{OC} = 1$</figcaption>
</figure>

**Áp dụng vào bài toán:** Do các mặt phẳng qua $M$ lần lượt song song với $(OBC), (OCA), (OAB)$ cắt $OA, OB, OC$ tại $A', B', C'$, ta có đẳng thức tỉ số thể tích (hoặc định lí Ta-lét trong không gian):

$$\frac{OA'}{OA} = \frac{d(M, (OBC))}{d(A, (OBC))} = \frac{S_{MBC}}{S_{ABC}}, \qquad \frac{OB'}{OB} = \frac{S_{MCA}}{S_{ABC}}, \qquad \frac{OC'}{OC} = \frac{S_{MAB}}{S_{ABC}}.$$

Cộng ba đẳng thức lại, vì $M$ nằm trong tam giác $ABC$:

$$\frac{1}{OA} \cdot OA' + \frac{1}{OB} \cdot OB' + \frac{1}{OC} \cdot OC' = \frac{S_{MBC} + S_{MCA} + S_{MAB}}{S_{ABC}} = 1.$$

Đặt $a = \frac{1}{OA}, b = \frac{1}{OB}, c = \frac{1}{OC}$ đều là các hằng số dương cố định. Áp dụng Bổ đề 2 cho tam diện $OABC$ và ba điểm $A', B', C'$, ta suy ra mặt cầu ngoại tiếp tứ diện $OA'B'C'$ (tức $DA'B'C'$) luôn đi qua một điểm cố định khác $D$.

---

## Vật lí

### Bài L1/336

**Đề bài:** Một thanh dẫn đồng nhất $BC$ có chiều dài $l$, điện trở $R$, hai đầu $B, C$ nối đất. Một chùm electron rộng đập đều vào thanh sao cho cường độ dòng điện tổng cộng chạy từ thanh xuống đất là $I$. Gọi $A$ là trung điểm của thanh. Tính hiệu điện thế $U_{AB}$ giữa $A$ và $B$.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gbkt-l1-336.svg' | relative_url }}" alt="Hình vẽ giải bài L1/336">
  <figcaption>Phân bố dòng điện trên thanh dẫn đồng nhất $BC$ hai đầu nối đất</figcaption>
</figure>

Do tính đối xứng của thanh $BC$ và chùm electron rơi đều, dòng điện chạy xuống đất ở mỗi đầu $B$ và $C$ đều bằng $\frac{I}{2}$, có chiều đi từ hai đầu $B, C$ về trung điểm $A$ (vì thanh nhận thêm electron, tích điện âm và dòng điện quy ước đi từ đất vào hai đầu $B, C$ hướng về $A$).

Chọn trục tọa độ $Ox$ dọc theo thanh, gốc $O$ trùng với trung điểm $A$, chiều dương hướng về $B$. Xét một điểm trên đoạn $AB$ có tọa độ $x$ ($0 \le x \le \frac{l}{2}$). Lượng electron đập vào đoạn từ $A$ đến $x$ tỉ lệ thuận với $x$, nên cường độ dòng điện chạy qua tiết diện tại tọa độ $x$ (hướng từ $B$ về $A$) là:

$$i(x) = \frac{I}{2} \cdot \frac{x}{l/2} = \frac{Ix}{l}.$$

Xét một đoạn nhỏ $dx$ ở tọa độ $x$, điện trở của nó là $dR = \frac{R}{l}\,dx$. Hiệu điện thế trên đoạn $dx$ theo chiều dòng điện (từ $x + dx$ đến $x$) là:

$$dU = i(x)\,dR = \frac{Ix}{l} \cdot \frac{R}{l}\,dx = \frac{IR}{l^2} x\,dx.$$

Vì dòng điện chạy từ $B$ về $A$ nên điện thế tại $B$ cao hơn điện thế tại $A$ ($V_B > V_A$). Do đó:

$$U_{AB} = V_A - V_B = -\int_0^{l/2} \frac{IR}{l^2} x\,dx = -\left.\frac{IR}{l^2} \cdot \frac{x^2}{2}\right|_0^{l/2} = -\frac{IR}{8}.$$

---

### Bài L2/336

**Đề bài:** Một tụ điện phẳng trong chân không có điện dung $C$, khoảng cách giữa hai bản $1$ và $2$ là $d$, hai bản được nối tắt với nhau bằng một dây dẫn. Một bản kim loại phẳng mỏng, cùng kích thước với hai bản tụ, mang điện tích $+q$ ban đầu đặt rất sát bản $1$. Tính công tối thiểu của ngoại lực cần thực hiện để dịch chuyển bản tích điện đó đến vị trí cách đều hai bản $1$ và $2$.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/gbkt-l2-336.svg' | relative_url }}" alt="Hình vẽ giải bài L2/336">
  <figcaption>Bản kim loại tích điện $+q$ dịch chuyển giữa hai bản tụ phẳng nối tắt</figcaption>
</figure>

Gọi $S$ là diện tích mỗi bản tụ; điện dung của tụ là $C = \dfrac{\varepsilon_0 S}{d}$.

Khi bản mang điện tích $+q$ ở vị trí cách bản $1$ một khoảng $x$ ($0 \le x \le \frac{d}{2}$), hai bản $1$ và $2$ bị nhiễm điện hưởng ứng lần lượt các điện tích $q_1$ và $q_2$ sao cho $q_1 + q_2 = -q$.

Cường độ điện trường do riêng bản tích điện $+q$ gây ra ở hai phía của nó có độ lớn $E_0 = \dfrac{q}{2\varepsilon_0 S}$. Gọi $\vec{E}$ là cường độ điện trường do hai bản $1, 2$ gây ra trong khoảng giữa hai bản (hướng từ bản $2$ sang bản $1$ nếu $|q_1| > |q_2|$). Khi đó:
- Trong khoảng giữa bản $1$ và bản $+q$ (bề rộng $x$), điện trường tổng hợp hướng sang bản $1$ có độ lớn $E_1 = E_0 + E$.
- Trong khoảng giữa bản $+q$ và bản $2$ (bề rộng $d - x$), điện trường tổng hợp hướng sang bản $2$ có độ lớn $E_2 = E_0 - E$.

Do hai bản $1$ và $2$ nối tắt với nhau nên hiệu điện thế giữa chúng bằng $0$:

$$U_{12} = -E_1 x + E_2 (d - x) = 0 \implies (E_0 + E)x = (E_0 - E)(d - x)$$

$$\implies E \cdot d = E_0(d - 2x) \implies E = E_0\left(1 - \frac{2x}{d}\right).$$

Lực điện do hai bản $1, 2$ tác dụng lên bản tích điện $+q$ hướng về phía bản $1$ có độ lớn:

$$F_{\text{đ}}(x) = q E = q E_0\left(1 - \frac{2x}{d}\right).$$

Để dịch chuyển chậm bản $+q$ từ $x = 0$ đến $x = \frac{d}{2}$, ngoại lực tối thiểu phải cân bằng với lực điện, nên công tối thiểu cần thực hiện là:

$$A = \int_0^{d/2} q E_0\left(1 - \frac{2x}{d}\right) dx = q E_0 \left[x - \frac{x^2}{d}\right]_0^{d/2} = q E_0 \left(\frac{d}{2} - \frac{d}{4}\right) = \frac{q E_0 d}{4}.$$

Thay $E_0 = \dfrac{q}{2\varepsilon_0 S}$ và $C = \dfrac{\varepsilon_0 S}{d}$, ta được:

$$A = \frac{q^2 d}{8\varepsilon_0 S} = \frac{q^2}{8C}.$$
