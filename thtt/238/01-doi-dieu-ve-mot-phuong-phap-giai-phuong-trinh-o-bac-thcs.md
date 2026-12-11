---
layout: thtt_article
title: "Đôi điều về một phương pháp giải phương trình ở bậc Trung học cơ sở"
slug: "01-doi-dieu-ve-mot-phuong-phap-giai-phuong-trinh-o-bac-thcs"
section: "Dành cho các bạn Trung học cơ sở"
author: "Trịnh Vinh Ngọc (Hà Tĩnh)"
issue: 238
month: "04"
year: 1997
magazine_pages: "1, 11"
pages: "1, 11"
lang: vi
permalink: /thtt/238/01-doi-dieu-ve-mot-phuong-phap-giai-phuong-trinh-o-bac-thcs/
---

Trong các kì thi học sinh giỏi THCS, học sinh thường gặp các bài toán giải phương trình và hệ phương trình mà cách giải không bình thường. Để giúp các bạn tìm hiểu vấn đề đó, bài viết này xin bàn đôi điều về cách giải loại phương trình trên.

Cho hàm số $y = f(x)$ và $y = g(x)$ có tập xác định là $D_f, D_g$. Xét phương trình $f(x) = g(x)$ $(1)$ với tập xác định $D = D_f \cap D_g$. Nếu
$$\begin{cases} f(x) \ge m \\ g(x) \le m \end{cases} \quad \forall x \in D$$
thì phương trình $(1)$ tương đương với hệ
$$\begin{cases} f(x) = m \\ g(x) = m \end{cases} \quad (2)$$
Nếu tồn tại $x_0 \in D$ thỏa mãn $(2)$ thì $x_0$ là nghiệm của $(1)$.

Vậy để giải một phương trình cho trước, vấn đề mấu chốt là phải đưa được phương trình đó về dạng $(1)$, mà việc tìm $\max$ ($\min$) $f(x)$ và $\min$ ($\max$) $g(x)$ không gặp khó khăn lắm. Sau đây là một số bài toán.

### Bài toán 1

Giải phương trình:
$$6x - x^2 - 2 = |x - 1| + |x - 2| + |2x - 3| + |4x - 13| \quad (A)$$

*(Chú thích biên tập: trong bản in gốc, đề bài in nhầm $|2x + 3|$ và dòng đầu lời giải in nhầm $|4x - 3|$; theo phép biến đổi trong lời giải, hai số hạng này là $|2x - 3|$ và $|4x - 13|$.)*

**Giải.**
- Ta có thể giải $(A)$ bằng cách lập bảng xét dấu vế phải của $(A)$, từ đó suy ra nghiệm. Song cách này tương đối dài, mất nhiều thời gian.
- Ta giải như sau:
$$|x - 1| + |x - 2| + |2x - 3| + |4x - 13| \ge |x - 1 + x - 2 + 2x - 3 + 13 - 4x| = 7$$
Dấu "$=$" xảy ra $\Leftrightarrow \begin{cases} x - 1 \ge 0 \\ x - 2 \ge 0 \\ 2x - 3 \ge 0 \\ 13 - 4x \ge 0 \end{cases} \Leftrightarrow 2 \le x \le \dfrac{13}{4}$.

Xét vế trái của $(A)$:
$$6x - x^2 - 2 = 7 - x^2 + 6x - 9 = 7 - (x - 3)^2 \le 7$$
$\Rightarrow \max(6x - x^2 - 2) = 7$ đạt được khi $x = 3$.

Do $x = 3 \in \left[2,\, \dfrac{13}{4}\right]$ nên phương trình có nghiệm duy nhất $x = 3$.

### Bài toán 2

Giải phương trình:
$$(8x - 4x^2 - 1)(x^2 + 2x + 1) = 4(x^2 + x + 1) \quad (B)$$

**Giải.** Nếu khai triển vế trái của $(B)$ thì ta được phương trình bậc $4$ đủ, nên khó tìm nghiệm bằng kiến thức ở THCS. Ta giải như sau:

a) $x = -1$ không phải là nghiệm của $(B)$.

b) Với $x \ne -1$, $(B) \Leftrightarrow \dfrac{8x - 4x^2 - 1}{4} = \dfrac{x^2 + x + 1}{x^2 + 2x + 1}$.

Xét hàm số $y = \dfrac{x^2 + x + 1}{x^2 + 2x + 1}$ ($\forall x \ne -1$). Dễ dàng tìm được $\min y = \dfrac{3}{4}$ đạt được khi $x = 1$.

Lại có:
$$\frac{8x - 4x^2 - 1}{4} = -x^2 + 2x - 1 + \frac{3}{4} = \frac{3}{4} - (x - 1)^2 \le \frac{3}{4}$$
$\Rightarrow \max\left(\dfrac{8x - 4x^2 - 1}{4}\right) = \dfrac{3}{4}$ đạt được với $x = 1$.

Từ đó phương trình có nghiệm duy nhất $x = 1$.

### Bài toán 3

Tìm $x$ thỏa mãn phương trình:
$$-16x^4 + 72x^3 - 81x^2 + 28 - 16(x - \sqrt{x - 2}) = 0 \quad (C)$$

*(Chú thích biên tập: bản in gốc in nhầm $\sqrt{x + 2}$ ở đề bài; theo lời giải của tác giả là $\sqrt{x - 2}$.)*

**Giải.** Nếu đặt $\sqrt{x - 2} = t \ge 0$, $x = t^2 + 2$ vào $(C)$ thì ta được một phương trình bậc $8$. Để giải phương trình này phải có kĩ năng phân tích đa thức thành nhân tử hay tìm nghiệm đa thức.

Cũng vậy, đặt $\sqrt{x - 2} = t \ge 0$. Khi đó:
$$x - \sqrt{x - 2} = x - 2 - \sqrt{x - 2} + 2.$$
Xét $f(t) = t^2 - t + 2$ ($t \in [0, +\infty)$) thì $\min f(t) = \dfrac{7}{4}$ đạt được khi $t = \dfrac{1}{2}$, hay:
$$\min_{x \in [2, +\infty)} (x - \sqrt{x - 2}) = \frac{7}{4} \quad \text{khi } x = \frac{9}{4}.$$

Lại có:
$$\frac{-16x^4 + 72x^3 - 81x^2 + 28}{16} = \frac{7}{4} - \left(x - \frac{9}{4}\right)^2 x^2 \le \frac{7}{4}$$
dấu bằng xảy ra khi $\left[\begin{array}{l} x = \dfrac{9}{4} \\ x = 0 \end{array}\right.$.

Từ đó ta có $x = \dfrac{9}{4}$ là nghiệm của phương trình.

### Bài toán 4

Tìm nghiệm nguyên của phương trình:
$$\frac{xy}{z} + \frac{yz}{x} + \frac{zx}{y} = 3.$$

**Giải.**
- Nếu trong $3$ số $x, y, z$ có đúng $1$ số âm hoặc cả $3$ số đều âm thì $\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y} < 0$, không thỏa mãn phương trình.
- Nếu cả $3$ số đều dương hoặc $2$ trong $3$ số là âm ta có:
$$A = \frac{xy}{z} + \frac{yz}{x} + \frac{zx}{y} = \frac{|x||y|}{|z|} + \frac{|y||z|}{|x|} + \frac{|z||x|}{|y|} \ge 3\sqrt[3]{|x||y||z|} = 3\sqrt[3]{|xyz|} \ge 3.$$
$\Rightarrow \min A = 3$ đạt được khi $|x| = |y| = |z| = 1$.

Vậy nghiệm nguyên của phương trình là:
$$(x, y, z) \in \{(1, 1, 1);\, (1, -1, -1);\, (-1, -1, 1);\, (-1, 1, -1)\}.$$

### Bài toán 5

Tìm $m$ để hệ có nghiệm $x > 0, y > 0, z > 0$:
$$\begin{cases} x + y + z = 1 & (1) \\ xy + yz + zx = 9m & (2) \\ xyz = m & (3) \end{cases}$$

**Giải.** Sử dụng bất đẳng thức Côsi cho $3$ số dương $x, y, z$ ta có:
$$1 = x + y + z \ge 3\sqrt[3]{xyz} = 3\sqrt[3]{m} \quad (\text{do } (3)) \implies m \le \frac{1}{27} \quad (*)$$
$$9m = xy + yz + xz \ge 3\sqrt[3]{x^2y^2z^2} = 3\sqrt[3]{m^2} \implies m \ge \frac{1}{27} \quad (**)$$

Từ $(*)$ và $(**)$ suy ra $m = \dfrac{1}{27}$.

Ngược lại, với $m = \dfrac{1}{27}$, ta thấy ngay hệ đã cho có nghiệm $x = y = z = \dfrac{1}{3}$. Vậy $m = \dfrac{1}{27}$ là giá trị duy nhất cần tìm.

Như vậy, vận dụng phương pháp này ta không chỉ giải được phương trình một cách nhanh gọn mà còn xét được một số hệ phương trình. Phương pháp này các bạn học sinh THCS còn được gặp lại khi giải các loại phương trình, hệ phương trình phong phú và đa dạng hơn ở các lớp THPT.
