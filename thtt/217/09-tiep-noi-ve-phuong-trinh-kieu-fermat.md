---
layout: thtt_article
title: "Tiếp nối về phương trình \"kiểu\" Fermat"
slug: "09-tiep-noi-ve-phuong-trinh-kieu-fermat"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 217
month: "7"
year: 1995
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/217/09-tiep-noi-ve-phuong-trinh-kieu-fermat/
---

Phương trình kiểu Fermat:

$$x_1^n + x_2^n + \dots + x_n^n = \overline{x_1 x_2 \dots x_n} \qquad (1)$$

trong đó $x_1 > 0$ và $x_1, x_2, \dots, x_n \in \{0, 1, 2, \dots, 9\}$.

Trong bài này tôi xin trình bày với các bạn một số kết quả mới tìm được sau đây:
a) Chứng minh phương trình (1) vô nghiệm với mọi $n \ge 61$.
b) Nghiệm của phương trình (1) với $12 \le n \le 25$ tìm được bằng máy tính điện tử (MTĐT).

### A. Trước tiên ta chứng minh phương trình (1) vô nghiệm với $n \ge 61$

Từ điều kiện của phương trình (1) đương nhiên ta có:

$$0 \le x_i \le 9 \quad \forall i = 1, 2, \dots, n \qquad (2)$$

Để chứng minh a), ta khảo sát hàm số sau:

$$y = \lg x + x\lg 9 - x + 1 \qquad (x > 0) \qquad (3)$$

Tính đạo hàm bậc nhất của hàm số (3):

$$y' = \frac{1}{x\ln 10} + \lg 9 - 1 = \frac{\lg e}{x} + \lg 9 - 1$$

trong đó $e = \lim\limits_{m\to\infty}\left(1 + \dfrac{1}{m}\right)^m$.

Rõ ràng là $y$ sẽ đơn điệu giảm khi và chỉ khi đạo hàm $y' < 0$, tức là với các $x$ thỏa mãn bất phương trình sau:

$$\frac{\lg e}{x} + \lg 9 - 1 < 0 \qquad (4)$$

Giải (4) ta nhận được:

$$x > \frac{\lg e}{1 - \lg 9} \approx 9{,}491221.$$

Kết quả thu được là: hàm số (3) đơn điệu giảm với $x > 9{,}491221$. Bằng tính toán trực tiếp ta có với $x = 61$ thì giá trị $y$ của hàm số (3) là âm. Kết hợp với kết quả vừa thu được ta suy ra: với mọi $x \ge 61$ thì $y < 0$, hay với mọi $x \ge 61$ ta luôn có bất đẳng thức:

$$\lg x + x\lg 9 - x + 1 < 0 \iff \lg x + x\lg 9 < x - 1 \iff \lg(x\cdot 9^x) < x - 1 = \lg 10^{x-1} \iff x\cdot 9^x < 10^{x-1}.$$

Vậy ta có bất đẳng thức quan trọng sau:

$$n\cdot 9^n < 10^{n-1} \quad \forall n \ge 61 \qquad (5)$$

Quay lại xét phương trình (1). Giả sử với $n \ge 61$ thì $(x_1, x_2, \dots, x_n)$ là một nghiệm nào đó của phương trình (1). Do điều kiện (2) ta có:

$$\overline{x_1 x_2 \dots x_n} = x_1^n + x_2^n + \dots + x_n^n \le n\cdot 9^n.$$

Chú ý tới (5) ta suy ra:

$$\overline{x_1 x_2 \dots x_n} < 10^{n-1} \qquad (6)$$

Bởi vì $x_1 > 0$ cho nên số $\overline{x_1 x_2 \dots x_n}$ là một số tự nhiên có $n$ chữ số, vì vậy ta phải có $\overline{x_1 x_2 \dots x_n} \ge 10^{n-1}$. Điều đó mâu thuẫn với (6). Mâu thuẫn này chứng tỏ rằng với mọi $n \ge 61$ thì phương trình (1) vô nghiệm.

Vậy a) đã được chứng minh xong.

### B. Còn lại là vấn đề: "Với $n \le 60$ thì phương trình (1) có nghiệm hay không?"

Trong thời gian qua Tạp chí *Toán học và Tuổi trẻ* đã thông báo kết quả của phương trình (1) với $2 \le n \le 11$. Sau đây là các kết quả tiếp theo mà tôi mới tìm được với sự trợ giúp của MTĐT:

| $n$ | Nghiệm $\overline{x_1 x_2 \dots x_n}$ |
| --- | --- |
| $12, 13$ | Vô nghiệm |
| $14$ | $28.116.440.335.967$ |
| $15$ | Vô nghiệm |
| $16$ | $4.338.281.769.391.370$; $4.338.281.769.391.371$ |
| $17$ | $35.875.699.062.250.035$; $35.641.594.208.964.132$; $21.897.142.587.612.075$ |
| $18$ | Vô nghiệm |
| $19$ | $4.498.128.791.164.624.869$; $3.289.582.984.443.187.032$; $1.517.841.543.307.505.039$ |
| $20$ | $63.105.425.988.599.693.916$ |
| $21$ | $499.177.399.146.038.697.307$; $128.468.643.043.731.391.252$ |
| $22$ | Vô nghiệm |
| $23$ | $35.452.590.104.031.691.935.943$; $28.361.281.321.319.229.463.398$; $27.907.865.009.977.052.567.814$; $27.879.694.893.054.074.471.405$; $21.887.696.841.122.916.288.858$ |
| $24$ | $239.313.664.430.041.569.350.093$; $188.451.485.447.897.896.036.875$; $174.088.005.938.065.293.023.722$ |
| $25$ | $4.422.095.118.095.899.619.457.938$ |

Còn với $26 \le n \le 60$ thì tôi đã có chương trình để có thể xác định được (1) có nghiệm hay không, nhưng vấn đề là… thời gian chạy máy khá lâu! Mong bạn đọc tiếp sức.

### C. Tổng quát hóa bài toán (1)

Bài toán về phương trình kiểu Fermat (1) sẽ còn lí thú hơn nhiều nếu ta thay đổi quan niệm các ẩn số $x_i$ ($i = 1, 2, \dots, n$) không chỉ là các chữ số $0, 1, 2, \dots, 9$ mà chúng là các số tự nhiên có $m$ chữ số ($m \ge 1$). Chẳng hạn với $n = 2$ thì có thể chứng minh được rằng (việc chứng minh hoàn toàn sơ cấp, nhưng dài dòng) tồn tại vô số số tự nhiên $m$ để phương trình (1) là có nghiệm. Với $n = 3$ và $m = 2$ chẳng hạn, MTĐT đã xác định được nghiệm sau đây:

$$44^3 + 46^3 + 64^3 = 444664.$$

Vấn đề lí thú này tôi sẽ trở lại với các bạn trong một bài báo sau. Rất mong nhận được kết quả của bạn đọc về bài toán (1) và bài toán tổng quát hóa của nó.

> **Lời tòa soạn.** Sau bài *"Trao đổi về bài toán phương trình kiểu FERMAT"* của các bạn Trần Đỗ Hùng – Lê Sỹ Quang đăng trên số 6 (204)/1994, tòa soạn đã nhận được các bài của các bạn Vũ Thị Thu Hạnh (ĐH Y Dược TP HCM), Bùi Thế Duy (ĐHTH Hà Nội — gửi nghiệm từ $n = 12$ đến $n = 16$ cùng chương trình PASCAL) và Trần Đăng Viễn (PTTH Lê Quý Đôn, Khánh Hòa — gửi nghiệm từ $n = 12$ đến $n = 17$).
