---
layout: thtt_article
title: "Bài toán về điểm Fermat và ứng dụng chứng minh nguyên lí thế năng cực tiểu (Tiếp theo và hết)"
slug: "07-bai-toan-ve-diem-fermat-va-nguyen-li-the-nang-cuc-tieu"
section: "Từ Kho tàng Toán học"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 368
month: "02"
year: 2008
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/368/07-bai-toan-ve-diem-fermat-va-nguyen-li-the-nang-cuc-tieu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/photos/banner-khotang.webp' | relative_url }}" alt="Chuyên mục Từ Kho tàng Toán học">
</figure>

### Thí dụ 2 *(Kiểm nghiệm tính chất đã biết về điểm Torricelli của tam giác)*

1) Nếu các góc của một tam giác $ABC$ đều nhỏ hơn $120^\circ$ thì tồn tại duy nhất một điểm $P$ trong tam giác nhìn ba cạnh của tam giác đó dưới các góc bằng nhau và bằng $120^\circ$. Điểm này là "điểm cực tiểu" của hệ các đỉnh $\{A, B, C\}$. Hãy trình bày cách dựng điểm cực tiểu $P$ này và tính $f(P)$ theo độ dài các cạnh $BC = a$, $CA = b$ và $AB = c$.

2) Nếu tam giác $ABC$ có một góc không bé hơn $120^\circ$, chẳng hạn $\widehat{A} \ge 120^\circ$ thì $A$ là điểm Torricelli $P$.

### Thí dụ 3

Tam giác $ABC$ có độ dài các cạnh $BC = a$, $CA = b$, $AB = c$. Xét hệ điểm $\{A(a), B(b), C(c)\}$. Chứng minh rằng:

1) Nếu tam giác $ABC$ nhọn thì trực tâm $H$ của nó là điểm Fermat của hệ điểm được xét.

2) Nếu tam giác $ABC$ có góc $\widehat{BAC} \ge 90^\circ$ thì $A$ chính là điểm Fermat của hệ điểm này.

**Đáp số** *(về giá trị cực tiểu $f(P) = m$).*

1) $f(H) = m = 4S_{ABC}$.

2) $f(A) = m = 2bc$ ($> 4S_{ABC}$); trong trường hợp này, hãy sử dụng tính chất 3), ngoài ra cần đến công thức Euler trong hình bình hành: "Tổng bình phương hai đường chéo bằng tổng bình phương các cạnh".

### Thí dụ 4

Chứng minh rằng tâm $O$ của mặt cầu $\mathscr{C}$ ngoại tiếp một tứ diện gần đều $ABCD$ là điểm Fermat của hệ các đỉnh $\{A, B, C, D\}$ của tứ diện đó.

Thật vậy, $ABCD$ là một tứ diện gần đều khi và chỉ khi trọng tâm $G$ của nó trùng với tâm $O$ mặt cầu ngoại tiếp: $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = \vec{0}$; $OA = OB = OC = OD = R$. Cho $R = 1$, đẳng thức vectơ trên chứng tỏ rằng $O$ là điểm Fermat $P$ của hệ các đỉnh $\{A, B, C, D\}$ của tứ diện. Và cũng từ đó ta được: $\widehat{BOC} = \widehat{DOA}$; $\widehat{COA} = \widehat{DOB}$; $\widehat{AOB} = \widehat{DOC}$. Suy ra bốn góc tam diện $P(BCD)$, $P(ADC)$, $P(DAB)$, $P(CBA)$ bằng nhau (thuận) và có cùng góc khối $\delta = \pi$ radian – khối.

## 3.2. Một số bài toán khác về điểm Fermat

**Bài toán 1.** Cho tam giác $ABC$ có $BC = a$, $CA = b$, $AB = c$. Xét hệ điểm $\{A(p), B(q), C(r)\}$ trong đó $p, q, r$ là độ dài các cạnh của một tam giác $\mathscr{T}$ nào đó. Gọi $\alpha, \beta, \gamma$ là số đo các góc của $\mathscr{T}$, theo thứ tự đối diện với các cạnh có độ dài $p, q, r$ tương ứng. Chứng minh rằng:

1) Nếu $\alpha < \pi - A$, $\beta < \pi - B$, $\gamma < \pi - C$ thì điểm Fermat $P$ của hệ được xét nằm trong tam giác $ABC$. Từ đó suy ra cách dựng điểm $P$ (bằng thước kẻ và compa) và tính giá trị cực tiểu $m = f(P)$ của hàm $f(M) = pMA + qMB + rMC$ theo $a, b, c$ và $p, q, r$.

2) Nếu $\alpha \ge \pi - A$ thì $P$ trùng với đỉnh $A$ của $\triangle ABC$.

**Bài toán 2.** Xét một lục giác lồi $ABCDEF$ có $\widehat{A} = \widehat{C} = \widehat{E}$, $\widehat{B} = \widehat{D} = \widehat{F}$; $AB = CD = EF$, $BC = DE = FA$ (người ta gọi lục giác như vậy là một lục giác nửa đều loại 3).

1) Hãy tìm điểm Fermat $P$ của hệ các đỉnh $\{A, B, C, D, E, F\}$ của lục giác đó.

2) Câu hỏi tương tự đối với một $2n$-giác nửa đều loại 3.

**Bài toán 3.** Giả sử $E$ là một điểm thuộc hình tứ diện $ABCD$, kể cả trường hợp $E$ thuộc một cạnh hoặc một mặt của tứ diện nhưng $E \notin \{A, B, C, D\}$. Chứng tỏ rằng $E$ là điểm Fermat $P$ của hệ 5 điểm $\{A, B, C, D, E\}$.

**Bài toán 4.** Xét hệ điểm $\{A, B, C, D\}$ gồm các đỉnh của một tứ diện $ABCD$ và kí hiệu $\delta_i$ ($i = 1, 2, 3, 4$) lần lượt là độ lớn các *góc khối* của các góc tam diện có đỉnh ở các đỉnh $A, B, C, D$ của tứ diện được xét. Chứng minh rằng:

1) Điểm Fermat $P$ của hệ điểm được xét nằm trong tứ diện $ABCD$ khi và chỉ khi các góc khối có độ lớn $\delta_i$ ($i = 1, 2, 3, 4$) đều nhỏ hơn $\pi$ radian – góc khối.

2) Điểm Fermat $P$ trùng với đỉnh $D$ của tứ diện $ABCD$ khi và chỉ khi $\delta_4 \ge \pi$ radian – góc khối.

**Bài toán 5.** Giả sử $ABCD$ là một tứ diện vuông ở $D$ (tức là góc tam diện $D(ABC)$ có ba mặt vuông ở $D$). Chứng minh rằng:

1) Trong các góc khối của các tam diện của tứ diện vuông thì góc khối $\delta_4$ của tam diện vuông đỉnh $D$ có số đo lớn nhất và bằng $\dfrac{\pi}{2}$ radian – góc khối.

2) $D$ là điểm Fermat của hệ điểm $\{A(s_1), B(s_2), C(s_3), D(s_4)\}$, trong đó các trọng số $s_1, s_2, s_3, s_4$ lần lượt là diện tích các mặt vuông $DBC, DCA, DAB$ và mặt huyền $ABC$ của tứ diện $ABCD$.

**Bài toán 6.** Trong không gian cho năm điểm $A, B, C, D, E$, trong đó $ABCD$ là một tứ diện gần đều sao cho trọng tâm $G$ của nó nằm trong tứ diện $ABCE$. Tìm trong không gian một điểm $P$ sao cho biểu thức $f(P) = PA + PB + PC + PE$ đạt giá trị nhỏ nhất.

**Bài toán 7.** Chứng minh rằng:

1) Tâm của mọi đa giác đều, là điểm Fermat của hệ các đỉnh của nó.

2) Tâm của mọi đa diện đều, là điểm Fermat của hệ các đỉnh của đa diện đó. (Có tất cả 5 loại hình đa diện đều: *Tứ diện đều, lập phương, bát diện đều, thập nhị diện đều và nhị thập diện đều.*)

**Bài toán 8.** Xét hai hình vuông $A_1 A_2 A_3 A_4$ và $B_1 B_2 B_3 B_4$ có độ dài cạnh là $a$ và $b$ ($a \ne b$), nội tiếp hai đường tròn đồng tâm. Phần tương giao $\mathscr{P}$ của hai miền hình vuông này là một miền bát giác lồi $C_1 C_2 \dots C_7 C_8$.

1) Hãy chỉ rõ *tính chất đặc trưng hình học* của bát giác lồi $\mathscr{P}$.

2) Tìm điểm Fermat $P$ của hệ các đỉnh của bát giác $\mathscr{P}$ đó và tính giá trị nhỏ nhất $m = f(P)$ của $f(M) = \sum_{i=1}^8 MC_i$ theo $a$ và $b$.

3) Câu hỏi tương tự đối với trường hợp thay hai hình vuông bởi hai $n$-giác đều.

**Bài toán 9.** Cho hai tứ diện gần đều $ABCD$, $A'B'C'D'$ giao nhau và nội tiếp hai mặt cầu đồng tâm. Tìm điểm Fermat của:

1) Hệ các đỉnh $\{A, B, C, D; A', B', C', D'\}$ của hai tứ diện được xét;

2) Hệ các đỉnh của khối đa diện là phần chung của hai tứ diện đó.

---

### Tài liệu tham khảo

Có nhiều tài liệu nước ngoài và trong nước đề cập đến *bài toán Fermat – Torricelli*. Các bạn cũng có thể tham khảo thêm trong một số tài liệu tiếng Việt sau đây.

1. *Tuyển tập 5 năm tạp chí Toán học và Tuổi trẻ*. NXB Giáo dục.
2. Nguyễn Minh Hà, "Điểm Torricelli của tứ diện". *Tạp chí Toán học và Tuổi trẻ*, T12/1996.
3. Nguyễn Văn Mậu, Nguyễn Đăng Phất, *Hình học và các vấn đề liên quan* (VI. Mối liên hệ giữa Toán học và Vật lí trong giảng dạy hình học – Tập sách Chuyên đề Toán chọn lọc bồi dưỡng giáo viên). NXB Giáo dục (sắp xuất bản, 2008).
