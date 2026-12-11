---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Bài toán cuối năm» & Xây nhà máy ở đâu?"
slug: "08-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Phạm Hoàng"
issue: 101
month: "3–4"
year: 1978
magazine_pages: "15–16"
lang: vi
permalink: /thtt/101/08-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/photos/giai-tri-toan-hoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải trí toán học">
  <figcaption>Tiêu đề chuyên mục Giải trí toán học (THTT Số 101, tr. 15)</figcaption>
</figure>

## Giải đáp bài «Bài toán cuối năm»

Đẳng thức

$$\overline{HAI} \times \overline{SAU} = \overline{MUOI} + \overline{HAI}$$

tương đương với đẳng thức

$$\overline{HAI} \times (\overline{SAU} - 1) = \overline{MUOI}.$$

Đặt $V = U - 1$ thì đẳng thức trên trở thành

$$\overline{HAI} \times \overline{SAV} = \overline{MUOI}.$$

Vì vế phải là số chỉ có $4$ chữ số nên một trong hai chữ $H$ và $S$ phải có giá trị bằng không. Theo giả thiết thì $H \ne 0$, vậy chỉ có thể:

$$\boxed{S = 0}$$

Theo giả thiết $U \le 2$, suy ra $V < 2$, vậy $V$ chỉ có thể bằng $2$ hoặc $1$ (hoặc $0$, nhưng $U \ge 1$ và $I$ không đổi). Nhưng để $V \times I$ có tận cùng bằng $I$ thì chỉ có thể $V = 1$, khi đó:

$$\boxed{U = 2}$$

Ta chuyển đẳng thức đang xét thành phép tính nhân:

$$\begin{array}{r}
H\quad A\quad I \\
\times\qquad A\quad 1 \\
\hline
H\quad A\quad I \\
A\!\cdot\! H\quad A^2\quad A\!\cdot\! I\qquad \\
\hline
M\quad 2\quad O\quad I
\end{array}$$

Nhìn vào phép tính ta thấy tích $A \cdot H$ phải nhỏ hơn $10$, vậy một trong hai chữ $A$ và $H$ phải có giá trị nhỏ hơn $3$, tức là phải bằng $1$ (vì $U = 2$ đã dùng).

Nếu $A = 1$ thì ở hàng chục:

$$A + AI = 1 + I < 10$$

(nếu bằng $10$ thì ở kết quả $O = 0$, trùng với $S$). Như vậy ở hàng trăm: $H + A^2 = H + 1$, không có giá trị thích hợp cho $H$ để $H + 1$ tận cùng bằng $2$ được (vì $H = 1$ trùng với $A$). Vậy chỉ có thể:

$$\boxed{H = 1}$$

Phép tính trở thành:

$$\begin{array}{r}
1\quad A\quad I \\
\times\qquad A\quad 1 \\
\hline
1\quad A\quad I \\
A\quad A^2\quad A\!\cdot\! I\qquad \\
\hline
M\quad 2\quad O\quad I
\end{array}$$

Ta có nhận xét là $A < 6$, vì nếu $A \ge 6$ thì phép cộng ở hàng trăm có số nhớ $\ge 4$ (chú ý con số $2$ ở kết quả), số đó cộng với $A$ ở hàng nghìn sẽ lớn hơn $9$.

- Nếu $A = 5$ thì để có con số $2$ ở kết quả hàng trăm, đòi hỏi con số nhớ ở hàng chục là $6$, không thể được đối với $A = 5$.
- Nếu $A = 4$ thì đòi hỏi con số nhớ ở hàng chục là $5$, cũng không thể được.

Vậy chỉ có thể:

$$\boxed{A = 3} \qquad \text{suy ra} \qquad \boxed{M = 4}$$

Với $A = 3$, số kết quả ở hàng trăm là $2$ nên đòi hỏi phải có nhớ $2$ ở hàng chục sang, suy ra $5 < I < 9$:

- $I = 6$ thì $O = 1$ sẽ trùng với $H$.
- $I = 7$ thì $O = 4$ sẽ trùng với $M$.

Vậy chỉ có thể:

$$\boxed{I = 8} \qquad \text{suy ra} \qquad \boxed{O = 7}$$

Thử các giá trị có thể của các chữ số vừa tìm được vào đẳng thức ban đầu:

$$138 \times 032 = 4278 + 138,$$

ta thấy đẳng thức đúng — Bài toán được giải quyết.

*Phạm Hoàng*

## Xây nhà máy ở đâu?

Một khu dân cư gồm các địa điểm $A, B, C, \dots, N, O$ và các đường giao thông nối liền các địa điểm như hình vẽ. Giả sử cần phải xây dựng một nhà máy sản xuất mì sợi tại một trong các địa điểm của khu vực để phục vụ nhân dân trong khu vực.

Toàn bộ nguyên vật liệu dùng cho nhà máy để sản xuất mì sợi lấy tại hai địa điểm $A$ và $O$ với số lượng hàng tháng tính ra tấn ghi tại các địa điểm đó ($A$: $50$ tấn, $O$: $40$ tấn).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-08-h1.svg' | relative_url }}" alt="Sơ đồ mạng giao thông gồm các địa điểm A đến O và sản lượng hàng tháng tính theo tấn">
  <figcaption>Sơ đồ các địa điểm và sản lượng hàng tháng (tính theo tấn)</figcaption>
</figure>

Mì sợi sản xuất ra được bán tại các địa điểm còn lại với số lượng hàng tháng tính ra tấn ghi ở các địa điểm này ($B: 10,\; C: 15,\; D: 10,\; E: 20,\; G: 25,\; H: 15,\; I: 5,\; K: 10,\; L: 20,\; M: 10,\; N: 10$).

Biết rằng trên mỗi đoạn đường thì chi phí vận chuyển một tấn hàng hóa bất kỳ theo chiều bất kỳ là như nhau.

Không cần biết chi phí vận chuyển một tấn hàng hóa trên từng đoạn đường, bạn có thể xác định được địa điểm nào để xây dựng nhà máy thì tổng chi phí vận chuyển hàng tháng là nhỏ nhất hay không?
