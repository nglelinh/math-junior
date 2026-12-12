---
layout: thtt_article
title: "Sử dụng tích ngoài của hai vectơ vào giải toán"
slug: "04-su-dung-tich-ngoai-cua-hai-vecto-vao-giai-toan"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Minh Hà (GV khối PTCT ĐHSP Hà Nội)"
issue: 298
month: "04"
year: 2002
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/298/04-su-dung-tich-ngoai-cua-hai-vecto-vao-giai-toan/
---

Để sử dụng được tích ngoài của hai vectơ như một công cụ trong việc giải các bài toán hình học, trước hết cần nắm vững định nghĩa và các tính chất của tích ngoài của hai vectơ (đã đăng trong THTT số 294 tháng 12/2001). Một số kĩ thuật sử dụng tích ngoài của hai vectơ vào giải toán cũng đã được giới thiệu trong THTT số 295 (1/2002). Xin nhắc lại một số kiến thức:

**Định nghĩa.**
1) $\vec{a} \wedge \vec{b} = |\vec{a}||\vec{b}|\sin(\vec{a}, \vec{b})$ khi $\vec{a} \ne \vec{0}, \vec{b} \ne \vec{0}$, còn $\vec{a} \wedge \vec{b} = 0$ khi $\vec{a} = \vec{0}$ hoặc $\vec{b} = \vec{0}$.
2) $S[ABC] = \dfrac{1}{2}\left(\overrightarrow{AB} \wedge \overrightarrow{AC}\right) = \dfrac{1}{2}\left(\overrightarrow{AM} \wedge \overrightarrow{BC}\right) = \begin{cases} S(ABC) & \text{nếu } (\overrightarrow{AB}, \overrightarrow{AC}) \text{ có hướng dương} \\ -S(ABC) & \text{nếu } (\overrightarrow{AB}, \overrightarrow{AC}) \text{ có hướng âm} \end{cases}$
trong đó $S(ABC)$ là diện tích $\triangle ABC$, $M$ thuộc $BC$.

**Tính chất.**
1) $\vec{a} \wedge \vec{b} = -\vec{b} \wedge \vec{a}$
2) $\vec{a} \wedge (\vec{b} + \vec{c}) = \vec{a} \wedge \vec{b} + \vec{a} \wedge \vec{c}$
3) $(k\vec{a}) \wedge (t\vec{b}) = (kt)(\vec{a} \wedge \vec{b})$
4) $(\vec{b} \wedge \vec{c})\vec{a} + (\vec{c} \wedge \vec{a})\vec{b} + (\vec{a} \wedge \vec{b})\vec{c} = \vec{0}$

Với $\triangle ABC$ và mỗi điểm $M$ thì:
5) $S[ABC] = S[MAB] + S[MBC] + S[MCA]$ (đẳng thức trên đã được mở rộng cho đa giác lồi).
6) $S[MBC]\overrightarrow{MA} + S[MCA]\overrightarrow{MB} + S[MAB]\overrightarrow{MC} = \vec{0}$.

Bài viết này trình bày tiếp một số bài toán khác nhằm làm rõ hơn hiệu lực của tích ngoài khi giải toán hình học.

**Ví dụ 1.** *Cho tam giác $ABC$ và $M$ là một điểm nằm trong tam giác.*
*a) Chứng minh rằng các số đo $S(MBC)MA$, $S(MCA)MB$, $S(MAB)MC$ là độ dài ba cạnh của một tam giác nào đó.*
*b) Tìm $M$ sao cho diện tích tam giác nói trong câu (a) là lớn nhất.*

**Giải.**
a) Vì $M$ thuộc tam giác $ABC$ nên các tam giác $MBC, MCA, MAB$ cùng hướng và các vectơ $S(MBC)\overrightarrow{MA}$, $S(MCA)\overrightarrow{MB}$, $S(MAB)\overrightarrow{MC}$ đôi một không cùng phương, theo tính chất $6$ và định nghĩa phép cộng vectơ, ta thấy: $S(MBC)MA, S(MCA)MB, S(MAB)MC$ là độ dài ba cạnh của một tam giác.

b) Kí hiệu diện tích của tam giác nói trên là $S(M)$, theo tính chất $3$ có:
$$\begin{aligned}
S(M) &= \frac{1}{2}\left|\left(S(MCA)\overrightarrow{MB}\right) \wedge \left(S(MAB)\overrightarrow{MC}\right)\right| \\
&= \left|S(MCA) \cdot S(MAB) \cdot \frac{1}{2}\left(\overrightarrow{MB} \wedge \overrightarrow{MC}\right)\right| \\
&= \left|S(MCA) \cdot S(MAB) \cdot S[MBC]\right| = S(MCA) \cdot S(MAB) \cdot S(MBC) \\
&\le \left(\frac{S(MCA) + S(MAB) + S(MBC)}{3}\right)^3 = \frac{1}{27}S^3(ABC).
\end{aligned}$$
Đẳng thức xảy ra $\iff S(MCA) = S(MAB) = S(MBC) \iff M$ là trọng tâm tam giác $ABC$.
Tóm lại: $S(M)$ lớn nhất và bằng $\dfrac{1}{27}S^3(ABC)$ khi $M$ là trọng tâm tam giác $ABC$.

**Ví dụ 2.** *Cho bốn vectơ $\vec{a}, \vec{b}, \vec{c}, \vec{d}$. Chứng minh rằng:*
$$(\vec{a} \wedge \vec{b})(\vec{c} \wedge \vec{d}) + (\vec{a} \wedge \vec{c})(\vec{d} \wedge \vec{b}) + (\vec{a} \wedge \vec{d})(\vec{b} \wedge \vec{c}) = 0.$$

**Giải.** Theo tính chất $3$ và $4$ có:
$$\begin{aligned}
(\vec{a} \wedge \vec{b})(\vec{c} \wedge \vec{d}) + (\vec{a} \wedge \vec{c})(\vec{d} \wedge \vec{b}) + (\vec{a} \wedge \vec{d})(\vec{b} \wedge \vec{c}) &= \vec{a} \wedge \big((\vec{c} \wedge \vec{d})\vec{b}\big) + \vec{a} \wedge \big((\vec{d} \wedge \vec{b})\vec{c}\big) + \vec{a} \wedge \big((\vec{b} \wedge \vec{c})\vec{d}\big) \\
&= \vec{a} \wedge \Big((\vec{c} \wedge \vec{d})\vec{b} + (\vec{d} \wedge \vec{b})\vec{c} + (\vec{b} \wedge \vec{c})\vec{d}\Big) \\
&= \vec{a} \wedge \vec{0} = 0 \quad (\text{đpcm}).
\end{aligned}$$

**Ví dụ 3.** *Cho ngũ giác lồi $A_1 A_2 A_3 A_4 A_5$ có diện tích $S$. Đặt $a_i = S(A_i A_{i+1} A_{i+2})$ ($1 \le i \le 5$, $A_6 \equiv A_1, A_7 \equiv A_2$). Tính $S$ theo $a_i$ ($1 \le i \le 5$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-04-ngu-giac.svg' | relative_url }}" alt="Ngũ giác lồi A1A2A3A4A5 trong Ví dụ 3">
</figure>

**Giải.** Áp dụng kết quả của ví dụ 2 cho bốn vectơ $\overrightarrow{A_1 A_2}, \overrightarrow{A_1 A_3}, \overrightarrow{A_1 A_4}, \overrightarrow{A_1 A_5}$ ta có:
$$\left(\overrightarrow{A_1 A_2} \wedge \overrightarrow{A_1 A_3}\right)\left(\overrightarrow{A_1 A_4} \wedge \overrightarrow{A_1 A_5}\right) + \left(\overrightarrow{A_1 A_2} \wedge \overrightarrow{A_1 A_4}\right)\left(\overrightarrow{A_1 A_5} \wedge \overrightarrow{A_1 A_3}\right) + \left(\overrightarrow{A_1 A_2} \wedge \overrightarrow{A_1 A_5}\right)\left(\overrightarrow{A_1 A_3} \wedge \overrightarrow{A_1 A_4}\right) = 0$$
$$\implies S[A_1 A_2 A_3] \cdot S[A_1 A_4 A_5] + S[A_1 A_2 A_4] \cdot S[A_1 A_5 A_3] + S[A_1 A_2 A_5] \cdot S[A_1 A_3 A_4] = 0. \qquad (1)$$
Ta thấy: $\triangle A_1 A_2 A_3, \triangle A_1 A_4 A_5$ cùng hướng; $\triangle A_1 A_2 A_4, \triangle A_1 A_5 A_3$ ngược hướng; $\triangle A_1 A_2 A_5, \triangle A_1 A_3 A_4$ cùng hướng $\implies$
$$\begin{cases} S[A_1 A_2 A_3] \cdot S[A_1 A_4 A_5] > 0 \\ S[A_1 A_2 A_4] \cdot S[A_1 A_5 A_3] < 0 \\ S[A_1 A_2 A_5] \cdot S[A_1 A_3 A_4] > 0. \end{cases} \qquad (2)$$
Từ $(1), (2)$ suy ra:
$$S(A_1 A_2 A_3) \cdot S(A_1 A_4 A_5) - S(A_1 A_2 A_4) \cdot S(A_1 A_5 A_3) + S(A_1 A_2 A_5) \cdot S(A_1 A_3 A_4) = 0$$
$$\implies a_1 a_4 - (S - a_2 - a_4)(S - a_1 - a_3) + a_5(S - a_1 - a_4) = 0$$
$$\implies S^2 - \left(\sum_{1 \le i \le 5} a_i\right)S + \sum_{1 \le i \le 5} a_i a_{i+1} = 0 \quad (a_6 \equiv a_1).$$
Dễ thấy $S > \dfrac{1}{2}\displaystyle\sum_{1 \le i \le 5} a_i$. Vậy:
$$S = \frac{1}{2}\left(\sum_{1 \le i \le 5} a_i + \sqrt{\left(\sum_{1 \le i \le 5} a_i\right)^2 - 4\sum_{1 \le i \le 5} a_i a_{i+1}}\right).$$

**Ví dụ 4.** *Cho tứ giác lồi $A_1 A_2 A_3 A_4$. Gọi $H_1, H_2, H_3, H_4$ theo thứ tự là trực tâm của các tam giác $A_2 A_3 A_4, A_3 A_4 A_1, A_4 A_1 A_2, A_1 A_2 A_3$. Chứng minh rằng $S[H_1 H_2 H_3 H_4] = S[A_1 A_2 A_3 A_4]$.*

**Giải.** Vì $H_1, H_2$ là trực tâm các tam giác $A_2 A_3 A_4, A_3 A_4 A_1$ nên:
$$\begin{cases} A_1 H_2 \perp A_3 A_4 \\ A_2 H_1 \perp A_3 A_4 \end{cases} \implies \overrightarrow{A_1 H_2} \parallel \overrightarrow{A_2 H_1} \implies \overrightarrow{A_1 H_2} \wedge \overrightarrow{A_2 H_1} = 0. \qquad (1)$$
Lấy điểm $P$ bất kì. Từ $(1)$ và tính chất $2$ có:
$$\left(\overrightarrow{PH_2} - \overrightarrow{PA_1}\right) \wedge \left(\overrightarrow{PH_1} - \overrightarrow{PA_2}\right) = 0 \implies \overrightarrow{PA_1} \wedge \overrightarrow{PA_2} - \overrightarrow{PH_1} \wedge \overrightarrow{PH_2} = \overrightarrow{PA_1} \wedge \overrightarrow{PH_1} - \overrightarrow{PA_2} \wedge \overrightarrow{PH_2}$$
$$\implies 2S[PA_1 A_2] - 2S[PH_1 H_2] = \overrightarrow{PA_1} \wedge \overrightarrow{PH_1} - \overrightarrow{PA_2} \wedge \overrightarrow{PH_2}. \qquad (2)$$
Tương tự có:
$$2S[PA_2 A_3] - 2S[PH_2 H_3] = \overrightarrow{PA_2} \wedge \overrightarrow{PH_2} - \overrightarrow{PA_3} \wedge \overrightarrow{PH_3} \qquad (3)$$
$$2S[PA_3 A_1] - 2S[PH_3 H_1] = \overrightarrow{PA_3} \wedge \overrightarrow{PH_3} - \overrightarrow{PA_1} \wedge \overrightarrow{PH_1}. \qquad (4)$$
Cộng theo từng vế của $(2), (3), (4)$ và áp dụng tính chất $5$ có $S[A_1 A_2 A_3] = S[H_1 H_2 H_3]$. Từ đó $\triangle A_1 A_2 A_3, \triangle H_1 H_2 H_3$ cùng hướng và $S(A_1 A_2 A_3) = S(H_1 H_2 H_3)$.

Tương tự ta có $S(A_2 A_3 A_4) = S(H_2 H_3 H_4)$, $S(A_3 A_4 A_1) = S(H_3 H_4 H_1)$, $S(A_4 A_1 A_2) = S(H_4 H_1 H_2)$ và tất cả các tam giác trên đều cùng hướng với $A_1 A_2 A_3 A_4$, do đó tứ giác $H_1 H_2 H_3 H_4$ cũng lồi, cùng hướng với $A_1 A_2 A_3 A_4$, suy ra $S[A_1 A_2 A_3 A_4] = S[H_1 H_2 H_3 H_4]$.

**Ví dụ 5.** *Cho tứ giác lồi $ABCD$. Chứng minh rằng $S[ABCD] = \dfrac{1}{2}\left(\overrightarrow{AC} \wedge \overrightarrow{BD}\right)$.*

**Giải.**
$$S[ABCD] = S[ABC] + S[ACD] = \frac{1}{2}\left(\overrightarrow{AB} \wedge \overrightarrow{AC} + \overrightarrow{AC} \wedge \overrightarrow{AD}\right) = \frac{1}{2}\overrightarrow{AC} \wedge \left(\overrightarrow{AD} - \overrightarrow{AB}\right) = \frac{1}{2}\left(\overrightarrow{AC} \wedge \overrightarrow{BD}\right).$$
*Nhận xét.* Kết quả trên là sự mở rộng của công thức quen thuộc $S(ABCD) = \dfrac{1}{2} AC \cdot BD \cdot \sin(AC, BD)$.

**Ví dụ 6.** *Cho lục giác lồi $ABCDEF$. Gọi $M, N, P$ theo thứ tự là trung điểm của $AD, BE, CF$. Chứng minh rằng $M, N, P$ cùng thuộc một đường thẳng khi và chỉ khi $S(ABCDEF) = S(ACE) + S(BDF)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-04-luc-giac.svg' | relative_url }}" alt="Lục giác lồi ABCDEF trong Ví dụ 6">
</figure>

**Giải.** Không mất tính tổng quát giả sử $ABCDEF$ có hướng dương. Theo tính chất $2, 3$ và VD 5 có:
$$\begin{aligned}
\overrightarrow{MN} \wedge \overrightarrow{MP} &= \frac{1}{2}\left(\overrightarrow{AE} + \overrightarrow{DB}\right) \wedge \frac{1}{2}\left(\overrightarrow{AC} + \overrightarrow{DF}\right) \\
&= \frac{1}{2}\left(\frac{1}{2}\overrightarrow{AE} \wedge \overrightarrow{AC} + \frac{1}{2}\overrightarrow{DB} \wedge \overrightarrow{AC} + \frac{1}{2}\overrightarrow{AE} \wedge \overrightarrow{DF} + \frac{1}{2}\overrightarrow{DB} \wedge \overrightarrow{DF}\right) \\
&= \frac{1}{2}\big(S[AEC] + S[DABC] + S[ADEF] + S[DBF]\big) \\
&= \frac{1}{2}\big(-S(ACE) + S(DABC) + S(ADEF) - S(BDF)\big) \\
&= \frac{1}{2}\big(S(ABCDEF) - S(ACE) - S(BDF)\big).
\end{aligned}$$
Vậy $M, N, P$ cùng thuộc một đường thẳng $\iff \overrightarrow{MN} \wedge \overrightarrow{MP} = 0 \iff S(ABCDEF) = S(ACE) + S(BDF)$.

## Bài tập

**Bài tập 1.** Cho tam giác $ABC$ và điểm $M$ nào đó khác các đỉnh. Giả sử $AM$ cắt $BC$ tại $A'$, $BM$ cắt $CA$ tại $B'$, $CM$ cắt $AB$ tại $C'$. Chứng minh rằng $\dfrac{\overline{MA'}}{\overline{AA'}} + \dfrac{\overline{MB'}}{\overline{BB'}} + \dfrac{\overline{MC'}}{\overline{CC'}} = 1$.

**Bài tập 2.** Cho tứ giác lồi $ABCD$ có $AD = BC$. Về phía ngoài nó ta dựng các tam giác $ADE, BCF$ cân tại $A, B$ sao cho $\widehat{DAE} = \widehat{CBF}$. Chứng minh rằng trung điểm của các đoạn thẳng $AB, CD, EF$ thẳng hàng.

**Bài tập 3.** Cho tứ giác lồi $ABCD$. $AB$ cắt $CD$ tại $E$; $AD$ cắt $BC$ tại $F$. Chứng minh rằng trung điểm của các đoạn thẳng $AC, BD, EF$ thẳng hàng.

**Bài tập 4.** Trên ba đường thẳng $a, b, c$ theo thứ tự có các điểm $A, B, C$ chuyển động với vận tốc đều. Biết rằng tại thời điểm ban đầu $A, B, C$ không thẳng hàng. Chứng minh rằng tồn tại không quá hai thời điểm mà tại đó $A, B, C$ thẳng hàng.

**Bài tập 5.** Cho tam giác $ABC$ và hai điểm $O, O'$. Giả sử $AO$ cắt $BC$ tại $A'$, $BO$ cắt $CA$ tại $B'$, $CO$ cắt $AB$ tại $C'$; $AO'$ cắt $B'C'$ tại $A''$, $BO'$ cắt $C'A'$ tại $B''$, $CO'$ cắt $A'B'$ tại $C''$. Chứng minh rằng các đường thẳng $A'A'', B'B'', C'C''$ đồng quy hoặc đôi một song song.

**Bài tập 6.** Cho tam giác $ABC$. Các điểm $A', B', C'$ theo thứ tự thuộc các cạnh $BC, CA, AB$. Gọi $A'', B'', C''$ lần lượt là các điểm đối xứng của các điểm $A, B, C$ theo thứ tự qua các điểm $A', B', C'$. Chứng minh rằng $S(A''B''C'') = 3S(ABC) + 4S(A'B'C')$.

**Bài tập 7.** Cho tam giác $ABC$. Các điểm $M, N, P$ theo thứ tự chạy trên các đường thẳng $BC, CA, AB$ sao cho $\dfrac{\overline{BM}}{\overline{BC}} = \dfrac{\overline{CN}}{\overline{CA}} = \dfrac{\overline{AP}}{\overline{AB}}$.
a) Chứng minh rằng các độ dài $AM, BN, CP$ tạo thành ba cạnh của một tam giác.
b) Tìm vị trí của $M, N, P$ sao cho diện tích tam giác nói trong câu (a) nhỏ nhất.

**Bài tập 8.** Cho tam giác $ABC$ với $BC = a, CA = b, AB = c$. Gọi $G, I, O$ theo thứ tự là trọng tâm, tâm đường tròn nội tiếp, tâm đường tròn ngoại tiếp của tam giác. Chứng minh rằng
$$S[GOI] = \frac{(a + b + c)(b - c)(c - a)(a - b)}{48S[ABC]}.$$

**Bài tập 9.** Cho tam giác $ABC$. Các điểm $M, N, P$ theo thứ tự thuộc các cạnh $BC, CA, AB$. Gọi $X, Y, Z$ lần lượt là trọng tâm các tam giác $ANP, BPM, CMN$. Chứng minh rằng $S(ABC) < \dfrac{9}{2}S(XYZ)$.

**Bài tập 10.** Cho tứ giác $ABCD$ nội tiếp. $M$ là một điểm bất kì. $X, Y, Z, T, U, V$ theo thứ tự là hình chiếu của $M$ trên các đường thẳng $AB, CD, AC, DB, AD, BC$. Gọi $E, F, G$ theo thứ tự là trung điểm của $XY, ZT, UV$. Chứng minh rằng $E, F, G$ thẳng hàng.
