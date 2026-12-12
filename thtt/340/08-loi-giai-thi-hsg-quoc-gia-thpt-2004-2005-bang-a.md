---
layout: thtt_article
title: "Lời giải các bài toán thi học sinh giỏi Quốc gia THPT năm học 2004–2005 (Bảng A)"
slug: "08-loi-giai-thi-hsg-quoc-gia-thpt-2004-2005-bang-a"
section: "Thi học sinh giỏi Quốc gia"
author: "Vũ Đình Hòa"
issue: 340
month: "10"
year: 2005
magazine_pages: "10–11 & 14"
pages: "10–11 & 14"
lang: vi
permalink: /thtt/340/08-loi-giai-thi-hsg-quoc-gia-thpt-2004-2005-bang-a/
---

*VŨ ĐÌNH HÒA (ĐHSP Hà Nội)*

## Ngày thứ nhất (Bảng A)

### Bài 1

*Xét các số thực $x, y$ thỏa mãn điều kiện $x - 3\sqrt{x + 1} = 3\sqrt{y + 2} - y$. Hãy tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = x + y$.*

**Lời giải.** Viết lại hệ thức điều kiện dưới dạng $x + y = 3(\sqrt{x + 1} + \sqrt{y + 2})$. Kí hiệu $G$ là tập giá trị của $P$, ta có $a \in G \Leftrightarrow$ hệ sau (ẩn $x, y$) có nghiệm:

$$\begin{cases} 3(\sqrt{x + 1} + \sqrt{y + 2}) = a \\ x + y = a. \end{cases} \qquad \text{(I)}$$

Đặt $u = \sqrt{x + 1}$ và $v = \sqrt{y + 2}$, từ (I) ta có hệ (ẩn $u, v$):

$$\begin{cases} 3(u + v) = a \\ u^2 + v^2 = a + 3 \end{cases} \Leftrightarrow \begin{cases} u + v = \dfrac{a}{3} \\ uv = \dfrac{1}{2}\left(\dfrac{a^2}{9} - a - 3\right). \end{cases} \qquad \text{(II)}$$

Hệ (I) có nghiệm $\Leftrightarrow$ hệ (II) có nghiệm $u, v \ge 0 \Leftrightarrow$ phương trình (ẩn $t$) $18t^2 - 6at + a^2 - 9a - 27 = 0$ có hai nghiệm không âm:

$$\begin{cases} -a^2 + 18a + 54 \ge 0 \\ a \ge 0 \\ a^2 - 9a - 27 \ge 0 \end{cases} \Leftrightarrow \frac{9 + 3\sqrt{21}}{2} \le a \le 9 + 3\sqrt{15}.$$

Vậy $\min P = \dfrac{9 + 3\sqrt{21}}{2}$ và $\max P = 9 + 3\sqrt{15}$.

### Bài 2

*Trong mặt phẳng cho đường tròn $(O)$ cố định, bán kính $R$. Cho $A$ và $B$ là hai điểm cố định nằm trên đường tròn $(O)$ sao cho ba điểm $A, B, O$ không thẳng hàng. Xét một điểm $C$ nằm trên đường tròn $(O)$, $C$ không trùng với $A$ và $B$. Dựng đường tròn $(O_1)$ đi qua $A$ và tiếp xúc với đường thẳng $BC$ tại $C$; dựng đường tròn $(O_2)$ đi qua $B$ và tiếp xúc với đường thẳng $AC$ tại $C$. Hai đường tròn $(O_1)$ và $(O_2)$ cắt nhau tại điểm thứ hai $D$ khác $C$. Chứng minh rằng:*

1. $CD \le R$;
2. *Đường thẳng $CD$ luôn đi qua một điểm cố định, khi điểm $C$ di động trên đường tròn $(O)$ sao cho $C$ không trùng với $A$ và $B$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/hsgqg-hinh-1-bai-2.svg' | relative_url }}" alt="Hình 1 — Các đường tròn (O), (O1), (O2) và điểm cố định M">
  <figcaption>Hình 1</figcaption>
</figure>

1. Từ cách xác định $(O_1)$ và $(O_2)$ ta có:
   - $\widehat{CAD} = \widehat{DCB}$ (cùng bằng $\dfrac{1}{2}\operatorname{sđ}\overset{\frown}{CD}$ của $(O_1)$) $(1)$;
   - $\widehat{ACD} = \widehat{CBD}$ (cùng bằng $\dfrac{1}{2}\operatorname{sđ}\overset{\frown}{CD}$ của $(O_2)$) $(2)$.

   Suy ra $\triangle DAC \sim \triangle DCB \Rightarrow \dfrac{DA}{DC} = \dfrac{DC}{DB} \Rightarrow CD^2 = DA \cdot DB$ $(3)$.

   Áp dụng định lí côsin cho $\triangle ADB$:

   $$AB^2 = AD^2 + DB^2 - 2AD \cdot DB \cos\widehat{ADB} \ge 2AD \cdot DB(1 - \cos\widehat{ADB}) = 2CD^2(1 - \cos\widehat{ADB}). \qquad (4), (5)$$

   Vì $AB = 2R\sin\widehat{ACB}$, suy ra $2R^2\sin^2\widehat{ACB} \ge CD^2(1 - \cos\widehat{ADB})$ $(6)$.

   Từ $(1)$ và $(2)$ có $\widehat{CAD} + \widehat{ACD} = \widehat{DCB} + \widehat{CBD} = \widehat{ACB}$ $(7)$, do đó $\widehat{ADC} = \widehat{BDC} = 180^\circ - \widehat{ACB}$ $(8)$.

   Tùy thuộc vào $\widehat{ACB}$ nhọn (khi đó $C, D$ cùng phía với $AB$) hay tù (khi đó $C, D$ khác phía với $AB$), ta có $\widehat{ADB} = 2\widehat{ACB}$ hoặc $\widehat{ADB} = 360^\circ - 2\widehat{ACB}$. Trong cả hai trường hợp đều có $\cos\widehat{ADB} = \cos(2\widehat{ACB})$, tức $1 - \cos\widehat{ADB} = 2\sin^2\widehat{ACB}$. Thay vào $(6)$ ta được $CD \le R$ (đpcm).

2. Từ các kết quả trên dễ thấy:
   - $CD$ là đường phân giác của $\widehat{ADB}$ $(9)$;
   - $O$ và $D$ nằm cùng phía đối với đường thẳng $AB$ $(10)$;
   - $\widehat{ADB} = \widehat{AOB}$ $(11)$.

   Suy ra khi $C$ di động thì $D$ di động trên cung $AOB$ của đường tròn cố định $(AOB)$. Từ $(9)$ suy ra đường thẳng $CD$ luôn đi qua điểm cố định là trung điểm $M$ của cung $AB$ không chứa $O$ của đường tròn $(AOB)$.

### Bài 3

*Trong mặt phẳng, cho bát giác lồi $A_1 A_2 A_3 A_4 A_5 A_6 A_7 A_8$ mà không có ba đường chéo nào của nó cắt nhau tại một điểm. Ta gọi mỗi giao điểm của hai đường chéo của một bát giác là một nút. Xét các tứ giác lồi mà mỗi tứ giác đều có cả bốn đỉnh của bát giác đã cho (gọi là tứ giác con). Hãy tìm số nguyên dương $n$ nhỏ nhất có tính chất: Có thể tô màu $n$ nút sao cho với mọi $i, k \in \{1, 2, 3, 4, 5, 6, 7, 8\}$ và $i \ne k$, nếu kí hiệu $s(i, k)$ là số tứ giác con nhận $A_i, A_k$ làm đỉnh và đồng thời có giao điểm hai đường chéo là một nút đã được tô màu thì tất cả các giá trị $s(i, k)$ đều bằng nhau.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/hsgqg-hinh-2-do-thi-luong-phan.svg' | relative_url }}" alt="Hình 2 — Đồ thị lưỡng phân giữa tập đỉnh A và tập đỉnh B">
  <figcaption>Hình 2</figcaption>
</figure>

Dựng đồ thị lưỡng phân với hai tập đỉnh $A$ và $B$: $A$ là tập các tứ giác có 4 đỉnh thuộc $\{1, \dots, 8\}$ mà giao điểm hai đường chéo của nó được tô màu ($|A| = n$), $B$ là tập tất cả các cặp đỉnh $(i, k)$ ($i \ne k$, $|B| = C_8^2 = 28$). Nối đỉnh thuộc $A$ với đỉnh $(i, k) \in B$ nếu tứ giác tương ứng nhận $i$ và $k$ làm đỉnh.

Mỗi đỉnh của $A$ có đúng $C_4^2 = 6$ cạnh xuất phát, còn mỗi đỉnh của $B$ có bậc $s(i, k) = x$ không đổi. Đếm số cạnh theo hai cách ta được $6n = 28x$, suy ra $n \vdots 14$, do đó $n \ge 14$.

Ta chỉ ra $n = 14$ đạt được. Xét 4 đường chéo chính nối các cặp đỉnh đối diện của bát giác, đánh số các đầu mút như hình 3. Tô màu $6$ giao điểm của 4 đường chéo chính này, cộng thêm $8$ giao điểm của các tứ giác sinh bởi 4 cặp cạnh không kề nhau (nét vẽ liền trong hình) với các đường chéo có cách đều các đỉnh của nó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/hsgqg-hinh-3-bat-giac.svg' | relative_url }}" alt="Hình 3 — Cách đánh số đỉnh và tô màu 14 nút trên bát giác">
  <figcaption>Hình 3</figcaption>
</figure>

Cụ thể, 14 tứ giác tương ứng với 14 nút tô màu là:
$(1, 2, 3, 4)$, $(1, 2, 5, 6)$, $(1, 2, 7, 8)$, $(1, 3, 5, 7)$, $(1, 3, 6, 8)$, $(1, 4, 5, 8)$, $(1, 4, 6, 7)$, $(2, 3, 5, 8)$, $(2, 3, 6, 7)$, $(2, 4, 5, 7)$, $(2, 4, 6, 8)$, $(3, 4, 5, 6)$, $(3, 4, 7, 8)$ và $(5, 6, 7, 8)$. Kiểm tra trực tiếp thấy mọi cặp $(i, k)$ xuất hiện đúng $3$ lần, thỏa mãn yêu cầu đề bài.

*(Kì sau đăng tiếp)*
