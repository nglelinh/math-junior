---
layout: thtt_article
title: "Họ đường thẳng đi qua một điểm cố định"
slug: "01-ho-duong-thang-di-qua-mot-diem-co-dinh"
section: "Dành cho các bạn Trung học cơ sở"
author: "Lê Quốc Hán (Nghệ An)"
issue: 218
month: "8"
year: 1995
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/218/01-ho-duong-thang-di-qua-mot-diem-co-dinh/
---

Bài toán chứng minh họ đường thẳng đi qua một điểm cố định là bài toán thú vị và thường gặp trong các kì thi dành cho học sinh phổ thông Trung học cơ sở. Có hai phương hướng chính để giải lớp bài toán này: sử dụng công cụ hình học và công cụ đại số. Trong bài báo này, tôi xin trao đổi với các bạn vài hướng suy nghĩ để tiếp cận với vấn đề trên.

### 1) Phán đoán điểm cố định

Để xác định điểm cố định, ta lấy hai đường thẳng của họ (thường chọn vị trí đặc biệt) và tìm giao $S$ của chúng. Khi đó $S$ là điểm cố định cần tìm. Sau đó, chứng minh một đường thẳng bất kì của họ đi qua $S$.

**Thí dụ 1:** Cho góc vuông $xOy$ và hai điểm $A$ và $B$ chuyển động trên $Ox$ và $Oy$ sao cho $OA + OB = a$ ($a$ là độ dài cho trước). Chứng minh đường trung trực của đoạn $AB$ luôn luôn đi qua một điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-01-ho-duong-thang-h1.svg' | relative_url }}" alt="Hình minh họa Thí dụ 1 — Đường trung trực đoạn AB đi qua điểm cố định S">
  <figcaption>Minh họa Thí dụ 1</figcaption>
</figure>

Để chứng minh, ta xét hai vị trí đặc biệt của $A$ và $B$. Khi $A \equiv O$ thì $B \equiv B_0$ ($B_0 \in Oy$ và $OB_0 = a$) $\Rightarrow$ đường trung trực của $AB$ trở thành $Mz$, trung trực của đoạn $OB_0$.

Khi $B \equiv O$ thì $A \equiv A_0$ ($A_0 \in Ox$ và $OA_0 = a$) $\Rightarrow$ đường trung trực của $AB$ trở thành $Nt$, trung trực đoạn $OA_0$.

Gọi $S$ là giao của $Mz$ và $Nt$ thì $\triangle SAN = \triangle SBM$ (c.g.c) $\Rightarrow SA = SB \Rightarrow$ trung trực đoạn $AB$ đi qua $S$.

Tuy nhiên, trong nhiều trường hợp, việc xác định điểm cố định dựa vào hai trường hợp đặc biệt không dễ dàng. Chúng ta, thậm chí chỉ cần xét một trường hợp đặc biệt, nhưng thêm vào đó là cả kho tàng kinh nghiệm giải toán của mình.

**Thí dụ 2:** Cho tam giác $ABC$ và hai điểm $M, N$ chuyển động trên $AB$ và $AC$ sao cho $BM = CN$. Chứng minh đường trung trực $(\Delta)$ của $MN$ luôn luôn đi qua một điểm cố định.

Ở đây, có một trường hợp đặc biệt của $(\Delta)$ là khi $M \equiv B$, $N \equiv C$ thì $(\Delta)$ chính là trung trực của đoạn $BC$. Có thể, khi $AB \neq AC$, lấy thêm một vị trí nữa của $(\Delta)$ (khi $AB = AC$ thì bài toán là tầm thường).

Giả sử $AB < AC$. Trên $AC$ lấy điểm $N_0$ sao cho $CN_0 = BA$. Khi đó điểm cố định $S$ là giao điểm của đường trung trực đoạn $BC$ và đường trung trực đoạn $AN_0$. Tuy nhiên, việc chứng minh đường trung trực của đoạn $MN$ bất kì đi qua $S$ gặp khó khăn.

Ta chỉ giữ một trường hợp đặc biệt, khi $(\Delta)$ là trung trực đoạn $BC$ và một trường hợp tổng quát. Khi đó, $S$, giao điểm của chúng sẽ là trung điểm của cung $\widehat{BAC}$. Để tránh khó khăn, ta chứng minh gián tiếp: lấy điểm giữa $S$ của cung $BAC$ rồi chứng minh trung trực của $MN$ đi qua $S$. Điều này cực dễ: $\triangle SMB = \triangle SNC$ (c.g.c) $\Rightarrow SM = SN \Rightarrow$ trung trực đoạn $MN$ đi qua $S$ *(các bạn tự vẽ lấy hình)*.

### 2) Sử dụng bài toán phụ

Có nhiều bài toán phụ giúp cho việc giải lớp bài toán này. Tôi xin nêu một trong các bài toán đó (đề nghị các bạn bổ sung thêm danh sách của chúng).

*Bài toán phụ:* Cho dây $AB$ cố định của một đường tròn $(O)$ và một điểm $C$ chuyển động trên cung $AB$ nào đó đã xác định. Khi đó, phân giác $\widehat{ACB}$ luôn luôn đi qua điểm giữa của cung $AB$ còn lại.

**Thí dụ 3:** Cho đoạn thẳng $AB$ cố định và một điểm $M$ chuyển động trên đoạn $AB$. Dựng các hình vuông $AMCD$ và $BMEF$ sao cho chúng ở cùng một nửa mặt phẳng với bờ $AB$. Gọi $N$ là giao điểm của $AE$ và $BC$. Chứng minh đường thẳng $MN$ luôn luôn đi qua một điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-02-ho-duong-thang-h2.svg' | relative_url }}" alt="Hình minh họa Thí dụ 3 — Hai hình vuông AMCD và BMEF">
  <figcaption>Minh họa Thí dụ 3</figcaption>
</figure>

Trước hết, ta thấy $\triangle MAE = \triangle MCB \Rightarrow \widehat{MEA} = \widehat{MBC} \Rightarrow AE \perp BC \Rightarrow N$ nằm trên đường tròn đường kính $AB$.

Mặt khác, $ANCM$ là tứ giác nội tiếp nên $\widehat{ANM} = \widehat{ACM} = 45^\circ \Rightarrow MN$ là phân giác $\widehat{ANB}$. Áp dụng bài toán phụ, ta có điều phải chứng minh.

### 3) Sử dụng công cụ đại số

Ta lập phương trình của họ đường thẳng $(\Delta)$, chúng thường phụ thuộc vào $1$ tham số $m$ nào đó. Viết phương trình $(\Delta)$ dưới dạng:

$$m f(x, y) + g(x, y) = 0.$$

Khi đó họ đường thẳng $(\Delta)$ luôn luôn đi qua điểm cố định có tọa độ là nghiệm của hệ phương trình:

$$\begin{cases} f(x, y) = 0, \\ g(x, y) = 0. \end{cases}$$

Các thí dụ trên đều có thể giải bằng phương pháp đại số. Ta xét lại thí dụ 1. Lập hệ tọa độ vuông góc có trục hoành chứa $Ox$ và trục tung chứa $Oy$. Không mất tổng quát, giả sử $a = 1$. Nếu tọa độ $A(m, 0)$ thì tọa độ $B(0, 1 - m)$. Phương trình trung trực $(\Delta_m)$ của $AB$ có dạng:

$$(x - x_A)^2 + (y - y_A)^2 = (x - x_B)^2 + (y - y_B)^2$$

hay $(x - m)^2 + y^2 = x^2 + [y - (1 - m)]^2 \Leftrightarrow 2m(x + y - 1) + (1 - 2y) = 0$.

Vậy họ đường thẳng $(\Delta_m)$ luôn luôn đi qua điểm cố định $S$ có tọa độ là nghiệm của hệ:

$$\begin{cases} x + y - 1 = 0, \\ 1 - 2y = 0 \end{cases} \Rightarrow \begin{cases} x = y = \dfrac{1}{2}. \end{cases}$$

---

### Bài tập tự luyện

Vì khuôn khổ của một bài báo, tôi xin dừng lại tại đây và mong các bạn tiếp tục hành trình với các bài toán sau:

**Bài toán 1:** Cho góc vuông $xOy$. Trên $Ox$ và $Oy$ có hai điểm $A, B$ chuyển động sao cho $OA + OB = a$ ($a$ là độ dài cho trước). Gọi $G$ là trọng tâm $\triangle OAB$ và $(d)$ là đường thẳng đi qua $G$ và $(d) \perp AB$. Chứng minh $(d)$ luôn luôn đi qua một điểm cố định.

**Bài toán 2:** Cho góc vuông $xOy$. Trên $Ox$ lấy điểm $A$ cố định. Trên $Oy$ có một điểm $B$ chuyển động. Đường tròn $(I, r)$ nội tiếp tam giác $OAB$ tiếp xúc với $AB$ tại $M$ và $BO$ tại $N$. Chứng minh đường thẳng $MN$ luôn luôn đi qua một điểm cố định.

**Bài toán 3:** Cho đường tròn $(O, R)$ và dây $AB$ cố định. $C$ là một điểm chuyển động trên đường tròn. $M$ là trung điểm $AC$. Kẻ $MH \perp BC$, chứng minh đường thẳng $MH$ luôn luôn đi qua một điểm cố định.

**Bài toán 4:** Cho đường tròn $(O, R)$ và dây $AB$ cố định. $C$ là một điểm chuyển động trên cung $AB$ xác định trước. Gọi $CD$ và $CM$ là phân giác trong và trung tuyến của $\triangle CAB$. Đường tròn ngoại tiếp $\triangle CDM$ cắt $AC$ và $CB$ tại $M'$ và $N$ *(nguyên bản in nhầm tên đỉnh $M$, $N$)*. Chứng minh đường trung trực của đoạn $M'N$ luôn luôn đi qua $1$ điểm cố định.

**Bài toán 5:** Cho nửa đường tròn $(O, R)$ đường kính $AB$ và một điểm $C$ chuyển động trên nửa đường tròn. Dựng (về phía ngoài đường tròn $(O, R)$) hình vuông $BCDE$.
1) Chứng minh $EC$ luôn luôn đi qua một điểm cố định.
2) Tìm tập hợp $I$, tâm hình vuông đó.
