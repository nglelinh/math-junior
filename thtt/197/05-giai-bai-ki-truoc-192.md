---
layout: thtt_article
title: "Giải các bài toán kì trước (T1/192 – T10/192, L1/192 – L2/192)"
slug: "05-giai-bai-ki-truoc-192"
section: "Giải bài kì trước"
author: "Tố Nguyên, Đặng Viễn, Vũ Kim Thủy, Nguyễn Khắc Minh, Nguyễn Văn Mậu, Lê Thống Nhất, MT, OK"
issue: 197
month: 11
year: 1993
magazine_pages: "6–10, 12"
lang: vi
permalink: /thtt/197/05-giai-bai-ki-truoc-192/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kì trước">
</figure>

### Bài T1/192

*Cho $A = \underbrace{9\ldots 9}_{1993\text{ chữ số } 9}$. So sánh tổng các chữ số của số $A^2$ với tổng các chữ số của $A$.*

**Lời giải:** *(của Phạm Mạnh Quang, 9T3, Lam Sơn, Thanh Hóa)*

Ta giải bài toán tổng quát sau:

*Cho $A = \underbrace{99\ldots 9}_{n\text{ chữ số } 9},\; n \in \mathbb{N}^*$. So sánh tổng các chữ số của $A^2$ với tổng các chữ số của $A$.*

Ta có tổng các chữ số của $A$ là $9n \quad (1)$.

Mặt khác:

$$\begin{aligned}
A^2 &= (A^2 - 1) + 1 = (A - 1)(A + 1) + 1 \\
&= (99\ldots 9 - 1)(99\ldots 9 + 1) + 1 \\
&= \underbrace{(99\ldots 98)}_{n-1\text{ chữ số } 9}\cdot \underbrace{(10\ldots 0)}_{n\text{ chữ số } 0} + 1 \\
&= \underbrace{99\ldots 9}_{n-1}8\underbrace{00\ldots 0}_{n-1}1 \qquad (2)
\end{aligned}$$

Từ $(2)$ rõ ràng tổng các chữ số của $A^2$ là:

$$9(n - 1) + 8 + 1 = 9n \qquad (3).$$

So sánh $(1)$ và $(3)$ ta có: $A$ và $A^2$ có tổng các chữ số bằng nhau.

Với $n = 1993$ ta có lời giải của bài toán đã cho.

**Nhận xét:** Có 169 lời giải gửi tới tòa soạn. Tất cả đều tốt. Trong đó *Hà Nội*: 40; *Thanh Hóa*: 38; *Thái Bình*: 13; *Quảng Ngãi*: 8; *Vĩnh Phú*: 8; *Nghệ An*: 8; *Hà Tây*: 6; *Hải Phòng*: 6; *Minh Hải*: 4; *Hà Tĩnh*: 4; *Bình Định*: 3; *Thừa Thiên – Huế*: 3; *Quảng Trị*: 3; *Hải Hưng*: 3; *Nam Hà*: 3; *Hòa Bình*: 2; *Tuyên Quang*: 2; *Ninh Bình*: 2; *Bà Rịa – Vũng Tàu*: 2; *Đắk Lắk*: 2; *Quảng Bình*: 2; *Hà Bắc*: 2; *Bắc Thái*: 1; *Khánh Hòa*: 1; *Đồng Nai*: 1; *Bình Thuận*: 1; *Phú Yên*: 1.

*TỐ NGUYÊN*

---

### Bài T2/192

*Giải phương trình:*

$$\sqrt{5 - x^6} - \sqrt[3]{3x^4 - 2} = 1.$$

**Lời giải:** Ta có $x^4 = |x|^4$ và $x^6 = |x|^6$ nên với $|x| > 1$ thì $x^4, x^6$ đều $> 1$; với $|x| < 1$ thì $x^4, x^6$ đều $< 1$. Xảy ra:

1. $|x| = 1$. Ta có các nghiệm $x_1 = 1;\; x_2 = -1$.
2. $|x| > 1$. Suy ra $0 \leqslant 5 - x^6 < 4$ hay $\sqrt{5 - x^6} < 2$. Trong khi đó $3x^4 - 2 > 1$ hay $\sqrt[3]{3x^4 - 2} > 1$ nên $\text{VT} < 1 < \text{VP}$, không có nghiệm.
3. $|x| < 1$. Suy ra $5 - x^6 > 4$ hay $\sqrt{5 - x^6} > 1$. Trong khi đó $3x^4 - 2 < 1$ hay $\sqrt[3]{3x^4 - 2} < 1$ nên $\text{VT} > 1 = \text{VP}$, không có nghiệm.

Vậy phương trình có hai nghiệm là $x_1 = 1;\; x_2 = -1$.

**Nhận xét:** Nhìn chung các bạn đều giải đúng (tuy có một vài bạn bỏ sót nghiệm $-1$ hoặc trình bày thiếu chặt chẽ). Các bạn sau đây có lời giải tốt: *Nguyễn Lê Lực* (7A, PTCS Đầm Dơi – Minh Hải), *Phan Văn Thanh* (7A Đông Sơn, Thanh Hóa), *Nguyễn Thị Hải Yến* (9 chuyên toán Quảng Trị), *Trần Phan Ninh* (8CT, PTCS Phan Chu Trinh, Buôn Ma Thuột – Đắk Lắk), *Nguyễn Hoài Đức* (9 TPTCS Trưng Vương – Hà Nội), *Phan Mạnh Quang* (9T3 Lam Sơn – Thanh Hóa), *Nguyễn Thanh Hà* (9A chuyên Tuyên Quang).

*ĐẶNG VIỄN*

---

### Bài T3/192

*Cho tứ giác $ABCD$ có các cạnh đối diện kéo dài $AD$ và $BC$, $AB$ và $DC$ cắt nhau tại các điểm tương ứng là $E$ và $F$. Chứng minh rằng điều kiện cần và đủ để tứ giác $ABCD$ nội tiếp trong một đường tròn là:*

$$EA \cdot ED + FA \cdot FB = EF^2.$$

**Lời giải:**

*Điều kiện cần:* Giả sử tứ giác $ABCD$ nội tiếp. Dựng đường tròn $(ABE)$ cắt $EF$ tại $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-05-t3.svg' | relative_url }}" alt="Hình Bài T3/192: Tứ giác nội tiếp ABCD, E = AD ∩ BC, F = AB ∩ DC, đường tròn (ABE) cắt EF tại M">
  <figcaption>Hình Bài T3/192</figcaption>
</figure>

Ta có $\widehat{CBA} = \widehat{ADF}$. Lại có $\widehat{CBA} = \widehat{EMA}$. Nên $\widehat{EMA} = \widehat{FDA}$. Suy ra $MADF$ là tứ giác nội tiếp.

$$\implies \triangle EMA \backsim \triangle EDF.$$

Mặt khác $\triangle FAM \backsim \triangle FEB$. Do đó:

$$EA \cdot ED + FA \cdot FB = EM \cdot EF + FM \cdot EF = EF^2.$$

*Điều kiện đủ:* Giả sử $EA \cdot ED + FA \cdot FB = EF^2$. Dựng hai đường tròn $(ABE)$ và $(DAF)$ cắt $EF$ tại $M$ và $N$ tương ứng (bạn đọc tự vẽ hình). Suy ra:

$$EA \cdot ED + FA \cdot FB = EN \cdot EF + FM \cdot EF = EF^2 \implies EN + FM = EF \implies M \equiv N.$$

Từ đó:

$$\left.\begin{aligned} \widehat{EMA} &= \widehat{ABC} \\ \widehat{EMA} &= \widehat{ADF} \end{aligned}\right\} \implies \widehat{ABC} = \widehat{ADF}.$$

Vậy tứ giác $ABCD$ nội tiếp được (đpcm).

**Nhận xét:** Các bạn có lời giải tốt: *Trương Thuận* 9A, *Phan Ngọc Hiển*, Minh Hải; *Lê Nam Hải* 9T, Đoàn Thị Điểm, Cần Thơ; *Nguyễn Trung Dũng* 9T Lê Quý Đôn, Bà Rịa – Vũng Tàu; *Mai Quang Trí* 9B Quang Trung, Tây Sơn, Bình Định; *Nguyễn Phụng Minh*, 9CT Quốc học, Thừa Thiên – Huế; *Nguyễn Thị Hải Yến*, 9T Chuyên Quảng Trị; *Phan Duy Hùng* 9CT Đào Duy Từ, Quảng Bình; *Lê Thị Ngọc Hoa* 9 NK Kỳ Anh, Hà Tĩnh; *Nguyễn Lộc*, *Phạm Lê Sơn* 9T3, Lam Sơn, *Đỗ Quang Thơ*, 8CT Đông Sơn, Thanh Hóa; *Nguyễn Quốc Tuấn*, 9T Trần Đăng Ninh, Nam Định, Nam Hà; *Bùi Quang Minh* 8A1 Giảng Võ II, *Nguyễn Phú Quảng* 9A Trưng Nhị, *Doãn Trung Tùng* 8CT Nghĩa Tân, *Nguyễn Hoàng Dương*, *Đặng Thục Trinh*, *Đỗ Chiến Thắng*, *Nguyễn Hoài Đức*, *Nguyễn Anh Tú*, *Nguyễn Bá Hùng*, Trưng Vương, Hà Nội; *Nguyễn Trọng Hậu* 9K Cần Thơ, Hà Tây; *Phan Ngọc Lan* 9CT Việt Trì, Vĩnh Phú; *Lê Văn Mạnh* 9A PTCS Hữu Nghị, Hòa Bình...

*VŨ KIM THỦY*

---

### Bài T4/192

*Tìm tất cả các số nguyên dương $n$ sao cho tồn tại $n$ số thực $a_1, a_2, \dots, a_n$ thỏa mãn:*
1. *$0 < a_i < 1$ với mọi $i = 1, 2, \dots, n$.*
2. *Trong mỗi cách phân tích $1993$ thành tổng $n$ số nguyên không âm $k_1, k_2, \dots, k_n$ đều tìm được $k_i,\; i \in \{1, 2, \dots, n\}$ để $k_i a_i$ là số nguyên.*

**Lời giải:** *(Theo Nguyễn Tuấn Dũng, 10CT ĐHSP 1 Hà Nội, và Nguyễn Văn Sơn, 11CT Quốc học Huế)*

Xét các trường hợp sau:

i) $n > 1993$. Khi đó, với $n$ số thực bất kì $a_1, a_2, \dots, a_n$ thỏa mãn 1), ta luôn tìm thấy trong mỗi cách phân tích $1993 = \sum_{i=1}^n k_i,\; k_i \in \mathbb{N},\; \forall i = 1, \dots, n$, ít nhất một số $k_i,\; i \in \{1, 2, \dots, n\}$ để $k_i a_i = 0 \in \mathbb{Z}$ (do trong mỗi cách phân tích nói trên đều có ít nhất một số $k_i = 0$). Vậy $n > 1993$ thỏa mãn bài toán.

ii) $n = 1993$. Dễ thấy đối với cách phân tích $1993 = \sum_{i=1}^{1993} 1$ không thể có $n$ số thực $a_1, a_2, \dots, a_n$ thỏa mãn 1) và sao cho tồn tại $i \in \{1, 2, \dots, 1993\}$ để $1 \cdot a_i \in \mathbb{Z}$.

iii) $n = 1$. Khi đó số thực $a_1 = \dfrac{1}{1993}$ thỏa mãn 1) và 2). Vậy $n = 1$ thỏa mãn bài toán.

iv) $n$ chẵn và $1 < n < 1993$. Xét bộ số thực $a_1 = a_2 = \dots = a_n = \dfrac{1}{2}$. Hiển nhiên $0 < a_i < 1,\; \forall i = 1, \dots, n$. Hơn nữa, do trong trường hợp này ở mỗi cách phân tích $1993 = \sum_{i=1}^n k_i,\; k_i \in \mathbb{N}$, đều có ít nhất một số $k_i$ chẵn nên 2) được thỏa mãn. Vậy $n$ chẵn và $1 < n < 1993$ thỏa mãn bài toán.

v) $n$ lẻ và $1 < n < 1993$. Giả sử $a_1, a_2, \dots, a_n$ là $n$ số thực thỏa mãn 1) và 2). Do tồn tại các cách phân tích $1993 = \sum_{i=1}^n k_i$ với đúng một số hạng bằng $1993$ (còn lại bằng $0$), hoặc các phân tích với $k_i \in \mathbb{N}^*$, ta suy ra phải có $a_i \in \mathbb{Q},\; \forall i = 1, \dots, n$. Đặt $a_i = \dfrac{p_i}{q_i}$ với $p_i, q_i \in \mathbb{Z},\; (p_i, q_i) = 1$ và $q_i \geqslant 2$. Xét các phân tích sau:

- a) $1993 = \sum_{i=1}^n k_i$, với $k_1 = k_2 = \dots = k_{n-1} = 1,\; k_n = 1994 - n$.
- b) $1993 = \sum_{i=1}^n k_i$, với $k_1 = k_2 = \dots = k_{n-2} = k_n = 1,\; k_{n-1} = 1994 - n$.
- c) $1993 = \sum_{i=1}^n k_i$, với $k_1 = k_2 = \dots = k_{n-2} = 1,\; k_{n-1} = 2,\; k_n = 1993 - n$.

Do 2) nên:
- Từ a) $\implies k_n a_n \in \mathbb{Z} \implies (1994 - n) \mathrel{\vdots} q_n \implies q_n$ lẻ (do $1994 - n$ là số lẻ).
- Từ b) $\implies k_{n-1} a_{n-1} \in \mathbb{Z} \implies (1994 - n) \mathrel{\vdots} q_{n-1} \implies q_{n-1}$ lẻ.
- Từ c), và do $(1994 - n,\; 1993 - n) = 1$, suy ra $k_{n-1} a_{n-1} \in \mathbb{Z} \implies 2 \mathrel{\vdots} q_{n-1}$, vô lí (vì $q_{n-1}$ lẻ và $q_{n-1} \geqslant 2$).

Điều vô lí nhận được chứng tỏ không tồn tại $n$ số thực thỏa mãn 1) và 2).

Tóm lại, tất cả các giá trị $n$ cần tìm là: $n = 1$, $n > 1993$ và $n$ chẵn $\in \{2, 3, \dots, 1993\}$.

**Nhận xét:**
1. Do không chú ý tới điều kiện $k_i \geqslant 0$ trong đề bài nên nhiều bạn giải sai hoặc giải không chính xác bài ra. Ngoài các bạn đã nêu tên ở trên, các bạn sau đây cũng có lời giải tốt: *Nguyễn Hoàng Anh* (A.11 ĐHTH Hà Nội); *Bùi Dương Hiền* và *Nguyễn Thế Phương* (11CT ĐHSP 1 Hà Nội).
2. Một số bạn nhận xét đúng rằng, với mỗi $n$ chẵn $\in \{1, 2, \dots, 1993\}$ đều chỉ có duy nhất bộ $a_1 = a_2 = \dots = a_n = \dfrac{1}{2}$ thỏa mãn các điều kiện 1) và 2) của bài ra. Các bạn *Nguyễn Văn Sơn* và *Nguyễn Hoàng Anh* đã khái quát bài toán bằng cách thay $1993$ bởi số nguyên dương $m$ bất kì và giải đúng bài toán khái quát này.

*NGUYỄN KHẮC MINH*

---

### Bài T5/192

*Cho hai dãy số $\{a_n\}$ và $\{b_n\}$, biết rằng $a_1 > 0,\; b_1 > 0$ và*

$$a_{n+1} = a_n + \frac{1}{b_n}; \qquad b_{n+1} = b_n + \frac{1}{a_n} \quad \text{với } n = 1, 2, 3, \dots$$

*Chứng minh rằng:*

$$a_n + b_n > 2\sqrt{2n} \quad \text{với mọi } n > 2,\; n \in \mathbb{N}. \qquad (*)$$

**Lời giải:** Ta có:

$$a_2 b_2 = \left(a_1 + \frac{1}{b_1}\right)\left(b_1 + \frac{1}{a_1}\right) = 2 + \left(a_1 b_1 + \frac{1}{a_1 b_1}\right) \geqslant 4.$$

Do vậy:

$$a_3 b_3 = 2 + \left(a_2 b_2 + \frac{1}{a_2 b_2}\right) > 2 + 4 = 6$$

và $a_3 + b_3 \geqslant 2\sqrt{a_3 b_3} > 2\sqrt{6} = 2\sqrt{2\cdot 3}$.

Suy ra $(*)$ đúng với $n = 3$.

Ta chứng minh bằng phương pháp quy nạp toán học. Giả sử $(*)$ đúng với $n = k$. Xét $n = k + 1$. Khi đó:

$$a_{k+1}^2 = a_k^2 + 2\frac{a_k}{b_k} + \frac{1}{b_k^2}; \qquad b_{k+1}^2 = b_k^2 + 2\frac{b_k}{a_k} + \frac{1}{a_k^2};$$

$$2a_{k+1} b_{k+1} = 2a_k b_k + 2\frac{a_k}{b_k} + 2\frac{b_k}{a_k} + \frac{2}{a_k b_k}.$$

Cộng các vế tương ứng, ta được:

$$\begin{aligned}
(a_{k+1} + b_{k+1})^2 &= (a_k + b_k)^2 + 4\left(\frac{a_k}{b_k} + \frac{b_k}{a_k}\right) + \left(\frac{1}{a_k} + \frac{1}{b_k}\right)^2 \\
&> \left(2\sqrt{2k}\right)^2 + 4\cdot 2 + \left(\frac{1}{a_k} + \frac{1}{b_k}\right)^2 > 8(k + 1).
\end{aligned}$$

Suy ra $a_{k+1} + b_{k+1} > 2\sqrt{2(k + 1)}$. Vậy $(*)$ đúng với $n = k + 1$.

**Nhận xét:**
1. Số lượng các bạn tham gia giải bài này rất đông.
2. Trong bài ra, bất đẳng thức $(*)$ đúng khi $n \geqslant 3$. Khi $n = 2,\; a_1 = b_1 = 1$ (sẽ xảy ra dấu $=$) nên không còn đúng nữa. Vì vậy, đa số các bạn đã đề nghị sửa đề bài theo một trong các hướng sau đây:
   - Bđt $(*)$ được thay bằng: $a_n + b_n \geqslant 2\sqrt{2n},\; \forall n \geqslant 2$.
   - Bđt $(*)$ được thay bằng: $a_n + b_n > 2\sqrt{2n},\; \forall n \geqslant 2$ với $a_1$ và $b_1$ không đồng thời bằng $1$. Với hai đề nghị trên thì cách giải vẫn được tiến hành theo cùng một phương pháp quy nạp toán học.
3. Tham gia giải bài này còn có nhiều bạn là học sinh lớp 8, lớp 9 (*Nguyễn Anh Tú* $8^H$ Trưng Vương Hà Nội; *Trần Quang Thành* $9A_1$ Giảng Võ 2, Hà Nội; *Phạm Mạnh Quang*, *Trịnh Hoàng Nam* 9 Lam Sơn, Thanh Hóa; *Bùi Thị Thu* 9 Năng khiếu, Hải Hưng) và nhiều bạn khác nữa.

*NGUYỄN VĂN MẬU*

---

### Bài T6/192

*Cho đa thức $p(x) = x^n + a_1 x^{n-1} + a_2 x^{n-2} + \dots + a_{n-1}x + 1$ với các hệ số thực không âm $a_1, a_2, \dots, a_{n-1}$. Chứng minh rằng, nếu $a_1 + a_2 + \dots + a_{n-1} \geqslant 7$ và $a_1 < 2$ thì đa thức $p(x)$ không thể có $n$ nghiệm thực.*

**Lời giải:** Nhận xét rằng, nếu $n = 1$ thì $p(x) = x + 1$, khi đó điều kiện $a_1 + a_2 + \dots + a_{n-1} \geqslant 7$ không thỏa mãn.

Xét $n \geqslant 2$. Ta thấy $x = 0$ không là nghiệm của đa thức nên nếu đa thức có các nghiệm đều thực thì các nghiệm đó đều âm (vì khi $x \geqslant 0$ thì $p(x) \geqslant 1$). Giả sử các nghiệm đó là $-x_1, -x_2, \dots, -x_n$ thì $x_j > 0\; (j = 1, 2, \dots, n)$. Theo định lý Viét:

$$x_1 + x_2 + \dots + x_n = a_1, \qquad x_1 x_2 \dots x_n = 1.$$

Áp dụng bất đẳng thức Côsi, ta được:

$$a_1 = x_1 + x_2 + \dots + x_n \geqslant n\sqrt[n]{x_1 x_2 \dots x_n} = n \geqslant 2.$$

Điều này mâu thuẫn với giả thiết $a_1 < 2$. Vậy đa thức $p(x)$ không thể có $n$ nghiệm thực.

**Nhận xét:** Tòa soạn nhận được rất nhiều bài giải của các bạn từ các nơi gửi về. Đại đa số đều có lời giải đúng. Ngoài ra các bạn *Nguyễn Thanh Bình*, *Võ Quốc Ánh*, *Trần Quang Huy*, *Nguyễn Đức Huy*, *Nguyễn Tín*, *Lương Quang Tuấn* và một số bạn khác đều có những nhận xét về đề bài: có thể giảm nhẹ giả thiết bài ra theo một trong các kiểu sau đây: Thay hai điều kiện $a_1 + \dots + a_{n-1} \geqslant 7$ và $a_1 < 2$ bằng:
1. $a_1 + \dots + a_{n-1} > 1;\; a_1 < 2$.
2. $n \geqslant 2;\; a_1 < 2$.

*NGUYỄN VĂN MẬU*

---

### Bài T7/192

*Tìm tất cả các hàm $f : \mathbb{N}^* \to \mathbb{N}$ thỏa mãn điều kiện: $f(1) = 1;\; f(2n) = f(n)$ và $f(2n + 1) = 1 - f(n),\; \forall n \in \mathbb{N}^*$.*

**Lời giải:** Đặt $g(n) = f(n) - \dfrac{1}{2},\; \forall n \in \mathbb{N}^*$. Từ các giả thiết của bài toán, ta có:

$$g(1) = \frac{1}{2} \quad (1); \qquad g(2n) = g(n) \quad (2) \quad \text{và} \quad g(2n + 1) = -g(n) \quad (3), \quad \forall n \in \mathbb{N}^*.$$

Xét $n \in \mathbb{N}^*$ bất kì. Giả sử $\overline{a_0 a_1 \dots a_k}_{(2)},\; a_0 = 1$, là biểu diễn nhị phân của $n$. Khi đó:

$$(2) \iff g\!\left(\overline{a_0 a_1 \dots a_k 0}_{(2)}\right) = g\!\left(\overline{a_0 a_1 \dots a_k}_{(2)}\right),$$

$$(3) \iff g\!\left(\overline{a_0 a_1 \dots a_k 1}_{(2)}\right) = -g\!\left(\overline{a_0 a_1 \dots a_k}_{(2)}\right).$$

Do đó, hệ $(2)$ – $(3)$ tương đương với:

$$g\!\left(\overline{a_0 a_1 \dots a_k a_{k+1}}_{(2)}\right) = (-1)^{a_{k+1}} g\!\left(\overline{a_0 a_1 \dots a_k}_{(2)}\right) \qquad (4)$$

$$\iff g\!\left(\overline{a_0 a_1 \dots a_k}_{(2)}\right) = (-1)^{\sum_{i=1}^k a_i} g\!\left(\overline{a_0}_{(2)}\right) = \frac{(-1)^{\sum_{i=1}^k a_i}}{2} \quad \left(\text{do } g(1_{(2)}) = g(1) = \frac{1}{2}\right)$$

$$= \begin{cases} \dfrac{1}{2} & \text{nếu } \displaystyle\sum_{i=1}^k a_i \text{ chẵn} \\[8pt] -\dfrac{1}{2} & \text{nếu } \displaystyle\sum_{i=1}^k a_i \text{ lẻ} \end{cases} = \begin{cases} \dfrac{1}{2} & \text{nếu } \displaystyle\sum_{i=0}^k a_i \text{ lẻ} \\[8pt] -\dfrac{1}{2} & \text{nếu } \displaystyle\sum_{i=0}^k a_i \text{ chẵn.} \end{cases}$$

Như vậy:

$$g(n) = \begin{cases} \dfrac{1}{2} & \text{nếu trong biểu diễn nhị phân của } n \text{ có một số lẻ số } 1, \\[8pt] -\dfrac{1}{2} & \text{nếu trong biểu diễn nhị phân của } n \text{ có một số chẵn số } 1. \end{cases}$$

Vậy có duy nhất hàm $f(n)$ cần tìm là:

$$f(n) = \begin{cases} 1 & \text{nếu trong biểu diễn nhị phân của } n \text{ có một số lẻ số } 1, \\ 0 & \text{nếu trong biểu diễn nhị phân của } n \text{ có một số chẵn số } 1. \end{cases}$$

**Nhận xét:**
1. Có nhiều bạn tham gia giải bài. Một số bạn cho lời giải sai, vì mắc những sai lầm rất cơ bản về suy luận lôgic. Chẳng hạn, có bạn đã lập luận như sau: Từ $f(n) \in \{0, 1\},\; \forall n \in \mathbb{N}^*$ và $f(2n+1) + f(n) = 1,\; \forall n \in \mathbb{N}^*$ suy ra phải có: hoặc $f(2n+1) = 0,\; \forall n \in \mathbb{N}^*$ và $f(n) = 1,\; \forall n \in \mathbb{N}^*$, hoặc $f(2n+1) = 1,\; \forall n \in \mathbb{N}^*$ và $f(n) = 0,\; \forall n \in \mathbb{N}^*$ (?!).
2. Hầu hết các bạn có lời giải rườm rà và «quên» thử lại hàm tìm được. Các bạn có lời giải tốt: *Nguyễn Trọng Hậu* (9K PTCS Cần Thơ – Hà Tây); *Ngô Đắc Tuấn* ($9A_1$ PTCS Giảng Võ II – Hà Nội); *Hồ Văn Hướng* (10CT Quốc học Huế); *Phùng Sơn Lâm* (11T PTTH Phan Bội Châu, Nghệ An); *Nguyễn Lê Minh* (12T PTTH Lam Sơn – Thanh Hóa); *Nguyễn Thế Phương*, *Nguyễn Việt Hùng* (11CT ĐHSP1 Hà Nội); *Lê Tuấn Anh* và *Phạm Quang Tuấn* ($A_0 11$ ĐHTH Hà Nội).

*NGUYỄN KHẮC MINH*

---

### Bài T8/192

*Cho tam giác $ABC$ có $a, b, c$ là độ dài $3$ cạnh và $S$ là diện tích tam giác. Chứng minh rằng:*

$$\frac{1}{a + b - c} + \frac{1}{b + c - a} + \frac{1}{c + a - b} \geqslant \frac{3\sqrt[4]{3}}{2\sqrt{S}}.$$

**Lời giải:** *(của bạn Trương Thuận – 9A, Trường chuyên Phan Ngọc Hiển – Minh Hải)*

Đặt $x = a + b - c;\; y = b + c - a;\; z = c + a - b$ thì $x, y, z > 0$ và $a + b + c = x + y + z$.

Theo bất đẳng thức Cô-si ta có $xy + yz + zx \geqslant 3\sqrt[3]{x^2 y^2 z^2}$ và $x + y + z \geqslant 3\sqrt[3]{xyz}$. Suy ra:

$$xy + yz + zx \geqslant \frac{3\sqrt[4]{3}\cdot\sqrt{(xyz)^3}}{\sqrt{x + y + z}} \iff \frac{xy + yz + zx}{xyz} \geqslant \frac{3\sqrt[4]{3}}{\sqrt{xyz(x + y + z)}} = \frac{3\sqrt[4]{3}}{2\sqrt{S}}$$

$$\iff \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \geqslant \frac{3\sqrt[4]{3}}{2\sqrt{S}} \qquad (\text{đpcm}).$$

Đẳng thức xảy ra $\iff \triangle ABC$ đều.

**Nhận xét:** Có 216 bạn tham gia gửi lời giải và có lời giải đúng. Hầu hết các bạn có lời giải như trên. Một số bạn sử dụng bất đẳng thức Bunhiacôpski để có:

$$\frac{1}{p - a} + \frac{1}{p - b} + \frac{1}{p - c} \geqslant \frac{9}{p} \quad \left(p = \frac{a + b + c}{2}\right)$$

$$\implies 4\left(\frac{1}{p - a} + \frac{1}{p - b} + \frac{1}{p - c}\right) \geqslant 3\left(\frac{1}{p - a} + \frac{1}{p - b} + \frac{1}{p - c} + \frac{3}{p}\right).$$

Sau đó áp dụng bất đẳng thức Côsi cho 4 số dương để có:

$$\frac{1}{p - a} + \frac{1}{p - b} + \frac{1}{p - c} + \frac{3}{p} \geqslant 4\sqrt[4]{\frac{3}{p(p - a)(p - b)(p - c)}} = 4\frac{\sqrt[4]{3}}{\sqrt{S}}.$$

Từ đó:

$$\frac{1}{p - a} + \frac{1}{p - b} + \frac{1}{p - c} \geqslant \frac{3\sqrt[4]{3}}{\sqrt{S}} \iff \frac{1}{a + b - c} + \frac{1}{b + c - a} + \frac{1}{c + a - b} \geqslant \frac{3\sqrt[4]{3}}{2\sqrt{S}} \quad (\text{đpcm}).$$

Những bạn chuyển về bất đẳng thức lượng giác đều quá dài dòng.

Những bạn có lời giải tốt và có nhiều cách giải là: *Bùi Đức Tuấn* (11 – PTNK Hải Hưng), *Lê Anh Vũ* (9 – Quốc học Huế), *Trịnh Hoài Nam* (9T – Nguyễn Bỉnh Khiêm – Vĩnh Long), *Nguyễn Minh Quốc* (8 – PTTH Hoài Ân – Bình Định), *Phạm Lê Sơn*, *Lê Viết Cường* (9 – PTTH Lam Sơn – Thanh Hóa), *Lê Thị Ngọc Hoa* (9 – PTCSNK Kỳ Anh – Hà Tĩnh), *Trần Hồng Quân* (8A – Chu Văn An – Hà Nội), *Nguyễn Thị Hải Yến* (9 – Trường chuyên Quảng Trị), *Nguyễn Tuấn Dũng* (10A CTĐHSP I Hà Nội), *Nguyễn Liêm Hiếu*, *Nguyễn Hải Hà* (CT ĐHSP Vinh), *Vũ Văn Điệp* ($11A_1$ – Lê Hồng Phong – Nam Hà), *Nguyễn Tuấn Hải*, *Trịnh Đăng Giang*, *Đặng Trần An* (Mari-Quyri – Hà Nội), *Trịnh Việt Hương* ($10A_0$ – ĐHTH Hà Nội), *Đinh Quang Cường* (10A – Lê Quí Đôn – QN–ĐN), *Nguyễn Đình Thành* (Mari-Quyri – TP Hồ Chí Minh), *Trần Quang Huy* (10CT, Hùng Vương, Vĩnh Phú).

*LÊ THỐNG NHẤT*

---

### Bài T9/192

*Hai đường tròn $(G_1)$ và $(G_2)$ nội tiếp trong hình viên phân $BmCB$ của đường tròn $(G)$ và tiếp xúc ngoài nhau tại điểm $W$. Gọi $A$ là giao điểm của tiếp tuyến chung trong của $(G_1)$ và $(G_2)$ với cung $BmC$. Chứng minh rằng $W$ là tâm của đường tròn nội tiếp tam giác $ABC$.*

**Lời giải:** Trước hết gọi $P$ và $W_1$ lần lượt là các điểm tiếp xúc của $(G_1)$ với $(G)$ và $BC$. Gọi giao điểm của tiếp tuyến tại $P$ của $(G_1)$ (tất nhiên cũng của $(G)$) với $BC$ là $K$ thì:

$$\widehat{PW_1 K} = \widehat{W_1 PC} + \widehat{PCW_1} \quad \text{và} \quad \widehat{KPW_1} = \widehat{KPB} + \widehat{BPW_1}.$$

Mà $\widehat{KPB} = \widehat{PCB}$ và $\widehat{KPW_1} = \widehat{PW_1 K}$ do đó $\widehat{BPW_1} = \widehat{W_1 PC}$. Chứng tỏ $PW_1$ là phân giác trong của $\widehat{BPC}$.

Tương tự ta có $QW_2$ là phân giác trong của $\widehat{BQC}$, với $Q, W_2$ là tiếp điểm của $(G_2)$ với $(G), BC$. Do đó $PW_1 \cap QW_2 = I$ là trung điểm của $\widehat{BC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-05-t9.svg' | relative_url }}" alt="Hình Bài T9/192: Hai đường tròn (G1), (G2) nội tiếp hình viên phân BmCB tiếp xúc ngoài tại W">
  <figcaption>Hình Bài T9/192</figcaption>
</figure>

Suy ra $\triangle BW_1 I \backsim \triangle PBI$ nên $BI^2 = IW_1 \cdot IP$. Tương tự có $CI^2 = IW_2 \cdot IQ$. Mà $BI = CI$ nên $IW_1 \cdot IP = IW_2 \cdot IQ \implies I$ thuộc trục đẳng phương của $(G_1)$ và $(G_2) \implies AW$ đi qua $I \implies AW$ là phân giác trong của $\widehat{BAC}$ và $IB = IW = IC$.

Mặt khác:

$$\widehat{ABW} = \widehat{BWI} - \widehat{BAI}, \qquad \widehat{CBW} = \widehat{IBW} - \widehat{CBI}.$$

Mà $\widehat{BWI} = \widehat{IBW}$ (vì $\triangle IBW$ cân đỉnh $I$); $\widehat{BAI} = \widehat{CBI} = \dfrac{1}{2}\text{sđ}\,\widehat{BC}$. Suy ra $\widehat{ABW} = \widehat{CBW}$, tức là $BW$ là phân giác trong $\widehat{ABC}$. Do đó $W$ là giao của hai phân giác trong $AW, BW$ hay $W$ chính là tâm đường tròn nội tiếp $\triangle ABC$ (đpcm).

**Nhận xét:** Ngoài cách làm trên, ở phần đầu để chứng minh $PW_1$ đi qua trung điểm $I$ của $\widehat{BC}$, các bạn *Nguyễn Tiến Dũng* (10A CTĐHSPI Hà Nội), *Nguyễn Thái Hà* (10M – Mari Quyri Hà Nội), *Trần Bảo Khánh*, *Trần Hồng Vân* (11A – Nguyễn Huệ, Hà Tây), *Lê Nguyên Chất*, *Phạm Văn Hạnh* (PTTH Lam Sơn – Thanh Hóa) đã dùng phép vị tự tâm $P$ biến $(G_1)$ thành $(G)$ nên gọn hơn. Các bạn biết phép nghịch đảo có thể dùng phép nghịch đảo tâm $I$ với $I$ là trung điểm $\widehat{BC}$ và đường tròn bất biến bán kính $IB = IC$ thì cung $BC \leftrightarrow BC$, $(G_1)$ và $(G_2)$ bất biến nên $W$ bất biến $\implies IW$ là tiếp tuyến của $(G_1)$ và $(G_2)$.

Đặc biệt các bạn học sinh PTCS đã tham gia giải và cho lời giải tốt là: *Việt Linh* (Hồng Bàng, Hải Phòng), *Ngọc Linh* (Minh Khai – Hà Nam – Nam Hà), *Phạm Hùng* (Vũ Thư – Thái Bình), *Mai Quang Trí* (Quang Trung – Tây Sơn – Bình Định), *Trần Quang Thành* (Giảng Võ 2 – Hà Nội)...

*LÊ THỐNG NHẤT*

---

### Bài T10/192

*Cho tứ diện $ABCD$ và một điểm $G$ nằm trong tứ diện. Nối $AG, BG, CG, DG$ lần lượt cắt các mặt đối tại $A', B', C', D'$. Chứng minh rằng:*

$$\frac{GA'}{GA} + \frac{GB'}{GB} + \frac{GC'}{GC} + \frac{GD'}{GD}$$

*đạt giá trị nhỏ nhất khi và chỉ khi $G$ là trọng tâm của tứ diện $A'B'C'D'$.*

**Lời giải:** Gọi $V, V_A, V_B, V_C, V_D$ lần lượt là thể tích của $ABCD, GBCD, GACD, GABD, GABC$, ta có:

$$V_A + V_B + V_C + V_D = V \qquad (1)$$

và $\dfrac{GA'}{AA'} = \dfrac{V_A}{V}$ hay $\dfrac{GA'}{GA} = \dfrac{V_A}{V - V_A}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-05-t10.svg' | relative_url }}" alt="Hình Bài T10/192: Tứ diện ABCD, điểm G bên trong và các giao điểm A', B', C', D' trên các mặt đối">
  <figcaption>Hình Bài T10/192</figcaption>
</figure>

Cùng với các biểu thức tương tự, ta có:

$$\begin{aligned}
P &= \frac{GA'}{GA} + \frac{GB'}{GB} + \frac{GC'}{GC} + \frac{GD'}{GD} \\
&= \frac{V_A}{V - V_A} + \frac{V_B}{V - V_B} + \frac{V_C}{V - V_C} + \frac{V_D}{V - V_D} \\
&= \frac{V}{V - V_A} + \frac{V}{V - V_B} + \frac{V}{V - V_C} + \frac{V}{V - V_D} - 4 \\
&= \frac{1}{1 - \frac{V_A}{V}} + \frac{1}{1 - \frac{V_B}{V}} + \frac{1}{1 - \frac{V_C}{V}} + \frac{1}{1 - \frac{V_D}{V}} - 4.
\end{aligned}$$

Vì các mẫu thức của các hạng tử đều dương và từ $(1)$ ta có tổng các mẫu thức này bằng $3$ nên áp dụng $\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{d}\right) \geqslant \dfrac{4^2}{a + b + c + d}$, ta có:

$$P \geqslant \frac{4^2}{\left(1 - \frac{V_A}{V}\right) + \left(1 - \frac{V_B}{V}\right) + \left(1 - \frac{V_C}{V}\right) + \left(1 - \frac{V_D}{V}\right)} - 4 = \frac{4^2}{3} - 4 = \frac{4}{3}.$$

Vậy $P$ đạt giá trị nhỏ nhất khi và chỉ khi $V_A = V_B = V_C = V_D = \dfrac{V}{4}$ hay $GA = 3GA';\; GB = 3GB';\; GC = 3GC';\; GD = 3GD'$, hay $G$ là trọng tâm tứ diện $ABCD$. Do phép vị tự $V_G^{-1/3}$ biến $ABCD$ thành $A'B'C'D'$ và $G$ thành chính nó nên $G$ cũng là trọng tâm hình tứ diện $A'B'C'D'$ (đpcm).

**Nhận xét:** Các bạn đều giải đúng. Các bạn sau đây có lời giải tốt: *Nguyễn Thái Hà* (10M PTNK Mari-Quyri Hà Nội); *Võ Thành Long* (10T PTNK Hải Hưng), *Ngô Thành Long* (12CT, Đào Duy Từ – Quảng Bình), *Lê Tuấn Anh* ($10A_0$ CTĐHTH Hà Nội), *Nguyễn Hữu Trung* (11 Toán, PTTH Phan Bội Châu, Nghệ An), *Lê Anh Xuân* (10T PTTH Lam Sơn – Thanh Hóa), *Nguyễn Hoàng Hải* (PTTH Nguyễn Đình Chiểu – Tiền Giang).

*ĐẶNG VIỄN*

---

### Bài L1/192

*Quả cầu 1 được ném từ điểm $O$ với vận tốc ban đầu $\vec{v}_0$ có phương hợp với phương nằm ngang góc $\alpha$. Quả cầu 2 được thả rơi từ một điểm $A$ nào đó ở phía trên $O$ trên đường thẳng là giá của vectơ $\vec{v}_0$. Hãy chứng tỏ rằng nếu 2 quả cầu xuất phát đồng thời và nếu sức cản của không khí là không đáng kể thì chúng sẽ gặp nhau. Bạn hãy đề xuất một phương án thí nghiệm để kiểm chứng kết quả đó.*

**Lời giải:** Chọn hệ trục tọa độ $xOy$ như hình vẽ (trục $Ox$ nằm ngang, mặt phẳng $xOy$ chứa vectơ $\vec{v}_0$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-05-l1.svg' | relative_url }}" alt="Hình Bài L1/192: Quả cầu 1 ném xiên từ O hướng tới quả cầu 2 rơi tự do từ A">
  <figcaption>Hình Bài L1/192</figcaption>
</figure>

Trong hệ tọa độ đó, chuyển động ném xiên của quả cầu 1 diễn ra theo các phương trình:

$$x_1(t) = v_0 t \cos\alpha \qquad (1)$$

$$y_1(t) = v_0 t \sin\alpha - \frac{1}{2}gt^2 \qquad (2)$$

và chuyển động rơi tự do của quả cầu 2 diễn ra theo các phương trình:

$$x_2(t) = s \qquad (3)$$

$$y_2(t) = h - \frac{1}{2}gt^2 \qquad (4)$$

Quả cầu 1 đạt được khoảng cách $s$ theo phương ngang sau thời gian $t_s$ cho bởi $(1)$:

$$x_1(t = t_s) = v_0 t_s \cos\alpha = s.$$

Suy ra:

$$t_s = \frac{s}{v_0 \cos\alpha} \qquad (5).$$

Khi đó quả cầu 1 có tung độ tính theo $(2)$ là:

$$y_1(t = t_s) = v_0 t_s \sin\alpha - \frac{1}{2}g t_s^2 \qquad (6).$$

Thay $t_s$ trong số hạng thứ nhất ở vế phải của $(6)$ bằng biểu thức của nó tính theo $(5)$ (và chú ý $s\tan\alpha = h$) ta có:

$$y_1(t = t_s) = h - \frac{1}{2}g t_s^2 \qquad (7).$$

Nhưng từ $(4)$ ta thấy rằng đây cũng đúng là tung độ của quả cầu 2 sau thời gian $t_s$:

$$y_2(t = t_s) = h - \frac{1}{2}g t_s^2 \qquad (8).$$

Vậy 2 quả cầu sẽ gặp nhau sau thời gian $t_s$ tính theo $(5)$. Có thể đề xuất ra nhiều phương án thí nghiệm để kiểm chứng kết quả đó như một số bạn đã nêu.

**Nhận xét:** Có 15 bạn đã gửi bài giải trong đó có 10 lời giải khá tốt (nhưng không nêu phương án thí nghiệm), đặc biệt có 4 lời giải tốt của các bạn: *Nguyễn Hồng Thắng* 11A6 PTTH Lê Hồng Phong, TP. HCM; *Võ Quốc Ánh* 11T Đào Duy Từ Quảng Bình; *Lại Đức Nhuận*, 10CL PTTH, BMT Đắk Lắk; *Nguyễn Hồng Tâm* 10CT Hùng Vương Vĩnh Phú.

*MT*

---

### Bài L2/192

*Một ống thủy tinh hình trụ chứa không khí được úp xuống một chậu thủy ngân. Trên ống có ghi các mức $A, B$. Đáy ống là $C$. $AB = 1\text{ cm},\; BC = 9\text{ cm}$. Áp suất của khí quyển không đổi và bằng $760\text{ mm}$ thủy ngân. Đầu tiên nhiệt độ là $20^\circ\text{C}$ và mức thủy ngân trong và ngoài ống đều là $A$.*

*a) Người ta từ từ đưa ống đi xuống cho đến lúc mức thủy ngân bên trong là $B$. Nhiệt độ được giữ không đổi. Khi đó mức thủy ngân bên ngoài ở đâu?*

*b) Xuất phát từ trạng thái ban đầu, không khí bên trong ống được làm lạnh nhưng nhiệt độ thủy ngân và áp suất khí quyển coi như không đổi. Mức thủy ngân ngoài cố định ở $A$. Hỏi nhiệt độ của không khí trong ống khi mức thủy ngân trong ống là $B$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-05-l2a.svg' | relative_url }}" alt="Hình Bài L2/192 câu a: Ống thủy tinh úp xuống chậu thủy ngân">
  <figcaption>Hình Bài L2/192 (câu a)</figcaption>
</figure>

**Lời giải:** Để giải bài toán ta bỏ qua áp suất của hơi thủy ngân bão hòa. Trạng thái ban đầu của khối khí trong ống là:

$$P_1 = P_0 = 760\text{ mmHg}; \qquad V_1; \qquad T_1 = 20 + 273 = 293^\circ\text{K}.$$

**a)** Sau khi đưa ống xuống trạng thái của khối khí đó là:

$$P_2; \qquad V_2 = \frac{9}{10}V_1; \qquad T_2 = T_1.$$

Từ phương trình $\dfrac{PV}{T} = \text{const} \implies P_2 = \dfrac{10}{9}P_1$. Mặt khác $P_2 = P_0 + \text{áp suất cột Hg chiều cao }\Delta l_1$, suy ra:

$$\Delta l_1 = \frac{10}{9} \times 760 - 760 = \frac{760}{9} \approx 84\text{ mm}.$$

Vậy mức Hg bên ngoài cao hơn $B$ một đoạn $\Delta l_1 = 8{,}4\text{ cm}$.

**b)** Trạng thái của khối khí trong ống sau khi hạ nhiệt độ là:

$$P_3; \qquad V_3 = \frac{9}{10}V_1; \qquad T_3.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/197/figures/fig-05-l2b.svg' | relative_url }}" alt="Hình Bài L2/192 câu b: Không khí trong ống làm lạnh, mực thủy ngân dâng lên B cao hơn A 1 cm">
  <figcaption>Hình Bài L2/192 (câu b)</figcaption>
</figure>

Ta có $P_3 = P_0 - \text{áp suất cột Hg } 1\text{ cm} = 760 - 10 = 750\text{ mmHg}$.

$$\frac{P_3 V_3}{T_3} = \frac{P_1 V_1}{T_1} \implies T_3 = \frac{P_3 V_3 \cdot T_1}{P_1 V_1} = \frac{750 \cdot \frac{9}{10}V_1 \cdot 293}{760 \cdot V_1} \approx 260^\circ\text{K} \implies t_3 = -13^\circ\text{C}.$$

**Nhận xét:** Có 17 em gửi bài, trong đó có 11 em có lời giải tốt, đặc biệt là em *Nguyễn Hồng Thắng* 11A6 PTTH Lê Hồng Phong, TP. HCM; 10 em khác: *Hồng Linh* 12F Lam Sơn Thanh Hóa; *Phan Hoàng Việt* 10A Quốc học Quy Nhơn, Bình Định; *Phùng Minh Hoàng* 12L1 Hà Nội – Amsterdam, Hà Nội; *Lê Lam Sơn*, 12A, PTTH chuyên Lí Tự Trọng Cần Thơ; *Nguyễn Bá Lễ* TP. Hồ Chí Minh; *Nguyễn Viết Trung* 11T Lam Sơn Thanh Hóa; *Thu Hiền* 12A PTTH chuyên Thái Bình; *Nguyễn Hùng Mạnh*, PTTH Hoằng Hóa Thanh Hóa; *Trần Văn Bình* 10CTK4 PTTH Năng khiếu Bắc Thái; *Nguyễn Thanh Bình*, 11G, PTTH chuyên Thái Bình. Lời giải ở trên đã dựa vào bài giải của em Nguyễn Hồng Thắng.

*OK*
