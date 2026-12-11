---
layout: thtt_article
title: "Những bài toán thi vô địch quốc tế lần thứ 21 (Tiếp theo kỳ trước)"
slug: "02-nhung-bai-toan-thi-vo-dich-quoc-te-lan-thu-21-tiep"
section: "Toán học quốc tế"
author: "C. T."
issue: 111
month: "11–12"
year: 1979
magazine_pages: "4–6"
lang: vi
permalink: /thtt/111/02-nhung-bai-toan-thi-vo-dich-quoc-te-lan-thu-21-tiep/
---

**Bài 4.** *Cho $P$ là điểm nằm trong mặt phẳng $\pi$ và $Q$ là điểm nằm ngoài $\pi$. Tìm các điểm $R$ trong mặt phẳng $\pi$ sao cho biểu thức $(QP + PR)/QR$ có giá trị lớn nhất.*

*(Mỹ đề nghị, 6 điểm)*

**Lời giải.** Qua $P$ kẻ đường thẳng $xy$ trong mặt phẳng $\pi$ và lấy trên đường thẳng đó điểm $S$ sao cho $\widehat{QPS} > 90^\circ$ và $PS = PQ$ (hình 4). Rõ ràng là nếu chọn điểm $R$ trên đường $xy$ khác phía với $S$ đối với điểm $P$ thì giá trị của $(QP + PR)/QR$ sẽ lớn hơn so với vị trí của $R$ cùng phía với $S$.

Lấy $R$ trên $xy$, khác phía với $S$, ta có:

$$(QP + PR)/QR = SR/QR = \sin\widehat{SQR} / \sin\widehat{QSP}.$$

Tỉ số trên đạt giá trị lớn nhất khi và chỉ khi $\sin\widehat{QSP}$ có giá trị nhỏ nhất và $\sin\widehat{SQR} = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/111/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4: Mặt phẳng pi, đường thẳng xy chứa các điểm S, P, H, R và điểm Q ngoài mặt phẳng">
  <figcaption>Hình 4</figcaption>
</figure>

- Muốn cho $\sin\widehat{QSP}$ nhỏ nhất thì $\widehat{QSP}$ có giá trị nhỏ nhất, hay $\widehat{QPR}$ có giá trị nhỏ nhất, tức là khi đường $xy$ chứa hình chiếu của $PQ$ trên mặt phẳng $\pi$.
- Muốn cho $\sin\widehat{SQR} = 1$ thì $\widehat{SQR} = 90^\circ$, tức là khi $PR = PQ$.

Vậy *điểm $R$ nằm trên đường thẳng đi qua $P$ và chân đường vuông góc $H$ hạ từ $Q$ xuống mặt phẳng $\pi$ và cách $P$ một khoảng bằng $PQ$ thì biểu thức $(PQ + PR)/QR$ có giá trị lớn nhất.*

Dễ thấy rằng nếu $PQ$ không vuông góc với $\pi$ thì chỉ có một điểm $R$, còn nếu $PQ \perp \pi$ ($P$ trùng với $H$) thì tập hợp các điểm $R$ là cả một đường tròn tâm $P$ bán kính bằng $PQ$.

---

**Bài 5.** *Tìm tất cả những số thực $a$ sao cho tồn tại $5$ số thực không âm $x_1, x_2, x_3, x_4, x_5$, thỏa mãn các hệ thức:*

$$\sum_{k=1}^{5} k x_k = a, \qquad \sum_{k=1}^{5} k^3 x_k = a^2, \qquad \sum_{k=1}^{5} k^5 x_k = a^3.$$

*(I-xra-en đề nghị, 7 điểm).*

**Lời giải.** Từ các hệ thức ở đầu bài suy ra:

$$\left(\sum_{k=1}^{5} k^3 x_k\right)^2 = \sum_{k=1}^{5} k x_k \cdot \sum_{k=1}^{5} k^5 x_k,$$

tức là:

$$\begin{aligned}
(x_1 + 2^3 x_2 + 3^3 x_3 + 4^3 x_4 + 5^3 x_5)^2 &= (x_1 + 2x_2 + 3x_3 + 4x_4 + 5x_5) \\
&\quad \times (x_1 + 2^5 x_2 + 3^5 x_3 + 4^5 x_4 + 5^5 x_5).
\end{aligned}$$

Sau khi khai triển cả hai vế ta sẽ được đẳng thức mà hệ số của các $x_k^2$ ở hai vế đều bằng nhau, trong khi đó với mọi tích $x_i x_j$ ($i \neq j$) thì các hệ số của nó ở vế phải đều lớn hơn hệ số của nó ở vế trái. Điều đó chứng tỏ mọi tích $x_i x_j$ ($i \neq j$) đều bằng $0$, tức là *trong $5$ số $x_k$ thì chỉ có nhiều nhất một số dương.*

- Nếu mọi $x_k = 0$ thì $a = 0$.
- Nếu $x_1 > 0$ thì hệ thức thứ nhất (ở đầu bài) cho $x_1 = a$, hệ thức thứ hai cho $x_1 = a^2$. Vậy $a = 1$, các giá trị này của $x_1$ và $a$ cũng thỏa mãn hệ thức thứ ba.
- Nếu $x_2 > 0$ thì hệ thức thứ nhất cho $2x_2 = a \Rightarrow x_2 = a/2$, thay vào hệ thức thứ hai ta tìm được $a = 4$, các giá trị $a = 4$ và $x_2 = 4 : 2 = 2$ cũng thỏa mãn hệ thức thứ ba.
- Nếu $x_3 > 0$ thì hệ thức thứ nhất cho $3x_3 = a \Rightarrow x_3 = a/3$, thay vào hệ thức thứ hai ta tìm được $a = 9$, hệ thức thứ 3 cũng được thỏa mãn.
- Tương tự, nếu $x_4 > 0$ ta tìm được $a = 16$.
- Nếu $x_5 > 0$ ta tìm được $a = 25$.

Bài toán có các nghiệm là $a = 0, 1, 4, 9, 16, 25$.

---

**Bài 6.** *Một con ếch nhảy từ đỉnh $A$ đến đỉnh đối tâm $E$ của một hình bát giác đều. Tại mỗi đỉnh của bát giác trừ đỉnh $E$, con ếch có thể nhảy một bước tới một trong hai đỉnh kề. Đến $E$ thì ếch dừng lại và ở luôn tại đó.*

*Gọi $a_n$ là số đường đi phân biệt của con ếch đi từ $A$ đến $E$ bằng đúng $n$ bước nhảy.*

*Chứng minh rằng:*

$$\begin{aligned}
a_{2n-1} &= 0 \\
a_{2n} &= \frac{1}{\sqrt{2}}\left[(2 + \sqrt{2})^{n-1} - (2 - \sqrt{2})^{n-1}\right]
\end{aligned}$$

*(CHLB Đức đề nghị, 7 điểm)*

**Lời giải.** Nếu mỗi bước con ếch nhảy thuận chiều kim đồng hồ ta biểu thị bằng một dấu cộng và mỗi bước con ếch nhảy ngược chiều kim đồng hồ ta biểu thị bằng một dấu trừ thì mỗi đường đi phân biệt của con ếch có $n$ bước nhảy sẽ được biểu thị bằng một dãy $n$ dấu cộng và trừ. Dễ thấy rằng mỗi dãy đều có hai tính chất:

1. Số dấu cộng và trừ chênh nhau đúng $4$.
2. Một dãy con gồm các dấu từ dấu thứ nhất đến dấu thứ $m$ với $m < n$ tùy ý có các dấu cộng và trừ chênh nhau không quá $3$.

**1.** Rõ ràng $a_{2n-1} = 0$, vì một dãy $2n - 1$ dấu thì số dấu cộng và số dấu trừ phải có một số lẻ và một số chẵn không thể chênh nhau đúng $4$, tức là không thỏa mãn tính chất 1).

**2.** Xét các dãy $2n$ dấu có số dấu cộng nhiều hơn số dấu trừ (ứng với các đường đi đến $E$ qua đoạn $DE$, hình 5), ta gọi tắt các dãy đó là các *dãy cộng $2n$*. Số các dãy cộng $2n$ là $b_{2n} = a_{2n}/2$.

Trước hết ta chứng minh công thức:

$$b_{2n} = 4b_{2n-2} - 2b_{2n-4} \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/111/figures/fig-02-h5.svg' | relative_url }}" alt="Hình 5: Hình bát giác đều ABCDEFGH với hai đỉnh đối tâm A và E">
  <figcaption>Hình 5</figcaption>
</figure>

Dễ thấy rằng $b_2 = 0$, $b_4 = 1$, $b_6 = 4$. Do đó có thể viết $b_6 = 4b_4 - 2b_2$, tức là công thức $(*)$ đúng với $n = 3$.

Giả sử $(*)$ đúng với $n = k - 1$:

$$b_{2k-2} = 4b_{2k-4} - 2b_{2k-6}.$$

Ta chứng minh $(*)$ cũng sẽ đúng với $n = k$.

Các dãy cộng $2k$ bao gồm các dãy sau đây:

- (a) Các dãy có dấu trừ cuối cùng ở vị trí thứ $2k - 2$;
- (b) Các dãy có dấu trừ cuối cùng ở vị trí thứ $2k - 3$;
- (c) Các dãy có dấu trừ cuối cùng ở vị trí thứ $2k - 4$;
- (d) Các dãy có dấu trừ cuối cùng ở vị trí thứ $2k - 5$;
- (e) Các dãy có dấu trừ cuối cùng ở vị trí thứ $2k - 6$;
- (f) Các dãy có dấu trừ cuối cùng ở vị trí thứ $2k - 7$.

Ngoài ra không còn dãy nào khác vì dễ thấy rằng với mỗi dãy cộng thì:

- Hai dấu cuối cùng phải là hai dấu cộng;
- Không thể cả $8$ dấu cuối cùng là dấu cộng, vì nếu vậy thì một trong hai tính chất 1) hoặc 2) sẽ không được thỏa mãn.

Ta tính từng loại dãy trên:

- Mỗi dãy cộng $2k - 2$ đều có dấu trừ cuối cùng ở trước vị trí thứ $2k - 3$, vì vậy từ mỗi dãy cộng $2k - 2$ sẽ lập được một dãy cộng $2k$ loại (a) bằng cách thêm một cặp $+-$ vào trước hai dấu cộng cuối cùng và lập được một dãy loại (b) bằng cách thêm một cặp $-+$ vào trước hai dấu cộng cuối cùng. Như vậy có ít nhất $b_{2k-2}$ dãy loại (a) và $b_{2k-2}$ dãy loại (b). Ta chứng minh số dãy loại (a) đúng bằng $b_{2k-2}$. Thật vậy, dễ thấy rằng bất kỳ dãy loại (a) nào thì dấu ở vị trí $2k - 3$ là dấu cộng và dấu ở vị trí $2k - 2$ là dấu trừ. Vì vậy khi bỏ cặp $+-$ này đi thì sẽ được một dãy cộng $2k - 2$. Nếu số dãy loại (a) nhiều hơn $b_{2k-2}$ thì bằng cách trên ta sẽ tìm được nhiều hơn $b_{2k-2}$ dãy cộng $2k - 2$ là điều vô lý. Chứng minh tương tự ta có số dãy loại (b) đúng bằng $b_{2k-2}$.
- Suy luận tương tự như trên sẽ thấy số dãy loại (c) bằng số dãy cộng $2k - 2$ không có dấu trừ ở vị trí $2k - 4$, tức là số dãy loại (c) bằng $b_{2k-2} - b_{2k-4}$.
- Số dãy loại (d) bằng số dãy cộng $2k - 2$ không có dấu trừ ở vị trí $2k - 4, 2k - 5$, tức là bằng:
$$b_{2k-2} - b_{2k-4} - b_{2k-4} = b_{2k-2} - 2b_{2k-4}.$$
- Số dãy loại (e) bằng số dãy cộng $2k - 2$ không có dấu trừ ở các vị trí $2k - 4, 2k - 5, 2k - 6$, bằng:
$$b_{2k-2} - 2b_{2k-4} - (b_{2k-4} - b_{2k-6}) = b_{2k-2} - 3b_{2k-4} + b_{2k-6}.$$
- Số dãy loại (f) bằng số dãy cộng $2k - 2$ không có dấu trừ ở các vị trí $2k - 4, 2k - 5, 2k - 6, 2k - 7$, bằng:
$$b_{2k-2} - 3b_{2k-4} + b_{2k-6} - (b_{2k-4} - 2b_{2k-6}) = b_{2k-2} - 4b_{2k-4} + 3b_{2k-6}.$$

Tổng số cả $6$ loại bằng:

$$\begin{aligned}
b_{2k} &= 6b_{2k-2} - 10b_{2k-4} + 4b_{2k-6} \\
&= 4b_{2k-2} - 2b_{2k-4} + 2(b_{2k-2} - 4b_{2k-4} + 2b_{2k-6}).
\end{aligned}$$

Theo giả thiết qui nạp $b_{2k-2} = 4b_{2k-4} - 2b_{2k-6}$, nên biểu thức trong ngoặc bằng $0$. Vậy:

$$b_{2k} = 4b_{2k-2} - 2b_{2k-4}.$$

Đẳng thức $(*)$ được chứng minh.

Từ $(*)$ suy ra đẳng thức:

$$a_{2k} = 4a_{2k-2} - 2a_{2k-4} \qquad (**)$$

Bây giờ dùng $(**)$ và cũng bằng qui nạp ta chứng minh:

$$a_{2n} = \frac{1}{\sqrt{2}}\left[(2 + \sqrt{2})^{n-1} - (2 - \sqrt{2})^{n-1}\right] \qquad (1)$$

Dễ kiểm tra được (1) đúng với $n = 1, 2, 3$. Giả sử (1) đã đúng với $n \le k$, ta chứng minh (1) cũng sẽ đúng với $n = k + 1$.

Thật vậy, từ $(**)$ và từ giả thiết qui nạp ta có:

$$\begin{aligned}
a_{2k+2} &= 4a_{2k} - 2a_{2k-2} \\
&= 4\cdot\frac{1}{\sqrt{2}}\left[(2 + \sqrt{2})^{k-1} - (2 - \sqrt{2})^{k-1}\right] - 2\cdot\frac{1}{\sqrt{2}}\left[(2 + \sqrt{2})^{k-2} - (2 - \sqrt{2})^{k-2}\right] \\
&= \frac{1}{\sqrt{2}}\left\{\left[4(2 + \sqrt{2}) - 2\right](2 + \sqrt{2})^{k-2} - \left[4(2 - \sqrt{2}) - 2\right](2 - \sqrt{2})^{k-2}\right\} \\
&= \frac{1}{\sqrt{2}}\left[(6 + 4\sqrt{2})(2 + \sqrt{2})^{k-2} - (6 - 4\sqrt{2})(2 - \sqrt{2})^{k-2}\right] \\
&= \frac{1}{\sqrt{2}}\left[(2 + \sqrt{2})^2 (2 + \sqrt{2})^{k-2} - (2 - \sqrt{2})^2 (2 - \sqrt{2})^{k-2}\right] \\
&= \frac{1}{\sqrt{2}}\left[(2 + \sqrt{2})^k - (2 - \sqrt{2})^k\right] \qquad (\text{đ.p.c.m.}).
\end{aligned}$$

Như vậy công thức (1) được chứng minh.

*C. T.*
