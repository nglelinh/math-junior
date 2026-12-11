---
layout: thtt_article
title: "Một số tính chất của dãy số {uₙ} = {1 + 1/2 + ... + 1/n}"
slug: "07-mot-so-tinh-chat-cua-day-so"
section: "Bạn đọc tìm tòi"
author: "Dương Quốc Việt (Cao đẳng Sư phạm Tây Bắc)"
issue: 125
month: "5–6"
year: 1982
magazine_pages: "15–16"
lang: vi
permalink: /thtt/125/07-mot-so-tinh-chat-cua-day-so/
---

Việc tìm hiểu những tính chất của một dãy số là một đề tài hấp dẫn đối với các bạn trẻ yêu toán. Sau đây, tôi xin trình bày một số tính chất của dãy số $\{u_n\} = \{1 + 1/2 + \dots + 1/n\}$.

**Tính chất 1.** $u_n$ ($n \ge 2$) không phải là một số nguyên.

*Chứng minh:* Nhận xét rằng mọi số nguyên đều có dạng $2^k \cdot u$ ($u$ lẻ, $k \ge 0$). Gọi $A$ là tập hợp tất cả các số có dạng $2^l$ không vượt quá $n$ ($n \ge 2$). Bao giờ cũng có $2^{l_0}$ là số lớn nhất trong các số thuộc $A$. Ta sẽ chứng minh mọi số $\le n$ khi quy về dạng $2^p \cdot q$ ($q$ lẻ) mà $2^p \cdot q \ne 2^{l_0}$ thì $p < l_0$.

Thật vậy, giả sử $p \ge l_0$:

- Nếu $q = 1$ thì $2^p > 2^{l_0}$ (mâu thuẫn với $2^{l_0}$ lớn nhất).
- Nếu $q \ge 3$ thì $n \ge 2^p \cdot q > 2^{p + 1} > 2^{l_0}$ (mâu thuẫn với $2^{l_0}$ lớn nhất).

Giả sử $u_n$ là số nguyên thì $\dfrac{u_n \cdot 2^{l_0} - 1}{2^{l_0}}$ tối giản. Phân số

$$1 + \frac{1}{2} + \dots + \frac{1}{2^{l_0} - 1} + \frac{1}{2^{l_0} + 1} + \dots + \frac{1}{n}$$

có mẫu số là BSCNN của các số $2, 3, \dots, 2^{l_0} - 1, 2^{l_0} + 1, \dots, n$. Theo chứng minh trên, BSCNN của chúng có dạng $2^k \cdot q$ ($q$ lẻ) và $k < l_0$. Do phân số này bằng phân số tối giản trên, suy ra $2^k \cdot q \vdots 2^{l_0}$ hay $2^k \vdots 2^{l_0}$, suy ra $k \ge l_0$, đi đến mâu thuẫn. Vậy $u_n$ ($n \ge 2$) không thể là số nguyên.

Hơn thế nữa, có thể chứng minh được rằng $u_n$ ($n \ge 2$) là một phân số có tử số lẻ và mẫu số chẵn.

Chúng ta khó có thể tính được $u_n$ phải chăng vì biểu thức của nó khá phức tạp? Điều đó được thể hiện ở ít nhất một tính chất sau đây:

**Tính chất 2.** Có thể coi $u_n$ như là một hàm số của biến số tự nhiên $n$, ta sẽ chứng minh rằng $u_n$ không phải là hàm số hữu tỉ đối với $n$.

Để chứng minh tính chất 2, ta dùng hai bổ đề sau:

**Bổ đề 1.** $\displaystyle\lim_{n \to \infty} u_n = \infty$.

*Thật vậy,* vì $u_1 < u_2 < \dots < u_n < \dots$, cho nên $\lim_{n \to \infty} u_n$ hoặc là $\infty$, hoặc là số hữu hạn $\alpha$ nào đó. Giả sử $\lim_{n \to \infty} u_n = \alpha$ ($\alpha \ne \infty$). Ta có:

$$\begin{aligned}
\alpha &= 1 + \frac{1}{2} + \dots + \frac{1}{n} + \dots \\
&= \left(1 + \frac{1}{3} + \frac{1}{5} + \dots + \frac{1}{2k - 1} + \dots\right) + \left(\frac{1}{2} + \frac{1}{4} + \frac{1}{6} + \dots + \frac{1}{2k} + \dots\right) \\
&> 2\left(\frac{1}{2} + \frac{1}{4} + \frac{1}{6} + \dots + \frac{1}{2k} + \dots\right) = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n} + \dots = \alpha
\end{aligned}$$

đi đến $\alpha > \alpha$ là điều vô lý! Vậy $\lim_{n \to \infty} u_n = \infty$.

**Bổ đề 2.** $1 + \dfrac{1}{2} + \dots + \dfrac{1}{n} < 2\sqrt{n}$.

Dễ thấy bất đẳng thức trên đúng với $n = 1, 2$. Giả sử bất đẳng thức đã đúng với $n = k$, ta chứng minh nó cũng đúng với $n = k + 1$. Thật vậy, từ giả thiết quy nạp, suy ra:

$$1 + \frac{1}{2} + \dots + \frac{1}{k} + \frac{1}{k + 1} < 2\sqrt{k} + \frac{1}{k + 1}.$$

Do $k + 1 > \sqrt{k + 1}$ nên $\dfrac{1}{k + 1} < \dfrac{1}{\sqrt{k + 1}}$. Vậy ta có:

$$2\sqrt{k} + \frac{1}{k + 1} < 2\sqrt{k} + \frac{1}{\sqrt{k + 1}} \tag{*}$$

Mặt khác, $4k + \dfrac{1}{k + 1} > 4k$, tức là:

$$\left(2\sqrt{k + 1} - \frac{1}{\sqrt{k + 1}}\right)^2 > 4k \iff 2\sqrt{k + 1} - \frac{1}{\sqrt{k + 1}} > 2\sqrt{k}.$$

Vậy ta có:

$$2\sqrt{k} + \frac{1}{\sqrt{k + 1}} < 2\sqrt{k + 1} \tag{**}$$

Từ $(*)$ và $(**)$ suy ra $2\sqrt{k} + \dfrac{1}{k + 1} < 2\sqrt{k + 1}$. Từ đó ta có:

$$1 + \frac{1}{2} + \dots + \frac{1}{k} + \frac{1}{k + 1} < 2\sqrt{k + 1} \quad (\text{đpcm}).$$

Ta chuyển sang chứng minh tính chất 2. Giả sử trái lại, $u_n$ là hàm số hữu tỉ của $n$:

$$u_n = \frac{a_m n^m + a_{m-1} n^{m-1} + \dots + a_1 n + a_0}{b_k n^k + b_{k-1} n^{k-1} + \dots + b_1 n + b_0} \qquad (a_m \ne 0,\, b_k \ne 0).$$

Vì $\lim_{n \to \infty} u_n = \infty$ (theo bổ đề 1), nên suy ra $m > k$.

$$\lim_{n \to \infty} \frac{u_n}{n} = \lim_{n \to \infty} \frac{a_m n^m + a_{m-1} n^{m-1} + \dots + a_1 n + a_0}{b_k n^{k+1} + b_{k-1} n^k + \dots + b_1 n^2 + b_0 n}.$$

Ta có $\lim_{n \to \infty} (u_n / n) \le \lim_{n \to \infty} (2\sqrt{n}/n)$ (do bổ đề 2), $\lim_{n \to \infty} (u_n / n) \ge 0$ ($u_n > 0$), còn $\lim_{n \to \infty} (2\sqrt{n}/n) = 0$, nên ta có:

$$\lim_{n \to \infty} \frac{u_n}{n} = \lim_{n \to \infty} \frac{a_m n^m + a_{m-1} n^{m-1} + \dots + a_1 n + a_0}{b_k n^{k+1} + b_{k-1} n^k + \dots + b_1 n^2 + b_0 n} = 0.$$

Suy ra $m < k + 1$. Kết hợp lại, ta có $k < m < k + 1$, mâu thuẫn! Vậy $u_n$ không phải là hàm số hữu tỉ của $n$.

*Các bạn thân mến!*

Ngay cả đến Ơ-le, nhà toán học Thụy Sĩ vĩ đại, người đã có đến 544 công trình toán học lớn nhỏ, người làm toán đến hơi thở cuối cùng, cũng không lập được biểu thức cho $u_n$, mà chỉ mới chứng minh được rằng:

$$\lim_{n \to \infty} (u_n - \ln n) = c \quad (c \text{ là hằng số}).$$

Hằng số đó được gọi là **hằng số Ơ-le**. Đó là một số $c = 0{,}577\dots$ ($\ln n$ là lôgarit cơ số $e$ của $n$, $e$ là số vô tỉ bằng $2{,}718\dots$). Điều này chỉ nói lên rằng ở những số $n$ lớn thì $u_n \approx \ln n + c$.

Xung quanh dãy số $\{u_n\}$ còn có biết bao bài toán lý thú khác nữa, chẳng hạn:

- Với $p$ là số nguyên tố, $p \ge 3$ *(nguyên bản)*, thì $u_p = r/s$ và $r - s \vdots p^3$.
- $\dfrac{1}{2} < u_n + u_m - u_{nm} \le 1$.
- $\dfrac{u_1^2}{1^2} + \dfrac{u_2^2}{2^2} + \dfrac{u_3^2}{3^2} + \dots + \dfrac{u_n^2}{n^2} + \dots = \dfrac{17\pi^4}{360}$.

Việc giải những bài toán này nói chung không đơn giản.
