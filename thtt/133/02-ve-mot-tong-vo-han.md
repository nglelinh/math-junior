---
layout: thtt_article
title: "Về một tổng vô hạn"
slug: "02-ve-mot-tong-vo-han"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Tạ Văn Tự"
issue: 133
month: "9–10"
year: 1983
magazine_pages: "3–5"
lang: vi
permalink: /thtt/133/02-ve-mot-tong-vo-han/
---

Tổng vô hạn (số hạng) $T = 1 + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{n^2} + \dots$ là giới hạn của tổng hữu hạn $T_n = 1 + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{n^2}$ khi $n \to \infty$. Tổng vô hạn này được gắn với tên tuổi của hai nhà toán học Thụy Sĩ: **I-a-cốp Béc-nu-li** (1654–1705) và **Lê-ô-na Ơ-le** (1707–1783). I-a-cốp Béc-nu-li nổi tiếng một phần do đã phát minh ra và tính được giá trị của nhiều tổng vô hạn. Tổng vô hạn các nghịch đảo của các số bình phương trên cũng do ông đề xuất nhưng để tìm giá trị của tổng vô hạn đó, ông hoàn toàn bị bất lực. Có lần Béc-nu-li viết: *«Cho đến nay, tôi đã cố gắng nhiều nhưng vẫn không tìm ra. Ai tìm được và cho biết thì tôi xin cảm ơn vô cùng»*. Lê-ô-na Ơ-le là học trò của I-ô-gan Béc-nu-li (1667–1748), em trai của I-a-cốp; đã tập trung nhiều thời gian vào tính giá trị của tổng vô hạn trên. Sau nhiều lần chỉ tìm được các giá trị gần đúng, cuối cùng ông đã tìm ra được giá trị đúng bằng một phương pháp cực kỳ táo bạo.[^1]

Xét phương trình đại số bậc $n$:

$$a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1} x + a_n = 0, \qquad a_0 \ne 0$$

có $n$ nghiệm $\alpha_1, \alpha_2, \dots, \alpha_n$ khác không. Theo định lý Vi-ét ta có:

$$\alpha_1 \alpha_2 \dots \alpha_n = (-1)^n \frac{a_n}{a_0},$$

do vậy $a_n \ne 0$ và ta viết được:

$$\begin{aligned}
a_0 x^n + a_1 x^{n-1} + \dots + a_n &= a_0 (x - \alpha_1) \dots (x - \alpha_n) \\
&= a_n \frac{(x - \alpha_1) \dots (x - \alpha_n)}{(-1)^n \alpha_1 \alpha_2 \dots \alpha_n} \\
&= a_n \left(1 - \frac{x}{\alpha_1}\right)\left(1 - \frac{x}{\alpha_2}\right) \dots \left(1 - \frac{x}{\alpha_n}\right). \qquad (1)
\end{aligned}$$

Bằng phương pháp đồng nhất hệ số, so sánh các hệ số ứng với $x$, ta có

$$a_{n-1} = -a_n \left(\frac{1}{\alpha_1} + \frac{1}{\alpha_2} + \dots + \frac{1}{\alpha_n}\right). \qquad (2)$$

Lại xét phương trình bậc $2n$ dạng:

$$b_n - b_{n-1} x^2 + \dots + (-1)^n b_0 x^{2n} = 0$$

có $2n$ nghiệm khác không $\alpha_1, -\alpha_1, \alpha_2, -\alpha_2, \dots, \alpha_n, -\alpha_n$. Thế thì, tương tự $(1)$ ta có:

$$\begin{aligned}
b_n - b_{n-1} x^2 + \dots + (-1)^n b_0 x^{2n}
&= b_n \left(1 - \frac{x}{\alpha_1}\right)\left(1 + \frac{x}{\alpha_1}\right) \dots \left(1 - \frac{x}{\alpha_n}\right)\left(1 + \frac{x}{\alpha_n}\right) \\
&= b_n \left(1 - \frac{x^2}{\alpha_1^2}\right)\left(1 - \frac{x^2}{\alpha_2^2}\right) \dots \left(1 - \frac{x^2}{\alpha_n^2}\right), \qquad (3)
\end{aligned}$$

và tương tự $(2)$ ta có:

$$b_{n-1} = b_n \left(\frac{1}{\alpha_1^2} + \frac{1}{\alpha_2^2} + \dots + \frac{1}{\alpha_n^2}\right). \qquad (4)$$

Bây giờ Ơ-le xét phương trình $\sin x = 0$ hay ở dạng khai triển theo bậc của $x$ là phương trình đại số bậc vô hạn:

$$\frac{x}{1!} - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots = 0. \qquad (5)$$

Nó có vô hạn nghiệm $0, \pi, -\pi, 2\pi, -2\pi, \dots$. Sau khi bỏ nghiệm $0$ đi và chia vế trái của $(5)$ cho $x$ ta có phương trình:

$$1 - \frac{x^2}{6} + \frac{x^4}{5!} - \frac{x^6}{7!} + \dots = 0$$

với vô hạn nghiệm $\pi, -\pi, 2\pi, -2\pi, \dots$. Đến đây Ơ-le áp dụng tương tự kết quả như trường hợp hữu hạn, theo $(3)$ có:

$$1 - \frac{x^2}{6} + \frac{x^4}{5!} - \frac{x^6}{7!} + \dots = \left(1 - \frac{x^2}{\pi^2}\right)\left(1 - \frac{x^2}{4\pi^2}\right) \dots \left(1 - \frac{x^2}{n^2 \pi^2}\right) \dots$$

và theo $(4)$ có:

$$\frac{1}{6} = \frac{1}{\pi^2} + \frac{1}{4\pi^2} + \dots + \frac{1}{n^2 \pi^2} + \dots$$

hay:

$$T = 1 + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{n^2} + \dots = \frac{\pi^2}{6}. \qquad (6)$$

Sau khi tìm ra kết quả, mặc dù có nhiều cơ sở để tin vào phát minh của mình nhưng ông vẫn thấy kết luận của mình là táo bạo vì thiếu cơ sở đảm bảo các kết quả $(3)$ và $(4)$ trong trường hợp phương trình bậc hữu hạn vẫn đúng cho trường hợp phương trình bậc vô hạn $(5)$. Về sau, toán học cao cấp đã xác nhận tính đúng đắn của kết luận $(6)$, nhưng với kiến thức không sơ cấp. Dưới đây sẽ chứng minh kết quả $(6)$ bằng phương pháp dễ hiểu và với kiến thức sơ cấp.

Sử dụng công thức Moa-vrơ ($i = \sqrt{-1}$) và khai triển nhị thức Niu-tơn ta có:

$$\begin{aligned}
\cos n\alpha + i\sin n\alpha &= (\cos\alpha + i\sin\alpha)^n = \sum_{j=0}^{n} C_n^j (i\sin\alpha)^j \cos^{n-j}\alpha \\
&= \left(\cos^n\alpha - C_n^2 \cos^{n-2}\alpha \sin^2\alpha + C_n^4 \cos^{n-4}\alpha \sin^4\alpha - \dots\right) \\
&\quad + i\left(C_n^1 \cos^{n-1}\alpha \sin\alpha - C_n^3 \cos^{n-3}\alpha \sin^3\alpha + \dots\right).
\end{aligned}$$

Từ đó suy ra

$$\sin n\alpha = C_n^1 \cos^{n-1}\alpha \sin\alpha - C_n^3 \cos^{n-3}\alpha \sin^3\alpha + C_n^5 \cos^{n-5}\alpha \sin^5\alpha - \dots \qquad (7)$$

Sử dụng $(7)$ thay $n$ bằng $(2n+1)$ ta có:

$$\begin{aligned}
\sin(2n+1)\alpha &= C_{2n+1}^1 \cos^{2n}\alpha \sin\alpha - C_{2n+1}^3 \cos^{2n-2}\alpha \sin^3\alpha + C_{2n+1}^5 \cos^{2n-4}\alpha \sin^5\alpha - \dots \\
&= \sin^{2n+1}\alpha \left(C_{2n+1}^1 \operatorname{cotg}^{2n}\alpha - C_{2n+1}^3 \operatorname{cotg}^{2n-2}\alpha + C_{2n+1}^5 \operatorname{cotg}^{2n-4}\alpha - \dots\right). \qquad (8)
\end{aligned}$$

Ta thấy $n$ giá trị $\alpha_i = \frac{i\pi}{2n+1}$, $i = 1, \dots, n$ là nghiệm của phương trình $\sin(2n+1)\alpha = 0$ nhưng không có giá trị nào trong đó là nghiệm của phương trình $\sin\alpha = 0$, nên từ $(8)$ ta có $n$ giá trị $\alpha_i$ trên cũng là nghiệm của phương trình:

$$C_{2n+1}^1 \operatorname{cotg}^{2n}\alpha - C_{2n+1}^3 \operatorname{cotg}^{2n-2}\alpha + C_{2n+1}^5 \operatorname{cotg}^{2n-4}\alpha - \dots = 0$$

hay $n$ giá trị $x_i = \operatorname{cotg}^2 \frac{i\pi}{2n+1}$, $i = 1, \dots, n$ là nghiệm của phương trình đại số bậc $n$:

$$C_{2n+1}^1 x^n - C_{2n+1}^3 x^{n-1} + C_{2n+1}^5 x^{n-2} - \dots = 0.$$

Vì thế theo định lý Vi-ét ta có:

$$\operatorname{cotg}^2 \frac{\pi}{2n+1} + \operatorname{cotg}^2 \frac{2\pi}{2n+1} + \dots + \operatorname{cotg}^2 \frac{n\pi}{2n+1} = \frac{C_{2n+1}^3}{C_{2n+1}^1} = \frac{n(2n-1)}{3}. \qquad (9)$$

Khi áp dụng công thức $1 + \operatorname{cotg}^2\alpha = \frac{1}{\sin^2\alpha}$, từ $(9)$ ta có:

$$\sum_{i=1}^{n} \frac{1}{\sin^2 \frac{i\pi}{2n+1}} = n + \sum_{i=1}^{n} \operatorname{cotg}^2 \frac{i\pi}{2n+1} = n + \frac{n(2n-1)}{3} = \frac{2n(n+1)}{3}. \qquad (10)$$

Lại có: $0 < \sin\alpha < \alpha < \operatorname{tg}\alpha$ hay $\frac{1}{\sin\alpha} > \frac{1}{\alpha} > \operatorname{cotg}\alpha > 0$, ở đó $0 < \alpha < \frac{\pi}{2}$, nên với $\alpha = \frac{i\pi}{2n+1}$, $i = 1, \dots, n$ ta có:

$$\frac{1}{\sin^2 \frac{i\pi}{2n+1}} > \left(\frac{2n+1}{i\pi}\right)^2 > \operatorname{cotg}^2 \frac{i\pi}{2n+1}.$$

Do vậy:

$$\sum_{i=1}^{n} \frac{1}{\sin^2 \frac{i\pi}{2n+1}} > \sum_{i=1}^{n} \left(\frac{2n+1}{i\pi}\right)^2 > \sum_{i=1}^{n} \operatorname{cotg}^2 \frac{i\pi}{2n+1}.$$

Theo $(9)$, $(10)$ ta có:

$$\frac{2n(n+1)}{3} > \left(\frac{2n+1}{\pi}\right)^2 \sum_{i=1}^{n} \frac{1}{i^2} > \frac{n(2n-1)}{3}$$

hay

$$\frac{2n(n+1)}{(2n+1)^2} \cdot \frac{\pi^2}{3} > T_n > \frac{n(2n-1)}{(2n+1)^2} \cdot \frac{\pi^2}{3}. \qquad (11)$$

Từ $(11)$, theo định lý giới hạn, ta có

$$T = \lim_{n \to \infty} T_n = \frac{\pi^2}{6}.$$

Tới đây, cách giải này chắc sẽ làm vừa lòng nhiều bạn trẻ yêu toán. Để có được cách giải đó, điều đầu tiên xuất phát từ ý nghĩ về bài toán đó là: mặc dù Béc-nu-li còn gặp khó khăn, mặc dù bài toán đó được giải bằng phương pháp không sơ cấp... nhưng vẫn dám làm và tin tưởng rằng sẽ tìm được phương pháp mới tốt hơn và phù hợp đối với kiến thức của mình.

Đó là tư tưởng tiến công trong học tập!

[^1]: Mười năm sau khi có dịp quay lại vấn đề này, Ơ-le đã tìm được một phương pháp tin cậy để tính tổng vô hạn đó.
