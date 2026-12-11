---
layout: thtt_article
title: "Một vài tính chất các nghiệm của một phương trình bậc cao"
slug: "05-mot-vai-tinh-chat-cac-nghiem-cua-mot-phuong-trinh-bac-cao"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phan Huy Khải"
issue: 206
month: "8"
year: 1994
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/206/05-mot-vai-tinh-chat-cac-nghiem-cua-mot-phuong-trinh-bac-cao/
---

Bài viết này giới thiệu với các bạn một vài quy tắc để khảo sát tính chất các nghiệm của một phương trình bậc cao, từ đó trong nhiều trường hợp ta có thể áp dụng để giải nhiều bài toán cụ thể.

Phương trình bậc $n$ có dạng tổng quát

$$P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1} x + a_n = 0 \tag{1}$$

trong đó $a_0 \ne 0$. Ta kí hiệu $P'(x), P''(x)$ tương ứng là đạo hàm bậc nhất và bậc hai của $P(x)$, $P^{(i)}(x)$ là đạo hàm bậc $i$ của $P(x)$, $i = 1, 2, \dots$ (xin nhắc lại là $P^{(i)}(x) = \big(P^{(i-1)}(x)\big)'$).

Như đã biết, phương trình $(1)$ có tối đa là $n$ nghiệm thực. Để khảo sát số nghiệm, cũng như để đánh giá nghiệm của $(1)$, người ta thường dùng các định lí sau đây:

### Các định lí cơ bản

**Định lí 1:** Nếu $P(\alpha)P(\beta) < 0$, thì trong khoảng $\alpha < x < \beta$, $(1)$ có ít nhất một nghiệm.

Sự đúng đắn của định lí 1 suy ra từ chỗ vì mọi đa thức $P(x)$ đều là liên tục mà $P(\alpha)$ và $P(\beta)$ trái dấu, nên tồn tại ít nhất một giá trị $x_0$, $\alpha < x_0 < \beta$ sao cho $P(x_0) = 0$.

**Định lí 2 (định lí Rolle):** Nếu $P(\alpha) = P(\beta)$, thì tồn tại ít nhất một điểm $x_0$, $\alpha < x_0 < \beta$ sao cho $P'(x_0) = 0$.

Thật vậy, theo định lí Lagrange, ta có tồn tại $x_0$, $\alpha < x_0 < \beta$, thỏa mãn điều kiện $P(\beta) - P(\alpha) = (\beta - \alpha)P'(x_0)$. Từ đó suy ra $P'(x_0) = 0$.

**Định lí 3 (định lí Newton):** Nếu $P(x_0) \ge 0$ và $P^{(i)}(x_0) \ge 0$ với mọi $i = 1, 2, \dots, n$ thì nếu $x$ là một nghiệm bất kì của $(1)$, ta đều có $x \le x_0$.

*Chứng minh:* Ta có $P^{(n)}(x) = a_0 n! = \text{const}$, do đó từ giả thiết có $P^{(n)}(x) \ge 0$ với mọi $x$ (nói riêng với mọi $x \ge x_0$). Từ đó suy ra $P^{(n-1)}(x)$ là hàm đồng biến khi $x > x_0$, tức là $P^{(n-1)}(x) > P^{(n-1)}(x_0) \ge 0$, $\forall x > x_0$, vậy $P^{(n-2)}(x)$ lại là hàm đồng biến khi $x > x_0$. Lập luận tương tự như vậy, ta đi đến $P(x)$ là hàm đồng biến khi $x > x_0$, do đó $P(x) > P(x_0) \ge 0$. Điều đó có nghĩa là mọi $x > x_0$ đều không phải là nghiệm của $(1)$. Ta có đ.p.c.m.

Dưới đây chúng tôi đưa ra một vài ví dụ minh họa cho các định lí nêu ở trên.

### Một số ví dụ minh họa

**Ví dụ 1:** Cho phương trình

$$P(x) = x^3 - 3x^2 + (2m - 2)x + m - 3 = 0 \tag{2}$$

Tìm $m$ để $(2)$ có nghiệm $x_1, x_2, x_3$ thỏa mãn điều kiện $x_1 < -1 < x_2 < x_3$.

*Điều kiện cần.* Giả sử thỏa mãn đầu bài, khi đó theo định lí Bezu, ta có $P(x) = (x - x_1)(x - x_2)(x - x_3)$. Rõ ràng $P(x) > 0$ nếu $x_1 < x < x_2$, vì thế $P(-1) = -m - 5 > 0 \Rightarrow m < -5$.

*Điều kiện đủ.* Đảo lại giả sử $m < -5$. Khi đó ta có $P(-1) = -m - 5 > 0$. Do $P(0) = m - 3 < 0$, nên theo định lí 1, tồn tại nghiệm $x_2$ mà $-1 < x_2 < 0$. Rõ ràng tồn tại $a$ (mà $a > 0$ đủ lớn) sao cho $P(-a) < 0$, vậy tồn tại nghiệm $x_1$ mà $-a < x_1 < -1$. Lại tồn tại $b > 0$ đủ lớn mà $P(b) > 0$, do đó áp dụng định lí 1 một lần nữa suy ra tồn tại nghiệm $x_3$ mà $0 < x_3 < b$. Như vậy ta có $-a < x_1 < -1 < x_2 < 0 < x_3 < b$, tức là $x_1 < -1 < x_2 < x_3$. Tóm lại $m < -5$ là giá trị cần tìm.

**Ví dụ 2:** Cho phương trình

$$P(x) = x^5 - 5x^4 + 15x^3 - x^2 + 3x - 7 = 0 \tag{3}$$

Chứng minh rằng phương trình $(3)$ có nghiệm thực duy nhất.

Ta có:

$$\begin{aligned}
P'(x) &= 5x^4 - 20x^3 + 45x^2 - 2x + 3 \\
P''(x) &= 20x^3 - 60x^2 + 90x - 2 \\
P'''(x) &= 60x^2 - 120x + 90 \\
P^{(4)}(x) &= 120x - 120 \\
P^{(5)}(x) &= 120
\end{aligned}$$

Dễ thấy $P(1), P'(1), P''(1), P'''(1), P^{(4)}(1), P^{(5)}(1)$ đều dương. Theo định lí Newton, thì mọi $x > 1$ đều không phải là nghiệm của $(3)$.

Rõ ràng khi $x < 0$ thì $P(x) < 0$, vậy mọi $x < 0$ cũng không phải là nghiệm của $(3)$. Ta có $P(0) = -7 < 0$, $P(1) > 0$, do đó theo định lí 1, thì $(3)$ có ít nhất một nghiệm $x$ mà $0 < x < 1$. Mặt khác dễ thấy $P'(x) > 0$ khi $0 < x < 1$, nên $P(x)$ là hàm thực sự tăng trên khoảng $(0, 1)$, do đó $x$ cũng là nghiệm duy nhất của $(3)$ trên khoảng ấy. Như vậy ta đi đến điều phải chứng minh.

**Ví dụ 3:** Cho $a, b, c$ là ba số thực khác nhau. Đặt $m = \min(a, b, c)$, $M = \max(a, b, c)$. Chứng minh rằng:

$$3m < a + b + c - \sqrt{a^2 + b^2 + c^2 - ab - bc - ca} < a + b + c + \sqrt{a^2 + b^2 + c^2 - ab - bc - ca} < 3M.$$

Không giảm tổng quát có thể giả sử $a < b < c$. Xét đa thức

$$P(x) = (x - a)(x - b)(x - c).$$

Rõ ràng phương trình $P(x) = 0$ có 3 nghiệm $x_1 = a$, $x_2 = b$, $x_3 = c$. Theo định lí Rolle phương trình

$$P'(x) = 3x^2 - 2(a + b + c)x + ab + bc + ca = 0$$

có hai nghiệm $\bar{x}_1, \bar{x}_2$ mà $a < \bar{x}_1 < b < \bar{x}_2 < c$.

Từ

$$\bar{x}_1 = \frac{a + b + c - \sqrt{a^2 + b^2 + c^2 - ab - bc - ca}}{3}, \qquad \bar{x}_2 = \frac{a + b + c + \sqrt{a^2 + b^2 + c^2 - ab - bc - ca}}{3},$$

suy ra đ.p.c.m.

### Bài tập luyện tập

Để kết thúc cho bài viết, xin đưa ra một vài bài tập để các bạn luyện tập với các phương pháp vừa trình bày ở trên để khảo sát nghiệm của một phương trình bậc cao.

1. **(Định lí Budan – Fourier).** Xét phương trình $P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1} x + a_n = 0$ $(*)$ trên đoạn $[a, b]$. Giả sử $P(a)P(b) \ne 0$. Kí hiệu $v(x)$ là số lần đổi dấu trong dãy $P(x), P'(x), \dots, P^{(n)}(x)$. Chứng minh rằng nếu gọi $k$ là số nghiệm của $(*)$ trên đoạn $[a, b]$, thì $k = v(a) - v(b) - 2m$, trong đó $m$ là số tự nhiên nào đấy. (Nói cách khác $k$ có cùng tính chẵn lẻ với $v(a) - v(b)$).
2. **(Định lí Descartes).** Xét phương trình $(*)$, trong đó $a_0 a_n \ne 0$. Kí hiệu $v$ là số lần đổi dấu của dãy $a_0, a_1, \dots, a_n$. Gọi $k$ là số nghiệm dương của $(*)$, thì $k = v - 2m$, với $m$ là số tự nhiên nào đấy.
3. Chứng minh rằng phương trình $x^5 - 5x^3 + 4x - 1 = 0$ có $5$ nghiệm thực.
4. Cho hàm số $y = x^4 - 6x^2 + 4x + 6$. Chứng minh rằng hàm số đạt cực trị tại $3$ điểm $A, B, C$, và gốc tọa độ $O$ là trọng tâm của tam giác $ABC$.
