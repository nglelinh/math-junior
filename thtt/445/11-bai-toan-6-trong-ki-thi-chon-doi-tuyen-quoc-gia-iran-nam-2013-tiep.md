---
layout: thtt_article
title: "Bài toán 6 trong kì thi chọn Đội tuyển Quốc gia Iran năm 2013 (Tiếp theo kì trước)"
slug: "11-bai-toan-6-trong-ki-thi-chon-doi-tuyen-quoc-gia-iran-nam-2013-tiep"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Linh (SV K50 TCNH ĐH Ngoại Thương, Hà Nội)"
issue: 445
month: "07"
year: 2014
magazine_pages: "27–29"
pages: "27–29"
lang: vi
permalink: /thtt/445/11-bai-toan-6-trong-ki-thi-chon-doi-tuyen-quoc-gia-iran-nam-2013-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/photos/header-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

*(Tiếp theo kì trước — Số 444)*

## III. Mở rộng

**Bài toán 1.** *Cho $2n$ điểm $A_1, B_1, A_2, B_2, \dots, A_n, B_n$ ($n \ge 2$) theo thứ tự nằm trên đường thẳng $l$. Hai cung $\omega_k$ và $\gamma_k$ dựng trên dây $A_k B_k$ ($k = \overline{1, n}$) sao cho $2n$ cung cùng nằm trên một nửa mặt phẳng bờ $l$ đồng thời $\omega_k$ tiếp xúc với $\omega_{k-1}$ và $\omega_{k+1}$, $\gamma_k$ tiếp xúc với $\gamma_{k-1}$ và $\gamma_{k+1}$. Khi đó giao điểm của tiếp tuyến chung ngoài của các cặp cung $\omega_1$ và $\gamma_{2k}$, $\gamma_1$ và $\omega_{2k}$ nằm trên $l$; giao điểm của các tiếp tuyến chung ngoài của các cặp cung $\omega_1$ và $\omega_{2k+1}$, $\gamma_1$ và $\gamma_{2k+1}$ cũng nằm trên $l$ ($k = 1, 2, \dots$).*

### Chứng minh — Cách 1

Để chứng minh bài toán mở rộng trước tiên ta phát biểu một bổ đề sau.

**Bổ đề 6.** *Cho 6 điểm $A_1, B_1, A_2, B_2, A_3, B_3$ cùng nằm trên đường thẳng $l$ sao cho các đoạn thẳng $A_1B_1, A_2B_2, A_3B_3$ tách rời nhau. Hai cung $\omega_i$ và $\gamma_i$ cùng dựng trên dây $A_iB_i$ ($i = \overline{1, 3}$) sao cho 6 cung cùng nằm trên một nửa mặt phẳng bờ $l$. Kí hiệu $d_{ij}$ là tiếp tuyến chung ngoài của cặp cung $\omega_i$ và $\omega_j$, $k_{ij}$ là tiếp tuyến chung ngoài của cặp cung $\gamma_i$ và $\gamma_j$. Giả sử giao điểm của $d_{12}$ và $k_{12}$, $d_{23}$ và $k_{23}$ cùng nằm trên $l$. Khi đó giao điểm của $d_{13}$ và $k_{13}$ cũng nằm trên $l$.*

**Lời giải.** Gọi $X, Y$ lần lượt là giao của $d_{12}$ và $k_{12}$, $d_{23}$ và $k_{23}$; $Z$ là giao của $d_{13}$ và $l$. Từ $Z$ kẻ tiếp tuyến $k'_{13}$ tới $\gamma_1$ (h.9).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/iran-h9.svg' | relative_url }}" alt="Hình 9">
  <figcaption>Hình 9</figcaption>
</figure>

Áp dụng *Bổ đề 3* cho hai đường tròn $\omega_1, \gamma_1$ và hai điểm $X, Z$ suy ra tồn tại một đường tròn $C_1$ nội tiếp tứ giác tạo bởi giao điểm của 4 đường thẳng $d_{12}, k_{12}, d_{13}, k'_{13}$. Tương tự, tồn tại đường tròn $C_2$ nội tiếp tứ giác tạo bởi giao điểm của 4 đường thẳng $d_{12}, k_{12}, d_{23}, k_{23}$. Gọi $C_3$ là đường tròn nội tiếp (hoặc bàng tiếp) của tam giác tạo bởi giao điểm của các đường thẳng $d_{13}, d_{23}, k_{23}$.

Áp dụng định lí Monge–D'Alembert cho ba đường tròn $C_1, C_2, C_3$ ta có $X$ là tâm vị tự ngoài của $C_1$ và $C_2$; $Y$ là tâm vị tự ngoài của $C_2$ và $C_3$ nên tâm vị tự ngoài của $C_1$ và $C_3$ nằm trên $XY$.

Do $d_{13}$ là tiếp tuyến chung của $C_1$ và $C_3$ nên $d_{13}$ cắt $l$ tại tâm vị tự ngoài $Z$ của $C_1$ và $C_3$. Mà $k'_{13}$ tiếp xúc với $C_1$ nên $k'_{13}$ tiếp xúc với $C_3$. Từ $Z$ kẻ tiếp tuyến $k''_{13}$ tới $\gamma_3$, lại áp dụng *Bổ đề 3* cho hai đường tròn $\omega_3$ và $\gamma_3$ với hai điểm $Y, Z$ suy ra $C_3$ tiếp xúc với $k''_{13}$. Từ đó $k'_{13} \equiv k''_{13} \equiv k_{13}$. Ta có đpcm.

**Trở lại bài toán (h.10, h.11).** Kí hiệu $d_{ij}$ là tiếp tuyến chung ngoài của $\omega_i$ và $\gamma_j$, $k_{ij}$ là tiếp tuyến chung ngoài của $\gamma_i$ và $\omega_j$; $d'_{ij}$ là tiếp tuyến chung ngoài của $\omega_i$ và $\omega_j$, $k'_{ij}$ là tiếp tuyến chung ngoài của $\gamma_i$ và $\gamma_j$ ($i < j$). Gọi $X_{ij}$ là giao của $d_{ij}$ và $k_{ij}$; $X'_{ij}$ là giao của $d'_{ij}$ và $k'_{ij}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/iran-h10.svg' | relative_url }}" alt="Hình 10">
  <figcaption>Hình 10</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/iran-h11.svg' | relative_url }}" alt="Hình 11">
  <figcaption>Hình 11</figcaption>
</figure>

Theo *Bài toán Iran TST 2013* ta có $X_{12}$ và $X_{23}$ nằm trên $l$. Do đó áp dụng bổ đề 6 suy ra $X'_{13}$ nằm trên $l$. Lại có $X_{34}$ nằm trên $l$ nên lại áp dụng Bổ đề 6 suy ra $X_{14}$ nằm trên $l$. Chứng minh tương tự ta thu được $X_{1(2k)}$ và $X'_{1(2k+1)}$ nằm trên $l$.

### Cách 2 (h.12)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/iran-h12.svg' | relative_url }}" alt="Hình 12">
  <figcaption>Hình 12</figcaption>
</figure>

Theo *Cách 2 cho Bài toán Iran TST 2013* thì tồn tại một đường tròn $(O_{12})$ tiếp xúc với $\omega_1, \gamma_1, \omega_2, \gamma_2$; đường tròn $(O_{23})$ tiếp xúc với $\omega_2, \gamma_2, \omega_3, \gamma_3$. Gọi $P$ là giao của tiếp tuyến chung ngoài $ME$ của $\omega_1$ và $\omega_3$, từ $P$ lần lượt kẻ các tiếp tuyến $PN, PF$ tới $\gamma_3, \gamma_1$. Cũng theo *Cách 2 cho Bài toán Iran TST 2013* thì tồn tại đường tròn $(O_1)$ tiếp xúc với $\omega_1, \gamma_1$ lần lượt tại $E, F$; đường tròn $(O_3)$ tiếp xúc với $\omega_3, \gamma_3$ lần lượt tại $M, N$.

Theo *Bổ đề 2*, tâm vị tự ngoài của các cặp đường tròn $((O_1), (O_{12}))$; $((O_{12}), (O_{23}))$ nằm trên $l$. Do đó, theo định lí Monge–D'Alembert, tâm vị tự ngoài của $(O_1)$ và $(O_{23})$ nằm trên $l$. Cũng theo *Bổ đề 2*, tâm vị tự ngoài của $(O_{23})$ và $(O_3)$ nằm trên $l$ nên lại áp dụng định lí Monge–D'Alembert, suy ra tâm vị tự ngoài của $(O_1)$ và $(O_3)$ nằm trên $l$. Điều này có nghĩa là $P, N, F$ thẳng hàng hay giao điểm của tiếp tuyến chung ngoài của các cặp $(\omega_1, \omega_3), (\gamma_1, \gamma_3)$ nằm trên $l$. Trường hợp tổng quát được chứng minh tương tự.

---

Tuy nhiên chúng ta chưa dừng lại ở đây. Bài toán mở rộng lại đem đến một bài toán thú vị khác.

**Bài toán 2.** *Cho 6 điểm $A_1, B_1, A_2, B_2, A_3, B_3$ cùng nằm trên đường thẳng $l$ sao cho các đoạn thẳng $A_1B_1, A_2B_2, A_3B_3$ tách rời nhau. Hai cung $\omega_i$ và $\gamma_i$ cùng dựng trên dây $A_iB_i$ ($i = \overline{1, 3}$) sao cho 6 cung cùng nằm trên một nửa mặt phẳng bờ $l$. Giả sử rằng $\omega_1$ tiếp xúc với $\omega_2$, $\gamma_1$ tiếp xúc với $\gamma_2$, $\omega_3$ tiếp xúc với $\omega_2$ và $\gamma_1$, $\gamma_3$ tiếp xúc với $\gamma_2$. Khi đó $\gamma_3$ tiếp xúc với $\omega_1$.*

**Lời giải (h.13).** Kí hiệu như lời giải *Bài toán 1*. Ta có $X'_{13}$ nằm trên $l$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/iran-h13.svg' | relative_url }}" alt="Hình 13">
  <figcaption>Hình 13</figcaption>
</figure>

Gọi $\gamma'_3$ là cung qua $A_3, B_3$ và tiếp xúc với $\omega_1$. Theo *Bài toán Iran TST 2013* suy ra giao điểm của tiếp tuyến của các cặp cung $\omega_1$ và $\omega_3$; $\gamma_1$ và $\gamma'_3$ nằm trên $l$. Hay tiếp tuyến đi qua $X'_{13}$ của $\gamma_1$ tiếp xúc với $\gamma'_3$, điều này có nghĩa là $\gamma'_3 \equiv \gamma_3$. Ta có đpcm.

Dựa theo *Bài toán 1* và sử dụng cách chứng minh tương tự ở trên, ta có thể tổng quát *Bài toán 2* như sau.

**Bài toán 3.** *Chuỗi đường tròn $\omega_1, \gamma_1, \omega_2, \gamma_2, \dots, \omega_{2k}, \gamma_{2k}, \omega_{2k+1}, \gamma_{2k+1}$ được xây dựng giống như Bài toán 1. Khi đó nếu $\omega_{2k}$ tiếp xúc với $\omega_1$ thì $\gamma_{2k}$ tiếp xúc với $\gamma_1$; nếu $\omega_{2k+1}$ tiếp xúc với $\gamma_1$ thì $\gamma_{2k+1}$ tiếp xúc với $\omega_1$.*

Ngoài ra, sử dụng phép nghịch đảo phương tích bất kì với cực là điểm bất kì nằm ngoài các đường tròn và đường thẳng $l$ trên, ta có thể thu được một mô hình thú vị tương tự *Bài toán 3* với các điểm $A_1, B_1, A_2, B_2, \dots, A_{2k+1}, B_{2k+1}$ cùng nằm trên một đường tròn.

Cuối cùng, trong *Bài toán Iran TST 2013*, ta có thể nhận thấy 4 cung $\omega_1, \omega_2, \omega_3, \omega_4$ cùng tiếp xúc với một đường tròn. Ý tưởng đó giúp chúng ta nghĩ đến một mở rộng khác như sau.

**Bài toán 4.** *Cho 4 điểm $A, B, C, D$ theo thứ tự cùng nằm trên đường thẳng $l$. Hai cung $\omega_1, \omega_2$ dựng trên dây $AB$ và hai cung $\omega_3, \omega_4$ dựng trên dây $CD$ sao cho 4 cung trên cùng nằm trên một nửa mặt phẳng bờ là đường thẳng $l$ đồng thời $\omega_2$ nằm giữa $\omega_1$ và $l$; $\omega_4$ nằm giữa $\omega_3$ và $l$. Giả sử tồn tại một đường tròn tiếp xúc với 4 cung trên. Khi đó giao điểm của tiếp tuyến chung ngoài của các cặp cung $(\omega_2, \omega_4)$ và $(\omega_1, \omega_3)$ nằm trên $l$.*

Lời giải cho *Bài toán 4* được thực hiện tương tự *Cách 2* của lời giải *Bài toán Iran TST 2013*. Ta cũng có thể tổng quát cho $n$ đường tròn như sau.

**Bài toán 5.** *Cho $2n$ điểm $A_1, B_1, A_2, B_2, \dots, A_n, B_n$ ($n \ge 2$) theo thứ tự nằm trên đường thẳng $l$. Hai cung $\omega_k$ và $\gamma_k$ dựng trên dây $A_kB_k$ ($k = \overline{1, n}$) sao cho $2n$ cung cùng nằm trên một nửa mặt phẳng bờ $l$ đồng thời $\omega_k$ nằm giữa $\gamma_k$ và $l$. Với mỗi giá trị của $k$ ($k = \overline{1, n - 1}$), giả sử tồn tại một đường tròn tiếp xúc với 4 cung $\omega_k, \gamma_k, \omega_{k+1}, \gamma_{k+1}$. Khi đó giao điểm của các tiếp tuyến chung ngoài của $\omega_1$ và $\omega_n$; $\gamma_1$ và $\gamma_n$ nằm trên $l$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/iran-h14.svg' | relative_url }}" alt="Hình 14">
  <figcaption>Hình 14</figcaption>
</figure>

Đến đây tác giả xin được kết thúc bài viết. Xung quanh *Bài toán Iran TST 2013* còn rất nhiều điều thú vị, mong bạn đọc tiếp tục khám phá.
