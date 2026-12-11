---
layout: thtt_article
title: "Tâm của hệ điểm và khoảng cách giữa tâm của hai hệ điểm"
slug: "07-tam-cua-he-diem-va-khoang-cach-giua-tam-cua-hai-he-diem"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trần Quang Vỵ"
issue: 205
month: "7"
year: 1994
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/205/07-tam-cua-he-diem-va-khoang-cach-giua-tam-cua-hai-he-diem/
---

### 1. Tâm của hệ điểm

Trong hình học véctơ chúng ta đã gặp các bài toán như: Cho ba điểm $A_1, A_2, A_3$ thì luôn có một điểm $O$ duy nhất sao cho $\overrightarrow{OA_1} + \overrightarrow{OA_2} + \overrightarrow{OA_3} = \vec{0}$ (điểm $O$ chính là trọng tâm của tam giác $A_1 A_2 A_3$). Một câu hỏi rất tự nhiên đặt ra cho chúng ta là cho $n$ điểm $A_1, A_2, \dots, A_n$ có hay chăng một điểm $O$ sao cho $\displaystyle\sum_{i=1}^{n} \overrightarrow{OA_i} = \vec{0}$. Nếu có thì dựng điểm $O$ ra sao? Và điểm $O$ đó có duy nhất không?

Câu trả lời là có điểm $O$ và $O$ là duy nhất:

- Nếu $n = 1$ tức là chỉ có $A_1$. Ta chọn luôn $O \equiv A_1$.
- Giả sử đúng đến $n$ điểm, gọi điểm đó là $O_1$, sao cho $\displaystyle\sum_{i=1}^{n} \overrightarrow{O_1 A_i} = \vec{0}$. Có thêm điểm $A_{n+1}$ ta chỉ cần chọn điểm $O$ sao cho $n\overrightarrow{OO_1} + \overrightarrow{OA_{n+1}} = \vec{0}$. Dễ thấy $O$ là điểm cần tìm vì:

$$n\overrightarrow{OO_1} = \overrightarrow{OA_1} + \overrightarrow{A_1 O_1} + \dots + \overrightarrow{OA_n} + \overrightarrow{A_n O_1} = \sum_{i=1}^{n} \overrightarrow{OA_i} + \sum_{i=1}^{n} \overrightarrow{A_i O_1} = \sum_{i=1}^{n} \overrightarrow{OA_i} - \sum_{i=1}^{n} \overrightarrow{O_1 A_i} = \sum_{i=1}^{n} \overrightarrow{OA_i}.$$

Từ đó:

$$\sum_{i=1}^{n+1} \overrightarrow{OA_i} = \sum_{i=1}^{n} \overrightarrow{OA_i} + \overrightarrow{OA_{n+1}} = n\overrightarrow{OO_1} + \overrightarrow{OA_{n+1}} = \vec{0}.$$

Điểm $O$ đó là duy nhất vì nếu có $O$ sao cho $\displaystyle\sum_{i=1}^{n} \overrightarrow{OA_i} = \vec{0}$ và có $O'$ sao cho $\displaystyle\sum_{i=1}^{n} \overrightarrow{O'A_i} = \vec{0}$ thì:

$$\sum_{i=1}^{n} \overrightarrow{OA_i} - \sum_{i=1}^{n} \overrightarrow{O'A_i} = \vec{0} \implies \sum_{i=1}^{n} \left(\overrightarrow{OA_i} - \overrightarrow{O'A_i}\right) = \vec{0}$$

$$\implies \sum_{i=1}^{n} \left(\overrightarrow{OA_i} + \overrightarrow{A_i O'}\right) = \sum_{i=1}^{n} \overrightarrow{OO'} = n\overrightarrow{OO'} = \vec{0} \implies \overrightarrow{OO'} = \vec{0} \implies O \equiv O'.$$

Vậy cho $n$ điểm $A_1, A_2, \dots, A_n$ luôn tồn tại một điểm $O$ duy nhất sao cho $\displaystyle\sum_{i=1}^{n} \overrightarrow{OA_i} = \vec{0}$. Ta gọi điểm $O$ là trọng tâm hay vắn tắt là tâm của hệ điểm $A_1, A_2, \dots, A_n$.

Với kết quả tổng quát này chúng ta có thể coi các bài tập 10, 11, 12 (trang 9); 17 (trang 10); 24, 25 (trang 15); 31 (trang 19); 11c (trang 26); 15 (trang 27); 16b (trang 27) của sách giáo khoa Hình học 10 – GD – 1990 như là những trường hợp đặc biệt.

### 2. Khoảng cách giữa tâm của hai hệ điểm

Ta đã biết một công thức: Cho tam giác $A_1 B_1 B_2$ có đường trung tuyến $A_1 O$ (Hình 1) thì:

$$A_1 O^2 = \frac{2A_1 B_1^2 + 2A_1 B_2^2 - B_1 B_2^2}{4}$$

hay:

$$A_1 O^2 = \frac{1}{2}A_1 B_1^2 + \frac{1}{2}A_1 B_2^2 - \frac{1}{4}B_1 B_2^2. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-10-tam-he-diem-h1.svg' | relative_url }}" alt="Tam giác A1B1B2 với đường trung tuyến A1O">
  <figcaption>Hình 1 — Đường trung tuyến $A_1 O$ của tam giác $A_1 B_1 B_2$</figcaption>
</figure>

Bây giờ ta coi hệ điểm thứ nhất là $A_1$ có tâm $A_1$, hệ điểm thứ hai $B_1, B_2$ có tâm $O$, vậy khoảng cách giữa tâm của hai hệ điểm được tính bằng công thức $(1)$. Chúng ta hãy đi tìm một công thức tổng quát cho hai hệ điểm bất kì. Trước hết ta chứng minh **Định lí Giacôbi**:

*Cho hệ điểm $\{P_1, P_2, \dots, P_k\}$ có tâm $Q$ (tức $\displaystyle\sum_{i=1}^{k} \overrightarrow{QP_i} = \vec{0}$) và $M$ bất kì thì:*

$$MQ^2 = \frac{1}{k}\left(\sum_{i=1}^{k} MP_i^2\right) - \frac{1}{k^2}\left(\sum_{1 \le i < j \le k} P_i P_j^2\right). \qquad (*)$$

*Thực vậy:*

$$k\overrightarrow{MQ} = \sum_{i=1}^{k} \overrightarrow{MP_i} - \sum_{i=1}^{k} \overrightarrow{QP_i} = \sum_{i=1}^{k} \overrightarrow{MP_i} \implies \overrightarrow{MQ} = \frac{1}{k}\left(\sum_{i=1}^{k} \overrightarrow{MP_i}\right)$$

$$\implies MQ^2 = \frac{1}{k^2}\left(\sum_{i=1}^{k} \overrightarrow{MP_i}\right)^2 = \frac{1}{k^2}\left(\sum_{i=1}^{k} MP_i^2 + 2\sum_{1 \le i < j \le k} \overrightarrow{MP_i} \cdot \overrightarrow{MP_j}\right). \qquad (2)$$

Mặt khác: $2\overrightarrow{MP_i} \cdot \overrightarrow{MP_j} = MP_i^2 + MP_j^2 - (\overrightarrow{MP_j} - \overrightarrow{MP_i})^2 = MP_i^2 + MP_j^2 - P_i P_j^2$, nên:

$$2\sum_{1 \le i < j \le k} \overrightarrow{MP_i} \cdot \overrightarrow{MP_j} = (k - 1)\left(\sum_{i=1}^{k} MP_i^2\right) - \sum_{1 \le i < j \le k} P_i P_j^2. \qquad (3)$$

Từ $(2)$, $(3)$ suy ra:

$$MQ^2 = \frac{1}{k^2}\left[\sum_{i=1}^{k} MP_i^2 + (k - 1)\left(\sum_{i=1}^{k} MP_i^2\right) - \sum_{1 \le i < j \le k} P_i P_j^2\right] = \frac{1}{k}\left(\sum_{i=1}^{k} MP_i^2\right) - \frac{1}{k^2}\left(\sum_{1 \le i < j \le k} P_i P_j^2\right) \quad (\text{đpcm}).$$

**Bài toán.** *Cho hệ điểm $\{A_1, A_2, \dots, A_m\}$ có tâm là $O_1$ và hệ điểm $\{B_1, B_2, \dots, B_n\}$ có tâm là $O_2$. Hãy tìm công thức tính khoảng cách $O_1 O_2$.*

Áp dụng $(*)$ vào hệ điểm $\{B_1, B_2, \dots, B_n\}$ có tâm $O_2$ với điểm bất kì là $O_1$:

$$O_1 O_2^2 = \frac{1}{n}\left(\sum_{k=1}^{n} O_1 B_k^2\right) - \frac{1}{n^2}\sum_{1 \le s < t \le n} B_s B_t^2. \qquad (4)$$

Áp dụng $(*)$ vào hệ điểm $\{A_1, A_2, \dots, A_m\}$ có tâm $O_1$ với điểm bất kì là $B_k$:

$$O_1 B_k^2 = \frac{1}{m}\left(\sum_{i=1}^{m} B_k A_i^2\right) - \frac{1}{m^2}\left(\sum_{1 \le i < j \le m} A_i A_j^2\right)$$

$$\implies \sum_{k=1}^{n} O_1 B_k^2 = \frac{1}{m}\left(\sum_{p=1}^{m}\sum_{q=1}^{n} A_p B_q^2\right) - \frac{n}{m^2}\left(\sum_{1 \le i < j \le m} A_i A_j^2\right). \qquad (5)$$

Từ $(4)$ và $(5)$ ta có:

$$O_1 O_2^2 = \frac{1}{n}\left[\frac{1}{m}\left(\sum_{p, q} A_p B_q^2\right) - \frac{n}{m^2}\left(\sum_{1 \le i < j \le m} A_i A_j^2\right)\right] - \frac{1}{n^2}\left(\sum_{1 \le s < t \le n} B_s B_t^2\right)$$

$$\implies O_1 O_2^2 = \frac{1}{mn}\left(\sum_{p, q} A_p B_q^2\right) - \frac{1}{m^2}\left(\sum_{1 \le i < j \le m} A_i A_j^2\right) - \frac{1}{n^2}\left(\sum_{1 \le s < t \le n} B_s B_t^2\right).$$

Đặt $A_i A_j = a_{ij}$; $B_s B_t = b_{st}$; $A_p B_q = c_{pq}$; $O_1 O_2 = d$, ta được:

$$d^2 = \frac{1}{mn}\left(\sum_{p=1}^{m}\sum_{q=1}^{n} c_{pq}^2\right) - \frac{1}{m^2}\left(\sum_{1 \le i < j \le m} a_{ij}^2\right) - \frac{1}{n^2}\left(\sum_{1 \le s < t \le n} b_{st}^2\right). \qquad (**)$$

Với kết quả tổng quát $(**)$ chúng ta có thể giải được nhiều bài toán về tính khoảng cách.

### 3. Một vài bài tập

Sau đây ta hãy giải một số bài tập:

**Bài 1.** Cho $4$ điểm $A, B, C, D$. Gọi $I$ là trung điểm của $AB$, $J$ là trung điểm của $CD$, $G$ là trung điểm của $IJ$.

a) Chứng minh $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$.
b) Tính khoảng cách $IJ$ theo các cạnh và các đường chéo của tứ giác $ABCD$.
c) Chứng minh $AB^2 + BD^2 + DC^2 + CA^2 \ge AD^2 + BC^2$.

Và hãy giải bài toán trên trong không gian.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-11-tam-he-diem-h2.svg' | relative_url }}" alt="Tứ giác ABCD với trung điểm I của AB, J của CD và G của IJ">
  <figcaption>Hình 2 — Tứ giác $ABCD$ và đoạn nối trung điểm $IJ$</figcaption>
</figure>

**Bài 2.** Cho đa giác đều $A_1, A_2, \dots, A_n$ nội tiếp trong vòng tròn tâm $O$ bán kính $R$.

a) Chứng minh $\displaystyle\sum_{i=1}^{n} \overrightarrow{OA_i} = \vec{0}$.
b) Chứng minh $\displaystyle\sum_{1 \le i < j \le n} A_i A_j^2 = n^2 R^2$.
c) Cho $M$ là điểm bất kì trên đường tròn. Chứng minh khi $M$ thay đổi thì $\displaystyle\sum_{i=1}^{n} MA_i^2$ không đổi.

Và hãy giải bài toán trong không gian.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-12-tam-he-diem-h3.svg' | relative_url }}" alt="Đa giác đều A1 A2 ... An nội tiếp đường tròn tâm O và điểm M trên đường tròn">
  <figcaption>Hình 3 — Đa giác đều $A_1 A_2 \dots A_n$ nội tiếp đường tròn tâm $O$</figcaption>
</figure>
