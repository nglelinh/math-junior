---
layout: thtt_article
title: "Lời giải các bài toán thi chọn học sinh giỏi quốc gia môn Toán THPT năm học 2001–2002 (Bảng B)"
slug: "07-loi-giai-cac-bai-toan-thi-chon-hsg-quoc-gia-2001-2002-bang-b"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh (Vụ Trung học Phổ thông)"
issue: 304
month: "10"
year: 2002
magazine_pages: "10–11, tiếp tr. 9"
pages: "9–11"
lang: vi
permalink: /thtt/304/07-loi-giai-cac-bai-toan-thi-chon-hsg-quoc-gia-2001-2002-bang-b/
---

## Bài 1

*Trong mặt phẳng, cho hai đường tròn cố định $(O, R_1)$ và $(O, R_2)$ có $R_1 > R_2$. Một hình thang $ABCD$ ($AB \parallel CD$) thay đổi sao cho bốn đỉnh $A, B, C, D$ nằm trên đường tròn $(O, R_1)$ và giao điểm của hai đường chéo $AC, BD$ nằm trên đường tròn $(O, R_2)$. Hãy tìm quỹ tích giao điểm $P$ của hai đường thẳng $AD$ và $BC$.*

**Lời giải.** *(Bạn đọc tự vẽ hình).*

a/ *Phần thuận:* Gọi $I$ là giao điểm của hai đường chéo $AC$ và $BD$. Vì $ABCD$ là hình thang nội tiếp nên nó là hình thang cân. Suy ra $OI$ là trục đối xứng của hình thang $ABCD$ và $O, I, P$ thẳng hàng. Dễ thấy $OADI$ là tứ giác nội tiếp. Do đó:
$$PA \cdot PD = PO \cdot PI = OP \cdot IP = OP(OP - OI) = OP^2 - OP \cdot OI \qquad (*)$$
Mà $PA \cdot PD = \mathscr{P}_{P/(O)} = OP^2 - R_1^2$, nên từ $(*)$ ta được $OP \cdot OI = R_1^2$. Suy ra:
$$OP = \frac{R_1^2}{OI} = \frac{R_1^2}{R_2} = \text{const}.$$
Như vậy, khi hình thang $ABCD$ thay đổi thỏa mãn điều kiện đề bài thì $P$ sẽ chuyển động trên đường tròn tâm $O$ bán kính $\dfrac{R_1^2}{R_2}$.

b/ *Phần đảo:* Lấy một điểm $P$ bất kì trên $\left(O, \dfrac{R_1^2}{R_2}\right)$. Gọi $I$ là giao điểm của $OP$ và $(O, R_2)$. Dễ dàng dựng được hình thang $ABCD$ nội tiếp $(O, R_1)$, nhận $I$ là giao điểm hai đường chéo và nhận $P$ là giao điểm của hai đường thẳng chứa hai cạnh bên.

c/ *Kết luận:* Quỹ tích cần tìm là đường tròn tâm $O$, bán kính $\dfrac{R_1^2}{R_2}$.

---

## Bài 2

*Hãy tìm tất cả các hàm số $f(x)$ xác định trên tập hợp số thực $\mathbb{R}$ và thỏa mãn hệ thức:*
$$f(y - f(x)) = f(x^{2002} - y) - 2001y \cdot f(x)$$
*với mọi số thực $x, y$.*

**Lời giải.** Giả sử $f(x)$ là hàm số thỏa mãn yêu cầu đề bài. Lần lượt thế $y = f(x)$ và $y = x^{2002}$ vào hệ thức của đề bài, ta được:
$$f(0) = f(x^{2002} - f(x)) - 2001(f(x))^2 \quad \forall x \in \mathbb{R};$$
$$f(x^{2002} - f(x)) = f(0) - 2001x^{2002}f(x) \quad \forall x \in \mathbb{R}.$$
Cộng vế theo vế hai đẳng thức trên, ta được:
$$f(x) \cdot \left(f(x) + x^{2002}\right) = 0 \quad \forall x \in \mathbb{R}.$$
Từ đó suy ra, nếu $f$ là hàm số thỏa mãn yêu cầu đề bài thì:
$$f(0) = 0 \quad (1) \qquad \text{và} \qquad f(x) = -x^{2002} \quad (2) \quad \text{với mọi } x \text{ mà } f(x) \ne 0.$$
Dễ thấy hai hàm số $f_1(x) \equiv 0$ và $f_2(x) = -x^{2002}\;\forall x \in \mathbb{R}$ thỏa mãn đồng thời $(1)$ và $(2)$.

Ta sẽ chứng minh rằng nếu tồn tại hàm số $f(x)$ thỏa mãn yêu cầu đề bài mà khác $f_1$ và $f_2$ thì dẫn đến mâu thuẫn. Khi đó, do $f$ khác $f_2$ nên tồn tại $x_0 \ne 0$ sao cho $f(x_0) = 0$. Lại do $f$ khác $f_1$ nên tồn tại $y_0 \ne 0$ sao cho $f(y_0) \ne 0$.

Thay $x = 0$ vào hệ thức của đề bài, với lưu ý tới $(1)$, ta được $f(y) = f(-y)\;\forall y \in \mathbb{R}$. Do đó có thể giả sử $y_0 > 0$. Vì $f(y_0) \ne 0$ nên theo $(2)$ phải có $f(y_0) = -y_0^{2002}\;(*)$.

Mặt khác, thay $x = x_0$ và $y = -y_0$ vào hệ thức của đề bài ta được $f(-y_0) = f(x_0^{2002} + y_0)\;(**)$. Từ $(*), (**)$ và $(2)$ ta có:
$$0 \ne -y_0^{2002} = f(y_0) = f(-y_0) = f(x_0^{2002} + y_0) = -(x_0^{2002} + y_0)^{2002} < -y_0^{2002} \quad (\text{do } y_0 > 0).$$
Mâu thuẫn! Vậy chỉ có thể $f \in \{f_1; f_2\}$. Phép thử trực tiếp cho thấy $f(x) \equiv 0$ là hàm số duy nhất cần tìm.

---

## Bài 3

*Cho tập hợp $S$ gồm tất cả các số nguyên trong đoạn $[1; 2002]$. Gọi $T$ là tập hợp gồm tất cả các tập hợp con không rỗng của $S$. Với mỗi tập hợp $X$ thuộc $T$, kí hiệu $m(X)$ là trung bình cộng của tất cả các số thuộc $X$. Đặt $m = \dfrac{\sum m(X)}{|T|}$, ở đây tổng lấy theo tất cả các tập hợp $X$ thuộc $T$. Hãy tính giá trị của $m$.*

**Lời giải.** Với mỗi $k \in \{1, 2, \dots, 2002\}$, đặt $m_k = \sum m(X)$, ở đây tổng lấy theo tất cả các tập hợp $X$ thuộc $T$ mà $|X| = k$. Xét số $a$ bất kì thuộc tập $S$. Dễ thấy $a$ có mặt trong $C_{2001}^{k-1}$ tập $X$ thuộc $T$ mà $|X| = k$. Suy ra:
$$k \cdot m_k = (1 + 2 + \dots + 2002)C_{2001}^{k-1} = 1001 \times 2003 \cdot C_{2001}^{k-1}.$$
Do đó:
$$\sum m(X) = \sum_{k=1}^{2002} m_k = 1001 \times 2003 \cdot \sum_{k=1}^{2002} \frac{C_{2001}^{k-1}}{k} = \frac{2003}{2}\sum_{k=1}^{2002} C_{2002}^k = \frac{2003(2^{2002} - 1)}{2}.$$
Dễ thấy $|T| = 2^{2002} - 1$. Vì vậy $m = \dfrac{\sum m(X)}{|T|} = \dfrac{2003}{2}$.

---

## Bài 4

*Cho $a, b, c$ là ba số thực tùy ý. Chứng minh rằng:*
$$6(a + b + c)(a^2 + b^2 + c^2) \le 27abc + 10(a^2 + b^2 + c^2)^{3/2} \qquad (1)$$
*Hỏi dấu đẳng thức xảy ra khi nào?*

**Lời giải.** Xét các trường hợp sau:
- *Trường hợp 1:* $a^2 + b^2 + c^2 = 0$. Khi đó BĐT $(1)$ hiển nhiên đúng.
- *Trường hợp 2:* $a^2 + b^2 + c^2 > 0$. Không mất tổng quát, giả sử $|a| \le |b| \le |c|\;(*)$ và $a^2 + b^2 + c^2 = 9\;(**)$. Khi đó $(1) \iff 2(a + b + c) - abc \le 10\;(2)$. Ta có:
$$\begin{aligned}
\left[2(a + b + c) - abc\right]^2 &= \left[2(a + b) + c(2 - ab)\right]^2 \le \left[(a + b)^2 + c^2\right]\left[4 + (2 - ab)^2\right] \\
&= (9 + 2ab)\left[8 - 4ab + (ab)^2\right] = 2(ab)^3 + (ab)^2 - 20ab + 72 \\
&= (ab + 2)^2(2ab - 7) + 100 \qquad (3)
\end{aligned}$$
Từ $(*)$ và $(**)$ suy ra $c^2 \ge 3$. Do đó $2ab \le a^2 + b^2 = 9 - c^2 \le 6$. Vì vậy từ $(3)$ ta có $\left[2(a + b + c) - abc\right]^2 \le 100$, suy ra $2(a + b + c) - abc \le 10$. BĐT $(2)$ được chứng minh, và do đó BĐT $(1)$ được chứng minh.

Dấu đẳng thức ở $(2)$ xảy ra khi và chỉ khi $a = -1$ và $b = c = 2$. Từ đó suy ra dấu đẳng thức ở $(1)$ xảy ra khi và chỉ khi $(a, b, c)$ là một hoán vị của $(-t, 2t, 2t)$, trong đó $t$ là một số thực không âm.

---

## Bài 5

*Xét phương trình:*
$$\frac{1}{2x} + \frac{1}{x - 1} + \frac{1}{x - 4} + \dots + \frac{1}{x - k^2} + \dots + \frac{1}{x - n^2} = 0$$
*trong đó $n$ là tham số nguyên dương.*
1/ *Chứng minh rằng với mỗi số nguyên dương $n$, phương trình nêu trên có duy nhất nghiệm trong khoảng $(0; 1)$; kí hiệu nghiệm đó là $x_n$.*
2/ *Chứng minh rằng dãy số $\{x_n\}$ có giới hạn hữu hạn khi $n \to +\infty$.*

**Lời giải.** Xét hàm số $f_n(x) = \dfrac{1}{2x} + \dfrac{1}{x - 1} + \dots + \dfrac{1}{x - n^2}$.

1/ Dễ thấy với mỗi $n \in \mathbb{N}^*$, hàm số $f_n(x)$ liên tục và nghịch biến trên khoảng $(0; 1)$. Hơn nữa ta có $f_n(x) \to +\infty$ khi $x \to 0^+$ và $f_n(x) \to -\infty$ khi $x \to 1^-$. Từ đó suy ra với mỗi $n \in \mathbb{N}^*$, PT $f_n(x) = 0$ có duy nhất nghiệm $x_n \in (0; 1)$.

2/ Với mỗi $n \in \mathbb{N}^*$, ta có:
$$f_{n+1}(x_n) = \frac{1}{2x_n} + \frac{1}{x_n - 1} + \dots + \frac{1}{x_n - n^2} + \frac{1}{x_n - (n + 1)^2} = \frac{1}{x_n - (n + 1)^2} < 0 \quad (\text{do } x_n \in (0; 1)).$$
Suy ra với mỗi $n \in \mathbb{N}^*$, PT $f_{n+1}(x) = 0$ có duy nhất nghiệm thuộc khoảng $(0; x_n)$, hay $x_{n+1} < x_n\;\forall n \in \mathbb{N}^*$. Dãy $\{x_n\}$ là dãy đơn điệu giảm và bị chặn dưới bởi $0$ nên có giới hạn hữu hạn khi $n \to +\infty$.

---

## Bài 6

*Hãy tìm tất cả các số nguyên dương $n$ thỏa mãn điều kiện $C_{2n}^n = (2n)^k$, trong đó $k$ là số các ước nguyên tố của $C_{2n}^n$.*

**Lời giải.** Giả sử $p$ là một ước nguyên tố của $C_{2n}^n$. Gọi $m$ là số mũ của $p$ trong phân tích chuẩn của $C_{2n}^n$. Ta sẽ chứng minh $p^m \le 2n$.

Giả sử ngược lại, $p^m > 2n$. Khi đó $\left[\dfrac{2n}{p^m}\right] = 0$. Suy ra:
$$m = \left(\left[\frac{2n}{p}\right] - 2\left[\frac{n}{p}\right]\right) + \left(\left[\frac{2n}{p^2}\right] - 2\left[\frac{n}{p^2}\right]\right) + \dots + \left(\left[\frac{2n}{p^{m-1}}\right] - 2\left[\frac{n}{p^{m-1}}\right]\right) \qquad (*)$$
Với $x \in \mathbb{R}$ ta có $2[x] + 2 > 2x \ge [2x] \implies [2x] - 2[x] \le 1$. Do đó từ $(*)$ suy ra $m \le m - 1$, mâu thuẫn $\implies$ đpcm.

Từ kết quả vừa chứng minh ở trên ta được:
$$C_{2n}^n = (2n)^k \iff k = 1 \text{ và } C_{2n}^n = 2n \iff n = 1.$$
