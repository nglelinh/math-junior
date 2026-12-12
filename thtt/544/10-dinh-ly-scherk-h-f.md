---
layout: thtt_article
title: "Định lý Scherk H. F."
slug: "10-dinh-ly-scherk-h-f"
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 544
month: 10
year: 2022
magazine_pages: "39–40"
pages: "39–40"
lang: vi
permalink: /thtt/544/10-dinh-ly-scherk-h-f/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

**Định lý (Scherk H. F.).** *Đối với mỗi số tự nhiên $n$ với một sự lựa chọn thích hợp các dấu "$+$" hay "$-$" ta luôn có:*
$$p_{2n} = 1 \pm p_1 \pm p_2 \pm \ldots \pm p_{2n-2} + p_{2n-1} \quad (1)$$
*và*
$$p_{2n+1} = 1 \pm p_1 \pm p_2 \pm \ldots \pm p_{2n-1} + 2p_{2n} \quad (2)$$
*trong đó $p_i$ là ký hiệu số nguyên tố thứ $i$ trong dãy số nguyên tố ($i = 1, 2, \ldots$).*

Các công thức này đã được Scherk H. F. phát hiện năm 1830. Pillai S. S. đã chứng minh và công bố các công thức này năm 1928. Chứng minh được trình bày ở đây đã được Sierpinski W. công bố năm 1952. Một chứng minh tương tự như vậy đã được Teuffel R. công bố năm 1955.

*Chứng minh.* Ta sẽ nói rằng dãy vô hạn $q_1, q_2, \ldots$ có **tính chất P** nếu nó là một dãy các số tự nhiên tăng, gồm các số lẻ trừ phần tử đầu tiên sao cho:
$$q_1 = 2,\ q_2 = 3,\ q_3 = 5,\ q_4 = 7,\ q_5 = 11,\ q_6 = 13,\ q_7 = 17 \quad (3)$$
và
$$q_{n+1} < 2q_n \quad (4) \quad \text{đối với } n = 1, 2, \ldots$$

Theo Bổ đề Bertrand (bạn đọc tham khảo bài *Bổ đề Bertrand* của tác giả Lê Phúc Lữ trong TH&TT số 432 tháng 6 năm 2013) thì giữa hai số $p_n$ và $2p_n$ luôn có ít nhất là một số nguyên tố, từ đó ta luôn có bất đẳng thức $p_{n+1} < 2p_n$ với mọi số nguyên tố, cho nên có thể kết luận rằng dãy $q_n = p_n$ có tính chất P, vì vậy để chứng minh định lý Scherk H. F. ta chỉ cần chứng minh với một sự lựa chọn thích hợp các dấu "$+$" hay "$-$" thì các công thức $(1)$ và $(2)$ luôn có đối với mọi dãy có tính chất P là đủ.

**Bổ đề.** *Nếu $q_1, q_2, \ldots$ là dãy vô hạn có tính chất P thì đối với $n \ge 3$ mỗi số lẻ nhỏ hơn hoặc bằng $q_{2n+1}$ với một sự lựa chọn thích hợp các dấu "$+$" hay "$-$" luôn có thể biểu diễn dưới dạng:*
$$\pm q_1 \pm q_2 \pm \ldots \pm q_{2n-1} + q_{2n}.$$

*Chứng minh Bổ đề.* Do $(3)$ ta có thể kết luận rằng Bổ đề là luôn đúng với $n = 3$. Thật vậy:
$$\begin{aligned}
1 &= -q_1 + q_2 + q_3 - q_4 - q_5 + q_6; & 11 &= q_1 - q_2 - q_3 - q_4 + q_5 + q_6; \\
3 &= q_1 - q_2 - q_3 + q_4 - q_5 + q_6; & 13 &= q_1 - q_2 + q_3 + q_4 - q_5 + q_6; \\
5 &= q_1 + q_2 + q_3 - q_4 - q_5 + q_6; & 15 &= -q_1 + q_2 + q_3 + q_4 - q_5 + q_6; \\
7 &= -q_1 - q_2 - q_3 - q_4 + q_5 + q_6; & 17 &= q_1 + q_2 - q_3 - q_4 + q_5 + q_6; \\
9 &= q_1 + q_2 - q_3 + q_4 - q_5 + q_6.
\end{aligned}$$

Ta nhận xét rằng đối với $n = 2$ thì Bổ đề không còn đúng nữa bởi vì không thể có một tổ hợp các dấu "$+$" hoặc "$-$" nào để ta có đẳng thức $5 = \pm 2 \pm 3 \pm 5 + 7$.

Bây giờ ta giả thiết rằng Bổ đề là đúng đối với số tự nhiên $n \ge 3$ và giả sử $2k - 1$ là một số lẻ $\le q_{2n+3}$. Từ $(4)$ ta có $q_{2n+3} < 2q_{2n+2}$ cho nên ta luôn có $-q_{2n+2} < 2k - 1 - q_{2n+2} < q_{2n+2}$. Do đó ta có thể chọn các dấu "$+$" hay "$-$" để có $0 \le \pm (2k - 1 - q_{2n+2}) < q_{2n+2}$. Do $(4)$ ta có $q_{2n+2} < 2q_{2n+1}$ vì vậy:
$$-q_{2n+1} \le \pm (2k - 1 - q_{2n+2}) - q_{2n+1} < q_{2n+1}.$$
Cho nên ta có thể chọn các dấu "$+$" hay "$-$" để sao cho:
$$0 \le \pm \left\{ \pm (2k - 1 - q_{2n+2}) - q_{2n+1} \right\} \le q_{2n+1} \quad (5).$$
Bởi vì các số $q_{2n+1}$ và $q_{2n+2}$ đều là các số lẻ, cho nên số nằm ở giữa bất đẳng thức $(5)$ cũng phải là số tự nhiên lẻ $\le q_{2n+1}$. Do đó trên cơ sở giả thiết quy nạp Bổ đề là đúng với số $n$ chúng ta có thể kết luận rằng với một sự lựa chọn thích hợp các dấu "$+$" hay "$-$" ta luôn luôn có đẳng thức:
$$\pm \left\{ \pm (2k - 1 - q_{2n+2}) - q_{2n+1} \right\} = \pm q_1 \pm q_2 \pm \ldots \pm q_{2n-1} + q_{2n}.$$
Từ đó với một sự lựa chọn thích hợp các dấu "$+$" hay "$-$" ta nhận được:
$$2k - 1 = \pm q_1 \pm q_2 \pm \ldots \pm q_{2n} \pm q_{2n+1} + q_{2n+2}.$$
Vậy là ta đã chứng minh được rằng Bổ đề là đúng với số tự nhiên $n + 1$ và đồng thời theo phương pháp quy nạp thì Bổ đề là đúng đối với tất cả các số tự nhiên $n \ge 3$.

**Hệ quả.** *Với một sự lựa chọn thích hợp các dấu "$+$" hay "$-$" ta luôn có:*
$$q_{2n+1} = \pm q_1 \pm q_2 \pm \ldots \pm q_{2n-1} + q_{2n} \quad (6).$$

*Chứng minh Hệ quả.* Bởi vì $q_{2n+1}$ là số tự nhiên lẻ cho nên đối với $n \ge 3$ thì công thức $(6)$ được suy ra trực tiếp từ Bổ đề. Còn đối với $n = 1$ và $n = 2$ thì ta sẽ trực tiếp tính toán, do $(3)$ ta có $q_3 = q_1 + q_2$ và $q_5 = q_1 - q_2 + q_3 + q_4$.

Bây giờ ta sẽ chứng minh tính đúng đắn của các công thức $(1)$ và $(2)$.

- **Chứng minh công thức (2).** Đối với $n \ge 3$, do $(3)$ số $q_{2n+1} - q_{2n} - 1$ là số tự nhiên lẻ $\le q_{2n+1}$. Cho nên áp dụng Bổ đề với một sự lựa chọn thích hợp các dấu "$+$" hay "$-$" ta có:
  $$q_{2n+1} - q_{2n} - 1 = \pm q_1 \pm q_2 \pm \ldots \pm q_{2n-1} + q_{2n},$$
  từ đó (với $q_i = p_i,\ i = 1, 2, \ldots$) ta suy ra công thức $(2)$. Đối với $n = 1$ và $n = 2$ thì ta sẽ trực tiếp tính toán: $q_3 = 1 - q_1 + 2q_2;\ q_5 = 1 - q_1 + q_2 - q_3 + 2q_4$. Do đó công thức $(2)$ là đúng với tất cả các số tự nhiên $n$.

- **Chứng minh công thức (1).** Do $(4)$ ta có $q_{2n+2} < 2q_{2n+1}$ và ta nhận xét rằng số $q_{2n+2} - q_{2n+1} - 1$ là số tự nhiên lẻ $< q_{2n+1}$. Bây giờ áp dụng Bổ đề thì với một sự lựa chọn thích hợp các dấu "$+$" hay "$-$" ta có:
  $$q_{2n+2} - q_{2n+1} - 1 = \pm q_1 \pm q_2 \pm \ldots \pm q_{2n-1} + q_{2n}.$$
  Từ đó:
  $$q_{2n+2} = 1 \pm q_1 \pm q_2 \pm \ldots \pm q_{2n-1} + q_{2n} + q_{2n+1} \quad (7).$$
  Ngoài ra, do tính tới $(3)$ ta có:
  $$q_2 = 1 + q_1, \quad q_4 = 1 - q_1 + q_2 + q_3, \quad q_6 = 1 + q_1 - q_2 - q_3 + q_4 + q_5,$$
  nên ta đã chứng minh công thức $(7)$ đối với $n = 0, 1, 2$. Vậy công thức $(7)$ là đúng với $n = 0, 1, 2, \ldots$. Do đó (vì $q_i = p_i,\ i = 1, 2, \ldots$) công thức $(1)$ là đúng với $n = 1, 2, 3, \ldots$. Do đó Định lý Scherk H. F. đã được chứng minh xong.

---

### Bài toán đề nghị (Công thức Tallman)

Phần cuối bài viết, đề nghị bạn đọc hãy tự giải bài toán sau:

*Gọi $p_i$ là số nguyên tố thứ $i$, và gọi $P_n$ là tích của $n$ số nguyên tố đầu tiên. Chứng minh rằng nếu $N$ là số được xác định bởi biểu thức sau:*
$$N = \frac{P_n}{p_i \cdot p_j \cdots p_r} \pm p_i \cdot p_j \cdots p_r$$
*trong đó $p_i, p_j, \ldots, p_r$ là các số tùy ý trong $n$ số nguyên tố đầu tiên, chúng có thể hoàn toàn khác nhau hoặc giống nhau, thì $|N|$ là một số nguyên tố mà $1 < |N| < p_{n+1}^2$.* (Đây được gọi là **công thức Tallman**).

*Ví dụ:* $N = \dfrac{2 \cdot 3 \cdot 5 \cdot 7 \cdot 11}{2 \cdot 3 \cdot 5} \pm 2 \cdot 3 \cdot 5$ bằng $107$ hoặc $47$, cả hai số đều là các số nguyên tố. Chúc các bạn thành công!
