---
layout: thtt_article
title: "Xác định số nguyên tố bằng thuật toán AKS"
slug: "10-xac-dinh-so-nguyen-to-bang-thuat-toan-aks"
section: "Bạn có biết?"
author: "Nguyễn Minh Châu (SV ĐHKHTN, TP. Hồ Chí Minh)"
issue: 496
month: 10
year: 2018
magazine_pages: "37–43"
lang: vi
permalink: /thtt/496/10-xac-dinh-so-nguyen-to-bang-thuat-toan-aks/
---

<figure class="thtt-fig thtt-emblem">
  <img src="{{ '/public/thtt/496/photos/hdr-ban-co-biet.webp' | relative_url }}" alt="Bạn có biết?">
</figure>

Số nguyên tố luôn là chủ đề được quan tâm hàng đầu của số học. Chính vì vậy, các thuật toán xác định xem một số nguyên dương có phải số nguyên tố hay không là vô cùng quan trọng.

Không chỉ quan trọng trong Toán học, số nguyên tố còn có ứng dụng trong Tin học. Năm 1970, các số nguyên tố đã được khẳng định là cơ sở để tạo ra thuật toán cho mật mã hóa công khai. Một vài hệ mật mã quan trọng như RSA hay mật mã Diffie–Hellman đều dựa trên những số nguyên tố rất lớn. Hệ mật mã RSA dựa trên giả thiết: tính tích của hai số $x$ và $y$ đủ lớn dễ hơn là việc phân tích $x$ và $y$ dựa vào tích $xy$ (giả sử $(x, y) = 1$). Hệ mật mã Diffie–Hellman dựa trên nguyên lý: tìm $x$ (khi có $b$ cho trước) sao cho $a^b \equiv x \pmod{p}$ ($p$ nguyên tố) dễ hơn rất nhiều so với việc tìm số $b$ (khi có $x$ cho trước) sao cho $a^b \equiv x \pmod{p}$ ($p$ nguyên tố).

Ngoài ra, số nguyên tố còn có nhiều ứng dụng khác. Các không điểm của giả thuyết Riemann về hàm số $\zeta$ được phát biểu năm 1859 (được dự đoán là có quan hệ mật thiết với vật lý lượng tử) cho ta hình ảnh về sự phân bố của các số nguyên tố. Trong sinh học, số nguyên tố giúp các nhà khoa học hiểu rõ hơn về chu kỳ sinh trưởng của một số loài côn trùng (các loài côn trùng thường chọn $7, 13$ hoặc $17$ năm làm chu kỳ sinh nở để tránh chạm trán với thiên địch). Bài viết này trình bày và chứng minh lại tính đúng đắn của thuật toán AKS, một thuật toán xác định xem một số tự nhiên $n > 2$ có phải số nguyên tố hay không.

## 1. Một chút về lịch sử số nguyên tố

*Định nghĩa.* Số nguyên tố là số nguyên dương lớn hơn $1$, chỉ chia hết cho $1$ và chính nó. Số nguyên dương lớn hơn $1$ và không phải số nguyên tố được gọi là hợp số.

Từ định nghĩa, ta có thể suy ra toàn bộ số chẵn lớn hơn $2$ đều không phải số nguyên tố, cùng với các bội của $3, 4, 5, 6, \dots$ Điều này khiến ta liên tưởng đến câu hỏi: Liệu có tồn tại số nguyên tố lớn tùy ý hay không khi các bội số của các số tự nhiên xuất hiện ngày càng nhiều? Tuy nhiên, Euclid đã chứng minh được rằng tồn tại vô hạn số nguyên tố, dù rằng sự phân bố của các số nguyên tố là chưa thể dự đoán được khi chúng quá lớn. Tập hợp $\mathcal{P}$ các số nguyên tố không chỉ quan trọng vì nó chứa vô hạn phần tử mà còn vì mọi số nguyên dương lớn hơn $1$ đều biểu diễn được một cách duy nhất dưới dạng tích hữu hạn các số nguyên tố theo thứ tự không giảm.

## 2. Những thành tựu về số nguyên tố

- Ngoài có ý nghĩa rất lớn trong toán học, số nguyên tố còn có nhiều ứng dụng khác trong công nghệ thông tin, vật lý, sinh học... Vì vậy, ngay từ rất lâu về trước, các nhà khoa học đã cố gắng tìm hiểu quy luật phân bố của các số nguyên tố.
- Vào năm 300 trước công nguyên, Euclid đã chứng minh được có vô số số nguyên tố và lập ra cách xây dựng một số hoàn hảo $n$ (tổng các ước nguyên dương của $n$ bằng $2n$) từ số nguyên tố Mersenne (các số nguyên tố có dạng $2^p - 1$). Ngoài ra, các nhà toán học Hy Lạp còn xây dựng sàng Eratosthenes, công cụ vẫn được dùng đến ngày nay để liệt kê các số nguyên tố không quá lớn.
- Năm 1000 sau công nguyên, nhà toán học Ibn al-Haytham tìm ra định lý Wilson, cho ta điều kiện cần và đủ để nhận biết một số tự nhiên là số nguyên tố. Tuy nhiên, phải đến năm 1771, nhà toán học Lagrange mới đưa ra cách chứng minh đầu tiên cho định lý này.
- Năm 1202, Fibonacci đề cập đến phép thử tính nguyên tố đầu tiên dựa vào định lý sau: *"Số nguyên dương $n$ là hợp số khi và chỉ khi tồn tại ước nguyên tố của $n$ không vượt quá $\sqrt{n}$."* Định lý này đã giúp cho việc kiểm tra số nguyên tố thuận tiện hơn nhiều.
- Năm 1640, Fermat phát hiện ra định lý Fermat nhỏ (được chứng minh sau đó bởi Leibniz và Euler).
- Năm 1742, Christian Goldbach đưa ra giả thuyết Goldbach (mọi số tự nhiên $n$ chẵn lớn hơn $2$ đều viết được dưới dạng tổng hai số nguyên tố) trong một lá thư gửi cho Euler. Bằng công nghệ hiện đại, các nhà khoa học đã chứng minh bài toán đúng đến $n = 4 \cdot 10^{18}$, tuy nhiên chưa có cách chứng minh tổng quát nào dành cho bài toán này.
- Vào đầu thế kỷ thứ 19, Legendre và Gauss đã đưa ra giả thuyết:

$$\lim_{x \to +\infty} \frac{\pi(x)}{\dfrac{x}{\ln x}} = 1.$$

- Vào cuối thế kỷ thứ 19, Jacques Hadamard và Charles Jean de la Vallée Poussin đã chứng minh được giả thuyết nêu trên của Legendre và Gauss. Một kết quả quan trọng khác được đưa ra vào thế kỷ thứ 19 là định lý Dirichlet về các số nguyên tố, chứng tỏ một vài cấp số cộng chứa vô hạn số nguyên tố.

## 3. Các thuật toán xác định số nguyên tố

- Các thuật toán cổ điển để kiểm tra tính nguyên tố của một số dạng đặc biệt bao gồm: phép thử của Pépin cho các số Fermat ($2^{2^k} + 1$) vào năm 1877; phép thử của Proth năm 1878 (nếu $p$ có dạng $k 2^n + 1$ với $k$ lẻ, $k < 2^n$ và tồn tại $a$ để $a^{\frac{p-1}{2}} \equiv -1 \pmod{p}$ thì $p$ là số nguyên tố); phép thử Lucas–Lehmer (LLT) cho các số Mersenne ($2^p - 1$) và phép thử Lucas (yêu cầu liệt kê tất cả các ước nguyên tố của $n - 1$).
- Năm 1976, Miller đưa ra một thuật toán thời gian đa thức nhưng phụ thuộc vào giả thuyết Riemann mở rộng.
- Năm 1983, Adleman, Pomerance và Rumely đưa ra một thuật toán xác định với thời gian chạy $O((\ln n)^{c \ln\ln\ln n})$ với hằng số $c > 0$.
- Một hướng đi khác là các thuật toán xác suất (Rabin 1980, Goldwasser & Kilian 1986, Adleman & Huang 1992), kết luận luôn đúng khi khẳng định một số là hợp số và khẳng định tính nguyên tố với độ đảm bảo tính trước.

## 4. Thuật toán AKS – thành công lớn trong lịch sử Toán – Tin

Tháng 8 năm 2002, nhà tin học Ấn Độ Manindra Agrawal (Viện công nghệ Kanpur) cùng hai sinh viên là Neeraj Kayal và Nitin Saxena đã tìm ra một thuật toán tất định, thời gian đa thức chỉ dài 13 dòng cho phép xác định chắc chắn tính nguyên tố của những số rất lớn. Thuật toán AKS bắt nguồn từ định lý nhỏ của Fermat và gồm 6 bước cơ bản:

**Đầu vào:** số nguyên dương $n > 1$.

1. Nếu $n = a^b$ ($a, b \in \mathbb{N}^*,\; a > 1,\; b > 1$), đầu ra: *"hợp số"*.
2. Tìm số $r$ nhỏ nhất sao cho $\operatorname{ord}_r(n) > (\log_2 n)^2$ (nếu $(r, n) > 1$ thì bỏ qua số $r$ này).
3. Nếu $1 < (a, n) < n$ với một số $a$ nào đó ($a \le r$), đầu ra: *"hợp số"*.
4. Nếu $n \le r$, đầu ra: *"nguyên tố"*.
5. Với $a = 1$ đến $\lfloor\sqrt{\varphi(r)}\log_2 n\rfloor$: nếu $(x - a)^n \not\equiv x^n - a \pmod{x^r - 1, n}$, đầu ra: *"hợp số"*.
6. Đầu ra: *"nguyên tố"*.

Ở đây $\operatorname{ord}_r(n)$ là số nguyên dương $s$ bé nhất thỏa mãn $n^s \equiv 1 \pmod{r}$, và $\varphi(r)$ là phi hàm Euler của $r$.

## 5. Chứng minh tính đúng đắn của thuật toán AKS

### Bổ đề 0 (Định lý Fermat nhỏ cho đa thức)

*Cho $a$ là một số nguyên dương nguyên tố cùng nhau với $n$. Khi đó $n$ là số nguyên tố khi và chỉ khi $(x - a)^n \equiv x^n - a \pmod{n}$.*

**Chứng minh.** Đặt $P(x) = (x - a)^n,\; Q(x) = x^n - a,\; G(x) = P(x) - Q(x) = \sum_{k=1}^{n-1} C_n^k x^k (-a)^{n-k} + (-a)^n + a$.
- *Điều kiện cần:* Nếu $n$ là số nguyên tố thì $n \mid C_n^k\; (k = \overline{1, n-1})$ và theo định lý Fermat nhỏ $(-a)^n + a \equiv 0 \pmod{n}$, nên $G(x) \equiv 0 \pmod{n}$.
- *Điều kiện đủ:* Ta chỉ ra $C_n^k \equiv 0 \pmod{n}\; (\forall k = \overline{1, n-1}) \Leftrightarrow n$ là số nguyên tố. Thật vậy, nếu $n$ là hợp số và $p$ là ước nguyên tố của $n$, dùng định lý Legendre $v_p(n!) = \sum_{k \ge 1} \left\lfloor\dfrac{n}{p^k}\right\rfloor$ với $\dfrac{C_n^p}{n} = \dfrac{(n - 1)!}{(n - p)!p!}$, ta có $\left\lfloor\dfrac{n - 1}{p}\right\rfloor < \dfrac{n}{p} = \left\lfloor\dfrac{n - p}{p}\right\rfloor + \left\lfloor\dfrac{p}{p}\right\rfloor$ và $\left\lfloor\dfrac{n - 1}{p^k}\right\rfloor = \left\lfloor\dfrac{n - p}{p^k}\right\rfloor$ với mọi $k \ge 2$ (vì $p \mid n$). Suy ra $v_p((n - 1)!) < v_p((n - p)!) + v_p(p!)$, nên $\dfrac{C_n^p}{n} \notin \mathbb{Z}$, mâu thuẫn.

*Định lý Fermat nhỏ cho đa thức (dạng yếu):* Nếu $n$ là số nguyên tố và $n \nmid a$ thì $(x - a)^n \equiv x^n - a \pmod{x^r - 1, n}$ ($r \ge 2$).

### Bổ đề 1

*Nếu $n$ là số nguyên tố, thuật toán AKS cho kết quả "nguyên tố".*

**Chứng minh.** Nếu $n$ là số nguyên tố thì thuật toán không thể dừng với kết quả "hợp số" ở bước 1, bước 3 hay bước 5 (theo bổ đề 0). Do đó thuật toán chỉ có thể trả về "nguyên tố" ở bước 4 hoặc bước 6.

### Bổ đề 2

*Bội chung nhỏ nhất của $n$ số nguyên dương đầu tiên không nhỏ hơn $2^n$ với mọi $n \ge 7$.*

**Chứng minh.** Đặt $\mathrm{LCM}_n = \operatorname{lcm}(1, 2, \dots, n)$. Xét tích phân

$$S = \int_0^1 x^{m-1}(1 - x)^{n-m}\,dx = \sum_{k=0}^{n-m} \frac{C_{n-m}^k (-1)^k}{m + k} \qquad (1 \le m \le n).$$

Vì $\mathrm{LCM}_n$ chia hết cho mọi mẫu số $m + k \le n$ nên $S \cdot \mathrm{LCM}_n \in \mathbb{Z}$. Mặt khác $S = \dfrac{1}{m C_n^m}$, suy ra $m C_n^m \mid \mathrm{LCM}_n$.

Áp dụng cho $2n$ và $2n + 1$, ta có $n C_{2n}^n \mid \mathrm{LCM}_{2n}$ và $(2n + 1)C_{2n}^n = (n + 1)C_{2n+1}^{n+1} \mid \mathrm{LCM}_{2n+1}$. Vì $\mathrm{LCM}_{2n} \mid \mathrm{LCM}_{2n+1}$ và $(2n + 1, n) = 1$, suy ra $(2n + 1)n C_{2n}^n \mid \mathrm{LCM}_{2n+1}$. Lại có $(1 + 1)^{2n} = \sum_{k=0}^{2n} C_{2n}^k \le (2n + 1)C_{2n}^n$, suy ra $\mathrm{LCM}_{2n+1} \ge n \cdot 4^n \ge 2^{2n+2}\; (\forall n \ge 4)$ và $\mathrm{LCM}_{2n+2} \ge \mathrm{LCM}_{2n+1} \ge 2^{2n+2}$. Kiểm tra trực tiếp $n = 7\; (\mathrm{LCM}_7 = 420 \ge 128)$ và $n = 8\; (\mathrm{LCM}_8 = 840 \ge 256)$, ta được $\mathrm{LCM}_n \ge 2^n\; (\forall n \ge 7)$.

### Bổ đề 3

*Với mọi số nguyên dương $n > 1$, luôn tồn tại một số nguyên dương $r$ sao cho $r \le \max\left\{3, \lceil (\log_2 n)^5 \rceil\right\}$ và $\operatorname{ord}_r(n) > (\log_2 n)^2$.*

**Chứng minh.** Với $n = 2$, chọn $r = 3$. Với $n > 2$, đặt $B(n) = \lceil(\log_2 n)^5\rceil > 10$, khi đó $\mathrm{LCM}_{B(n)} \ge 2^{B(n)}$. Xét $r$ là số nguyên dương nhỏ nhất không chia hết

$$T_n = n^{\lfloor \log_2 B(n) \rfloor} \prod_{k=1}^{\lfloor (\log_2 n)^2 \rfloor} (n^k - 1).$$

Ta có $(r, n) = 1$ (nếu $(r, n) > 1$ thì $r' = \dfrac{r}{(r, n)} < r$ cũng không chia hết $T_n$, mâu thuẫn tính nhỏ nhất của $r$) và $\operatorname{ord}_r(n) > (\log_2 n)^2$. Đánh giá bậc của $T_n$ cho thấy $T_n < 2^{B(n)} \le \mathrm{LCM}_{B(n)}$, do đó $r \le B(n)$.

---

Trở lại thuật toán AKS: nếu thuật toán dừng ở bước 4 thì $n$ chắc chắn là số nguyên tố (vì bước 3 đã loại trừ mọi ước chung với $a \le r$). Ta chỉ cần xét trường hợp thuật toán trả về "nguyên tố" ở bước 6. Do $\operatorname{ord}_r(n) > 1$, tồn tại ước nguyên tố $p$ của $n$ sao cho $\operatorname{ord}_r(p) > 1$, và $p > r$. Đặt $l = \lfloor\sqrt{\varphi(r)}\log_2 n\rfloor$. Từ bước 5 ta có $(x + a)^n \equiv x^n + a \pmod{x^r - 1, p}$ và $(x + a)^p \equiv x^p + a \pmod{x^r - 1, p}$ với mọi $0 \le a \le l$, suy ra $(x + a)^{n/p} \equiv x^{n/p} + a \pmod{x^r - 1, p}$.

*Định nghĩa.* Số tự nhiên $m$ gọi là số *"trong"* đối với $P(x)$ modulo $(x^r - 1, p)$ nếu $[P(x)]^m \equiv P(x^m) \pmod{x^r - 1, p}$.

### Bổ đề 4 & Bổ đề 5

- **Bổ đề 4.** Nếu $m$ và $m'$ đều là số "trong" đối với $P(x)$ thì $mm'$ cũng là số "trong" đối với $P(x)$.
- **Bổ đề 5.** Nếu $m$ là số "trong" đối với $P(x)$ và $Q(x)$ thì $m$ cũng là số "trong" đối với $P(x)Q(x)$.

Từ hai bổ đề trên, mọi phần tử thuộc $I = \left\{\left(\dfrac{n}{p}\right)^i p^j \;\middle|\; i, j \ge 0\right\}$ đều là số "trong" đối với mọi đa thức trong

$$P = \left\{x^{e_0}(x + 1)^{e_1}(x + 2)^{e_2}\cdots(x + l)^{e_l} \;\middle|\; e_0, e_1, \dots, e_l \ge 0\right\} \cup \{0\} \pmod{x^r - 1, p}.$$

Xây dựng hai tập hợp:
1. $G = \{x \bmod r \mid x \in I\}$, đặt $t = |G|$. Vì $\operatorname{ord}_r(n) > (\log_2 n)^2$ nên $t > (\log_2 n)^2$.
2. Xét đa thức chia đường tròn $\Phi_r(x)$ phân tích trong $\mathbb{F}_p[x]$ thành tích các đa thức bất khả quy bậc $\operatorname{ord}_r(p) > 1$; gọi $h(x)$ là một nhân tử bất khả quy như vậy, khi đó $F = \mathbb{F}_p[x]/(h(x))$ là một trường hữu hạn (**Bổ đề 6**). Đặt $V = \{f(x) \bmod (h(x), p) \mid f(x) \in P\} \subseteq F$.

### Bổ đề 7

*Đặt $P_s = \{g \in P \mid \deg g < s\}$ ($s \le l$). Khi đó $|V| \ge |P_s| \ge 2^s$ với mọi $s \le \min(l, t)$.*

**Chứng minh.** Chọn các tích mà mỗi thừa số $(x + a)$ ($1 \le a \le s$) xuất hiện tối đa một lần (cùng phần tử $0$), ta có $|P_s| \ge 2^s$. Giả sử hai đa thức khác nhau $f_1, f_2 \in P_s$ ($s \le t$) đồng dư nhau trong $F$. Đặt $w(x) = f_1(x) - f_2(x)$, khi đó mọi $x^m$ ($m \in G$) đều là nghiệm của $w(x)$ trong $F$ — tức là đa thức khác không có bậc nhỏ hơn $t$ lại có ít nhất $t$ nghiệm phân biệt (vô lý). Vậy $|V| \ge |P_s| \ge 2^s$.

### Bổ đề 8

*Nếu $n \ne p^k\; (k \in \mathbb{N}^*)$ thì $|V| \le n^{\sqrt{t}}$.*

**Chứng minh.** Đặt $I_s = \left\{\left(\dfrac{n}{p}\right)^i p^j \;\middle|\; 0 \le i, j < s\right\}$ với $s = \lfloor\sqrt{t}\rfloor + 1 > \sqrt{t}$. Vì $n$ không phải lũy thừa của $p$, các phần tử của $I_s$ đôi một phân biệt nên $|I_s| = s^2 > t = |G|$. Theo nguyên lý Dirichlet, tồn tại hai phần tử phân biệt $\alpha_1, \alpha_2 \in I_s$ sao cho $\alpha_1 \equiv \alpha_2 \pmod{r}$. Với mọi $g(x) \in P$, ta có $(g(x))^{\alpha_1} \equiv (g(x))^{\alpha_2} \pmod{h(x), p}$, tức mọi phần tử của $V$ là nghiệm của đa thức khác hằng $J(y) = y^{\alpha_1} - y^{\alpha_2}$ trong trường $F$. Vì $\deg J \le \max(\alpha_1, \alpha_2) \le n^{s-1} \le n^{\sqrt{t}}$, suy ra $|V| \le n^{\sqrt{t}}$.

---

**Hoàn tất chứng minh.** Ta có $|V| \ge 2^d$ với mọi $d \le \min(l, t)$. Vì $t > (\log_2 n)^2$ nên $t > \lfloor\sqrt{t}\rfloor \log_2 n$, và $l = \lfloor\sqrt{\varphi(r)}\log_2 n\rfloor \ge \lfloor\sqrt{t}\rfloor \log_2 n$. Chọn $d = \lfloor\sqrt{t}\log_2 n\rfloor + 1$ thì $2^d > n^{\sqrt{t}}$, suy ra $|V| > n^{\sqrt{t}}$. Theo Bổ đề 8, bắt buộc $n = p^k$ ($k > 0$). Nhưng nếu $k > 1$ thì thuật toán AKS đã dừng ở bước 1. Vậy $k = 1$ và $n$ là số nguyên tố.

### Tài liệu tham khảo

1. Wikipedia contributors, *Prime number*, Wikipedia, The Free Encyclopedia, 2018.
2. Vũ Đình Hòa, *Thuật toán xác định số nguyên tố với thời gian đa thức – Một sự kiện lớn trong lịch sử toán tin của nhân loại*, Tin học trong nhà trường, 2003.
3. Manindra Agrawal, Neeraj Kayal, Nitin Saxena, *PRIMES is in P*, Department of Computer Science & Engineering, Indian Institute of Technology Kanpur, 2002.
4. Fred Akalin, *Primality Testing in Polynomial Time (I)*, 2012.
