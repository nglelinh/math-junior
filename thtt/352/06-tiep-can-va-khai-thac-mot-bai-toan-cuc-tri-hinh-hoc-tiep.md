---
layout: thtt_article
title: "Tiếp cận và khai thác một bài toán cực trị hình học từ những phương cách khác nhau (Tiếp theo kì trước)"
slug: "06-tiep-can-va-khai-thac-mot-bai-toan-cuc-tri-hinh-hoc-tiep"
section: "Phương pháp giải toán"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 352
month: "10"
year: 2006
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/352/06-tiep-can-va-khai-thac-mot-bai-toan-cuc-tri-hinh-hoc-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## II. Khai thác bài toán theo những hướng khác nhau

### 1. Từ chu vi sang diện tích và cực trị lượng giác

Bài toán cực trị xuất phát (gốc) là một bài toán cực trị hình học trong mặt phẳng, liên quan đến độ dài đoạn thẳng, cụ thể là chu vi của một tứ giác nội tiếp một đường tròn cho trước có hai đường chéo vuông góc ở một điểm cố định cho trước nằm trong đường tròn đó. Bây giờ thay chu vi bởi diện tích, ta có ngay bài toán tương tự phát biểu như sau:

**Bài toán 1.** *Trong các tứ giác lồi $ABCD$ nội tiếp đường tròn $(O; a)$ cho trước sao cho các đường chéo $AC$ và $BD$ vuông góc với nhau ở một điểm $P$ cố định nằm trong đường tròn ($OP = d < a$), hãy xác định tứ giác có diện tích lớn nhất và tứ giác có diện tích nhỏ nhất và tính các diện tích đó theo $a$ và $d$.*

Nếu đặt $\widehat{AOB} = 2x$, $\widehat{BOC} = 2y$, $\widehat{COD} = 2z$, $\widehat{DOA} = 2t$ thì lúc đó $\widehat{ACB} = \widehat{ADB} = x, \dots, \widehat{DBA} = \widehat{DCA} = t$, ta có $0 < x, y, z, t < \dfrac{\pi}{2}$, $x + z = y + t = \dfrac{\pi}{2}$,

$$\frac{AB}{\sin x} = \frac{BC}{\sin y} = \frac{CD}{\sin z} = \frac{DA}{\sin t} = 2a.$$

Để ý rằng $x, y$ được ràng buộc bởi điều kiện $\sin 2x \cdot \sin 2y = \dfrac{b^2}{a^2}$. Ta có bài toán cực trị lượng giác sau:

**Bài toán 2.** *Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức lượng giác sau*

$$f(x, y) = \sin x + \cos x + \sin y + \cos y,$$

*với $0 < x, y < \dfrac{\pi}{2}$ thỏa mãn điều kiện $\sin 2x \cdot \sin 2y = k^2$ ($0 < k \le 1$).*

### 2. Mở rộng sang hình học không gian

Ngoài ra, lẽ tự nhiên chúng ta liên tưởng đến bài toán tương tự (mở rộng) trong hình học không gian. Chẳng hạn, thay đường tròn bởi mặt cầu, góc vuông bởi góc tam diện vuông, tứ giác nội tiếp có hai đường chéo vuông góc bởi hình bát diện nội tiếp mặt cầu, là hợp của hai chóp tứ giác có chung đáy và có ba đường chéo (cũng là ba dây cung của mặt cầu) đồng quy tại một điểm cố định nằm trong mặt cầu và vuông góc với nhau từng đôi một. Thế thì ta có các bài toán tương tự trong không gian như sau:

*Cho mặt cầu $(\mathscr{C})$ tâm $O$, bán kính $a$ và một điểm $P$ cố định nằm trong mặt cầu ($OP = d < a$). Xét các hình bát diện lồi $\mathscr{K}(C.ABA'B'.C')$ nội tiếp mặt cầu $(\mathscr{C})$ nói trên sao cho các dây cung $AA', BB', CC'$ của $(\mathscr{C})$ cũng là các đường chéo của $\mathscr{K}$, đôi một vuông góc với nhau ở điểm $P$.*

**Bài toán 3.** *Hãy xác định hình bát diện có thể tích lớn nhất và hình bát diện có thể tích nhỏ nhất và tính các thể tích đó theo $a$ và $d$.*

**Bài toán 4.** *Hãy xác định bát diện $\mathscr{K}_1$ có tổng độ dài các cạnh (trên các mặt) lớn nhất và hình bát diện $\mathscr{K}_2$ có tổng độ dài các cạnh nhỏ nhất và tính các độ dài lớn nhất $l_M$ và nhỏ nhất $l_m$ theo $a$ và $d$.*

**Bài toán 5.** *Hãy xác định hình bát diện $\mathscr{K}_0$ có diện tích toàn phần lớn nhất và hình bát diện $\mathscr{K}'_0$ có diện tích toàn phần nhỏ nhất và tính các diện tích $S_0, S'_0$ đó theo $a$ và $d$.*

### Chú thích và gợi ý hướng giải Bài toán 4 và tổng quát hóa bài toán đó

Để giải bài toán 4, trước hết chúng ta hãy phát biểu nội dung bài toán 4 sang ngôn ngữ đại số (trên cơ sở tổng quát hóa bài toán cực trị đại số được phát biểu trong lời giải 2 dưới dạng ngôn ngữ đại số của nội dung bài toán cực trị hình học gốc ở trên). Rồi từ đó chúng ta đề xuất được một *bài toán mới* tổng quát hơn nữa về cực trị đại số sau đây.

**Bài toán 6** *(Bài toán cực trị đại số).*

#### a) Phát biểu bài toán

*Xét $2n$ biến số thực dương $x_i, x'_i$ ($i = 1, 2, \dots, n$) thỏa mãn các điều kiện sau:*

$$\begin{cases}
a - \sqrt{a^2 - b^2} \le x_i, x'_i \le a + \sqrt{a^2 - b^2} & (1) \\
x_i x'_i = b^2 \quad (0 < b \le a) & (2) \\
\displaystyle\sum_{i=1}^n (x_i^2 + {x'_i}^2) = 4a^2 + 2(n - 2)b^2, \quad (n \ge 2). & (3)
\end{cases}$$

*Tìm giá trị lớn nhất $p_M$ và giá trị nhỏ nhất $p_m$ của hàm $2n$ biến $x_i, x'_i$ ($i \in \{1, 2, \dots, n\}, n \ge 2$) sau đây:*

$$p(x_1; x'_1; \dots; x_n; x'_n) = \sum_{1 \le i < j \le n} \left(\sqrt{x_i^2 + x_j^2} + \sqrt{x_i^2 + {x'_j}^2} + \sqrt{ {x'_i}^2 + x_j^2} + \sqrt{ {x'_i}^2 + {x'_j}^2}\right). \qquad (*)$$

*Chú thích:* Nếu đặt $p_{ij} = p_{ij}(x_i; x'_i; x_j; x'_j)$ thì $(*)$ được viết gọn lại là $p(x_1; x'_1; \dots; x_n; x'_n) = \displaystyle\sum_{1 \le i < j \le n} p_{ij}(x_i; x'_i; x_j; x'_j)$, gồm tất cả $\dfrac{1}{2}(n-1)n = C_n^2$ hàm $p_{ij}$.

#### b) Gợi ý phương án giải

Đặt $X_i = x_i + x'_i$, $X_j = x_j + x'_j$; $x_i^2 + {x'_i}^2 + x_j^2 + {x'_j}^2 = 4a_{ij}^2$; $x_0 = 2b$, $X_0 = 2a$. Thế thì $4b^2 = 4x_i x'_i \le X_i^2 \le 4a_{ij}^2$; $X_i^2 + X_j^2 = 4a_{ij}^2 + 4b^2$.

Từ đó, hãy thiết lập các BĐT và ĐT sau:

$$2b = x_0 \le X_i \le 2a_{ij} \le 2a$$

$$\sum_{i=1}^n X_i^2 = 4a^2 + 2(n-2)b^2 + 2nb^2 = 4a^2 + 4(n-1)b^2 = X_0^2 + (n-1)x_0^2$$

$$p_{ij}^2 = (X_i + X_j)^2 + 4a_{ij}(X_i + X_j) + 4(a_{ij}^2 + b^2)$$

$$p_{ij} \le p_{ijM} = 2\left(a_{ij}\sqrt{2} + \sqrt{a_{ij}^2 + b^2}\right), \qquad p_{ij} \ge p_{ijm} = 4\sqrt{a_{ij}(a_{ij} + b)}.$$

#### c) Đáp số

$$p_M = (n - 1)\left(\sqrt{2n(2a^2 + (n - 2)b^2)} + \sqrt{2n(a^2 + (n - 1)b^2)}\right) \qquad (4)$$

$$\Leftrightarrow X_1 = X_2 = \dots = X_n = \frac{2}{n}\sqrt{na^2 + n(n - 1)b^2};$$

$$p_m = 4\left((n - 1)\sqrt{a(a + b)} + \frac{1}{2}(n - 1)(n - 2)b\sqrt{2}\right) \qquad (5)$$

$$\Leftrightarrow \begin{cases} X_i = x_i + x'_i = 2a, & (i \in \{1, 2, \dots, n\}) \\ X_j = 2b, & j \ne i. \end{cases}$$

*Chú thích:*
- Với $n = 2$ thì $p_M = 2\bigl(a\sqrt{2} + \sqrt{a^2+b^2}\bigr)$ và $p_m = 4\sqrt{a(a+b)}$; ta thấy lại kết quả đã thu được ở phần I (các lời giải 1, 2).
- Với $n = 3$ (và do đó $2n = 6$) thì nội dung bài toán 6 chính là *nội dung ngôn ngữ đại số của bài toán 4*. Bởi vậy, cho $n = 3$ vào các vế phải của $(4)$ và $(5)$ ở trên ta được ngay lập tức đáp số của bài toán 4.
- Tương đối *dễ* hơn cả là các bài toán 1, 2, 3 dành cho bạn đọc tự giải xem là *bài tập*. Bạn nào có điều kiện về thời gian và muốn tập thể thao về trí tuệ, xin *hãy thử sức* với các bài toán 4 và 5. Chúc các bạn thành công.
