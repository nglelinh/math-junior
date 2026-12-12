---
layout: thtt_article
title: "Khai thác yếu tố trung điểm, trung tuyến để giải một số bài toán max, min liên quan đến số phức"
slug: "04-khai-thac-trung-diem-trung-tuyen-max-min-so-phuc"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Cao Hải Vân (GV THPT Nguyễn Chí Thanh, Pleiku, Gia Lai)"
issue: 536
month: 2
year: 2022
magazine_pages: "9–13"
pages: "9–13"
lang: vi
permalink: /thtt/536/04-khai-thac-trung-diem-trung-tuyen-max-min-so-phuc/
---

Kỳ thi THPT Quốc gia và Tốt nghiệp THPT trong những năm gần đây, các bài toán min, max liên quan đến số phức xuất hiện khá nhiều và ở dạng bài toán vận dụng cao. Bên cạnh việc giải bằng các phương pháp Đại số quen thuộc thì việc khai thác yếu tố Hình học của số phức để giải cũng là một hướng đi khá hiệu quả. Trong khuôn khổ bài viết này tác giả muốn trao đổi một hướng đi bằng cách khai thác yếu tố trung điểm và trung tuyến.

## 1. Một số kiến thức liên quan

- $I$ là trung điểm của đoạn $AB \Leftrightarrow \overrightarrow{IA} + \overrightarrow{IB} = \vec{0} \Leftrightarrow \overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}$ với mọi điểm $M$.
- Mọi tam giác $ABC$ với $a = BC,\, b = CA,\, c = AB$ thì $m_a^2 = \dfrac{b^2 + c^2}{2} - \dfrac{a^2}{4}$, trong đó $m_a$ là độ dài đường trung tuyến vẽ từ đỉnh $A$.
- Trong tập số phức $\mathbb{C}$, mỗi số phức $z = a + bi\ (a, b \in \mathbb{R})$ được biểu diễn bởi điểm $M(a; b)$ trên mặt phẳng tọa độ $Oxy$.
- Môđun của số phức $z$ được biểu diễn bởi điểm $M(a; b)$: $|z| = |\overrightarrow{OM}| = \sqrt{a^2 + b^2}$.
- Nếu $A, B$ lần lượt là điểm biểu diễn cho các số phức $z, w$ và $I$ là trung điểm của $AB$ thì $I$ là điểm biểu diễn cho số phức $\dfrac{z + w}{2}$.
- Nếu $A, B$ lần lượt là điểm biểu diễn cho các số phức $z, w$ thì $|z - w| = AB$.

## 2. Một số thí dụ minh họa

Để thuận tiện trong trình bày, các bài toán sau đây đều được xét trên hệ trục tọa độ $Oxy$.

**Thí dụ 1** *(Đề thi thử của Trường THPT chuyên Quang Trung, năm 2021).* *Xét hai số phức $z, w$ thỏa mãn $|w + z| = 4$ và $|z + 3i| \le 1$. Giá trị lớn nhất của $T = |w - z|$ bằng:*

**A.** $12$ &emsp; **B.** $9$ &emsp; **C.** $7$ &emsp; **D.** $6$.

*Phân tích.* Nếu $M, N$ lần lượt là các điểm biểu diễn của hai số phức $z, w$ thì điểm $J$ biểu diễn cho số phức $\dfrac{z + w}{2}$ là trung điểm của đoạn thẳng $MN$. Từ giả thiết $|w + z| = 4$ ta có $OJ = 2$. Bài toán quy về tìm giá trị lớn nhất của đoạn $MJ$ với $J$ thuộc đường tròn $(O; 2)$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-04-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1: Đường tròn (O; 2) và hình tròn (I; 1) trên mặt phẳng tọa độ Oxy">
</figure>

Đặt $I(0; -3)$. Gọi $M, N$ lần lượt là các điểm biểu diễn của hai số phức $z, w$; $J$ là trung điểm của đoạn thẳng $MN$.

Ta có $|w + z| = 2OJ \Rightarrow OJ = 2$ hay $J$ thuộc đường tròn $(O; 2)$. Với $|z + 3i| \le 1$ thì ta có $M$ thuộc hình tròn tâm $I(0; -3)$ và bán kính bằng $1$. Ta luôn có:
$$MJ \le MO + OJ \le MI + IO + OJ \le 1 + 3 + 2 = 6.$$

Do đó giá trị lớn nhất của $T = |w - z| = 2MJ$ bằng $12$. Chọn đáp án **A**.

**Thí dụ 2** *(Đề thi thử của Trường PT Năng khiếu, ĐHQG TP. Hồ Chí Minh, năm 2018).* *Cho $z_1, z_2$ là hai số phức thỏa mãn hệ thức $|z - 3 - 4i| = 2$ và $|z_1 - z_2| = 1$. Tìm giá trị nhỏ nhất của biểu thức $P = |z_1|^2 - |z_2|^2$.*

**A.** $-10$ &emsp; **B.** $-5$ &emsp; **C.** $-6 - 2\sqrt{5}$ &emsp; **D.** $-4 - 3\sqrt{5}$.

*Phân tích.* Nếu $M_1, M_2$ lần lượt là điểm biểu diễn cho các số phức $z_1, z_2$ thì $M_1, M_2$ thuộc đường tròn tâm $(I; 2)$ với $I(3; 4)$ và thỏa mãn $M_1 M_2 = 1$. Ta có $P = OM_1^2 - OM_2^2 = (\overrightarrow{OM_1} - \overrightarrow{OM_2})(\overrightarrow{OM_1} + \overrightarrow{OM_2})$ với $\overrightarrow{OM_1} + \overrightarrow{OM_2} = 2\overrightarrow{OJ}$ ($J$ là trung điểm $M_1 M_2$).

**Lời giải.** Gọi $M_1, M_2$ lần lượt là các điểm biểu diễn cho các số phức $z_1, z_2$; $J$ là trung điểm của $M_1 M_2$. Đặt $I(3; 4)$. Khi đó $M_1, M_2$ thuộc đường tròn tâm $(I; 2)$ và thỏa mãn $M_1 M_2 = 1$. Ta có:
$$P = |z_1|^2 - |z_2|^2 = OM_1^2 - OM_2^2 = \overrightarrow{OM_1}^2 - \overrightarrow{OM_2}^2 = (\overrightarrow{OM_1} - \overrightarrow{OM_2}) \cdot (\overrightarrow{OM_1} + \overrightarrow{OM_2})$$
$$= 2\overrightarrow{M_2 M_1} \cdot \overrightarrow{OJ} = 2\overrightarrow{M_2 M_1} \cdot (\overrightarrow{OI} + \overrightarrow{IJ}) = 2\overrightarrow{M_2 M_1} \cdot \overrightarrow{OI} \quad (\text{vì } M_1 M_2 \perp IJ)$$
$$= 2M_1 M_2 \cdot OI \cdot \cos(\overrightarrow{M_2 M_1}, \overrightarrow{OI}) = 10\cos(\overrightarrow{M_2 M_1}, \overrightarrow{OI}) \ge -10.$$

Dấu "$=$" xảy ra khi $(\overrightarrow{M_2 M_1}, \overrightarrow{OI}) = 180^\circ$ hay $\overrightarrow{M_1 M_2}$ cùng hướng với $\overrightarrow{OI}$. Từ đó ta có đáp án chọn là **A**.

**Thí dụ 3** *(Đề tham khảo Tốt nghiệp THPT năm 2021).* *Xét hai số phức $z_1, z_2$ thỏa mãn $|z_1| = 1,\, |z_2| = 2$ và $|z_1 - z_2| = \sqrt{3}$. Giá trị lớn nhất của $|3z_1 + z_2 - 5i|$ bằng:*

**A.** $5 - \sqrt{19}$ &emsp; **B.** $5 + \sqrt{19}$ &emsp; **C.** $-5 + 2\sqrt{19}$ &emsp; **D.** $5 + 2\sqrt{19}$.

*Phân tích.* Ta có $3z_1 + z_2 - 5i = 2z_1 + (z_1 + z_2) - 5i = 2(z_1 + z_3) - 5i = 4z_4 - 5i$. Nếu gọi $M, N$ lần lượt là điểm biểu diễn các số phức $z_1, z_2$; $P$ là trung điểm của $MN$; $Q$ là trung điểm của $MP$ thì bài toán quy về tìm giá trị lớn nhất của đoạn $IQ$ với $I\left(0; \dfrac{5}{4}\right)$.

**Lời giải.** Gọi $M, N$ lần lượt là điểm biểu diễn cho $z_1, z_2$. Theo giả thiết thì tam giác $OMN$ vuông tại $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-04-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3: Đường tròn (O; 1), (O; 2) và tam giác vuông OMN">
</figure>

Gọi $P$ là trung điểm của $MN$ và $Q$ là trung điểm của $MP$. Suy ra $P, Q$ theo thứ tự là điểm biểu diễn cho các số phức $z_3 = \dfrac{z_1 + z_2}{2}$ và $z_4 = \dfrac{z_1 + z_3}{2}$. Ta có:
$$|3z_1 + z_2 - 5i| = |2z_1 + (z_1 + z_2) - 5i| = |2(z_1 + z_3) - 5i| = 4\left|z_4 - \frac{5}{4}i\right|.$$

Đặt $I\left(0; \dfrac{5}{4}\right)$. Ta có: $IQ \le IO + OQ = \dfrac{5}{4} + OQ$. Mặt khác:
$$OQ^2 = OM^2 + MQ^2 = 1 + \left(\frac{MN}{4}\right)^2 = 1 + \frac{3}{16} = \frac{19}{16}.$$

Từ đó suy ra $IQ \le \dfrac{5}{4} + \dfrac{\sqrt{19}}{4}$ hay giá trị lớn nhất của $IQ$ là $\dfrac{5 + \sqrt{19}}{4}$. Dấu "$=$" xảy ra khi $I, O, Q$ theo thứ tự thẳng hàng. Ta tìm được tọa độ các điểm $M, N$ lần lượt là $\left(\dfrac{\pm\sqrt{57}}{19}; \dfrac{-4\sqrt{19}}{19}\right)$ và $\left(\dfrac{\mp\sqrt{57}}{19}; \dfrac{-7\sqrt{19}}{19}\right)$. Vậy giá trị lớn nhất của $|3z_1 + z_2 - 5i|$ bằng $5 + \sqrt{19}$. Chọn đáp án **B**.

**Thí dụ 4** *(Đề thi Tốt nghiệp THPT năm 2021 – Đợt 1).* *Xét các số phức $z, w$ thỏa mãn $|z| = 1$ và $|w| = 2$. Khi $|z + i\bar{w} + 6 + 8i|$ đạt giá trị nhỏ nhất, $|z - w|$ bằng:*

**A.** $3$ &emsp; **B.** $\dfrac{\sqrt{221}}{5}$ &emsp; **C.** $\sqrt{5}$ &emsp; **D.** $\dfrac{\sqrt{29}}{5}$.

*Phân tích.* Nếu $w = a + bi$ thì $i\bar{w} = b + ai$ và $|i\bar{w}| = |w| = 2$. Gọi $M, N$ là điểm biểu diễn cho các số phức $z$ và $i\bar{w}$; $I$ là trung điểm của $MN$. Từ giả thiết ta có $|z + i\bar{w} + 6 + 8i| = |2v + 6 + 8i|$ với $v$ là số phức có điểm biểu diễn $I$. Bài toán quy về tìm giá trị nhỏ nhất của $IJ$ với $J(-3; -4)$.

**Lời giải.** Gọi $M, N$ lần lượt là điểm biểu diễn cho các số phức $z, i\bar{w}$; $I$ là trung điểm của $MN$. Với $J(-3; -4)$ thì $|z + i\bar{w} + 6 + 8i| = 2IJ$. Ta luôn có: $IJ \ge JO - OI = 5 - OI$. Mặt khác:
$$OI^2 = \frac{OM^2 + ON^2}{2} - \frac{MN^2}{4} = \frac{5}{2} - \frac{MN^2}{4}.$$

Mà $1 \le MN \le 3$ nên $OI^2 \le \dfrac{9}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-04-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4: Hai đường tròn đồng tâm (O; 1), (O; 2) và điểm J(-3; -4)">
</figure>

Từ đó ta có $IJ \ge 5 - \dfrac{3}{2} = \dfrac{7}{2}$. Dấu "$=$" xảy ra khi $MN = 1$ và $J, I, O$ theo thứ tự thẳng hàng. Dễ dàng tìm được $M\left(-\dfrac{3}{5}; -\dfrac{4}{5}\right)$ và $N\left(-\dfrac{6}{5}; -\dfrac{8}{5}\right)$. Như vậy $2$ số phức cần tìm là $z = -\dfrac{3}{5} - \dfrac{4}{5}i$ và $w = -\dfrac{8}{5} - \dfrac{6}{5}i$ hay $|z - w| = \dfrac{\sqrt{29}}{5}$. Đáp án cần tìm là **D**.

*Nhận xét.* Giữa đề tham khảo và đề chính thức của Kỳ thi Tốt nghiệp THPT năm 2021 thì chúng ta thấy có một sự tương đồng về cách tiếp cận bài toán bằng hình học đặc biệt là yếu tố trung điểm.

**Thí dụ 5** *(Đề thi thử của Trường THPT chuyên Đại học Vinh, năm 2018).* *Cho các số phức $w, z$ thỏa mãn $|w + i| = \dfrac{3\sqrt{5}}{5}$ và $5w = (2 + i)(z - 4)$. Giá trị lớn nhất của biểu thức $P = |z - 1 - 2i| + |z - 5 - 2i|$ bằng:*

**A.** $4\sqrt{13}$ &emsp; **B.** $4 + 2\sqrt{13}$ &emsp; **C.** $2\sqrt{53}$ &emsp; **D.** $6\sqrt{7}$.

*Phân tích.* Đặt $A(1; 2),\, B(5; 2)$. Gọi $M$ là điểm biểu diễn cho số phức $z$. Bài toán quy về tìm giá trị lớn nhất của biểu thức $MA + MB$. Với $A, B$ cố định thì kết hợp công thức trung tuyến và bất đẳng thức Bunyakovsky ta có thể giải quyết được bài toán.

**Lời giải.** Từ $5w = (2 + i)(z - 4)$ ta suy ra được: $\dfrac{5(w + i)}{2 + i} = z - 3 + 2i$ hay $\left|\dfrac{5(w + i)}{2 + i}\right| = |z - 3 + 2i|$. Kết hợp với giả thiết $|w + i| = \dfrac{3\sqrt{5}}{5}$ ta có $|z - 3 + 2i| = 3$. Đặt $A(1; 2),\, B(5; 2),\, I(3; -2)$. Gọi $M$ là điểm biểu diễn cho số phức $z$. Khi đó $M$ thuộc đường tròn $(I; 3)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-04-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5: Đường tròn (I; 3), điểm A(1; 2), B(5; 2) và trung điểm J(3; 2)">
</figure>

Gọi $J$ là trung điểm của $AB$. Ta có $MJ^2 = \dfrac{MA^2 + MB^2}{2} - \dfrac{AB^2}{4}$ hay $MA^2 + MB^2 = 2MJ^2 + 8$. Mà $MJ$ lớn nhất khi $M, I, J$ theo thứ tự thẳng hàng. Với $J(3; 2)$ thì $M \equiv F(3; -5)$ có nghĩa là giá trị lớn nhất của $MJ$ bằng $7$. Như vậy giá trị lớn nhất của $MA^2 + MB^2$ bằng $106$.

Theo bất đẳng thức Bunyakovsky ta lại có $MA + MB \le \sqrt{2(MA^2 + MB^2)} = 2\sqrt{53}$. Dấu "$=$" xảy ra khi $MA = MB$ và $M, I, J$ theo thứ tự thẳng hàng tức là $z = 3 - 5i$. Với kết quả này đáp án chọn là **C**.

**Thí dụ 6** *(Đề thi thử của Sở GD&ĐT tỉnh Hà Tĩnh, năm 2018).* *Cho các số phức $z_1 = -3i,\, z_2 = 4 + i$ và $z$ thỏa mãn $|z - i| = 2$. Biết biểu thức $|z - z_1| + 2|z - z_2|$ đạt giá trị nhỏ nhất khi $z = a + bi\ (a, b \in \mathbb{R})$. Hiệu $a - b$ bằng:*

**A.** $\dfrac{3 - 6\sqrt{13}}{17}$ &emsp; **B.** $\dfrac{6\sqrt{13} - 3}{17}$ &emsp; **C.** $\dfrac{3 + 6\sqrt{13}}{17}$ &emsp; **D.** $-\dfrac{3 + 6\sqrt{13}}{17}$.

*Phân tích.* So với thí dụ 4 thì thí dụ này có sự khác biệt ở hệ số $2$ và chúng ta sẽ tìm cách biến đổi để có hệ số bằng nhau, tức là nếu đặt $A(0; -3),\, B(4; 1)$ và $M$ là điểm biểu diễn cho $z$ thì chúng ta sẽ đi tìm một điểm $N$ sao cho $MA = 2MN$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-04-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 6: Đường tròn (I; 2) với I(0; 1) và các điểm A, B, C, D, G">
</figure>

Đặt $A(0; -3),\, B(4; 1),\, C(0; -1),\, D(0; 3),\, I(0; 1)$. Gọi $M$ là điểm biểu diễn cho số phức $z$. Khi đó $M$ thuộc đường tròn $(I; 2)$. Gọi $G$ là trung điểm của $MA$. Khi đó $GC$ là đường trung bình của tam giác $AIM$ hay $GC = \dfrac{1}{2}MI = 1$. Suy ra tam giác $CGO$ cân tại $C$.

Mặt khác $OG \parallel MD$ nên $OG \perp MC$ (vì $MD \perp MC$). Do đó $MC$ là đường trung trực của $OG$ hay $MG = MO$. Như vậy:
$$|z - z_1| + 2|z - z_2| = MA + 2MB = 2(MO + MB) \ge 2OB = 2\sqrt{17}.$$

Dấu "$=$" khi $O, M, B$ thẳng hàng hay $M$ là giao điểm của tia $OB$ với đường tròn $(I; 2)$. Phương trình đường thẳng $OB$ và đường tròn $(I; 2)$ lần lượt là: $y = \dfrac{1}{4}x$ và $x^2 + (y - 1)^2 = 4$. Hệ phương trình $\begin{cases} y = \dfrac{1}{4}x \\ x^2 + (y - 1)^2 = 4 \end{cases}$ có hai nghiệm là $\left(\dfrac{4 - 8\sqrt{13}}{17}; \dfrac{1 - 2\sqrt{13}}{17}\right)$ và $\left(\dfrac{4 + 8\sqrt{13}}{17}; \dfrac{1 + 2\sqrt{13}}{17}\right)$.

Vậy điểm $M$ cần chọn để thỏa mãn bài toán có tọa độ là $\left(\dfrac{4 + 8\sqrt{13}}{17}; \dfrac{1 + 2\sqrt{13}}{17}\right)$, tức là số phức cần tìm có dạng $\dfrac{4 + 8\sqrt{13}}{17} + \dfrac{1 + 2\sqrt{13}}{17}i$. Từ đó kết quả $a - b = \dfrac{3 + 6\sqrt{13}}{17}$. Chọn đáp án **C**.

## Bài tập tự luyện

1. Cho $z_1, z_2$ là hai trong các số phức $z$ thỏa mãn $|z - 5 - 3i| = 5$ và $|z_1 - z_2| = 8$. Giá trị nhỏ nhất của biểu thức $P = |z_1 + z_2|$ bằng:
   **A.** $6 - \sqrt{34}$ &emsp; **B.** $2\sqrt{34} - 6$ &emsp; **C.** $2\sqrt{34} + 6$ &emsp; **D.** $6 + \sqrt{34}$.
2. Với hai số phức $z_1, z_2$ thỏa mãn $z_1 + z_2 = 8 + 6i$ và $|z_1 - z_2| = 2$. Tìm giá trị lớn nhất của biểu thức $P = |z_1| + |z_2|$.
   **A.** $5 + 3\sqrt{5}$ &emsp; **B.** $2\sqrt{26}$ &emsp; **C.** $4\sqrt{6}$ &emsp; **D.** $34 + 3\sqrt{2}$.
3. Giả sử $z_1, z_2$ là hai trong các số phức $z$ thỏa mãn $|iz + \sqrt{2} - i| = 1$ và $|z_1 - z_2| = 2$. Giá trị lớn nhất của $|z_1| + |z_2|$ bằng:
   **A.** $4$ &emsp; **B.** $2\sqrt{3}$ &emsp; **C.** $3\sqrt{2}$ &emsp; **D.** $3$.
4. Cho hai số phức $z_1, z_2$ thỏa mãn $|z_1 + z_2| = 5$ và $|z_1 - z_2| = 1$. Gọi $M, m$ lần lượt là giá trị lớn nhất và nhỏ nhất của biểu thức $P = |z_1| + |z_2|$. Khi đó môđun của số phức $M + mi$ bằng:
   **A.** $\sqrt{76}$ &emsp; **B.** $2\sqrt{15}$ &emsp; **C.** $2\sqrt{13}$ &emsp; **D.** $2\sqrt{11}$.
5. Cho số phức $z$ thỏa mãn $|z - 2 + 3i| = \sqrt{5}$. Gọi $m, M$ lần lượt là giá trị nhỏ nhất và lớn nhất của biểu thức $P = |z + i|^2 - |z - 2|^2$. Tính $A = m + M$.
   **A.** $A = -3$ &emsp; **B.** $A = -2$ &emsp; **C.** $A = 5$ &emsp; **D.** $A = 10$.
6. Cho $z$ là số phức thỏa mãn $|z - 1 + i| = 2$. Tìm giá trị lớn nhất của biểu thức $P = |z + 2 - i|^2 + |z - 2 - 3i|^2$.
   **A.** $18$ &emsp; **B.** $14 + 2\sqrt{10}$ &emsp; **C.** $38 + 8\sqrt{10}$ &emsp; **D.** $16 + 2\sqrt{10}$.
7. Cho $z_1, z_2$ là hai số phức thỏa mãn $|iz + 6 - 3i| = |2z - 6 - 9i|$ và $|z_1 - z_2| = \dfrac{8}{5}$. Giá trị lớn nhất của $|z_1 + z_2|$ bằng:
   **A.** $\dfrac{31}{5}$ &emsp; **B.** $4\sqrt{2}$ &emsp; **C.** $5$ &emsp; **D.** $\dfrac{56}{5}$.
8. Cho số phức $z$ thỏa mãn $5|z - i| = |z + 1 - 3i| + 3|z - 1 + i|$. Giá trị lớn nhất của $|z - 2 + 3i|$ bằng:
   **A.** $\dfrac{10}{3}$ &emsp; **B.** $1 + \sqrt{13}$ &emsp; **C.** $4\sqrt{5}$ &emsp; **D.** $9$.
9. Giả sử $z_1, z_2$ là hai trong các số phức thỏa mãn $(z - 6)(8 + \bar{z}i)$ là số thực. Biết rằng $|z_1 - z_2| = 4$, giá trị nhỏ nhất của $|z_1 + 3z_2|$ bằng:
   **A.** $20 - 4\sqrt{22}$ &emsp; **B.** $5 - \sqrt{21}$ &emsp; **C.** $20 - 4\sqrt{21}$ &emsp; **D.** $5 - \sqrt{22}$.
10. Xét các số phức $z = a + bi\ (a, b \in \mathbb{R})$ thỏa mãn $|z - 3 - 2i| = 2$. Tính $a + b$ khi $|z + 1 - 2i| + 2|z - 2 - 5i|$ đạt giá trị nhỏ nhất.
    **A.** $4 - \sqrt{3}$ &emsp; **B.** $2 + \sqrt{3}$ &emsp; **C.** $3$ &emsp; **D.** $4 + \sqrt{3}$.
