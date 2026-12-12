---
layout: thtt_article
title: "Một số cách giải quyết bài toán phương trình hàm, bất phương trình hàm vô nghiệm"
slug: "09-mot-so-cach-giai-quyet-bai-toan-phuong-trinh-ham-bat-phuong-trinh-ham-vo-nghiem"
section: "Phương pháp giải toán"
author: "Nguyễn Thế Anh (GV THPT Nguyễn Hiếu Tự, Vũng Liêm, Vĩnh Long)"
issue: 516
month: 6
year: 2020
magazine_pages: "33–38"
pages: "33–38"
lang: vi
permalink: /thtt/516/09-mot-so-cach-giai-quyet-bai-toan-phuong-trinh-ham-bat-phuong-trinh-ham-vo-nghiem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Việc giải bài toán tìm nghiệm phương trình hàm đòi hỏi những kỹ năng rất đa dạng. Đặc biệt khi giải quyết các bài toán kiểm định tính vô nghiệm của phương trình hàm cần có những kỹ năng riêng. Bài viết này đưa ra một số cách chứng minh phương trình hàm, bất phương trình hàm vô nghiệm thông qua những thí dụ cụ thể để bạn đọc có thêm kinh nghiệm khi giải loại toán này.

Trước tiên, ta đưa ra cách tìm nghiệm và kiểm tra lại điều kiện để dẫn đến mâu thuẫn từ giả thiết phản chứng thông qua bài toán sau:

**Bài toán 1 (Olimpiad Áo – Ba Lan 1997).** *Chứng minh rằng không tồn tại hàm $f : \mathbb{Z} \to \mathbb{Z}$ thoả mãn*
$$f(x + f(y)) = f(x) - y \quad (1),\; \forall x, y \in \mathbb{Z}.$$

**Lời giải.** Giả sử tồn tại hàm $f$ thỏa mãn bài toán. Cho $x = 0$ ta có:
$$f(f(y)) = f(0) - y, \quad \forall y \in \mathbb{Z}. \quad (2)$$

Từ đây, dễ thấy $f$ là song ánh trên $\mathbb{Z}$. Thật vậy, trước tiên $f$ là toàn ánh vì $\forall y \in \mathbb{Z}$ thì $f(f(f(0) - y)) = y$. Giả sử $f(y_1) = f(y_2)$ thì $f(0) - y_1 = f(f(y_1)) = f(0) - y_2$, suy ra $y_1 = y_2$, do đó $f$ là đơn ánh. Vậy $f$ là song ánh trên $\mathbb{Z}$. Từ $(2)$ cho $y = 0$ ta có: $f(f(0)) = f(0)$. Do $f$ là đơn ánh nên $f(0) = 0$.

Suy ra: $f(f(y)) = -y, y \in \mathbb{Z}$. Do $f$ là toàn ánh trên $\mathbb{Z}$ nên với mọi $y$ tồn tại $a \in \mathbb{Z}$ để $y = f(a)$. Khi đó $f(y) = f(f(a)) = -a$. Từ đây, với mọi $x, y \in \mathbb{Z}$ ta có:
$$f(x + y) = f(x + f(a)) = f(x) - a = f(x) + f(y).$$

Theo phương trình Cauchy ta có: $f(x) = cx, \forall x \in \mathbb{Z}$, suy ra $c^2 = -1$ (vô lý). Vậy không tồn tại hàm $f$ thoả mãn đề bài.

*Nhận xét 1.*
- Với cách dựa vào kết quả phương trình Cauchy và điều kiện đề bài đã dẫn đến mâu thuẫn như mong muốn.
- Nếu $f$ là đơn ánh và nếu $x_1; x_2; x_3$ phân biệt mà ta chứng minh được $f(x_1); f(x_2); f(x_3)$ không phân biệt thì ta cũng khẳng định được không tồn tại hàm số $f$. Để rõ hơn vấn đề ta có bài toán sau.

---

**Bài toán 2 (IMO-1997, Shortlist).** *Tồn tại hay không các hàm số $f(x), g(x)$ xác định trên $\mathbb{R}$ thoả mãn các điều kiện*
$$f(g(x)) = x^2,\; g(f(x)) = x^3,\; x \in \mathbb{R} \quad (1)?$$

**Lời giải.** Giả sử tồn tại các hàm $f(x), g(x)$ thoả mãn bài toán. Từ $g(f(x)) = x^3$ suy ra $f(x)$ là đơn ánh, vì nếu $f(x_1) = f(x_2) \Rightarrow x_1^3 = x_2^3 \Rightarrow x_1 = x_2$.
Do đó $f(1), f(-1), f(0)$ là 3 giá trị phân biệt. Nhưng ta lại có $[f(x)]^2 = f(g(f(x))) = f(x^3)$ nên $f(0), f(1), f(-1)$ là 3 nghiệm của phương trình $t^2 = t$, mâu thuẫn vì $f(0), f(1), f(-1)$ là 3 giá trị phân biệt. Vậy không tồn tại các hàm $f, g$ thoả mãn bài toán.

*Nhận xét 2.*
- Trong cách giải này ta có thể chỉ chọn được ba số $-1; 0; 1$ để nhằm tạo ra mâu thuẫn của $f(0), f(1), f(-1)$.
- Nếu chứng minh được $f$ là đơn ánh ta có thể tập trung tạo ra mâu thuẫn từ số phần tử không có tạo ảnh. Bài toán sau đây sẽ thể hiện rõ ý tưởng này.

---

**Bài toán 3 (IMO-1987).** *Chứng minh không tồn tại hàm số $f : \mathbb{N} \to \mathbb{N}$ thoả mãn*
$$f(f(n)) = n + 1987 \quad (1),\; \forall n \in \mathbb{N}.$$

**Lời giải.** Giả sử tồn tại hàm $f$ thoả mãn bài toán. Dễ thấy $f$ là đơn ánh vì nếu $f(n) = f(m)$ thì $f(f(n)) = f(f(m))$, suy ra $n = m$. Giả sử $f(n)$ không nhận $k$ giá trị phân biệt $c_1, c_2, \dots, c_k$ trong $\mathbb{N}$. Khi đó $f(f(n))$ không nhận $2k$ giá trị phân biệt $c_1, c_2, \dots, c_k$ và $f(c_1), f(c_2), \dots, f(c_k)$ trong $\mathbb{N}$. Vì $f$ là đơn ánh nên các giá trị $f(c_i)$ là khác nhau. Bây giờ nếu
$$w \notin \{c_1, c_2, \dots, c_k, f(c_1), f(c_2), \dots, f(c_k)\}$$
thì tồn tại $m \in \mathbb{N}$ sao cho $f(m) = w$. Do đó cũng tồn tại $n \in \mathbb{N}$ sao cho $f(n) = m$. Khi đó $f(f(n)) = w$, điều này chỉ ra rằng $f(f(n))$ không chỉ nhận (tức là chỉ bỏ qua đúng) $2k$ giá trị $c_1, c_2, \dots, c_k$ và $f(c_1), f(c_2), \dots, f(c_k)$ mà còn nhận mọi giá trị khác. Nhưng khi $n$ thay đổi trên $\mathbb{N}$ thì $f(f(n)) = n + 1987$ chỉ không thể nhận $1987$ giá trị là $0, 1, \dots, 1986$ và $2k \ne 1987$, do đó mâu thuẫn. Vậy không tồn tại hàm $f$ thoả mãn bài toán.

*Nhận xét 3.*
- Ta có thể nhận thấy mâu thuẫn ở chỗ số phần tử không thể nhận được của $f$ là số chẵn nên ta có thể thay số 1987 thành một số tự nhiên lẻ và bài toán giải theo ý tưởng này.
- Đôi khi chứng minh phương trình hàm vô nghiệm ta có thể chú ý các phần tử không nằm trong tập giá trị. Nhờ điều này ta có thể tạo ra mâu thuẫn. Để rõ hơn vấn đề ta có bài toán sau.

---

**Bài toán 4.** *Tồn tại hay không các hàm số $f : (0; +\infty) \to (0; +\infty)$ thoả mãn*
$$(x + y)f(yf(x)) = x^2 f(f(x)) + f(y) \quad (1),$$
*với mọi $x, y \in (0; +\infty)$?*

**Lời giải.** Giả sử tồn tại hàm số $f$ thoả mãn đề bài. Giả sử $f(a) = f(b)$, lần lượt thay $x$ bởi $a$ và $x$ bởi $b$, ta có:
$$(a + y)f(yf(a)) = a^2 f(f(a)) + f(y),\; \forall y > 0;$$
$$(b + y)f(yf(b)) = b^2 f(f(b)) + f(y),\; \forall y > 0.$$
Do đó (khi so sánh tỉ số hoặc lấy hiệu với hai giá trị $y$):
$$\frac{a + y}{a^2} = \frac{b + y}{b^2},\; \forall y > 0 \Leftrightarrow ab^2 + yb^2 = a^2 b + ya^2,\; \forall y > 0 \Leftrightarrow ab(b - a) = y(a^2 - b^2),\; \forall y > 0$$
$$\Leftrightarrow (b - a)[ab + y(a + b)] = 0,\; \forall y > 0 \Leftrightarrow a = b$$
nên $f$ là đơn ánh.

Thay $x$ bởi $\dfrac{1 + \sqrt{5}}{2}$ và $y$ bởi $1$, ta có:
$$f\left(f\left(\frac{1 + \sqrt{5}}{2}\right)\right) = f\left(\left(\frac{1 + \sqrt{5}}{2}\right)\right) + f(1) \quad \text{(do } x^2 = x + 1\text{)}$$
$$\Rightarrow f(1) = 0 \notin (0; +\infty) \text{ (mâu thuẫn)}.$$
Vậy không tồn tại hàm số nào thoả mãn đề bài.

*Nhận xét 4.*
- Ở đây, giá trị của hàm số tại biên của tập đích là $0$ làm cho chúng ta có thể định hướng được.
- Nếu tập đích mà loại ra một vài phần tử thì ta nên chú ý vào các phần tử đó để giải quyết bài toán.

---

**Bài toán 5 (APMO-2015).** *Cho $S = \mathbb{N}^* \setminus \{1\}$. Hỏi có tồn tại hàm số $f : S \to S$ thoả mãn điều kiện $f(a)f(b) = f(a^2 b^2)$ $(1)$, $\forall a, b \in S, a \ne b$ không?*

**Phân tích:** Quan sát tập $S = \mathbb{N}^* \setminus \{1\}$ ta có thể cố gắng chứng minh $\exists x_0 \mid f(x_0) = 1$ để dẫn tới mâu thuẫn.

**Lời giải.** Giả sử tồn tại $f$ thoả mãn yêu cầu bài toán. Với $a, b$ tùy ý thuộc $S$, chọn số nguyên $c$ sao cho $c > a$ và $c > b$. Do $bc > a$ và $c > b$ suy ra:
$$f(a^4 b^4 c^4) = f(a^2)f(b^2 c^2) = f(a^2)f(b)f(c) \quad (2).$$
Do $ac > b$ và $c > a$ ta có:
$$f(a^4 b^4 c^4) = f(b^2)f(a^2 c^2) = f(b^2)f(a)f(c) \quad (3).$$
Từ $(2)$ và $(3)$ suy ra:
$$f(a^2)f(b)f(c) = f(b^2)f(a)f(c) \Rightarrow \frac{f(a^2)}{f(a)} = \frac{f(b^2)}{f(b)}.$$
Do đó tồn tại $k \in \mathbb{Q}^+$ sao cho $f(a^2) = k f(a)$ $(4)$. Thay vào $(1)$ ta được:
$$f(ab) = \frac{f(a)f(b)}{k},\; \forall a, b \in S, a \ne b \quad (5).$$
Từ $(1)$, $(4)$ và $(5)$ ta có:
$$f(a)f(a^2) = f(a^6) = \frac{f(a)f(a^5)}{k} = \frac{f(a)f(a)f(a^4)}{k^2} = \frac{f(a)f(a)f(a^2)}{k}.$$
Suy ra $f(a) = k, \forall a \in S$. Thay $a = 2, b = 3$ vào $(1)$ ta được $k = 1$. Tuy nhiên $1 \notin S$. Vậy không tồn tại hàm số $f$ thoả mãn yêu cầu bài toán.

*Nhận xét 5.*
- Trong cách giải bài toán, để dẫn tới mâu thuẫn ta có thể thay $a = 2, b = 3$ bởi các giá trị khác.
- Ta có thể dựa vào tập giá trị và kết hợp với điều kiện liên tục của bài toán tạo ra mâu thuẫn. Để rõ hơn ta có bài toán sau.

---

**Bài toán 6.** *Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thoả mãn đồng thời hai tính chất sau: $f$ liên tục trên $\mathbb{R}$ và $f(x + m)(f(x) + \sqrt{m + 1}) = -(m + 2), \forall x \in \mathbb{R}$, với $m$ là số nguyên dương cho trước.*

**Lời giải.** Giả sử tồn tại hàm số $f$ thoả mãn điều kiện đề bài. Vì $m$ là số nguyên dương nên $m + 2 > 0$. Gọi $A$ là tập giá trị của hàm số. Suy ra $f(x) \ne 0;\; f(x) \ne -\sqrt{m + 1}$ với mọi $x \in \mathbb{R}$. Vì $f$ liên tục nên chỉ xảy ra một trong 3 trường hợp sau:
- *Trường hợp 1:* $A \subset (-\infty; -\sqrt{m + 1})$, khi đó:
  $$f(x + m)\left(f(x) + \sqrt{m + 1}\right) > 0 > -(m + 2),\; \forall x \in \mathbb{R}.$$
- *Trường hợp 2:* $A \subset (-\sqrt{m + 1}; 0)$, khi đó:
  $$-\sqrt{m + 1} < f(x + m) < 0 \Rightarrow |f(x + m)| < \sqrt{m + 1}.$$
  Suy ra: $|f(x + m)(f(x) + \sqrt{m + 1})| < m + 1 < m + 2,\; \forall x \in \mathbb{R}$.
- *Trường hợp 3:* $A \subset (0; +\infty)$, khi đó:
  $$f(x + m)\left(f(x) + \sqrt{m + 1}\right) > 0 > -(m + 2),\; \forall x \in \mathbb{R}.$$

Vậy không tồn tại hàm số $f$ thoả mãn đề bài.

*Nhận xét 6.*
- Ở đây, ta thấy nếu thay đổi $m + 1$ và $m + 2$ phù hợp thì có thể tạo ra bài toán mới mà cách giải vẫn đúng.
- Trong phương trình hàm có một số kỹ thuật xử lý khi chứng minh vô nghiệm. Bất phương trình hàm cũng có một số cách giải quyết. Để rõ hơn ta có bài toán sau.

---

**Bài toán 7 (Iran MO-2009).** *Có tồn tại hay không hai hàm số $f, g : \mathbb{R} \to \mathbb{R}$ thoả mãn điều kiện $|f(x) - f(y)| + |g(x) - g(y)| > 1$ $(1)$ với mọi $x, y \in \mathbb{R}, x \ne y$?*

**Lời giải.** Giả sử tồn tại hai hàm $f, g$ thoả mãn yêu cầu bài toán. Ta sẽ chứng minh tồn tại 2 số thực $x, y$ ($x \ne y$) sao cho
$$|f(x) - f(y)| \le \frac{1}{2}; \quad |g(x) - g(y)| \le \frac{1}{2}.$$
Khi đó mâu thuẫn với điều kiện bài toán.

Ta có: $\mathbb{R} = \bigcup_{z \in \mathbb{Z}} \left[\dfrac{z}{2}; \dfrac{z + 1}{2}\right]$ và xét tập
$$F_z = \left\{x \in \mathbb{R} \mid f(x) \in \left[\frac{z}{2}; \frac{z + 1}{2}\right]\right\},$$
suy ra $\mathbb{R} = \bigcup_{z \in \mathbb{Z}} F_z$. Do tập $\mathbb{R}$ là tập không đếm được và $\mathbb{Z}$ là tập đếm được nên tồn tại $z_1 \in \mathbb{Z}$ sao cho $F_{z_1}$ là không đếm được. Với mỗi $x \in F_{z_1} \Rightarrow g(x) \in \mathbb{R} = \bigcup_{z \in \mathbb{Z}} \left[\dfrac{z}{2}; \dfrac{z + 1}{2}\right]$. Xét các tập
$$G_z = \left\{x \in F_{z_1} \mid g(x) \in \left[\frac{z}{2}; \frac{z + 1}{2}\right]\right\},$$
suy ra $F_{z_1} = \bigcup_{z \in \mathbb{Z}} G_z$. Do tập $F_{z_1}$ là tập không đếm được và $\mathbb{Z}$ là một tập đếm được nên tồn tại $z_2 \in \mathbb{Z}$ sao cho $G_{z_2}$ là một tập không đếm được. Lấy $x, y \in G_{z_2}$ ($x \ne y$) $\Rightarrow x, y \in F_{z_1}$. Từ cách xác định $F_{z_1}$ và $G_{z_2}$ ta có:
$$f(x), f(y) \in \left[\frac{z_1}{2}; \frac{z_1 + 1}{2}\right]; \quad g(x), g(y) \in \left[\frac{z_2}{2}; \frac{z_2 + 1}{2}\right].$$
Suy ra $|f(x) - f(y)| + |g(x) - g(y)| \le \dfrac{1}{2} + \dfrac{1}{2} \le 1$ (mâu thuẫn). Vậy không tồn tại hai hàm số $f, g$ thoả mãn yêu cầu bài toán.

*Nhận xét 7.* Ở đây, nếu thay $1$ thành một số $n \in \mathbb{N}^*$ thì ta có bài toán mới với cách giải tương tự.

---

**Bài toán 8 (USA MO-2000).** *Chứng minh rằng không tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thoả mãn điều kiện $\dfrac{f(x) + f(y)}{2} \ge f\left(\dfrac{x + y}{2}\right) + |x - y|, \forall x, y \in \mathbb{R}$ $(1)$.*

**Lời giải.** Giả sử tồn tại hàm số $f$ thoả mãn đề bài. Từ $(1)$ thay $x$ bởi $\dfrac{3x + y}{4}$ và thay $y$ bởi $\dfrac{x + 3y}{4}$, ta có:
$$\frac{f\left(\dfrac{3x + y}{4}\right) + f\left(\dfrac{x + 3y}{4}\right)}{2} \ge f\left(\frac{x + y}{2}\right) + \frac{1}{2}|x - y|,\; \forall x, y \in \mathbb{R}$$
$$\Rightarrow f\left(\frac{3x + y}{4}\right) + f\left(\frac{x + 3y}{4}\right) \ge 2f\left(\frac{x + y}{2}\right) + |x - y|,\; \forall x, y \in \mathbb{R} \quad (2).$$

Bây giờ, thay $y$ bởi $\dfrac{x + y}{2}$ vào $(1)$ ta được:
$$\frac{f(x) + f\left(\dfrac{x + y}{2}\right)}{2} \ge f\left(\frac{3x + y}{4}\right) + \frac{1}{2}|x - y|,\; \forall x, y \in \mathbb{R} \quad (3).$$
Tương tự, ta cũng có:
$$\frac{f\left(\dfrac{x + y}{2}\right) + f(y)}{2} \ge f\left(\frac{x + 3y}{4}\right) + \frac{1}{2}|x - y|,\; \forall x, y \in \mathbb{R} \quad (4).$$

Từ $(2)$, $(3)$ và $(4)$, ta có:
$$\frac{f(x) + f(y)}{2} \ge f\left(\frac{x + y}{2}\right) + 2|x - y|,\; \forall x, y \in \mathbb{R} \quad (5).$$

Từ $(5)$, đánh giá tương tự và sử dụng quy nạp ta có:
$$\frac{f(x) + f(y)}{2} \ge f\left(\frac{x + y}{2}\right) + 2^n|x - y|,\; \forall x, y \in \mathbb{R}, n \in \mathbb{N} \quad (6).$$

Trong $(6)$ ta thay $x = 1, y = 0$ ta có:
$$\frac{f(1) + f(0)}{2} - f\left(\frac{1}{2}\right) \ge 2^n,\; n \in \mathbb{N} \quad (7).$$

Vì $n$ là số tự nhiên đủ lớn thì $\dfrac{f(1) + f(0)}{2} - f\left(\dfrac{1}{2}\right) < 2^n$ nên $(7)$ không thể xảy ra. Vậy không tồn tại hàm số $f$ thỏa mãn đề bài.

*Nhận xét 8.*
- Ở đây, nếu thay $2$ ở $(1)$ thành số $4$ ta có lời giải tương tự.
- Nếu điều kiện bài toán biến đổi thành tam thức bậc hai thì ta có thể vận dụng tính chất về dấu của tam thức bậc hai.

---

**Bài toán 9 (Iran MO-2015).** *Chứng minh rằng không tồn tại các hàm số $f, g : \mathbb{R} \to \mathbb{R}$ thoả mãn điều kiện $f(x^2 + g(y)) - f(x^2) + g(y) - g(x) \le 2y, \forall x, y \in \mathbb{R}$ $(1)$ và $f(x) \ge x^2, \forall x \in \mathbb{R}$.*

**Lời giải.** Giả sử tồn tại các hàm số $f, g$ thoả mãn các yêu cầu bài toán. Khi đó
$$2y \ge f(x^2 + g(y)) - f(x^2) + g(y) - g(x) \ge (x^2 + g(y))^2 - f(x^2) + g(y) - g(x),\; \forall x, y \in \mathbb{R}.$$
Suy ra
$$(g(y))^2 + (2x^2 + 1)g(y) + x^4 - g(x) - f(x^2) - 2y \le 0, \quad \forall x, y \in \mathbb{R} \quad (3).$$

Ta xét $(3)$ là một tam thức bậc hai theo $g(y)$, có biệt thức:
$$\Delta = (2x^2 + 1)^2 - 4(x^4 - g(x) - f(x^2) - 2y) = 4x^2 + 4g(x) + 4f(x^2) + 8y + 1.$$

Với mỗi $x$ cố định thì $\displaystyle\lim_{y \to -\infty} (4x^2 + 4g(x) + 4f(x^2) + 8y + 1) = -\infty$. Do đó khi lấy $y$ đủ nhỏ thì $\Delta < 0$, dẫn tới $(g(y))^2 + (2x^2 + 1)g(y) + x^4 - g(x) - f(x^2) - 2y > 0$ (mâu thuẫn với $(3)$). Vậy không tồn tại các hàm số thoả mãn yêu cầu bài toán.

*Nhận xét 9.*
- Ở đây, nếu ta thay đổi $2y$ ở $(1)$ phù hợp thì ta tạo ra một lớp bài toán mới.
- Nếu hàm số tăng hoặc giảm thì với cách chọn dãy số phù hợp sẽ dẫn tới việc giải quyết bài toán bất phương trình hàm. Xét bài toán sau.

---

**Bài toán 10.** *Tìm tất cả các hàm số $f : (0; +\infty) \to (0; +\infty)$ thoả mãn đồng thời hai tính chất sau:*
1. $f$ là hàm số đồng biến trên $(0; +\infty)$;
2. $f\left(x + \dfrac{1}{f(x)}\right) \ge 2f(x),\; \forall x > 0$.

**Lời giải.** Giả sử tồn tại hàm số $f$ thoả mãn điều kiện đề bài. Với mỗi $x > 0$, xét dãy $\{x_n\}$ như sau:
$$x_1 = x,\quad x_{n+1} = x_n + \frac{1}{f(x_n)},\; \forall n = 1, 2, \dots$$
Ta có: $f(x_{n+1}) = f\left(x_n + \dfrac{1}{f(x_n)}\right) \ge 2f(x_n) \ge 2^2 f(x_{n-1}) \ge \dots \ge 2^n f(x_1)$.
Vậy ta có: $f(x_n) \ge 2^{n-1} f(x_1),\; \forall n = 1, 2, \dots$ Tiếp theo ta có:
$$x_2 = x_1 + \frac{1}{f(x_1)},\; x_3 = x_2 + \frac{1}{f(x_2)},\; \dots,\; x_n = x_{n-1} + \frac{1}{f(x_{n-1})}.$$
Cộng lại ta được:
$$x_n = x_1 + \frac{1}{f(x_1)} + \frac{1}{f(x_2)} + \dots + \frac{1}{f(x_{n-1})}.$$
Vì $\dfrac{1}{f(x_k)} \le \dfrac{1}{2^{k-1} f(x_1)},\; \forall k = 1, 2, \dots$ nên
$$x_n \le x_1 + \frac{1}{f(x_1)} + \frac{1}{2^1 f(x_1)} + \dots + \frac{1}{2^{n-2} f(x_1)} = x_1 + \frac{1}{f(x_1)}\left(1 + \frac{1}{2} + \dots + \frac{1}{2^{n-2}}\right) < x_1 + \frac{2}{f(x_1)} = a > 0.$$
Do $f$ là hàm tăng trên $(0; +\infty)$ nên từ $x_n \le a$, ta có: $2^{n-1} f(x_1) \le f(x_n) \le f(a),\; n = 1, 2, \dots \Rightarrow f(a) \ge \lim_{n \to \infty} [2^{n-1} f(x_1)] = +\infty$. Điều này vô lý. Vậy không tồn tại hàm số $f$ thoả điều kiện đề bài.

*Nhận xét 10.*
- Ở điều kiện (2) là mấu chốt vấn đề để chọn dãy số và tạo ra mâu thuẫn để giải quyết bài toán. Nếu thay đổi điều kiện (2) của bài toán phù hợp ta sẽ tạo ra bài toán mới.
- Ta có thể dựa vào tính bị chặn để dẫn đến mâu thuẫn. Ta có bài toán sau.

---

**Bài toán 11.** *Tồn tại hay không hàm số $f : (0; +\infty) \to \mathbb{R}$ thoả mãn*
$$f(x + y) > y[f(x)]^2 \quad (1),\; \forall x, y > 0?$$

**Lời giải.** Giả sử tồn tại hàm $f$ thoả mãn đề bài. Thay $x$ bởi $\dfrac{x}{2}$ và thay $y$ bởi $\dfrac{x}{2}$ vào $(1)$ ta có: $f(x) > 0, \forall x > 0$. Với mỗi $a > 0$ và $x \in (0; a]$, thay $y$ bởi $2a - x$ vào $(1)$, ta có:
$$f(2a) > (2a - x)[f(x)]^2 \ge a[f(x)]^2 \Rightarrow [f(x)]^2 < \frac{f(2a)}{a}.$$
Do đó $f$ là hàm số bị chặn trên $(0; a]$. Đặt $f(1) = u > 0$ và xét dãy $(x_n)$ như sau:
$$x_0 = 1;\quad x_{n+1} = x_n + \frac{2}{f(x_n)},\; \forall n \in \mathbb{N}.$$
Thay $x$ bởi $x_n$ và thay $y$ bởi $\dfrac{2}{f(x_n)}$ vào $(1)$, ta có: $f(x_{n+1}) \ge 2f(x_n) \Rightarrow f(x_n) \ge 2^n u,\; \forall n \ge 1$.
Do $x_1 = 1 + \dfrac{2}{u}$ và $x_{n+1} < x_n + \dfrac{2}{2^n u} = x_n + \dfrac{1}{2^{n-1} u},\; \forall n \in \mathbb{N}^*$ nên
$$x_n < x_1 + \frac{1}{u}\left(1 + \frac{1}{2} + \dots + \frac{1}{2^{n-2}}\right) < 1 + \frac{4}{u}.$$
Với mọi $n = 1, 2, \dots$ ta có $x_n < 1 + \dfrac{4}{u}$ và $f(x_n) \ge 2^n u$ mà $\lim_{n \to \infty} 2^n u = +\infty$ nên suy ra hàm $f$ không bị chặn trên $\left(0; 1 + \dfrac{4}{u}\right)$, đến đây ta gặp mâu thuẫn. Vậy không tồn tại hàm số $f$ thoả mãn điều kiện bài toán.

*Nhận xét 11.*
- Khi dựa vào tính bị chặn của hàm số ta cần chú ý tập nguồn của hàm số.
- Có khi ta cần vận dụng ý nghĩa của giới hạn để làm cơ sở cho việc lập luận. Ta có bài toán sau.

---

**Bài toán 12 (Olympic Sinh viên Toàn quốc – 2001).** *Chứng minh rằng không tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thoả mãn đồng thời $f(0) > 0$ và $f(x + y) \ge f(x) + y f(f(x))$ $(1)$, $\forall x, y \in (0; +\infty)$.*

**Lời giải.** Giả sử tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn đồng thời $(1)$ và $f(0) > 0$. Nếu như $f(f(x)) \le 0, \forall x \in \mathbb{R}$ thì với bất kỳ $y < 0$ ta có $f(x + y) \ge f(x) + y f(f(x)) \ge f(x)$ (khi $(1)$ xét trên $\mathbb{R}$). Như thế $f$ là hàm giảm. Từ đó do $f(0) > 0 \ge f(f(x))$ suy ra $f(x) > 0, \forall x \in \mathbb{R}$ (mâu thuẫn). Nên tồn tại $x \in \mathbb{R}$ sao cho $f(f(x)) > 0$. Cố định $x$ và cho $y \to +\infty$ trong $(1)$ ta được: $\lim_{y \to +\infty} f(x + y) = +\infty$, do đó:
$$\lim_{y \to +\infty} f(y) = +\infty;\qquad \lim_{y \to +\infty} f(f(y)) = +\infty.$$
Vì thế, tồn tại $a > 0$ và $b > 0$ sao cho
$$f(a) \ge 0,\quad f(f(a)) > 1,\quad b \ge \frac{a + 1}{f(f(a)) - 1},\quad f(f(a + b + 1)) \ge 0.$$
Khi đó, ta có:
$$f(a + b) \ge f(a) + b f(f(a)) \ge a + b + 1$$
và như thế:
$$\begin{aligned}
f(f(a + b)) &= f\big(a + b + 1 + [f(a + b) - (a + b + 1)]\big) \\
&\ge f(a + b + 1) + [f(a + b) - (a + b + 1)]f(f(a + b + 1)) \\
&\ge f((a + b) + 1) \ge f(a + b) + f(f(a + b)) \\
&\ge f(a) + b f(f(a)) + f(f(a + b)) > f(f(a + b))
\end{aligned}$$
(mâu thuẫn). Vậy không tồn tại hàm $f$ thoả mãn các điều kiện nói trên.

*Nhận xét 12.*
- Ở đây, ta dựa vào ý nghĩa của giới hạn để thấy tồn tại $a, b$, đây là cơ sở lập luận tạo ra mâu thuẫn.
- Trong quá trình biến đổi ta cố gắng tạo ra sao cho một bên là hữu hạn và một bên là vô hạn, từ đó có thể lập luận điều vô lý trong trường hợp hữu hạn. Ta có bài toán sau.

---

**Bài toán 13 (Bulgaria-2007).** *Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thoả mãn đồng thời $f(0) \le 0$ và*
$$f(x + y) \le x + f(f(x)) \quad (1),\; \forall x, y \in \mathbb{R}.$$

**Lời giải.** Trong $(1)$ thay $x$ bởi $0$ và $y$ bởi $f(x)$, ta được: $f(f(x)) \le f(f(0))$ $(2)$, $\forall x \in \mathbb{R}$.
Từ $(1)$ và $(2)$ suy ra: $f(x + y) \le x + f(f(0))$ $(3)$, $\forall x, y \in \mathbb{R}$.
Trong $(3)$, thay $x$ bởi $y - f(f(0))$ và thay $y$ bởi $1 + f(f(0)) - y$, ta được: $f(1) \le y$ $(4)$, $\forall y \in \mathbb{R}$.
Dễ thấy $(4)$ không đúng. Chẳng hạn khi chọn $y = f(1) - 3$. Vậy không tồn tại hàm số $f$ nào thoả mãn đề bài.

Rõ ràng nắm được kỹ năng chứng minh bài toán phương trình hàm, bất phương trình hàm vô nghiệm là rất cần thiết. Qua các bài toán đã nêu trên cũng phần nào nói lên điều này. Với quan điểm tìm thêm nhiều cách chứng minh các bài toán về phương trình hàm, bất phương trình hàm vô nghiệm, chúng tôi mong muốn bạn đọc thấy hứng thú hơn khi tìm hiểu vấn đề này. Cuối cùng mời bạn đọc tham khảo một số bài tập rèn luyện sau.

### Bài tập rèn luyện

1. *(Italy-2000)* Chứng minh rằng, với $1 < n \in \mathbb{N}$, không tồn tại hàm đơn điệu $f : \mathbb{R} \to \mathbb{R}$ thoả mãn $f(x + f(y)) = f(x) + y^n,\; \forall x, y \in \mathbb{Z}$.
2. Tìm tất cả các hàm số $f : (0; +\infty) \to (0; +\infty)$ thoả mãn đồng thời hai tính chất sau:
   a) $f$ là hàm số đồng biến trên $(0; +\infty)$;
   b) $f\left(x + \dfrac{2008}{f(x)}\right) \ge 2009 f(x),\; \forall x > 0$.
3. *(Olympic Rumani-2001)* Chứng minh rằng không tồn tại hàm số $f : (0; +\infty) \to (0; +\infty)$ thoả mãn $f(x + y) \ge f(x) + y f(f(x)),\; \forall x, y \in (0; +\infty)$.
