---
layout: thtt_article
title: "Nhân một bài toán thi"
slug: "05-nhan-mot-bai-toan-thi"
section: "Kinh nghiệm giải toán"
author: "Lê Thống Nhất"
issue: 103
month: "7-8"
year: 1978
magazine_pages: "8–10"
lang: vi
permalink: /thtt/103/05-nhan-mot-bai-toan-thi/
---

Trong kỳ thi học sinh giỏi toán lớp 10 các tỉnh phía bắc đầu tháng 3 vừa qua có bài toán:

*«Hãy xác định tất cả các giá trị của $m$ để hệ sau:*

$$\begin{cases} x^2 = 2^{|x|} + |x| - y - m \\ x^2 = 1 - y^2 \end{cases}$$

*có một nghiệm duy nhất».*

Khá nhiều bạn học sinh giỏi vẫn lúng túng trước bài toán này. Đây không phải là một bài toán giải hệ phương trình có biện luận bình thường mà để giải bài toán này các bạn cần có một phương pháp suy luận chặt chẽ. Để giúp các bạn đỡ bỡ ngỡ trước những loại bài toán như vậy, trong bài báo này tôi xin trao đổi một vài suy nghĩ nhỏ.

Trước hết các bạn hãy đi tìm *điều kiện cần* của $m$ để hệ đã cho có một nghiệm duy nhất. Các bạn chú ý một tính chất đặc biệt của hệ phương trình này là: nếu $(x_0, y_0)$ là một nghiệm của hệ thì $(-x_0, y_0)$ cũng là nghiệm nữa của hệ. Giả sử hệ có nghiệm duy nhất, ta suy ra $x_0 = -x_0$ hay $x_0 = 0$. Thay vào hệ ta có:

$$\begin{cases} 0 = 1 - y_0 - m \\ 0 = 1 - y_0^2. \end{cases}$$

Từ đó $y_0 = 1$ hoặc $y_0 = -1$, như vậy $m = 0$ hoặc $m = 2$.

Vậy điều kiện cần để hệ đã cho có một nghiệm duy nhất là $m = 0$ hoặc $m = 2$, nghĩa là các giá trị của $m$ thỏa mãn điều kiện bài toán, nếu có, chỉ hoặc là $m = 0$ hoặc là $m = 2$. Cần thử xem các điều kiện đó có là đủ không.

- **Với $m = 0$.** Ta có hệ

$$\begin{cases} x^2 = 2^{|x|} + |x| - y \\ x^2 = 1 - y^2. \end{cases}$$

Ta thấy ngay $(0, 1)$ là nghiệm của hệ. Hơn nữa nghiệm này là duy nhất vì:
$x^2 = 1 - y^2 \Rightarrow |x| \le 1$ và $|y| \le 1 \Rightarrow x^2 \le |x|$ và $y \le 1$. Vì $|x| \ge 0 \Rightarrow 2^{|x|} \ge 1 \Rightarrow 2^{|x|} + |x| - y \ge 1 + x^2 - y \ge x^2$. Do đó $2^{|x|} + |x| - y = x^2$ khi và chỉ khi ta có đồng thời $2^{|x|} = 1$, $|x| = x^2$ và $y = 1$, tức $x = 0, y = 1$.

Vậy với $m = 0$ hệ có nghiệm duy nhất, và $m = 0$ là một giá trị thỏa mãn đầu bài.

- **Với $m = 2$.** Ta có hệ

$$\begin{cases} x^2 = 2^{|x|} + |x| - y - 2 \\ x^2 = 1 - y^2. \end{cases}$$

Ta thấy $(0, -1)$ và $(1, 0)$ là nghiệm của hệ. Vậy trong trường hợp này hệ không có nghiệm duy nhất.

Qua lời giải bài toán trên chúng ta đã thấy một lược đồ để giải bài toán loại này:

1. Giả sử $m$ thỏa mãn điều kiện để hệ có nghiệm duy nhất, ta đi tìm các giá trị có thể của $m$ *(điều kiện cần)*.
2. Thử các giá trị vừa tìm được của $m$ xem hệ có nghiệm duy nhất hay không *(thử xem các giá trị đó có phải là điều kiện đủ không?)*.
3. Những giá trị của $m$ tìm được ở bước 1, mà thỏa mãn ở bước 2, chính là *điều kiện cần và đủ* của $m$ để hệ có nghiệm duy nhất.

Bây giờ đi theo lược đồ trên, ta giải bài toán sau:

---

## Bài toán 1

Tìm tất cả các giá trị của $a$ và $b$ để hệ

$$\begin{cases} xyz + z = a \\ xyz^2 + z = b \\ x^2 + y^2 + z^2 = 4 \end{cases}$$

có một nghiệm duy nhất.

**Lời giải.**

*1. Tìm điều kiện cần.* Nếu $(x_0, y_0, z_0)$ là nghiệm của hệ thì $(-x_0, -y_0, z_0)$ cũng là nghiệm của hệ. Giả sử nghiệm là duy nhất, ta suy ra $x_0 = -x_0$, $y_0 = -y_0$ hay $x_0 = 0, y_0 = 0$. Thay vào hệ ta có:

$$\begin{cases} z_0 = a \\ z_0 = b \\ z_0^2 = 4. \end{cases}$$

Vậy $z_0 = 2$ hoặc $z_0 = -2$, do đó $(a, b) = (2, 2)$ hoặc $(a, b) = (-2, -2)$.

*2. Thử điều kiện đủ.*

a) $a = 2, b = 2$: Ta có hệ

$$\begin{cases} xyz + z = 2 & (1) \\ xyz^2 + z = 2 & (2) \\ x^2 + y^2 + z^2 = 4. & (3) \end{cases}$$

Hệ có nghiệm $(0, 0, 2)$. Từ $(1)$ và $(2)$ suy ra $xy(z^2 - z) = 0$. Nếu $x = 0$ thì từ $(2)$ và $(3)$ suy ra $z = 2$ và $y = 0$. Đây là nghiệm ta đã biết. Nếu $y = 0$ ta cũng suy ra được nghiệm đó bằng lập luận tương tự.

Bây giờ nếu $z^2 - z = 0 \iff z = 0$ hoặc $z = 1$. Nhưng $z = 0$ thì mâu thuẫn với $(1); (2)$. Nếu $z = 1$ ta có:

$$\begin{cases} xy = 1 \\ x^2 + y^2 = 3. \end{cases} \tag{*}$$

Hệ $(*)$ có $4$ nghiệm thực từ đó suy ra $4$ nghiệm nữa của hệ đã cho. Vậy khi $a = b = 2$ hệ không có duy nhất nghiệm.

b) $a = b = -2$: Ta có hệ

$$\begin{cases} xyz + z = -2 & (1') \\ xyz^2 + z = -2 & (2') \\ x^2 + y^2 + z^2 = 4. & (3') \end{cases}$$

Hệ có nghiệm $(0, 0, -2)$. Từ $(1')$ và $(2')$ suy ra $xy(z^2 - z) = 0$.
Nếu $x = 0$ thì từ $(2')$ và $(3') \Rightarrow z = -2, y = 0$.
Nếu $y = 0$ thì từ $(2')$ và $(3') \Rightarrow z = -2, x = 0$. Ta có nghiệm đã nói ở trên.

Nếu $z^2 - z = 0$ thì $z = 0$ hoặc $z = 1$. Nhưng $z = 0$ thì mâu thuẫn với $(1')$. Nếu $z = 1$ ta có:

$$\begin{cases} xy = -3 \\ x^2 + y^2 = 3 \end{cases} \Rightarrow x^2 + y^2 + 2xy = 3 - 6 = -3 \Rightarrow (x + y)^2 = -3. \quad \text{Vô lý!}$$

Vậy hệ chỉ có nghiệm duy nhất là $(0, 0, -2)$.

Tóm lại giá trị của $a, b$ thỏa mãn bài toán là $a = b = -2$.

---

## Bài toán 2

Cùng một dạng với những bài toán xét ở trên, ta xét bài toán sau:

Tìm tất cả các giá trị của $a$ để hệ

$$\begin{cases} (x^2 + 1)^a + (b^2 + 1)^y = 2 \\ a + bxy + x^2 y = 1 \end{cases}$$

có nghiệm với mọi giá trị của $b$.

**Lời giải.**

*1. Tìm điều kiện cần.* Giả sử $a$ làm cho hệ có nghiệm với mọi giá trị của $b$. Chúng ta hãy chọn lấy một giá trị tùy ý của $b$, nhưng để hệ trở thành đơn giản ta chọn $b = 0$, khi đó ta có hệ:

$$\begin{cases} (x^2 + 1)^a = 1 & (3) \\ a + x^2 y = 1. & (4) \end{cases}$$

Giả sử hệ có nghiệm $(x_0, y_0)$.
- Nếu $x_0 = 0$ thì từ $(4)$ suy ra $a = 1$.
- Nếu $x_0 \neq 0$ suy ra $x_0^2 + 1 \neq 1$, từ $(3)$ suy ra $a = 0$.

Vậy điều kiện cần là $a = 1$ hoặc $a = 0$.

*2. Thử điều kiện đủ:*

- **Với $a = 0$**, ta có hệ

$$\begin{cases} (b^2 + 1)^y = 1 & (3') \\ bxy + x^2 y = 1. & (4') \end{cases}$$

Nếu $b \neq 0$, từ $(3')$ suy ra $y = 0$, mâu thuẫn với $(4')$. Vậy $a = 0$ không làm cho hệ có nghiệm với mọi giá trị của $b$.

- **Với $a = 1$**, ta có hệ

$$\begin{cases} x^2 + (b^2 + 1)^y = 1 \\ bxy + x^2 y = 0. \end{cases}$$

Hiển nhiên $(0, 0)$ là nghiệm của hệ với mọi giá trị của $b$. Vậy $a = 1$ là giá trị duy nhất cần tìm.

---

## Một số bài toán và bài tập tự luyện

Bài toán loại này có thể phát biểu dưới một số dạng khác, chẳng hạn:

**Bài toán 3.** Hãy xác định các giá trị của $a$ và $b$ để mỗi nghiệm $(x, y)$ của phương trình $x^2 + y^2 = a^2$ cũng thỏa mãn phương trình $xy = b$.

**Bài toán 4.** Xác định những giá trị của $a$ để phương trình $2\sin^2 x = (1 + \sin\pi a)\sin x + a\sin^3 x$ tương đương với phương trình $(a - 1)(1 + \cos^2 x) + 2\sin^6 x = 2\sin^2 x + 2(a - 1)^2$.

Các bạn hãy tìm cách giải hai bài toán trên và thử làm các bài tập sau đây:

**Bài tập 1.** Tìm tất cả các giá trị của $a, b$ để hệ

$$\begin{cases} \left|\dfrac{x^y - 1}{x^y + 1}\right| = a \\ x^4 + y^2 = b \end{cases}$$

có nghiệm duy nhất. *(Đáp số: $a = 0$, $0 < b \le 1$.)*

**Bài tập 2.** Tìm tất cả các giá trị của $a$ để hệ

$$\begin{cases} 2^{bx} + (a + 1)by^2 = a^2 \\ (a - 1)x^3 + y^3 = 1 \end{cases}$$

có nghiệm với mọi giá trị của $b$. *(Đáp số: $a = -1$.)*

**Bài tập 3.** Với những giá trị nào của $a$ thì hệ

$$\begin{cases} (|x| + 1)a = y + \cos x \\ \sin^4 x + y^2 = 1 \end{cases}$$

có nghiệm duy nhất? *(Đáp số: $a = 2$.)*

**Bài tập 4.** Với những giá trị nào của $a$ thì hệ

$$\begin{cases} x^y = a \\ \operatorname{arctg} x = \dfrac{\pi}{4} + y;\quad x > 0 \end{cases}$$

có nghiệm duy nhất? *(Đáp số: $a = 1$.)*

**Bài tập 5.** Với giá trị nào của $a$ và $b$ thì hệ

$$\begin{cases} (x + 1)^y + (y + 1)^x = a^2 \\ (b^2 + 1)^{x^2 + y^2} = (b^4 + 1)^{xy} \end{cases}$$

có nghiệm? *(Đáp số: $a = \pm\sqrt{2}$ nếu $b \neq 0$; $a \neq 0$ nếu $b = 0$.)*

**Bài tập 6.** Với những giá trị nào của $a$ thì phương trình $a\cos 2x + |a|\cos 4x + \cos 6x = 1$ tương đương với phương trình

$$\sin x \cos 2x = \sin 2x \cos 3x - \frac{1}{2}\sin 5x.$$

*(Đáp số: $a = 0;\; a \le -1$.)*

**Bài tập 7.** Với những giá trị nào của $a, b, c$ thì phương trình $xy - yz = 1$ tương đương với phương trình

$$axy + byz + c\sqrt{x^2 + 1} = \sqrt{x^2 + 2 + 2\sqrt{x^2 + 1}}.$$

*(Đáp số: $a = 1, b = -1, c = 1$.)*
