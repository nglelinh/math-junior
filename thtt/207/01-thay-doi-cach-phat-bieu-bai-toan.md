---
layout: thtt_article
title: "Thay đổi cách phát biểu bài toán — một thủ thuật tìm kiếm lời giải"
slug: "01-thay-doi-cach-phat-bieu-bai-toan"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Văn Vĩnh"
issue: 207
month: "9"
year: 1994
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/207/01-thay-doi-cach-phat-bieu-bai-toan/
---

Một trong các phương pháp thường được sử dụng để tìm kiếm lời giải của một bài toán là thay đổi cách phát biểu bài toán, thay đổi cách biểu thị các mối liên quan giữa các dữ kiện của bài toán. Đó cũng là một cách thay thế bài toán đã cho bằng một bài toán tương đương với nó, nhưng đơn giản hơn hoặc quen thuộc với ta hơn.

Sau đây là một số ví dụ minh họa.

---

**Ví dụ 1.** *Chứng minh rằng nếu tử số hoặc mẫu số của phân số*

$$A = \frac{a^2 + 2a + 15}{a^2 - 10a - 3}$$

*chia hết cho $6$ thì phân số $A$ rút gọn được cho $6$.*

Có thể phát biểu lại bài toán như sau: *Nếu tử số (hoặc mẫu số) của phân số $A$ chia hết cho $6$ thì mẫu số (tử số) cũng chia hết cho $6$.*

Sử dụng tính chất:

- Nếu $a + b \;\vdots\; 6$ và $a \;\vdots\; 6$ thì $b \;\vdots\; 6$;
- Nếu $a - b \;\vdots\; 6$ và $a \;\vdots\; 6$ thì $b \;\vdots\; 6$.

Ta biểu diễn $(a^2 + 2a + 15) - (a^2 - 10a - 3) = 6(2a + 3)$ thì suy ra được cách chứng minh.

---

**Ví dụ 2.** *Chứng minh rằng với mọi số tự nhiên $n$ khác $0$, phân số*

$$B = \frac{5n + 2}{(2n + 1)(3n + 1)}$$

*là phân số tối giản.*

Chúng ta phát biểu lại bài toán: *Chứng minh rằng với mọi số tự nhiên $n$ khác $0$, ước số chung lớn nhất của các số $5n + 2$ và $(2n + 1)(3n + 1)$ bằng $1$.*

Muốn vậy chỉ cần chứng minh $(5n + 2, 2n + 1) = 1$ và $(5n + 2, 3n + 1) = 1$.

Thật vậy: giả sử $(5n + 2, 2n + 1) = d$, suy ra

$$\begin{cases} 5n + 2 \;\vdots\; d \\ 2n + 1 \;\vdots\; d \end{cases} \Rightarrow \begin{cases} 10n + 4 \;\vdots\; d \\ 10n + 5 \;\vdots\; d \end{cases} \Rightarrow 1 \;\vdots\; d \Rightarrow d = 1.$$

Chứng minh tương tự ta có $(5n + 2, 3n + 1) = 1$.

---

**Ví dụ 3.** *Tìm tất cả các số $x$ thỏa mãn*

$$|x - 5| < |x + 3|.$$

Theo ý nghĩa hình học của giá trị tuyệt đối của một số $a$, ta có $|x - 5|$ là khoảng cách giữa điểm $x$ và điểm $5$ trên trục số. Số $|x + 3| = |x - (-3)|$ là khoảng cách giữa điểm $x$ và điểm $-3$. Vì vậy có thể phát biểu lại bài toán như sau: *Tìm tất cả các điểm của trục số gần điểm $5$ hơn điểm $-3$.*

Nhận thấy trung điểm của các điểm $5$ và $-3$ là điểm $1$, vậy $x > 1$.

*Kết luận:* Với mọi $x > 1$ ta đều có $|x - 5| < |x + 3|$.

---

**Ví dụ 4.** *Tìm tất cả các nghiệm của phương trình*

$$|x - 2| + |x + 7| = 9.$$

Lập luận tương tự bài 3, có thể phát biểu lại bài toán như sau: *Tìm tất cả các điểm của trục số mà tổng các khoảng cách từ điểm đó tới các đầu của đoạn thẳng $[-7, 2]$ bằng $9$.*

Nhận thấy độ dài của đoạn thẳng $[-7, 2]$ bằng $9$, vì vậy mọi điểm của đoạn thẳng $[-7, 2]$ đều thỏa mãn.

*Kết luận:* Mọi $x$ thỏa mãn $-7 \le x \le 2$ đều là nghiệm của phương trình $|x - 2| + |x + 7| = 9$.

---

**Ví dụ 5.** *Chứng minh rằng phương trình*

$$\frac{1}{x^2} + \frac{1}{xy} + \frac{1}{y^2} = 1$$

*không có nghiệm $x, y$ nguyên dương.*

Bài toán này có thể được phát biểu lại như sau: *Chứng minh rằng với mọi cặp số nguyên dương $(x, y)$, biểu thức*

$$A = \frac{1}{x^2} + \frac{1}{xy} + \frac{1}{y^2}$$

*đều khác $1$ (lớn hơn hoặc nhỏ hơn $1$).*

- Khi $x = 1$ và $y = 1$ ta có $A = 3 > 1$.
- Khi $x = 1$ và $y = 2$ ta có $A = 1 + \dfrac{1}{2} + \dfrac{1}{4} > 1$.
- Khi $x = 2$ và $y = 1$ ta có $A = 1 + \dfrac{1}{2} + \dfrac{1}{4} > 1$.
- Khi $x = 2$ và $y = 2$ ta có $A = \dfrac{1}{4} + \dfrac{1}{4} + \dfrac{1}{4} < 1$.
- Khi $x \ge 2$ và $y \ge 2$ ta có:

$$A = \frac{1}{x^2} + \frac{1}{xy} + \frac{1}{y^2} \le \frac{1}{4} + \frac{1}{4} + \frac{1}{4} < 1.$$

*(Lưu ý thêm khi một trong hai số bằng $1$, số kia $\ge 3$ thì $A > 1$ do $\frac{1}{1^2} = 1$ cộng thêm hai số hạng dương.)*

*Kết luận:* Phương trình $\dfrac{1}{x^2} + \dfrac{1}{xy} + \dfrac{1}{y^2} = 1$ không có nghiệm nguyên dương.

---

**Ví dụ 6.** *Giải hệ phương trình*

$$\begin{cases} (x - y + 1)^3 + y = 10 \\ (x - y + 1)^3 + x = 11 \end{cases}$$

Với nhận xét là nếu $(x, y)$ là nghiệm của hệ phương trình thì giữa $x$ và $y$ ta còn có sự liên hệ mới là $x - y = 1$, do đó, việc giải hệ phương trình đã cho tương đương với việc giải hệ phương trình

$$\begin{cases} (1 + 1)^3 + y = 10 \\ (1 + 1)^3 + x = 11 \end{cases}$$

Ta nhận được nghiệm $x = 3$ và $y = 2$.

---

**Ví dụ 7.** *Chứng minh rằng với mọi số dương $a, b, c$ ta có*

$$\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a} > \frac{3}{a + b + c}.$$

Nếu quy đồng mẫu số hoặc áp dụng bất đẳng thức Côsi ta đều dẫn tới chỗ bế tắc.

Nếu thay đổi cách xem xét bài toán:

$$\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a} > \frac{1}{a + b + c} + \frac{1}{b + c + a} + \frac{1}{c + a + b},$$

ta nhận thấy chỉ cần chứng minh

$$\frac{1}{a + b} > \frac{1}{a + b + c}; \quad \frac{1}{b + c} > \frac{1}{b + c + a}; \quad \frac{1}{c + a} > \frac{1}{c + a + b}.$$

Nhưng các bất đẳng thức cuối cùng dễ dàng nhận được vì $a + b + c > a + b$, $a + b + c > b + c$, $a + b + c > c + a$.

---

**Ví dụ 8.** *Tìm tập hợp tất cả các điểm $P$ nằm bên trong tam giác $ABC$ sao cho:*

$$S_{APC} + S_{BPC} = S_{APB} \qquad (1)$$

Bài toán này không dễ. Nhưng có thể làm cho dễ hơn bằng cách phát biểu lại, với chú ý là:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/207/figures/fig-01-vd8-tam-giac-abc.svg' | relative_url }}" alt="Tam giác ABC với điểm P nằm bên trong">
  <figcaption>Minh họa Ví dụ 8</figcaption>
</figure>

$$S_{APC} + S_{CPB} + S_{BPA} = S_{ABC},$$

do đó

$$(1) \iff S_{APC} + S_{BPC} + S_{APB} = 2S_{APB} \iff S_{ABC} = 2S_{APB}.$$

Ta có bài toán: *Tìm tập hợp tất cả các điểm $P$ nằm bên trong tam giác $ABC$ sao cho*

$$S_{APB} = \frac{1}{2} S_{ABC}.$$

Lại chú ý rằng các tam giác $APB$ và $ABC$ có chung đáy $AB$, do đó nếu $S_{APB} = \dfrac{1}{2} S_{ABC}$ thì khoảng cách từ điểm $P$ tới $AB$ bằng một nửa khoảng cách từ điểm $C$ tới $AB$. Như vậy ta có thể phát biểu lại bài toán một lần nữa:

*Tìm tập hợp tất cả các điểm $P$ nằm bên trong tam giác $ABC$ sao cho khoảng cách từ $P$ tới $AB$ bằng một nửa khoảng cách từ $C$ tới $AB$.*

Dễ dàng thấy rằng tập hợp các điểm $P$ là đường trung bình $DE$ với $D$ là trung điểm của $AC$, $E$ là trung điểm của $BC$ (loại ra các điểm $D$ và $E$).

Từ đó ta suy ra được kết quả của bài toán 8.
