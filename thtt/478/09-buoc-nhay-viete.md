---
layout: thtt_article
title: "Phương pháp giải toán: Bước nhảy Viète"
slug: "09-buoc-nhay-viete"
section: "Phương pháp giải toán"
author: "Hà Tuấn Dũng (Khoa Toán, ĐHSP Hà Nội 2)"
issue: 478
month: 4
year: 2017
magazine_pages: "32–37"
lang: vi
permalink: /thtt/478/09-buoc-nhay-viete/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Phương trình nghiệm nguyên hay còn gọi là phương trình Diophant là chủ đề thường xuyên xuất hiện trong các kỳ thi học sinh giỏi Quốc gia và Quốc tế. Bài viết giới thiệu phương pháp **Bước nhảy Viète** — một trong những phương pháp thường được sử dụng để giải quyết các bài toán liên quan đến phương trình Diophant.

---

### 1. Mở đầu

Năm 1879, nhà toán học Nga **Andrei Andreevich Markov (1856–1922)** bảo vệ thành công luận án tiến sĩ tại Đại học Saint Petersburg về *"Dạng toàn phương xác định dương"*, mở ra hướng nghiên cứu *"Lý thuyết xấp xỉ Diophant"*. Phương trình Markov có dạng:
$$x^2 + y^2 + z^2 = 3xyz.$$
Với nghiệm hiển nhiên $(1, 1, 1)$, ta xét tập tất cả nghiệm nguyên dương $S = \{(x, y, z) \in \mathbb{Z}^+ \mid x^2 + y^2 + z^2 = 3xyz\}$, giả sử $x \le y \le z$ và định nghĩa thứ tự $(x, y, z) > (x', y', z') \Leftrightarrow x + y + z > x' + y' + z'$.

Từ một nghiệm $(x_n, y_n, z_n) \in S$, coi $x_n$ là ẩn của phương trình bậc hai $x^2 - 3y_n z_n x + y_n^2 + z_n^2 = 0$, nghiệm thứ hai $x'$ thỏa hệ thức Viète:
$$x_n + x' = 3y_n z_n \quad \text{và} \quad x_n x' = y_n^2 + z_n^2 \quad (1).$$
Do $x' = \frac{y_n^2 + z_n^2}{x_n} \ge \frac{2x_n^2}{x_n} = 2x_n > x_n$, bộ $(x', y_n, z_n)$ cũng là một nghiệm lớn hơn, chứng tỏ phương trình Markov có vô số nghiệm.

Tổng quát, với phương trình Diophant bậc hai theo một biến $x_1$: $x_1^2 + G(x_2, \ldots, x_n) = 0$, từ một nghiệm đã biết ta dùng định lý Viète xây dựng nghiệm mới $a'_1$ để suy ra mâu thuẫn (với nghiệm nhỏ nhất theo nguyên lý sắp thứ tự tốt) hoặc mô tả toàn bộ họ nghiệm. Đó chính là nội dung phương pháp **Bước nhảy Viète**.

---

### 2. Bước nhảy Viète qua các bài toán

**Bài toán 1.** *Tìm tất cả các số nguyên dương $k$ sao cho phương trình $x^2 + y^2 + z^2 = kxyz$ có nghiệm nguyên dương.*

**Lời giải.** Giả sử $S = \{(x, y, z) \in (\mathbb{Z}^+)^3 \mid x^2 - kxyz + y^2 + z^2 = 0\} \ne \varnothing$. Theo nguyên lý sắp thứ tự tốt, chọn $(x_0, y_0, z_0) \in S$ có $x_0 + y_0 + z_0$ nhỏ nhất; giả sử $x_0 \ge y_0 \ge z_0$. Phương trình $f(x) = x^2 - xky_0 z_0 + y_0^2 + z_0^2 = 0$ có nghiệm $x_0$, nghiệm còn lại $x_1$ thỏa $x_0 + x_1 = ky_0 z_0$ và $x_0 x_1 = y_0^2 + z_0^2$. Suy ra $x_1 \in \mathbb{Z}^+$, nên $(x_1, y_0, z_0) \in S$. Vì tính nhỏ nhất của $x_0 + y_0 + z_0$, ta có $x_1 \ge x_0 \ge y_0 \ge z_0 \quad (2)$.

Theo định lý về dấu tam thức bậc hai và $(2)$:
$$0 \le f(y_0) = y_0^2 - ky_0^2 z_0 + y_0^2 + z_0^2 \le y_0^2(3 - kz_0) \Rightarrow kz_0 \le 3 \Rightarrow k \in \{1, 2, 3\}.$$
- Nếu $k = 1$: nghiệm $x = y = z = 3$.
- Nếu $k = 2$: từ $kz_0 \le 3 \Rightarrow z_0 = 1 \Rightarrow (x_0 - y_0)^2 + 1 = 0$ (vô lí).
- Nếu $k = 3$: nghiệm $x = y = z = 1$.

Vậy $k \in \{1; 3\}$. *(Tương tự giải được bài VMO 2002: $x + y + u + v = n\sqrt{xyuv}$).*

---

**Bài toán 2 (IMO 2003).** *Tìm tất cả các cặp số nguyên dương $(a, b)$ sao cho $\frac{a^2}{2ab^2 - b^3 + 1}$ là một số nguyên dương.*

**Lời giải.** Đặt $k = \frac{a^2}{2ab^2 - b^3 + 1} \in \mathbb{Z}^+$, xét $S = \{(a, b) \in (\mathbb{Z}^+)^2 \mid a^2 - 2akb^2 + k(b^3 - 1) = 0\}$. Vì $2ab^2 - b^3 + 1 > 0 \Rightarrow b^2(2a - b) \ge 0 \Rightarrow 2a = b$ hoặc $2a > b$ (khi đó $a^2 \ge k(b^3 - 1) \ge b^2(2a - b) \ge b^2 \Rightarrow a > b$).

Lấy $(a_0, b_0) \in S$, xét $T^2 - 2Tkb_0^2 + k(b_0^3 - 1) = 0$ có nghiệm $a_0$ và nghiệm thứ hai $a_1$:
$$a_0 + a_1 = 2kb_0^2, \qquad a_0 a_1 = k(b_0^3 - 1) \quad (1).$$
Suy ra $a_1 \in \mathbb{Z}, a_1 \ge 0$.
- Nếu $a_1 = 0$: $b_0 = 1, a_0 = 2k \Rightarrow (2k, 1)$.
- Nếu $a_1 \in \mathbb{Z}^+$: giả sử $a_1 \ge a_0$. Nếu $a_0 > b_0$ thì $kb_0^2 \le a_1 = \frac{k(b_0^3 - 1)}{a_0} \le \frac{k(b_0^3 - 1)}{b_0} < kb_0^2$, mâu thuẫn. Vậy $2a_0 = b_0$, suy ra $a_0 = k, b_0 = 2k$ và từ $(1)$ có $a_1 = 8k^3 - 1$.

Vậy tất cả các cặp $(a, b)$ thỏa mãn là $(2k, 1)$, $(k, 2k)$ và $(8k^3 - 1, 2k)$ với $k \in \mathbb{Z}^+$.

---

**Bài toán 3 (IMO 2007).** *Cho $a, b \in \mathbb{Z}^+$. Chứng minh rằng nếu $4ab - 1$ là ước số của $(4a^2 - 1)^2$ thì $a = b$.*

**Lời giải.** Vì $4ab - 1 \mid (4a^2 - 1)^2$ nên $4ab - 1 \mid [b^2(4a^2 - 1)^2 - (4ab - 1)(4a^3 b - 2ab + a^2)] = (a - b)^2$. Đặt $k = \frac{(a - b)^2}{4ab - 1} \in \mathbb{Z}^+$. Giả sử $S = \{(a, b) \in (\mathbb{Z}^+)^2 \mid a \ne b,\; a^2 - 2ab(2k + 1) + b^2 + k = 0\} \ne \varnothing$. Chọn $(a_0, b_0) \in S$ có $a_0 + b_0$ nhỏ nhất với $a_0 > b_0$.

PT $T^2 - 2Tb_0(2k + 1) + b_0^2 + k = 0$ có hai nghiệm $a_0, a_1$: $a_0 + a_1 = 2b_0(2k + 1)$, $a_0 a_1 = b_0^2 + k \quad (1)$. Suy ra $a_1 \in \mathbb{Z}^+$ và $a_1 \ge a_0$. Khi đó:
$$a_0 = \frac{b_0^2 + k}{a_1} \le \frac{b_0^2 + k}{a_0} \Leftrightarrow k \ge a_0^2 - b_0^2.$$
Suy ra $\frac{(a_0 - b_0)^2}{4a_0 b_0 - 1} = k \ge (a_0 - b_0)(a_0 + b_0) \Rightarrow a_0 - b_0 \ge (a_0 + b_0)(4a_0 b_0 - 1) > a_0 + b_0$, mâu thuẫn. Vậy $S = \varnothing$, tức $a = b$.

---

**Bài toán 4 (IMO 1988, Câu 6).** *Tìm tất cả giá trị nguyên dương của $k$ để phương trình $a^2 + b^2 - kab - k = 0$ có nghiệm nguyên dương.*

**Lời giải.** Giả sử có nghiệm $(a, b) \in (\mathbb{Z}^+)^2$. Chọn $(a_0, b_0)$ có $a_0 + b_0$ nhỏ nhất với $a_0 \ge b_0$. PT $T^2 - kTb_0 + b_0^2 - k = 0$ có hai nghiệm $a_0, a_1$: $a_0 + a_1 = kb_0, a_0 a_1 = b_0^2 - k \quad (1)$.
- Nếu $a_1 < 0$: $0 = a_1^2 - ka_1 b_0 + b_0^2 - k > a_1^2 + k + b_0^2 - k > 0$, vô lí.
- Nếu $a_1 > 0$: theo tính nhỏ nhất $a_1 \ge a_0$, suy ra $b_0^2 > b_0^2 - k = a_0 a_1 \ge a_0^2 \Leftrightarrow b_0 > a_0$, mâu thuẫn.
- Vậy $a_1 = 0 \Rightarrow k = b_0^2$ là số chính phương.

Đảo lại, với $k = m^2$, phương trình có nghiệm $(m, m^3)$. Vậy $k$ là số chính phương.

---

**Bài toán 5.** *Cho $a, b \in \mathbb{Z}^+$ với $ab \ne 1$. Giả sử $ab - 1 \mid a^2 + b^2$. Chứng minh rằng $\frac{a^2 + b^2}{ab - 1} = 5$.*

**Lời giải.** Đặt $k = \frac{a^2 + b^2}{ab - 1} \in \mathbb{Z}^+$. Theo BĐT Cauchy, $k \ge \frac{2ab}{ab - 1} > 2 \Rightarrow k \ge 3$ (và $a \ne b$ vì nếu $a = b$ thì $k = 2 + \frac{2}{a^2 - 1} < 3$ trừ $a^2 = 2$ vô lí). Chọn cặp nghiệm $(a_0, b_0)$ có $a_0 + b_0$ nhỏ nhất với $a_0 > b_0$. PT $T^2 - kTb_0 + b_0^2 + k = 0$ cho $a_0 + a_1 = kb_0, a_0 a_1 = b_0^2 + k$. Vì $a_1 \in \mathbb{Z}^+$ nên $a_1 \ge a_0 \ge b_0 + 1$, suy ra:
$$b_0^2 + k - kb_0 = a_0 a_1 - a_0 - a_1 = (a_0 - 1)(a_1 - 1) - 1 \ge b_0^2 - 1 \Rightarrow k(b_0 - 1) \le 1.$$
Vì $k \ge 3$ nên $b_0 = 1$. Khi đó $a_0 + a_1 = k, a_0 a_1 = k + 1 \Rightarrow (a_0 - 1)(a_1 - 1) = 2 \Rightarrow a_0 = 2, a_1 = 3 \Rightarrow k = 5$.

---

**Bài toán 6 (VNTST 1992).** *Tìm tất cả các nghiệm nguyên dương $(x, y)$ của phương trình $x^2 - 5xy + y^2 + 5 = 0 \quad (1)$.*

**Lời giải.** Xét hai dãy $\{u_n\}, \{v_n\}$ xác định bởi:
$$u_0 = 1, u_1 = 2, u_{n+2} = 5u_{n+1} - u_n; \qquad v_0 = 1, v_1 = 3, v_{n+2} = 5v_{n+1} - v_n \quad (\forall n \in \mathbb{N}).$$
Bằng quy nạp chứng minh được $(u_n, u_{n+1})$ và $(v_n, v_{n+1})$ đều là nghiệm nguyên dương của $(1)$.

Ngược lại, lấy một nghiệm $(a, b)$ bất kì của $(1)$ (giả sử $a < b$ vì $3a^2 - 5 = 0$ vô nghiệm). Xét dãy $a_0 = b, a_1 = a, a_{n+2} = 5a_{n+1} - a_n$. Khi $a_k > 1$, dãy giảm nghiêm ngặt đến khi gặp $a_{k+1} = 1$, lúc đó $a_k \in \{2; 3\}$, tương ứng $(a, b)$ chính là $(u_n, u_{n+1})$ hoặc $(v_n, v_{n+1})$.

---

**Bài toán 7 (VMO 2012).** *Xét các số tự nhiên lẻ $a, b$ mà $a \mid b^2 + 2$ và $b \mid a^2 + 2$. Chứng minh $a$ và $b$ là các số hạng của dãy số tự nhiên $\{v_n\}$ xác định bởi $v_0 = v_1 = 1,\; v_n = 4v_{n-1} - v_{n-2}\; (\forall n \ge 2)$.*

**Lời giải.** Đặt $d = (a, b)$, ta có $d \mid 2$ và $d$ lẻ nên $d = 1$. Do đó $ab \mid a^2 + b^2 + 2$, tức tồn tại $k \in \mathbb{Z}^+$ sao cho $a^2 - kab + b^2 + 2 = 0$. Chọn $(a_0, b_0)$ có $a_0 + b_0$ nhỏ nhất ($a_0 \ge b_0$). Bước nhảy Viète $T^2 - Tkb_0 + b_0^2 + 2 = 0$ cho $a_0 a_1 = b_0^2 + 2 \le a_1 a_0 \Rightarrow a_0^2 - b_0^2 \le 2$. Vì $a_0, b_0$ lẻ nên $a_0 = b_0 = 1, a_1 = 3 \Rightarrow k = 4$.

Vậy $a^2 + b^2 - 4ab + 2 = 0$. Bằng lập luận xuống thang tương tự Bài toán 6 với dãy $a_{n+2} = 4a_{n+1} - a_n$, ta thu được mọi nghiệm đều là hai số hạng liên tiếp của $\{v_n\}$.

---

### 3. Một số bài tập dành cho độc giả

1. Tìm tất cả các số nguyên dương $k$ sao cho phương trình $x^2 + y^2 + x + y = kxy$ có nghiệm nguyên dương. *(Olympic 30-4 lớp 10 năm 2014)*
2. Cho phương trình $x^2 + y^2 + z^2 + t^2 - Nxyzt - N = 0$ ($N \in \mathbb{Z}^+$).  
   a) Chứng tỏ có vô số $N$ để phương trình có nghiệm nguyên dương.  
   b) Cho $N = 4^k(8m + 7)$ ($k, m \in \mathbb{N}$). Chứng minh phương trình không có nghiệm nguyên dương. *(VNTST 1994)*
3. Tìm tất cả các số nguyên dương $n$ sao cho $x^2 + y^2 = n(x + 1)(y + 1)$ có nghiệm nguyên dương.
4. Cho $m, n$ là hai số lẻ với $m > n > 1$ thỏa mãn $(m^2 - n^2 + 1) \mid (n^2 - 1)$. Chứng minh $m^2 - n^2 + 1$ là số chính phương. *(Olympic Taiwan 1998)*
5. Chứng minh rằng tất cả các nghiệm nguyên dương của $x^2 + y^2 + 1 = 3xy$ là $(x, y) = (F_{2k-1}, F_{2k+1})$ với $F_n$ là số Fibonacci.
6. Tìm tất cả các số nguyên dương $k$ sao cho $x^2 - (k^2 - 4)y^2 + 24 = 0$ có nghiệm nguyên dương. *(Đề thi trường Đông phía Bắc 2015)*
7. Tìm tất cả các cặp số $(a, b)$ mà $ab \mid a^2 + b^2 + 3$. *(Olympic Turkey 1994)*
8. Giả sử $a, b \in \mathbb{Z}$ thỏa mãn $b + 1 \mid a^2 + 1$ và $a + 1 \mid b^2 + 1$. Chứng minh $a, b$ đều là các số lẻ.
9. Chứng minh với mỗi số thực $N$, phương trình $x_1^2 + x_2^2 + x_3^2 + x_4^2 = x_1 x_2 x_3 + x_1 x_2 x_4 + x_1 x_3 x_4 + x_2 x_3 x_4$ có nghiệm $(a_1, a_2, a_3, a_4)$ với $a_i \in \mathbb{Z}, a_i > N$. *(Putnam 1998)*
10. Cho $a, b \in \mathbb{Z}^+$ thỏa mãn $\frac{ab(5a^2 + 5b^2 - 2)}{5ab - 1} \in \mathbb{Z}$. Chứng minh $a = b$.
11. Cho $a, b, k \in \mathbb{Z}^+$ thỏa mãn $k = \frac{a^2 + ab + b^2}{ab + 1}$. Chứng minh $k$ là số chính phương.
12. Chứng minh phương trình $(x + y + z)^2 = 7xyz$ không có nghiệm nguyên dương.
13. Cho $x, y, A \in \mathbb{Z}^+$ thỏa mãn $A = \frac{x^2 + y^2 + 30}{xy}$. Chứng minh $A$ là lũy thừa bậc $5$ của một số nguyên.
14. Cho phương trình $(x + y + z)^2 = nxyz$ ($n \in \mathbb{N}^*$). Tìm $n$ để phương trình có nghiệm nguyên dương.
