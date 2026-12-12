---
layout: thtt_article
title: "Xác định số nguyên tố bằng thuật toán AKS"
issue: 496
section: "Bạn có biết?"
author: "Nguyễn Minh Châu"
pages: "37-43"
permalink: /thtt/496/10-xac-dinh-so-nguyen-to-bang-thuat-toan-aks/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/496/photos/header-ban-co-biet.webp' | relative_url }}" alt="Bạn có biết?">
</figure>

*Nguyễn Minh Châu (SV ĐHKHTN, TP. Hồ Chí Minh)*

Số nguyên tố luôn là chủ đề được quan tâm hàng đầu của số học. Chính vì vậy, các thuật toán xác định xem một số nguyên dương có phải số nguyên tố hay không là vô cùng quan trọng.

Không chỉ quan trọng trong Toán học, số nguyên tố còn có ứng dụng trong Tin học. Năm 1970, các số nguyên tố đã được khẳng định là cơ sở để tạo ra thuật toán cho mật mã hóa công khai. Một vài hệ mật mã quan trọng như RSA hay mật mã Diffie–Hellman đều dựa trên những số nguyên tố rất lớn. Hệ mật mã RSA dựa trên giả thiết: tính tích của $2$ số lớn ($x, y$ đủ lớn) dễ hơn là việc phân tích $x$ và $y$ dựa trên tích $xy$ (giả sử $(x, y) = 1$). Hệ mật mã Diffie–Hellman dựa trên nguyên lý: tìm $x$ (khi có $b$ cho trước) sao cho $a^b \equiv x \pmod{p}$ ($p$ nguyên tố), dễ hơn rất nhiều so với việc tìm số $b$ (khi có $x$ cho trước) sao cho $a^b \equiv x \pmod{p}$.

Ngoài ra, số nguyên tố còn có nhiều ứng dụng khác: các không điểm của giả thuyết Riemann về hàm số $\zeta$ được phát biểu năm 1859 (được dự đoán là có quan hệ mật thiết với vật lý lượng tử) cho ta hình ảnh về sự phân bố của các số nguyên tố. Trong sinh học, số nguyên tố giúp các nhà khoa học hiểu rõ hơn về chu kỳ sinh trưởng của một số loài côn trùng (các loài côn trùng thường chọn $7$, $13$, hoặc $17$ năm làm chu kỳ sinh nở để tránh chạm trán với thiên địch).

Bài viết này trình bày và chứng minh lại tính đúng đắn của thuật toán AKS, một thuật toán xác định xem một số tự nhiên $n > 2$ có phải số nguyên tố hay không.

## I. Sơ lược về lịch sử số nguyên tố

### 1. Định nghĩa

*Số nguyên tố là số nguyên dương lớn hơn $1$, chỉ chia hết cho $1$ và chính nó. Số nguyên dương lớn hơn $1$ và không phải số nguyên tố được gọi là hợp số.*

Từ định nghĩa, ta có thể suy ra được toàn bộ số chẵn lớn hơn $2$ đều không phải số nguyên tố, cùng với các bội của $3, 4, 5, 6, \ldots$ Tuy nhiên, Euclid đã chứng minh được rằng tồn tại vô hạn số nguyên tố, dù rằng sự phân bố của các số nguyên tố là chưa thể dự đoán được khi chúng quá lớn. Thực tế, các số nguyên tố là các số quan trọng nhất trong số học vì mọi số nguyên dương đều biểu diễn được một cách duy nhất dưới dạng tích lũy thừa các số nguyên tố, theo thứ tự không giảm.

### 2. Những thành tựu về số nguyên tố

- Vào năm 300 TCN, Euclid đã chứng minh được có vô số số nguyên tố và lập ra cách xây dựng một số hoàn hảo $n$ (tổng các ước nguyên dương của $n$ bằng $2n$) từ số nguyên tố Mersenne (các số nguyên tố có dạng $2^n - 1$). Các nhà toán học Hy Lạp còn xây dựng sàng Eratosthenes.
- Năm 1000 SCN, nhà toán học Ibn al-Haytham tìm ra định lý Wilson, cho ta điều kiện cần và đủ để nhận biết một số tự nhiên là số nguyên tố (Lagrange chứng minh lần đầu năm 1771).
- Năm 1202, Fibonacci đề cập đến phép thử tính nguyên tố đầu tiên dựa vào định lý: *"Số nguyên dương $n$ là hợp số khi và chỉ khi tồn tại ước nguyên tố của $n$ không vượt quá $\sqrt{n}$"*.
- Năm 1640, Fermat phát hiện ra định lý Fermat nhỏ (được chứng minh sau đó bởi Leibniz và Euler).
- Năm 1742, Christian Goldbach đưa ra giả thuyết Goldbach (mọi số tự nhiên $n$ chẵn lớn hơn $2$ đều viết được dưới dạng tổng $2$ số nguyên tố) trong một lá thư gửi cho Euler.
- Đầu thế kỷ XIX, Legendre và Gauss đưa ra giả thuyết:
  $$\lim_{x \to \infty} \frac{\pi(x)}{\dfrac{x}{\ln(x)}} = 1.$$
- Cuối thế kỷ XIX, Jacques Hadamard và Charles Jean de la Vallée Poussin chứng minh được định lý số nguyên tố trên. Cùng thế kỷ XIX, định lý Dirichlet chứng tỏ nhiều cấp số cộng chứa vô hạn số nguyên tố.

### 3. Các thuật toán xác định số nguyên tố

Các thuật toán kiểm tra tính nguyên tố cho các dạng số đặc biệt gồm: phép thử Pépin cho số Fermat ($2^{2^n} + 1$, năm 1877), phép thử Proth (1878), phép thử Lucas–Lehmer (LLT) cho số Mersenne ($2^n - 1$), và phép thử Lucas.

Từ thập niên 1970, các thuật toán tổng quát được phát triển:
- Năm 1976, Miller đưa ra thuật toán nhưng chưa chứng minh được tính đúng đắn không điều kiện (phụ thuộc giả thuyết Riemann mở rộng).
- Năm 1983, Adleman, Pomerance và Rumely đưa ra thuật toán chạy trong thời gian $O((\ln n)^{c \ln\ln\ln n})$ với hằng số $c > 0$.
- Các thuật toán xác suất của Rabin (1980), Goldwasser & Kilian (1986), Adleman & Huang (1992).

### 4. Thuật toán AKS — thành công lớn trong lịch sử Toán – Tin

Tháng 8 năm 2002, nhà tin học Manindra Agrawal (Viện Công nghệ Kanpur, Ấn Độ) cùng hai sinh viên Neeraj Kayal và Nitin Saxena đã tìm ra một thuật toán tất định thời gian đa thức chỉ dài 13 dòng cho phép xác định chắc chắn tính nguyên tố của những số rất lớn (thuật toán AKS), bắt nguồn từ định lý Fermat nhỏ.

Thuật toán AKS gồm 6 bước cơ bản cho đầu vào số nguyên dương $n > 1$:
1. Nếu $n = a^b$ ($a, b \in \mathbb{N}^*, a > 1, b > 1$), đầu ra: *"hợp số"*.
2. Tìm số $r$ nhỏ nhất sao cho $\operatorname{ord}_r(n) > (\log_2 n)^2$ (nếu $(r, n) > 1$ thì bỏ qua số $r$ này).
3. Nếu $1 < (a, n) < n$ với một số $a$ nào đó ($a \le r$), đầu ra: *"hợp số"*.
4. Nếu $n \le r$, đầu ra: *"nguyên tố"*.
5. Với $a = 1$ đến $\left\lfloor \sqrt{\varphi(r)} \log_2 n \right\rfloor$: nếu $(x - a)^n \not\equiv x^n - a \pmod{x^r - 1, n}$, đầu ra: *"hợp số"*.
6. Đầu ra: *"nguyên tố"*.

Ở đây, $\operatorname{ord}_r(n)$ là số nguyên dương $k$ bé nhất thỏa mãn $n^k \equiv 1 \pmod{r}$, và $\varphi(r)$ là phi hàm Euler của $r$.

## II. Chứng minh tính đúng đắn của thuật toán AKS

### Bổ đề 0 (Định lý Fermat nhỏ cho đa thức)

Cho $a$ là một số nguyên dương nguyên tố cùng nhau với $n$. Khi đó, $n$ là số nguyên tố khi và chỉ khi
$$(x - a)^n \equiv x^n - a \pmod{n}.$$

*Chứng minh.* Đặt $P(x) = (x - a)^n$, $Q(x) = x^n - a$, $G(x) = P(x) - Q(x)$.

- *Điều kiện cần:* Với $n$ là số nguyên tố, ta có $C_n^k \;\vdots\; n$ ($k = \overline{1, n - 1}$), và
  $$G(x) = \sum_{k=1}^{n-1} C_n^k x^k (-a)^{n-k} + (-a)^n + a.$$
  Với $n = 2$ thì $G(x) = -2ax + a^2 + a \Rightarrow G(x) \;\vdots\; 2$. Với $n$ lẻ, $G(x) \;\vdots\; n \Leftrightarrow ((-a)^n + a) \;\vdots\; n \Leftrightarrow (a^n - a) \;\vdots\; n$ (đúng theo định lý Fermat nhỏ).
- *Điều kiện đủ:* Nhận xét $C_n^k \equiv 0 \pmod{n}$ ($k = \overline{1, n - 1}$) $\Leftrightarrow n$ là số nguyên tố. Thật vậy, giả sử $n$ không nguyên tố, gọi $p$ là ước nguyên tố bất kỳ của $n$. Theo định lý Legendre, $v_p(n!) = \sum\limits_{k \in \mathbb{N}^*} \left[\dfrac{n}{p^k}\right]$ và $\dfrac{C_n^p}{n} = \dfrac{(n - 1)!}{(n - p)! p!}$. Do $p \mid n$ nên $\left[\dfrac{n - 1}{p}\right] < \dfrac{n}{p} = \left[\dfrac{n - p}{p}\right] + \left[\dfrac{p}{p}\right]$ và với mọi $k \ge 2$, $\left[\dfrac{n - 1}{p^k}\right] = \left[\dfrac{n - p}{p^k}\right]$, suy ra:
  $$v_p((n - 1)!) < \frac{n}{p} + \sum_{k \ge 2} \left[\frac{n - p}{p^k}\right] + \left[\frac{p}{p^k}\right] = v_p((n - p)!) + v_p(p!).$$
  Như vậy $\dfrac{(n - 1)!}{(n - p)!p!}$ không phải số nguyên, mâu thuẫn. Do đó $n$ phải là số nguyên tố.

Để tăng tốc độ chạy máy, ta dùng dạng yếu: nếu $n$ là số nguyên tố và $a$ không phải bội của $n$ thì $(x - a)^n \equiv x^n - a \pmod{x^r - 1, n}$ ($r \ge 2$).

### Bổ đề 1

Nếu $n$ là số nguyên tố, thuật toán AKS cho kết quả *"nguyên tố"*.

*Chứng minh.* Nếu $n$ là số nguyên tố thì thuật toán không thể cho kết quả *"hợp số"* ở bước 1 và bước 3. Theo Bổ đề 0, thuật toán cũng không thể cho kết quả *"hợp số"* ở bước 5. Vậy kết quả chỉ có thể là *"nguyên tố"* ở bước 4 hoặc bước 6.

### Bổ đề 2

Bội chung nhỏ nhất của $n$ số nguyên dương đầu tiên không nhỏ hơn $2^n$ ($n \ge 7$).

*Chứng minh.* Đặt $\operatorname{LCM}_n$ là bội chung nhỏ nhất của $n$ số nguyên dương đầu tiên ($n \ge 7$). Xét tích phân:
$$S = \int_0^1 x^{m-1}(1 - x)^{n-m}\,dx = \sum_{k=0}^{n-m} \frac{C_{n-m}^k (-1)^k}{m + k} \quad (m \le n, m \in \mathbb{N}^*).$$
Do $\operatorname{LCM}_n$ chia hết cho mọi $m + k \le n$ nên $S \cdot \operatorname{LCM}_n \in \mathbb{Z}$ $(1)$. Mặt khác, bằng tích phân từng phần (hoặc hàm Beta), $S = \dfrac{1}{m C_n^m}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $m C_n^m \mid \operatorname{LCM}_n$.

Vì vậy $n C_{2n}^n \mid \operatorname{LCM}_{2n}$ và $(2n + 1)C_{2n}^n = (n + 1)C_{2n+1}^{n+1} \mid \operatorname{LCM}_{2n+1}$. Do $(2n + 1, n) = 1$ nên $(2n + 1)C_{2n}^n \cdot n \mid \operatorname{LCM}_{2n+1}$. Lại có $(1 + 1)^{2n} = \sum\limits_{k=0}^{2n} C_{2n}^k \le (2n + 1)C_{2n}^n$, suy ra $\operatorname{LCM}_{2n+1} \ge n \cdot 4^n \ge 2^{2n+2}$ với mọi $n \ge 4$. Do $\operatorname{LCM}_n \mid \operatorname{LCM}_{n+1}$ nên $\operatorname{LCM}_n \ge 2^n$ với mọi $n \ge 9$. Kiểm tra trực tiếp: $\operatorname{LCM}_8 = 840 \ge 256$, $\operatorname{LCM}_7 = 420 \ge 128$.

### Bổ đề 3

Với mọi số nguyên dương $n > 1$, luôn tồn tại một số nguyên dương $r$ sao cho:
$$r \le \max\left\{3, \left\lceil (\log_2 n)^5 \right\rceil\right\} \quad \text{và} \quad \operatorname{ord}_r n > (\log_2 n)^2.$$

*Chứng minh.* Với $n = 2$, chọn $r = 3$ thỏa mãn. Với $n > 2$, đặt $B(n) = \left\lceil (\log_2 n)^5 \right\rceil \ge 10$, khi đó $\operatorname{LCM}_{B(n)} \ge 2^{B(n)}$. Xét $r$ là số nguyên dương nhỏ nhất không chia hết $T_n$, trong đó:
$$T_n = n^{\lfloor \log_2 B(n) \rfloor} \prod_{k=1}^{\lfloor (\log_2 n)^2 \rfloor} (n^k - 1).$$
Khi đó $(r, n) = 1$ và $\operatorname{ord}_r n > (\log_2 n)^2$. Với $n \in \{2, 3, 4\}$ dễ thấy $T_n < 2^{B(n)}$. Với $n \ge 5$, đánh giá lũy thừa của $n$ cho $T_n < n^{(\log_2 n)^4} = 2^{(\log_2 n)^5} \le 2^{B(n)} \le \operatorname{LCM}_{B(n)}$. Do đó $r \le B(n)$.

---

Trở lại thuật toán AKS: nếu kết quả *"nguyên tố"* xuất hiện ở bước 4 ($n \le r$) thì chắc chắn $n$ nguyên tố (vì bước 3 đã loại mọi ước chung không tầm thường $\le r$). Ta chỉ cần xét trường hợp kết quả *"nguyên tố"* ở bước 6.

Do $\operatorname{ord}_r n > 1$ nên tồn tại ước nguyên tố $p$ của $n$ sao cho $\operatorname{ord}_r p > 1$, và vì vượt qua bước 3 và 4 nên $p > r$. Đặt $l = \left\lfloor \sqrt{\varphi(r)} \log_2 n \right\rfloor$. Vì không dừng ở bước 5, với mọi $0 \le a \le l$ ta có:
$$(x + a)^n \equiv x^n + a \pmod{x^r - 1, p}, \qquad (x + a)^p \equiv x^p + a \pmod{x^r - 1, p}, \qquad (x + a)^{n/p} \equiv x^{n/p} + a \pmod{x^r - 1, p}.$$

**Định nghĩa.** Xét đa thức $P(x)$ và số tự nhiên $m$. Ta nói $m$ là số *"trong"* (introspective) đối với $P(x)$ modulo $(x^r - 1, p)$ nếu $[P(x)]^m \equiv P(x^m) \pmod{x^r - 1, p}$.

### Bổ đề 4 & Bổ đề 5

- **Bổ đề 4.** Nếu cả $m$ và $m'$ đều là số *"trong"* đối với $P(x)$ thì $mm'$ cũng là số *"trong"* đối với $P(x)$.
- **Bổ đề 5.** Nếu $m$ là số *"trong"* đối với $P(x)$ và $Q(x)$ thì $m$ cũng là số *"trong"* đối với $P(x)Q(x)$.

Từ Bổ đề 4 và 5, mọi phần tử thuộc tập $I = \left\{ \left(\dfrac{n}{p}\right)^i p^j \;\middle|\; i, j \ge 0 \right\}$ đều là số *"trong"* đối với mọi đa thức trong tập
$$P = \left\{ x^{e_0}(x + 1)^{e_1}(x + 2)^{e_2}\cdots(x + l)^{e_l} \;\middle|\; e_0, e_1, \ldots, e_l \ge 0 \right\} \cup \{0\} \pmod{x^r - 1, p}.$$

Xét $G = \{s \bmod r \mid s \in I\}$ và đặt $\lvert G \rvert = t$. Do $\operatorname{ord}_r n > (\log_2 n)^2$ nên $t > (\log_2 n)^2$.

### Bổ đề 6

Nếu $q(x) \in \mathbb{F}_p[x]$ là đa thức bất khả quy thì $\mathbb{F}_p[x]/(q(x))$ là một trường.

Xét đa thức chia đường tròn $\Phi_r(x)$. Vì $(r, p) = 1$, $\Phi_r(x)$ phân tích trong $\mathbb{F}_p[x]$ thành tích các đa thức bất khả quy bậc $\operatorname{ord}_r p > 1$. Chọn một nhân tử bất khả quy $h(x)$ như vậy và xét trường hữu hạn $F = \mathbb{F}_p[x]/(h(x))$, cùng tập:
$$V = \{f(x) \bmod (h(x), p) \mid f(x) \in P\} \subseteq F.$$

### Bổ đề 7

Đặt $P_v = \{g \in P \mid \deg g < v\}$ với $v \le t$. Khi đó $\lvert V \rvert \ge \lvert P_v \rvert \ge 2^v$ (và tổng quát với $d \le t$, chọn các đa thức bậc $< d$ cho $\lvert V \rvert \ge 2^d$).

*Chứng minh.* Chọn $P_v$ gồm tích các thừa số $(x + a)$ ($1 \le a \le v$) mỗi thừa số xuất hiện tối đa $1$ lần cùng phần tử $0$, ta có $\lvert P_v \rvert \ge 2^v$. Nếu $f_1(x), g_1(x) \in P_t$ khác nhau mà $f_1(x) \equiv g_1(x)$ trong $F$, đặt $w(x) = f_1(x) - g_1(x)$ thì mọi $x^m$ ($m \in G$) đều là nghiệm của $w(x)$ trong $F$. Do $h(x) \mid \Phi_r(x)$, các phần tử $x^1, x^2, \ldots, x^r$ đôi một phân biệt trong $F$, nên $w(x)$ (bậc $< t$) có ít nhất $t$ nghiệm phân biệt trong trường $F$, vô lý. Suy ra $\lvert V \rvert \ge \lvert P_v \rvert \ge 2^v$.

### Bổ đề 8

Nếu $n \ne p^k$ ($k \in \mathbb{N}^*$) thì $\lvert V \rvert \le n^{\sqrt{t}}$.

*Chứng minh.* Đặt $I_s = \left\{\left(\dfrac{n}{p}\right)^i p^j \;\middle|\; 0 \le i, j < s\right\}$ với $s = \lfloor \sqrt{t} \rfloor + 1 > \sqrt{t}$. Vì $n \ne p^k$, các phần tử của $I_s$ đôi một phân biệt nên $\lvert I_s \rvert = s^2 > t = \lvert G \rvert$. Theo nguyên lý Dirichlet, tồn tại $a_1 \ne a_2 \in I_s$ sao cho $a_1 \equiv a_2 \pmod{r}$. Với mọi $g(x) \in P$, ta có:
$$(g(x))^{a_1} \equiv g(x^{a_1}) = g(x^{a_2}) \equiv (g(x))^{a_2} \pmod{h(x), p}.$$
Suy ra mọi phần tử của $V$ đều là nghiệm của đa thức khác hằng $l(y) = y^{a_1} - y^{a_2}$ trong trường $F$. Vì $\deg l = \max\{a_1, a_2\} \le n^{s - 1} \le n^{\sqrt{t}}$, suy ra $\lvert V \rvert \le n^{\sqrt{t}}$.

### Hoàn tất chứng minh

Ta có $\lvert V \rvert \ge 2^d$ với mọi $d \le t$ (cụ thể với tập tích các nhân tử $x + a$ khi $a \le l = \lfloor \sqrt{\varphi(r)} \log_2 n \rfloor \ge \lfloor \sqrt{t} \rfloor \log_2 n$). Do $t > (\log_2 n)^2$ nên $t > \lfloor \sqrt{t} \rfloor \log_2 n$. Chọn $d$ là số nguyên nhỏ nhất lớn hơn $\lfloor \sqrt{t} \rfloor \log_2 n$ thì $2^d > n^{\sqrt{t}}$, mâu thuẫn với Bổ đề 8 nếu $n \ne p^k$.

Vậy $n = p^k$ ($k > 0$). Nhưng nếu $k > 1$ thì thuật toán AKS đã dừng ở bước 1 và báo *"hợp số"*. Vì vậy $k = 1$, tức $n = p$ là số nguyên tố. Điều này hoàn thành chứng minh tính đúng đắn của thuật toán AKS. $\blacksquare$

### Tài liệu tham khảo

1. Wikipedia contributors, *Prime number*, Wikipedia, The Free Encyclopedia, 2018.
2. Vũ Đình Hòa, *Thuật toán xác định số nguyên tố với thời gian đa thức – Một sự kiện lớn trong lịch sử toán tin của nhân loại* (Tin học trong nhà trường, 2003).
3. Manindra Agrawal, Neeraj Kayal, Nitin Saxena, *PRIMES is in P*, IIT Kanpur, 2002.
4. Fred Akalin, *Primality Testing in Polynomial Time (I)*, 2012.
