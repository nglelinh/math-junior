---
layout: thtt_article
title: "Dãy số lồi"
slug: 07-day-so-loi
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Kiều Đình Minh – Nguyễn Tiến Long (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 486
month: "12"
year: 2017
magazine_pages: "19-23"
pages: [21, 22, 23, 24, 25]
lang: vi
permalink: /thtt/486/07-day-so-loi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Biểu trưng chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
  <figcaption>Tìm hiểu sâu thêm toán học sơ cấp</figcaption>
</figure>

Dãy số lồi đã từng xuất hiện trong những năm 70 của thế kỷ trước nhưng chưa được quan tâm đúng mức, mặc dù dãy số này cũng có những ứng dụng nhất định. Ngày nay, người ta cũng đã nghiên cứu khá nhiều về dãy số lồi và các mở rộng của nó. Trong bài báo này chúng tôi muốn trình bày một cách cơ bản, có hệ thống và tương đối đầy đủ các kiến thức cơ sở về dãy số lồi cũng như những áp dụng của nó trong việc giải các bài toán thi Olympic.

## 1. Định nghĩa

**Định nghĩa 1.** Dãy các số thực $(a_n)_1^{+\infty}$ được gọi là *lồi* nếu $a_{k-1} + a_{k+1} \ge 2a_k$ với mọi $k \ge 2$ và gọi là *lõm* nếu thỏa mãn $a_{k-1} + a_{k+1} \le 2a_k$ với mọi $k \ge 2$.

**Định nghĩa 2.** Dãy số dương $(a_n)_1^{+\infty}$ được gọi là *lồi lôgarit* nếu $a_{k+1}a_{k-1} \ge a_k^2$ với mọi $k \ge 2$ và gọi là *lõm lôgarit* nếu $a_{k+1}a_{k-1} \le a_k^2$ với mọi $k \ge 2$.

## 2. Tính chất

**Định lý 1.** *Cho dãy số lồi $(a_n)_1^{+\infty}$, khi đó với mọi $n > l \ge k \ge 1$ thì $a_{n-l} + a_{n+l} \ge a_{n-k} + a_{n+k}$.*

*Chứng minh.* Đặt $\Delta a_i = a_{i+1} - a_i$, $i \ge 1$, suy ra $\Delta a_{i+1} \ge \Delta a_i, \forall i \ge 1$. Ta có
$$a_{n+l} - a_{n+k} = \sum_{i=n+k}^{n+l-1} \Delta a_i; \qquad a_{n-k} - a_{n-l} = \sum_{i=n-l}^{n-1-k} \Delta a_i.$$
Vì $\Delta a_{i+1} \ge \Delta a_i, \forall i \ge 1$ nên suy ra
$$\sum_{i=n+k}^{n+l-1} \Delta a_i \ge \sum_{i=n-l}^{n-1-k} \Delta a_i.$$
Do đó $a_{n-l} + a_{n+l} \ge a_{n-k} + a_{n+k}$.

**Định lý 2.** *Với mọi dãy số lồi $(a_i)_1^{+\infty}$ thì*
$$\max\{a_1, a_2, \ldots, a_n\} = \max\{a_1, a_n\}.$$

*Chứng minh.*
- Nếu với mọi $k \ge 1$ ta có $a_k \ge a_{k+1}$, khi đó $\max\{a_1, a_2, \ldots, a_n\} = a_1 = \max\{a_1, a_n\}$.
- Nếu tồn tại $k$ nhỏ nhất, $k \ge 1$ thỏa mãn $a_k < a_{k+1}$, ta có $a_k + a_{k+2} \ge 2a_{k+1} \Rightarrow a_{k+1} < a_{k+2} \Rightarrow a_k < a_{k+1} < a_{k+2} < \ldots < a_n$. Mặt khác ta có $a_1 \ge a_2 \ge \ldots \ge a_k$. Như vậy ta suy ra $\max\{a_1, a_2, \ldots, a_n\} = \max\{a_1, a_n\}$.

Từ hai trường hợp trên, ta có điều phải chứng minh.

**Định lý 3.** *Cho $(a_n)_1^{+\infty}$ lồi và bị chặn. Khi đó:*
a) $a_1 \ge a_2$;
b) $(a_n)_1^{+\infty}$ *hội tụ đến một giới hạn hữu hạn $a$.*

*Chứng minh.*
a) Đặt $a_2 - a_1 = t$. Giả sử $t > 0$. Từ giả thiết ta có
$$a_{n+1} - a_n \ge a_n - a_{n-1} \ge a_{n-1} - a_{n-2} \ge \ldots \ge a_2 - a_1 = t,$$
suy ra $a_{n+1} \ge a_n + t \ge a_{n-1} + 2t \ge \ldots \ge a_1 + nt$. Do $t > 0$ nên cho $n \to +\infty$ thì $a_{n+1} \to +\infty$, mâu thuẫn với tính bị chặn của $(a_n)_1^{+\infty}$. Vậy $t \le 0$ hay $a_1 \ge a_2$.

b) Theo trên dễ suy ra $(a_n)_1^{+\infty}$ giảm. Lại vì $(a_n)_1^{+\infty}$ bị chặn nên nó có giới hạn hữu hạn.

## 3. Một số thí dụ minh họa

**Thí dụ 1.** *Cho $(a_i)_0^{+\infty}$ là một dãy số lồi. Chứng minh rằng*
$$\frac{a_1 + a_3 + \ldots + a_{2n-1}}{n} \le \frac{a_0 + a_2 + \ldots + a_{2n}}{n + 1}.$$

*Lời giải.* Ta chứng minh bằng quy nạp. Với $n = 1$, kết luận đúng. Giả sử khẳng định đúng với $n$, ta chứng minh khẳng định cũng đúng với $n + 1$, hay
$$(n + 2)(a_1 + a_3 + \ldots + a_{2n+1}) \le (n + 1)(a_0 + a_2 + \ldots + a_{2n+2}).$$
Do $(n + 1)(a_1 + a_3 + \ldots + a_{2n-1}) \le n(a_0 + a_2 + \ldots + a_{2n})$ nên ta chỉ cần chứng minh
$$a_1 + a_3 + \ldots + a_{2n-1} + (n + 2)a_{2n+1} \le a_0 + a_2 + \ldots + a_{2n} + (n + 1)a_{2n+2}.$$
Điều này đúng vì theo Định lý 1 và định nghĩa ta có
$$\begin{cases} a_1 + a_{2n+1} \le a_0 + a_{2n+2} \\ a_3 + a_{2n+1} \le a_2 + a_{2n+2} \\ \ldots \\ a_{2n-1} + a_{2n+1} \le a_{2n-2} + a_{2n+2} \\ a_{2n+1} + a_{2n+1} \le a_{2n} + a_{2n+2}. \end{cases}$$
Cộng theo vế các bất đẳng thức cùng chiều ta được điều phải chứng minh.

**Thí dụ 2.** *Cho $(a_i)_1^n$ là một dãy lồi, đặt $A_k = \dfrac{1}{k}\displaystyle\sum_{i=1}^k a_i$. Chứng minh rằng $(A_k)_1^n$ cũng là một dãy lồi.*

*Lời giải.* **Cách 1.** Định nghĩa
$$f(k) = k(k + 1)(k - 1)(2A_k - A_{k+1} - A_{k-1}), \qquad k = 2, 3, \ldots, n - 1.$$
Từ giả thiết suy ra
$$\begin{aligned}
f(k) - f(k - 1) &= k(k + 1)(k - 1)(2A_k - A_{k+1} - A_{k-1}) - (k - 1)k(k - 2)(2A_{k-1} - A_k - A_{k-2}) \\
&= 2(k - 1)(k + 1)\sum_{i=1}^k a_i - k(k - 1)\sum_{i=1}^{k+1} a_i - k(k + 1)\sum_{i=1}^{k-1} a_i \\
&\quad - 2k(k - 2)\sum_{i=1}^{k-1} a_i + (k - 1)(k - 2)\sum_{i=1}^k a_i + k(k - 1)\sum_{i=1}^{k-2} a_i \\
&= k(k - 1)(2a_k - a_{k+1} - a_{k-1}) \le 0.
\end{aligned}$$
Tức là $f(k) \le f(k - 1)$, $k = 3, 4, \ldots, n - 1$. Vì vậy $f(k) \le f(k - 1) \le \ldots \le f(2) = 6(2a_2 - a_3 - a_1) \le 0$. Suy ra $2A_k \le A_{k+1} + A_{k-1}$, $k = 2, 3, \ldots, n - 1$ (đpcm).

**Cách 2.** Chứng minh bằng quy nạp $2A_k \le A_{k+1} + A_{k-1}$ với $k = 2, 3, \ldots, n - 1$. Với $k = 2$ thì ta dễ dàng có điều phải chứng minh do dãy $a_n$ lồi. Giả sử khẳng định đúng với $l$, ta có:
$$A_{k-1} + A_{k+1} \ge 2A_k \; \forall k \le l \Leftrightarrow (k^2 - k)a_{k+1} + 2(a_1 + a_2 + \ldots + a_{k-1}) \ge (k^2 + k - 2)a_k \; \forall k \le l.$$
Ta chứng minh $A_l + A_{l+2} \ge 2A_{l+1} \Leftrightarrow (l^2 + l)a_{l+2} + 2(a_1 + a_2 + \ldots + a_l) \ge (l^2 + 3l)a_{l+1}$. Thật vậy, do giả thiết quy nạp:
$$(l^2 - l)a_{l+1} + 2(a_1 + a_2 + \ldots + a_{l-1}) \ge (l^2 + l - 2)a_l$$
$$\Rightarrow (l^2 + l)a_{l+2} + 2(a_1 + a_2 + \ldots + a_{l-1} + a_l) + (l^2 - l)a_{l+1} \ge (l^2 + l)(a_{l+2} + a_l) \ge (2l^2 + 2l)a_{l+1}$$
$$\Rightarrow (l^2 + l)a_{l+2} + 2(a_1 + a_2 + \ldots + a_l) \ge (l^2 + 3l)a_{l+1}.$$
Vậy có điều phải chứng minh.

**Thí dụ 3 (Baltic Way, 2014).** *Cho dãy số $(a_i)_0^n$ ($n \ge 3$) với $a_0 = a_n = 0$ thỏa mãn $a_{i+1} - 2a_i + a_{i-1} = a_i^2$, $i = 1, 2, \ldots, n - 1$. Chứng minh rằng $a_i \le 0$, $i = 1, 2, \ldots, n - 1$.*

*Lời giải.* Giả thiết suy ra dãy đã cho lồi. Áp dụng Định lý 2 ta có ngay $a_i \le 0, \forall i = 0, 1, 2, \ldots, n$.

**Thí dụ 4 (IMO SL, 1988).** *Cho $(a_k)_1^{+\infty}$ là dãy các số thực, lồi và không âm sao cho $\displaystyle\sum_{j=1}^k a_j \le 1, \forall k = 1, 2, \ldots$ Chứng minh rằng*
$$0 \le (a_k - a_{k+1}) < \frac{2}{k^2}, \quad \forall k = 1, 2, \ldots$$

*Lời giải.* Từ giả thiết suy ra dãy $(a_k)_1^{+\infty}$ bị chặn, từ đó áp dụng Định lý 3, ta suy ra $a_k \ge a_{k+1}$ với mọi $k$. Vì vậy $a_k - a_{k+1} \ge 0, \forall k$.

Giả sử tồn tại $k$ sao cho $a_k - a_{k+1} \ge \dfrac{2}{k^2}$. Thế thì $\forall i < k$, ta có
$$a_i = a_{k+1} + \sum_{j=i}^k (a_j - a_{j+1}) \ge \sum_{j=i}^k \frac{2}{k^2} = \frac{2(k + 1 - i)}{k^2}, \qquad i = 1, 2, \ldots, k.$$
Suy ra
$$a_1 + a_2 + \ldots + a_k \ge \frac{2}{k^2} + \frac{4}{k^2} + \ldots + \frac{2k}{k^2} = \frac{k(k + 1)}{k^2} > 1,$$
mâu thuẫn với giả thiết. Vì vậy $a_k - a_{k+1} < \dfrac{2}{k^2}, \forall k$.

**Thí dụ 5 (IMO LL, 1978).** *Tìm một số $c > 0$ sao cho với mọi dãy lõm dương $(a_k)_0^n$ ta đều có*
$$\left(\sum_{k=0}^n a_k\right)^2 \ge c(n - 1)\sum_{k=0}^n a_k^2.$$

*Lời giải.* Bất đẳng thức trong đề bài tương đương với $\displaystyle\sum_{k=0}^n a_k^2 + 2\sum_{0 \le i < j \le n} a_i a_j \ge c(n - 1)\sum_{k=0}^n a_k^2$. Trong $2\displaystyle\sum_{0 \le i < j \le n} a_i a_j$ chứa các số hạng dạng
$$a_i(a_{i-j} + a_{i+j}) \ge \frac{(a_{i-j} + a_{i+j})^2}{2} > \frac{1}{2}a_{i-j}^2 + \frac{1}{2}a_{i+j}^2 \quad \forall i \ge j \ge 1.$$
Với mỗi $i$, ta xét xem có bao nhiêu cặp dạng trên.
- $1 \le i \le \left[\dfrac{n}{2}\right]$. Có các cặp $(a_{i-1}, a_{i+1}), (a_{i-2}, a_{i+2}), \ldots, (a_0, a_{2i})$. Suy ra
  $$a_i^2 + a_i(a_{i-1} + a_{i+1}) + \ldots + a_i(a_0 + a_{2i}) > a_i^2 + \frac{1}{2}(a_{i-1}^2 + a_{i+1}^2 + \ldots + a_0^2 + a_{2i}^2) = \frac{1}{2}a_i^2 + \frac{1}{2}(a_0^2 + a_1^2 + \ldots + a_{2i}^2).$$
- $\left[\dfrac{n}{2}\right] + 1 \le i \le n - 1$. Có các cặp $(a_n, a_{2i-n}), (a_{n-1}, a_{2i-n+1}), \ldots, (a_{i+1}, a_{i-1})$. Suy ra
  $$a_i^2 + a_i(a_{i-1} + a_{i+1}) + \ldots + a_i(a_n + a_{2i-n}) > \frac{1}{2}a_i^2 + \frac{1}{2}(a_{2i-n}^2 + \ldots + a_n^2).$$

Vậy
$$\left(\sum_{k=0}^n a_k\right)^2 \ge \frac{1}{2}\sum_{k=0}^n a_k^2 + \frac{1}{2}\sum_{i=1}^{\left[\frac{n}{2}\right]} (a_0^2 + a_1^2 + \ldots + a_{2i}^2) + \frac{1}{2}\sum_{i=\left[\frac{n}{2}\right]+1}^{n-1} (a_{2i-n}^2 + \ldots + a_n^2).$$
- Nếu $n$ chẵn thì ta có $\text{VP} \ge \dfrac{1}{2}\displaystyle\sum_{k=0}^n a_k^2 + \dfrac{1}{2}\sum_{i=1}^{\frac{n}{2}} (a_0^2 + a_1^2 + \ldots + a_{2i}^2) + \dfrac{1}{2}\sum_{i=\frac{n}{2}+1}^{n-1} (a_{2i-n}^2 + \ldots + a_n^2) > \dfrac{1}{2}\sum_{k=0}^n a_k^2 + \dfrac{1}{2} \cdot \dfrac{n}{2}\sum_{k=0}^n a_k^2 = \dfrac{n + 2}{4}\sum_{k=0}^n a_k^2$.
- Nếu $n$ lẻ thì ta có $\text{VP} \ge \dfrac{1}{2}\displaystyle\sum_{k=0}^n a_k^2 + \dfrac{1}{2}\sum_{i=1}^{\frac{n-1}{2}} (a_0^2 + a_1^2 + \ldots + a_{2i}^2) + \dfrac{1}{2}\sum_{i=\frac{n+1}{2}}^{n-1} (a_{2i-n}^2 + \ldots + a_n^2) > \dfrac{1}{2}\sum_{k=0}^n a_k^2 + \dfrac{1}{2} \cdot \dfrac{n - 1}{2}\sum_{k=0}^n a_k^2 = \dfrac{n + 1}{4}\sum_{k=0}^n a_k^2$.

Do đó, ta có thể chọn $c = \dfrac{1}{4}$.

**Thí dụ 6 (China MO, 2009).** *Với mỗi số tự nhiên $n$ cho trước, $n \ge 3$, xét dãy số lồi $(a_k)_1^n$ thỏa mãn $\displaystyle\sum_{i=1}^n a_i = 0$. Tìm biểu thức $f(n)$ bé nhất sao cho với mọi $k \in \{1, 2, \ldots, n\}$ ta có*
$$|a_k| \le f(n)\max\{|a_1|, |a_n|\}.$$

*Lời giải.* Trước hết, định nghĩa dãy $(a_k)_1^n$ như sau: $a_1 = 1$, $a_2 = -\dfrac{n + 1}{n - 1}$ và
$$a_k = -\frac{n + 1}{n - 1} + \frac{2n(k - 2)}{(n - 1)(n - 2)}, \qquad k = 3, 4, \ldots, n.$$
Ta có $a_1 + a_2 + \ldots + a_n = 0$ và $2a_k \le a_{k-1} + a_{k+1}$ với $k = 2, 3, \ldots, n - 1$. Trong trường hợp này, dễ kiểm tra rằng $f(n) \ge \dfrac{n + 1}{n - 1}$.

Tiếp theo, giả sử $(a_k)_1^n$ là dãy thỏa mãn bài toán. Ta sẽ chứng minh bất đẳng thức sau thỏa mãn:
$$|a_k| \le \frac{n + 1}{n - 1}\max\{|a_1|, |a_n|\}, \qquad \forall k \in \{1, 2, \ldots, n\}.$$
Do $(a_k)_1^n$ lồi nên $a_n - a_{n-1} \ge a_{n-1} - a_{n-2} \ge \ldots \ge a_2 - a_1$. Do đó
$$\begin{aligned}
(k - 1)(a_n - a_1) &= (k - 1)\big[(a_n - a_{n-1}) + (a_{n-1} - a_{n-2}) + \ldots + (a_2 - a_1)\big] \\
&\ge (n - 1)\big[(a_k - a_{k-1}) + (a_{k-1} - a_{k-2}) + \ldots + (a_2 - a_1)\big] = (n - 1)(a_k - a_1).
\end{aligned}$$
Suy ra
$$a_k \le \frac{k - 1}{n - 1}(a_n - a_1) + a_1 = \frac{1}{n - 1}\big[(k - 1)a_n + (n - k)a_1\big]. \tag{1}$$
Tương tự, với $k$ cố định, $k \notin \{1, n\}$ và với $j \in \{1, 2, \ldots, k\}$, ta có $a_j \le \dfrac{1}{k - 1}\big[(j - 1)a_k + (k - j)a_1\big]$. Vì vậy, với $j \in \{k, k + 1, \ldots, n\}$ ta cũng có $a_j \le \dfrac{1}{n - k}\big[(j - k)a_n + (n - j)a_k\big]$. Hệ quả, ta có
$$\sum_{j=1}^k a_j \le \frac{1}{k - 1}\sum_{j=1}^k \big[(j - 1)a_k + (k - j)a_1\big] = \frac{k}{2}(a_1 + a_k),$$
$$\sum_{j=k}^n a_j \le \frac{1}{n - k}\sum_{j=k}^n \big[(j - k)a_n + (n - j)a_k\big] = \frac{n + 1 - k}{2}(a_k + a_n).$$
Lấy tổng của hai bất đẳng thức trên, ta được
$$a_k = \sum_{j=1}^k a_j + \sum_{j=k}^n a_j \le \frac{k}{2}(a_1 + a_k) + \frac{n + 1 - k}{2}(a_k + a_n) = \frac{k}{2}a_1 + \frac{n + 1}{2}a_k + \frac{n + 1 - k}{2}a_n.$$
Vì vậy, ta có
$$a_k \ge -\frac{1}{n - 1}\big[ka_1 + (n + 1 - k)a_n\big]. \tag{2}$$
Từ (1) và (2), với $k = 2, 3, \ldots, n - 1$, ta được
$$|a_k| \le \max\left\{\frac{1}{n - 1}\big|(k - 1)a_n + (n - k)a_1\big|, \; \frac{1}{n - 1}\big|ka_1 + (n + 1 - k)a_n\big|\right\} \le \frac{n + 1}{n - 1}\max\{|a_1|, |a_n|\}.$$
Tóm lại: $f(n)$ bé nhất bằng $\dfrac{n + 1}{n - 1}$.

**Thí dụ 7 (USA MO, 1993).** *Cho $a_0, a_1, a_2, \ldots$ là dãy lõm lôgarit. Chứng minh rằng*
$$\frac{a_0 + a_1 + \ldots + a_n}{n + 1} \cdot \frac{a_1 + a_2 + \ldots + a_{n-1}}{n - 1} \ge \frac{a_0 + a_1 + \ldots + a_{n-1}}{n} \cdot \frac{a_1 + a_2 + \ldots + a_n}{n}, \qquad \forall n > 1.$$

*Lời giải.* **Bổ đề 1.** $\dfrac{a_k^{k+1}}{a_{k+1}^k} \ge a_0, \forall k \in \mathbb{N}$.

*Chứng minh.* Ta chứng minh bổ đề này bằng quy nạp. Với $k = 1$ thì hiển nhiên đúng $a_1^2 \ge a_0 a_2$. Giả sử bất đẳng thức đúng với $k = j$, ta chứng minh bất đẳng thức cũng đúng với $k = j + 1$. Thật vậy:
$$\frac{a_j^{j+1}}{a_{j+1}^j} \ge a_0 \Rightarrow a_{j+1}^{j+2} \ge \frac{a_{j+1}^{2(j+1)}}{a_j^{j+1}} a_0 \ge \frac{(a_j a_{j+2})^{j+1}}{a_j^{j+1}} a_0 = a_{j+2}^{j+1} a_0 \Rightarrow \frac{a_{j+1}^{j+2}}{a_{j+2}^{j+1}} \ge a_0.$$

**Bổ đề 2.** $a_1 a_2 a_3 \ldots a_{n-1} \ge (a_0 a_n)^{\frac{n-1}{2}}, \forall n \ge 2$.

*Chứng minh.* Ta chứng minh bổ đề này bằng quy nạp. Với $n = 2$ thì $a_1^2 \ge a_0 a_2 \Rightarrow a_1 \ge (a_0 a_2)^{\frac{1}{2}}$. Giả sử khẳng định đúng với $n = m$. Ta chứng minh khẳng định đúng với $n = m + 1$. Thật vậy:
$$a_1 a_2 a_3 \ldots a_{m-1} \ge (a_0 a_m)^{\frac{m-1}{2}} \Rightarrow a_1 a_2 a_3 \ldots a_{m-1} a_m \ge a_0^{\frac{m-1}{2}} a_m^{\frac{m+1}{2}}. \tag{1}$$
Theo Bổ đề 1 ta có
$$\frac{a_m^{m+1}}{a_{m+1}^m} \ge a_0 \Rightarrow \frac{a_m^{\frac{m+1}{2}}}{a_{m+1}^{\frac{m}{2}}} \ge a_0^{\frac{1}{2}} \Rightarrow 1 \ge \frac{a_0^{\frac{1}{2}} a_{m+1}^{\frac{m}{2}}}{a_m^{\frac{m+1}{2}}}. \tag{2}$$
Nhân vế theo vế của (1) và (2), ta được
$$a_1 a_2 a_3 \ldots a_m \ge a_0^{\frac{m}{2}} a_{m+1}^{\frac{m}{2}} = (a_0 a_{m+1})^{\frac{(m+1)-1}{2}}.$$

*Quay trở lại bài toán.* Ta viết kết quả Bổ đề 2 như sau $(a_1 a_2 a_3 \ldots a_{n-1})^{\frac{2}{n-1}} \ge a_0 a_n$
$$\Leftrightarrow (a_1 a_2 a_3 \ldots a_{n-1})^{\frac{2n}{n^2 - 1}} \ge (a_0 a_n)^{\frac{n}{n+1}} \Leftrightarrow (a_0 a_n)^{\frac{1}{n+1}} (a_1 a_2 \ldots a_{n-1})^{\frac{2n}{n^2 - 1}} \ge a_0 a_n$$
$$\Leftrightarrow \sqrt[n^2 - 1]{a_0^{n-1} a_1^{2n} a_2^{2n} a_3^{2n} \ldots a_{n-1}^{2n} a_n^{n-1}} \ge a_0 a_n.$$
Theo bất đẳng thức Cauchy, suy ra
$$\frac{a_0 + a_1 + \ldots + a_n}{n + 1} \cdot \frac{a_1 + a_2 + \ldots + a_{n-1}}{n - 1} \ge a_0 a_n$$
$$\Leftrightarrow \frac{(a_0 + a_1 + \ldots + a_{n-1})(a_1 + a_2 + \ldots + a_{n-1})}{n^2(n^2 - 1)} \ge \frac{a_0 a_n}{n^2} - \frac{a_n(a_1 + \ldots + a_{n-1})}{n^2(n^2 - 1)}$$
$$\Leftrightarrow \frac{(a_0 + a_1 + \ldots + a_{n-1})(a_1 + a_2 + \ldots + a_{n-1})}{n^2(n^2 - 1)} \ge \frac{a_0 a_n}{n^2} + \frac{a_n(a_1 + \ldots + a_{n-1})}{n^2} - \frac{a_n(a_1 + a_2 + \ldots + a_{n-1})}{n^2 - 1}$$
$$\Leftrightarrow \frac{(a_0 + a_1 + \ldots + a_{n-1})(a_1 + a_2 + \ldots + a_{n-1})}{n^2 - 1} + \frac{a_n(a_1 + \ldots + a_{n-1})}{n^2 - 1} \ge \frac{(a_0 + \ldots + a_{n-1})(a_1 + \ldots + a_{n-1})}{n^2} + \frac{a_n(a_0 + \ldots + a_{n-1})}{n^2}$$
$$\Leftrightarrow \frac{a_0 + a_1 + \ldots + a_n}{n + 1} \cdot \frac{a_1 + a_2 + \ldots + a_{n-1}}{n - 1} \ge \frac{a_0 + \ldots + a_{n-1}}{n} \cdot \frac{a_1 + \ldots + a_n}{n}.$$

Trên đây là một số thí dụ cơ bản về dãy số lồi. Để hiểu thêm về vấn đề này xin mời bạn đọc luyện tập qua một số bài tập sau.

## 4. Bài tập vận dụng

**1 (IMO SL, 1975).** Cho $(a_n)_1^{+\infty}$ là dãy số lồi và $0 \le a_n \le 1$. Chứng minh rằng
$$0 \le (n + 1)(a_n - a_{n+1}) \le 2, \qquad n = 1, 2, 3, \ldots$$

**2 (IMO LL, 1978).** Giả sử $(b_n)_0^{+\infty}$ là một dãy các số dương sao cho $(\alpha^n b_n)_0^{+\infty}$ lồi với mọi $\alpha > 0$. Chứng minh rằng dãy $(\log b_n)_0^{+\infty}$ là lồi.

**3 (IMO LL, 1978).** Chứng minh rằng $c = \dfrac{3}{4}$ là hằng số tốt nhất thỏa mãn
$$\left(\sum_{n=0}^N a_n\right)^2 \ge c(N - 1)\sum_{n=0}^N a_n^2$$
với mọi dãy dương lõm $(a_n)_0^N$.

**4 (IMO SL, 1976).** Cho $a_0, a_1, \ldots, a_n, a_{n+1}$ là dãy các số thực thỏa mãn điều kiện $a_0 = a_{n+1} = 0$ và $|a_{k-1} - 2a_k + a_{k+1}| \le 1$, $k = 1, 2, \ldots, n$. Chứng minh rằng $|a_k| \le \dfrac{k(n + 1 - k)}{2}, \forall k = 0, 1, \ldots, n + 1$.

**5 (Baltic Way, 1994).** Cho $a_1, a_2, \ldots, a_9$ là các số thực không âm thỏa mãn $a_1 = a_9 = 0$ và ít nhất một trong các số này khác $0$. Chứng minh rằng có chỉ số $i$, $2 \le i \le 8$ sao cho $a_{i-1} + a_{i+1} < 2a_i$. Phát biểu còn đúng không khi thay số $2$ trong bất đẳng thức bởi $1$ hoặc $9$?

**6 (China TST, 2008).** Tìm hằng số $M$ lớn nhất sao cho với số nguyên $n \ge 3$, tồn tại hai dãy các số thực dương $a_1, a_2, \ldots, a_n$ và $b_1, b_2, \ldots, b_n$ thỏa mãn đồng thời:
a) $\displaystyle\sum_{k=1}^n b_k = 1$; $2b_k \ge b_{k-1} + b_{k+1}$, $k = 2, 3, \ldots, n - 1$;
b) $a_k^2 \le 1 + \displaystyle\sum_{i=1}^k a_i b_i$, $k = 1, 2, \ldots, n$; $a_n = M$.

**7 (China TST, 2009).** Cho số nguyên $n \ge 2$. Tìm hằng số $\lambda(n)$ lớn nhất có tính chất sau: nếu dãy các số thực lõm $a_0, a_1, \ldots, a_n$ thỏa mãn $0 = a_0 \le a_1 \le a_2 \le \ldots \le a_n$ thì
$$\left(\sum_{i=1}^n i a_i\right)^2 \ge \lambda(n)\sum_{i=1}^n a_i^2.$$
