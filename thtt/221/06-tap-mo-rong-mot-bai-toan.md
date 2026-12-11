---
layout: thtt_article
title: "Tập mở rộng một bài toán"
slug: "06-tap-mo-rong-mot-bai-toan"
section: "Phương pháp giải toán"
author: "Trịnh Bằng Giang (TP Hồ Chí Minh)"
issue: 221
month: "11"
year: 1995
magazine_pages: "12, Bìa 4"
pages: "12, Bìa 4"
lang: vi
permalink: /thtt/221/06-tap-mo-rong-mot-bai-toan/
---

### Bài toán mở đầu

Trong mặt phẳng cho đường thẳng $d$ quay quanh tâm $O$ của hình vuông $ABCD$. Chứng minh tổng bình phương các khoảng cách từ $4$ đỉnh hình vuông đến $d$ chỉ phụ thuộc kích thước của hình vuông.

**Cách giải quen thuộc** *(xem hình 1)*: Chiếu vuông góc $(A, B, C, D)$ xuống $d$ thành $(A', B', C', D')$, các tam giác vuông sau đây phải bằng nhau: $\triangle DD'O$, $\triangle OC'C$, $\triangle BB'O$, $\triangle OA'A$. Suy ra:

$$D'D^2 + C'C^2 + B'B^2 + A'A^2 = 2OA^2 \quad \text{(đpcm)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-14-mo-rong-h1.svg' | relative_url }}" alt="Hình 1 — Hình vuông ABCD chiếu lên đường thẳng d qua tâm O">
  <figcaption>Hình 1</figcaption>
</figure>

**Câu hỏi:** Những hình nào cũng có tính chất đó (tạm gọi là tính chất $(T)$) giống như hình vuông?

---

### 1. Mở rộng trong mặt phẳng

**Dự đoán 1.** Đa giác đều $A_1 A_2 \dots A_n$ ($n \ge 3$) cũng có tính chất $(T)$.

**Chứng minh.** Chiếu vuông góc $A_i$ xuống $d$ thành $A_i'$ ($i = \overline{1, n}$). Để đơn giản ta xét $n = 3$ *(xem hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-15-mo-rong-h2.svg' | relative_url }}" alt="Hình 2 — Tam giác đều A1A2A3 chiếu lên đường thẳng d qua tâm O">
  <figcaption>Hình 2</figcaption>
</figure>

Đặt $OA_1 = 1$, $x$ là góc tạo bởi $OA_1$ và $d$. Khi đó:

$$\sum_{i=1}^3 A_i'O^2 = \cos^2 x + \cos^2\left(x + \frac{2\pi}{3}\right) + \cos^2\left(x + \frac{4\pi}{3}\right) = \frac{3}{2}.$$

Tổng này không phụ thuộc $x \Rightarrow \sum_{i=1}^3 A_i'A_i^2$ cũng không phụ thuộc $x \Rightarrow$ dự đoán 1 đúng với $n = 3$.

Trong trường hợp tổng quát, làm tương tự ta có:

$$\sum_{i=1}^n A_i'O^2 = \sum_{k=0}^{n-1} \cos^2\left(x + k\frac{2\pi}{n}\right).$$

Tổng này cũng không phụ thuộc $x$ *(bạn đọc tự kiểm tra)*, nên $\sum_{i=1}^n A_i'A_i^2$ cũng không phụ thuộc $x$: dự đoán 1 là đúng.

**Nhận xét.** Lí do khiến $\sum A_i'O^2$ (tổng bình phương tất cả các hình chiếu của $OA_i$ xuống $d$) không phụ thuộc vào $d$ là: các đoạn $OA_i$ bằng nhau và tạo với $d$ những góc lập thành cấp số cộng công sai $\dfrac{2\pi}{n}$.

Trong khi đó các cạnh $A_1A_2, A_2A_3, \dots, A_nA_1$ cũng phản ánh một «hình ảnh» tương tự, cho nên ta có hệ quả: **tổng bình phương hình chiếu của tất cả các cạnh của một đa giác đều xuống một đường thẳng bất kì chỉ phụ thuộc vào kích thước của đa giác đều đó mà thôi.**

Các tính chất tương tự như tính chất $(T)$ ở trong mặt phẳng còn nhiều; xin nêu một số vấn đề để các bạn tìm hiểu thêm ($d$ là đường thẳng quay quanh tâm $O$ của tam giác đều $ABC$, $d'$ là một đường thẳng bất kì):

1. Chứng minh tổng lũy thừa bậc $4$ của hình chiếu tất cả các cạnh của $\triangle ABC$ xuống $d'$, cũng như của khoảng cách từ tất cả các đỉnh của $\triangle ABC$ đến $d$, chỉ phụ thuộc kích thước của $\triangle ABC$.
2. Có thể thay «lũy thừa $4$» bằng những lũy thừa nào để khẳng định tương tự vẫn còn đúng?
3. Thay $\triangle ABC$ bởi đa giác đều $A_1 A_2 \dots A_n$, kết quả có thay đổi không?

---

### 2. Mở rộng trong không gian

**Dự đoán 2.** Dựa theo sự mở rộng trong mặt phẳng, ta nhận thấy đặc điểm quyết định (then chốt) để một hình có tính chất $(T)$ là các đoạn nối tâm với đỉnh phải có vai trò như nhau (bình đẳng). Nhìn vào không gian ta cũng thấy rất nhiều đa diện cũng có đặc điểm đó, thí dụ: **tứ diện đều $A_1 A_2 A_3 A_4$ cũng có tính chất $(T)$.**

**Bổ đề.** Gọi $\vec{e} = (x, y, z)$ là véctơ đơn vị của đường thẳng $d$. Chiếu vuông góc $A_i$ ($i = \overline{1, 4}$) xuống $d$ thành $A_i'$. Ta có $A_i'O = |\vec{e} \cdot \overrightarrow{OA_i}|$ *(xem hình 3)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-16-mo-rong-h3.svg' | relative_url }}" alt="Hình 3 — Hình chiếu của OA_i lên đường thẳng d theo véctơ đơn vị e">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh dự đoán.** Dựng hình lập phương ngoại tiếp tứ diện, độ dài cạnh của lập phương coi như bằng $1$. Chọn hệ trục tọa độ $Ixyz$ *(xem hình 4)* thì tọa độ của $A_i$ và $O$ sẽ là: $A_1(1, 0, 0)$, $A_2(0, 1, 0)$, $A_3(0, 0, 1)$, $A_4(1, 1, 1)$ và $O\left(\dfrac{1}{2}, \dfrac{1}{2}, \dfrac{1}{2}\right)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-17-mo-rong-h4.svg' | relative_url }}" alt="Hình 4 — Hình lập phương IXYZ ngoại tiếp tứ diện đều A1A2A3A4">
  <figcaption>Hình 4</figcaption>
</figure>

Ta chỉ cần chứng minh $\sum_{i=1}^4 A_i'O^2$ là hằng số, từ đó suy ra dự đoán 2. Ta có:

$$\overrightarrow{OA_1} = \left(\frac{1}{2}, -\frac{1}{2}, -\frac{1}{2}\right); \quad \overrightarrow{OA_2} = \left(-\frac{1}{2}, \frac{1}{2}, -\frac{1}{2}\right); \quad \overrightarrow{OA_3} = \left(-\frac{1}{2}, -\frac{1}{2}, \frac{1}{2}\right); \quad \overrightarrow{OA_4} = \left(\frac{1}{2}, \frac{1}{2}, \frac{1}{2}\right).$$

Suy ra:

$$\sum_{i=1}^4 A_i'O^2 = \sum_{i=1}^4 (\vec{e} \cdot \overrightarrow{OA_i})^2 = x^2 + y^2 + z^2 = 1.$$

**Nhận xét.** Gọi $S_i$ là diện tích mặt đối diện với $A_i$ trong tứ diện $A_1A_2A_3A_4$. Trên tia $OA_i$ chọn điểm $M_i$ sao cho $OM_i = S_i$. Gọi $S_i'$ là diện tích hình chiếu của $S_i$ xuống mặt phẳng $(P)$ bất kì, có pháp véctơ đơn vị là $\vec{e}$. Khi đó:

$$S_i' = S_i \bigl|\cos(\vec{e}, \overrightarrow{OM_i})\bigr| = |\vec{e} \cdot \overrightarrow{OM_i}| \Rightarrow \sum_{i=1}^4 S_i'^2 = \sum_{i=1}^4 (\vec{e} \cdot \overrightarrow{OM_i})^2.$$

Tổng này không phụ thuộc $\vec{e}$ (theo chứng minh dự đoán 2), do đó ta có: **«Tổng bình phương diện tích hình chiếu $4$ mặt của tứ diện đều xuống mặt phẳng bất kì chỉ phụ thuộc kích thước tứ diện đó.»**

Qua đây chắc các bạn cũng đồng ý với tôi rằng: tìm được lời giải nêu bật được đặc điểm cơ bản quyết định cho sự đúng đắn trong kết luận của đề toán đó là một công việc đáng quý, bởi vì từ lời giải như vậy ta mới dễ dàng phát hiện ra những kết quả mới tương tự, tổng quát hoặc đặc biệt hơn.

Cuối cùng, mời các bạn chứng minh:

1. Tổng bình phương hình chiếu $6$ cạnh của một tứ diện đều xuống một đường thẳng bất kì hoặc một mặt phẳng bất kì đều chỉ phụ thuộc kích thước tứ diện đó.
2. Tổng bình phương khoảng cách từ $4$ đỉnh của một tứ diện đều đến một mặt phẳng quay quanh tâm $O$ của tứ diện đó chỉ phụ thuộc kích thước của tứ diện.
3. Hình lập phương cũng có tất cả các tính chất như hình tứ diện mà các bạn vừa thấy trong toàn bộ bài viết này.
4. Hình bát diện đều cũng có những tính chất tương tự.
5. Những đa diện đều khác thì sao?
