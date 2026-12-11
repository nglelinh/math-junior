---
layout: thtt_article
title: "Về một bất đẳng thức của số nguyên tố"
slug: "01-ve-mot-bat-dang-thuc-cua-so-nguyen-to"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Ngô Duy Ninh"
issue: 125
month: "5–6"
year: 1982
magazine_pages: "1–3"
lang: vi
permalink: /thtt/125/01-ve-mot-bat-dang-thuc-cua-so-nguyen-to/
---

*Các bạn thân mến!*

Một hôm nhân đọc bài báo *«Một tính chất của số $30$»* trong số báo 61 (số 7 + 8 năm 1971), tôi mới nảy sinh ý định viết bài này để trao đổi với các bạn một bất đẳng thức về các số nguyên tố.

Trong số báo đã nêu có đề ra bài toán: *«Tìm tất cả các số tự nhiên $n$, sao cho tất cả các số nguyên tố với $n$ và không quá $n$ đều là số nguyên tố»*. Bài toán này đưa đến chứng minh bất đẳng thức:

$$p_n^2 < p_1 p_2 \dots p_{n-1} \quad \text{với } n \ge 5 \tag{1}$$

trong đó $p_i$ là số nguyên tố thứ $i$.

Tuy nhiên, bất đẳng thức này suy ra dễ dàng từ bất đẳng thức Trêbưsep:

$$p_n < 2 p_{n-1} \tag{2}$$

Nhưng để chứng minh $(2)$ phải dùng đến kiến thức cao cấp trong đó có chuỗi và tích phân xác định. Để giải bài toán đặt ra, ta chỉ cần chứng minh bất đẳng thức $(1)$. Cuối cùng bài báo có viết:

*«Năm 1907, dưới sự hướng dẫn của nhà toán học Đức Mooc-đen, một học sinh đại học là Bông-dơ đã tìm ra cho bất đẳng thức $(1)$ một chứng minh hết sức đơn giản, độc đáo, không những không dùng đến công cụ của toán học cao cấp mà Trêbưsep đã dùng, mà thậm chí không dùng đến kiến thức toán học nào vượt ra ngoài kiến thức số học ở lớp 5! Tất nhiên, chứng minh rất đơn giản này cũng phải một vài ba trang giấy. Các bạn yêu số học hãy thử luyện mình qua việc tìm một cách chứng minh ngắn gọn của bất đẳng thức $(1)$!»*

Sau một thời gian suy nghĩ, tìm tòi, có những lúc tưởng như tuyệt vọng, nhưng cuối cùng tôi đã tìm ra một cách chứng minh bất đẳng thức $(1)$, tuy không đơn giản lắm, nhưng cũng không vượt ra ngoài kiến thức của trường phổ thông. Phần còn lại của bài này trình bày cách chứng minh đó.

Trước hết, ta cần một bổ đề quen thuộc mà có lẽ phần chứng minh bạn đều biết:

**Bổ đề.** Nếu $n! = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k}$ với $p_k \le n < p_{k+1}$ và $p_i$ là số nguyên tố thứ $i$, thì ta có:

$$\alpha_i = \sum_{j=1}^{\infty} \left[ n / p_i^j \right].$$

Chú ý rằng $[x] \le x$, nên ta suy ra:

$$\alpha_i = \sum_{j=1}^{\infty} \left[ n / p_i^j \right] < \sum_{j=1}^{\infty} \left( n / p_i^j \right) = \frac{n}{p_i - 1}.$$

Vì vậy, từ bổ đề ta suy ra được một bất đẳng thức:

$$n! < \left( \prod_{i=1}^{k} p_i^{1/(p_i - 1)} \right)^n \tag{3}$$

Ngoài ra ta lại có bất đẳng thức sau đây:

$$n! > \left( \frac{n + 1}{e} \right)^n \tag{4}$$

Trong đó: $\lim_{n \to \infty} (1 + 1/n)^n = 2{,}718281\dots = e$, là số siêu việt.

Ta dùng phép quy nạp theo $n$ để chứng minh $(4)$. Trước hết chú ý rằng:

$$\left( 1 + \frac{1}{n + 1} \right)^{n + 1} > (1 + 1/n)^n.$$

Thật vậy, áp dụng bất đẳng thức Côsi cho $n + 1$ số dương, gồm $n$ số $(1 + 1/n)$ và một số $1$, ta có:

$$\left( \frac{n(1 + 1/n) + 1}{n + 1} \right)^{n + 1} > (1 + 1/n)^n$$

hay:

$$\left( 1 + \frac{1}{n + 1} \right)^{n + 1} > (1 + 1/n)^n \quad (\text{đpcm}).$$

Vậy, ta suy ra được:

$$e = \lim_{k \to \infty} (1 + 1/k)^k > (1 + 1/n)^n \quad (n = 1, 2, \dots).$$

Trở lại chứng minh $(4)$. Rõ ràng $(4)$ đúng với $n = 1$. Giả sử có:

$$n! > \left( \frac{n + 1}{e} \right)^n$$

thì:

$$(n + 1)! > \left( \frac{n + 1}{e} \right)^n (n + 1).$$

Ta chỉ cần chứng minh:

$$\left( \frac{n + 1}{e} \right)^n (n + 1) > \left( \frac{n + 2}{e} \right)^{n + 1}$$

hay

$$e > \left( 1 + \frac{1}{n + 1} \right)^{n + 1}.$$

Nhưng điều này đúng, như đã chứng minh ở trên, vậy $(4)$ cũng đúng với $n + 1$, do đó $(4)$ đúng với mọi số tự nhiên $n$.

Từ $(3)$ và $(4)$ ta suy ra được:

$$\prod_{i=1}^{k} p_i^{1/(p_i - 1)} > \frac{n + 1}{e} \quad \text{với } p_k \le n < p_{k+1}.$$

Lấy $n = p_{k+1} - 1$ thì ta được bất đẳng thức:

$$p_{k+1} < e \prod_{i=1}^{k} p_i^{1/(p_i - 1)} \tag{5}$$

Ta nhận thấy, từ $(5)$ suy ra được $(1)$ nếu chứng minh được:

$$e^2 \prod_{i=1}^{k} p_i^{2/(p_i - 1)} < \prod_{i=1}^{k} p_i \quad (k \ge 5).$$

Nhưng điều này đúng, bởi vì:

$$p_i^{2/(p_i - 1)} < p_i \quad (i > 2) \qquad \text{và} \qquad e^2 \prod_{i=1}^{5} p_i^{2/(p_i - 1)} < \prod_{i=1}^{5} p_i.$$

Từ $(5)$ ta cũng có thể rút ra một hệ quả khác:

$$p_n < 2^{(n + 4)/2} \tag{6}$$

Thật vậy, rõ ràng $(6)$ đúng với $n < 4$, xét khi $n \ge 4$. Khi đó chú ý rằng vì $(1 + 1/n)^n < e < 3 \le n + 1$ ($n \ge 2$), nên suy ra:

$$2 > \sqrt{3} > \sqrt[3]{4} > \dots > \sqrt[n]{n + 1} > \dots$$

do đó:

$$p_4^{1/(p_4 - 1)} = \sqrt[6]{7} > p_5^{1/(p_5 - 1)} > \dots > p_{n-1}^{1/(p_{n-1} - 1)}.$$

Vậy, $(5)$ suy ra:

$$\begin{aligned}
p_n &< e \prod_{i=1}^{n-1} p_i^{1/(p_i - 1)} \\
&< e \cdot 2\sqrt{3}\cdot \sqrt[4]{5}\cdot (\sqrt[6]{7})^{n - 4} < 2^4 (\sqrt[6]{7})^{n - 4} \\
&< 2^4 (\sqrt{2})^{n - 4} = 2^{(n + 4)/2} \quad (\text{đpcm}).
\end{aligned}$$

Có lẽ bạn sẽ rất khó khăn mới chứng minh được:

$$n! > \left( \prod_{i=1}^{k} p_i^{1/(p_i + 1)} \right)^n \quad \text{với } p_{k+1} > n \ge p_k.$$

Mặt khác, theo bất đẳng thức Côsi ta có:

$$n! < \left( \frac{1 + 2 + \dots + n}{n} \right)^n = \left( \frac{n + 1}{2} \right)^n.$$

Từ hai bất đẳng thức này ta suy ra:

$$\frac{n + 1}{2} > \prod_{i=1}^{k} p_i^{1/(p_i + 1)}.$$

Lấy $n = p_{k+1} - 1$ thì được:

$$p_{k+1} > 2 \prod_{i=1}^{k} p_i^{1/(p_i + 1)}.$$

Như vậy, ta đã tìm ra một bất đẳng thức kẹp cho một số nguyên tố bất kỳ:

$$e \prod_{i=1}^{k} p_i^{1/(p_i - 1)} > p_{k+1} > 2 \prod_{i=1}^{k} p_i^{1/(p_i + 1)} \tag{7}$$

*Các bạn thân mến!* Bất đẳng thức $(7)$ này khó có thể suy ra từ bất đẳng thức $(2)$ của Trêbưsep (việc làm này đối với tôi thì đành chịu bó tay). Mong các bạn hãy suy nghĩ, đào sâu thêm cho bất đẳng thức $(7)$, đồng thời tìm ra những ứng dụng hay của nó trong toán học.
