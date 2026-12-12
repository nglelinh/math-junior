---
layout: thtt_article
title: "Một số bài toán có yếu tố lân cận"
slug: "09-mot-so-bai-toan-co-yeu-to-lan-can"
section: "Bạn đọc tìm tòi"
author: "Vũ Đình Hòa (Hà Nội)"
issue: 515
month: 5
year: 2020
magazine_pages: "34–36"
pages: "34–36"
lang: vi
permalink: /thtt/515/09-mot-so-bai-toan-co-yeu-to-lan-can/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong hình học tổ hợp, kỹ thuật lân cận — như mở rộng hay thu hẹp biên, khai thác biên hình đã cho, chọn các điểm đặc biệt và tính chất tôpô — thường mang lại lời giải đẹp và sắc bén. Dưới đây là ba bài toán tiêu biểu theo độ khó tăng dần.

## Đề bài

**Bài 1 (Bài 3 ngày 1 — Kỳ thi chọn HSG Quốc gia 2018).** *Một nhà đầu tư có hai mảnh đất hình chữ nhật cùng kích thước $120\text{ m} \times 100\text{ m}$.*

a) *Trên mảnh đất thứ nhất, nhà đầu tư muốn xây một ngôi nhà nền hình chữ nhật $25\text{ m} \times 35\text{ m}$ và xây bên ngoài $9$ bồn hoa hình tròn đường kính $5\text{ m}$. Chứng minh rằng dù xây trước $9$ bồn hoa ở đâu thì phần đất còn lại vẫn đủ xây ngôi nhà đó.*

b) *Trên mảnh đất thứ hai, nhà đầu tư muốn xây một hồ cá hình đa giác lồi sao cho từ mọi điểm trên phần đất còn lại đi không quá $5\text{ m}$ là tới bờ hồ. Chứng minh chu vi hồ không nhỏ hơn $440 - 20\sqrt{2}\text{ m}$.*

**Bài 2 (Bài 4 — IMO 1973).** *Một người lính cần dò mìn trong khu vực hình tam giác đều bằng máy dò có bán kính hoạt động bằng một nửa độ cao $h$ của tam giác. Xuất phát từ một đỉnh tam giác, anh nên đi theo con đường ngắn nhất nào để hoàn thành nhiệm vụ?*

**Bài 3 (Bài 15.123, Praxolov; đề nghị của thầy Văn Như Cương cho IMO 1980 và là Bài 3 IMO 1981).** *Bên trong hình vuông cạnh $100$ đặt một đường gấp khúc $L$ sao cho mọi điểm của hình vuông đều cách $L$ không quá $0{,}5$. Chứng minh trên $L$ tồn tại hai điểm có khoảng cách không quá $1$, nhưng khoảng cách dọc theo $L$ giữa chúng không nhỏ hơn $198$.*

## Lời giải

### Giải Bài 1a

Chia hình chữ nhật $120\text{ m} \times 100\text{ m}$ thành $10$ hình chữ nhật nhỏ kích thước $30\text{ m} \times 40\text{ m}$ như Hình 1 (cột trái rộng $40\text{ m}$ gồm $4$ hình $40\text{ m} \times 30\text{ m}$; hai cột phải mỗi cột rộng $30\text{ m}$ gồm $3$ hình $30\text{ m} \times 40\text{ m}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-09-h1.svg' | relative_url }}" alt="Hình 1: Chia hình chữ nhật 120m x 100m thành 10 hình chữ nhật 30m x 40m">
  <figcaption>Hình 1. Chia hình chữ nhật đã cho thành 10 hình chữ nhật nhỏ</figcaption>
</figure>

Vì chỉ có $9$ bồn hoa nên theo nguyên lý Dirichlet tồn tại ít nhất một hình chữ nhật $30\text{ m} \times 40\text{ m}$ không chứa tâm bồn hoa nào. Thu hẹp mỗi cạnh của hình chữ nhật đó vào trong $2{,}5\text{ m}$ (bằng bán kính bồn hoa), ta thu được hình chữ nhật kích thước $25\text{ m} \times 35\text{ m}$ hoàn toàn rời với mọi bồn hoa. Do đó luôn xây được ngôi nhà.

### Giải Bài 1b

Theo giả thiết tồn tại bốn điểm $A', B', C', D'$ trên biên hồ cá sao cho khoảng cách từ chúng tới bốn đỉnh $A, B, C, D$ của mảnh đất đều $\le 5\text{ m}$. Vì hồ cá là đa giác lồi nên chu vi hồ không nhỏ hơn chu vi tứ giác $A'B'C'D'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-09-h2.svg' | relative_url }}" alt="Hình 2: Hình chiếu các điểm A', B', C', D' lên các cạnh hình chữ nhật ABCD">
  <figcaption>Hình 2. Xác định các điểm đặc biệt</figcaption>
</figure>

Hạ các đường vuông góc từ $A', B', C', D'$ xuống các cạnh hình chữ nhật $ABCD$ như Hình 2. Vì $AA' \le 5$, theo bất đẳng thức Bunyakovsky:
$$AA'_1 + AA'_2 \le \sqrt{2\left({AA'_1}^2 + {AA'_2}^2\right)} = \sqrt{2}AA' \le 5\sqrt{2}.$$
Tương tự cho các đỉnh $B, C, D$ rồi cộng lại:
$$AA'_1 + AA'_2 + BB'_1 + BB'_2 + CC'_1 + CC'_2 + DD'_1 + DD'_2 \le 20\sqrt{2}.$$
Vì mỗi cạnh của tứ giác $A'B'C'D'$ không nhỏ hơn hình chiếu vuông góc tương ứng trên cạnh hình chữ nhật:
$$\begin{aligned}
A'B' + B'C' + C'D' + D'A' &\ge A'_1B'_2 + B'_1C'_2 + C'_1D'_2 + D'_1A'_2 \\
&= (AB + BC + CD + DA) - (AA'_1 + AA'_2 + BB'_1 + BB'_2 + CC'_1 + CC'_2 + DD'_1 + DD'_2) \\
&\ge 440 - 20\sqrt{2}.
\end{aligned}$$

### Giải Bài 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-09-h3.svg' | relative_url }}" alt="Hình 3: Quỹ đạo dò mìn ngắn nhất trong tam giác đều ABC">
  <figcaption>Hình 3. Xác định các điểm đặc biệt</figcaption>
</figure>

Giả sử người lính xuất phát từ đỉnh $A$, rồi dò qua đỉnh $B$ trước và đỉnh $C$ sau. Muốn phủ được đỉnh $B$ và đỉnh $C$, quỹ đạo phải đi qua một điểm $G$ trên đường tròn $\left(B, \frac{h}{2}\right)$ rồi đến một điểm $H$ trên đường tròn $\left(C, \frac{h}{2}\right)$. Vì mọi đoạn từ $G$ tới $\left(C, \frac{h}{2}\right)$ có độ dài ngắn nhất là $GC - \frac{h}{2}$, bài toán quy về tìm $G \in \left(B, \frac{h}{2}\right)$ sao cho $GA + GC$ nhỏ nhất.

Gọi $M$ là giao điểm phân giác $\widehat{ABC}$ với đường tròn $\left(B, \frac{h}{2}\right)$, $d$ là tiếp tuyến của đường tròn tại $M$, và $A'$ là điểm đối xứng của $A$ qua $d$ (Hình 3). Do tính đối xứng và hình tròn nằm về một phía của $d$, với mọi điểm $G$ trên đường tròn ta có:
$$GA + GC = GA' + GC \ge CA',$$
đẳng thức xảy ra khi và chỉ khi $G \equiv M$.

Vậy con đường ngắn nhất là đi thẳng từ $A$ đến $M$, rồi đi dọc $MC$ cho tới giao điểm $H$ với đường tròn $\left(C, \frac{h}{2}\right)$. (Bạn đọc dễ kiểm tra con đường này phủ kín toàn bộ tam giác đều $ABC$.)

### Giải Bài 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-09-h4.svg' | relative_url }}" alt="Hình 4: Đường gấp khúc L trong hình vuông cạnh 100">
  <figcaption>Hình 4. Sử dụng yếu tố có tính chất tôpô</figcaption>
</figure>

Đi dọc đường gấp khúc $L$ từ đầu mút $s$ đến đầu mút $t$. Vì mọi điểm của hình vuông cách $L$ không quá $0{,}5$, trên $L$ có các điểm $A', B', D'$ cách ba đỉnh $A, B, D$ một khoảng $\le 0{,}5$. Không mất tổng quát giả sử thứ tự đi qua trên $L$ là $A'$, rồi $B'$, rồi $D'$ (Hình 4). Khi đó khoảng cách dọc theo $L$ từ $A'$ đến $B'$ và từ $B'$ đến $D'$ đều không nhỏ hơn $100 - 1 = 99$.

Gọi $M_1$ là tập các điểm trên cạnh $AD$ có khoảng cách tới phần đường $L$ từ $s$ đến $B'$ không vượt quá $0{,}5$, và $M_2$ là tập các điểm trên $AD$ có khoảng cách tới phần đường $L$ từ $B'$ đến $t$ không vượt quá $0{,}5$.

Do mọi điểm trên $AD$ cách $L$ không quá $0{,}5$ nên $AD = M_1 \cup M_2$. Hơn nữa $M_1, M_2$ đều là hợp hữu hạn các đoạn đóng khác rỗng (vì $A \in M_1,\; D \in M_2$), mà đoạn $AD$ liên thông nên $M_1 \cap M_2 \ne \emptyset$. Chọn $P \in M_1 \cap M_2$; tồn tại $F$ thuộc đoạn $sB'$ và $G$ thuộc đoạn $B't$ (dọc theo $L$) sao cho $PF \le 0{,}5$ và $PG \le 0{,}5$. Khi đó:
- Khoảng cách thẳng: $FG \le FP + PG \le 1$;
- Khoảng cách dọc theo $L$ giữa $F$ và $G$ đi qua $B'$, nên không nhỏ hơn $A'B' + B'D' \ge 2 \cdot 100 - 2 \cdot 1 = 198$ (chính xác hơn, vì $F$ và $G$ ở hai phía của $B'$ và có thể xét với mọi đỉnh, chọn $P$ trên cạnh tương ứng bảo đảm $FG$ đi qua $B'$ và độ dài dọc $L$ từ $F$ đến $G$ không nhỏ hơn $FB' + B'G \ge 2(100 - 1) = 198$).
