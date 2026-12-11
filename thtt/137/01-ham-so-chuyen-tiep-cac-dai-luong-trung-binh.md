---
layout: thtt_article
title: "Hàm số chuyển tiếp các đại lượng trung bình"
slug: "01-ham-so-chuyen-tiep-cac-dai-luong-trung-binh"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Văn Mậu"
issue: 137
month: "5–6"
year: 1984
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/137/01-ham-so-chuyen-tiep-cac-dai-luong-trung-binh/
---

*LTS. Bạn đọc đã quen nhiều với việc giải các phương trình và bất phương trình, trong đó đại lượng phải tìm là các biến số. Bây giờ mời các bạn làm quen với việc giải các phương trình mà cái phải tìm lại là các hàm số. Nói cách khác là chúng ta làm quen với việc giải các «phương trình hàm».*

Đối với cặp số dương $a, b$ ta có thể thành lập được rất nhiều các đại lượng trung bình. Đặc điểm chung là chúng đều thuộc đoạn $[\min(a,b),\, \max(a,b)]$. Các dạng đơn giản hơn cả là các giá trị trung bình cộng, trung bình nhân, trung bình điều hòa, trung bình bậc hai... mà ta thường gặp trong chương trình toán phổ thông trung học. Ta có thể sắp xếp chúng theo một trật tự nhất định:

$$\min(a, b) \le \frac{2ab}{a+b} \le \sqrt{ab} \le \frac{a+b}{2} \le \sqrt{\frac{a^2 + b^2}{2}} \le \max(a, b) \tag{1}$$

(bạn đọc có thể tự kiểm tra dễ dàng các bất đẳng thức này).

Hãy lấy hai đại lượng trung bình nhân và cộng làm ví dụ. Từ $(1)$ ta nhận thấy ngay rằng bất phương trình hàm

$$f(\sqrt{xy}) \le f\!\left(\frac{x+y}{2}\right); \quad x, y \ge 0 \tag{2}$$

sẽ nhận mọi hàm $f(x)$ đồng biến trong khoảng $[0, \infty)$ làm nghiệm của nó; trong khi đó, phương trình hàm tương tự

$$f(\sqrt{xy}) = f\!\left(\frac{x+y}{2}\right); \quad x, y \ge 0 \tag{3}$$

chỉ có một nghiệm $f(x)$ là một hằng số tùy ý. Bởi lẽ đó, các dạng bất phương trình hàm và phương trình hàm $(2)$ – $(3)$ được xem là các bài toán «quá dễ», và rất ít người chú ý tới. Tuy vậy, vấn đề sẽ không đơn giản nếu ta thay các bài toán $(2)$ – $(3)$ bằng bài toán sau đây: Những lớp hàm số nào sẽ thực hiện phép chuyển tiếp một đại lượng trung bình của đối số sang một đại lượng trung bình của hàm số. Ví dụ, xác định hàm số $f(x)$ thỏa mãn điều kiện

$$f(\sqrt{xy}) = \frac{f(x) + f(y)}{2}; \quad x, y \ge 0. \tag{4}$$

Các bài toán tương tự như bài toán $(4)$ đã được nhiều người chú ý từ lâu, bởi lẽ chúng liên quan chặt chẽ đến việc chuyển tiếp các cấp số và các dãy số. Thật vậy, nếu hàm số $f(x)$ thỏa mãn $(4)$ thì $f(x)$ sẽ chuyển cấp số nhân

$$a_1,\, a_2,\, \dots ; \quad a_j > 0$$

thành một cấp số cộng

$$f(a_1),\, f(a_2),\, \dots$$

Đối với các bài toán khác, ta cũng có các «tình trạng» tương tự.

Ta có thể chia các bài toán về chuyển tiếp các đại lượng trung bình thành hai nhóm. Một nhóm gồm tất cả các bài toán chuyển tiếp của một dạng trung bình. Nhóm còn lại gồm các bài toán chuyển tiếp của hai dạng trung bình khác nhau.

## Nhóm I

**Bài toán 1:** Xác định các hàm số $f(x)$ liên tục với mọi $x$, sao cho:

$$f\!\left(\frac{x+y}{2}\right) = \frac{f(x) + f(y)}{2} \quad \text{với mọi } x, y.$$

**Bài toán 2:** Xác định các hàm số $f(x)$ liên tục với $x \ge 0$, sao cho:

$$f(\sqrt{xy}) = \sqrt{f(x)f(y)}; \quad x, y \ge 0.$$

**Bài toán 3:** Xác định các hàm số $f(x)$ liên tục với $x \ne 0$, sao cho:

$$f\!\left(\frac{2xy}{x+y}\right) = \frac{2f(x)f(y)}{f(x) + f(y)}; \quad x, y \ne 0.$$

## Nhóm II

**Bài toán 4:** Xác định các hàm số $f(x)$ liên tục với mọi $x$, sao cho:

$$f\!\left(\frac{x+y}{2}\right) = \frac{2f(x)f(y)}{f(x) + f(y)}.$$

**Bài toán 5:** Xác định $f(x)$ liên tục với mọi $x$, sao cho:

$$f\!\left(\frac{x+y}{2}\right) = \sqrt{f(x)f(y)}.$$

**Bài toán 6:** Xác định $f(x)$ liên tục với $x \ne 0$, sao cho:

$$f\!\left(\frac{2xy}{x+y}\right) = \sqrt{f(x)f(y)}.$$

Danh mục các bài toán trong các nhóm I và II còn nhiều nữa. Bạn đọc dễ dàng tự đặt và giải đối với các dạng chuyển tiếp khác (xem phần bài tập áp dụng). Nhận xét rằng, các bài toán 1–6 có lời giải rất ngắn gọn nếu ta đòi hỏi các hàm số $f(x)$ là những hàm số có đạo hàm (hàm khả vi). Ở đây, sẽ trình bày vắn tắt một phương pháp sơ cấp chỉ dựa trên tính chất liên tục của nghiệm $f(x)$.

### Cách giải bài toán 1

Đặt $f(0) = a$; $f(1) = b$. Khi đó, cho $x = 0, y = 2$ ta được $f(2) = 2f(1) - f(0) = 2b - a$. Cho $x = 1, y = 3$ thì được $f(3) = 2f(2) - f(1) = 3b - 2a$.

Bằng phương pháp quy nạp toán học, ta thu được

$$f(n) = nb - (n-1)a = n(b-a) + a. \tag{5}$$

Tiếp theo, cho $x = 0$ ta được

$$f\!\left(\frac{y}{2}\right) = \frac{f(y) + f(0)}{2} = \frac{f(y) + a}{2}.$$

Với $y = 1$:

$$f\!\left(\frac{1}{2}\right) = \frac{b + a}{2},$$

$$f\!\left(\frac{1}{4}\right) = \frac{b - a}{4} + a.$$

Bằng phương pháp quy nạp toán học, ta thu được

$$f\!\left(\frac{1}{2^m}\right) = \frac{b - a}{2^m} + a. \tag{6}$$

Kết hợp $(5)$ và $(6)$ ta có

$$f\!\left(\frac{m}{2^n}\right) = (b - a)\frac{m}{2^n} + a. \tag{7}$$

Sử dụng tính liên tục của $f(x)$, từ $(7)$ ta nhận được

$$f(x) = (b - a)x + a; \quad \text{trong đó } b, a \text{ tùy ý}.$$

Vậy nghiệm của bài toán 1 là

$$f(x) = cx + a; \quad c, a \text{ tùy ý}.$$

### Giải bài toán 4

Giả sử tồn tại $x_0$ sao cho $f(x_0) = 0$. Khi đó

$$f\!\left(\frac{x_0 + y}{2}\right) = \frac{2f(x_0)f(y)}{f(x_0) + f(y)} = 0 \quad \text{với mọi } y.$$

Vậy $f(x) \equiv 0$, hàm số này không thỏa mãn (do mẫu thức triệt tiêu). Suy ra $f(x) \ne 0$ với mọi $x$.

Đặt $g(x) = \dfrac{1}{f(x)}$ thì bài toán 4 có dạng:

$$g\!\left(\frac{x+y}{2}\right) = \frac{g(x) + g(y)}{2}.$$

Theo kết quả của bài toán 1 thì $g(x) = cx + a$; $c$ và $a$ tùy ý.

Vậy

$$f(x) = \frac{1}{cx + a}.$$

Để hàm số $f(x)$ liên tục với mọi $x$ ta phải có $c = 0;\, a \ne 0$.

Vậy

$$f(x) = d; \quad d = \frac{1}{a} \ne 0.$$

### Giải bài toán 5

Từ điều kiện bài toán, suy ra $f(x) \ge 0,\; \forall x$.

1) Nếu $f(x_0) = 0$ tại $x = x_0$ nào đó thì

$$f\!\left(\frac{x_0 + y}{2}\right) = \sqrt{f(x_0)f(y)} = 0,$$

suy ra $f(x) \equiv 0$ là nghiệm duy nhất.

2) Giả thiết $f(x) > 0,\; \forall x$.

Đặt $f(0) = a > 0$; $f(1) = ab,\, b > 0$; $f(x) = a\cdot b^x g(x)$.

Ta có: $g(0) = g(1) = 1$ và:

$$a b^{\frac{x+y}{2}} g\!\left(\frac{x+y}{2}\right) = \sqrt{ab^x g(x)\cdot ab^y g(y)} \iff g\!\left(\frac{x+y}{2}\right) = \sqrt{g(x)g(y)}.$$

Chọn $y = 0$ ta được

$$g\!\left(\frac{x}{2}\right) = \sqrt{g(x)}.$$

Cho $x = 1$ thì $g\!\left(\dfrac{1}{2}\right) = 1$. Cho $x = 1/2$ thì $g\!\left(\dfrac{1}{4}\right) = 1$. Từ đó suy ra

$$g\!\left(\frac{1}{2^m}\right) = 1, \quad m \in \mathbb{N}.$$

Mặt khác

$$g(x) = \left[g(x/2)\right]^2, \qquad g\!\left(\frac{x+y}{2}\right) = \sqrt{g(x)g(y)}.$$

Suy ra với $x = 2$: $g(2) = 1$.

Với $x = 1, y = 3$ thì $1 = \sqrt{g(1)g(3)}$, vậy $g(3) = 1$.

Với $x = 2, y = 4$ thì $1 = \sqrt{g(2)g(4)}$, vậy $g(4) = 1$.

Suy ra $g(n) = 1$ với mọi $n$ tự nhiên.

Do $g(0) = \sqrt{g(x)g(-x)}$ suy ra $g(-n) = 1$.

Vậy

$$g(n) = 1 \quad \text{với mọi } n \text{ nguyên}. \tag{8}$$

Kết hợp $(7)$ và $(8)$ ta thu được $g(n/2^m) = 1$. Sử dụng tính chất liên tục của hàm số $g(x)$ ta suy ra $g(x) = 1$.

Vậy $f(x) = a \cdot b^x$; $a, b > 0$ tùy ý.

### Giải bài toán 2

Cho $y = 0$ ta được $f(0)\bigl[f(x) - f(0)\bigr] = 0$.

Vậy nếu $f(0) \ne 0$ thì $f(x) = f(0) > 0$ là nghiệm duy nhất. Ta chỉ xét $f(0) = 0$. Nếu tồn tại giá trị $x_0 > 0$ sao cho $f(x_0) = 0$ thì $f(x) \equiv 0$ là nghiệm duy nhất. Do đó, có thể giả thiết $f(x) > 0,\; \forall x > 0$.

Đặt $x = e^u,\; y = e^v$ ($-\infty < u, v < +\infty$) và $g(u) = f(e^u)$ thì bài toán 2 có dạng

$$g\!\left(\frac{u+v}{2}\right) = \sqrt{g(u)g(v)}.$$

Vậy ta nhận được bài toán 5 với $g(u) = a \cdot b^u$. Từ đó suy ra $f(x) = a \cdot b^{\ln x} = a \cdot x^{\ln b}$ *(nguyên bản in nhầm là $f(x) = \ln(a\cdot b^x)$, với điều kiện $f(0) = 0$ và liên tục tại $0$ thì cần $\ln b > 0$, tức $b > 1$)*.

Tương tự, các bài toán 3 và 6 dễ dàng chuyển về các bài toán đã xét. Thật vậy, trong bài toán 6 ta đặt $u = 1/x,\; v = 1/y$ và $g(u) = f(1/u)$, ta sẽ chuyển về bài toán 5 đối với $g(u)$. Trong bài toán 3 đặt $u = 1/x,\; v = 1/y$ và $g(u) = 1/f(1/u)$ ta sẽ dẫn về bài toán 1.

## Bài tập áp dụng

1. Tìm hàm $f(x)$ xác định và liên tục với mọi $x$, thỏa mãn điều kiện

$$f\!\left(\sqrt{\frac{u^2 + v^2}{2}}\right) = \sqrt{\frac{(f(u))^2 + (f(v))^2}{2}} \quad \text{với mọi } u, v.$$

2. Tìm hàm $f(x)$ xác định và liên tục với $x \ge 0$, thỏa mãn điều kiện

$$f(\sqrt{xy}) = \frac{f(x) + f(y)}{2} \quad \text{với } x, y \ge 0.$$

3. Tìm hàm $f(x)$ xác định và liên tục với $x \ge 0$, thỏa mãn điều kiện

$$f(\sqrt{xy}) = \frac{2f(x)f(y)}{f(x) + f(y)} \quad \text{với } x, y > 0.$$

4. Tìm hàm $f(x)$ xác định và liên tục với $x \ne 0$, thỏa mãn điều kiện

$$f\!\left(\frac{2xy}{x+y}\right) = \frac{f(x) + f(y)}{2}.$$
