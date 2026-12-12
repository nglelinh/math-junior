---
layout: thtt_article
title: "Nghiệm phức của đa thức"
slug: "04-nghiem-phuc-cua-da-thuc"
section: "Phương pháp giải toán"
author: "Phạm Ngọc Châu (GV THPT chuyên Lê Khiết, Quảng Ngãi)"
issue: 541
month: 7
year: 2022
magazine_pages: "15–19, 22"
pages: "15–19, 22"
lang: vi
permalink: /thtt/541/04-nghiem-phuc-cua-da-thuc/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/541/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Đa thức trong các đề thi học sinh giỏi thường là khá phức tạp đối với thí sinh, dùng số phức để giải toán không là sự lựa chọn của nhiều học sinh do các em không có nhiều điều kiện tiếp xúc. Bài viết này cố gắng làm nhẹ đi sự phức tạp và làm tăng điều kiện tiếp xúc cho các em qua việc xét nghiệm phức của đa thức.

Bài viết này sử dụng các kiến thức quen thuộc: định lý Bezout, định lý Viète, các kiến thức về số phức trong sách giáo khoa môn Toán lớp 12 nâng cao, ..., chỉ cần lưu ý thêm vài ý sau:

- Đa thức bậc $n$ có không quá $n$ nghiệm thực, có đúng $n$ nghiệm phức.
- Đa thức bậc lẻ luôn có nghiệm thực.
- Khi số phức $z = a + bi$ có phần ảo $b = 0$ thì mođun của $z$ chính là giá trị tuyệt đối của phần thực $a$.
- Cho hai đa thức $f(x)$ và $g(x)$ ($g(x)$ không là đa thức $0$) bất kỳ của $\mathbb{Z}(x)$ (tương ứng là $\mathbb{Q}(x), \mathbb{R}(x), \mathbb{C}(x)$) thì bao giờ cũng có hai đa thức duy nhất $q(x)$ và $r(x)$ thuộc $\mathbb{Z}(x)$ (tương ứng là $\mathbb{Q}(x), \mathbb{R}(x), \mathbb{C}(x)$) sao cho
$$f(x) = g(x) \cdot q(x) + r(x)$$
với $0 \le \deg r(x) < \deg g(x)$. Nếu $r(x) = 0$, ta nói $f(x)$ chia hết cho $g(x)$.
- Nếu $z$ là nghiệm phức của đa thức hệ số thực $f(x)$ thì $\overline{z}$ cũng là nghiệm phức của đa thức $f(x)$.
- Tích của hai số phức liên hợp là một số thực không âm.

Bài toán mở đầu là một bài khá quen trong đề thi Quốc gia của Rumani đã khá lâu.

**Bài toán 1.** Chứng minh rằng với $n \in \mathbb{N}, n \ge 2, \alpha \in \mathbb{R}$ mà $\sin\alpha \neq 0$ thì đa thức
$$P(x) = x^n\sin\alpha - x\sin n\alpha + \sin(n - 1)\alpha$$
chia hết cho đa thức $Q(x) = x^2 - 2x\cos\alpha + 1$.

Ta có cách giải quen thuộc là chứng minh quy nạp theo $n \in \mathbb{N}^*$. Xét cách giải dùng số phức sau:

**Lời giải.**
- Ta có $Q(x) = (x - x_1)(x - x_2)$ với $x_1 = \cos\alpha + i\sin\alpha$, $x_2 = \cos\alpha - i\sin\alpha$ nên ta chứng minh $x_1, x_2$ là hai nghiệm của $P(x)$.

Ta có:
$$P(x_1) = x_1^n\sin\alpha - x_1\sin n\alpha + \sin(n - 1)\alpha$$
$$= (\cos n\alpha + i\sin n\alpha)\sin\alpha - (\cos\alpha + i\sin\alpha)\sin n\alpha + (\sin n\alpha\cos\alpha - \cos n\alpha\sin\alpha) = 0.$$

- Vì $x_2 = \overline{x_1}$ nên $P(x_2) = 0$.

Vậy $P(x) \vdots Q(x)$, ta có điều phải chứng minh.

Phức tạp hơn một chút, ta có bài toán sau:

**Bài toán 2.** Chứng minh rằng nếu $n \in \mathbb{N}^*$, $n$ không chia hết cho $2$ và $3$ thì đa thức
$$P(x) = C_n^1 x^{n - 2} + C_n^2 x^{n - 3} + \dots + C_n^{n - 1}$$
chia hết cho đa thức $Q(x) = x^3 + 2x^2 + 2x + 1$.

**Lời giải.** Đa thức $Q(x) = x^3 + 2x^2 + 2x + 1$ có các nghiệm $x_1 = -1, x_2 = \dfrac{-1 + \sqrt{3}i}{2}, x_3 = \dfrac{-1 - \sqrt{3}i}{2}$ *(trong bản in ghi dấu ở $x_2, x_3$ tương ứng với $x^2+x+1=0$)* nên ta chứng minh $P(x_i) = 0, i = \overline{1; 3}$. Ta có:
$$xP(x) = C_n^1 x^{n - 1} + C_n^2 x^{n - 2} + \dots + C_n^{n - 1}x \Leftrightarrow xP(x) + x^n + 1 = (x + 1)^n$$
do đó $xP(x) = (x + 1)^n - x^n - 1$ và từ giả thiết suy ra $n$ lẻ, ta có:

- $x_1 P(x_1) = 0 - (-1)^n - 1 = -(-1) - 1 = 0 \Leftrightarrow P(x_1) = 0$.
- $x_2 P(x_2) = \left(\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i\right)^n - \left(-\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i\right)^n - 1$
$$= \left(\cos\dfrac{\pi}{3} + i\sin\dfrac{\pi}{3}\right)^n - \left(\cos\dfrac{2\pi}{3} + i\sin\dfrac{2\pi}{3}\right)^n - 1$$
$$= \left(\cos\dfrac{n\pi}{3} + i\sin\dfrac{n\pi}{3}\right) - \left(\cos\dfrac{2n\pi}{3} + i\sin\dfrac{2n\pi}{3}\right) - 1$$
$$= \left(\cos\dfrac{n\pi}{3} - \cos\dfrac{2n\pi}{3} - 1\right) + i\left(\sin\dfrac{n\pi}{3} - \sin\dfrac{2n\pi}{3}\right).$$

Vì $n$ không chia hết cho $2$, cho $3$ nên $n = 6k \pm 1, k \in \mathbb{N}^*$. Do đó:
$$\cos n\dfrac{\pi}{3} = \cos\left(\pm\dfrac{\pi}{3}\right) = \dfrac{1}{2}, \quad \cos n\dfrac{2\pi}{3} = \cos\left(\pm\dfrac{2\pi}{3}\right) = -\dfrac{1}{2},$$
$$\sin n\dfrac{\pi}{3} = \sin\left(\pm\dfrac{\pi}{3}\right) = \sin\left(\pm\dfrac{2\pi}{3}\right) = \sin\dfrac{n2\pi}{3}$$
nên $x_2 P(x_2) = \dfrac{1}{2} + \dfrac{1}{2} - 1 + 0 = 0$.

- Lại có $x_2 \neq 0$ nên $P(x_2) = 0$. Vì $x_3 = \overline{x_2}$ nên $P(x_3) = 0$.

Vậy $P(x) \vdots Q(x)$, ta có điều phải chứng minh.

Mở rộng một chút bài toán này, ta có bài toán 3:

**Bài toán 3.** Tìm số nguyên dương $n$ để đa thức
$$P(x) = -C_n^1 x^{n - 2} + C_n^2 x^{n - 3} - C_n^3 x^{n - 4} + \dots + (-1)^{n - 1} C_n^{n - 1}$$
chia hết cho đa thức $Q(x) = x^3 - 2x^2 + 2x - 1$.

**Lời giải.** Đa thức $Q(x) = (x - 1)(x^2 - x + 1)$ có các nghiệm $x_1 = 1; x_{2, 3} = \dfrac{1 \pm i\sqrt{3}}{2}$ nên ta tìm $n \in \mathbb{N}^*$ để $P(x_i) = 0, i = \overline{1; 3}$.

- Ta có $\forall x \neq 0$:
$$xP(x) = -C_n^1 x^{n - 1} + C_n^2 x^{n - 2} - C_n^3 x^{n - 3} + \dots + (-1)^{n - 1} C_n^1 x$$
$$\Leftrightarrow xP(x) + x^n + (-1)^n = C_n^0 x^n - C_n^1 x^{n - 1} + C_n^2 x^{n - 2} - C_n^3 x^{n - 3} + \dots + (-1)^{n - 1} C_n^1 x + (-1)^n C_n^n$$
$$\Leftrightarrow xP(x) = (x - 1)^n - x^n - (-1)^n.$$

Do đó:
- $x_1 P(x_1) = 0 - 1^n - (-1)^n \Leftrightarrow P(x_1) = -1 - (-1)^n$ (do $x_1 = 1$). Do đó $P(x_1) = 0 \Leftrightarrow -1 = (-1)^n \Leftrightarrow n$ lẻ. Lúc đó $xP(x) = (x - 1)^n - x^n + 1, \forall x \neq 0$.
- $x_2 P(x_2) = \left(\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i - 1\right)^n - \left(\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i\right)^n + 1 = \left(-\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i\right)^n - \left(\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i\right)^n + 1$
$$= \left(\cos\dfrac{2n\pi}{3} + i\sin\dfrac{2n\pi}{3}\right) - \left(\cos\dfrac{n\pi}{3} + i\sin\dfrac{n\pi}{3}\right) + 1$$
$$= \left(\cos\dfrac{2n\pi}{3} - \cos\dfrac{n\pi}{3} + 1\right) + i\left(\sin\dfrac{2n\pi}{3} - \sin\dfrac{n\pi}{3}\right).$$

Do đó:
$$P(x_2) = 0 \Leftrightarrow \begin{cases} \cos\dfrac{2n\pi}{3} - \cos\dfrac{n\pi}{3} + 1 = 0 \\ \sin\dfrac{2n\pi}{3} - \sin\dfrac{n\pi}{3} = 0 \end{cases} \Leftrightarrow \begin{cases} \cos\dfrac{n\pi}{3}\left(2\cos\dfrac{n\pi}{3} - 1\right) = 0 \\ \sin\dfrac{n\pi}{3}\left(2\cos\dfrac{n\pi}{3} - 1\right) = 0 \end{cases}$$
$$\Leftrightarrow 2\cos\dfrac{n\pi}{3} - 1 = 0 \Leftrightarrow \dfrac{n\pi}{3} = \pm\dfrac{\pi}{3} + k2\pi \Leftrightarrow n = 6k \pm 1,\ k \in \mathbb{Z}.$$

- Vì $x_3 = \overline{x_2}$ nên $P(x_3) = 0 \Leftrightarrow n = 6k \pm 1$.

Vậy số $n$ cần tìm là số nguyên dương chia cho $6$ dư $1$ hoặc dư $5$.

Kết hợp với dãy số, ta có bài thứ 5 (bài đầu của ngày thứ hai) VMO 2015.

**Bài toán 4.** Cho dãy đa thức $(f_n(x))$ được xác định bởi: $f_0(x) = 2; f_1(x) = 3x$;
$$f_n(x) = 3x f_{n - 1}(x) + (1 - x - 2x^2) f_{n - 2}(x),\ n \in \mathbb{N}, n \ge 2.$$
Tìm tất cả các số nguyên dương $n$ để đa thức $f_n(x)$ chia hết cho đa thức $x^3 - x^2 + x$.

Bài này ngoài cách giải đặt dãy hàm phụ và đồng dư, còn có cách giải khác, có thể nhẹ hơn, là cách dùng dãy số và số phức.

**Lời giải.**
- Xét dãy số
$$\begin{cases} u_0 = 2; u_1 = 3x; \\ u_n = 3x u_{n - 1} + (1 - x - 2x^2) u_{n - 2},\ n \in \mathbb{N}, n \ge 2 \end{cases}$$
với $x$ là tham số thực.

Ta có phương trình đặc trưng $\lambda^2 - 3x\lambda + (2x^2 + x - 1) = 0$ có hai nghiệm $\lambda_1 = x + 1$; $\lambda_2 = 2x - 1$ nên $u_n = \alpha(x + 1)^n + \beta(2x - 1)^n, n \in \mathbb{N}$.

Có $\begin{cases} u_0 = 2 = \alpha + \beta \\ u_1 = 3x = \alpha(x + 1) + \beta(2x - 1) \end{cases} \Leftrightarrow \begin{cases} \alpha = 1 \\ \beta = 1 \end{cases}$ nên $f_n(x) = (x + 1)^n + (2x - 1)^n, n \in \mathbb{N}$.

- Đặt $g(x) = x^3 - x^2 + x$ thì $g(x) = x(x^2 - x + 1)$ có ba nghiệm $x_1 = 0; x_{2, 3} = \dfrac{1 \pm i\sqrt{3}}{2}$ nên ta tìm $n \in \mathbb{N}$ để $f_n(x_1) = 0$; $f_n(x_2) = 0$ (lúc đó $f_n(x_3) = 0$ do $x_3 = \overline{x_2}$). Ta có:
  - $f_n(x_1) = 0 \Leftrightarrow 1^n + (-1)^n = 0 \Leftrightarrow n$ lẻ.
  - $f_n(x_2) = \left(\dfrac{3}{2} + \dfrac{\sqrt{3}}{2}i\right)^n + (\sqrt{3}i)^n = (\sqrt{3})^n\left(\dfrac{\sqrt{3}}{2} + \dfrac{1}{2}i\right)^n + (\sqrt{3})^n(0 + i)^n$
$$= (\sqrt{3})^n\left[\left(\cos\dfrac{\pi}{6} + i\sin\dfrac{\pi}{6}\right)^n + \left(\cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}\right)^n\right]$$
$$= (\sqrt{3})^n\left[\left(\cos\dfrac{n\pi}{6} + i\sin\dfrac{n\pi}{6}\right) + \left(\cos\dfrac{n\pi}{2} + i\sin\dfrac{n\pi}{2}\right)\right]$$
$$= (\sqrt{3})^n\left[\left(\cos\dfrac{n\pi}{6} + \cos\dfrac{n\pi}{2}\right) + i\left(\sin\dfrac{n\pi}{6} + \sin\dfrac{n\pi}{2}\right)\right]$$
$$= 2(\sqrt{3})^n\left[\left(\cos\dfrac{n\pi}{3}\cos\dfrac{n\pi}{6}\right) + i\left(\sin\dfrac{n\pi}{3}\cos\dfrac{n\pi}{6}\right)\right] = 2(\sqrt{3})^n\cos\dfrac{n\pi}{6}\left(\cos\dfrac{n\pi}{3} + i\sin\dfrac{n\pi}{3}\right).$$

Do đó $f_n(x_2) = 0 \Leftrightarrow \cos\dfrac{n\pi}{6} = 0 \Leftrightarrow \dfrac{n\pi}{6} = \dfrac{\pi}{2} + k\pi \Leftrightarrow n = 6k + 3, k \in \mathbb{N}$.

- Kết hợp với $n$ lẻ, chọn $n = 6k + 3, k \in \mathbb{N}$.

Vậy tất cả các giá trị cần tìm là $n = 6k + 3, k \in \mathbb{N}$.

Ta xét một vài dạng toán khác của đa thức sử dụng đến số phức và nghiệm phức.

**Bài toán 5.** Gọi $x_1, x_2, \dots, x_n$ là $n$ nghiệm của đa thức với hệ số thực
$$P(x) = x^n + a_1 x^{n - 1} + a_2 x^{n - 2} + \dots + a_n.$$
Chứng minh rằng
$$\prod_{i = 1}^{n}(x_i^2 + 1) = (1 - a_2 + a_4 - a_6 + \dots)^2 + (a_1 - a_3 + a_5 - a_7 + \dots)^2.$$

*Nhận xét.* Đa thức $x^2 + 1$ có hai nghiệm là $i$ và $-i$ nên $x^2 + 1 = (x - i)(x + i) = (i - x)(-i - x)$. Do đó cần viết lại $P(x)$ dưới dạng tích và thay $x$ bởi $i$ và $-i$ để xuất hiện nhân tử $x_i^2 + 1$.

**Lời giải.** Theo giả thiết, $P(x) = \prod_{i = 1}^{n}(x - x_i)$ nên
$$P(i) \cdot P(-i) = \prod_{i = 1}^{n}(i - x_i)(-i - x_i) = \prod_{i = 1}^{n}\left[-(i^2 - x_i^2)\right] = \prod_{i = 1}^{n}(x_i^2 + 1) \quad (1).$$

Lại có:
$$P(i)P(-i) = (i^n + a_1 i^{n - 1} + a_2 i^{n - 2} + \dots + a_n)\left((-i)^n + a_1(-i)^{n - 1} + a_2(-i)^{n - 2} + \dots + a_n\right)$$
và $1 = -i^2 = i^4 = -i^6 = i^8 = \dots$; $1 = -(-i)^2 = (-i)^4 = -(-i)^6 = (-i)^8 = \dots$ nên:
$$a_1 i^{n - 1} = -i^2 a_1 i^{n - 1} = -a_1 i^{n + 1}, \quad a_1(-i)^{n - 1} = -(-i)^2 a_1(-i)^{n - 1} = -a_1(-i)^{n + 1},$$
$$a_2 i^{n - 2} = -i^2 a_2 i^{n - 2} = -a_2 i^n, \quad a_2(-i)^{n - 2} = -(-i)^2 a_2(-i)^{n - 2} = -a_2(-i)^n,$$
$$a_3 i^{n - 3} = i^4 a_3 i^{n - 3} = a_3 i^{n + 1}, \quad a_3(-i)^{n - 3} = (-i)^4 a_3(-i)^{n - 3} = a_3(-i)^{n + 1},$$
$$a_4 i^{n - 4} = i^4 a_4 i^{n - 4} = a_4 i^n, \quad a_4(-i)^{n - 4} = (-i)^4 a_4(-i)^{n - 4} = a_4(-i)^n,$$
$$a_5 i^{n - 5} = -i^6 a_5 i^{n - 5} = -a_5 i^{n + 1}, \quad a_5(-i)^{n - 5} = -(-i)^6 a_5(-i)^{n - 5} = -a_5(-i)^{n + 1},$$
$$a_6 i^{n - 6} = -i^6 a_6 i^{n - 6} = -a_6 i^n, \quad a_6(-i)^{n - 6} = -(-i)^6 a_6(-i)^{n - 6} = -a_6(-i)^n, \dots$$

Do đó:
$$P(i) \cdot P(-i) = (i)^n \cdot (-i)^n [1 - a_1 i - a_2 + a_3 i + a_4 - a_5 i - a_6 + \dots] \times [1 - a_1(-i) - a_2 + a_3(-i) + a_4 - a_5(-i) - a_6 + \dots]$$
$$= [(1 - a_2 + a_4 - a_6 + \dots) - i(a_1 - a_3 + a_5 - \dots)] \times [(1 - a_2 + a_4 - a_6 + \dots) + i(a_1 - a_3 + a_5 - \dots)]$$
$$= (1 - a_2 + a_4 - a_6 + \dots)^2 - [i(a_1 - a_3 + a_5 - \dots)]^2 = (1 - a_2 + a_4 - a_6 + \dots)^2 + (a_1 - a_3 + a_5 - \dots)^2 \quad (2).$$

Từ (1) và (2) ta có điều phải chứng minh.

Bài toán tiếp theo sử dụng số phức ở khía cạnh khác: một đa thức hệ số thực nếu có nghiệm phức thật sự $z$ (không phải nghiệm thực) thì sẽ có nghiệm $\overline{z}$, do đó nó có một số chẵn nghiệm phức và tích hai nghiệm liên hợp này là một số thực dương.

**Bài toán 6 (IMO lần thứ 34).** Cho $f(x) = x^n + 5x^{n - 1} + 3\ (n \in \mathbb{N}, n > 1)$. Chứng minh rằng $f(x)$ không thể biểu diễn thành tích hai đa thức (khác hằng số) với hệ số nguyên.

**Lời giải.**
- Khi $n = 2$ thì $f(x) = x^2 + 5x + 3$ là bất khả quy trên $\mathbb{Z}(x)$.
- Khi $n \ge 3$, giả sử $f(x) = g(x) \cdot h(x)$ với $g(x); h(x) \in \mathbb{Z}(x)$ và có bậc $\ge 1$.

Vì $\deg g + \deg h = n \ge 3$ nên trong hai số $\deg g; \deg h$ có một số lớn hơn $1$. Lại có $f(0) = 3$ là số nguyên tố nên $|g(0)| = 1$ hoặc $|h(0)| = 1$. Giả sử
$$g(x) = x^k + a_1 x^{k - 1} + a_2 x^{k - 2} + \dots + a_k\ (k \in \mathbb{N}, k > 1)$$
và $|g(0)| = 1$.

Gọi $x_1; x_2; \dots; x_k$ là các nghiệm (nói chung $\in \mathbb{C}$) của $g(x)$ thì $g(x) = \prod_{i = 1}^{k}(x - x_i)$.

Vì $|g(0)| = 1$ nên $|x_1 x_2 \dots x_k| = 1\ (*)$.

Có $g(x_i) = 0$ nên $f(x_i) = 0, i = \overline{1, k}$. Do đó $x_i^{n - 1}(x_i + 5) = -3, i = \overline{1, k}$.

Nhân $k$ đẳng thức này và dùng $(*)$, ta được:
$$|(x_1 + 5)(x_2 + 5)\dots(x_k + 5)| = 3^k \quad (**).$$

Lại có $|g(-5)| = |(x_1 + 5)(x_2 + 5)\dots(x_k + 5)|$ và $3 = f(-5) = g(-5) \cdot h(-5)$ nên $|(x_1 + 5)(x_2 + 5)\dots(x_k + 5)| = 3$ hoặc $|(x_1 + 5)(x_2 + 5)\dots(x_k + 5)| = 1\ (***)$.

Vì $k > 1$ nên $3^k > 3$, từ $(**)$ và $(***)$ ta có ngay mâu thuẫn. Vậy ta có điều phải chứng minh.

Kết hợp với các kỹ thuật thường dùng trong bài toán xác định đa thức như xét nghiệm và số nghiệm, đồng nhất hai vế, ..., ta có bài toán tương đối phức tạp sau:

**Bài toán 7.** Tìm tất cả các đa thức $P(x)$ hệ số thực thỏa mãn điều kiện
$$P(x) \cdot P(x + 1) = P(x^2 + x + 1),\ \forall x \quad (1).$$

**Lời giải.**
- Nếu $P(x) = a, \forall x$ ($a$ là hằng số) thì từ (1) ta có $a^2 = a \Leftrightarrow \left[\begin{array}{l} a = 0 \\ a = 1 \end{array}\right.$. Thử lại, chọn hai đa thức $P(x) = 0, \forall x$ và $P(x) = 1, \forall x$.
- Xét $P(x)$ không là đa thức hằng.
  - Nếu $x_0$ là nghiệm thực của $P(x)$ thì $P(x_0^2 + x_0 + 1) = P(x_0) \cdot P(x_0 + 1) = 0$ nên $x_1 = x_0^2 + x_0 + 1$ là nghiệm của $P(x)$. Tương tự, $x_2 = x_1^2 + x_1 + 1$ là nghiệm của $P(x)$. Cứ thế ta có $x_{k + 1} = x_k^2 + x_k + 1, k \in \mathbb{N}$ là nghiệm của $P(x)$ và $x_{k + 1} - x_k = x_k^2 + 1 > 0$ nên $P(x)$ có vô số nghiệm (là điều vô lý). Do đó $P(x)$ không có nghiệm thực.
  - Ta được $P(x) = a_{2n} x^{2n} + a_{2n - 1} x^{2n - 1} + \dots + a_0$ ($a_{2n}, a_0 \neq 0, n \ge 1$). Thay vào (1), được:
$$(a_{2n} x^{2n} + a_{2n - 1} x^{2n - 1} + \dots + a_0)\left[a_{2n}(x + 1)^{2n} + a_{2n - 1}(x + 1)^{2n - 1} + \dots + a_0\right]$$
$$= a_{2n}(x^2 + x + 1)^{2n} + a_{2n - 1}(x^2 + x + 1)^{2n - 1} + \dots + a_0.$$

Đồng nhất hệ số của $x^{4n}$ và hệ số tự do, ta có:
$$\begin{cases} a_{2n}^2 = a_{2n} \\ a_0(a_{2n} + a_{2n - 1} + \dots + a_0) = a_{2n} + a_{2n - 1} + \dots + a_0 \end{cases} \Leftrightarrow \begin{cases} a_{2n} = 1 \\ a_0 = 1. \end{cases}$$

Gọi $x_1, x_2, \dots, x_{2n}$ là $2n$ nghiệm phức của $P(x)$ thì $x_1 x_2 \dots x_{2n} = \dfrac{(-1)^{2n} a_0}{a_{2n}} = 1$, do đó $|x_1 x_2 \dots x_{2n}| = |x_1||x_2|\dots|x_{2n}| = 1$.

Vì $x_k$ là nghiệm của $P(x)$ thì $x_k^2 + x_k + 1$ cũng là nghiệm $P(x)$ nên:
- Nếu $|x_k| > 1$ thì $|x_k^2 + x_k + 1| > |x_k| > 1$ *(từ lập luận xét nghiệm có môđun lớn nhất)*, suy ra $P(x)$ có vô số nghiệm: loại.
- Nếu $|x_k| < 1$ thì số phức $u_k$ thỏa mãn $u_k^2 + u_k + 1 = x_k$ cũng là nghiệm của $P(x)$ và ta có $|u_k| < |u_k^2 + u_k + 1| = |x_k|$, suy ra $P(x)$ có vô số nghiệm: loại.

Như vậy phải có $|x_k| = 1, k = \overline{1, 2n}$ hay $x_k = \cos\varphi_k + i\sin\varphi_k, k = \overline{1, 2n}$.

Vì $|x_k^2 + x_k + 1| = 1$ nên:
$$|(2\cos\varphi_k + 1)(\cos\varphi_k + i\sin\varphi_k)| = 1 \Leftrightarrow (2\cos\varphi_k + 1)^2(\cos^2\varphi_k + \sin^2\varphi_k) = 1$$
$$\Leftrightarrow \left[\begin{array}{l} \cos\varphi_k = 0 \\ \cos\varphi_k = -1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x_k = i \\ x_k = -i \end{array}\right.$$
*(vì $P(x)$ không có nghiệm thực nên loại $x_k = -1$)*.

Lại có $\sum_{k = 1}^{2n} x_k = \dfrac{-a_{2n - 1}}{a_{2n}} = 0$ nên $P(x) = (x^2 + 1)^n, n \ge 1$ (thỏa mãn (1)).

Vậy tất cả các đa thức cần tìm là $P(x) \equiv 0$, $P(x) \equiv 1$, $P(x) = (x^2 + 1)^n, n \ge 1$.

Để rèn luyện, các em học sinh có thể giải các bài toán sau:

## Bài tập

1. Chứng minh rằng đa thức $P(x) = (x + 1)^{4n + 2} + (x - 1)^{4n + 2}$ chia hết cho đa thức $Q(x) = x^2 + 1$ với mọi số tự nhiên $n$.
2. Tìm số nguyên dương $n$ sao cho đa thức $P(x) = x^{2n} + x^n + 1$ chia hết cho đa thức $Q(x) = x^2 + x + 1$.
3. Có tồn tại hay không số nguyên dương $n$ sao cho đa thức $P(x) = (x + 1)^{2n} + (x - 1)^{2n} - (2x)^{2n}$ chia hết cho đa thức $Q(x) = x^4 - 1$.
4. Cho dãy đa thức $(f_n(x))$ được xác định bởi
$$\begin{cases} f_0(x) = 2,\ f_1(x) = \dfrac{3x}{2} \\ f_n(x) = \dfrac{3x}{2} f_{n - 1}(x) - \dfrac{1}{2}(x^2 + x - 2) f_{n - 2}(x),\ n \ge 2. \end{cases}$$
Tìm tất cả các số nguyên dương $n$ để đa thức $f_n(x)$ chia hết cho đa thức $x^3 - 2x^2 + 4x$.
5. Cho các đa thức hệ số phức $P(x) = x^n + a_1 x^{n - 1} + a_2 x^{n - 2} + \dots + a_n$ có $n$ nghiệm $x_1, x_2, \dots, x_n$; $Q(x) = x^n + b_1 x^{n - 1} + b_2 x^{n - 2} + \dots + b_n$ có $n$ nghiệm $x_1^2, x_2^2, \dots, x_n^2$. Chứng minh rằng nếu các tổng $a_1 + a_3 + a_5 + \dots$ và $a_2 + a_4 + a_6 + \dots$ là các số thực thì tổng $b_1 + b_2 + b_3 + \dots + b_n$ cũng là số thực.
6. Cho đa thức $P(x) = (x^2 + x + 1)^{6n + 1} = \sum_{k = 0}^{12n + 2} a_k x^k, n \in \mathbb{N}$. Chứng minh rằng $\sum_{k = 0}^{2n} a_{6k} = \sum_{k = 0}^{2n} a_{6k + 2}$.

Mong là bài viết này giúp các thầy cô có thêm tài liệu cho các em đọc và làm bài tập. Những ý kiến trao đổi xin gửi về: *Phạm Ngọc Châu, giáo viên Toán Trường THPT chuyên Lê Khiết, thành phố Quảng Ngãi, tỉnh Quảng Ngãi.*
