---
layout: thtt_article
title: "Các số Josèphe"
slug: "07-cac-so-josephe"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trần Văn Vuông"
issue: 203
month: 5
year: 1994
magazine_pages: "15–16"
lang: vi
permalink: /thtt/203/07-cac-so-josephe/
---

Trong giai thoại toán học «Josèphe và hai người muốn sống» ở số 193 (1993) của tạp chí *Toán học và Tuổi trẻ* có một quy tắc để xác định số thứ tự của hai người muốn sống trong một cuộc tự sát của $41$ người.

Nội dung toán học của *quy tắc Josèphe* đó như sau:

Vẽ một đường tròn rồi đánh dấu $n$ điểm trên đường tròn đó. Ghi số thứ tự của $n$ điểm này theo chiều kim đồng hồ liên tiếp từ $1$ đến $n$ bên cạnh điểm tương ứng. Xuất phát từ điểm $1$, ta đi dọc đường tròn đó theo chiều kim đồng hồ và lần lượt đếm và xóa dần các điểm đã đánh dấu. Trong khi đếm, ta chỉ dùng các số đếm $1, 2, 3$. Điểm nào tương ứng với số đếm $3$ thì bị xóa đi. Điểm tiếp sau của điểm bị xóa được đếm $1$. Cứ tiếp tục đếm và xóa dần các điểm đã đánh dấu (nhưng trước đó chưa bị xóa) như vậy cho đến khi chỉ còn lại $2$ điểm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-07-h1.svg' | relative_url }}" alt="Hình 1: Đường tròn Josèphe Jn với n điểm đánh số theo chiều kim đồng hồ">
  <figcaption>Hình 1 — Đường tròn Josèphe $J_n$</figcaption>
</figure>

Số thứ tự của hai điểm không bị xóa đó chính là số thứ tự của hai người muốn sống trong số $n$ người tham gia cuộc tự sát.

Nếu có $n$ người tham gia cuộc tự sát theo quy tắc Josèphe thì ta gọi số thứ tự của hai người muốn sống là *các số Josèphe hạng $n$* và gọi đường tròn tương ứng là $J_n$ (*đường tròn Josèphe*).

Rõ ràng các số Josèphe hạng $2$ và hạng $3$ đều là $1$ và $2$. Ta đặt $a_2 = a_3 = 1,\; b_2 = b_3 = 2$.

Giả sử $n \ge 4$ mà các số Josèphe hạng $n - 1$ đã được xác định là $a_{n-1}$ và $b_{n-1}$. Ta vẽ $J_{n-1}$ rồi vẽ $J_n$ đồng tâm với $J_{n-1}$. Nối tâm chung của hai đường tròn đó lần lượt với các điểm mang số thứ tự $1, 2, \ldots, n - 3, n - 2, n - 1$ đã đánh dấu trên $J_{n-1}$ bằng các tia tương ứng xuất phát từ tâm chung. Giao điểm của các tia này với $J_n$ được ghi số thứ tự tương ứng là $4, \ldots, n, 1, 2$. Điểm số $3$ trên $J_n$ (sẽ bị xóa theo quy tắc Josèphe) không được đặt tương ứng với điểm đã đánh dấu trên $J_{n-1}$. Có thể coi phép đặt tương ứng đó là một ánh xạ

$$f_n : (1, 2, \ldots, n - 3, n - 2, n - 1) \to (4, \ldots, n, 1, 2)$$

bảo toàn thứ tự từ bộ $n - 1$ số $(1, 2, \ldots, n - 3, n - 2, n - 1)$ lên bộ $n - 1$ số $(4, \ldots, n, 1, 2)$. Đó là một song ánh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/203/figures/fig-07-h2.svg' | relative_url }}" alt="Hình 2: Song ánh fn từ đường tròn J_{n-1} lên đường tròn đồng tâm Jn bỏ qua điểm 3">
  <figcaption>Hình 2 — Song ánh $f_n$ giữa $J_{n-1}$ và $J_n$</figcaption>
</figure>

Khi áp dụng quy tắc Josèphe để xóa dần các điểm đã đánh dấu trên $J_{n-1}$ và $J_n$, thì rõ ràng rằng điểm $x$ trên $J_{n-1}$ bị xóa khi và chỉ khi điểm $f_n(x)$ trên $J_n$ bị xóa. Do đó $f_n(a_{n-1})$ và $f_n(b_{n-1})$ là các số Josèphe hạng $n$ và ta đặt:

$$a_n = f_n(a_{n-1}), \qquad b_n = f_n(b_{n-1}).$$

Nếu $x$ là số thứ tự của điểm đã đánh dấu trên $J_{n-1}$ thì $1 \le x \le n - 1$ và:

$$\begin{aligned}
f_n(x) &= \begin{cases}
3 + x & \text{nếu } x \le n - 3, \\
1 & \text{nếu } x = n - 2, \\
2 & \text{nếu } x = n - 1
\end{cases} \\
&= \begin{cases}
1 + (2 + x) & \text{nếu } 2 + x \le n - 1 < n, \\
1 + (2 + x) - n & \text{nếu } 2 + x \ge n
\end{cases} \\
&= \begin{cases}
1 + (2 + x) - n \cdot 0 & \text{nếu } 0 < \dfrac{2 + x}{n} < 1, \\
1 + (2 + x) - n \cdot 1 & \text{nếu } 1 \le \dfrac{2 + x}{n} \le \dfrac{n + 1}{n} = 1 + \dfrac{1}{n}
\end{cases} \\
&= 1 + n \cdot \frac{2 + x}{n} - n\left[\frac{2 + x}{n}\right] = 1 + n\left\{\frac{2 + x}{n}\right\},
\end{aligned}$$

trong đó $[a]$ là phần nguyên của $a$ và $\{a\} = a - [a]$ là phần phân của $a$. Như vậy, công thức truy toán đối với Josèphe hạng $n \ge 4$ là:

$$a_n = 1 + n\left\{\frac{2 + a_{n-1}}{n}\right\}, \qquad b_n = 1 + n\left\{\frac{2 + b_{n-1}}{n}\right\}.$$

Nếu đặt $a_1 = 0$ và $b_1 = 1$ thì dễ dàng kiểm tra lại rằng công thức trên còn đúng cả với $n = 2$ và $n = 3$.

Sử dụng các công thức này, ta lập được bảng các số Josèphe từ hạng thấp lên hạng cao tương đối nhanh chóng mà không cần vẽ các đường tròn Josèphe. Trong bảng đó, ta có $a_{41} = 16$ và $b_{41} = 31$ là số thứ tự của hai người muốn sống trong cuộc tự sát của $41$ người theo quy tắc Josèphe.

Với mọi $n \ge 2$, $a_n$ và $b_n$ là hai số nguyên dương khác nhau, không vượt quá $n$ và không chia hết cho $3$.

Nếu ta thay đổi chút ít trong quy tắc Josèphe để cho các số đếm chỉ là $1$ và $2$ mà điểm số đếm $2$ bị xóa, cuối cùng chỉ giữ lại một điểm không bị xóa thì số thứ tự của điểm không bị xóa đó luôn luôn là số lẻ. Nếu gọi nó là *số tựa Josèphe hạng $n$* và kí hiệu nó là $\alpha_n$ thì $\alpha_1 = 1$ và:

$$\alpha_n = 1 + n\left\{\frac{1 + \alpha_{n-1}}{n}\right\} \quad \text{với } n \ge 2.$$

Có thể chứng minh dễ dàng rằng:

$$\alpha_n = 1 + 2\left(n - 2^{[\log_2 n]}\right) \quad \text{với } n \ge 1.$$

Nếu ta lại thay đổi một phần quy tắc Josèphe để cho các số đếm là $1, 2, 3, 4$ mà điểm có số đếm $4$ mới bị xóa, cuối cùng giữ lại $3$ điểm không bị xóa thì có thể gọi số thứ tự của các điểm đó là *các số siêu Josèphe hạng $n$* và kí hiệu chúng là $u_n, v_n, w_n$ (định nghĩa quy nạp cho các số này được làm tương tự như đối với các số $a_n, b_n$). Nếu đặt $u_2 = 0,\; v_2 = 1,\; w_2 = 2$ thì với $n \ge 3$ ta có:

$$u_n = 1 + n\left\{\frac{3 + u_{n-1}}{n}\right\}, \qquad v_n = 1 + n\left\{\frac{3 + v_{n-1}}{n}\right\}, \qquad w_n = 1 + n\left\{\frac{3 + w_{n-1}}{n}\right\}.$$

Có thể chọn $v_1 = -1$ và $w_1 = 0$ để các công thức của $v_n$ và $w_n$ còn đúng cả với $n = 2$. Nhưng không chọn được giá trị thích hợp của $u_1$ để các công thức của $u_n$ còn đúng cả với $n = 2$.

Nếu so sánh các công thức truy toán đối với các số Josèphe, tựa Josèphe, siêu Josèphe đã nêu trên thì ta thấy chúng có dạng thống nhất. Tuy vậy, ta mới chỉ tìm được công thức «đẹp» cho số tựa Josèphe hạng $n$ là:

$$\alpha_n = 1 + 2\left(n - 2^{[\log_2 n]}\right).$$

Hi vọng rằng sau này ta có thể tìm được các công thức «đẹp» tương tự cho các số Josèphe và các số siêu Josèphe.
