---
layout: thtt_article
title: "Từ một bất đẳng thức tích phân..."
slug: "06-tu-mot-bat-dang-thuc-tich-phan"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Ngô Thành Long (Hà Nội)"
issue: 212
month: "2"
year: 1995
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/212/06-tu-mot-bat-dang-thuc-tich-phan/
---

Tích phân và nguyên hàm là một phần mới của chương trình CCGD. Vì thế để giúp thêm các bạn phần nào khi học vấn đề này, tôi xin trình bày những tìm tòi của tôi khi còn học phổ thông từ một bài toán tuyển sinh.

Trước hết tôi nêu lại một số kiến thức cần sử dụng:
1. Định nghĩa tích phân (sách Giải tích 12).
2. Nếu $f$ và $\varphi$ là 2 hàm liên tục, xác định trên $[a, b]$ và $f(x) \le \varphi(x)$ thì:
   $$\int_a^b f(x)\,dx \le \int_a^b \varphi(x)\,dx. \tag{1}$$
3. Nếu $f$ là hàm liên tục, xác định trên $[a, b]$ và $m \le f(x) \le M$ thì:
   $$m(b - a) \le \int_a^b f(x)\,dx \le M(b - a). \tag{2}$$
   *(Bạn đọc tự chứng minh 2 tính chất này.)*

### Bài toán xuất phát

Chứng minh rằng nếu $f$ và $\varphi$ là 2 hàm liên tục, xác định trên $[a, b]$ thì:
$$\int_a^b f^2(x)\,dx \cdot \int_a^b \varphi^2(x)\,dx \ge \left(\int_a^b f(x)\varphi(x)\,dx\right)^2. \tag{3}$$
*(Câu IVa – Đề 106 – Đề thi tuyển sinh)*

Việc chứng minh bất đẳng thức này không khó, cái xuất phát của bất đẳng thức này là một bất đẳng thức đại số: **Bu-nhi-a-cốp-xki**.

Cho $2n$ số $a_i, b_i$ ($i = \overline{1, n}$), ta có:
$$(a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2) \ge (a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2. \tag{4}$$
Dấu bằng xảy ra khi $a_1 : b_1 = a_2 : b_2 = \dots = a_n : b_n$.

Trong đoạn $[a, b]$ chia làm $n$ đoạn nhỏ bằng nhau bởi các điểm chia $a = x_0 < x_1 < \dots < x_{n-1} < x_n = b$ và chọn $\xi_i \in [x_{i-1}, x_i]$ ($i = \overline{1, n}$), ta có $\Delta x_i = x_i - x_{i-1} = \dfrac{b - a}{n}$ (với $i = \overline{1, n}$). Khi đó:
$$\int_a^b f^2(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f^2(\xi_i)\frac{b-a}{n}, \qquad \int_a^b \varphi^2(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} \varphi^2(\xi_i)\frac{b-a}{n},$$
$$\text{và } \int_a^b f(x)\varphi(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(\xi_i)\varphi(\xi_i)\frac{b-a}{n}.$$

Vì thế $(3)$ trở thành:
$$\lim_{n \to \infty} \sum_{i=1}^{n} f^2(\xi_i)\frac{b-a}{n} \cdot \lim_{n \to \infty} \sum_{i=1}^{n} \varphi^2(\xi_i)\frac{b-a}{n} \ge \left(\lim_{n \to \infty} \sum_{i=1}^{n} f(\xi_i)\varphi(\xi_i)\frac{b-a}{n}\right)^2. \tag{5}$$

Từ $(4)$, nếu thay $a_i = f(\xi_i)$, $b_i = \varphi(\xi_i)$ ta có:
$$\sum_{i=1}^{n} f^2(\xi_i) \cdot \sum_{i=1}^{n} \varphi^2(\xi_i) \ge \left(\sum_{i=1}^{n} f(\xi_i)\varphi(\xi_i)\right)^2. \tag{6}$$

Từ $(6)$ ta dễ dàng có ngay $(5)$. Dấu bằng xảy ra khi $f(\xi_1) : \varphi(\xi_1) = f(\xi_2) : \varphi(\xi_2) = \dots = f(\xi_n) : \varphi(\xi_n)$ hay $f(x) = c\varphi(x)$ ($c$ là hằng số). Vậy bài toán được chứng minh.

### Mở rộng từ bất đẳng thức Bu-nhi-a-cốp-xki

Bây giờ từ bài toán ban đầu, nếu thêm giả thiết $f, \varphi : [a, b] \to [0, 1]$ thì $f^2(x) \le f(x)$ và $\varphi^2(x) \le \varphi(x)$, nên ta có $\int_a^b f^2(x)\,dx \le \int_a^b f(x)\,dx$ và $\int_a^b \varphi^2(x)\,dx \le \int_a^b \varphi(x)\,dx$. Vì thế ta có ngay:

**Bài toán 1:** Chứng minh rằng nếu $f$ và $\varphi$ là 2 hàm liên tục trên $[a, b]$ và $f : [a, b] \to [0, 1]$, $\varphi : [a, b] \to [0, 1]$ thì:
$$\int_a^b f(x)\,dx \cdot \int_a^b \varphi(x)\,dx \ge \left(\int_a^b f(x)\varphi(x)\,dx\right)^2. \tag{7}$$

**Bài toán 2:** Cho $f$ và $\varphi$ là 2 hàm liên tục trên $[0, 1]$ và $f : [0, 1] \to [0, 1]$, $\varphi : [0, 1] \to [0, 1]$. Chứng minh rằng:
$$\int_0^1 f(x)\,dx \cdot \int_0^1 \varphi(x)\,dx \ge \left(\int_0^1 f(x)\varphi(x)\,dx\right)^2. \tag{8}$$
*(Câu Va – Đề 102 – Đề thi tuyển sinh)*

Từ bất đẳng thức Bu-nhi-a-cốp-xki mở rộng (bất đẳng thức Hölder): cho $m$ dãy số $a_i, b_i, \dots, f_i$ ($i = \overline{1, n}$) không âm, ta có:
$$(a_1^m + a_2^m + \dots + a_n^m)(b_1^m + b_2^m + \dots + b_n^m)\cdots(f_1^m + f_2^m + \dots + f_n^m) \ge (a_1 b_1 \cdots f_1 + a_2 b_2 \cdots f_2 + \dots + a_n b_n \cdots f_n)^m, \tag{9}$$
ta cũng có bất đẳng thức tích phân tương ứng mở rộng:

**Bài toán 3:** Cho $f, \varphi, \dots, h$ là $m$ hàm số liên tục trên $[a, b]$ nhận giá trị không âm ($f, \varphi, \dots, h : [a, b] \to \mathbb{R}^+$). Chứng minh rằng:
$$\int_a^b f^m(x)\,dx \cdot \int_a^b \varphi^m(x)\,dx \cdots \int_a^b h^m(x)\,dx \ge \left(\int_a^b f(x)\varphi(x)\cdots h(x)\,dx\right)^m. \tag{10}$$

**Bài toán 4:** Cho $f, \varphi, \dots, h$ là $m$ hàm số liên tục trên $[0, 1]$ và $f, \varphi, \dots, h : [0, 1] \to [0, 1]$. Chứng minh rằng:
$$\int_0^1 f(x)\,dx \cdot \int_0^1 \varphi(x)\,dx \cdots \int_0^1 h(x)\,dx \ge \left(\int_0^1 f(x)\varphi(x)\cdots h(x)\,dx\right)^m. \tag{11}$$

### Từ bất đẳng thức Trê-bư-sép (Chebyshev)

Những bài toán trên đều có nguồn gốc từ bất đẳng thức Bu-nhi-a-cốp-xki; bây giờ từ một bất đẳng thức khác như **Trê-bư-sép** ta sẽ tìm các bài toán tương tự. Bất đẳng thức Trê-bư-sép phát biểu:

Cho 2 dãy số $a_1 \le a_2 \le \dots \le a_n$ và $b_1 \le b_2 \le \dots \le b_n$ (đơn điệu cùng chiều) thì:
$$\frac{a_1 + a_2 + \dots + a_n}{n} \cdot \frac{b_1 + b_2 + \dots + b_n}{n} \le \frac{a_1 b_1 + a_2 b_2 + \dots + a_n b_n}{n}. \tag{12}$$

Nếu ta thay $a_i = f(\xi_i)$ và $b_i = \varphi(\xi_i)$ (với $i = \overline{1, n}$) ta có:
$$\frac{1}{n}\sum_{i=1}^{n} f(\xi_i) \cdot \frac{1}{n}\sum_{i=1}^{n} \varphi(\xi_i) \le \frac{1}{n}\sum_{i=1}^{n} f(\xi_i)\varphi(\xi_i)$$
hay:
$$\frac{b-a}{n}\sum_{i=1}^{n} f(\xi_i) \cdot \frac{b-a}{n}\sum_{i=1}^{n} \varphi(\xi_i) \le (b-a)\sum_{i=1}^{n} f(\xi_i)\varphi(\xi_i)\frac{b-a}{n}.$$

Lấy giới hạn khi $n \to \infty$ ta có:
$$\int_a^b f(x)\,dx \cdot \int_a^b \varphi(x)\,dx \le (b - a)\int_a^b f(x)\varphi(x)\,dx. \tag{13}$$

Vậy ta có:

**Bài toán 5:** Cho $f$ và $\varphi$ là 2 hàm liên tục, xác định, cùng tính đơn điệu trên $[a, b]$. Chứng minh rằng:
$$\int_a^b f(x)\,dx \cdot \int_a^b \varphi(x)\,dx \le (b - a)\int_a^b f(x)\varphi(x)\,dx.$$

Từ bài toán 5 và $(2)$ ta có: nếu $m_1 \le f(x)$ thì $m_1(b - a) \le \int_a^b f(x)\,dx$. Nên ta có:

**Bài toán 6:** Cho $f$ và $\varphi$ là 2 hàm liên tục, xác định và cùng tính đơn điệu trên $[a, b]$, thỏa mãn $m_1 \le f(x)$ và $m_2 \le \varphi(x)$. Chứng minh rằng:
a) $m_1 \displaystyle\int_a^b \varphi(x)\,dx \le \int_a^b f(x)\varphi(x)\,dx$, \qquad $(14)$
b) $m_2 \displaystyle\int_a^b f(x)\,dx \le \int_a^b f(x)\varphi(x)\,dx$. \qquad $(15)$

Tương tự từ bài toán 5 ta có bài toán như sau:

**Bài toán 7:** Cho $f$ và $\varphi$ là 2 hàm số liên tục, xác định, cùng tính đơn điệu trên $[0, 1]$. Chứng minh rằng:
$$\int_0^1 f(x)\,dx \cdot \int_0^1 \varphi(x)\,dx \le \int_0^1 f(x)\varphi(x)\,dx. \tag{16}$$

Nếu $f, \varphi : [0, 1] \to [0, 1]$ thì $\int_0^1 f(x)\,dx \ge \int_0^1 f^2(x)\,dx$ và $\int_0^1 \varphi(x)\,dx \ge \int_0^1 \varphi^2(x)\,dx$, nên ta có:

**Bài toán 8:** Cho $f$ và $\varphi$ là 2 hàm số liên tục, cùng tính đơn điệu trên $[0, 1]$ và $f : [0, 1] \to [0, 1]$, $\varphi : [0, 1] \to [0, 1]$. Chứng minh rằng:
$$\int_0^1 f^2(x)\,dx \cdot \int_0^1 \varphi^2(x)\,dx \le \int_0^1 f(x)\varphi(x)\,dx. \tag{17}$$

Ở bài toán 5 và 8, nếu $f$ và $\varphi$ là 2 hàm trái tính đơn điệu thì dấu bất đẳng thức đổi chiều.

Bằng phương pháp đó ta có thể tìm được nhiều bất đẳng thức tích phân khác từ bất đẳng thức đại số. Rất mong các bạn tiếp tục tìm kiếm. Chúc các bạn thành công!
