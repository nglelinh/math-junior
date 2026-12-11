---
layout: thtt_article
title: "Khai thác kết quả của một bài toán"
slug: "01-khai-thac-ket-qua-cua-mot-bai-toan"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Ngọc Nam (Hà Tây)"
issue: 241
month: "07"
year: 1997
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/241/01-khai-thac-ket-qua-cua-mot-bai-toan/
---

Từ kết quả hay hướng giải của một bài toán ta có thể khai thác sâu các kết quả và sẽ tìm thêm được các bài toán mới. Các bài toán này giúp chúng ta củng cố được nhiều kiến thức, sáng tạo hơn trong mỗi bài và tìm được mối liên hệ, phương pháp giải đối với mỗi dạng toán. Ví dụ ta xuất phát từ:

### Bài toán gốc

Cho tứ giác $ABCD$ nội tiếp đường tròn $(O, R)$ có $AC \perp BD$ tại $I$ ($I \ne O$). Chứng minh rằng: 8 điểm gồm trung điểm của các cạnh và chân các đường vuông góc hạ từ $I$ xuống các cạnh cùng nằm trên một đường tròn. Tính bán kính đường tròn đó theo $R$ và $d$ ($OI = d$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-01-tu-giac-noi-tiep-8-diem.svg' | relative_url }}" alt="Tứ giác ABCD nội tiếp (O, R) có AC vuông góc BD tại I và đường tròn qua 8 điểm">
  <figcaption>Hình 1 — Tứ giác $ABCD$ nội tiếp $(O, R)$ có $AC \perp BD$ tại $I$</figcaption>
</figure>

**Giải.**

- Gọi trung điểm của các cạnh $AB, BC, CD, DA$ lần lượt là $M, N, P, Q$ thì $MNPQ$ là hình chữ nhật nội tiếp đường tròn đường kính $MP$ hoặc $NQ$.
- Kéo dài $IN$ cắt $AD$ tại $K \Rightarrow IN \perp AD$ tại $K \Rightarrow K$ nằm trên đường tròn đường kính $NQ$. Tương tự đối với các chân đường vuông góc khác $\Rightarrow$ đpcm.
- Ta có $NQ^2 = MN^2 + MQ^2$. Hạ $OE \perp AC$, $OF \perp BD \Rightarrow AE = EC = MN$; $BF = FD = MQ \Rightarrow$
$$NQ^2 = AE^2 + BF^2 = (R^2 - OE^2) + (R^2 - OF^2) = 2R^2 - (OE^2 + OF^2) = 2R^2 - d^2$$
$$\Rightarrow NQ = \sqrt{2R^2 - d^2}.$$
Bán kính của đường tròn đi qua 8 điểm trên bằng: $\dfrac{1}{2}\sqrt{2R^2 - d^2}$.

Từ bài toán trên ta nhận thấy: $QONI$ là hình bình hành $\Rightarrow$ trung điểm của $IO$ đồng thời là trung điểm $O_1$ của $QN$, hay tâm của đường tròn đi qua $M, N, P, Q$ chính là trung điểm của $IO$.

Như vậy, nếu $I$ cố định $\Rightarrow O_1$ cố định và $d = \text{const} \Rightarrow \dfrac{1}{2}\sqrt{2R^2 - d^2}$ không đổi. Tôi đề xuất bài toán quỹ tích sau:

### Bài toán 1

Cho đường tròn $(O)$, $A$ là một điểm cố định nằm trong đường tròn ($A \ne O$). Góc vuông $xAy$ có hai cạnh thay đổi cắt đường tròn $(O)$ ở $B$ và $C$. Tìm quỹ tích trung điểm $M$ của dây $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-02-quy-tich-trung-diem-m.svg' | relative_url }}" alt="Đường tròn (O), điểm A cố định, góc vuông xAy cắt (O) tại B và C, trung điểm M của BC">
  <figcaption>Hình 2 — Quỹ tích trung điểm $M$ của dây $BC$</figcaption>
</figure>

Từ kết quả trên: $NQ^2 = 2R^2 - d^2$.

Mà $NQ^2 = MN^2 + MQ^2 = \dfrac{1}{4}(AC^2 + BD^2) \Rightarrow$
$$AC^2 + BD^2 = 8R^2 - 4d^2. \qquad (*)$$

Mặt khác:
$$AC^2 + BD^2 = IA^2 + IB^2 + IC^2 + ID^2 + 2(IA \cdot IC + IB \cdot ID)$$
$$= IA^2 + IB^2 + IC^2 + ID^2 + 4(R^2 - d^2) \quad (\text{vì } IA \cdot IC = IB \cdot ID = R^2 - d^2)$$
$$\Rightarrow IA^2 + IB^2 + IC^2 + ID^2 = 8R^2 - 4d^2 - 4R^2 + 4d^2 \Rightarrow IA^2 + IB^2 + IC^2 + ID^2 = 4R^2. \qquad (**)$$

Từ kết quả $(*)$ và $(**)$ ta có thêm hai bài toán sau:

### Bài toán 2

Cho đường tròn $(O)$, hai dây $AC$ và $BD$ thay đổi, cắt nhau tại $I$ ($I \ne O$) và luôn vuông góc với nhau. Chứng minh rằng: $IA^2 + IB^2 + IC^2 + ID^2$ không đổi.

### Bài toán 3

Cho đường tròn $(O)$, hai dây $AC$ và $BD$ thay đổi nhưng luôn vuông góc với nhau tại một điểm $I$ cố định ở trong đường tròn ($I \ne O$). Chứng minh rằng: $AC^2 + BD^2$ không đổi.

Khai thác thêm ta có:
$$OM^2 + ON^2 + OP^2 + OQ^2 = \left(R^2 - \frac{1}{4}AB^2\right) + \left(R^2 - \frac{1}{4}BC^2\right) + \left(R^2 - \frac{1}{4}CD^2\right) + \left(R^2 - \frac{1}{4}DA^2\right)$$
$$= 4R^2 - \frac{1}{2}(IA^2 + IB^2 + IC^2 + ID^2) = 4R^2 - 2R^2 = 2R^2 = \text{const}.$$
*(Chú thích: trong bản in gốc có lỗi in nhỏ dấu $+$ trước $\frac{1}{4}DA^2$ và chữ $CD^2$ thay cho $ID^2$ ở dòng giữa.)*

Ta có bài toán 4:

### Bài toán 4

Cho tứ giác $ABCD$ nội tiếp trong $(O, R)$ có 2 đường chéo vuông góc với nhau. Chứng minh rằng: Tổng bình phương các khoảng cách từ $O$ đến các cạnh của tứ giác không phụ thuộc vào vị trí của tứ giác trên đường tròn.

Lưu ý thêm về các bài toán 2, 3, 4: ta thấy hai dây $AC$ và $BD$ cắt nhau. Nếu 2 dây này cũng vuông góc với nhau nhưng không cắt nhau (giao điểm của 2 đường thẳng chứa 2 dây nằm ngoài đường tròn) thì kết quả có đúng không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-03-giao-diem-ngoai-duong-tron.svg' | relative_url }}" alt="Hai dây AC và BD vuông góc nhau có giao điểm I nằm ngoài đường tròn (O)">
  <figcaption>Hình 3 — Trường hợp giao điểm $I$ nằm ngoài đường tròn $(O)$</figcaption>
</figure>

**Xét bài toán 2:**

Hạ $OE \perp AC$, $OF \perp BD \Rightarrow IEOF$ là hình chữ nhật
$$\Rightarrow OE = IF = \frac{IB + ID}{2}; \qquad OF = IE = \frac{IA + IC}{2}$$
$$\Rightarrow OI^2 = IE^2 + OE^2 = \frac{1}{4}(IA^2 + IB^2 + IC^2 + ID^2 + 2IA \cdot IC + 2IB \cdot ID)$$
$$\Rightarrow 4OI^2 = IA^2 + IB^2 + IC^2 + ID^2 + 4(OI^2 - R^2) \quad (\text{vì } IA \cdot IC = IB \cdot ID = OI^2 - R^2)$$
$$\Rightarrow IA^2 + IB^2 + IC^2 + ID^2 = 4R^2 = \text{const}.$$

**Xét bài toán 3:**
$$AC^2 + BD^2 = (IC - IA)^2 + (ID - IB)^2 = 8R^2 - 4d^2 = \text{const} \quad (\text{nếu } I \text{ cố định}).$$

Khi đó:
$$OM^2 + ON^2 + OP^2 + OQ^2 = 4R^2 - \frac{1}{4}(4R^2 + 8R^2 - 4d^2) = R^2 + d^2.$$

Ta có thêm các bài toán sau "mạnh hơn":

### Bài toán 5

Trong $(O, R)$ cho 2 dây $AC$ và $BD$ vuông góc với nhau tại $I$. Chứng minh rằng: $IA^2 + IB^2 + IC^2 + ID^2$ không đổi.

### Bài toán 6

Trong $(O, R)$ cho 2 dây $AC$ và $BD$ thay đổi luôn vuông góc với nhau tại $I$ cố định. Chứng minh rằng $AC^2 + BD^2$ không đổi.

Đi sâu thêm ta có (với hình vẽ ban đầu):
$$(AC + BD)^2 = AC^2 + BD^2 + 2AC \cdot BD = 8R^2 - 4d^2 + 8AE \cdot DF$$
$$= 8R^2 - 4d^2 + 8\sqrt{(R^2 - OE^2)(R^2 - OF^2)}$$
$$= 8R^2 - 4d^2 + 8\sqrt{R^4 - R^2d^2 + OE^2 \cdot OF^2}.$$

Nếu $I$ cố định $\Rightarrow d$ không đổi $\Rightarrow$ Độ lớn của $(AC + BD)$ phụ thuộc vào tích $(OE^2 \cdot OF^2) \Rightarrow (AC + BD)$ lớn nhất $\Leftrightarrow (OE^2 \cdot OF^2)_{\max}$.

Mà $OE^2 + OF^2 = d^2 = \text{const} \Rightarrow (OE^2 \cdot OF^2)_{\max} \Leftrightarrow OE = OF$ ($\Leftrightarrow OEIF$ là hình vuông) $\Rightarrow (AC + BD)$ lớn nhất $\Leftrightarrow AC$ và $BD$ tạo với $OI$ các góc bằng nhau và bằng $45^\circ$.

Ta có bài toán 7:

### Bài toán 7

Cho điểm $I$ cố định trong đường tròn $(O)$ ($I \ne O$). Tìm vị trí của 2 dây $AB$ và $CD$ đi qua $I$ và vuông góc với nhau để tổng độ dài $(AB + CD)$ lớn nhất.

Cuối cùng, tôi xin đề nghị các bạn hãy tìm các lời giải hay hơn cho các bài toán ở trên.
