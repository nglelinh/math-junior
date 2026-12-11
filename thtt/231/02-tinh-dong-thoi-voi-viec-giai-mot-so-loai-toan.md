---
layout: thtt_article
title: "Tính \"đồng thời\" với việc giải một số loại toán đại số và số học"
slug: "02-tinh-dong-thoi-voi-viec-giai-mot-so-loai-toan"
section: "Dành cho các bạn THCS"
author: "Trần Đình Châu (Hà Tây)"
issue: 231
month: "09"
year: 1996
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/231/02-tinh-dong-thoi-voi-viec-giai-mot-so-loai-toan/
---

Tính "đồng thời" ở phạm vi bài viết đề cập là sự tương đương của các đối tượng trong mối quan hệ toán học nào đó. Trong chương trình toán phổ thông trung học cơ sở, một số loại toán liên quan đến những vấn đề sau đây sẽ giúp bạn đọc phần nào hình dung ra tác dụng của việc vận dụng tính "đồng thời".

### 1/ Đẳng thức: $A = B$

**1.1.** Nếu $A, B$ là các tập hợp thì từ $A = B$ ta có chúng *đồng thời* là tập hợp hữu hạn hoặc *đồng thời* là tập hợp vô hạn...

**1.2.** Nếu $A$ và $B$ là hai biểu thức bằng số:

- $A, B$ *đồng thời* là hai số không âm hoặc không dương.
- $A, B$ *"đồng thời"* là hai số nguyên, *đồng thời* là số nguyên tố, *đồng thời* là hợp số, *đồng thời* là số chính phương...
- $A, B$ *"đồng thời"* chia hết cho $m$ ($m$ là số nguyên khác $0$) hoặc đồng thời không chia hết cho $m$.
- $A, B$ *đồng thời* có số dư như nhau trong phép chia của chúng cho $m$.
- $A, B$ *đồng thời* có chữ số tận cùng giống nhau...

**1.3.** Nếu $A, B$ là các biểu thức nguyên chứa biến thì trị số nguyên của chúng cũng có đầy đủ những tính chất *đồng thời* tương tự nêu trên.

### 2/ Đồng nhất thức

Cho:
$$A(x) = a_0 x^n + a_1 x^{n-1} + a_2 x^{n-2} + \dots + a_n$$
và
$$B(x) = b_0 x^n + b_1 x^{n-1} + \dots + b_{n-1} x + b_n.$$

**2.1.** $A(x) = B(x)$ với $\forall x \Leftrightarrow$ các hệ số cùng bậc tương ứng cùng *đồng thời* bằng nhau $a_i = b_i$ với $\forall i = 0, 1, 2, \dots, n$.

**2.2.** $A(x) = 0 \Leftrightarrow a_i = 0$ với $\forall i = 0, 1, 2, \dots, n$.

**2.3.** Nếu đa thức có quá $n$ nghiệm thì các hệ số $a_0, a_1, a_2, a_3, \dots, a_n$ đều *đồng thời* bằng $0$.

### 3/ Bất đẳng thức

**3.1.** Nếu $A \le m$ và $A \ge m \Rightarrow A = m$.

**3.2.** Nếu $A \le m$ và $B \ge m$ thế thì có $A = B \Leftrightarrow$ *đồng thời* xảy ra dấu bằng ở hai bất đẳng thức đó, hay nói một cách khác, $A, B$ *đồng thời* bằng $m$.

- Đặc biệt nếu có $A_1 \ge 0,\; A_2 \ge 0,\; \dots,\; A_n \ge 0$ thì $\displaystyle\sum_{i=1}^{n} A_i = 0 \Leftrightarrow \forall A_i$ đều *đồng thời* bằng $0$.

**3.3.** Điều kiện xảy ra dấu bằng của một số bất đẳng thức quen thuộc: Chẳng hạn dấu bằng của bất đẳng thức Côsi: $\dfrac{a+b}{2} \ge \sqrt{ab}$ xảy ra $\Leftrightarrow a, b$ *đồng thời* không âm và *đồng thời* lấy cùng một giá trị.

**3.4.** Điều kiện để bất đẳng thức luôn luôn đúng: Chẳng hạn $\dfrac{A}{B} > 0 \Leftrightarrow A, B$ *đồng thời* cùng dấu.

**3.5.** Ứng dụng của bất đẳng thức để tìm cực trị của một biểu thức hoặc một hàm số. Nếu $A_1 \ge m_1,\; A_2 \ge m_2,\; \dots,\; A_n \ge m_n$ thì
$$\sum_{i=1}^{n} A_i = \sum_{i=1}^{n} m_i \iff A_1, A_2, \dots, A_n \text{ đồng thời lần lượt bằng } m_1, m_2, m_3, \dots, m_n.$$
Khi đó biểu thức $F = \displaystyle\sum_{i=1}^{n} A_i$ có giá trị nhỏ nhất là $\displaystyle\sum_{i=1}^{n} m_i$ đạt tại giá trị của biến sao cho tất cả các bất đẳng thức thành phần *đồng thời* xảy ra dấu "$=$".

Bạn đọc có thể nêu thêm nhiều trường hợp vận dụng tính "đồng thời" để giải các loại toán khác. Sau đây là một vài ví dụ cụ thể:

---

### Bài toán 1

Tìm tất cả các bộ số $m, n, p$ nguyên thỏa mãn hai đẳng thức:
$$m + n = 3 \tag{1}$$
và
$$mn - 2p^2 = m + n - 1 \tag{2}$$

**Giải.** Từ $(1)$ và $(2) \Rightarrow mn = 2p^2 + 2 > 0$ do đó ta có $m$ và $n$ *đồng thời* cùng là số nguyên âm hoặc *đồng thời* là số nguyên dương. Mặt khác $m + n = 3$ suy ra $m, n$ cùng là số nguyên dương, từ đó ta có $m = 1,\; n = 2,\; p = 0$ hoặc $m = 2,\; n = 1,\; p = 0$.

---

### Bài toán 2

*(Đề thi học sinh giỏi toán khối phổ thông quận Đống Đa – Hà Nội năm học 1995–1996)*

Tìm mọi $x, y, z$ trong phương trình:
$$x + y + z + 4 = 2\sqrt{x-2} + 4\sqrt{y-3} + 6\sqrt{z-5} \tag{1}$$

**Giải.** Điều kiện các ẩn phải *đồng thời* thỏa mãn $x \ge 2,\; y \ge 3,\; z \ge 5$;
$$(1) \iff (\sqrt{x-2} - 1)^2 + (\sqrt{y-3} - 2)^2 + (\sqrt{z-5} - 3)^2 = 0.$$
Do vế trái của phương trình là tổng của ba số không âm nên dấu "$=$" xảy ra $\Leftrightarrow$ *đồng thời* ba số hạng của tổng đều bằng không (vận dụng mục 3 nói trên).

Từ đó suy ra nghiệm duy nhất cần tìm là $x = 3,\; y = 7,\; z = 14$.

Như vậy nhờ biết vận dụng hằng đẳng thức quen thuộc và áp dụng tính *đồng thời* hai lần liên tiếp:

- *Lần 1:* Từ $A_i \ge 0,\; i = 1, 2, 3, \dots, k$ mà $\displaystyle\sum_{i=1}^{k} A_i = 0$ thì suy ra *đồng thời* các $A_i = 0$.
- *Lần 2:* $A_i^2$ và $A_i$ *đồng thời* bằng $0$ hoặc *đồng thời* khác $0$ để từ $(\sqrt{x-2} - 1)^2 = 0$ suy ra được $\sqrt{x-2} - 1 = 0$.

Nhờ vậy ta đã đưa bài toán khó và phức tạp đã cho thành bài toán đơn giản hơn. Cũng vận dụng tính "đồng thời" trong trường hợp 3 nêu trên giúp ta tìm lời giải bài toán sau:

---

### Bài toán 3

Giải phương trình:
$$(x^2 + 10x + 8)^2 = 4(2x + 1)(x^2 + 8x + 7).$$

**Giải.** Ta nhận xét $(2x + 1) + (x^2 + 8x + 7) = x^2 + 10x + 8$, dẫn ta đến ý nghĩa vận dụng bất đẳng thức quen thuộc $(a + b)^2 \ge 4ab$ kết hợp với việc sử dụng tính *đồng thời* ở điều kiện xảy ra dấu bằng của bất đẳng thức này là $a, b$ phải *đồng thời* bằng nhau.

Ta có $(x^2 + 10x + 8)^2 \ge 4(2x + 1)(x^2 + 8x + 7)$.

Dấu bằng xảy ra $\Leftrightarrow x^2 + 8x + 7 = 2x + 1 \Leftrightarrow x^2 + 6x + 6 = 0 \Rightarrow x_1 = -3 + \sqrt{3},\; x_2 = -3 - \sqrt{3}$.

**Nhận xét.** Nếu không nhìn nhận và áp dụng linh hoạt tính *đồng thời* kết hợp với việc sử dụng bất đẳng thức mà giải bằng phép biến đổi tương đương thông thường sẽ dẫn tới phương trình bậc 4 phức tạp hơn, lời giải sẽ dài hơn. Khi năng lực vận dụng tính *đồng thời* được nâng cao sẽ giúp học sinh đang ôn thi vào các lớp 10 chuyên chọn giải một số bài toán thuộc một số dạng, chẳng hạn:

---

### Bài toán 4

Chứng minh rằng tồn tại duy nhất một bộ số $a = b = c$ để đẳng thức sau đúng:
$$\sqrt{4a^2 - 16a + 41} + \sqrt{b^2 - 4b + 20} = -c^2 + 4c + 5 \tag{3}$$

**Giải.**
$$(3) \iff \sqrt{(2a - 4)^2 + 25} + \sqrt{(b - 2)^2 + 16} = -(c - 2)^2 + 9.$$
Ta nhận xét vế trái luôn lớn hơn hoặc bằng $9$ còn vế phải luôn bé hơn hoặc bằng $9$. Để có dấu "$=$" thì *đồng thời* phải có:
$$\begin{cases} \sqrt{(2a - 4)^2 + 25} = 5 \\ \sqrt{(b - 2)^2 + 16} = 4 \\ -(c - 2)^2 + 9 = 0 \end{cases} \iff \begin{cases} a = 2 \\ b = 2 \\ c = 2 \end{cases} \quad (\text{đpcm}).$$

Vận dụng chính xác tính *đồng thời* còn có tác dụng giúp khắc phục một số sai lầm trong giải toán hoặc giúp chúng ta kiểm tra lại lời giải. Chẳng hạn đối với loại toán tìm cực trị của một hàm số cần xét xem điều kiện xảy ra dấu "$=$" của những bất đẳng thức sử dụng có đạt được *đồng thời* hay không?

---

### Bài toán 5

Tìm GTNN của:
$$A = 2x^2 - 3x + y^2 - \frac{y}{2} + z^2 + \frac{21}{16}.$$

Lời giải sau là sai:
> "Biến đổi $A = \left(x - \dfrac{1}{2}\right)^2 + (x - 1)^2 + \left(y - \dfrac{1}{4}\right)^2 + z^2$. Từ đó suy ra $A \ge 0 \Rightarrow A_{\min} = 0$ là sai vì tính *đồng thời* đạt được dấu bằng của các số hạng không thỏa mãn."

**Lời giải đúng.** Biến đổi:
$$A = 2\left(x - \frac{3}{4}\right)^2 + \left(y - \frac{1}{4}\right)^2 + z^2 + \frac{1}{8} \ge \frac{1}{8}.$$
Vậy $A_{\min} = \dfrac{1}{8}$ đạt tại giá trị của các biến làm cho tất cả bất đẳng thức có trong vế phải *đồng thời* đạt được dấu bằng hay đạt tại $x = \dfrac{3}{4},\; y = \dfrac{1}{4},\; z = 0$.

---

### Bài tập tự luyện

Các bạn học sinh khá toán trung học cơ sở có thể vận dụng tính "đồng thời" để tìm thêm cách giải một số bài toán sau:

**Bài toán 6.** Chứng tỏ các phương trình sau không có nghiệm nguyên:

a) $9x^2 - y^2 = 9n + 3$.

*Gợi ý:*
- *Cách 1:* Nếu phương trình có nghiệm nguyên thì hai vế phải *đồng thời* chia hết cho $3 \Rightarrow y = 3k$. Thay vào ta suy ra tiếp nếu phương trình có nghiệm nguyên thì không thỏa mãn vì một vế bằng $3$ (dư $3$) còn vế kia chia hết cho $9$ là điều không thể *đồng thời* xảy ra.
- *Cách 2:* Lập luận rồi đưa về đẳng thức $3(x^2 - k^2 - n) = 1$, ta thấy hai vế của đẳng thức đều không *đồng thời* chia hết cho $3$.

b) $(2x + 1)^2 - 4y = 4$.

**Bài toán 7.** Chứng tỏ tập hợp các số nguyên tố dạng $\{6m + 5\}$ là vô hạn.

**Bài toán 8.** Tìm tập hợp tất cả các cặp $(m, n)$ sao cho biểu thức:
$$m\left(n\sqrt{x^2+x} - \sqrt{2x^2+2x} - n - 1\right) - n\left(\sqrt{x^2+x} + \sqrt{2}\right) + \sqrt{2(x^2+x)} - \sqrt{2} = 0$$
luôn đúng với mọi $x$.

*Gợi ý:* Biến đổi phương trình đưa về dạng $f_1(m, n)\,g(x) + f_2(m, n) = 0$ với mọi $x \Leftrightarrow$ các hệ số đối với hàm số $g(x)$ *đồng thời* bằng không.

**Bài toán 9.** Tìm GTNN của biểu thức:
$$N = (\sqrt{x} + 1)^2 + x - 6\sqrt{x} + 10.$$

**Bài toán 10.** Giải phương trình:
$$5\sqrt{x - 2} + 3\sqrt{4 - x} = x^2 - 6x + 9 + 8\sqrt{2}.$$

**Bài toán 11.** Chứng minh rằng họ các đường thẳng $y = 2mx + 3m + 1$ đều luôn đi qua một điểm cố định.
