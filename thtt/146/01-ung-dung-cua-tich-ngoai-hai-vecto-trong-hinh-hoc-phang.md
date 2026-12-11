---
layout: thtt_article
title: "Ứng dụng của tích ngoài hai vectơ trong hình học phẳng"
slug: "01-ung-dung-cua-tich-ngoai-hai-vecto-trong-hinh-hoc-phang"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Thúc Hào"
issue: 146
month: "11–12"
year: 1985
magazine_pages: "1–4"
lang: vi
permalink: /thtt/146/01-ung-dung-cua-tich-ngoai-hai-vecto-trong-hinh-hoc-phang/
---

Trong số 2–1985, tôi đã giới thiệu với bạn đọc tích ngoài của hai vectơ $\vec{x}, \vec{y}$ như là một hàm tuyến tính, phản xứng của chúng. Đặc biệt một tính chất quan trọng là: với $\vec{x}$ và $\vec{y}$ là hai vectơ khác không, thì chúng là *đồng phương* nếu và chỉ nếu

$$[\vec{x}, \vec{y}] = 0.$$

Trong bài này, xin giới thiệu một số vấn đề hoặc bài toán là những ứng dụng của tích ngoài.

## 1. Điều kiện thẳng hàng cho 3 điểm

Trong mặt phẳng, ta hãy chọn một điểm $O$ tùy ý. Mỗi điểm $M$ của mặt phẳng sẽ xác định một vectơ $\vec{r} = \overrightarrow{OM}$. Ngược lại, nếu cho sẵn điểm $O$ và vectơ $\vec{r}$, thì điểm $M$ là hoàn toàn xác định. Vectơ $\overrightarrow{OM}$, có gốc $O$ định sẵn, gọi là *vectơ bán kính* của điểm $M$. Nó là một *vectơ buộc*. Để đơn giản cách viết, ta đặt:

$$\overrightarrow{OM} = \vec{M}.$$

Để cho gọn hơn nữa, ta quy ước bỏ cả dấu mũi tên và đặt

$$\overrightarrow{OM} = M. \tag{1}$$

Bây giờ cho 3 điểm bất kỳ $A, B, C$. Chúng sẽ thẳng hàng nếu và chỉ nếu $\overrightarrow{AB}$ và $\overrightarrow{AC}$ là đồng phương, tức là tích ngoài của chúng bằng $0$:

$$[\overrightarrow{AB}, \overrightarrow{AC}] = 0 \tag{2}$$

nhưng:

$$\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA} = B - A,$$
$$\overrightarrow{AC} = \overrightarrow{OC} - \overrightarrow{OA} = C - A.$$

Vậy:

$$[\overrightarrow{AB}, \overrightarrow{AC}] = [B - A, C - A] = [B, C] + [C, A] + [A, B].$$

Kết quả là: *Ba điểm $A, B, C$ là thẳng hàng nếu và chỉ nếu:*

$$[A, B] + [B, C] + [C, A] = 0. \tag{3}$$

Tất nhiên, khi áp dụng (3), ta được chọn tùy ý gốc $O$ của các vectơ bán kính của $A, B, C$.

## 2. Hình tứ giác hoàn toàn

Cho 4 đường thẳng bất kỳ. Chúng giao nhau từng cặp tại 6 điểm $A, B, C, D, E, F$ (xem hình 1). Một hình như thế được gọi là một *tứ giác hoàn toàn*. Nó có 4 *cạnh* là 4 đường thẳng đã cho và 6 *đỉnh* là các giao điểm của 4 cạnh kết hợp từng đôi một. Hai đỉnh gọi là *đối diện* nếu chúng thuộc hai cặp cạnh khác nhau. Trong hình, các cặp $(A, D)$, $(B, E)$, $(C, F)$ là những cặp đỉnh đối diện. Các đoạn thẳng nối các cặp đỉnh đối diện gọi là *đường chéo*. Ta có định lý: *Trong một tứ giác hoàn toàn, trung điểm của các đường chéo là 3 điểm thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-01-tu-giac-hoan-toan.svg' | relative_url }}" alt="Hình 1: Hình tứ giác hoàn toàn và đường thẳng đi qua trung điểm ba đường chéo">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Ta gọi $P, Q, R$ lần lượt là trung điểm của $AD, BE, CF$ thì:

$$P = \frac{1}{2}(A + D), \qquad Q = \frac{1}{2}(B + E), \qquad R = \frac{1}{2}(C + F).$$

Theo (3), điều kiện thẳng hàng cho $P, Q, R$ là:

$$[A + D, B + E] + [B + E, C + F] + [C + F, A + D] = 0.$$

Khai triển các tích ngoài, ta có:

$$[A, B] + [A, E] + [D, B] + [D, E] + [B, C] + [B, F] + [E, C] + [E, F] + [C, A] + [C, D] + [F, A] + [F, D] = 0. \tag{4}$$

Nhưng các bộ ba điểm sau đây là thẳng hàng:

$$(A, B, F), \quad (A, E, C), \quad (D, E, F), \quad (D, B, C).$$

Cho nên ta có:

$$\begin{cases}
[A, B] + [B, F] + [F, A] = 0 \\
[A, E] + [E, C] + [C, A] = 0 \\
[D, E] + [E, F] + [F, D] = 0 \\
[D, B] + [B, C] + [C, D] = 0.
\end{cases} \tag{5}$$

Các đẳng thức (5) kéo theo điều kiện (4) và như thế là chứng minh cho định lý.

## 3. Định lý Menelaus

Cho tam giác $ABC$. Trên mỗi cạnh (kéo dài) $BC, CA, AB$ lần lượt cho các điểm $A', B', C'$. Ta hãy viết điều kiện thẳng hàng cho 3 điểm $A', B', C'$. Ta gọi $\alpha, \beta, \gamma$ các tỷ số mà $A', B', C'$ lần lượt chia các đoạn $BC, CA, AB$:

$$\alpha = \left(\frac{\overrightarrow{A'B}}{\overrightarrow{A'C}}\right), \qquad \beta = \left(\frac{\overrightarrow{B'C}}{\overrightarrow{B'A}}\right), \qquad \gamma = \left(\frac{\overrightarrow{C'A}}{\overrightarrow{C'B}}\right).$$

Ta suy ra chẳng hạn

$$\alpha(C - A') = B - A' \Rightarrow (1 - \alpha)A' = B - \alpha C \Rightarrow A' = \frac{1}{1 - \alpha}(B - \alpha C).$$

Cũng làm như vậy đối với $B'$ và $C'$, cuối cùng ta được

$$A' = \frac{B - \alpha C}{1 - \alpha}, \qquad B' = \frac{C - \beta A}{1 - \beta}, \qquad C' = \frac{A - \gamma B}{1 - \gamma}. \tag{6}$$

Điều kiện cần và đủ cho $A', B', C'$ thẳng hàng là:

$$[A', B'] + [B', C'] + [C', A'] = 0.$$

Thay các giá trị (6) vào, ta sẽ được:

$$([A, B] + [B, C] + [C, A])(1 - \alpha\beta\gamma) = 0.$$

Nhưng $A, B, C$ không thẳng hàng, cho nên:

$$[A, B] + [B, C] + [C, A] \ne 0.$$

Vậy điều kiện cần và đủ cho $A', B', C'$ thẳng hàng là

$$\alpha\beta\gamma = 1. \tag{7}$$

## 4. Tỷ số đơn, tỷ số kép, hàng và chùm điều hòa

**a)** *Tỷ số đơn* của ba điểm $A, B, C$ thẳng hàng, theo thứ tự, là một số thực $\rho$ sao cho:

$$\rho\,\overrightarrow{CB} = \overrightarrow{CA}. \tag{8}$$

Ta ký hiệu $\rho$ bằng cách viết:

$$\rho = (A, B, C). \tag{9}$$

Từ (8) suy ra:

$$\rho(B - C) = (A - C).$$

Với gốc $O$ không nằm trên đường thẳng $A, B, C$ ta hãy lấy tích ngoài của $C$ với hai vế, sẽ được

$$\rho[C, B] = [C, A] \Rightarrow \rho = (A, B, C) = \frac{[C, A]}{[C, B]}. \tag{10}$$

**b)** *Tỷ số kép* của 4 điểm thẳng hàng $A, B, C, D$, theo thứ tự, ký hiệu là $(A, B, C, D)$, định nghĩa là một số thực xác định bởi hệ thức:

$$(A, B, C, D) = (A, B, C) : (A, B, D)$$

tức là:

$$(A, B, C, D) = \frac{[C, A]}{[C, B]} : \frac{[D, A]}{[D, B]}. \tag{11}$$

Gốc $O$ phải ở ngoài đường thẳng.

Bốn điểm $A, B, C, D$ thẳng hàng, được gọi là một *hàng điểm điều hòa* nếu

$$(A, B, C, D) = -1 \tag{12}$$

tức là

$$\frac{[C, A]}{[C, B]} : \frac{[D, A]}{[D, B]} = -1. \tag{13}$$

**c)** *Tỷ số kép của một chùm đường thẳng* gồm 4 tia $OA, OB, OC, OD$, ký hiệu là $(OA, OB, OC, OD)$, là số thực

$$(OA, OB, OC, OD) = \frac{[C, A]}{[C, B]} : \frac{[D, A]}{[D, B]}. \tag{14}$$

Điều cần chứng minh ngay để cho định nghĩa trên đứng vững là nó *không phụ thuộc cách chọn các điểm $A, B, C, D$ trên mỗi tia* (tia ở đây là đường thẳng). Thực vậy, nếu ta lần lượt thay các vectơ $A, B, C, D$ bằng $\alpha A, \beta B, \gamma C, \delta D$ (với $\alpha, \beta, \gamma, \delta$ là những số thực tùy ý) thì biểu thức (14) vẫn giữ nguyên giá trị của nó. Bạn đọc có thể tự chứng minh điều đó.

Một nhận xét quan trọng là nếu ta chọn $A, B, C, D$ trên một đường thẳng cát tuyến của chùm, thì ta thấy rằng: *tỷ số kép của 4 đường thẳng đồng quy cũng là tỷ số kép của 4 điểm giao mà chúng xác định trên một cát tuyến bất kỳ.*

Chùm $(OA, OB, OC, OD)$ được gọi là một *chùm điều hòa* nếu tỷ số kép của nó bằng $-1$:

$$(OA, OB, OC, OD) = -1.$$

Theo nhận xét trên, nếu một chùm 4 đường thẳng là điều hòa, thì nó giao với mọi cát tuyến thành 4 điểm của một hàng điều hòa. Ngược lại, nếu ta nối điểm $O$ với 4 điểm của một hàng điều hòa trên một đường thẳng không qua $O$, thì ta được một chùm điều hòa.

## 5. Đường thẳng song song

Hai đường thẳng *phân biệt* $AB$ và $CD$ là song song khi và chỉ khi tích ngoài:

$$[\overrightarrow{AB}, \overrightarrow{CD}] = 0.$$

Chẳng hạn cho tam giác $OAB$, và hai điểm $A'$ trên $OA$, $B'$ trên $OB$. Với $O$ là gốc thì có thể đặt:

$$A' = \alpha A, \qquad B' = \beta B.$$

Tích ngoài $[\overrightarrow{AB}, \overrightarrow{A'B'}]$ viết được là:

$$[\overrightarrow{AB}, \overrightarrow{A'B'}] = [B - A, \beta B - \alpha A] = (\alpha - \beta)[A, B].$$

Do $[A, B] \ne 0$ cho nên tích ngoài $[\overrightarrow{AB}, \overrightarrow{A'B'}] = 0$ nếu và chỉ nếu $\alpha = \beta$. Đó chính là định lý Thales dưới dạng thu gọn.

## 6. Khoảng cách từ một điểm đến một đường thẳng

Chẳng hạn, muốn có khoảng cách $\delta$ từ điểm $M$ đến đường thẳng $AB$ thì chỉ có việc chia diện tích tam giác $MAB$ cho $AB$ rồi nhân $2$:

$$\delta = \frac{2S_{MAB}}{AB}$$

hay là

$$\delta = \frac{[\overrightarrow{MA}, \overrightarrow{MB}]}{AB} \tag{15}$$

trong đó tích ngoài phải lấy theo chiều quay *dương* (ngược chiều kim đồng hồ).

## 7. Một bài toán thi vào Đại học 1984

**Đề bài.** *Trong mặt phẳng cho hai đoạn thẳng cố định $AB, CD$, theo thứ tự, nằm trên hai đường thẳng giao nhau $d$ và $d'$ (giao nhau tại $O$). Tìm quỹ tích điểm $M$ trong mặt phẳng sao cho tổng diện tích hai tam giác $MAB, MCD$ không đổi (bằng $S$).*

**Giải.** Ta có thể cho đoạn $AB$ trượt trên $d$, $CD$ trượt trên $d'$ mà diện tích $MAB$ và diện tích $MCD$ đều giữ nguyên. Vậy ta hãy thay đoạn $AB$ bằng đoạn $OP$ trên $d$, thay đoạn $CD$ bằng đoạn $OQ$ trên $d'$, sao cho $OP = AB$, $OQ = CD$. Ta sẽ tìm quỹ tích trong *miền trong* góc $\widehat{POQ}$. Ta chọn $O$ làm gốc. Với hai điểm bất kỳ $M$ và $M'$ thuộc quỹ tích trong góc $\widehat{POQ}$, ta phải có:

$$\frac{1}{2}[P, M] + \frac{1}{2}[M, Q] = \frac{1}{2}[P, M'] + \frac{1}{2}[M', Q].$$

Ta suy ra

$$\begin{aligned}
[M, Q - P] &= [M', Q - P] \\
\Rightarrow [M', Q - P] - [M, Q - P] &= 0 \\
\Rightarrow [M' - M, Q - P] &= 0
\end{aligned}$$

tức là

$$[\overrightarrow{MM'}, \overrightarrow{PQ}] = 0. \tag{16}$$

Điều kiện này chứng tỏ rằng $MM' \parallel PQ$ với $M$ và $M'$ là một cặp điểm bất kỳ thuộc quỹ tích. Vậy quỹ tích là một đường thẳng song song với $PQ$, tất nhiên là hạn chế trong góc $\widehat{POQ}$. Do đó, quỹ tích là đoạn thẳng $M_1M_2$ (xem hình vẽ 2), với

$$S_{M_1OQ} = S_{M_2OP} = S.$$

Phần còn lại của bài toán suy ra dễ dàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-02-quy-tich-tong-dien-tich.svg' | relative_url }}" alt="Hình 2: Quỹ tích điểm M có tổng diện tích hai tam giác MAB và MCD không đổi">
  <figcaption>Hình 2</figcaption>
</figure>

## 8. Một bài toán thi vô địch quốc tế 1984

**Đề bài.** *Giả sử $ABCD$ là một tứ giác lồi, sao cho đường thẳng $CD$ tiếp xúc vòng tròn đường kính $AB$. Chứng minh rằng đường thẳng $AB$ tiếp xúc vòng tròn đường kính $CD$ nếu và chỉ nếu $BC \parallel AD$.*

**Giải.** Theo giả thiết, trung điểm $O$ của $AB$ phải cách đường thẳng $CD$ bằng $\frac{1}{2}AB$. Vậy:

$$\frac{[\overrightarrow{OD}, \overrightarrow{OC}]}{CD} = \frac{1}{2}AB \Rightarrow [\overrightarrow{OD}, \overrightarrow{OC}] = \frac{1}{2}AB \cdot CD. \tag{17}$$

Còn muốn cho vòng tròn đường kính $CD$ (tâm $O'$) tiếp xúc với $AB$ thì cần và đủ là:

$$\frac{[\overrightarrow{O'B}, \overrightarrow{O'A}]}{AB} = \frac{1}{2}CD \Rightarrow [\overrightarrow{O'B}, \overrightarrow{O'A}] = \frac{1}{2}CD \cdot AB.$$

Vậy, theo (17), ta có:

$$[\overrightarrow{O'B}, \overrightarrow{O'A}] = [\overrightarrow{OD}, \overrightarrow{OC}]. \tag{18}$$

Lấy $O$ làm gốc các vectơ buộc, ta sẽ có:

$$B = -A, \qquad \overrightarrow{O'B} = -A - O', \qquad \overrightarrow{O'A} = A - O', \qquad O' = \frac{1}{2}(C + D).$$

Do đó:

$$[\overrightarrow{O'B}, \overrightarrow{O'A}] = [-A - O', A - O'] = [A, 2O'] = [A, C + D].$$

Điều kiện (18) trở nên:

$$[A, C + D] = [D, C]. \tag{19}$$

Còn điều kiện song song cho $AD$ và $BC$ là:

$$[\overrightarrow{DA}, \overrightarrow{BC}] = 0 \Rightarrow [A - D, C - B] = 0 \Rightarrow [A - D, C + A] = 0.$$

Cuối cùng ta cũng có:

$$[A, C + D] = [D, C]$$

đúng là (19). Mệnh đề của bài toán đã được chứng minh.
