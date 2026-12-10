---
layout: thtt_article
title: "Ứng dụng của tích ngoài hai véctơ trong hình học phẳng"
slug: "01-ung-dung-cua-tich-ngoai-hai-vecto"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Thúc Hào"
issue: 152
month: "11–12"
year: 1986
magazine_pages: "1–4"
lang: vi
permalink: /thtt/152/01-ung-dung-cua-tich-ngoai-hai-vecto/
---

Trong bài này, xin tiếp tục giới thiệu thêm với bạn đọc về ứng dụng của tích ngoài (có thể kết hợp với tích vô hướng) vào hình học phẳng.

## 1. Hệ thức giữa 3 véctơ bất kỳ

Từ nay, chúng ta sẽ quy ước bỏ cả dấu mũi tên trên các chữ dùng để chỉ véctơ. Chẳng hạn, $\vec{a}$ sẽ được thay bằng $a$, sau khi đã nói trước $a$ là một véctơ.

Bây giờ, trong mặt phẳng, xét 3 véctơ bất kỳ $a, b, c$. Nếu chúng đồng phương với nhau thì

$$[a, b] = [b, c] = [c, a] = 0$$

và không có gì đáng nói. Nếu có ít nhất một cặp véctơ không đồng phương, chẳng hạn $a$ và $b$, thì:

$$[a, b] \neq 0$$

và véctơ còn lại là $c$ biểu diễn được bằng một tổ hợp tuyến tính của $a, b$ (phân tích $c$ theo hai phương $a$ và $b$), tức có $\alpha, \beta$ là số thực sao cho

$$c = \alpha a + \beta b. \tag{1}$$

Lần lượt lấy *tích ngoài* của hai vế với $a$ và $b$, ta sẽ được:

$$[c, a] = \beta [b, a], \qquad [c, b] = \alpha [a, b]$$

tức

$$\alpha = -\frac{[b, c]}{[a, b]}; \qquad \beta = \frac{-[c, a]}{[a, b]}. \tag{2}$$

Hệ thức $(1)$ trở nên

$$c = \frac{-[b, c]a - [c, a]b}{[a, b]}$$

hay là

$$[a, b]c + [b, c]a + [c, a]b = 0. \tag{3}$$

Đó là hệ thức giữa 3 véctơ bất kỳ trong mặt phẳng. Ta chú ý rằng, trường hợp $a, b, c$ đồng phương với nhau thì hệ thức $(3)$ vẫn đúng.

## 2. Công thức cộng cung trong lượng giác

Ta hãy xét 3 véctơ $a, b, c$ là những véctơ đơn vị:

$$|a| = |b| = |c| = 1.$$

Định lý Chasles về góc cho ta hệ thức:

$$\widehat{a, c} = \widehat{a, b} + \widehat{b, c} + 2k\pi$$

($k$ là một số nguyên, còn $\widehat{a, c}$, $\widehat{a, b}$, $\widehat{b, c}$ là những góc lượng giác — góc có định hướng nghĩa rộng — của hai tia). Ta hãy đặt:

$$\widehat{a, b} = \alpha, \qquad \widehat{b, c} = \beta$$

thì

$$\widehat{a, c} = \alpha + \beta \quad (+ 2k\pi).$$

Từ $(3)$ ta rút ra:

$$[a, c]b = [a, b]c + [b, c]a.$$

Nhân *vô hướng* với $b$, ta có:

$$[a, c](b^2) = [a, b](c, b) + [b, c](a, b).$$

Do $a, b, c$ là véctơ đơn vị, ta được công thức:

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta. \tag{4}$$

Từ đó suy ra $\sin(\alpha - \beta)$, $\cos(\alpha + \beta)$, $\cos(\alpha - \beta)$, v.v...

## 3. Đường thẳng, giao điểm của hai đường thẳng

### a) Đường thẳng

Ta hãy xác định một đường thẳng bằng cách cho điểm $A$ và phương $u$ (véctơ) của nó. Đường thẳng đi qua $A$, theo phương $u$, là quỹ tích điểm $M$ sao cho $\overrightarrow{AM}$ đồng phương với $u$, tức là

$$[\overrightarrow{AM}, u] = 0$$

hay là

$$[M - A, u] = 0. \tag{5}$$

Bạn đọc nhớ rằng ta ký hiệu $\overrightarrow{OM}$ và $\overrightarrow{OA}$ lần lượt bằng $M, A$ với $O$ là gốc đã chọn cho các véctơ bán kính của các điểm. Có thể nói $(5)$ là *phương trình* của đường thẳng, trong đó $M$ là *điểm chạy* trên đường thẳng.

### b) Giao của hai đường thẳng

Cho thêm một đường thẳng thứ hai, đi qua $B$, theo phương $v$ (khác $u$), mà phương trình là:

$$[B - M, v] = 0, \qquad [u, v] \neq 0. \tag{6}$$

Ta hãy đặt

$$M = \alpha u + \beta v \tag{7}$$

và buộc $M$ thỏa mãn cả $(5)$ và $(6)$, sẽ được:

$$\begin{cases} [A - \alpha u - \beta v, u] = 0 \\ [B - \alpha u - \beta v, v] = 0 \end{cases} \iff \begin{cases} [A, u] + \beta [u, v] = 0 \\ [B, v] - \alpha [u, v] = 0. \end{cases}$$

Từ đó, ta rút ra $\alpha, \beta$ rồi thay vào $(7)$, được giao điểm của hai đường thẳng $(5)$ và $(6)$ là:

$$M = \frac{[B, v]u - [A, u]v}{[u, v]}. \tag{8}$$

## 4. Điều kiện đồng quy của ba đường thẳng

Lại cho thêm đường thẳng thứ ba với phương trình là:

$$[C - M, w] = 0. \tag{9}$$

Ba đường thẳng $(5)$, $(6)$ và $(9)$ là đồng quy nếu và chỉ nếu giao của hai đường $(5)$ và $(6)$, cho bởi $(8)$, thỏa mãn phương trình $(9)$. Điều kiện đó là:

$$[[u, v]C - [B, v]u + [A, u]v, w] = 0$$

hay là

$$[u, v][C, w] + [v, w][A, u] + [w, u][B, v] = 0. \tag{10}$$

Ấy là điều kiện đồng quy cho 3 đường thẳng $(5)$, $(6)$ và $(9)$.

**Chú ý.**
1. Có thể lấy điểm $C$ làm gốc các véctơ buộc. Khi ấy $C = 0$. Điều kiện $(10)$ trở nên:

$$[v, w][A, u] + [w, u][B, v] = 0 \qquad (C = 0). \tag{11}$$

2. Nếu mỗi đường thẳng được xác định bằng 2 điểm, tức nếu cho 3 đường thẳng $AA', BB', CC'$, thì ta lấy các véctơ chỉ phương là:

$$u = \overrightarrow{AA'} = A' - A, \qquad v = \overrightarrow{BB'} = B' - B, \qquad w = \overrightarrow{CC'} = C' - C$$

rồi áp dụng điều kiện $(10)$ hoặc $(11)$.

## 5. Định lý Céva

*Cho tam giác $ABC$. Trên các cạnh (có thể kéo dài) $BC, CA, AB$, lần lượt cho các điểm $A', B', C'$. Hãy tìm điều kiện đồng quy cho 3 đường thẳng $AA', BB', CC'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/figures/fig-01-ceva.svg' | relative_url }}" alt="Hình minh họa định lý Céva trong tam giác ABC với ba đường thẳng AA', BB', CC' đồng quy">
  <figcaption>Định lý Céva trong tam giác $ABC$</figcaption>
</figure>

Như trong bài trước ở mục nói về định lý Menelaus (THVTT số 2-1985), ta hãy đặt:

$$\alpha = \frac{\overrightarrow{A'B}}{\overrightarrow{A'C}}, \qquad \beta = \frac{\overrightarrow{B'C}}{\overrightarrow{B'A}}, \qquad \gamma = \frac{\overrightarrow{C'A}}{\overrightarrow{C'B}}.$$

Từ đó, ta suy ra:

$$A' = \frac{B - \alpha C}{1 - \alpha}, \qquad B' = \frac{C - \beta A}{1 - \beta}, \qquad C' = \frac{A - \gamma B}{1 - \gamma}.$$

Chọn $C = 0$, ta có:

$$A' = \frac{B}{1 - \alpha}, \qquad B' = \frac{-\beta A}{1 - \beta}, \qquad C' = \frac{A - \gamma B}{1 - \gamma}.$$

Ta lại có:

$$\begin{aligned}
u &= A' - A = \frac{B - (1 - \alpha)A}{1 - \alpha}, \\
v &= B' - B = \frac{-\beta A - (1 - \beta)B}{1 - \beta}, \\
w &= C' - C = C' = \frac{A - \gamma B}{1 - \gamma}.
\end{aligned}$$

Áp dụng điều kiện $(11)$, ta sẽ được:

$$(1 + \alpha\beta\gamma)[A, B]^2 = 0.$$

Nhưng $[A, B] \neq 0$, cho nên

$$\alpha\beta\gamma = -1. \tag{12}$$

## 6. Bài toán 7/142 của báo THVTT số 5-1985

**Đề bài.** *Trên các cạnh của tứ giác lồi có diện tích $S$, về phía ngoài, dựng các hình vuông. Tâm các hình vuông đó tạo thành một tứ giác có diện tích $S_1$. Chứng minh:*
*a) $S_1 \ge 2S$.*
*b) $S_1 = 2S$ khi và chỉ khi các đường chéo của tứ giác ban đầu bằng nhau và vuông góc với nhau.*

**Giải.** Cho tứ giác lồi $ABCD$. Ta gọi $M, N, P, Q$ lần lượt là các trung điểm của $AB, BC, CD, DA$. Hai đoạn $MP$ và $NQ$ có giao điểm $O$ mà ta biết là trung điểm của mỗi đoạn. Ta gọi $A_1, B_1, C_1, D_1$ lần lượt là tâm các hình vuông dựng trên $AB, BC, CD, DA$ về phía ngoài. Chọn $O$ làm gốc các véctơ điểm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/figures/fig-01-bai7-142.svg' | relative_url }}" alt="Tứ giác lồi ABCD, hình bình hành trung điểm MNPQ và tứ giác tâm hình vuông A1B1C1D1">
  <figcaption>Tứ giác $ABCD$, các trung điểm $M, N, P, Q$ và tâm các hình vuông $A_1, B_1, C_1, D_1$</figcaption>
</figure>

### a) Ta hãy tính $S$

Ta có:

$$\begin{aligned}
2S &= [\overrightarrow{DA}, \overrightarrow{DB}] + [\overrightarrow{DB}, \overrightarrow{DC}] \\
   &= [\overrightarrow{DA} - \overrightarrow{DC}, \overrightarrow{DB}] \\
   &= [\overrightarrow{CA}, \overrightarrow{DB}] \\
   &= [2\overrightarrow{NM}, 2\overrightarrow{PN}] \\
   &= 4[M - N, N - P] \\
   &= 4[M - N, N + M],
\end{aligned}$$

suy ra

$$2S = 8[M, N]. \tag{1}$$

Ở đây, ta nhớ rằng $P = -M$, $Q = -N$.

### b) Bây giờ tính $S_1$

Ta hãy đặt:

$$\overrightarrow{AB} = 2u, \qquad \overrightarrow{BC} = 2v, \qquad \overrightarrow{CD} = 2w, \qquad \overrightarrow{DA} = 2r.$$

Ta gọi $u', v', w', r'$ lần lượt là ảnh của các véctơ $u, v, w, r$ trong phép quay một góc vuông theo chiều âm tức $-\pi/2$. Ta thấy rằng:

$$A_1 = M + u', \quad B_1 = N + v', \quad C_1 = -M + w', \quad D_1 = -N + r'. \tag{2}$$

Ta có:

$$2S_1 = [A_1, B_1] + [B_1, C_1] + [C_1, D_1] + [D_1, A_1]$$

hay là

$$\begin{aligned}
2S_1 &= [M + u', N + v'] + [N + v', -M + w'] \\
     &\quad + [-M + w', -N + r'] + [-N + r', M + u'] \\
2S_1 &= 4[M, N] + 2[M, v' - r'] + 2[N, w' - u'] \\
     &\quad + [u', v'] + [v', w'] + [w', r'] + [r', u']. \tag{3}
\end{aligned}$$

Do phép quay bảo toàn tích ngoài, cho nên:

$$[u', v'] = [u, v] = \frac{1}{4}[\overrightarrow{AB}, \overrightarrow{BC}] = \frac{1}{2}S_{ABC}.$$

Cũng vậy ta có:

$$\begin{aligned}
[v', w'] &= [v, w] = \frac{1}{2}S_{BCD}, \\
[w', r'] &= [w, r] = \frac{1}{2}S_{CDA}, \\
[r', u'] &= [r, u] = \frac{1}{2}S_{ABD}.
\end{aligned}$$

Cộng lại, được:

$$[u', v'] + [v', w'] + [w', r'] + [r', u'] = S = 4[M, N]. \tag{4}$$

Mặt khác, nếu gọi $A', B', C', D'$ là các véctơ ảnh của $A, B, C, D$ trong phép quay góc $-\pi/2$, thì:

$$\begin{cases}
2(v' - r') = C' - B' + D' - A' = -4M', \\
2(w' - u') = D' - C' + A' - B' = -4N',
\end{cases} \tag{5}$$

trong đó $M', N'$ là các véctơ $M, N$ đã quay góc $-\pi/2$, tức:

$$M' = \frac{1}{2}(A' + B') = -\frac{1}{2}(C' + D'), \qquad N' = \frac{1}{2}(B' + C') = -\frac{1}{2}(D' + A').$$

Từ kết quả $(5)$ ta có:

$$2[M, v' - r'] + 2[N, w' - u'] = -4[M, M'] - 4[N, N'] = 4(m^2 + n^2). \tag{6}$$

Vì nếu đặt $|M| = m$ và $|N| = n$ thì $-[M, M'] = |M|^2 = m^2$, $-[N, N'] = |N|^2 = n^2$.

Vậy hệ thức $(3)$ cho ta:

$$2S_1 = 8[M, N] + 4(m^2 + n^2)$$

hoặc

$$S_1 = 4[M, N] + 2(m^2 + n^2)$$

hoặc

$$S_1 = 8[M, N] + 2(m^2 + n^2) - 4[M, N] = 2S + 2(m^2 + n^2 - 2mn\sin\theta),$$

trong đó $\theta$ là góc hai véctơ $M, N$.

Cuối cùng ta có thể viết:

$$S_1 = 2S + 2\left[(m - n)^2 + 2mn(1 - \sin\theta)\right]. \tag{7}$$

Từ kết quả trên, ta suy ra ngay kết luận của bài toán.

**Nhận xét thêm.** Ta hãy để ý hai đường chéo của tứ giác $A_1B_1C_1D_1$. Ta có (theo $(2)$ và $(5)$):

$$\begin{aligned}
p &= \overrightarrow{A_1C_1} = C_1 - A_1 = -2M + w' - u' = -2M - 2N' = -2(M + N'), \\
q &= \overrightarrow{B_1D_1} = D_1 - B_1 = -2N + r' - v' = -2N + 2M' = 2(M' - N).
\end{aligned}$$

Cho quay $-\pi/2$, sẽ được:

$$p' = -2(M' - N) = -q, \qquad q' = 2(-M - N') = p.$$

Vậy ta có:

$$[p, p'] = [q, q'] = [-p, q]$$

tức là:

$$|p|^2 = |q|^2 = [p, q].$$

Kết luận là: hai đường chéo $A_1C_1$ và $B_1D_1$ bằng nhau và vuông góc với nhau.

## 7. Bài toán 1 thi quốc tế 1985

**Đề bài.** *Cho một đường tròn tâm ở trên cạnh $AB$ của một tứ giác lồi $ABCD$ và tiếp xúc với 3 cạnh còn lại. Chứng minh rằng nếu tứ giác nội tiếp, ta có $AD + BC = AB$.*

**Giải.** Ta gọi $O$ là tâm của vòng tròn đã cho, nằm trên $AB$, và lấy nó làm gốc các véctơ bán kính cho các điểm. Ta đặt:

$$AB = a, \quad BC = b, \quad CD = c, \quad DA = d,$$

$$\overrightarrow{OB} = \lambda \overrightarrow{OA} \quad \text{tức } B = \lambda A \quad (\lambda \neq 1).$$

Điều ta phải chứng minh là:

$$a = b + d. \tag{1}$$

Điểm $O$ phải cách đều các cạnh $BC, CD, DA$ bằng $r$, cho nên:

$$\frac{[B, C]}{b} = \frac{[C, D]}{c} = \frac{[D, A]}{d} = 2r. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/figures/fig-01-imo1985.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD có đường tròn tâm O trên cạnh AB tiếp xúc ba cạnh BC, CD, DA">
  <figcaption>Hình minh họa Bài toán 1 thi Toán quốc tế 1985</figcaption>
</figure>

Mặt khác điều kiện

$$\widehat{A} + \widehat{C} = \widehat{B} + \widehat{D} = \pi$$

kéo theo

$$\begin{cases}
\sin\widehat{A} = \sin\widehat{C} \\
\sin\widehat{B} = \sin\widehat{D}
\end{cases}$$

hay là

$$\begin{cases}
\dfrac{[\overrightarrow{AB}, \overrightarrow{AD}]}{a \cdot d} = \dfrac{[\overrightarrow{CD}, \overrightarrow{CB}]}{b \cdot c} \\[8pt]
\dfrac{[\overrightarrow{BC}, \overrightarrow{BA}]}{a \cdot b} = \dfrac{[\overrightarrow{DA}, \overrightarrow{DC}]}{c \cdot d}
\end{cases} \iff \begin{cases}
\dfrac{[B - A, D - A]}{a \cdot d} = \dfrac{[D - C, B - C]}{b \cdot c} \\[8pt]
\dfrac{[C - B, A - B]}{a \cdot b} = \dfrac{[A - D, C - D]}{c \cdot d}
\end{cases}$$

$$\implies \begin{cases}
\dfrac{[B, D] + [D, A]}{a \cdot d} = \dfrac{[D, B] + [B, C] + [C, D]}{b \cdot c} \\[8pt]
\dfrac{[C, A] + [B, C]}{a \cdot b} = \dfrac{[A, C] + [D, A] + [C, D]}{c \cdot d}.
\end{cases}$$

Căn cứ vào $(2)$ và chú ý rằng $B = \lambda A$, $[A, B] = 0$, ta đi đến:

$$\begin{cases}
\dfrac{1 - \lambda}{a} = \dfrac{b + c + \lambda d}{b \cdot c} \\[8pt]
\dfrac{\lambda - 1}{a} = \dfrac{b + \lambda c + \lambda d}{c \cdot d}
\end{cases}$$

hay là:

$$\frac{1 - \lambda}{a} = \frac{b + c + \lambda d}{b \cdot c} = \frac{-b - \lambda c - \lambda d}{c \cdot d} = \frac{(1 - \lambda)c}{bc + cd} = \frac{1 - \lambda}{b + d}.$$

So sánh hai tỷ số đầu và cuối ($\lambda \neq 1$), ta có:

$$a = b + d.$$

Đó là điều phải chứng minh.
