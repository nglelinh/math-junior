---
layout: thtt_article
title: "Lời giải đề thi vào lớp 10 Trường THPT Amsterdam và THPT Chu Văn An, Hà Nội năm học 2008 – 2009"
slug: "02-loi-giai-de-thi-vao-lop-10-amsterdam-chu-van-an-ha-noi"
section: "Lời giải đề thi"
author: "Đoàn Văn Tề (Sở GD&ĐT Hà Nội) giới thiệu"
issue: 377
month: "11"
year: 2008
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/377/02-loi-giai-de-thi-vao-lop-10-amsterdam-chu-van-an-ha-noi/
---

*(Đề thi đã đăng trên THTT số 375 tháng 9 năm 2008)*

### Câu 1

Điều kiện $x \ge -6$, $y \ge -6$.

Trừ theo vế hai PT của hệ đã cho ta được
$$P = \sqrt{x+19} - \sqrt{y+19} + \sqrt{x+6} - \sqrt{y+6} = (m - 2008)(y - x). \qquad (1)$$

1) Với $m = 2008$, ta có $P = 0$. $\qquad (2)$

Nếu $x > y$ thì $\sqrt{x+19} > \sqrt{y+19}$ và $\sqrt{x+6} > \sqrt{y+6}$, suy ra $P > 0$ (mâu thuẫn $(2)$).

Tương tự, nếu $x < y$ thì $P < 0$ (mâu thuẫn $(2)$).

Vậy $x = y$, thay vào PT thứ nhất của hệ (với $m = 2008$) ta được
$$\sqrt{x+19} - \sqrt{x+6} = 1 \Leftrightarrow \sqrt{x+19} = \sqrt{x+6} + 1.$$

Bình phương hai vế, rút gọn được $6 = \sqrt{x+6}$. Tìm được nghiệm của hệ đã cho $(x ; y) = (30 ; 30)$.

2) Với $m > 2008$, lập luận tương tự như trên, từ $(1)$ suy ra $x = y$. Do đó số nghiệm của hệ đã cho là số nghiệm của phương trình
$$\sqrt{x+19} - \sqrt{x+6} = (m - 2008)x. \qquad (3)$$

Từ $(3)$ suy ra $x > 0$. Giả sử $x_1 > x_2 > 0$ là hai nghiệm của PT $(3)$, khi đó ta có
$$\sqrt{x_i + 19} - \sqrt{x_i + 6} = (m - 2008)x_i, \quad i = 1, 2.$$

Trừ theo vế hai đẳng thức trên, nhân liên hợp ta được
$$(x_1 - x_2)\left(\frac{1}{\sqrt{x_1+19}+\sqrt{x_2+19}} - \frac{1}{\sqrt{x_1+6}+\sqrt{x_2+6}}\right) = (x_1 - x_2)(m - 2008)$$
$$\Rightarrow \frac{1}{\sqrt{x_1+19}+\sqrt{x_2+19}} - \frac{1}{\sqrt{x_1+6}+\sqrt{x_2+6}} = m - 2008. \qquad (4)$$

Dễ thấy vế trái của $(4)$ là một số âm, trong khi vế phải dương, mâu thuẫn.

Vậy phương trình $(3)$ có không quá một nghiệm.

### Câu 2

1) Ta có $a_n = 3(n+1)^2 + 10$ và $3(n+1)^2$ có tận cùng là $0, 2, 3, 5, 7$ hoặc $8$. Do đó $a_n$ chia $5$ dư $0, 2$ hoặc $3$. Suy ra với $a_i, a_k$ không chia hết cho $5$ và chia cho $5$ có số dư khác nhau thì $a_i + a_k \;\vdots\; 5$.

2) Với $n$ lẻ thì $a_n = 3(n+1)^2 + 10$ chia $4$ dư $2$. Mặt khác, do $a_n$ là số chính phương nên $a_n$ chia $4$ dư $0$ hoặc $1$. Vậy không tồn tại $n$ để $a_n$ là số chính phương.

### Câu 3

Đặt $t = \sqrt{1+a^2} - \sqrt{1-a^2}$, $0 \le t \le \sqrt{2}$. Bài toán trở thành tìm $b$ lớn nhất sao cho
$$-t^2 + (b - 1)t + b - 2 \le 0, \quad \forall t \in [0 ; \sqrt{2}]$$
$$\Leftrightarrow \frac{t^2 + t + 2}{t + 1} \ge b, \quad \forall t \in [0 ; \sqrt{2}]$$
$$\Leftrightarrow M = t + 1 + \frac{2}{t + 1} - 1 \ge b, \quad \forall t \in [0 ; \sqrt{2}].$$

Sử dụng BĐT Cauchy ta có $M \ge 2\sqrt{2} - 1$. Đẳng thức xảy ra khi và chỉ khi $t = \sqrt{2} - 1$.

Suy ra $M \ge b, \forall t \in [0 ; \sqrt{2}]$ khi và chỉ khi $b \le 2\sqrt{2} - 1$. Vậy giá trị lớn nhất có thể của $b$ thoả mãn bài toán là $b = 2\sqrt{2} - 1$.

### Câu 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-02-cau4.svg' | relative_url }}" alt="Hình vẽ Câu 4">
  <figcaption>Hình vẽ Câu 4</figcaption>
</figure>

1) Do $AB$ và $AC$ thứ tự là đường kính các đường tròn $(O_1)$ và $(O_2)$ suy ra tứ giác $BDEC$ là hình thang vuông. Vậy trung trực của đoạn $DE$ chính là đường trung bình của hình thang $BDEC$. Do đó đường trung trực của đoạn $DE$ luôn đi qua trung điểm của $BC$.

2) Ta có $S_{BDEC} = S_{ABC} + S_{ABD} + S_{ACE}$.

Tam giác $ABD$ có $AB$ không đổi nên $S_{ABD}$ lớn nhất $\Leftrightarrow$ đường cao hạ từ $D$ xuống $AB$ lớn nhất $\Leftrightarrow D$ là điểm chính giữa của cung $AB$. Khi đó $\widehat{BAD} = 45^\circ \Rightarrow \widehat{CAE} = 45^\circ$ (vì $\widehat{BAC} = 90^\circ$), lúc này $E$ là điểm chính giữa cung $AC$, dẫn đến $S_{AEC}$ lớn nhất.

Do đó $S_{BDEC}$ lớn nhất khi và chỉ khi $D$ là điểm chính giữa cung $AB$. Lúc này ta có
$$S_{BDEC} = S_{ABC} + S_{ABD} + S_{ACE} = \frac{1}{4}(b + c)^2.$$

3) Gọi $T$ là trung điểm của $DE$. Ta có
$$\widehat{BHD} = \widehat{BAD} \text{ (cùng chắn cung } BD), \qquad \widehat{CHE} = \widehat{CAE} \text{ (cùng chắn cung } CE).$$

Suy ra $\widehat{DHE} = \widehat{BAC} = 90^\circ$, dẫn đến $HT = TD$. Sử dụng định lí Pythagore cho các tam giác vuông ta có
$$KB^2 = TB^2 - TK^2 = TB^2 - TH^2 + HK^2 = TB^2 - TD^2 + HK^2 = BD^2 + HK^2 \quad (\text{đpcm}).$$

### Câu 5

Xét các tập con gồm không quá $2$ phần tử của $A$. Giả sử các tổng của các phần tử của mỗi tập con đó đều khác nhau. Suy ra các phần tử của $A$ đều khác $0$. Giả sử $6$ phần tử của $A$ là $a_1 < a_2 < \dots < a_6$. Khi đó $a_1 \ge 1$; $a_2 \ne a_1$ nên $a_2 \ge 2$; $a_3 \ne a_1, a_3 \ne a_2$ và $a_3 \ne a_1 + a_2$ nên $a_3 \ge 4$. Lập luận tương tự ta có $a_4 \ge 7$, $a_5 \ge 14$, $a_6 \ge 22$. Vô lí vì $a_i \in \{0 ; 1 ; 2 ; \dots ; 14\}$.

Vậy trong các tập đang xét, có ít nhất hai tập có tổng các phần tử bằng nhau. Ta có điều phải chứng minh.
