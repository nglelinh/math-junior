---
layout: thtt_article
title: "Suy nghĩ từ lời giải một bài toán thi vô địch Quốc tế"
slug: "06-suy-nghi-tu-loi-giai-mot-bai-toan-thi-vo-dich-quoc-te"
section: "Phương pháp giải toán"
author: "Lê Hào (Phú Yên)"
issue: 213
month: "3"
year: 1995
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/213/06-suy-nghi-tu-loi-giai-mot-bai-toan-thi-vo-dich-quoc-te/
---

Đôi lúc một vấn đề đã được giải quyết xong lại gợi ý cho ta đề ra một vấn đề hoàn toàn khác nhưng lại rất có ý nghĩa. Nếu loay hoay mãi vẫn không giải quyết được vấn đề thứ 2, các bạn thử "mô phỏng" theo những lập luận khi giải quyết vấn đề thứ nhất xem sao! Một sự "mô phỏng" có sáng tạo, có cải tiến, bổ sung có thể giúp ta đạt mục đích. Nhiều khi nhờ thế mà bạn bỗng tìm được những kết quả thú vị bất ngờ. Tôi xin nêu một trường hợp như thế.

Trong cuốn *"Tuyển tập những bài toán thi vô địch quốc tế"* có nêu một bài toán do CHLB Đức đề nghị như sau:

> **Bài toán:** Cho $a, b$ là 2 số nguyên dương sao cho $ab + 1$ chia hết $a^2 + b^2$. Chứng minh $\dfrac{a^2 + b^2}{ab + 1}$ là số chính phương.

Tác giả nêu 2 cách giải khác nhau. Cả 2 cách đều hay, làm thu hút sự chú ý của tôi. Ở đây xuất hiện vấn đề sau:

> Nếu $a, b \in \mathbb{N}$ và $a^2 + b^2 \;\vdots\; ab - 1$ thì có kết luận gì về thương $\dfrac{a^2 + b^2}{ab - 1}$?

Ta thấy:

$$1^2 + 2^2 \;\vdots\; (1 \times 2 - 1) \quad \text{và} \quad \frac{1^2 + 2^2}{1 \times 2 - 1} = 5,$$

$$1^2 + 3^2 \;\vdots\; (1 \times 3 - 1) \quad \text{và} \quad \frac{1^2 + 3^2}{1 \times 3 - 1} = 5.$$

Thử thêm vài cặp số tự nhiên nữa, tôi càng tin rằng mệnh đề sau là đúng:

### Mệnh đề 1

Nếu $a, b \in \mathbb{N}$ và $a^2 + b^2 \;\vdots\; ab - 1$ thì $\dfrac{a^2 + b^2}{ab - 1} = 5$.

Chứng minh mãi không được, tôi bỗng nhớ đến cách giải thứ hai bài toán thi vô địch Quốc tế ở trên. Cái cốt lõi của cách giải này là: từ chỗ $a^2 + b^2 \;\vdots\; ab + 1$ chỉ ra có $c, d \in \mathbb{N}$ mà $c + d < a + b$ và $\dfrac{a^2 + b^2}{ab + 1} = \dfrac{c^2 + d^2}{cd + 1}$.

Tôi nhận thấy để chứng minh mệnh đề 1 cần giải quyết điều cốt lõi tương tự: từ $a^2 + b^2 \;\vdots\; ab - 1$ chỉ ra có $c, d \in \mathbb{N}$ mà $c + d < a + b$ và $\dfrac{a^2 + b^2}{ab - 1} = \dfrac{c^2 + d^2}{cd - 1}$. Dựa theo cách giải thứ hai bài toán thi vô địch Quốc tế kể trên, có cải tiến và khắc phục một số trở ngại, cuối cùng tôi chứng minh được mệnh đề 1 như sau:

**Chứng minh:** Giả sử $a^2 + b^2 \;\vdots\; ab - 1$. Ta thấy $a \ne b$, vì nếu $a = b$ thì $2a^2 \;\vdots\; a^2 - 1$, vô lí (do $(a^2, a^2 - 1) = 1$ và $(2, a^2 - 1)$ chỉ có thể bằng $1$ hoặc $2$, mà nếu $a^2 - 1 \mid 2$ thì $a^2 \in \{2, 3\}$, vô lí). Ta có thể xem $a > b$.

Nếu $b = 1$ thì do $a^2 + 1 \;\vdots\; a - 1$ suy ra $2 \;\vdots\; a - 1$, nên $a = 2$ hoặc $a = 3$. Vậy:

$$\frac{a^2 + b^2}{ab - 1} = \frac{a^2 + 1}{a - 1} = 5.$$

Ta xét $a > b > 1$. Từ $a^2 + b^2 \;\vdots\; ab - 1$ suy ra:

$$b^2(a^2 + b^2) \;\vdots\; ab - 1 \implies b^4 + 1 \;\vdots\; ab - 1.$$

Đặt $K = \dfrac{b^4 + 1}{ab - 1} \Rightarrow Kab - K = b^4 + 1 \Rightarrow K \equiv -1 \pmod{b}$, do đó có $c \in \mathbb{N}$ để $K = bc - 1$. Ta có $b^4 + 1 = (ab - 1)(bc - 1)$, từ đó:

$$\frac{b^2(b^2 + c^2)}{bc - 1} = bc + 1 + \frac{b^4 + 1}{bc - 1} = bc + ab,$$

$$\frac{b^2(a^2 + b^2)}{ab - 1} = ab + 1 + \frac{b^4 + 1}{ab - 1} = ab + bc.$$

Do đó $\dfrac{a^2 + b^2}{ab - 1} = \dfrac{b^2 + c^2}{bc - 1}$. Cũng như trên ta có $b \ne c$. Vì $b > 1$ và $a > b$ nên $ab - 1 = b^2 + 1 + b(a - b) - 2 \ge b^2 + 1$, suy ra:

$$(b^2 + 1)^2 > b^4 + 1 = (ab - 1)(bc - 1) \ge (b^2 + 1)(bc - 1) \implies b^2 + 1 > bc - 1 \implies 2 > b(c - b).$$

Vì $b > 1$ nên $b > c$. Nếu $c > 1$ thì lập luận như trên, có $d \in \mathbb{N}$ thỏa $a > b > c > d$ để:

$$\frac{a^2 + b^2}{ab - 1} = \frac{b^2 + c^2}{bc - 1} = \frac{c^2 + d^2}{cd - 1}.$$

Cứ tiếp tục như thế, quá trình này phải chấm dứt, tức là rốt cuộc dẫn đến số $u \in \mathbb{N}$ mà $a > b > c > d > \dots > u > 1$ với:

$$\frac{a^2 + b^2}{ab - 1} = \frac{b^2 + c^2}{bc - 1} = \dots = \frac{u^2 + 1}{u - 1}.$$

Vì $u^2 + 1 \;\vdots\; u - 1$ thì như đã biết $u = 2$ hoặc $u = 3$, vậy $\dfrac{u^2 + 1}{u - 1} = 5$, nên $\dfrac{a^2 + b^2}{ab - 1} = 5$. *(Đpcm)*

Từ mệnh đề 1 ta có ngay hệ quả sau:

> **Hệ quả:** Phương trình $x^2 + y^2 - mxy + m = 0$ có nghiệm nguyên dương khi và chỉ khi $m = 5$.

---

### Mệnh đề 2 — Tìm tất cả nghiệm nguyên của $x^2 + y^2 - 5xy + 5 = 0$

Điều thú vị là từ cách chứng minh của mệnh đề 1, ta có thể chỉ ra cách tìm tất cả nghiệm nguyên của phương trình:

$$x^2 + y^2 - 5xy + 5 = 0. \qquad (A)$$

Xét hai dãy số $\{a_k\}$ và $\{b_k\}$ tăng dần:

$$\dots > a_k > \dots > a_3 > a_2 > a_1 \qquad (1)$$

$$\dots > b_k > \dots > b_3 > b_2 > b_1 \qquad (2)$$

xác định bởi công thức truy hồi:

$$a_k + a_{k+2} = 5a_{k+1} \quad (k = 1, 2, 3, \dots) \quad \text{với } a_1 = 1,\ a_2 = 2,$$

$$b_k + b_{k+2} = 5b_{k+1} \quad (k = 1, 2, 3, \dots) \quad \text{với } b_1 = 1,\ b_2 = 3.$$

**Mệnh đề 2:** Với $x_0, y_0 \in \mathbb{N}$, cặp $(x_0, y_0)$ là một nghiệm của phương trình $(A)$ khi và chỉ khi $x_0, y_0$ là hai số hạng kề nhau ở một trong hai dãy số nói trên.

**Chứng minh:**

- **($\Rightarrow$)** Giả sử $(x_0, y_0)$ là nghiệm của $(A)$, có thể xem $x_0 > y_0$. Khi đó $5 = \dfrac{x_0^2 + y_0^2}{x_0 y_0 - 1}$.
  - Nếu $y_0 = 1$ thì $x_0^2 - 5x_0 + 6 = 0$ nên $x_0 = 2$ hoặc $x_0 = 3$; do đó $(x_0, y_0)$ là hai số hạng liên tiếp đầu tiên ở một trong hai dãy số trên.
  - Nếu $y_0 > 1$, theo chứng minh mệnh đề 1, có $z_0 \in \mathbb{N}$ với $x_0 > y_0 > z_0$ để $5 = \dfrac{x_0^2 + y_0^2}{x_0 y_0 - 1} = \dfrac{y_0^2 + z_0^2}{y_0 z_0 - 1}$. Khi đó phương trình bậc hai $X^2 - 5y_0 X + 5 + y_0^2 = 0$ có hai nghiệm $x_0, z_0$. Theo định lí Viét: $x_0 + z_0 = 5y_0$.
  - Nếu $z_0 = 1$ thì $y_0 = 2$ hoặc $y_0 = 3$ nên $(x_0, y_0)$ là hai số hạng liên tiếp ở một trong hai dãy số trên.
  - Nếu $z_0 > 1$ thì cứ theo lập luận trên, có $k_0, \dots, u_0, v_0, t_0 \in \mathbb{N}$ với $x_0 > y_0 > z_0 > k_0 > \dots > u_0 > v_0 > t_0 = 1$, hai số liên tiếp là nghiệm của $(A)$ và $x_0 + z_0 = 5y_0$, $y_0 + k_0 = 5z_0$, $\dots$, $u_0 + t_0 = 5v_0$. Vì $5 = \dfrac{v_0^2 + 1}{v_0 - 1}$ nên $v_0 = 2$ hoặc $v_0 = 3$. Vậy $t_0, v_0, u_0, \dots, z_0, y_0, x_0$ tạo thành các số hạng liên tiếp của một trong hai dãy số trên.

- **($\Leftarrow$)** Nếu $(x_0, y_0)$ là hai số kề nhau của một trong hai dãy số trên, không mất tính tổng quát xem $x_0, y_0$ là hai số liên tiếp của dãy $(1)$ và $x_0 > y_0$, chẳng hạn $x_0 = a_{k+1}, y_0 = a_k$. Ta có nhận xét: nếu $a > b > c$, $a + c = 5b$ và $(b, c)$ là nghiệm của $(A)$ thì $(a, b)$ cũng là nghiệm của $(A)$. Vì $a_{k+1} > a_k > \dots > a_2 = 2 > a_1 = 1$, $a_{i+1} + a_{i-1} = 5a_i$ ($i = 2, 3, \dots, k$) và $(a_2, a_1)$ là nghiệm của $(A)$, suy ra $(a_{k+1}, a_k)$ là nghiệm của $(A)$. *(Đpcm)*

**Nhận xét:** Nếu $x_0, y_0 \in \mathbb{Z}$ và $(x_0, y_0)$ là nghiệm của $(A)$, thì rõ ràng $x_0, y_0$ không thể trái dấu. Vậy từ các nghiệm nguyên dương của $(A)$ sẽ suy ra các nghiệm nguyên còn lại bằng cách đổi dấu.

Đến đây mời các bạn tiếp tục suy nghĩ. Có thể còn nhiều điều thú vị khác chưa được khai thác hết. Trang lịch sử khoa học có nhiều phát minh quan trọng ra đời nhờ biết kế thừa, cải tiến, bổ sung những thành tựu đã có. Các bạn trẻ hãy học toán một cách chủ động, biết phát huy, kế thừa để sáng tạo — các bạn sẽ thấy toán học thật sinh động, lí thú.
