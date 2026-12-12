---
layout: thtt_article
title: "Giới hạn của một dãy số dạng trung bình và ứng dụng"
slug: "08-gioi-han-cua-mot-day-so-dang-trung-binh-va-ung-dung"
section: "Bạn đọc tìm tòi"
author: "Võ Quốc Bá Cẩn (Hà Nội)"
issue: 452
month: "02"
year: 2015
magazine_pages: "12–15, 27"
pages: "12–15, 27"
lang: vi
permalink: /thtt/452/08-gioi-han-cua-mot-day-so-dang-trung-binh-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/photos/header-timtoi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

*Trong bài viết này, chúng tôi sẽ trình bày kết quả tổng quát cho một bài toán giới hạn của dãy số dạng trung bình và các ứng dụng của nó trong các bài toán tính giới hạn dãy số.*

## 1. Lời dẫn

**Bài 1.** *Cho dãy số $(u_n)$ bị chặn dưới và thỏa mãn $u_{n+2} \le \dfrac{u_{n+1} + u_n}{2}, \forall n = 1, 2, \dots$ Chứng minh rằng dãy $(u_n)$ hội tụ.*

Sử dụng phương pháp dãy phụ max–min, ta mở rộng Bài 1 thành kết quả tổng quát sau:

**Bài 2 (Tổng quát hóa của Bài 1).** *Cho $k$ là một số nguyên dương và $\alpha_1, \alpha_2, \dots, \alpha_k$ là các số thực dương có tổng bằng $1$. Xét dãy số $(u_n)$ bị chặn dưới thỏa mãn tính chất:*

$$u_{n+k} \le \alpha_1 u_n + \alpha_2 u_{n+1} + \dots + \alpha_k u_{n+k-1}$$

*với mọi $n \in \mathbb{N}^*$. Chứng minh rằng $(u_n)$ hội tụ.*

## 2. Lời giải bài toán tổng quát

Đặt $A_n = \max\{u_n, u_{n+1}, \dots, u_{n+k-1}\}$. Khi đó, dễ thấy dãy $(A_n)$ cũng bị chặn dưới và:

$$A_n \ge \alpha_1 u_n + \alpha_2 u_{n+1} + \dots + \alpha_k u_{n+k-1} \ge u_{n+k} \tag{*}$$

với mọi $n = 1, 2, \dots$ Do vậy $A_n = \max\{u_n, u_{n+1}, \dots, u_{n+k-1}, u_{n+k}\} \ge \max\{u_{n+1}, \dots, u_{n+k-1}, u_{n+k}\} = A_{n+1}$. Kết quả này cho thấy $(A_n)$ là dãy giảm và bị chặn dưới, nên hội tụ về một hằng số $A$ nào đó. Với mỗi $\varepsilon > 0$, tồn tại $n_0$ đủ lớn để:

$$A - \varepsilon < A_n < A + \varepsilon, \quad \forall n \ge n_0. \tag{1}$$

Ta sẽ chứng minh $(u_n)$ cũng hội tụ về $A$. Từ (1), suy ra $u_n \le A_n < A + \varepsilon, \forall n \ge n_0$. Đặt $K = \max\left\{\dfrac{2 - \alpha_1}{\alpha_1}, \dots, \dfrac{2 - \alpha_k}{\alpha_k}\right\}$. Ta chứng minh:

$$u_n > A - K\varepsilon, \quad \forall n \ge n_0 + k - 1. \tag{2}$$

Nếu $u_n \ge A - \varepsilon$ thì (2) hiển nhiên đúng do $K > 1$. Giả sử có $n \ge n_0 + k - 1$ mà $u_n < A - \varepsilon$. Khi đó trong các số $u_{n+1}, \dots, u_{n+k-1}$ phải có ít nhất một số lớn hơn $A - \varepsilon$ (do (1)). Gọi số đó là $u_{n+m}$. Chú ý rằng $n + m - k \ge n_0$, ta có $u_{n+m-k}, \dots, u_{n+m-1} < A + \varepsilon$. Suy ra:

$$u_{n+m} \le \sum_{i=1, \, i \ne k+1-m}^k \alpha_i u_{n+m-k+i-1} + \alpha_{k+1-m} u_n < (1 - \alpha_{k+1-m})(A + \varepsilon) + \alpha_{k+1-m} u_n.$$

Từ đó

$$u_n > \frac{u_{n+m} - (1 - \alpha_{k+1-m})(A + \varepsilon)}{\alpha_{k+1-m}} > \frac{A - \varepsilon - (1 - \alpha_{k+1-m})(A + \varepsilon)}{\alpha_{k+1-m}} = A - \frac{2 - \alpha_{k+1-m}}{\alpha_{k+1-m}}\varepsilon \ge A - K\varepsilon.$$

Như vậy $A - K\varepsilon < u_n < A + \varepsilon < A + K\varepsilon, \forall n \ge n_1 = n_0 + k - 1$. Đặt $\varepsilon' = K\varepsilon$, suy ra $|u_n - A| < \varepsilon'$, tức $\lim u_n = A$.

*Nhận xét:* Nếu dãy $(u_n)$ bị chặn dưới bởi $0$ thì ta có thể thay giả thiết thành $\alpha_1 + \alpha_2 + \dots + \alpha_k < 1$, khi đó $\lim u_n = 0$. Ngược lại, kết quả không còn đúng nếu thay $\alpha_i > 0$ thành $\alpha_i \ge 0$ (ví dụ $k = 2, \alpha_1 = 1, \alpha_2 = 0$, $u_{2n} = 1, u_{2n-1} = 2$ phân kỳ).

## 3. Một số bài toán ứng dụng

**Bài 3.** *Xét dãy $(u_n)$ xác định bởi $u_1 = u_2 = 1$ và $u_{n+2} = \dfrac{2u_{n+1} + u_n}{5}, \forall n \in \mathbb{N}^*$. Chứng minh $(u_n)$ có giới hạn hữu hạn và tìm giới hạn đó.*

*Lời giải.* Dễ thấy $u_n > 0, \forall n \in \mathbb{N}^*$. Áp dụng Bài 2 với $k = 2, \alpha_1 = \dfrac{1}{5}, \alpha_2 = \dfrac{2}{5}, \alpha_1 + \alpha_2 < 1$, ta thu được $\lim u_n = 0$. $\square$

**Bài 4.** *Cho dãy $(u_n)$ thỏa mãn $u_1, u_2, u_3 \in (0, 1)$ và $u_{n+3} = \dfrac{u_{n+2}^2 + u_n^2}{3}, \forall n \in \mathbb{N}^*$. Tìm $\lim u_n$.*

*Lời giải.* Dễ thấy $0 < u_n < 1, \forall n \in \mathbb{N}^*$, nên $u_{n+3} < \dfrac{u_{n+2} + u_n}{3} < \dfrac{u_{n+2} + u_{n+1} + u_n}{3}$. Theo Bài 2 với $k = 3, \alpha_1 = \alpha_2 = \alpha_3 = \dfrac{1}{3}$, dãy hội tụ về $A \in [0, 1]$ thỏa $A = \dfrac{2}{3}A^2 \Rightarrow A = 0$. Vậy $\lim u_n = 0$. $\square$

**Bài 5.** *Cho dãy số dương $(u_n)$ thỏa mãn $u_{n+3} = \sqrt{u_n + u_{n+2}}, \forall n = 1, 2, \dots$ Chứng minh $(u_n)$ có giới hạn hữu hạn và tìm giới hạn đó.*

*Lời giải.* Trước hết chứng minh tồn tại $n_0$ để $u_{n_0} \ge 1$ (nếu $u_n < 1 \; \forall n$ thì $u_{n+3} = \sqrt{u_n + u_{n+2}} > u_n + u_{n+2} > u_{n+2}$, dãy tăng bị chặn trên bởi $1$, nên hội tụ về $A \in (0, 1]$, vô lí vì $A = 0$ hoặc $A = 2$). Từ đó $u_{n_0+3}, u_{n_0+4}, u_{n_0+5} > 1$; không mất tổng quát giả sử $u_1, u_2, u_3 > 1$, suy ra $u_n > 1 \; \forall n$. Khi đó:

$$|u_{n+3} - 2| = \frac{|u_n + u_{n+2} - 4|}{\sqrt{u_n + u_{n+2}} + 2} \le \frac{|u_n - 2| + |u_{n+2} - 2|}{3}.$$

Đặt $v_n = |u_n - 2| \ge 0$, ta có $v_{n+3} \le \dfrac{1}{3}v_n + \dfrac{1}{6}v_{n+1} + \dfrac{1}{3}v_{n+2}$. Áp dụng Bài 2 với $\alpha_1 + \alpha_2 + \alpha_3 = \dfrac{5}{6} < 1$, suy ra $\lim v_n = 0 \Rightarrow \lim u_n = 2$. $\square$

**Bài 6 (Chọn Đội tuyển TP. Hà Nội, 2013).** *Cho dãy $(u_n)$ thỏa mãn $u_1, u_2 \in (0, 1)$ và $u_{n+2} = \dfrac{1}{5}u_{n+1}^3 + \dfrac{4}{5}\sqrt[3]{u_n}, \forall n \ge 1$. Tìm $\lim u_n$.*

*Lời giải.* Dễ thấy $0 < u_n < 1$. Theo AM–GM: $u_{n+2} \ge \sqrt[5]{u_{n+1}^3 (\sqrt[3]{u_n})^4} = u_{n+1}^{3/5} u_n^{4/15}$. Đặt $v_n = -\ln u_n > 0$ ta có $v_{n+2} \le \dfrac{3}{5}v_{n+1} + \dfrac{4}{15}v_n$. Vì $\dfrac{3}{5} + \dfrac{4}{15} = \dfrac{13}{15} < 1$, suy ra $\lim v_n = 0 \Rightarrow \lim u_n = 1$. $\square$

**Bài 7 (Trường Đông TH miền Nam, 2013).** *Cho dãy $(a_n)$ xác định bởi $a_1 = \dfrac{1}{3}, a_2 = \dfrac{2}{7}$ và $a_{n+1} = \dfrac{1}{2} + \dfrac{a_n}{3} + \dfrac{a_{n-1}^2}{6}, \forall n \ge 2$. Tìm $\lim a_n$.*

*Lời giải.* Dễ thấy $0 < a_n < 1$. Đặt $v_n = 1 - a_n > 0$, ta có $v_{n+2} = \dfrac{1}{3}v_{n+1} + \dfrac{1 + a_n}{6}v_n < \dfrac{1}{3}v_{n+1} + \dfrac{1}{3}v_n$. Theo Bài 2, $\lim v_n = 0 \Rightarrow \lim a_n = 1$. $\square$

**Bài 8 (Chọn Đội tuyển TP. Hồ Chí Minh, 2014).** *Cho dãy $(x_n)$ thỏa mãn $x_1 = 1, x_2 = 2014$ và $x_{n+2} = \sqrt[3]{x_{n+1}^2 x_n}, \forall n \ge 1$. Tìm $\lim x_n$.*

*Lời giải.* Ta có $x_n \ge 1$. Đặt $v_n = \ln x_n$, ta có $v_1 = 0, v_2 = \ln 2014$ và $v_{n+2} = \dfrac{2}{3}v_{n+1} + \dfrac{1}{3}v_n$. Theo Bài 2, $(v_n)$ hội tụ. Mặt khác $3v_{n+2} + v_{n+1} = 3v_{n+1} + v_n = \dots = 3v_2 + v_1$, suy ra $\lim v_n = \dfrac{3}{4}\ln 2014 \Rightarrow \lim x_n = 2014^{3/4}$. $\square$

**Bài 9 (Romanian TST, 2004).** *Tìm tất cả các đơn ánh $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn $f(f(n)) \le \dfrac{f(n) + n}{2}, \forall n \in \mathbb{N}^*$.*

*Lời giải.* Cố định $n$ và đặt $u_0 = n, u_m = f_m(n)$ ($m$ lần $f$). Bằng quy nạp $u_{m+2} \le \dfrac{u_{m+1} + u_m}{2}$, và $u_m \ge 1$, nên $(u_m)$ hội tụ về $A$. Do $u_m \in \mathbb{N}^*$, tồn tại $m_0$ để $u_{m_0} = u_{m_0+1} \Leftrightarrow f_{m_0}(n) = f_{m_0}(f(n))$. Vì $f$ đơn ánh nên $f_{m_0}$ đơn ánh, suy ra $f(n) = n, \forall n \in \mathbb{N}^*$. $\square$

**Bài 10 (Chọn Đội tuyển Bắc Ninh, 2014).** *Dãy $(x_n)$ xác định bởi $x_1 = \dfrac{4}{5}, x_2 = \dfrac{9}{10}$ và $x_{n+2} = \sqrt{x_{n+1}} + \sqrt[3]{x_n}, \forall n \in \mathbb{N}^*$. Tìm $\lim x_n$.*

*Lời giải.* Dễ thấy $x_n > 1, \forall n \ge 3$. Gọi $a > 1$ là nghiệm dương duy nhất của PT $a^4 = a + 1$ (suy ra $a^6 = a^3 + a^2$). Khi đó với $n \ge 3$:

$$|x_{n+2} - a^6| \le |\sqrt{x_{n+1}} - a^3| + |\sqrt[3]{x_n} - a^2| = \frac{|x_{n+1} - a^6|}{\sqrt{x_{n+1}} + a^3} + \frac{|x_n - a^6|}{\sqrt[3]{x_n^2} + a^2\sqrt[3]{x_n} + a^4} \le \frac{1}{2}|x_{n+1} - a^6| + \frac{1}{3}|x_n - a^6|.$$

Đặt $v_n = |x_n - a^6| \ge 0$, áp dụng Bài 2 với $\alpha_1 = \dfrac{1}{2}, \alpha_2 = \dfrac{1}{3}$, ta có $\lim v_n = 0 \Rightarrow \lim x_n = a^6$. $\square$

**Bài 11 (Việt Nam TST, 1990).** *Cho bốn số thực dương $a, b, A, B$. Xét dãy $(x_n)$ xác định bởi $x_1 = a, x_2 = b$ và $x_{n+2} = A\sqrt[3]{x_{n+1}^2} + B\sqrt[3]{x_n^2}, \forall n \ge 1$. Tìm $\lim x_n$.*

*Lời giải.* Đặt $x_n = (A + B)^3 u_n$ và $\alpha = \dfrac{A}{A + B}, \beta = \dfrac{B}{A + B}$ ($\alpha + \beta = 1$), ta có $u_{n+2} = \alpha\sqrt[3]{u_{n+1}^2} + \beta\sqrt[3]{u_n^2}$. Đặt $M = \min\{u_1, u_2, 1\}$, bằng quy nạp $u_n \ge M \; \forall n$. Đặt $v_n = |u_n - 1| \ge 0$, ta có:

$$v_{n+2} \le \alpha\left|\sqrt[3]{u_{n+1}^2} - 1\right| + \beta\left|\sqrt[3]{u_n^2} - 1\right| \le \frac{\alpha(u_{n+1} + 1)}{2u_{n+1} + 1}v_{n+1} + \frac{\beta(u_n + 1)}{2u_n + 1}v_n \le \frac{\alpha(M + 1)}{2M + 1}v_{n+1} + \frac{\beta(M + 1)}{2M + 1}v_n.$$

Do $\dfrac{M + 1}{2M + 1} < 1$, áp dụng Bài 2 ta thu được $\lim v_n = 0 \Rightarrow \lim x_n = (A + B)^3$ (trong bản in ghi $(A+B)^6$, giá trị đúng theo phép đặt $x_n = (A+B)^3 u_n$ là $(A + B)^3$). $\square$

## Bài tập tự luyện

1. *(Việt Nam TST, 1991)* Dãy số $(x_n)$ được xác định bởi $x_1 = x_4 = 1, x_2 = x_3 = 9$ và $x_{n+4} = \sqrt[4]{x_n x_{n+1} x_{n+2} x_{n+3}}, \forall n = 1, 2, \dots$ Chứng minh dãy $(x_n)$ có giới hạn hữu hạn và tìm giới hạn đó.
2. *(TH&TT, 2010)* Cho $a, b \in (0, 1)$. Dãy số $(u_n)$ được xác định bởi $u_0 = a, u_1 = b$ và $u_{n+2} = \dfrac{1}{2010}u_{n+1}^4 + \dfrac{2009}{2010}\sqrt[4]{u_n}, \forall n = 1, 2, \dots$ Chứng minh dãy $(u_n)$ có giới hạn hữu hạn và tìm giới hạn đó.
3. Cho dãy $(x_n)$ thỏa mãn $x_1 = x_2 = x_3 = \dfrac{1}{2}$ và $x_{n+3} = \dfrac{1}{18}x_{n+2}^3 + \dfrac{1}{18}x_{n+1}^2 + \dfrac{8}{9}\sqrt[3]{x_n}, \forall n \in \mathbb{N}^*$. Tìm $\lim x_n$.
4. Cho dãy số dương $(u_n)$ thỏa mãn $u_{n+2} = \sqrt{u_{n+1}} + \sqrt{u_n}, \forall n \in \mathbb{N}^*$. Chứng minh dãy $(u_n)$ có giới hạn hữu hạn và tìm giới hạn đó.
5. Cho dãy số $(x_n)$ thỏa mãn $x_1 > 0, x_2 > 0$ và $x_{n+2} = \dfrac{2}{x_{n+1} + x_n}, \forall n \in \mathbb{N}^*$. Tìm $\lim x_n$.
