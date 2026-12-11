---
layout: thtt_article
title: "Định lí 4 điểm và cách chứng minh hai đường thẳng vuông góc với nhau"
slug: "09-dinh-li-4-diem-va-cach-chung-minh-hai-duong-thang-vuong-goc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Võ Kim Huệ (Cần Thơ)"
issue: 237
month: "03"
year: 1997
magazine_pages: "Bìa 3, Bìa 4, 14"
pages: "Bìa 3, Bìa 4, 14"
lang: vi
permalink: /thtt/237/09-dinh-li-4-diem-va-cach-chung-minh-hai-duong-thang-vuong-goc/
---

*(hay mở rộng định lí Pitago)*

## A. Mở rộng định lí Pitago và ứng dụng

Chúng ta đã quá quen thuộc với định lí Pitago cho tam giác vuông: *Bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông.*

Nếu xem định lí Pitago là **Định lí cho 3 điểm**:
> Cho 3 điểm $A, B, C$: $AB$ vuông góc với $AC \Leftrightarrow AB^2 + AC^2 = BC^2$

và một ứng dụng của định lí 3 điểm là chứng minh góc $\widehat{BAC}$ là góc vuông khi $AB^2 + AC^2 = BC^2$, thì ta có thể mở rộng định lí 3 điểm thành **Định lí 4 điểm** như sau:

> **Định lí 4 điểm.** Cho 4 điểm $A, B, C, D$:
> $$AC \perp BD \Leftrightarrow AB^2 + CD^2 = AD^2 + BC^2.$$

Và một ứng dụng của định lí 4 điểm là: chứng minh hai đường thẳng $AC$ và $BD$ vuông góc với nhau khi $AB^2 + CD^2 = AD^2 + BC^2$.

## B. Chứng minh

Việc tìm tòi chứng minh định lí 4 điểm cũng rất hấp dẫn, vì sự đa dạng của các trường hợp cần phải xét đến; có thể đặc biệt hóa từng bước chứng minh như sau:

**a)** Cho tam giác $ABC$: $AH$ là đường cao $\Leftrightarrow AB^2 + HC^2 = AC^2 + HB^2$.

**b)** Đặc biệt hóa một lần nữa: Cho đoạn thẳng $BC$, $H$ và $K$ trên $BC$:
$$H \equiv K \Leftrightarrow HB^2 + KC^2 = KB^2 + HC^2$$
trước khi xét trường hợp tổng quát.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-09-dinh-li-4-diem-1.svg' | relative_url }}" alt="Trường hợp đặc biệt của định lí 4 điểm: đường cao AH trong tam giác ABC và điểm H, K trên BC">
  <figcaption>Các trường hợp đặc biệt của định lí 4 điểm</figcaption>
</figure>

Sau đây là cách chứng minh định lí 4 điểm bằng **phương pháp tọa độ**:

Chọn $AC$ là trục hoành, ta có $A(a, 0)$, $C(c, 0)$. Chọn đường thẳng vuông góc với $AC$ đi qua $B$ làm trục tung, ta có $B(0, b)$. Gọi $D(m, n)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-09-dinh-li-4-diem-2.svg' | relative_url }}" alt="Chứng minh định lí 4 điểm bằng phương pháp tọa độ">
  <figcaption>Chứng minh định lí 4 điểm bằng phương pháp tọa độ</figcaption>
</figure>

**Chứng minh:** Ta có:
$$\begin{aligned}
AB^2 &= a^2 + b^2, \\
CD^2 &= (c - m)^2 + n^2 = c^2 - 2cm + m^2 + n^2, \\
AD^2 &= (a - m)^2 + n^2 = a^2 - 2am + m^2 + n^2, \\
BC^2 &= b^2 + c^2.
\end{aligned}$$
Suy ra:
$$AB^2 + CD^2 = AD^2 + BC^2 \Leftrightarrow 2cm = 2am.$$
Vì $A$ khác $C$ nên $a \neq c$, do đó $m = 0$ hay $D$ nằm trên trục tung. Vậy $AC$ vuông góc với $BD$.

### Một số hệ quả

Cho tứ giác $ABCD$. Ta có:
1. Nếu tổng bình phương hai cạnh đối diện của tứ giác bằng nhau thì hai đường chéo vuông góc với nhau và ngược lại:
   $$AC \perp BD \Leftrightarrow AB^2 + CD^2 = AD^2 + BC^2.$$
2. Nếu tổng bình phương hai cạnh đối diện của tứ giác bằng tổng bình phương hai đường chéo thì hai cạnh đối diện còn lại của tứ giác vuông góc với nhau và ngược lại:
   $$AD \perp BC \Leftrightarrow AC^2 + BD^2 = BC^2 + AD^2 \quad \text{(tức } AB^2 + CD^2 = AC^2 + BD^2 \text{ theo thứ tự } A, B, D, C\text{)}.$$

### Nhận xét
- **a)** Khi $A \equiv D$ ta có định lí Pitago cho tam giác $ABC$ vuông tại $A$.
- **b)** Khi $D \equiv H$ là trực tâm tam giác $ABC$:
  $$H \text{ là trực tâm tam giác } ABC \Leftrightarrow HA^2 + BC^2 = HB^2 + AC^2 = HC^2 + AB^2.$$
- **c)** Muốn chứng minh hai đường thẳng $AC$ và $BD$ vuông góc với nhau ta chứng minh: $AB^2 + CD^2 = AD^2 + BC^2$.

## C. Một số bài toán giải bằng định lí 4 điểm

### Bài toán 1
Cho tam giác $ABC$. Dựng các tam giác $A'BC, B'CA, C'AB$ sao cho $AB' = AC'$, $BA' = BC'$ và $CA' = CB'$. Chứng minh các đường thẳng qua các điểm $A', B', C'$ vuông góc với các cạnh $BC, CA$ và $AB$ đồng quy.

**Nhận xét:** Bài toán trên đây nếu xét đầy đủ các trường hợp xảy ra để chứng minh theo cách thông thường thì rất vất vả và dễ thiếu sót, thử nêu một số trường hợp:
- a) $A'$ cùng phía hoặc khác phía với $A$ qua đường thẳng $BC$.
- b) Chân đường cao $H$ của đường cao $A'H$ của tam giác $A'BC$ có vị trí bên trái, trùng với $B$, bên trong hay bên phải đoạn $BC$...

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-09-dinh-li-4-diem-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Ba đường vuông góc từ A', B', C' xuống các cạnh BC, CA, AB đồng quy tại H">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

**Chứng minh:** Gọi $H$ là giao điểm của hai đường vuông góc $A'x$ và $B'y$. Theo định lí 4 điểm ta có:
$$HB^2 + CA'^2 = HC^2 + BA'^2 \tag{1}$$
$$HC^2 + AB'^2 = HA^2 + CB'^2 \tag{2}$$
Cộng (1) và (2) vế theo vế (vì $CA' = CB'$):
$$HB^2 + AB'^2 = HA^2 + BA'^2. \tag{3}$$
Mà $AB' = AC'$ và $BA' = BC'$ nên (3) trở thành:
$$HB^2 + AC'^2 = HA^2 + BC'^2.$$
Do đó theo định lí 4 điểm ta có $C'H$ vuông góc với $AB$, hay $3$ đường thẳng qua các điểm $A', B', C'$ vuông góc với các cạnh $BC, CA$ và $AB$ đồng quy.

### Bài toán 2
Cho hình chữ nhật $ABCD$. Đường vuông góc với đường chéo $AC$ đi qua $D$ cắt $BC$ tại $I$. Gọi $E$ và $F$ lần lượt là trung điểm của $DC$ và $CI$. Chứng minh $AE$ vuông góc với $DF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-09-dinh-li-4-diem-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 — Hình chữ nhật ABCD với DI vuông góc AC, trung điểm E, F và AE vuông góc DF">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

**Chứng minh:** Đặt $DE = EC = x$, $CF = FI = y$, $AD = BC = a$. Ta có $AB = 2x$, $BI = a - 2y$, $BF = a - y$.

Áp dụng định lí 4 điểm:
$$\begin{aligned}
DI \perp AC &\Leftrightarrow AD^2 + CI^2 = DC^2 + AI^2 \\
&\Leftrightarrow a^2 + 4y^2 = 4x^2 + 4x^2 + (a - 2y)^2 \\
&\Leftrightarrow 8x^2 = 4ay \Leftrightarrow 2x^2 = ay. \tag{1}
\end{aligned}$$
Ta có:
$$\begin{aligned}
AD^2 + EF^2 = DE^2 + AF^2 &\Leftrightarrow a^2 + x^2 + y^2 = x^2 + 4x^2 + (a - y)^2 \\
&\Leftrightarrow 4x^2 = 2ay. \tag{2}
\end{aligned}$$
Từ (1) và (2) và áp dụng định lí 4 điểm ta có $AE$ vuông góc với $DF$.

### Bài toán 3
Cho ngũ giác $ABCDE$ có $AB = AE$, $DE = DC$, $\widehat{ABC} = \widehat{AED} = 90^\circ$. Gọi $I$ là trung điểm của $BC$. Chứng minh $AC$ vuông góc với $DI$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-09-dinh-li-4-diem-5.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 — Ngũ giác ABCDE với AC vuông góc DI">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

**Chứng minh:** Ta có:
$$\begin{aligned}
IC^2 + AD^2 &= IB^2 + AE^2 + ED^2 \\
&= IB^2 + AB^2 + DC^2 \\
&= AI^2 + DC^2.
\end{aligned}$$
Theo định lí 4 điểm ta có $AC$ vuông góc với $DI$. Chú ý rằng ta không quan tâm đến ngũ giác $ABCDE$ lồi, lõm, đơn hoặc không đơn.

Qua ba bài toán trên đây, ta thấy việc sử dụng định lí 4 điểm có ưu thế rõ rệt đối với các bài toán mà việc xét tất cả các khả năng xảy ra là phức tạp và dễ thiếu sót (Bài toán 1 và Bài toán 3), ngoài ra phương pháp này giúp ta định hướng rõ ràng cách giải bài toán (Bài toán 2 và các bài luyện tập). Dĩ nhiên ta có thể sử dụng định lí 4 điểm vào việc chứng minh khá lớn các bài toán chứng minh hai đường thẳng vuông góc, kể cả các bài toán không vuông góc.

## Một số bài toán luyện tập

1. Cho tam giác cân $ABC$ đỉnh $A$. Gọi $H$ là trung điểm của $BC$, $D$ là hình chiếu của $H$ lên $AC$, $M$ là trung điểm của $HD$. Chứng minh $AM$ vuông góc với $BD$. *(Thi chọn học sinh giỏi Cần Thơ)*
2. Tam giác $ABC$ có điểm $O$ là tâm đường tròn ngoại tiếp tam giác, $AB = AC$, $D$ là trung điểm của $AB$ và $E$ là trọng tâm tam giác $ACD$. Chứng minh rằng $OE$ vuông góc với $CD$. *(Thi vô địch Anh 1983)*
3. Cho hình vuông $ABCD$, $I$ là điểm bất kì trên cạnh $AB$ ($I$ khác $A$ và $B$). Tia $DI$ cắt tia $CB$ tại $E$. Đường thẳng $CI$ cắt đường thẳng $AE$ tại $M$. Chứng minh rằng đường thẳng $DE$ vuông góc với đường thẳng $BM$. *(Thi chọn học sinh giỏi TP Hồ Chí Minh 93–94)*
4. Trên cạnh $BC$ của hình vuông $ABCD$ ta lấy đoạn $BE = BC/3$, trên đoạn $DC$ kéo dài ta lấy đoạn $CF = BC/2$. Chứng minh giao điểm của $AE$ và $BF$ nằm trên đường tròn ngoại tiếp hình vuông $ABCD$. *(Thi vô địch Hungari 1951)*
5. Cho ngũ giác $ABCDE$ có $\widehat{A} = \widehat{B} = 90^\circ$; $AE = BC$. Chứng minh $3$ đường thẳng đi qua $3$ đỉnh $A, B, D$ lần lượt vuông góc với các cạnh $CD, DE$ và $AB$ đồng quy.

## Kết luận

Mong muốn của tác giả sau bài viết này là được các bạn yêu toán ứng dụng định lí 4 điểm như là một phương pháp để giải quyết một lớp các bài toán chứng minh "hai đường thẳng vuông góc".

Chúc các bạn phát hiện nhiều bài toán hay khi sử dụng phương pháp này.

*VÕ KIM HUỆ (Cần Thơ)*
