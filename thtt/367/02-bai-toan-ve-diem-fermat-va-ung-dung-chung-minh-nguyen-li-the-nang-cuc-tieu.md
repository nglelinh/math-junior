---
layout: thtt_article
title: "Bài toán về điểm Fermat và ứng dụng chứng minh nguyên lí thế năng cực tiểu (Tiếp theo kì trước)"
slug: "02-bai-toan-ve-diem-fermat-va-ung-dung-chung-minh-nguyen-li-the-nang-cuc-tieu"
section: "Từ kho tàng Toán học"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 367
month: "01"
year: 2008
magazine_pages: "3–6"
pages: "3–6"
lang: vi
permalink: /thtt/367/02-bai-toan-ve-diem-fermat-va-ung-dung-chung-minh-nguyen-li-the-nang-cuc-tieu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/photos/banner-khotang.webp' | relative_url }}" alt="Chuyên mục Từ kho tàng Toán học">
</figure>

**Hệ quả 5.** *Điểm Fermat $P$ của hệ điểm (1) không trùng với bất cứ điểm nào của hệ đó khi và chỉ khi $n$ bất đẳng thức sau đồng thời thỏa mãn:*

$$p_k < \left|\sum_{\substack{i=1 \\ i \ne k}}^{n} p_i \vec{e}_{ki}\right| \quad \text{với mọi } k = 1, 2, \dots, n. \tag{11}$$

Hệ quả này suy trực tiếp từ bất đẳng thức (7) trong tính chất 3. Từ (11) cũng suy ra hệ quả 1 của tính chất 2:

$$p_k < \sum_{\substack{i=1 \\ i \ne k}}^{n} p_i \quad \text{hay} \quad 2p_k < \sum_{i=1}^{n} p_i \quad (k = 1, 2, \dots, n). \tag{12}$$

**Hệ quả 6.** *Nếu $p_k \ge \displaystyle\sum_{\substack{i=1 \\ i \ne k}}^{n} p_i$ thì $A_k$ là điểm Fermat $P$ của hệ điểm (1).*

*Chú thích:*
1. Hệ $n$ bất đẳng thức (12) chỉ là điều kiện cần (không đủ) để $P \notin \{A_1, A_2, \dots, A_n\}$.
2. Điều kiện (4) $\Leftrightarrow$ (11) vì mỗi điều kiện đều là điều kiện cần và đủ để $P \notin \{A_1, A_2, \dots, A_n\}$.

### 1.5. Các tính chất định lượng của điểm Fermat $P$ của một hệ điểm

- Khi điểm Fermat $P \equiv A_k$ ($k \in \{1, 2, \dots, n\}$), tính chất 3 đã đồng thời cho ngay giá trị cực tiểu $m = f(P) = f(A_k)$.
- Khi $P \notin \{A_1, A_2, \dots, A_n\}$, tức là $P$ nằm trong bao lồi $\mathscr{B}$ của hệ điểm $\{A_1, A_2, \dots, A_n\}$ (hệ quả 2), ta có các tính chất định lượng sau:

**Tính chất 4.** *Nếu $P \notin \{A_1, A_2, \dots, A_n\}$ thì các góc $\widehat{A_i P A_j}$ ($i \ne j$) có số đo $\theta_{ij}$ ($\theta_{ij} = \theta_{ji}$) liên hệ với nhau bởi hệ $n$ đẳng thức:*

$$\sum_{i=1}^{n} p_i \cos\theta_{ki} = 0 \quad (k = 1, 2, \dots, n), \tag{13}$$

*(quy ước khi $i = k$ thì $\theta_{kk} = 0$, nên $\cos\theta_{kk} = 1$).*

*Chứng minh.* Vì $P \notin \{A_1, A_2, \dots, A_n\}$, ta có đẳng thức vectơ (4) của tính chất 2. Nhân vô hướng hai vế của (4) với $\vec{e}_k$ ($k = 1, 2, \dots, n$) ta thu được hệ $n$ đẳng thức (13). $\square$

**Tính chất 5.** *Nếu điểm Fermat $P$ của hệ điểm (1) thuộc miền trong bao lồi $\mathscr{B}$ thì các khoảng cách $PA_i = x_i$ ($i = 1, 2, \dots, n$) là nghiệm dương của hệ $n$ phương trình đại số bậc $n$:*

$$\sum_{\substack{i=1 \\ i \ne k}}^{n} \left(p_i\left(x_i^2 + x_k^2 - a_{ik}^2\right) \prod_{j \notin \{i, k\}} x_j\right) + 2p_k x_1 x_2 \cdots x_n = 0 \quad (k = 1, 2, \dots, n), \tag{14}$$

*trong đó $a_{ik} = A_i A_k$ ($i \ne k$).*

*Chứng minh.* Áp dụng định lí cosin vào các tam giác $A_i P A_k$ có $\widehat{A_i P A_k} = \theta_{ik}$ để biểu thị $\cos\theta_{ik}$ theo $x_i, x_k, a_{ik}$; vì $x_i > 0$ ($\forall i = 1, \dots, n$), ta biến đổi (13) thành (14). $\square$

*Nhận xét.* Khi $P \notin \{A_1, \dots, A_n\}$ và $n \ge 4$, trong thực tế ta thường chỉ tìm được giá trị gần đúng của $P$ và $f(P)$, hoặc dùng mô hình cơ học ở mục II dưới đây.

## II. Nguyên lí Thế năng cực tiểu và lời giải vật lí của bài toán về điểm Fermat

### 2.1. Mô hình cơ học của bài toán tìm điểm Fermat

**Nguyên lí Thế năng cực tiểu:** *"Những vị trí của hệ $n$ chất điểm $A_i$ với khối lượng tương ứng $p_i$ ($i = 1, 2, \dots, n$) mà ở đó thế năng đạt giá trị cực tiểu là những vị trí cân bằng."*

Nếu vị trí cân bằng là duy nhất, ta suy ra: *Ở vị trí cân bằng, thế năng của hệ đạt giá trị cực tiểu.*

Trong cuốn *Vạn hoa toán học* (Kaleidoscof), nhà toán học Ba Lan Steinhaus nêu bài toán thực tế: có ba xóm nhỏ với 50, 70 và 90 học sinh muốn xây một trường tiểu học chung sao cho tổng thời gian đi học của tất cả học sinh là nhỏ nhất. Thay vì giải thuần túy hình học bằng thước kẻ và compa[^1], Steinhaus đề xuất một lời giải cơ học dựa trên nguyên lí thế năng cực tiểu của Dirichlet.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-02-hinh3.svg' | relative_url }}" alt="Hình 3 — Mô hình cơ học Steinhaus">
  <figcaption>Hình 3 — Mô hình ròng rọc và vật nặng xác định điểm Fermat</figcaption>
</figure>

Để áp dụng mô hình Steinhaus cho hệ $n$ điểm $A_1, A_2, \dots, A_n$ trong không gian $(\mathscr{K})$[^2]:

- Đặt tại mỗi điểm $A_i$ một ròng rọc cố định $\alpha_i$ ($i = 1, \dots, n$).
- Dùng $n$ sợi dây mảnh, nhẹ, không giãn có chiều dài $l_i$, một đầu treo vật nặng khối lượng $p_i$, vắt qua ròng rọc $\alpha_i$, đầu còn lại buộc chung vào một nút $M$.
- Thả tự do cho các vật nặng di chuyển đến vị trí cân bằng duy nhất $P$.

Gọi $r_i = PA_i$, $d_i$ là độ cao của $A_i$ so với mặt đất và $h_i$ là độ cao của vật nặng $p_i$ so với mặt đất. Khi nút chung ở $P$, thế năng $E$ của hệ là:

$$E = \sum_{i=1}^{n} p_i h_i = \sum_{i=1}^{n} p_i\left(r_i + (d_i - l_i)\right) = \sum_{i=1}^{n} p_i r_i + \sum_{i=1}^{n} p_i(d_i - l_i). \tag{15}$$

Vì $\displaystyle\sum_{i=1}^{n} p_i(d_i - l_i)$ là hằng số nên $E = \displaystyle\sum_{i=1}^{n} p_i h_i$ đạt cực tiểu khi và chỉ khi $f(M) = \displaystyle\sum_{i=1}^{n} p_i MA_i$ đạt cực tiểu tại điểm cân bằng $P$. $\square$

### 2.2. Một phương pháp sơ cấp chứng minh nguyên lí thế năng cực tiểu

Theo nguyên lí thế năng cực tiểu:

$$\text{Hệ cân bằng ở điểm } P \iff \text{Thế năng } E = \sum_{i=1}^{n} p_i h_i \text{ đạt cực tiểu}. \tag{L}$$

Diễn đạt lại hai vế của (L) qua đẳng thức (15) bằng ngôn ngữ toán học:

$$\sum_{i=1}^{n} p_i \frac{\overrightarrow{PA_i}}{PA_i} = \vec{0} \iff f(M) = \sum_{i=1}^{n} p_i MA_i \text{ đạt cực tiểu tại } M \equiv P.$$

Vì sự tương đương toán học này đã được chứng minh hoàn toàn ở mục 1.4 và 1.5 của phần I, nên nguyên lí thế năng cực tiểu của Vật lí sơ cấp trong mô hình này đã được chứng minh bằng lí luận toán học thuần túy.

## III. Một số trường hợp đặc biệt của bài toán về điểm Fermat. Thí dụ và bài toán đề xuất

Quy ước: nếu các trọng số $p_i = 1$ (hoặc bằng nhau), ta viết gọn hệ điểm là $\{A_1, A_2, \dots, A_n\}$ và hàm mục tiêu là $f(M) = \displaystyle\sum_{i=1}^{n} MA_i$, với giá trị cực tiểu $\min f(M) = f(P) = m$.

### 3.1. Vài thí dụ

**Thí dụ 1.** *Giả sử $D$ là một điểm thuộc miền tam giác $ABC$ nhưng $D \notin \{A, B, C\}$. Chứng tỏ rằng $D$ là điểm Fermat của hệ điểm $\{A, B, C, D\}$ và tính giá trị cực tiểu $f(D)$.*

*Hướng dẫn.* Điểm Fermat $P$ thuộc miền tam giác $[ABC]$ là bao lồi $\mathscr{B}\{A, B, C, D\}$. Dùng bất đẳng thức tam giác chứng tỏ $BD + DC < AB + AC$ (hoặc hai bất đẳng thức tương tự), từ đó suy ra:

$$f(M) = MA + MB + MC + MD \ge f(D) = DA + DB + DC = m = \min f(M). \quad \square$$

*(Kì sau đăng tiếp)*

[^1]: Phép dựng được thực hiện bằng thước kẻ và compa (quy định từ thời Platon).
[^2]: Khi các khoảng cách $A_i A_j = a_{ij}$ lớn, ta lập bản đồ thu nhỏ đồng dạng hệ điểm $\{A_i\}$ với tỉ lệ thích hợp để đặt gọn trong một căn phòng.
