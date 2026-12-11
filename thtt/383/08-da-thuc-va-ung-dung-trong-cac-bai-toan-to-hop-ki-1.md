---
layout: thtt_article
title: "Đa thức và ứng dụng trong các bài toán tổ hợp (kì 1)"
slug: "08-da-thuc-va-ung-dung-trong-cac-bai-toan-to-hop-ki-1"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Trần Nam Dũng (GV trường ĐHKHTN TP. Hồ Chí Minh)"
issue: 383
month: "05"
year: 2009
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/383/08-da-thuc-va-ung-dung-trong-cac-bai-toan-to-hop-ki-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Đa thức là một trong các khái niệm quan trọng của toán học, có nhiều ứng dụng trong các lĩnh vực khác nhau: đại số, số học, hình học đại số, lý thuyết hàm ... Trong bài viết này, chúng tôi đề cập đến những ứng dụng của đa thức trong các bài toán tổ hợp.

## I. Đa thức và các bài toán về tổng con

Quy tắc nhân đơn thức $x^{a_1}\cdots x^{a_2}\cdots x^{a_n} = x^{a_1 + a_2 + \cdots + a_n}$, trong nhiều trường hợp, cho chúng ta những ứng dụng bất ngờ của đa thức vào các bài toán liên quan đến tổng con. Ta xem xét một số thí dụ.

### Bài toán 1 (IMO 1995)

*Cho $p$ là một số nguyên tố lẻ. Tìm số các tập con $A$ của tập hợp $\{1, 2, \dots, 2p\}$, biết rằng:*
*(i) $A$ chứa đúng $p$ phần tử;*
*(ii) Tổng các phần tử của $A$ chia hết cho $p$.*

**Lời giải.** Xét đa thức

$$P(x) = x^{p-1} + x^{p-2} + \dots + x + 1.$$

Đa thức này có $p - 1$ nghiệm phức phân biệt. Gọi $\alpha$ là một nghiệm bất kì của $P(x)$. Chú ý rằng $\alpha, \alpha^2, \dots, \alpha^{p-1}$ là $p - 1$ nghiệm phân biệt của $P(x)$ và $\alpha^p = 1$.

Do đó, theo định lí Viète, ta có

$$x^p - 1 = (x - \alpha)(x - \alpha^2)\cdots(x - \alpha^{p-1})(x - \alpha^p).$$

Xét đa thức $Q(x) = (x - \alpha)(x - \alpha^2)\cdots(x - \alpha^{2p})$. Gọi $H = \{A \subset \{1, 2, \dots, 2p\} : |A| = p\}$ và $S(A)$ là tổng các phần tử của $A$ $\left(S(A) = \sum_{x \in A} x\right)$.

Giả sử $Q(x) = \sum_{i=0}^{2p} a_i x^i$, khi đó $a_p = -\sum_{A \in H} \alpha^{S(A)}$.

Vì nếu $S(A) \equiv i \pmod p$ thì $\alpha^{S(A)} = \alpha^i$ nên $a_p = -\sum_{i=0}^{p-1} n_i \alpha^i$, trong đó $n_i$ là số các tập con $A$ của $H$ sao cho $S(A) \equiv i \pmod p$.

Mặt khác $Q(x) = (x^p - 1)^2$, suy ra $a_p = -2$. Thành thử có

$$\sum_{i=0}^{p-1} n_i \alpha^i = 2 \qquad (*)$$

Xét đa thức $R(x) = \sum_{i=1}^{p-1} n_i x^i + n_0 - 2$.

Từ $(*)$ suy ra $\alpha$ là một nghiệm của $R(x)$. Vì $\deg P = \deg R$ ($\deg G$ là kí hiệu bậc của đa thức $G(x)$) và $\alpha$ là một nghiệm bất kì của $P(x)$ nên $P(x)$ và $R(x)$ chỉ sai khác nhau hằng số nhân. Từ đó

$$n_{p-1} = n_{p-2} = \dots = n_1 = n_0 - 2,$$

suy ra

$$n_0 - 2 = \frac{n_{p-1} + n_{p-2} + \dots + n_1 + n_0 - 2}{p} = \frac{C_{2p}^p - 2}{p}.$$

Vậy đáp số của bài toán là $n_0 = 2 + \dfrac{C_{2p}^p - 2}{p}$. $\square$

---

Với mỗi *đa tập hợp* (các phần tử có thể trùng nhau) $A = \{x_1, x_2, \dots, x_n\}$ ta đặt

$$A^{(2)} = \{x_i + x_j \mid 1 \le i < j \le n\}.$$

Tập hợp $A^{(2)}$ có nhiều tính chất thú vị, chẳng hạn, khi $n = 3$, biết $A^{(2)}$ thì có thể biết được $A$, nhưng với $n = 4$ thì điều này không còn đúng nữa, chẳng hạn với $A = \{1, 4, 5, 6\}$, $B = \{2, 3, 4, 7\}$ thì $A^{(2)} = B^{(2)} = \{5, 6, 7, 9, 10, 11\}$. Vì thế nếu biết $A^{(2)} = \{5, 6, 7, 9, 10, 11\}$ thì không thể biết được $A$.

Một câu hỏi thú vị đặt ra là, với những giá trị nào của $n$ thì nếu biết $A^{(2)}$, ta có thể tìm được $A$? Kết quả bài toán dưới đây sẽ trả lời một phần câu hỏi đó.

### Bài toán 2

- *Với $n = 2^k$, chứng minh rằng tồn tại các đa tập hợp $A, B$ thỏa mãn các điều kiện:*
  1) $|A| = |B| = n$; 2) $A \ne B$; và 3) $A^{(2)} = B^{(2)}$.
- *Ngược lại, nếu tồn tại các đa tập hợp $A, B$ thỏa mãn các điều kiện 1), 2) và 3) thì $n = 2^k$.*

**Lời giải.**
- Ta chứng minh phần đầu bằng phương pháp quy nạp toán học. Với $k = 1$, có thể chọn $A = \{1, 4\}$, $B = \{2, 3\}$. Giả sử ta đã xây dựng được hai đa tập hợp $A, B$ sao cho 1) $|A| = |B| = 2^k$; 2) $A \ne B$; 3) $A^{(2)} = B^{(2)}$.
  Khi đó đặt $A^* = A \cup (B + s)$ và $B^* = (A + s) \cup B$, trong đó $A + s = \{a + s \mid a \in A\}$.
  Khi đó $|A^*| = |B^*| = 2^{k+1}$, $A^{*(2)} = B^{*(2)}$ và với $s$ đủ lớn thì $A^* \ne B^*$.
- Để chứng minh phần thứ hai ta giả sử tồn tại hai đa tập hợp $A$ và $B$ thỏa mãn các điều kiện 1), 2) và 3).
  Đặt $f(x) = x^{a_1} + x^{a_2} + \dots + x^{a_n}$, $g(x) = x^{b_1} + x^{b_2} + \dots + x^{b_n}$.
  Khi đó, từ điều kiện $A^{(2)} = B^{(2)}$ suy ra

  $$f^2(x) - f(x^2) = g^2(x) - g(x^2).$$

  Từ đó $f(x^2) - g(x^2) = (f(x) - g(x))(f(x) + g(x))$.
  Do $f(1) = g(1) = n$ nên $f(x) - g(x)$ chia hết cho $x - 1$. Đặt $f(x) - g(x) = (x - 1)^{k+1} h(x)$ ($h(1) \ne 0$) và thay vào PT trên ta được

  $$(x^2 - 1)^{k+1} h(x^2) = (x - 1)^{k+1} h(x)(f(x) + g(x)).$$

  Suy ra $(x + 1)^{k+1} h(x^2) = h(x)(f(x) + g(x))$.
  Thay $x = 1$, chú ý $h(1) \ne 0$ và $f(1) = g(1) = n$, ta được $n = 2^k$ (đpcm). $\square$

---

**Định nghĩa 1.** *Dãy phủ đầy đủ* là các cặp sắp thứ tự $(a_i; b_i)$ ($i = 1, 2, \dots, k$) các số nguyên không âm, sao cho với mọi số nguyên không âm $n$, tồn tại duy nhất một chỉ số $i$, $1 \le i \le k$ sao cho $n \equiv a_i \pmod{b_i}$.

Ví dụ với mọi số nguyên không âm $n$ thì $n$ hoặc đồng dư $1 \pmod 2$, hoặc đồng dư $0$ hoặc $2 \pmod 4$. Do đó $(1; 2), (0; 4), (2; 4)$ là một dãy phủ đầy đủ.

Bài toán dưới đây cung cấp một số tính chất thú vị của dãy phủ đầy đủ, cũng là những điều kiện cần để một dãy là dãy phủ đầy đủ.

### Bài toán 3

*Nếu $(a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)$ lập thành một dãy phủ đầy đủ thì*

1) $\dfrac{1}{b_1} + \dfrac{1}{b_2} + \dots + \dfrac{1}{b_n} = 1$.
2) $\dfrac{a_1}{b_1} + \dfrac{a_2}{b_2} + \dots + \dfrac{a_n}{b_n} = \dfrac{n - 1}{2}$.

**Lời giải.** Xét tổng $\sum_{i=1}^n \sum_{k=0}^\infty x^{a_i + kb_i}$, $|x| < 1$. Theo định nghĩa của dãy phủ đầy đủ thì với mọi $N$, tồn tại duy nhất một chỉ số $i$ sao cho $N$ đồng dư $a_i \pmod{b_i}$, tức là $N = a_i + kb_i$. Như vậy, $x^N$ xuất hiện đúng một lần trong tổng nói trên. Vậy ta có

$$\sum_{i=1}^n \sum_{k=0}^\infty x^{a_i + kb_i} = \sum_{t=0}^\infty x^t.$$

Từ công thức tính tổng cấp số nhân, ta được

$$\sum_{i=1}^n \frac{x^{a_i}}{1 - x^{b_i}} = \frac{1}{1 - x} \qquad (\text{chú ý } |x| < 1).$$

Ta sẽ khai thác đẳng thức quan trọng này để chứng minh các tính chất 1), 2). Để chứng minh 1), ta viết lại đẳng thức trên dưới dạng

$$\sum_{i=1}^n \frac{x^{a_i}(1 - x)}{1 - x^{b_i}} = 1 \quad \text{hay} \quad \sum_{i=1}^n \frac{x^{a_i}}{1 + x + \dots + x^{b_i - 1}} = 1 \qquad (*)$$

Cho $x \to 1$ ta được $\sum_{i=1}^n \dfrac{1}{b_i} = 1$.

Để chứng minh 2), ta lấy đạo hàm hai vế đẳng thức $(*)$ thì được

$$\sum_{i=1}^n \frac{a_i x^{a_i - 1}(1 + x + \dots + x^{b_i - 1}) - x^{a_i}(1 + 2x + \dots + (b_i - 1)x^{b_i - 2})}{(1 + x + \dots + x^{b_i - 1})^2} = 0.$$

Cho $x \to 1$, chú ý rằng $1 + 2 + \dots + (b_i - 1) = \dfrac{(b_i - 1)b_i}{2}$, ta được

$$\sum_{i=1}^n \frac{a_i b_i - \dfrac{(b_i - 1)b_i}{2}}{b_i^2} = 0 \quad \text{hay} \quad \sum_{i=1}^n \left(\frac{a_i}{b_i} - \frac{1}{2} + \frac{1}{2b_i}\right) = 0.$$

Từ kết quả câu 1) suy ra đpcm. $\square$

### Bài toán 4

*Chứng minh rằng từ $2n - 1$ số nguyên bất kì luôn tìm được $n$ số có tổng chia hết cho $n$.*

**Lời giải.** Với $n$ nhỏ, bài toán có thể chứng minh dễ dàng bằng cách xét các trường hợp. Ví dụ, với $n = 3$, ta chia $5$ số nguyên vào $3$ ô, ô chia $3$ dư $0$, ô chia $3$ dư $1$ và ô chia $3$ dư $2$. Nếu mỗi ô đều chứa ít nhất $1$ số thì chọn từ $3$ ô, mỗi ô một số, ta được $3$ số cần tìm. Nếu có $1$ ô nào đó rỗng thì sẽ có ít nhất $1$ ô có $3$ số và đó chính là $3$ số cần tìm.

Với $n = 5$, ta có thể lặp lại cách chứng minh tương tự, tuy nhiên số trường hợp cần xét sẽ nhiều hơn.

Nếu $n$ là hợp số, chẳng hạn $n = 9$, ta có thể sử dụng cách làm sau: áp dụng kết quả với $n = 3$, từ $17$ số $\{a_1, a_2, \dots, a_{17}\}$, dĩ nhiên có thể chọn ra $3$ số có tổng chia hết cho $3$. Không mất tính tổng quát, giả sử đó là $a_1 + a_2 + a_3$. Tiếp theo, từ $14$ số $\{a_4, a_5, \dots, a_{17}\}$, có thể chọn ra $3$ số có tổng chia hết cho $3$, giả sử đó là $a_4, a_5, a_6$. Tiếp tục như vậy, ta được các bộ ba số có tổng chia hết cho $3$, mà bằng cách đánh số lại nếu cần, giả sử đó là $(a_7, a_8, a_9)$, $(a_{10}, a_{11}, a_{12})$, $(a_{13}, a_{14}, a_{15})$.

Xét các số $s_1 = \dfrac{a_1 + a_2 + a_3}{3}$, $s_2 = \dfrac{a_4 + a_5 + a_6}{3}$, $\dots$, $s_5 = \dfrac{a_{13} + a_{14} + a_{15}}{3}$.

Theo cách xây dựng, $5$ số $s_1, s_2, \dots, s_5$ là các số nguyên. Áp dụng kết quả với $n = 3$, ta suy ra tồn tại $3$ số trong $5$ số này có tổng chia hết cho $3$. Không mất tính tổng quát, giả sử đó là $s_1, s_2, s_3$. Khi đó $a_1 + a_2 + a_3 + \dots + a_9 = 3(s_1 + s_2 + s_3)$ chia hết cho $9$ (đpcm).

Bằng cách làm tương tự, ta thấy rằng nếu bài toán đã đúng với $n = p$ và $n = q$ thì nó cũng đúng với $n = pq$. Vậy chỉ cần chứng minh bài toán đúng với $n = p$ là số nguyên tố. Ta sẽ chứng minh điều này.

Giả sử ngược lại, tồn tại $2p - 1$ số nguyên $a_1, a_2, \dots, a_{2p-1}$ sao cho mọi tổng con gồm $p$ phần tử của nó đều không chia hết cho $p$. Khi đó, theo định lí nhỏ Fermat ta có

$$(a_{i_1} + a_{i_2} + \dots + a_{i_p})^{p-1} \equiv 1 \pmod p.$$

Từ đó

$$\sum_{1 \le i_1 < i_2 < \dots < i_p \le 2p-1} (a_{i_1} + a_{i_2} + \dots + a_{i_p})^{p-1} \equiv C_{2p-1}^p \pmod p$$

(do có $C_{2p-1}^p$ tổng ở vế trái).

Do $C_{2p-1}^p$ không chia hết cho $p$. Vì thế, sẽ suy ra điều mâu thuẫn nếu chứng minh được rằng vế trái chia hết cho $p$. Ta chứng minh điều này bằng cách chứng minh, trong khai triển tổng vế trái, hệ số của $a_{i_1}^{s_1}\cdots a_{i_k}^{s_k}$ (với $s_1 + \dots + s_k = p - 1$) chia hết cho $p$.

Để có những số hạng như vậy, cần chọn thêm $p - k$ phần tử $i_{k+1}, \dots, i_p$ để bổ sung thành $p$ số và xét $(a_{i_1} + \dots + a_{i_k} + \dots + a_{i_p})^{p-1}$. Khai triển biểu thức này, ta sẽ được hệ số của $a_{i_1}^{s_1}\cdots a_{i_k}^{s_k}$ là $\dfrac{(p - 1)!}{s_1!\cdots s_k!}$.

Có $C_{2p-1-k}^{p-k}$ cách bổ sung, do đó hệ số của $a_{i_1}^{s_1}\cdots a_{i_k}^{s_k}$ trong khai triển ở vế trái là

$$C_{2p-1-k}^{p-k} \frac{(p - 1)!}{s_1!\cdots s_k!}.$$

Chú ý rằng $1 \le k \le p - 1$ nên $C_{2p-1-k}^{p-k}$ chia hết cho $p$. Từ đó, tất cả các số hạng $a_{i_1}^{s_1}\cdots a_{i_k}^{s_k}$ trong khai triển ở vế trái đều có hệ số chia hết cho $p$, tức là vế trái chia hết cho $p$. Mâu thuẫn. Chứng tỏ điều giả sử là sai. Bài toán được chứng minh cho $n = p$ và như vậy cho $n$ bất kì. $\square$

*(Kì sau đăng tiếp)*
