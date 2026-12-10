---
layout: thtt_article
title: "Từ định lí Ptôlêmê đến định lí Phơ Bách — Một phương thức tìm tòi sáng tạo"
slug: "06-tu-dinh-li-ptoleme-den-dinh-li-pho-bach"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Văn Lộc (ĐHSP Vinh – Nghệ An)"
issue: 210
month: 12
year: 1994
magazine_pages: "12–13"
lang: vi
permalink: /thtt/210/06-tu-dinh-li-ptoleme-den-dinh-li-pho-bach/
---

Tên bài báo dường như đã hướng sự suy nghĩ của chúng ta vào việc tìm tòi sự ứng dụng và mối liên hệ của định lí Ptôlêmê và định lí Phơbách. Định lí Ptôlêmê «Trong một tứ giác nội tiếp, tích hai đường chéo bằng tổng các tích các cặp cạnh đối diện», có thể xem như là sự khái quát hóa định lí Pitago trong trường hợp tứ giác đã cho là hình chữ nhật. Đôi khi người ta cũng gọi sự hợp nhất của cặp định lí thuận đảo là định lí Ptôlêmê: «Tứ giác lồi $ABCD$ nội tiếp trong đường tròn khi và chỉ khi $AB \cdot CD + BC \cdot AD = AC \cdot BD$». Để chứng minh định lí này có thể sử dụng tam giác đồng dạng hoặc các tính chất của phép nghịch đảo (Xem B.I. Acgunốp – M.B. Ban: *Hình học sơ cấp*, tập 2, NXBGD 1977, tr. 65). Ứng dụng trực tiếp định lí Ptôlêmê có thể giải được nhiều bài toán, ví dụ như các bài toán sau:

1. Nếu điểm $P$ thuộc cung $AB$ của đường tròn $S$ ngoại tiếp tam giác đều $ABC$ thì $PA + PB = PC$ *(Hãy áp dụng định lí Ptôlêmê cho tứ giác $PACB$)*.
2. Nếu trong bài toán 1, $\triangle ABC$ cân ($AC = BC$) và không nhất thiết phải đều thì $\dfrac{PA + PB}{PC} = \dfrac{AB}{AC}$ *(Tức là không phụ thuộc vào việc chọn điểm $P$ trên cung $AB$)*.
3. Nếu điểm $P$ thuộc cung $AB$ của đường tròn $S$ ngoại tiếp hình vuông $ABCD$ thì $\dfrac{PA + PC}{PB + PD} = \dfrac{PD}{PC}$ *(Hãy áp dụng định lí Ptôlêmê cho các tứ giác $PADC$ và $PBCD$)*.
4. Nếu điểm $P$ thuộc cung $AB$ của đường tròn $S$ ngoại tiếp ngũ giác đều $ABCDE$ thì $PA + PB + PD = PC + PE$ *(Hãy áp dụng định lí Ptôlêmê cho các tứ giác $PAED$, $PEDC$, $PDCB$, $CBPA$, $BPAE$)*.
5. Nếu điểm $P$ thuộc cung $AB$ của đường tròn $S$ ngoại tiếp lục giác đều $ABCDEF$ thì $PD + PE = PA + PB + PC + PF$ *(Hãy áp dụng bài toán 1 cho các tam giác $ACE$ và $BDF$)*.

Để tìm được các ứng dụng rộng rãi hơn nữa của định lí Ptôlêmê, chúng ta hãy xét định lí khái quát của nó. Xuất phát từ quan niệm trong định lí Ptôlêmê mỗi điểm là «đường tròn điểm», độ dài đoạn thẳng nối hai điểm là độ dài tiếp tuyến chung của «các đường tròn điểm» này, chúng ta xét bốn đường tròn $O_A, O_B, O_C, O_D$ tiếp xúc trong (hoặc tiếp xúc ngoài) với đường tròn $O$ ngoại tiếp tứ giác $ABCD$ tại các đỉnh $A, B, C, D$. Độ dài tiếp tuyến chung ngoài $d(O_A, O_B)$ của hai đường tròn tương ứng $O_A, O_B$ đóng vai trò khoảng cách giữa hai đỉnh này (hình 1). Chúng ta có định lí sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/210/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Bốn đường tròn OA, OB, OC, OD tiếp xúc trong với đường tròn (O) tại A, B, C, D">
  <figcaption>Hình 1</figcaption>
</figure>

**Định lí:** *Nếu các đường tròn $O_A, O_B, O_C, O_D$ tiếp xúc trong (hoặc tiếp xúc ngoài) với đường tròn $O$ ngoại tiếp tứ giác lồi $ABCD$ tại các đỉnh $A, B, C, D$ thì độ dài các tiếp tuyến chung ngoài của chúng thỏa mãn hệ thức:*
$$d(O_A, O_B)\cdot d(O_C, O_D) + d(O_B, O_C)\cdot d(O_D, O_A) = d(O_A, O_C)\cdot d(O_B, O_D). \tag{1}$$

**Chứng minh:** Giả sử $A_1B_1$ là một tiếp tuyến chung ngoài của hai đường tròn $O_A, O_B$, thì
$$d^2(O_A, O_B) = A_1B_1^2 = O_AO_B^2 - (r_A - r_B)^2$$
với $O_AO_B^2 = (R - r_A)^2 + (R - r_B)^2 - 2(R - r_A)(R - r_B)\cos\varphi$ và $AB^2 = 2R^2 - 2R^2\cos\varphi$, trong đó $R, r_A, r_B$ là bán kính các đường tròn $O, O_A, O_B$, $\varphi = \widehat{AOB}$. Từ các phương trình trên sau khi khử $O_AO_B$ và $\cos\varphi$ ta có:
$$d(O_A, O_B) = \frac{AB}{R}\sqrt{(R - r_A)(R - r_B)}. \tag{2}$$

Tương tự:
$$\begin{aligned}
d(O_B, O_C) &= \frac{BC}{R}\sqrt{(R - r_B)(R - r_C)}; \\
d(O_D, O_B) &= \frac{DB}{R}\sqrt{(R - r_D)(R - r_B)}; \\
d(O_C, O_A) &= \frac{AC}{R}\sqrt{(R - r_C)(R - r_A)}; \\
d(O_D, O_C) &= \frac{DC}{R}\sqrt{(R - r_D)(R - r_C)}; \\
d(O_D, O_A) &= \frac{DA}{R}\sqrt{(R - r_D)(R - r_A)}.
\end{aligned} \tag{3}$$

Áp dụng định lí Ptôlêmê cho tứ giác nội tiếp $ABCD$:
$$AB \cdot CD + BC \cdot AD = AC \cdot BD. \tag{4}$$

Thay các biểu thức tương ứng ở $(3)$ vào biểu thức
$$d(O_A, O_B)\cdot d(O_C, O_D) + d(O_B, O_C)\cdot d(O_D, O_A) - d(O_A, O_C)\cdot d(O_B, O_D)$$
và chú ý tới $(4)$ ta thu được đẳng thức cần chứng minh $(1)$. Nếu hai đường tròn $O_A, O_B$ tiếp xúc ngoài với đường tròn $O$ thì $d(O_A, O_B) = \dfrac{AB}{R}\sqrt{(R + r_A)(R + r_B)}$. Điều đó cho phép chứng minh hệ thức $(1)$ với bốn đường tròn tiếp xúc ngoài với đường tròn tâm $O$. Định lí vẫn còn đúng nếu mỗi cặp đường tròn tương ứng có một đường tròn tiếp xúc ngoài, đường tròn còn lại tiếp xúc trong với đường tròn $O$ và trong công thức $(1)$ độ dài tiếp tuyến chung ngoài thay bởi độ dài tiếp tuyến chung trong của hai đường tròn. Điều đáng chú ý là định lí đảo cũng đúng, hơn nữa nếu thay đường tròn $O$ bởi đường thẳng thì định lí vẫn đúng (đề nghị các bạn tự mình kiểm tra lại các khẳng định trên xem như những bài tập). Như vậy chúng ta đã xem xét được định lí có tên là **định lí Kezu**:

> «Điều kiện cần và đủ để bốn đường tròn $S_1, S_2, S_3, S_4$ tiếp xúc với một đường tròn $S$ (hay một đường thẳng), sao cho các tiếp điểm sắp xếp trên đường tròn $S$ theo thứ tự đã nêu là: $t_{12}\cdot t_{34} + t_{23}\cdot t_{14} = t_{13}\cdot t_{24}$; trong đó $t_{ij}$ ($i, j$ có thể bằng $1, 2, 3, 4$) là độ dài tiếp tuyến chung ngoài của hai đường tròn $S_i$ và $S_j$ nếu $S_i$ và $S_j$ cùng tiếp xúc trong hoặc cùng tiếp xúc ngoài với đường tròn $S$, $t_{ij}$ là độ dài tiếp tuyến chung trong của $S_i$ và $S_j$ nếu một trong hai đường tròn tiếp xúc ngoài, đường tròn còn lại tiếp xúc trong với đường tròn $S$».

Trong tam giác, đường tròn nội tiếp và ba đường tròn bàng tiếp có những đặc điểm «tương tự nhau» chúng ta thử tìm hiểu xem bốn đường tròn này có thỏa mãn điều kiện của định lí Kezu hay không? Giả sử $\triangle ABC$ với các cạnh $a, b, c$ để xác định ta giả thiết $a \ge b \ge c$. Kí hiệu đường tròn $\tau$ ($= \tau_0$) nội tiếp $\triangle ABC$, các đường tròn bàng tiếp góc $A, B, C$ là $\tau_a$ ($= \tau_1$), $\tau_b$ ($= \tau_2$), $\tau_c$ ($= \tau_3$). Dễ thấy, nếu đường tròn $\tau_0$ tiếp xúc với cạnh $BC = a$ tại điểm $P_0$ thì $BP_0 = p - b$ trong đó $p = \dfrac{1}{2}(a + b + c)$, đường tròn $\tau_1$ tiếp xúc với cạnh $BC$ tại $P_1$ thì $BP_1 = p - c$. Ta có:
$$t_{01} = (p - c) - (p - b) = b - c.$$

Tương tự $t_{02} = a - c$, $t_{03} = a - b$. Mặt khác nếu các đường tròn $\tau_1, \tau_2$ tiếp xúc với đường thẳng $AB$ tại $R_1$ và $R_2$ thì $AR_1 = BR_2 = p$ từ đó $t_{12} = (AR_1 + BR_2 - AB) = 2p - c = a + b$. Tương tự $t_{13} = a + c$, $t_{23} = b + c$. Do đó:
$$t_{12}\cdot t_{03} + t_{23}\cdot t_{01} = (a + b)(a - b) + (b + c)(b - c) = (a^2 - b^2) + (b^2 - c^2) = a^2 - c^2 = (a + c)(a - c) = t_{13}\cdot t_{02}.$$

Như vậy theo định lí Kezu các đường tròn $\tau_0, \tau_1, \tau_2, \tau_3$ cùng tiếp xúc với đường tròn $S$. Vấn đề đặt ra là: xác định đường tròn $S$ bằng cách nào? Một lần nữa cách quan niệm điểm như là «đường tròn điểm» để sử dụng định lí Kezu lại tỏ ra có hiệu lực. Thật vậy, xét ba «đường tròn điểm» $P_a$ ($= P_1$), $P_b$ ($= P_2$), $P_c$ ($= P_3$) là trung điểm các cạnh tương ứng $BC, AC$ và $AB$ của tam giác $ABC$. Khi đó độ dài «tiếp tuyến» giữa các đường tròn này hiển nhiên bằng $T_{12} = \dfrac{c}{2}$, $T_{13} = \dfrac{b}{2}$, $T_{23} = \dfrac{a}{2}$. Mặt khác tiếp tuyến $T_{01}$ của đường tròn $\tau_0$ nội tiếp $\triangle ABC$ và «đường tròn» $P_1$ là:
$$T_{01} = P_1P_0 = \frac{a}{2} - BP_0 = \frac{a}{2} - (p - b) = \frac{a}{2} - \frac{a - b + c}{2} = \frac{b - c}{2}.$$

Tương tự: $T_{02} = \dfrac{a - c}{2}$, $T_{03} = \dfrac{a - b}{2}$. Khi đó:
$$T_{12}\cdot T_{03} + T_{23}\cdot T_{01} = \frac{c}{2}\cdot\frac{a - b}{2} + \frac{a}{2}\cdot\frac{b - c}{2} = \frac{ab}{4} - \frac{bc}{4} = \frac{b}{2}\cdot\frac{a - c}{2} = T_{13}\cdot T_{02}.$$

Theo định lí Kezu «các đường tròn» $P_1, P_2, P_3$ và đường tròn $\tau_0$ tiếp xúc với đường tròn $S$ đi qua trung điểm $P_1, P_2, P_3$ của các cạnh $\triangle ABC$. Hoàn toàn tương tự áp dụng định lí Kezu, chứng minh được rằng các đường tròn $\tau_1, \tau_2, \tau_3$ tiếp xúc với đường tròn $S$ đi qua các điểm $P_1, P_2, P_3$. Đường tròn $S$ còn đi qua chân $H_1, H_2, H_3$ của các đường cao và đi qua các trung điểm $G_1, G_2, G_3$ của các đoạn thẳng nối trực tâm và các đỉnh của tam giác $ABC$. Vì vậy đường tròn $S$ còn gọi là đường tròn Ơle hay đường tròn chín điểm (Xem X.I. Dêchen, *Hình học mới của tam giác*, NXBGD 1963, tr. 61). Như vậy con đường khái quát hóa và đặc biệt hóa đã đưa chúng ta đi từ định lí Pitago, định lí Ptôlêmê qua định lí Kezu đến với **định lí Phơbách**: *«Đường tròn nội tiếp và các đường tròn bàng tiếp tam giác cùng tiếp xúc với đường tròn Ơle»*.

Cuối cùng đề nghị các bạn hãy sử dụng phương thức tìm tòi nêu trong bài báo và định lí Kezu để giải các bài toán sau:

1. Cho $\triangle$ cân $ABC$ ($AC = BC$) nội tiếp trong đường tròn $O$. Đường tròn $O_1$ tùy ý nội tiếp trong hình viên phân $AB$ không chứa tam giác. Chứng minh rằng độ dài $t$ của đoạn thẳng tiếp tuyến vẽ từ đỉnh $C$ tới đường tròn $O_1$ không phụ thuộc cách chọn đường tròn $O_1$. Tìm $t$.
2. Trong đường tròn $O$ vẽ dây $AB$ và đường kính $CD$ vuông góc với nó. Giả sử đường tròn $O$ tiếp xúc trong với đường tròn $O_2$ tại điểm $O$ còn đường tròn $O_1$ tùy ý nội tiếp trong hình viên phân $ABC$. Chứng minh rằng độ dài tiếp tuyến của đường tròn $O_1$ và $O_2$ không phụ thuộc vào cách chọn đường tròn $O_1$.
3. Cho đường tròn $O$ đường kính $AB$ và điểm $C$ thuộc $AB$. Vẽ hai đường tròn $O_1$ và $O_2$ với đường kính $AC$ và $CB$ và tiếp tuyến chung trong cắt đường tròn $O$ tại các điểm $M$ và $N$. Độ dài tiếp tuyến $t$ của các đường tròn $O_1$ và $O_2$ bằng bao nhiêu?
