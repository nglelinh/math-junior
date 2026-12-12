---
layout: thtt_article
title: "Một số đẳng thức và bất đẳng thức các hàm số học và ứng dụng"
issue: 582
month: 12
year: 2025
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Ngọc (GV THPT chuyên Tiền Giang)"
pages: "31–37"
permalink: /thtt/582/mot-so-dang-thuc-va-bat-dang-thuc-cac-ham-so-hoc-va-ung-dung/
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/582/photos/sec-ppgt.webp' | relative_url }}" alt="Mục Phương pháp giải toán — THTT số 582">
</figure>

Trong đề thi VMO vài năm gần đây, bài số học thường được cho các hàm số học. Việc sử dụng các đẳng thức và bất đẳng thức các hàm số học rất hữu dụng để giải quyết các bài toán này. Bài viết nhỏ này sẽ minh chứng cho điều đó.

## 1. Các định nghĩa và tính chất cơ bản

### a) Các định nghĩa

Với mỗi số nguyên dương $$n$$, ta gọi:

- $$\tau(n)$$ là số các ước nguyên dương của $$n$$.
- $$\sigma(n)$$ là tổng tất cả các ước nguyên dương của $$n$$.
- $$\varphi(n)$$ (hàm Euler) là số các số nguyên dương không vượt quá $$n$$ và nguyên tố cùng nhau với $$n$$.
- $$S(n)$$ là tổng tất cả các chữ số của $$n$$.

### b) Các tính chất

**Tính chất 1.** Các hàm $$\tau(n), \sigma(n), \varphi(n)$$ là hàm nhân tính. Tức là: $$\forall m, n \in \mathbb{Z}^+, (m, n) = 1$$ thì

$$\tau(mn) = \tau(m) \cdot \tau(n); \qquad \sigma(mn) = \sigma(m) \cdot \sigma(n); \qquad \varphi(mn) = \varphi(m) \cdot \varphi(n).$$

**Tính chất 2.** Nếu số nguyên $$n > 1$$ có phân tích ra thừa số nguyên tố là $$n = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k}$$ với $$p_1 < p_2 < \dots < p_k$$ là các số nguyên tố thì:

- $$\tau(n) = (1 + \alpha_1)(1 + \alpha_2) \dots (1 + \alpha_k)$$.
- $$\sigma(n) = \prod_{i=1}^k (1 + p_i + \dots + p_i^{\alpha_i}) = \prod_{i=1}^k \dfrac{p_i^{\alpha_i + 1} - 1}{p_i - 1}$$. *(Bản in viết $$p_i^{\alpha_i} - 1$$ ở tử số, chỉnh lại $$p_i^{\alpha_i + 1} - 1$$ cho chính xác.)*
- $$\varphi(n) = \prod_{i=1}^k (p_i^{\alpha_i} - p_i^{\alpha_i - 1}) = p_1^{\alpha_1 - 1} p_2^{\alpha_2 - 1} \dots p_k^{\alpha_k - 1}(p_1 - 1)\dots(p_k - 1) = n\left(1 - \dfrac{1}{p_1}\right)\left(1 - \dfrac{1}{p_2}\right)\dots\left(1 - \dfrac{1}{p_k}\right)$$.

## 2. Một số đẳng thức các hàm số học và ứng dụng

**Đẳng thức 1.** *Cho $$n > 1$$ là số nguyên dương có $$\tau(n) = k$$. Gọi $$1 = d_1 < d_2 < \dots < d_k = n$$ là tất cả các ước nguyên dương của $$n$$. Khi đó $$n = d_i d_{k+1-i}, \, \forall i = 1, 2, \dots, k$$.*

**Thí dụ 1 (Serbia MO 2024 – China 2019).** *Tìm tất cả các số nguyên dương $$n$$ sao cho tất cả các ước dương của nó là $$1 = d_1 < d_2 < \dots < d_k = n$$, với $$k \ge 4$$ và thỏa mãn $$d_2 - d_1, d_3 - d_2, \dots, d_k - d_{k-1}$$ lập thành một cấp số nhân.*

**Lời giải.** Gọi $$q$$ là công bội của cấp số nhân. Ta có $$q \in \mathbb{Q}^+$$. Gọi $$p$$ là ước nguyên tố bé nhất của $$n$$. Khi đó $$d_2 = p$$. Ta có:

$$q^{k-2} = \frac{d_k - d_{k-1}}{d_2 - d_1} = \frac{n - \dfrac{n}{d_2}}{d_2 - 1} = \frac{n}{d_2} = \frac{n}{p} \in \mathbb{Z}^+ \Rightarrow q \in \mathbb{Z}^+.$$

Do đó $$n = p \cdot q^{k-2}$$. Ta sẽ chứng minh $$p = q$$. Thật vậy, giả sử $$p \ne q$$:

- Nếu $$q$$ là số nguyên tố thì $$k = \tau(n) = \tau(p q^{k-2}) = \tau(p) \cdot \tau(q^{k-2}) = 2(k - 1) \Rightarrow k = 2$$. Mâu thuẫn.
- Nếu $$q$$ là hợp số thì ta xét các trường hợp sau:
  - **TH1:** $$q = r^s$$, trong đó $$r$$ là số nguyên tố, $$s \ge 2$$. Khi đó: $$k = \tau(n) = \tau(pq^{k-2}) > \tau(q^{k-2}) = \tau(r^{s(k-2)}) = s(k - 2) + 1 \ge 2(k - 2) + 1 \Rightarrow k < 3$$. Mâu thuẫn.
  - **TH2:** $$q$$ có ít nhất $$2$$ ước nguyên tố là $$r, s$$ thì $$k = \tau(n) = \tau(pq^{k-2}) > \tau(q^{k-2}) \ge \tau(r^{k-2} s^{k-2}) = (k - 1)^2 \Rightarrow k^2 - k + 1 < 0$$. Mâu thuẫn.

Vậy $$p = q$$. Do đó $$n = p^{k-1}$$. Kiểm tra lại ta thấy thỏa mãn.

**Thí dụ 2 (USA 2024).** *Tìm tất cả các số nguyên $$n \ge 3$$ sao cho tất cả các ước dương của $$n!$$ là $$1 = d_1 < d_2 < \dots < d_k = n!$$ thỏa mãn*

$$d_2 - d_1 \le d_3 - d_2 \le \dots \le d_k - d_{k-1}.$$

**Lời giải.** Xét $$n = 3$$ ta có tất cả các ước dương của $$3! = 6$$ là $$1; 2; 3; 6$$ thỏa mãn vì $$2 - 1 = 3 - 2 < 6 - 3$$.

Xét $$n = 4$$ ta có tất cả các ước dương của $$4! = 24$$ là $$1; 2; 3; 4; 6; 8; 12; 24$$ thỏa mãn vì $$2 - 1 = 3 - 2 = 4 - 3 < 6 - 4 = 8 - 6 < 12 - 8 < 24 - 12$$.

Xét $$n \ge 5$$. Gọi $$x$$ là số nguyên dương bé nhất mà $$x \nmid n!$$. Vì $$5! \mid n!$$ nên $$x \ge 7$$. Do tính bé nhất của $$x$$ nên $$x - 2 \mid n!$$ và $$x - 1 \mid n!$$. Suy ra tồn tại chỉ số $$i$$ sao cho $$d_i = x - 2, d_{i+1} = x - 1$$. Vì $$x \nmid n!$$ nên $$d_{i+2} = x + m$$, với $$m \in \mathbb{Z}^+$$.

Vì $$n! = d_i d_{k+1-i} = d_{i+1} d_{k-i} = d_{i+2} d_{k-1-i}$$ nên

$$d_{k+1-i} = \frac{n!}{d_i} = \frac{n!}{x - 2}; \qquad d_{k-i} = \frac{n!}{x - 1}; \qquad d_{k-1-i} = \frac{n!}{x + m}.$$

Theo đề bài ta có: $$d_{k+1-i} - d_{k-i} \ge d_{k-i} - d_{k-1-i}$$

$$\Rightarrow \frac{1}{x - 2} - \frac{1}{x - 1} \ge \frac{1}{x - 1} - \frac{1}{x + m} \ge \frac{1}{x - 1} - \frac{1}{x + 1}$$

$$\Rightarrow \frac{1}{(x - 2)(x - 1)} \ge \frac{2}{(x + 1)(x - 1)} \Rightarrow x^2 - 1 \ge 2(x^2 - 3x + 2) \Rightarrow x^2 - 6x + 5 \le 0 \Rightarrow 1 \le x \le 5.$$

Điều này mâu thuẫn. Suy ra $$n \in \{3; 4\}$$.

*Cách 2.* Vì tồn tại các số nguyên liên tiếp là ước của $$n!$$ nhưng không phải tất cả các số nguyên $$\le n!$$ đều là ước của $$n!$$ nên tồn tại chỉ số $$i$$ sao cho $$d_i + 1 = d_{i+1}$$ và $$d_{i+1} + 1 < d_{i+2}$$. Đặt $$x - 2 = d_i \Rightarrow d_{i+1} = x - 1$$, $$d_{i+2} = x + m$$ với $$m \in \mathbb{Z}^+$$. Sau đó lí luận như trên.

**Đẳng thức 2.** *Tích tất cả các ước nguyên dương của số nguyên dương $$n$$ là $$\prod_{d \mid n} d = \sqrt{n^{\tau(n)}}$$.*

**Chứng minh.**

$$\prod_{d \mid n} d = \sqrt{\left(\prod_{d \mid n} d\right)\left(\prod_{d \mid n} \frac{n}{d}\right)} = \sqrt{n^{\tau(n)}}.$$

**Thí dụ 3.** *Tìm tất cả các số nguyên dương $$n$$ sao cho tổng và tích tất cả các ước dương của nó lần lượt là $$2n$$ và $$n^2$$.*

**Lời giải.** Ta có tích tất cả các ước của số nguyên dương $$n$$ là $$\prod_{d \mid n} d = \sqrt{n^{\tau(n)}} = n^2 \Rightarrow \tau(n) = 4$$.

Đặt $$a = d_2, b = d_3$$. Theo giả thiết ta có:

$$\begin{cases} 1 + a + b + n = 2n \\ 1 \cdot n \cdot a \cdot b = n^2 \end{cases} \Rightarrow \begin{cases} a + b = n - 1 \\ ab = n \end{cases} \Rightarrow ab - a - b = 1 \Rightarrow (a - 1)(b - 1) = 2.$$

Suy ra: $$\begin{cases} a - 1 = 1 \\ b - 1 = 2 \end{cases}$$ hoặc $$\begin{cases} a - 1 = 2 \\ b - 1 = 1 \end{cases}$$, tức $$(a, b) = (2, 3)$$ hoặc $$(3, 2)$$. Do đó: $$n = 6$$.

**Thí dụ 4 (All-Russia MO 2001).** *Tồn tại hay không một số nguyên dương sao cho tích các ước thực sự của nó tận cùng bởi đúng $$2001$$ chữ số $$0$$?*

**Lời giải.** Ta có tích tất cả các ước của số nguyên dương $$n$$ là $$\prod_{d \mid n} d = \sqrt{n^{\tau(n)}}$$. Do đó tích các ước thực sự của $$n$$ bằng $$n^{\frac{1}{2}\tau(n) - 1}$$.

Đặt $$\alpha = \dfrac{1}{2}\tau(n) - 1$$. Theo giả thiết thì $$n^\alpha$$ chia hết cho $$10^{2001}$$ nên $$n$$ phải chia hết cho $$2$$ và $$5$$. Để $$n^\alpha$$ tận cùng bởi đúng $$2001$$ chữ số $$0$$ thì

$$\alpha v_2(n) = 2001 \text{ và } \alpha v_5(n) \ge 2001 \qquad \text{hoặc} \qquad \alpha v_2(n) \ge 2001 \text{ và } \alpha v_5(n) = 2001.$$

Ta có thể chọn $$v_2(n) = v_5(n) = 1$$ và $$\alpha = 2001$$, khi đó $$\tau(n) = 4004 = 2 \cdot 2 \cdot 7 \cdot 11 \cdot 13$$. Một số nguyên dương $$n$$ thỏa mãn các điều kiện như thế là $$n = 2 \cdot 5 \cdot 7^6 \cdot 11^{10} \cdot 13^{12}$$.

**Đẳng thức 3.** *Cho số nguyên $$n > 1$$. Khi đó tổng tất cả các số nguyên dương nhỏ hơn $$n$$ mà nguyên tố cùng nhau với $$n$$ bằng $$\dfrac{n\varphi(n)}{2}$$.*

**Chứng minh.** Gọi $$a_1, a_2, \dots, a_{\varphi(n)}$$ là tất cả các số nguyên dương nhỏ hơn $$n$$ mà nguyên tố cùng nhau với $$n$$. Ta thấy nếu $$(k, n) = 1$$ thì $$(n - k, n) = 1$$. Do đó:

$$S = \sum_{i=1}^{\varphi(n)} a_i = \sum_{i=1}^{\varphi(n)} (n - a_i) \Rightarrow 2S = \sum_{i=1}^{\varphi(n)} n = n\varphi(n) \Rightarrow S = \frac{n\varphi(n)}{2}.$$

**Thí dụ 5 (Dutch TST 2024).** *Với mỗi số nguyên dương $$n$$, gọi $$\alpha(n)$$ là trung bình cộng của tất cả các ước dương của $$n$$ và $$\beta(n)$$ là trung bình cộng của tất cả các số nguyên dương $$k \le n$$ mà nguyên tố cùng nhau với $$n$$. Tìm tất cả các số nguyên dương $$n$$ sao cho $$\alpha(n) = \beta(n)$$.*

**Lời giải.** Với $$n = 1$$ thì hiển nhiên $$\alpha(1) = \beta(1)$$. Xét $$n > 1$$. Gọi $$\tau(n)$$ là số các ước nguyên dương của $$n$$ và $$\sigma(n)$$ là tổng tất cả các ước nguyên dương của $$n$$. Ta có: $$\alpha(n) = \dfrac{\sigma(n)}{\tau(n)}$$ và $$\beta(n) = \dfrac{\frac{n\varphi(n)}{2}}{\varphi(n)} = \dfrac{n}{2}$$.

Như vậy: $$\alpha(n) = \beta(n) \Leftrightarrow \dfrac{\sigma(n)}{\tau(n)} = \dfrac{n}{2}$$ $$(*)$$. Ta xét các trường hợp sau:

- **TH1:** $$\tau(n) = 2 \Rightarrow n$$ là số nguyên tố, $$\sigma(n) = n + 1, \tau(n) = 2$$. Không thỏa mãn $$(*)$$.
- **TH2:** $$\tau(n) = 3 \Leftrightarrow n = p^2$$ ($$p$$ nguyên tố) $$\Rightarrow \sigma(n) = 1 + p + p^2$$. Suy ra $$(*) \Leftrightarrow \dfrac{1 + p + p^2}{3} = \dfrac{p^2}{2} \Leftrightarrow p^2 - 2p - 2 = 0$$. Không thỏa mãn.
- **TH3:** $$\tau(n) \ge 4$$. Ta thấy nếu $$d \mid n$$ thì $$\dfrac{n}{d}$$ cũng là ước của $$n$$. Với $$2 \le d < n, d \mid n$$ thì $$d + \dfrac{n}{d} \le 2 + \dfrac{n}{2} \le 1 + n$$ $$(1)$$. Thật vậy, vì $$d < n, d \mid n$$ nên $$n = kd \ge 2d$$ ($$k \in \mathbb{Z}, k \ge 2$$). Do đó: $$(2 - d)\left(\dfrac{n}{2d} - 1\right) \le 0 \Rightarrow 2 - d \ge \dfrac{n}{d} - \dfrac{n}{2}$$ và $$2 + \dfrac{n}{2} \le 1 + n \Leftrightarrow n \ge 2$$ (đúng). Suy ra:

$$\sigma(n) \le \frac{\tau(n)}{4}\left(n + 1 + 2 + \frac{n}{2}\right) = \frac{\tau(n)}{4}\left(\frac{3n}{2} + 3\right) \Rightarrow \frac{n}{2} = \frac{\sigma(n)}{\tau(n)} \le \frac{3n}{8} + \frac{3}{4} \Rightarrow n \le 6.$$

Vì $$\tau(n) \ge 4$$ nên $$n = 6$$. Thử lại $$\tau(6) = 4, \sigma(6) = 1 + 2 + 3 + 6 = 12$$, thỏa mãn $$(*)$$.

Vậy $$n = 1$$ hoặc $$n = 6$$.

## 3. Một số bất đẳng thức các hàm số học và ứng dụng

**Bất đẳng thức 1.** *Cho số nguyên dương $$n > 1$$. Khi đó ta có $$\sigma(n) \ge \sqrt{n} \cdot \tau(n)$$.*

**Chứng minh.** Giả sử $$\tau(n) = k$$ và $$1 = d_1 < d_2 < \dots < d_k = n$$ là tất cả các ước nguyên dương của $$n$$. Khi đó $$\dfrac{n}{d_1} > \dfrac{n}{d_2} > \dots > \dfrac{n}{d_k}$$ cũng là tất cả các ước nguyên dương của $$n$$. Do đó:

$$2\sigma(n) = \sum_{i=1}^k \left(d_i + \frac{n}{d_i}\right) \ge \sum_{i=1}^k 2\sqrt{n} = 2\sqrt{n} \cdot k = 2\sqrt{n} \cdot \tau(n) \Rightarrow \sigma(n) \ge \sqrt{n} \cdot \tau(n).$$

**Thí dụ 6 (Australia Beginners' Competition 2018).** *Tìm tất cả các số nguyên dương $$x$$ sao cho $$\tau(x)\sigma(x) = 96$$.*

**Lời giải.** Dễ kiểm tra $$x \le 8$$ không thỏa mãn yêu cầu bài toán. Xét trường hợp $$x \ge 9$$. Ta có:

$$\sigma(x) \ge \sqrt{x} \cdot \tau(x) \Rightarrow 96 \ge \sqrt{x} \cdot \tau^2(x) \ge 3\tau^2(x) \Rightarrow \tau(x) \le 5.$$

Mặt khác theo giả thiết thì $$\tau(x) \mid 96$$, thành thử $$\tau(x) \in \{2, 3, 4\}$$.

- Nếu $$\tau(x) = 2$$ thì $$x$$ là số nguyên tố và $$\sigma(x) = 1 + x = 48$$, dẫn tới $$x = 47$$.
- Nếu $$\tau(x) = 3$$ thì $$x = p^2$$ ($$p$$ nguyên tố) và $$\sigma(x) = 1 + p + p^2 = 32$$ (không có số nguyên tố nào thỏa mãn).
- Nếu $$\tau(x) = 4$$ thì $$\sigma(x) = 24$$. Khi đó $$x = p^3$$ ($$p$$ nguyên tố) hoặc $$x = pq$$, trong đó $$p < q$$ là hai số nguyên tố.
  - **TH1:** $$x = p^3 \Rightarrow \sigma(x) = 1 + p + p^2 + p^3 = 24$$. Nếu $$p \ge 3$$ thì $$p^3 \ge 27 > 24$$ nên $$p = 2$$, không thỏa mãn.
  - **TH2:** $$x = pq \Rightarrow \sigma(x) = 1 + p + q + pq = 24 \Rightarrow (1 + p)(1 + q) = 24 = 2 \cdot 12 = 3 \cdot 8 = 4 \cdot 6$$. Từ đó suy ra $$(p, q) = (2; 7), (3; 5) \Rightarrow x \in \{14; 15\}$$.

Vậy tất cả các giá trị cần tìm của $$x$$ là $$x \in \{14; 15; 47\}$$.

**Bất đẳng thức 2.** *Nếu $$n$$ là số chính phương lẻ thì $$n \ge \tau^2(n)$$.*

**Chứng minh.** Vì $$n$$ là số chính phương lẻ nên $$n = p_1^{2\alpha_1} p_2^{2\alpha_2} \dots p_k^{2\alpha_k}$$ với $$p_1 < p_2 < \dots < p_k$$ là các số nguyên tố lẻ, $$\alpha_i \in \mathbb{N}$$. Khi đó $$\tau(n) = (1 + 2\alpha_1)(1 + 2\alpha_2)\dots(1 + 2\alpha_k)$$. Ta có:

$$p_i \ge 3 \Rightarrow p_i^{\alpha_i} \ge 3^{\alpha_i} = (1 + 2)^{\alpha_i} \ge 1 + 2\alpha_i, \quad \forall i = 1, 2, \dots, k.$$

Do đó: $$\sqrt{n} = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k} \ge (1 + 2\alpha_1)(1 + 2\alpha_2)\dots(1 + 2\alpha_k) = \tau(n) \Rightarrow n \ge \tau^2(n)$$. Dấu "$$=$$" xảy ra $$\Leftrightarrow \alpha_i = 0, \forall i$$ hoặc $$(k = 1, \alpha_1 = 1, p_1 = 3) \Leftrightarrow n = 1$$ hoặc $$n = 9$$.

**Thí dụ 7 (Canada 1999).** *Tìm tất cả các số nguyên dương $$n$$ sao cho $$n = \tau^2(n)$$.*

**Lời giải.** Vì $$n = \tau^2(n)$$ nên $$n$$ là số chính phương. Do đó $$\tau(n)$$ là số lẻ, suy ra $$n = \tau^2(n)$$ cũng là số lẻ. Do đó $$n \ge \tau^2(n)$$. Dấu "$$=$$" xảy ra $$\Leftrightarrow n = 1$$ hoặc $$n = 9$$.

**Bất đẳng thức 3.** *Nếu $$n$$ có $$k \ge 1$$ ước nguyên tố phân biệt thì $$n + 1 \le \sigma(n) < n(k + 1)$$.*

**Chứng minh.** Giả sử phân tích ra thừa số nguyên tố của $$n$$ là $$n = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k}$$, trong đó $$p_1 < p_2 < \dots < p_k$$ là các số nguyên tố và $$\alpha_i \in \mathbb{Z}^+$$. Vì $$n$$ có $$k \ge 1$$ ước nguyên tố nên $$n \ge 2$$ và $$1, n$$ là ước của $$n$$ nên $$\sigma(n) \ge n + 1$$.

Ta có: $$\sigma(n) = (1 + p_1 + \dots + p_1^{\alpha_1})\dots(1 + p_k + \dots + p_k^{\alpha_k})$$

$$\Rightarrow \frac{\sigma(n)}{n} = \prod_{i=1}^k \left(1 + \frac{1}{p_i} + \dots + \frac{1}{p_i^{\alpha_i}}\right) = \prod_{i=1}^k \frac{1 - \dfrac{1}{p_i^{\alpha_i + 1}}}{1 - \dfrac{1}{p_i}} < \prod_{i=1}^k \frac{1}{1 - \dfrac{1}{p_i}}.$$

Vì $$p_i \ge i + 1$$ nên

$$\frac{\sigma(n)}{n} < \prod_{i=1}^k \frac{1}{1 - \dfrac{1}{p_i}} \le \prod_{i=1}^k \frac{1}{1 - \dfrac{1}{i + 1}} = \prod_{i=1}^k \frac{i + 1}{i} = k + 1 \Rightarrow \sigma(n) < n(k + 1).$$

**Thí dụ 8 (APMO 2023).** *Tìm tất cả các số nguyên dương $$n \ge 2$$ thỏa mãn $$\dfrac{\sigma(n)}{p(n) - 1} = n$$ trong đó $$\sigma(n)$$ là tổng tất cả các ước nguyên dương của $$n$$ và $$p(n)$$ là ước nguyên tố lớn nhất của $$n$$.*

**Lời giải.** Giả sử phân tích ra thừa số nguyên tố của $$n$$ là $$n = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k}$$, trong đó $$p_1 < p_2 < \dots < p_k$$ là các số nguyên tố và $$\alpha_i \in \mathbb{Z}^+$$. Khi đó $$p(n) = p_k$$. Theo đề bài ta có:

$$p_k - 1 = \frac{\sigma(n)}{n} < k + 1 \Rightarrow p_k < k + 2.$$

Vì $$p_k \ge k + 1$$ nên $$p_k = k + 1 \Rightarrow \sigma(n) = kn$$. Vì $$p_k = k + 1$$ nên $$k \le 2$$.

- Nếu $$k = 1$$ thì $$\sigma(n) = n$$. Mâu thuẫn vì $$\sigma(n) \ge n + 1, \forall n \ge 2$$.
- Nếu $$k = 2$$ thì $$p_1 = 2, p_2 = 3$$ và $$\sigma(n) = 2n$$. Khi đó:

$$2 = \frac{\sigma(n)}{n} = \left(1 + \frac{1}{2} + \dots + \frac{1}{2^{\alpha_1}}\right)\left(1 + \frac{1}{3} + \dots + \frac{1}{3^{\alpha_2}}\right) \ge \left(1 + \frac{1}{2}\right)\left(1 + \frac{1}{3}\right) = \frac{3}{2} \cdot \frac{4}{3} = 2.$$

Dấu "$$=$$" xảy ra $$\Leftrightarrow \alpha_1 = \alpha_2 = 1$$. Khi đó $$n = 6$$.

**Bất đẳng thức 4.** *Cho số nguyên dương $$n$$. Khi đó ta có $$\sigma(n) < n\sqrt{2\tau(n)}$$.*

**Chứng minh.** Đặt $$k = \tau(n)$$ và gọi $$1 = d_1 < d_2 < \dots < d_k = n$$ là tất cả các ước nguyên dương của $$n$$. Ta cần chứng minh:

$$\sigma(n) = \frac{n}{d_1} + \frac{n}{d_2} + \dots + \frac{n}{d_k} < n\sqrt{2k} \Leftrightarrow \frac{1}{d_1} + \frac{1}{d_2} + \dots + \frac{1}{d_k} < \sqrt{2k}.$$

Thật vậy, ta có:

$$\left(\frac{1}{d_1} + \frac{1}{d_2} + \dots + \frac{1}{d_k}\right)^2 \le k\left(\frac{1}{d_1^2} + \frac{1}{d_2^2} + \dots + \frac{1}{d_k^2}\right) \le k\left(\frac{1}{1^2} + \frac{1}{2^2} + \dots + \frac{1}{k^2}\right).$$

Mặt khác ta lại có:

$$\frac{1}{1^2} + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{k^2} < 1 + \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \dots + \frac{1}{(k - 1)k} = 2 - \frac{1}{k} < 2.$$

Do đó $$\left(\dfrac{1}{d_1} + \dfrac{1}{d_2} + \dots + \dfrac{1}{d_k}\right)^2 < 2k$$. Từ đó ta có bất đẳng thức cần chứng minh.

**Thí dụ 9.** *Tìm tất cả các số nguyên dương $$n$$ thỏa mãn: $$\sigma(n) = n\sqrt{3\tau(n) - 8}$$.*

**Lời giải.** Ta có: $$\sigma(n) = n\sqrt{3\tau(n) - 8} < n\sqrt{2\tau(n)} \Rightarrow \tau(n) < 8$$. Vì $$3\tau(n) - 8$$ là số chính phương nên $$\tau(n) \in \{3; 4\}$$.

- Nếu $$\tau(n) = 3$$ thì $$\sigma(n) = n$$. Loại vì $$\sigma(n) \ge n + 1$$.
- Nếu $$\tau(n) = 4$$ thì $$\sigma(n) = 2n$$. Khi đó $$n = p^3$$ ($$p$$ nguyên tố) hoặc $$n = pq$$, trong đó $$p < q$$ là hai số nguyên tố.
  - **TH1:** $$n = p^3 \Rightarrow \sigma(n) = 1 + p + p^2 + p^3 = 2p^3$$. Phương trình không có nghiệm nguyên.
  - **TH2:** $$n = pq \Rightarrow \sigma(n) = 1 + p + q + pq = 2pq \Rightarrow (p - 1)(q - 1) = 2 \Rightarrow \begin{cases} p = 2 \\ q = 3. \end{cases}$$

Từ đó suy ra $$n = 6$$.

**Bất đẳng thức 5.** *Cho số nguyên dương $$n$$. Khi đó ta có $$\tau(n) \le 2\sqrt{n}$$.*

**Chứng minh.** Hiển nhiên bất đẳng thức đúng với $$n = 1$$. Với $$n > 1$$, gọi $$d_1 < d_2 < \dots < d_k$$ là các ước không vượt quá $$\sqrt{n}$$ của $$n$$, $$d_k \le \sqrt{n}$$. Khi đó các ước lớn hơn hoặc bằng $$\sqrt{n}$$ là $$\dfrac{n}{d_1} > \dfrac{n}{d_2} > \dots > \dfrac{n}{d_k}$$. Vì $$\dfrac{n}{d_k} \ge \sqrt{n}$$ nên số các ước của $$n$$ là $$\tau(n) \le 2k \le 2d_k \le 2\sqrt{n}$$.

**Thí dụ 10 (VMO 2024).** *Với mỗi số nguyên dương $$n$$, gọi $$\tau(n)$$ là số các ước nguyên dương của $$n$$. Giải phương trình nghiệm nguyên dương $$\tau(n) + 2023 = n$$ với $$n$$ là ẩn số.*

**Lời giải.** Ta có: $$\tau(n) \le 2\sqrt{n}$$. Do đó:

$$n = \tau(n) + 2023 \le 2\sqrt{n} + 2023 \Rightarrow (\sqrt{n} - 1)^2 \le 2024 \Rightarrow n \le 2115.$$

Nếu $$n$$ là số nguyên tố thì $$\tau(n) = 2 \Rightarrow n = 2025$$ không thỏa mãn. Do đó $$\tau(n) \ge 3 \Rightarrow 2026 \le n \le 2115$$.

- Nếu $$n$$ chẵn thì $$\tau(n)$$ là số lẻ, do đó $$n$$ là số chính phương chẵn. Mà $$44^2 < 2023 < n \le 2115 < 46^2$$, điều này mâu thuẫn.
- Nếu $$n$$ lẻ thì $$n = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_s^{\alpha_s}$$, trong đó $$3 \le p_1 < p_2 < \dots < p_s$$ là các số nguyên tố, $$\alpha_i \in \mathbb{Z}^+$$. Vì $$3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 > 2115$$ nên $$s \le 4$$. Ta xét các trường hợp sau:
  - **TH1:** $$s = 4$$. Vì $$3^2 \cdot 5 \cdot 7 \cdot 11 > 2115$$ nên $$\alpha_1 + \alpha_2 + \alpha_3 + \alpha_4 \le 4 \Rightarrow \alpha_1 = \dots = \alpha_4 = 1 \Rightarrow \tau(n) = 16$$.
  - **TH2:** $$s = 3$$. Vì $$3^4 \cdot 5 \cdot 7 > 2115$$ nên $$\alpha_1 + \alpha_2 + \alpha_3 \le 5$$. Do đó $$(\alpha_1; \alpha_2; \alpha_3) = (1; 1; 1), (1; 1; 2), (1; 2; 2), (1; 1; 3)$$ và các hoán vị. Suy ra $$\tau(n) \le 16$$.
  - **TH3:** $$s = 2$$. Vì $$3^6 \cdot 5 > 2115 \Rightarrow \alpha_1 + \alpha_2 \le 6 \Rightarrow \tau(n) = (1 + \alpha_1)(1 + \alpha_2) \le \dfrac{1}{4}(2 + \alpha_1 + \alpha_2)^2 \le 16$$.
  - **TH4:** $$s = 1$$. Vì $$3^7 > 2115$$ nên $$\alpha_1 \le 6 \Rightarrow \tau(n) \le 7$$.

Như vậy, ta luôn có $$\tau(n) \le 16 \Rightarrow 2027 \le n \le 2039$$. Vì $$n$$ lẻ nên $$n \in \{2027; 2029; 2031; 2033; 2035; 2037; 2039\}$$. Thử lại ta thấy không thỏa mãn. *(Phương trình vô nghiệm.)*

**Bất đẳng thức 6.** *Nếu số nguyên dương $$n$$ có $$i$$ chữ số thì $$n \ge 10^{i-1}$$ và $$S(n) \le 9i$$.*

**Thí dụ 11.** *Tìm tất cả các số nguyên dương $$n$$ thỏa mãn $$n = 2(S(n))^3 + 8$$, trong đó $$S(n)$$ là tổng các chữ số của $$n$$.*

**Lời giải.** Gọi $$i$$ là số các chữ số của $$n$$. Ta có $$n \ge 10^{i-1}$$ và $$S(n) \le 9i$$. Do đó

$$10^{i-1} \le 2(9i)^3 + 8 = 1458 i^3 + 8 \quad (*).$$

Xét dãy số $$u_k = \dfrac{10^{k-1}}{k^3}, \, k \ge 1$$. Ta có:

$$\frac{u_{k+1}}{u_k} = \frac{10k^3}{(k + 1)^3} = 10\left(1 - \frac{1}{k + 1}\right)^3 \ge 10\left(1 - \frac{1}{2}\right)^3 = 10 \cdot \frac{1}{8} > 1.$$

Do đó $$(u_k)$$ là dãy số tăng. Mà $$u_7 = \dfrac{10^6}{7^3} > 1459$$. Do đó $$u_k > 1459, \forall k \ge 7 \Rightarrow 10^{k-1} \ge 1459k^3 = 1458k^3 + k^3 > 1458k^3 + 8, \forall k \ge 7$$.

Vì vậy từ $$(*)$$ suy ra $$i \le 6$$. Do đó $$S(n) \le 9 \cdot 6 = 54$$. Vì $$n \equiv S(n) \pmod{9}$$ nên

$$n \equiv 2n^3 + 8 \pmod{9} \Rightarrow n(2n^2 - 1) + 8 \vdots 9.$$

Suy ra $$n \equiv 1 \pmod{9}$$. Do đó $$S(n) \equiv 1 \pmod{9} \Rightarrow S(n) \in \{1; 10; 19; 28; 37; 46\}$$. Suy ra:

$$n \in \{10; 2008; 13726; 43912; 101314; 194680\}.$$

Thử lại ta nhận $$n \in \{10; 2008; 13726\}$$.

## Bài tập rèn luyện

1. *(Romanian District Olympiad 2024)* Cho $$n > 1$$ là số nguyên dương. Gọi $$1 = d_1 < d_2 < \dots < d_k = n$$ ($$k \ge 3$$) là tất cả các ước dương của $$n$$. Giả sử rằng phương trình $$d_{i+2}x^2 - 2d_{i+1}x + d_i = 0$$ có nghiệm thực với mọi $$i = 1, 2, \dots, k - 2$$. Chứng minh rằng $$n = p^{k-1}$$, trong đó $$p$$ là số nguyên tố.
2. *(Bulgaria MO 2024)* Một số nguyên dương $$n$$ được gọi là "tốt" nếu $$2 \mid \tau(n)$$ và nếu tất cả các ước nguyên dương của $$n$$ là $$1 = d_1 < d_2 < \dots < d_{2k-1} < d_{2k} = n$$ thì $$d_{k+1} - d_k = 2$$ và $$d_{k+2} - d_{k-1} = 65$$. Tìm số nguyên dương $$n$$ "tốt" bé nhất.
3. *(Kyiv City MO 2024)* Tìm số nguyên dương $$n$$ bé nhất sao cho nó có ít nhất $$7$$ ước dương là $$1 = d_1 < d_2 < \dots < d_k = n$$, trong đó $$k \ge 7$$ và thỏa mãn $$d_7 = 2d_5 + 1$$ và $$d_7 = 3d_4 - 1$$.
4. Với mỗi số nguyên dương $$n$$, gọi $$\tau(n)$$ là số các ước nguyên dương của $$n$$ và $$t(n)$$ là số các ước nguyên dương $$d$$ của $$n$$ sao cho $$d + 1 \mid n + 1$$. Tìm giá trị lớn nhất của $$2t(n) - \tau(n)$$, trong đó $$n \in \mathbb{Z}^+$$.
5. *(Belarus MO 1999)* Cho $$a$$ và $$b$$ là các số nguyên dương. Chứng minh nếu tích các ước nguyên dương của $$a$$ (kể cả $$1$$ và $$a$$) bằng tích các ước nguyên dương của $$b$$ (kể cả $$1$$ và $$b$$) thì $$a = b$$.
6. *(IMO SL 2002)* Cho số nguyên dương $$n \ge 2$$, $$1 = d_1 < d_2 < \dots < d_k = n$$ là tất cả các ước của $$n$$. Đặt $$S = d_1d_2 + d_2d_3 + \dots + d_{k-1}d_k$$. Chứng minh rằng $$S < n^2$$. Tìm điều kiện của $$n$$ để $$\dfrac{n^2}{S}$$ là một ước của $$n$$.
7. Chứng minh rằng $$\varphi(n) \cdot \tau(n) \ge n, \, \forall n \in \mathbb{N}^*$$.
8. a) Chứng minh rằng với mọi số tự nhiên $$n \ge 2$$ thì $$\sigma(n) + \varphi(n) \ge 2n$$. b) Cho hai số nguyên dương $$m$$ và $$n$$ sao cho $$n \ge m!$$. Chứng minh rằng $$\varphi(n) \ge (m - 1)!$$.
9. Cho số nguyên dương $$n \ge 2$$ thỏa mãn $$\dfrac{\sigma(n)}{n} = 2p(n) - \dfrac{38}{5}$$, trong đó $$\sigma(n)$$ là tổng tất cả các ước nguyên dương của $$n$$ và $$p(n)$$ là ước nguyên tố lớn nhất của $$n$$. a) Chứng minh rằng $$p(n) = 5$$. b) Tìm tất cả các số nguyên $$n \ge 2$$ thỏa mãn hệ thức trên.
10. *(Ireland 1999)* Tìm tất cả các số nguyên dương $$n$$ sao cho: $$n = (\tau(n))^4$$.
11. Với mỗi số nguyên dương $$n$$, kí hiệu $$\bar{s}(n)$$ là trung bình cộng của tất cả các ước nguyên dương của $$n$$ (kể cả $$1$$ và $$n$$). Chứng minh với mọi số nguyên dương $$n$$ thì $$\sqrt{n} \le \bar{s}(n) \le \dfrac{n + 1}{2}$$.
12. Với mỗi số nguyên dương $$k$$, kí hiệu $$S(k)$$ là tổng các chữ số của $$k$$. Tìm tất cả các đa thức $$P(x) \in \mathbb{Z}[x]$$ sao cho với mọi số nguyên $$n \ge 2023$$ thì $$P(n) \ge 0$$ và $$S(P(n)) = P(S(n))$$.
13. Tìm tất cả các số nguyên dương $$n$$ sao cho tồn tại số nguyên dương $$m$$ thỏa mãn $$m + 2S(m) = n$$, trong đó $$S(m)$$ là tổng các chữ số của $$m$$.
