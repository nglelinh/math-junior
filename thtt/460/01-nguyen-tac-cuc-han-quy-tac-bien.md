---
layout: thtt_article
title: "Nguyên tắc cực hạn — Quy tắc \"Biên\""
slug: "01-nguyen-tac-cuc-han-quy-tac-bien"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Khánh Nguyên"
issue: 460
month: "10"
year: 2015
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/460/01-nguyen-tac-cuc-han-quy-tac-bien/
---

*NGUYỄN KHÁNH NGUYÊN (3/29E, Đà Nẵng, Hải Phòng)*

Trong quá trình giải toán, ngoài việc nắm vững kiến thức cơ bản chúng ta còn phải biết vận dụng một số phương pháp giải toán đặc biệt như phương pháp phản chứng, quy nạp toán học, nguyên tắc Dirichlet, nguyên tắc cực hạn,... Có người gọi đó là nguyên tắc *"Khởi đầu cực trị"*, nguyên tắc cực hạn, còn theo tác giả có thể gọi là **quy tắc "biên"**: khi giải một số bài toán hãy nhìn các yếu tố rộng ra bên ngoài (biên) — với đoạn thẳng quan tâm hai đầu mút, với tập hợp số quan tâm giá trị lớn nhất hoặc nhỏ nhất,...

### Thí dụ 1.
*Trên đường thẳng cho một tập điểm $M$ sao cho mỗi điểm của $M$ là trung điểm của một đoạn thẳng nối hai điểm khác thuộc $M$. Chứng minh rằng $M$ là một tập hợp vô hạn.*

**Lời giải.** Giả sử đường thẳng đặt nằm ngang và $M$ hữu hạn. Khi đó $M$ có một điểm $A$ nằm tận cùng bên trái (biên trái). Rõ ràng $A$ không thể là trung điểm của đoạn thẳng nối hai điểm khác của $M$, suy ra $A \notin M$, mâu thuẫn. Vậy $M$ vô hạn.

### Thí dụ 2.
*Trên mặt phẳng cho một tập điểm $M$ sao cho mỗi điểm của $M$ là trung điểm của một đoạn thẳng nối hai điểm khác thuộc $M$. Chứng minh rằng $M$ là một tập hợp vô hạn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 2">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** (h.1) Giả sử $M$ hữu hạn. Khi đó tồn tại đoạn thẳng nối hai điểm của $M$ có độ dài lớn nhất, giả sử là $AB$. Theo đề bài $B$ là trung điểm của đoạn $CD$ ($C, D \in M$). Nếu $AB \perp CD$ thì $AC = AD > AB$; nếu $AB$ không vuông góc $CD$ thì $\widehat{ABC}$ hoặc $\widehat{ABD}$ tù, suy ra $AC > AB$ hoặc $AD > AB$, trái với cách chọn $AB$. Vậy $M$ vô hạn.

### Thí dụ 3.
*Trên mặt phẳng cho $n$ đường thẳng ($n \ge 3$), không có hai đường nào song song, không có ba đường nào đồng quy. Chứng minh rằng với mọi đường thẳng $d_1$ trong số đó, luôn có phần mặt phẳng kề với $d_1$ có hình tam giác.*

**Lời giải.** Gọi các đường thẳng là $d_1, d_2, \dots, d_n$. Trong các giao điểm của các đường thẳng còn lại, chọn giao điểm có khoảng cách đến $d_1$ nhỏ nhất; giả sử đó là giao điểm của $d_2$ và $d_3$. Khi đó tam giác tạo bởi $d_1, d_2, d_3$ không bị đường thẳng nào khác cắt qua, nên là phần mặt phẳng kề với $d_1$ thỏa mãn đề bài.

### Thí dụ 4.
*Trên mặt phẳng cho $n$ đường thẳng ($n \ge 3$), hai đường bất kì đều cắt nhau và qua mỗi giao điểm có thêm ít nhất một đường thẳng khác đi qua. Chứng minh $n$ đường thẳng đó đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 4">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** (h.2) Giả sử $n$ đường thẳng không đồng quy. Chọn cặp giao điểm $K$ và đường thẳng $h$ không đi qua $K$ có khoảng cách từ $K$ đến $h$ nhỏ nhất. Qua $K$ có ít nhất ba đường thẳng cắt $h$ tại $A, B, C$ theo thứ tự đó. Qua $B$ có thêm đường thẳng $k$ cắt $KC$ (hoặc $KA$) tại điểm trong $D$. Khi đó $D$ gần $h$ hơn $K$, trái với cách chọn $(K, h)$. Vậy $n$ đường thẳng đồng quy.

### Thí dụ 5.
*Chứng minh rằng trong một ngũ giác lồi bất kì luôn tìm được ba đường chéo có độ dài là ba cạnh của một tam giác.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 5">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** (h.3) Giả sử $AD$ là đường chéo lớn nhất của ngũ giác lồi $ABCDE$. Ta chỉ cần chứng minh $AD < AC + BD$, điều này hiển nhiên theo bất đẳng thức tam giác (vì hai đường chéo $AC, BD$ cắt nhau trong ngũ giác hoặc $AD < AE + ED$...).

### Thí dụ 6.
*Trên mặt phẳng cho $n$ điểm ($n \ge 3$), biết diện tích mọi tam giác có $3$ đỉnh trong $n$ điểm đó không lớn hơn $1$. Chứng minh cả $n$ điểm nằm trong một tam giác có diện tích bằng $4$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 6">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** (h.4) Chọn tam giác $KLM$ có diện tích lớn nhất trong số các tam giác tạo bởi $n$ điểm. Qua $K, L, M$ lần lượt vẽ các đường thẳng $d \parallel LM,\; l \parallel KM,\; m \parallel KL$. Nếu có điểm $N$ nằm khác phía $L$ so với $d$ thì $S_{NLM} > S_{KLM}$ (vô lí). Do đó cả $n$ điểm nằm trong (hoặc trên cạnh) tam giác tạo bởi $d, l, m$, tam giác này có diện tích bằng $4S_{KLM} \le 4$.

### Thí dụ 7.
*Giả sử $O$ nằm trong một đa giác lồi, từ $O$ hạ các đường vuông góc xuống các đường thẳng chứa cạnh đa giác. Chứng minh ít nhất một chân đường vuông góc nằm trên chính cạnh đó (không nằm trên phần kéo dài).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 7">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** (h.5) Chọn cạnh $AB$ có khoảng cách $OE$ từ $O$ đến đường thẳng $AB$ nhỏ nhất. Nếu $E$ nằm ngoài đoạn $AB$ thì đoạn $OE$ cắt một cạnh khác (chẳng hạn $BC$) tại $G$. Hạ $OF \perp BC$, ta có $OF < OG < OE$, mâu thuẫn với tính nhỏ nhất của $OE$. Vậy $E$ thuộc cạnh $AB$.

### Thí dụ 8.
*Trên mặt phẳng cho $n$ điểm ($n \ge 3$) không có ba điểm nào thẳng hàng. Chứng minh tồn tại một đường tròn đi qua $3$ điểm đã cho mà không chứa điểm nào còn lại ở bên trong.*

**Lời giải.** Chọn hai điểm $A, B$ có khoảng cách nhỏ nhất. Trong $n - 2$ điểm còn lại, chọn điểm $C$ sao cho góc $\widehat{ACB}$ lớn nhất (chú ý $\widehat{ACB} \le 60^\circ$). Đường tròn $(ABC)$ thỏa mãn: nếu có $D$ nằm trong $(ABC)$ và cùng phía $C$ thì $\widehat{ADB} > \widehat{ACB}$ (vô lí); nếu $D$ khác phía $C$ thì $\widehat{ADB}$ tù nên $AB > AD$ và $AB > BD$ (trái tính nhỏ nhất của $AB$).

### Thí dụ 9.
*Cho $7$ số nguyên dương khác nhau $a_1, \dots, a_7$ có tổng bằng $100$. Chứng minh có $3$ số có tổng không nhỏ hơn $50$.*

**Lời giải.** Giả sử $a_1 < a_2 < \dots < a_7$.
- Nếu $a_5 \ge 16$ thì $a_5 + a_6 + a_7 \ge 16 + 17 + 18 = 51 \ge 50$.
- Nếu $a_5 \le 15$ thì $a_1 + a_2 + a_3 + a_4 \le 11 + 12 + 13 + 14 = 50$, nên $a_5 + a_6 + a_7 \ge 50$.

### Thí dụ 10.
*Trên đường tròn cho $n$ số tự nhiên, mỗi số bằng trung bình cộng của hai số kề nó. Chứng minh tất cả các số đều bằng nhau.*

**Lời giải.** Gọi $m$ là số nhỏ nhất và $a, b$ là hai số kề $m$. Ta có $a + b = 2m$ với $a \ge m,\; b \ge m$, suy ra $a = b = m$. Lập luận tương tự dọc theo đường tròn, mọi số đều bằng $m$.

### Thí dụ 11.
*Trên bảng ô vuông $n \times n$ đặt các quân tháp sao cho với mỗi ô trống, tổng số tháp trên hàng và cột đi qua ô đó không nhỏ hơn $n$. Chứng minh trên bảng có không ít hơn $\dfrac{n^2}{2}$ tháp.*

**Lời giải.** Xét hàng (hoặc cột) có ít tháp nhất, giả sử là một hàng chứa $k$ tháp.
- Nếu $k \ge \dfrac{n}{2}$ thì tổng số tháp ít nhất là $n \cdot \dfrac{n}{2} = \dfrac{n^2}{2}$.
- Nếu $k < \dfrac{n}{2}$ thì hàng đó có $n - k$ ô trống; mỗi cột qua ô trống có ít nhất $n - k$ tháp, còn $k$ cột kia mỗi cột có ít nhất $k$ tháp. Tổng số tháp ít nhất là $(n - k)^2 + k^2 = \dfrac{n^2}{2} + 2\left(\dfrac{n}{2} - k\right)^2 \ge \dfrac{n^2}{2}$.

### Thí dụ 12.
*Chứng minh phương trình $x^2 + y^2 = 3(z^2 + u^2)$ không có nghiệm nguyên dương.*

**Lời giải.** Giả sử có nghiệm nguyên dương; chọn nghiệm $(a, b, c, d)$ sao cho $a^2 + b^2$ nhỏ nhất. Từ $a^2 + b^2 = 3(c^2 + d^2)$ suy ra $a, b \;\vdots\; 3$. Đặt $a = 3m,\; b = 3n$, thu được $c^2 + d^2 = 3(m^2 + n^2)$ với $c^2 + d^2 < a^2 + b^2$, mâu thuẫn.

---

### BÀI TẬP LUYỆN TẬP

1. Cho $M$ là tập hợp các số thực khác nhau sao cho mỗi số của $M$ là trung bình cộng của hai số khác thuộc $M$. Chứng minh $M$ là tập hợp vô hạn.
2. Trên mặt phẳng ô vuông vô hạn viết các số tự nhiên sao cho mỗi số bằng trung bình cộng bốn số kề cạnh. Chứng minh mọi số đều bằng nhau.
3. Có $2n + 1$ quả cân khối lượng nguyên sao cho bất kì $2n$ quả nào cũng chia được thành hai nhóm $n$ quả bằng nhau về khối lượng. Chứng minh tất cả các quả cân bằng nhau.
4. Chứng minh phương trình $x^2 + y^2 + z^2 = 2xyz$ không có nghiệm nguyên dương.
5. Chứng minh trong lục giác lồi luôn tồn tại một đỉnh mà ba đường chéo xuất phát từ đỉnh đó là ba cạnh của một tam giác.
6. Cho $n$ điểm ($n \ge 3$) trên mặt phẳng sao cho mỗi đường thẳng đi qua hai điểm còn đi qua ít nhất một điểm nữa. Chứng minh cả $n$ điểm thẳng hàng.
7. Cho $2n$ điểm không có $3$ điểm nào thẳng hàng, gồm $n$ điểm xanh và $n$ điểm đỏ. Chứng minh có thể ghép cặp xanh–đỏ bằng $n$ đoạn thẳng đôi một không giao nhau.
8. Chứng minh nếu một đa giác có nhiều trục đối xứng thì các trục đối xứng đó đồng quy.
