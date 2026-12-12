---
layout: thtt_article
title: "Khai thác các cách giải bài toán chứng minh bất đẳng thức"
slug: "06-khai-thac-cac-cach-giai-bai-toan-chung-minh-bat-dang-thuc"
section: "Dành cho các bạn chuẩn bị thi Đại học"
author: "Nguyễn Quốc Hải (Phòng GD–ĐT Đức Thọ – Hà Tĩnh)"
issue: 281
month: "11"
year: 2000
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/281/06-khai-thac-cac-cach-giai-bai-toan-chung-minh-bat-dang-thuc/
---

Học sinh phổ thông, nhất là học sinh chuẩn bị thi vào Đại học — được học khá đầy đủ các phương pháp chứng minh BĐT. Hơn nữa, sách tham khảo về BĐT cũng rất phong phú về phương pháp giải, sâu rộng về dạng toán. Nhưng đa số các em vẫn rất khó khăn, không tự mình biết cách suy nghĩ, suy luận để tìm ra con đường đi đến vận dụng các phương pháp đó. Học sinh nói chung rất e ngại, lúng túng, có nhiều em bỏ qua ngay khi gặp loại toán này. Đặc biệt là rất ít các em có ý định tìm tòi các phương pháp giải khác nhau, tìm ra cách giải hay, đẹp cho một bài toán chứng minh BĐT cụ thể.

Thực tế giảng dạy cho thấy: Ứng với mỗi cách suy nghĩ đúng hướng, cách phân tích hợp lí, suy luận chặt chẽ, linh hoạt có thể cho ta các cách giải khác nhau trong thời gian ngắn. Có những lời giải hay độc đáo lại được xuất phát từ những suy nghĩ bình thường, những suy luận giản đơn.

**Ví dụ 1.** *(Đề thi ĐH Quốc gia Hà Nội 2000 – khối A).* Cho $a + b + c = 0$ (1). Chứng minh rằng:
$$8^a + 8^b + 8^c \ge 2^a + 2^b + 2^c \qquad (2)$$

**Cách giải 1.** Ta biết $8^a = (2^a)^3$ và từ giả thiết (1) $\implies 2^a \cdot 2^b \cdot 2^c = 1$ nên bài toán đã cho là trường hợp riêng của bài toán sau:

> **Bài toán 1.** Cho $x, y, z$ dương và $xyz = 1$. Chứng minh rằng:
> $$x^3 + y^3 + z^3 \ge x + y + z \qquad (3)$$

*Chứng minh (3):* Ta có $x + y + z \ge 3\sqrt[3]{xyz} = 3$ (BĐT Cauchy)
$$\implies 3(x + y + z) \le (x + y + z)^2 \le 3(x^2 + y^2 + z^2) \quad \text{(BĐT Bunhiacôpski)}$$
$$\implies x + y + z \le x^2 + y^2 + z^2 \qquad (a)$$
$$\implies (x + y + z)(x^2 + y^2 + z^2) \le (x^2 + y^2 + z^2)^2 = \left[\sqrt{x}\sqrt{x^3} + \sqrt{y}\sqrt{y^3} + \sqrt{z}\sqrt{z^3}\right]^2 \le (x + y + z)(x^3 + y^3 + z^3)$$
(BĐT Bunhiacôpski)
$$\implies x^2 + y^2 + z^2 \le x^3 + y^3 + z^3 \qquad (b)$$
Từ (a) và (b) ta có (3) đúng. Sử dụng (3) với $x = 2^a$; $y = 2^b$; $z = 2^c$ ta có (2) đúng. Lời giải này có thể dành cho học sinh lớp 9, lớp 10.

Với cách chứng minh tương tự có thể mở rộng bài toán 1 thành:

- **Bài toán 2.** Cho $x, y, z$ dương và $xyz = 1$. Chứng minh rằng:
  $$x^m + y^m + z^m \ge x^n + y^n + z^n \quad \forall m, n \in \mathbb{N}^*;\; m > n.$$
- **Bài toán 3.** Cho các số $a_i$ ($i = 1, 2, \dots, k$) dương và $a_1 a_2 \dots a_k = 1$. Chứng minh rằng:
  $$a_1^m + a_2^m + \dots + a_k^m \ge a_1^n + a_2^n + \dots + a_k^n \quad \forall m, n \in \mathbb{N}^*;\; m > n.$$

**Cách giải 2.** Nếu đặt $x_1 = 2^a$; $x_2 = 2^b$; $x_3 = 2^c$ thì:
$$(2) \iff f(x_1) + f(x_2) + f(x_3) \ge 0 \quad \text{với } f(x) = x^3 - x.$$
Gợi ý cho ta suy nghĩ tới việc sử dụng bất đẳng thức JenSen.

Xét hàm số $f(x) = x^3 - x$ trên $(0; +\infty)$ có:
$$f'(x) = 3x^2 - 1; \qquad f''(x) = 6x.$$
Rõ ràng $f''(x) > 0\ \forall x \in (0; +\infty) \implies$ Đồ thị của $f(x)$ là lõm trên $(0; +\infty)$.

$f'(x) > 0\ \forall x \in [1; +\infty) \implies$ Hàm số $f(x)$ đồng biến trên $[1; +\infty)$ *(Đây là điểm chốt mà nhiều em không vượt qua được khi giải theo cách này)*. Sử dụng BĐT JenSen về hàm lõm, ta có:
$$f(x_1) + f(x_2) + f(x_3) \ge 3 f\left(\frac{x_1 + x_2 + x_3}{3}\right) \qquad (c)$$
Mà $\dfrac{x_1 + x_2 + x_3}{3} = \dfrac{2^a + 2^b + 2^c}{3} \ge 2^{(a+b+c)/3} = 1\ (d)$ (BĐT Cauchy).

Từ (c) và (d) ta có $f(x_1) + f(x_2) + f(x_3) \ge 3f(1) = 0 \implies (2)$ đúng.

**Cách giải 3.** Cũng với cách nhìn dưới quan điểm hàm số và từ giả thiết $a + b + c = 0 \implies k(a + b + c) = 0$.

Ta thấy:
$$\begin{aligned}
(2) &\iff (2^a)^3 - 2^a + (2^b)^3 - 2^b + (2^c)^3 - 2^c \ge k(a + b + c) \quad (k \text{ là 1 số thực nào đó}) \\
&\iff [(2^a)^3 - 2^a - ka] + [(2^b)^3 - 2^b - kb] + [(2^c)^3 - 2^c - kc] \ge 0.
\end{aligned}$$
Thử hỏi rằng: Liệu có số $k \in \mathbb{R}$ để $(2^x)^3 - 2^x - kx \ge 0\ \forall x \in \mathbb{R}$ hay không?

Dễ thấy dấu bằng trong (2) xảy ra khi $a = b = c = 0$ nên ta có dự đoán $\min f(x) = f(0)$:
$$f'(0) = 0 \implies 3 \cdot 8^x \ln 2 - 2^x \ln 2 - k = 0 \quad (\text{tại } x = 0) \implies k = 2\ln 2.$$
Vậy xét $f(x) = (2^x)^3 - 2^x - 2x\ln 2$ trên $\mathbb{R}$ có:
$$f'(x) = \ln 2 [2^x - 1][3 \cdot 2^{2x} - 2^x - 2]? \quad \text{(chính xác: } f'(x) = \ln 2 (3 \cdot 2^{3x} - 2^x - 2) = \ln 2 (2^x - 1)(3 \cdot 2^{2x} + 3 \cdot 2^x + 2)\text{)}.$$
$f'(x) = 0 \iff x = 0$. Xét dấu $f'(x) \implies \min f(x) = f(0) = 0 \implies f(x) \ge 0\ \forall x \in \mathbb{R}$.
$$\implies f(a) + f(b) + f(c) \ge 0 \implies (2) \text{ đúng.}$$

**Cách giải 4.** Từ $2^a = \sqrt[3]{8^a \cdot 1 \cdot 1}$ gợi cho ta ý tưởng sử dụng BĐT Cauchy. Ta có:
$$8^a + 1 + 1 \ge 3 \cdot 2^a \quad \text{(BĐT Cauchy cho 3 số)} \implies 8^a \ge 3 \cdot 2^a - 2.$$
Tương tự, ta có: $8^b \ge 3 \cdot 2^b - 2$; $8^c \ge 3 \cdot 2^c - 2$. Suy ra:
$$8^a + 8^b + 8^c \ge (2^a + 2^b + 2^c) + 2[(2^a + 2^b + 2^c) - 3] \qquad (e)$$
Rõ ràng $2^a + 2^b + 2^c \ge 3$ (BĐT Cauchy) $\implies (2^a + 2^b + 2^c) - 3 \ge 0$.
Vậy từ (e) $\implies 8^a + 8^b + 8^c \ge 2^a + 2^b + 2^c \implies (2)$ đúng.

---

**Ví dụ 2.** *(Đề thi Đại học An Ninh 2000 – khối A).* Cho $n \in \mathbb{N}$; $n \ge 3$. Chứng minh rằng:
$$n^{n+1} > (n + 1)^n \qquad (1)$$

**Cách giải 1.** Với quan điểm hàm thì ta có:
$$(1) \iff \frac{\ln n}{n} > \frac{\ln(n + 1)}{n + 1} \qquad (2)$$
Xét hàm số $f(x) = \dfrac{\ln x}{x}$ với $x \ge 3$; $x \in \mathbb{R}$. *(Lưu ý: Nếu $x \in \mathbb{N}$ thì $f(x)$ không liên tục nên không có đạo hàm).*
$$f'(x) = \frac{1 - \ln x}{x^2} \implies f'(x) < 0\ \forall x \ge 3$$
$$\implies f(x) \text{ nghịch biến trên } [3; +\infty) \implies f(n) > f(n + 1)\ \forall n \ge 3 \implies (2) \text{ đúng} \implies (1) \text{ đúng.}$$

**Cách giải 2.** Có thể chuyển (1) $\iff n^{1/n} > (n + 1)^{1/(n+1)}$ (3). Dẫn đến việc xét hàm số $f(x) = x^{1/x}$ ($x \ge 3$). Tiếp tục như cách giải 1.

**Cách giải 3.** (1) là mệnh đề về số tự nhiên nên nghĩ đến phương pháp quy nạp. Ta có:
$$(1) \iff \left(\frac{n}{n + 1}\right)^n < n \qquad (4)$$
Ta chứng minh (4) đúng với $\forall n \ge 3$:

- $n = 3$ thì (4) đúng.
- Giả sử (4) đúng với $n = k$ nghĩa là có:
$$\left(\frac{k}{k + 1}\right)^k < k \qquad (5)$$
Phải chứng minh:
$$\left(\frac{k + 1}{k + 2}\right)^{k+1} < k + 1 \qquad (6)$$
Thật vậy:
$$\left(\frac{k + 1}{k + 2}\right)^{k+1} = \left(\frac{k + 1}{k + 2}\right)^k \cdot \frac{k + 1}{k + 2} < \left(\frac{k}{k + 1}\right)^k \cdot \frac{k + 1}{k + 2} < k \cdot \frac{k + 1}{k + 2} < k + 1 \quad \left(\text{vì } \frac{k + 1}{k + 2} < \frac{k}{k + 1}?\ \text{thực tế } \frac{k+1}{k+2} < 1 \text{ và dùng } \frac{k+1}{k+2} < \dots\right).$$
$\implies (4)$ đúng $\implies (1)$ đúng $\forall n \ge 3$.

**Cách giải 4.** (1) là BĐT dạng lũy thừa nguyên, gợi cho ta suy nghĩ tới việc sử dụng BĐT Becnuli: $(1 + a)^n > 1 + na$ ($\forall n \in \mathbb{N}$; $n > 1$; $a > -1$, $a \ne 0$). Ta có:
$$(1) \iff \left(\frac{n}{n + 1}\right)^{n+1} > \frac{1}{n + 1} \qquad (7)$$
Cái khó của phương pháp này là sử dụng BĐT Becnuli ngay cho (7) thì không đạt kết quả. Ta biến đổi như sau:

Đặt $a = -\dfrac{1}{n + 1}$ ($a > -1$; $a \ne 0$) $\implies \dfrac{n}{n + 1} = 1 + a$.
$$\left(\frac{n}{n + 1}\right)^{n+1} = (1 + a)^{n-1} \left(\frac{n}{n + 1}\right)^2 > [1 + (n - 1)a] \frac{n^2}{(n + 1)^2} = \frac{2n^2}{(n + 1)^3} \quad \text{(Sử dụng BĐT Becnuli)}.$$
Ta sẽ chứng minh:
$$\frac{2n^2}{(n + 1)^3} > \frac{1}{n + 1} \qquad (8)$$
Thật vậy $(8) \iff (n - 1)^2 > 2$. Hiển nhiên với $\forall n \ge 3$.
$\implies (8)$ đúng $\implies (1)$ đúng $\forall n \ge 3$.

Chứng minh BĐT là loại toán khó đối với học sinh nói chung cũng như học sinh thi vào Đại học, nếu các em tích cực và biết học tập có phương pháp thích hợp thì không những giải được mà còn có thể giải được bởi nhiều cách hay, độc đáo. Xin chúc các em thành công.

> **ĐÍNH CHÍNH:** Trong Đề ra kì này THTT số 280 (10-2000) bài T7/280 in thiếu giả thiết *"với $0 < x < \dfrac{\pi}{n}$"*. Đề nghị bạn đọc vui lòng sửa lại. Thành thật xin lỗi tác giả và bạn đọc. — *THTT*
