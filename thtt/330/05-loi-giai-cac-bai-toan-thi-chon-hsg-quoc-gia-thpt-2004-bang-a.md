---
layout: thtt_article
title: "Lời giải các bài toán thi chọn học sinh giỏi quốc gia THPT môn Toán – Năm 2004 (Bảng A)"
slug: "05-loi-giai-cac-bai-toan-thi-chon-hsg-quoc-gia-thpt-2004-bang-a"
section: "Đề thi & Lời giải HSG Quốc gia"
author: "Nguyễn Khắc Minh"
issue: 330
month: "12"
year: 2004
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/330/05-loi-giai-cac-bai-toan-thi-chon-hsg-quoc-gia-thpt-2004-bang-a/
---

*NGUYỄN KHẮC MINH (Cục Khảo thí và Kiểm định CLGD – Bộ GD&ĐT)*

### Bài 1

*Giải hệ phương trình sau:*

$$\begin{cases} x^3 + x(y - z)^2 = 2 \\ y^3 + y(z - x)^2 = 30 \\ z^3 + z(x - y)^2 = 16. \end{cases}$$

**Lời giải.** Viết lại hệ đã cho dưới dạng tương đương:

$$\begin{cases} x(x^2 + y^2 + z^2) - 2xyz = 2 \\ y(x^2 + y^2 + z^2) - 2xyz = 30 \\ z(x^2 + y^2 + z^2) - 2xyz = 16 \end{cases} \quad (I) \Leftrightarrow \begin{cases} x(x^2 + y^2 + z^2) - 2xyz = 2 \\ (y - z)(x^2 + y^2 + z^2) = 14 \\ (z - x)(x^2 + y^2 + z^2) = 14. \end{cases} \quad (II)$$

Dễ thấy $(0, 0, 0)$ không là nghiệm của hệ (II). Do đó

$$(II) \Leftrightarrow \begin{cases} x(x^2 + y^2 + z^2) - 2xyz = 2 \\ (y - z)(x^2 + y^2 + z^2) = 14 \\ y = 2z - x \end{cases} \Leftrightarrow \begin{cases} 2x^3 - 2x^2 z + xz^2 = 2 \\ -2x^3 + 6x^2 z - 9xz^2 + 5z^3 = 14 \\ y = 2z - x \end{cases} \Leftrightarrow \begin{cases} 2x^3 - 2x^2 z + xz^2 = 2 \\ 5z^3 - 16xz^2 + 20x^2 z - 16x^3 = 0 \quad (*) \\ y = 2z - x. \end{cases}$$

Vì $x, z \ne 0$ nên đặt $t = z/x$, từ $(*)$ ta có:

$$5t^3 - 16t^2 + 20t - 16 = 0 \Leftrightarrow (t - 2)(5t^2 - 6t + 8) = 0 \Leftrightarrow t = 2.$$

Từ đó $z = 2x$. Vì vậy

$$(II) \Leftrightarrow \begin{cases} 2x^3 - 2x^2 z + xz^2 = 2 \\ z = 2x \\ y = 2z - x \end{cases} \Leftrightarrow x = 1,\; y = 3 \text{ và } z = 2.$$

### Bài 2

*Trong mặt phẳng, cho tam giác $ABC$. Gọi $D$ là giao điểm của cạnh $AB$ và đường phân giác trong của $\angle ACB$. Xét một đường tròn $(O)$ đi qua hai điểm $C, D$ và không tiếp xúc với các đường thẳng $BC, CA$. Đường tròn này cắt lại các đường thẳng $BC$ và $CA$ tương ứng tại $M$ và $N$.*

1. *Chứng minh rằng có một đường tròn $(S)$ tiếp xúc với đường thẳng $DM$ tại $M$ và tiếp xúc với đường thẳng $DN$ tại $N$.*
2. *Đường tròn $(S)$ cắt lại các đường thẳng $BC$ và $CA$ tương ứng tại $P$ và $Q$. Chứng minh rằng các đoạn thẳng $MP$ và $NQ$ có độ dài không đổi, khi đường tròn $(O)$ thay đổi.*

*(Kí hiệu $(X)$ chỉ đường tròn tâm $X$.)*

**Lời giải.**

1. Vì $CD$ là phân giác trong của $\angle ACB$ nên $\angle DCA = \angle DCB$. Nhận thấy, tùy thuộc vào vị trí của $M$ và $N$ trên $BC$ và $CA$ (xem các Hình 1, 2; độc giả tự vẽ hình trong trường hợp $M$ thuộc cạnh $BC$, $N$ thuộc tia đối của tia $AC$) mà ta sẽ có $\angle DCM = \angle DCB$ hoặc $\angle DCM = 180^\circ - \angle DCB$, $\angle DCN = \angle DCA$ hoặc $\angle DCN = 180^\circ - \angle DCA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/hsgqg-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài 2 HSG Quốc gia 2004">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/hsgqg-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài 2 HSG Quốc gia 2004">
  <figcaption>Hình 2</figcaption>
</figure>

Từ đó suy ra ta luôn có $\sin(\angle DCM) = \sin(\angle DCN)$. Vì vậy, kí hiệu $R$ là bán kính đường tròn $(O)$, ta có $DM = 2R \sin(\angle DCM) = 2R \sin(\angle DCN) = DN$.

Gọi $S$ là giao điểm của đường thẳng vuông góc với $DM$ tại $M$ và đường thẳng vuông góc với $DN$ tại $N$. Xét hai tam giác vuông $SMD$ và $SND$ có: cạnh huyền $SD$ chung, $DM = DN$ (theo chứng minh trên). Do đó $\triangle SMD = \triangle SND$, suy ra $SM = SN$. Vì thế, đường tròn tâm $S$ bán kính $SM$ tiếp xúc với đường thẳng $DM$ tại $M$ và tiếp xúc với đường thẳng $DN$ tại $N$.

2. *(Hình 3)* Dễ thấy $S$ nằm trên đường tròn $(O)$ và $O$ là trung điểm của $SD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/330/figures/hsgqg-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài 2.2 HSG Quốc gia 2004">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $S_1, O_1$ và $D_1$ tương ứng là hình chiếu vuông góc của $S, O$ và $D$ trên đường thẳng $BC$. Vì $MP$ là một dây cung của đường tròn $(S)$ nên $S_1$ là trung điểm của $MP$ (1). Vì $O$ là trung điểm của $SD$ nên $O_1$ là trung điểm của $S_1 D_1$. Lại vì $CM$ là một dây cung của đường tròn $(O)$ nên $O_1$ là trung điểm của $CM$. Từ đó suy ra $M$ và $S_1$ tương ứng là ảnh của $C$ và $D_1$ qua phép đối xứng tâm $O_1$. Do đó $MS_1 = CD_1$. Kết hợp với (1) ta được $MP = 2 MS_1 = 2 CD_1$.

Bằng cách xét tương tự đối với các điểm $N, Q$ và các hình chiếu vuông góc của $S, O, D$ trên đường thẳng $CA$, ta chứng minh được $NQ = 2 CD_2$, với $D_2$ là hình chiếu vuông góc của $D$ trên $CA$. Vì $D$ cố định và các đường thẳng $BC, CA$ cố định nên $CD_1$ và $CD_2$ là các độ dài không đổi khi đường tròn $(O)$ thay đổi.

*Chú ý:* Kết quả của bài toán không thay đổi khi $D$ là một điểm tùy ý trên tia phân giác trong của $\angle ACB$.

### Bài 3

*Cho $A$ là tập hợp gồm $16$ số nguyên dương đầu tiên. Hãy tìm số nguyên dương $k$ nhỏ nhất có tính chất: trong mỗi tập con có $k$ phần tử của tập hợp $A$ đều tồn tại hai số phân biệt $a$ và $b$ sao cho $a^2 + b^2$ là một số nguyên tố.*

**Lời giải.** Giả sử $k$ là số nguyên dương sao cho trong mỗi tập con có $k$ phần tử của tập $A$ đều tồn tại hai số phân biệt $a$ và $b$ mà $a^2 + b^2$ là một số nguyên tố.

- Xét tập con $T$ gồm tất cả các số chẵn thuộc tập $A$. Dễ thấy $T$ có $8$ phần tử và với $a, b$ tùy ý thuộc $T$ luôn có $a^2 + b^2$ là một hợp số. Từ đó suy ra $k \ge 9$.
- Bằng cách tính và kiểm tra trực tiếp tất cả các tổng $a^2 + b^2$, với $a, b \in A$, ta được một phân hoạch gồm $8$ tập con của tập $A$ mà mỗi tập con gồm hai phần tử là hai số có tổng bình phương là một số nguyên tố:

$$A = \{1; 4\} \cup \{2; 3\} \cup \{5; 8\} \cup \{6; 11\} \cup \{7; 10\} \cup \{9; 16\} \cup \{12; 13\} \cup \{14; 15\}.$$

Theo nguyên lí Dirichlet, trong $9$ phần tử tùy ý của tập $A$ phải có hai phần tử thuộc cùng một tập con trong phân hoạch nêu trên. Nói một cách khác, trong mỗi tập con có $9$ phần tử của tập $A$ đều tồn tại hai số phân biệt $a, b$ mà $a^2 + b^2$ là một số nguyên tố.

Từ các kết quả trên ta được $k_{\min} = 9$.

### Bài 4

*Xét dãy số thực $(x_n)$, $n = 1, 2, 3, \dots$, xác định bởi: $x_1 = 1$ và*

$$x_{n+1} = \frac{(2 + \cos 2\alpha)x_n + \cos^2 \alpha}{(2 - 2\cos 2\alpha)x_n + 2 - \cos 2\alpha}$$

*với mọi $n = 1, 2, 3, \dots$, trong đó $\alpha$ là một tham số thực. Hãy xác định tất cả các giá trị của $\alpha$ để dãy số $(y_n)$, với $y_n = \sum_{k=1}^{n} \frac{1}{2x_k + 1}$, $n = 1, 2, 3, \dots$, có giới hạn hữu hạn khi $n \to +\infty$. Hãy tìm giới hạn của dãy số $(y_n)$ trong các trường hợp đó.*

**Lời giải.** Vì $x_1 = 1 > 0$, $2 + \cos 2\alpha > 0$, $\cos^2 \alpha \ge 0$, $2 - 2\cos 2\alpha \ge 0$, $2 - \cos 2\alpha > 0$ nên từ hệ thức xác định dãy số $(x_n)$ suy ra $x_n > 0$ với mọi $n \in \mathbb{N}^*$.

Với mỗi $n \in \mathbb{N}^*$, từ hệ thức xác định dãy $(x_n)$ ta có:

$$2x_{n+1} + 1 = \frac{(4 + 2\cos 2\alpha + 2 - 2\cos 2\alpha)x_n + 2\cos^2 \alpha + 2 - \cos 2\alpha}{(2 - 2\cos 2\alpha)x_n + 2 - \cos 2\alpha} = \frac{3(2x_n + 1)}{(2 - 2\cos 2\alpha)x_n + 2 - \cos 2\alpha}.$$

Do đó

$$\frac{1}{2x_{n+1} + 1} = \frac{(1 - \cos 2\alpha)(2x_n + 1) + 1}{3(2x_n + 1)} = \frac{1}{3}\left(2\sin^2 \alpha + \frac{1}{2x_n + 1}\right).$$

Suy ra

$$\frac{1}{2x_{n+1} + 1} - \sin^2 \alpha = \frac{1}{3}\left(\frac{1}{2x_n + 1} - \sin^2 \alpha\right).$$

Từ đó, đặt $u_n = \frac{1}{2x_n + 1} - \sin^2 \alpha$, $n \in \mathbb{N}^*$, ta được $u_{n+1} = \frac{1}{3} u_n$. Như thế, dãy số $(u_n)$ là một cấp số nhân với số hạng đầu $u_1 = \frac{1}{3} - \sin^2 \alpha$ và công bội $q = \frac{1}{3}$. Do đó, với $n \in \mathbb{N}^*$ tùy ý, ta có

$$\sum_{k=1}^{n} u_k = \left(\frac{1}{3} - \sin^2 \alpha\right) \cdot \frac{1 - \dfrac{1}{3^n}}{1 - \dfrac{1}{3}} = \frac{3}{2}\left(\frac{1}{3} - \sin^2 \alpha\right)\left(1 - \frac{1}{3^n}\right).$$

Suy ra

$$y_n = \sum_{k=1}^{n} \frac{1}{2x_k + 1} = \sum_{k=1}^{n} (u_k + \sin^2 \alpha) = \frac{1}{2}(1 - 3\sin^2 \alpha)\left(1 - \frac{1}{3^n}\right) + n\sin^2 \alpha, \quad \forall n \ge 1.$$

Từ đó, vì dãy số $\left(\frac{1}{3^n}\right)$ là dãy hội tụ nên:

$$\text{Dãy số } (y_n) \text{ hội tụ} \Leftrightarrow \text{dãy số } (n\sin^2 \alpha) \text{ hội tụ} \Leftrightarrow \sin^2 \alpha = 0 \Leftrightarrow \alpha = k\pi,\; k \in \mathbb{Z}.$$

Khi đó, $\lim y_n = \lim \frac{1}{2}\left(1 - \frac{1}{3^n}\right) = \frac{1}{2}$.

*(Kì sau đăng tiếp)*
