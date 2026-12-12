---
layout: thtt_article
title: "Làm mạnh thêm bổ đề Bertrand"
slug: "09-lam-manh-them-bo-de-bertrand"
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 522
month: 12
year: 2020
magazine_pages: "37–42"
pages: "37–42"
lang: vi
permalink: /thtt/522/09-lam-manh-them-bo-de-bertrand/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/sec-bcb.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

Năm 1845 Jean Bertrand phát biểu Định đề nổi tiếng sau *"Nếu $n$ là số tự nhiên $> 3$ thì giữa $n$ và $2n - 2$ có chứa ít nhất là một số nguyên tố"* và được P. L. Chebyshev chứng minh năm 1850 bằng phương pháp giải tích. Năm 1932 P. Erdős đã đưa ra chứng minh sơ cấp đầu tiên cho Bổ đề Bertrand (Báo TH&TT số 432 tháng 6/2013 đã giới thiệu chứng minh này). Nội dung bài báo này giới thiệu một cải tiến mới chứng minh của P. Erdős bởi W. Sierpiński để nhận được kết quả mạnh hơn và nhiều kết quả thú vị suy ra từ nó. Một chứng minh khá phức tạp, nhưng hoàn toàn sơ cấp.

Nếu cho trước số thực $x$ thì dấu $[x]$ là ký hiệu số nguyên lớn nhất $\le x$. Từ định nghĩa ta suy ra rằng đối với mỗi số thực $x$ ta có $x - 1 < [x] \le x$. Đẳng thức $[x] = x$ có khi và chỉ khi $x$ là số nguyên. Nếu $k$ là số nguyên thì với mọi số thực $x$ ta có $[x + k] = [x] + k$. Rõ ràng với mọi số thực $x$ và $y$ ta có $[x] + [y] \le [x + y]$.

**Định lý 1.** *Nếu $n$ là số tự nhiên thì trong phân tích số $n!$ thành các thừa số nguyên tố thì số nguyên tố $p$ có số mũ $\alpha$, trong đó*
$$\alpha = \left[\frac{n}{p}\right] + \left[\frac{n}{p^2}\right] + \left[\frac{n}{p^3}\right] + \dots \quad (1).$$

*Chứng minh.* Giả sử $n$ và $k$ là các số tự nhiên cho trước, còn $p$ là số nguyên tố $\le n$. Nếu một số trong dãy số $1, 2, \dots, n$ chia hết cho $p^k$ thì nó cần phải có dạng $lp^k$, trong đó $l$ là số tự nhiên thỏa mãn điều kiện $lp^k \le n$ tức là $l \le \dfrac{n}{p^k}$. Số các số $l$ bằng $\left[\dfrac{n}{p^k}\right]$. Mặt khác rõ ràng là số mũ $\alpha$ của số $p$ nằm trong phân tích số $n!$ thành các thừa số nguyên tố sẽ là tổng các số mà số ấy bằng số phần tử của dãy $1, 2, \dots, n$ chia hết cho $p$, số phần tử chia hết cho $p^2$, số phần tử chia hết cho $p^3$, ... Từ đó ta nhận được công thức (1).

**Bổ đề 1.** *Đối với các số tự nhiên $n > 1$ ta có:*
$$\binom{2n}{n} > \frac{4^n}{2\sqrt{n}}. \quad (2)$$

*Chứng minh.* BĐT (2) luôn có với $n = 2$, bởi vì $\binom{4}{2} = 6 > \dfrac{4^2}{2\sqrt{2}}$. Giả thiết rằng BĐT (2) là đúng với số tự nhiên $n$. Khi đó ta có:
$$\binom{2n + 2}{n + 1} = \frac{2(2n + 1)}{n + 1}\binom{2n}{n} > \frac{2(2n + 1)4^n}{(n + 1)2\sqrt{n}} = \frac{2(2n + 1)4^n}{\sqrt{4n(n + 1)}\sqrt{n + 1}} > \frac{4^{n+1}}{2\sqrt{n + 1}},$$
do $(2n + 1)^2 > 4n(n + 1)$ suy ra $2n + 1 > \sqrt{4n(n + 1)}$. Vì vậy ta đã chứng minh được BĐT (2) đúng với các số tự nhiên $n > 1$ bằng quy nạp toán học.

**Bổ đề 2.** *Tích $P_n$ tất cả các số nguyên tố $\le n$ (ở đây $n$ là một số tự nhiên lớn hơn 1) nhỏ hơn $4^n$.*

*Chứng minh.* Rõ ràng bổ đề đúng với $n = 2$. Giả sử $n$ là số tự nhiên $> 2$. Giả sử bổ đề là đúng với các số tự nhiên $< n$. Nếu $n$ là một số chẵn thì $P_n = P_{n-1}$ có nghĩa là bổ đề cũng đúng với số $n$. Nếu $n = 2k + 1$, trong đó $k$ là số tự nhiên khác $0$ thì mỗi số nguyên tố $p$ sao cho $k + 2 \le p \le 2k + 1$ sẽ là ước số của số:
$$\binom{2k + 1}{k} = \frac{(2k + 1)\cdot 2k \cdot (2k - 1)\cdots (k + 2)}{1 \cdot 2 \cdots k}. \quad (3)$$
Bởi vì: $(1 + 1)^{2k+1} > \binom{2k + 1}{k} + \binom{2k + 1}{k + 1} = 2\binom{2k + 1}{k}$, nên ta có $\binom{2k + 1}{k} < 4^k$. Tích tất cả các số nguyên tố (khác nhau) sao cho $k + 2 \le p \le 2k + 1$ là ước số của số (3). Do đó nó phải nhỏ hơn $4^k$. Theo giả thiết bổ đề là đúng đối với các số tự nhiên nhỏ hơn $n$ nên tích các số nguyên tố $\le k + 1$ sẽ phải nhỏ hơn $4^{k+1}$. Cho nên
$$P_n = P_{2k+1} < 4^k \cdot 4^{k+1} = 4^{2k+1} = 4^n,$$
từ đó $P_n < 4^n$. Vì vậy theo quy nạp toán học thì bổ đề là đúng với mọi số tự nhiên $n$.

**Bổ đề 3.** *Nếu $p$ là ước số nguyên tố của số $\binom{2n}{n}$, ngoài ra $p \ge \sqrt{2n}$ thì $p$ nằm trong phân tích của số $\binom{2n}{n}$ thành các thừa số nguyên tố sẽ có số mũ không lớn hơn 1.*

*Chứng minh.* Theo định lý 1 số mũ của số nguyên tố $p$ nằm trong phân tích của số $(2n)!$ thành các thừa số nguyên tố là $\left[\dfrac{2n}{p}\right] + \left[\dfrac{2n}{p^2}\right] + \left[\dfrac{2n}{p^3}\right] + \dots$, còn số mũ của $p$ nằm trong phân tích của số $n!$ thành các thừa số nguyên tố là $\left[\dfrac{n}{p}\right] + \left[\dfrac{n}{p^2}\right] + \left[\dfrac{n}{p^3}\right] + \dots$. Bởi vì $\binom{2n}{n} = \dfrac{(2n)!}{(n!)^2}$ nên số mũ của số nguyên tố $p$ nằm trong phân tích của số $\binom{2n}{n}$ thành các thừa số nguyên tố sẽ là
$$\alpha = \sum_{k=1}^{\infty} \left[\frac{2n}{p^k}\right] - 2\sum_{k=1}^{\infty} \left[\frac{n}{p^k}\right] = \sum_{k=1}^{\infty} \left(\left[\frac{2n}{p^k}\right] - 2\left[\frac{n}{p^k}\right]\right).$$
Nếu $p \ge \sqrt{2n}$ thì $p = \sqrt{2n}$ chỉ trong trường hợp $n = 2$. Cho nên đối với $n \ne 2$ ta có $p > \sqrt{2n}$, từ đó $\alpha = \left[\dfrac{2n}{p}\right] - 2\left[\dfrac{n}{p}\right] < 2$ do vậy $\alpha < 2$. Vì $\alpha$ là số nguyên nên $\alpha \le 1$. Vậy bổ đề được chứng minh đối với các số tự nhiên $n \ne 2$, còn đối với $n = 2$ bổ đề vẫn đúng do $\binom{4}{2} = 2 \cdot 3$.

**Bổ đề 4.** *Mỗi ước số của số $\binom{2n}{n}$ có dạng $p^r$, trong đó $p$ là số nguyên tố còn $r$ là số tự nhiên không vượt quá $2n$, ta có: $\binom{2n}{n} \le (2n)^{\pi(2n)}$, trong đó $\pi(x)$ là ký hiệu số tất cả các số nguyên tố $\le x$.*

*Chứng minh.* Nếu $p^r \mid \binom{2n}{n}$ thì số nguyên tố $p$ nằm trong phân tích của số $\binom{2n}{n}$ thành các thừa số nguyên tố sẽ có số mũ là
$$\alpha = \sum_{k=1}^{\infty} \left(\left[\frac{2n}{p^k}\right] - 2\left[\frac{n}{p^k}\right]\right) \ge r.$$
Nếu $p^r > 2n$ thì với $k \ge r$ ta sẽ có $\left[\dfrac{2n}{p^k}\right] - 2\left[\dfrac{n}{p^k}\right] = 0$, do đó $\alpha = \sum_{k=1}^{r-1} \left(\left[\dfrac{2n}{p^k}\right] - 2\left[\dfrac{n}{p^k}\right]\right)$. Nhưng do đối với các số thực $x$ ta luôn có bất đẳng thức $[2x] - 2[x] \le 1$, nên từ đó ta suy ra $\alpha \le r - 1$, trái với $\alpha \ge r$. Vì vậy $p^r \le 2n$. Để chứng minh phần thứ hai của bổ đề ta có nhận xét rằng trong phân tích số $\binom{2n}{n}$ thành các thừa số nguyên tố chỉ gồm có các số nguyên tố $\le 2n$. Từ đó $\binom{2n}{n} \le (2n)^{\pi(2n)}$. Bổ đề được chứng minh xong.

**Bổ đề 5.** *Nếu $n$ là số tự nhiên $> 2$ thì không có một số nguyên tố nào thỏa mãn điều kiện $\dfrac{2}{3}n < p \le n$ lại có thể là ước số của số $\binom{2n}{n}$.*

*Chứng minh.* Nếu $\dfrac{2}{3}n < p \le n$ thì $\dfrac{2n}{p} < 3; \ \dfrac{n}{p} \ge 1$. Do đó: $\left[\dfrac{2n}{p}\right] \le 2, \ \left[\dfrac{n}{p}\right] \ge 1 \Rightarrow \left[\dfrac{2n}{p}\right] - 2\left[\dfrac{n}{p}\right] = 0$ (điều đó được suy ra từ $\left[\dfrac{2n}{p}\right] - 2\left[\dfrac{n}{p}\right] \le 2 - 2\cdot 1 = 0$ nghĩa là $\left[\dfrac{2n}{p}\right] - 2\left[\dfrac{n}{p}\right] \le 0$; mặt khác đối với mỗi số thực $x$ ta luôn có $[2x] - 2[x] \ge 0$). Đối với $k \ge 2$ ta luôn có $p^k > \dfrac{4}{9}n^2$, do đó $\dfrac{2n}{p^k} < \dfrac{9}{2n} < 1$ đối với $n > 4$. Cho nên $\left[\dfrac{2n}{p^k}\right] - 2\left[\dfrac{n}{p^k}\right] = 0$ đối với $k \ge 2$ và $n > 4$. Do đó với $n > 4$ số $p$ nằm trong phân tích số $\binom{2n}{n}$ thành các thừa số nguyên tố phải có số mũ bằng $0$, tức là số $\binom{2n}{n}$ không chia hết cho $p$. Vì vậy đối với $n > 4$ bổ đề là đúng. Đối với các trường hợp $n = 3$ và $n = 4$ ta kiểm tra để xác nhận bổ đề cũng đúng. Trong cả hai trường hợp số nguyên tố $p$ thỏa mãn điều kiện $\dfrac{2}{3}n < p \le n$ cần phải bằng $3$. Số $3$ cũng không phải là ước số của số $\binom{6}{3} = 20$ và cũng không phải là ước số của số $\binom{8}{4} = 70$. Bổ đề đã được chứng minh.

**Bổ đề 6.** *Số nguyên tố $p$ thỏa mãn điều kiện $n < p < 2n$ nằm trong phân tích số $\binom{2n}{n}$ thành các thừa số nguyên tố có số mũ bằng $1$.*

*Chứng minh.* Đối với $n < p < 2n$ ta có $1 < \dfrac{2n}{p} < 2, \ \dfrac{n}{p} < 1$. Cho nên $\left[\dfrac{2n}{p}\right] = 1, \ \left[\dfrac{n}{p}\right] = 0$. Đối với $k \ge 2$ ta có $\dfrac{2n}{p^k} \le \dfrac{2n}{p^2} < \dfrac{2}{n}$. Do đó đối với $n > 1$ thì $\dfrac{2n}{p^k} < 1$ nghĩa là $\left[\dfrac{2n}{p^k}\right] = 0$, do vậy ta cũng có $\left[\dfrac{n}{p^k}\right] = 0$. Vì vậy số mũ $\alpha$ của số $p$ nằm trong phân tích số $\binom{2n}{n}$ thành các thừa số nguyên tố phải bằng $1$. Trường hợp $n = 1$ ta không cần phải xét, do không có số nguyên tố $p$ thỏa mãn điều kiện $n < p < 2n$. Bổ đề được chứng minh.

**Bổ đề 7.** *Đối với các số tự nhiên $n \ge 14$ ta luôn có bất đẳng thức $\pi(n) \le \dfrac{1}{2}n - 1$.*

*Chứng minh.* Dễ tính được $\pi(14) = 6 = \dfrac{14}{2} - 1$. Do đó bổ đề là đúng đối với $n = 14$. Giả sử $n$ là số tự nhiên $\ge 15$. Trong dãy số $1, 2, \dots, n$ các số chẵn $4, 6, 8, \dots, 2\left[\dfrac{n}{2}\right]$ là các hợp số. Số lượng của chúng là $\left[\dfrac{n}{2}\right] - 1$. Ngoài ra trong dãy số $1, 2, \dots, n$ với $n \ge 15$ có các số $1, 9, 15$ nằm trong cũng không phải là các số nguyên tố, cho nên
$$\pi(n) \le n - \left(\left[\frac{n}{2}\right] - 1 + 3\right) = n - \left[\frac{n}{2}\right] - 2 < \frac{n}{2} - 1$$
(bởi vì $\left[\dfrac{n}{2}\right] > \dfrac{n}{2} - 1$). Vì vậy $\pi(n) \le \dfrac{1}{2}n - 1$ đối với $n \ge 15$ và bổ đề được chứng minh.

**Bổ đề 8.** *Giả sử $R_n$ là ký hiệu tích tất cả các số nguyên tố $p$ sao cho $n < p \le 2n$ và giả sử $R_n = 1$ trong trường hợp khi không có số nguyên tố nào như vậy cả. Khi đó*
$$R_n > \frac{4^{\frac{n}{3}}}{2\sqrt{n}\,(2n)^{\sqrt{\frac{n}{2}}}} \quad (4)$$
*đối với tất cả các số tự nhiên $n \ge 98$.*

*Chứng minh.* Từ định nghĩa của $R_n$ ta suy ra rằng $R_n \mid \binom{2n}{n}$. Do đó $\binom{2n}{n} = Q_n \cdot R_n$, trong đó $Q_n$ là số tự nhiên. Từ đó do bổ đề 6 ta kết luận rằng không có một số nguyên tố $p$ nào, thỏa mãn điều kiện $n < p \le 2n$, là có mặt trong phân tích số $Q_n$ thành các thừa số nguyên tố cả. Vì vậy số nguyên tố $p$ nằm trong phân tích đó cần phải $\le n$. Nhưng khi đó theo bổ đề 5 thì chúng cần phải $\le \dfrac{2}{3}n$. Như vậy tích của tất cả các số nguyên tố khác nhau sao cho $p \mid Q_n$ sẽ không vượt quá tích tất cả các số nguyên tố $\le \dfrac{2}{3}n$ và do đó theo bổ đề 2 sẽ $< 4^{\left[\frac{2n}{3}\right]} \le 4^{\frac{2n}{3}}$. Từ bổ đề 3 và quan hệ $Q_n \mid \binom{2n}{n}$ ta kết luận rằng số mũ của số nguyên tố $p$ nằm trong phân tích số $Q_n$ thành các thừa số nguyên tố sẽ $> 1$ chỉ trong trường hợp khi $p < \sqrt{2n}$. Số các số nguyên tố như vậy theo bổ đề 7 (được khi ta thay $n$ trong đó bằng $[\sqrt{2n}]$, và bởi vì ta thấy rằng từ điều kiện $n \ge 98$ ta có $\sqrt{2n} \ge 14$, từ đó $[\sqrt{2n}] \ge 14$) phải nhỏ hơn $\dfrac{\sqrt{2n}}{2}$.

Theo bổ đề 4 tích lũy thừa của các số nguyên tố nằm trong phân tích số $\binom{2n}{n}$ thành các thừa số nguyên tố, do đó tích lũy thừa của các số nguyên tố nằm trong phân tích số $Q_n$ thành các thừa số nguyên tố sẽ phải bé hơn $(2n)^{\frac{\sqrt{2n}}{2}}$. Từ đó suy ra $Q_n < 4^{\frac{2n}{3}} \cdot (2n)^{\frac{\sqrt{2n}}{2}}$. Nhưng do $\binom{2n}{n} = Q_n \cdot R_n$ và theo bổ đề 1, $Q_n \cdot R_n > \dfrac{4^n}{2\sqrt{n}}$ thì ta dễ dàng nhận được công thức (4). Bổ đề được chứng minh.

**Bổ đề 9.** *Đối với mọi số tự nhiên $k \ge 8$ ta có $2^k > 18(k + 1)$.*

*Chứng minh.* Ta có $2^8 = 256 > 18 \cdot 9$. Nếu $2^k > 18(k + 1)$ thì $2^{k+1} = 2^k + 2^k > 18k + 18 + 18k + 18 > 18k + 36 = 18(k + 2)$. Vì vậy ta nhận được chứng minh bổ đề theo phương pháp quy nạp.

**Bổ đề 10.** *Đối với số thực $x \ge 8$ ta có $2^x > 18x$.*

*Chứng minh.* Đối với số thực $x \ge 8$ ta có $[x] \ge 8$. Do đó theo bổ đề 9 có $2^x > 2^{[x]} > 18([x] + 1) > 18x$ từ đó $2^x > 18x$.

**Bổ đề 11.** *Đối với số tự nhiên $k \ge 6$ ta có $2^k > 6(k + 1)$.*

*Chứng minh.* Do bổ đề 9 nên ta chỉ cần chứng minh bổ đề 11 đối với $k = 6$ và $k = 7$ là đủ. Nhưng $2^6 = 64 > 6 \cdot 7$ và $2^7 = 128 > 6 \cdot 8$.

**Bổ đề 12.** *Đối với số thực $x \ge 6$ ta có $2^x > 6x$.*

*Chứng minh.* Chứng minh tương tự như với Bổ đề 10.

**Bổ đề 13.** *Đối với số tự nhiên $n \ge 648$ thì $R_n > 2n$.*

*Chứng minh.* Do bổ đề 8 ta chỉ cần chứng minh rằng nếu $n \ge 648$ thì $4^{\frac{n}{3}} > 4n\sqrt{n}\,(2n)^{\sqrt{n/2}}$ là đủ. Ta nhận xét rằng nếu $n \ge 648$ thì $\dfrac{\sqrt{2n}}{6} \ge 6$ và theo bổ đề 12 ta có BĐT $2^{\frac{\sqrt{2n}}{6}} > \sqrt{2n}$. Từ đó bằng cách nâng cả 2 vế BĐT này lên lũy thừa mũ $\sqrt{2n}$ ta nhận được $2^{\frac{n}{3}} > (2n)^{\sqrt{n/2}}$. Nhưng do $n \ge 648$ tức là $\dfrac{2n}{9} > 8$ nên theo bổ đề 10 ta có $2^{\frac{2n}{9}} > 18 \cdot \dfrac{2n}{9} = 4n$ nên $2^{\frac{n}{3}} > 4n\sqrt{4n} > 4n\sqrt{n}$. Vì vậy, với $n \ge 648$ ta có $2^{\frac{n}{3}} > (2n)^{\sqrt{n/2}}$ và $2^{\frac{n}{3}} > 4n\sqrt{n}$ từ đó $4^{\frac{n}{3}} > 4n\sqrt{n}\,(2n)^{\sqrt{n/2}}$. Bổ đề được chứng minh.

**Bổ đề 14.** *Nếu $n \ge 648$ thì giữa $n$ và $2n$ có chứa ít nhất hai số nguyên tố khác nhau.*

*Chứng minh.* Theo định nghĩa số $R_n$ ta suy ra rằng nếu giữa $n$ và $2n$ có chứa nhiều nhất một số nguyên tố thì ta có $R_n \le 2n$ mà điều này đối với $n \ge 648$ là không thể có bởi vì nó sẽ mâu thuẫn với bổ đề 13. Bổ đề được chứng minh.

**Định lý 2.** *Nếu $n$ là số tự nhiên lớn hơn 5 thì giữa $n$ và $2n$ có chứa ít nhất hai số nguyên tố khác nhau.*

*Chứng minh.* Đối với $n = 6$ định lý hiển nhiên là đúng bởi giữa $6$ và $12$ có hai số nguyên tố là $7$ và $11$. Vì vậy theo bổ đề 14 thì ta chỉ cần chứng minh định lý là đúng đối với các số tự nhiên $n$ sao cho $7 \le n < 648$ là đủ. Để chứng tỏ điều đó ta không nhất thiết phải kiểm tra trực tiếp định lý đối với từng số tự nhiên $7, 8, \dots, a = 647$. Chỉ cần thiết lập dãy tăng các số nguyên tố $q_0, q_1, \dots, q_m$ sao cho $q_0 = 7$, $q_k < 2q_{k-2}$ đối với $k = 2, 3, \dots, m$ và $q_{m-1} > a$ là đủ. Thật vậy, giả sử $n$ là ký hiệu một số tự nhiên nào đó sao cho $7 \le n \le a$. Số hạng đầu tiên của dãy $q_0, q_1, \dots, q_m$ không vượt quá $n$, số hạng cuối cùng $> a \ge n$ do đó $> n$. Vì vậy tồn tại chỉ số lớn nhất $k$, nhỏ hơn $m - 1$, sao cho $q_k \le n$. Vậy ta có $k + 2 \le m$, $n < q_{k+1}$. Do có quan hệ $q_{k+2} < 2q_k \le 2n$ đã xác lập rằng giữa $n$ và $2n$ có chứa ít nhất 2 số nguyên tố: $q_{k+1}$ và $q_{k+2}$.

Với sự giúp đỡ của bảng các số nguyên tố ta dễ dàng kiểm tra được rằng dãy số ở trên là dãy số:
$$7, \ 11, \ 13, \ 19, \ 23, \ 37, \ 43, \ 73, \ 83, \ 139, \ 163, \ 277, \ 317, \ 547, \ 631, \ 653, \ 1259.$$

Ta thấy rằng từ chứng minh định lý 2 ta trực tiếp suy ra:

**Định lý 3 (Chebyshev).** *Nếu $n$ là số tự nhiên $> 3$ thì giữa $n$ và $2n - 2$ có chứa ít nhất là một số nguyên tố.*

*Chứng minh.* Đối với $n = 4$ và $n = 5$ định lý là đúng, bởi vì giữa $4$ và $6$ có chứa số nguyên tố $5$, giữa $5$ và $8$ có chứa số nguyên tố $7$. Nếu $n > 5$ theo định lý 2 giữa $n$ và $2n$ có chứa ít nhất hai số nguyên tố. Nếu số lớn nhất trong chúng là số $q = 2n - 1$ thì số kia cần phải $< 2n - 2$, bởi vì $2n - 2$ với $n > 5$ là một hợp số. Vì vậy $n < p < 2n - 2$. Cũng vậy nếu $q < 2n - 1$ thì do $p < q$ một lần nữa ta lại có $n < p < 2n - 2$.

**Hệ quả 1.** *Nếu $n$ là số tự nhiên $> 1$ thì giữa $n$ và $2n$ có chứa ít nhất một số nguyên tố.*

*Chứng minh.* Theo định lý 3 thì hệ quả là đúng với các số tự nhiên $n > 3$. Còn với $n = 2$ và $n = 3$ thì hệ quả cũng đúng, do giữa $2$ và $4$ có số nguyên tố $3$, còn giữa $3$ và $6$ có số nguyên tố $5$.

Năm 1892 J. J. Sylvester đã chứng minh (trong [2]) một tổng quát hóa sau đây của hệ quả 1: *"Nếu $n > k$ thì trong dãy số $n, n + 1, n + 2, \dots, n + k - 1$ tồn tại ít nhất một số có ước số nguyên tố $> k$"*. Từ đó ta nhận được hệ quả 1 với $n = k + 1$. Mệnh đề tổng quát đó đã được I. Schur (trong [3]) chứng minh vào năm 1929. Năm 1934 P. Erdős (trong [4]) đã cho một chứng minh ngắn gọn và sơ cấp hơn (xem Erdős [5]).

**Hệ quả 2.** *Đối với các số tự nhiên $k > 1$ ta có $p_k < 2^k$ (theo thứ tự $p_k$ là số nguyên tố thứ $k$).*

*Chứng minh.* Ta có $p_2 = 3 < 2^2$. Nếu đối với số tự nhiên $k$ mà bất đẳng thức $p_k < 2^k$ là đúng thì theo hệ quả 1 tồn tại ít nhất một số nguyên tố nằm giữa $2^k$ và $2^{k+1}$, mà rõ ràng nó lớn hơn số $p_k$. Vì vậy ta suy ra bất đẳng thức $p_{k+1} < 2^{k+1}$ là đúng và hệ quả 2 được chứng minh bằng phép quy nạp toán học theo $k$.

**Hệ quả 3.** *Nếu $n > 1$ thì trong phân tích số $n!$ thành các thừa số nguyên tố thì tồn tại ít nhất một thừa số nguyên tố có số mũ là $1$.*

*Chứng minh.* Rõ ràng đối với $n = 2$ hệ quả là đúng. Nếu $n = 2k > 1$, trong đó $k$ là số tự nhiên $> 1$ thì (do hệ quả 1) sẽ tồn tại số nguyên tố $p$ sao cho $k < p < 2k$, từ đó $p < n < 2p$ do đó $p$ là ước số của chỉ một thừa số trong tích $1 \cdot 2 \cdots n$. Mặt khác, nếu $n = 2k + 1$, trong đó $k$ là số tự nhiên thì tồn tại số nguyên tố $p$ sao cho $k < p \le 2k < n$, từ đó $2k < 2p$, do đó $2k + 1 < 2p$ sao cho như trong trường hợp đầu tiên ta có $p < n < 2p$ có nghĩa là một lần nữa ta lại thấy sự đúng đắn của hệ quả.

Từ hệ quả 3 ta trực tiếp suy ra kết quả sau.

**Hệ quả 4.** *Đối với các số tự nhiên $n > 1$ số $n!$ không phải là một lũy thừa của số tự nhiên với số mũ tự nhiên $> 1$.*

Bây giờ từ định lý 2 ta suy ra khẳng định sau đây.

**Định lý 4.** *Đối với các số tự nhiên $k > 3$ ta có $p_{k+2} < 2p_k$.*

*Chứng minh.* Giả sử $k$ là số tự nhiên $> 3$. Khi đó $p_k > p_3 = 5$. Theo định lý 2 giữa $p_k$ và $2p_k$ có ít nhất là hai số nguyên tố và do hai số nguyên tố bé nhất lớn hơn $p_k$ là các số nguyên tố $p_{k+1}$ và $p_{k+2}$, nên ta phải có $p_{k+2} < 2p_k$.

Ngược lại từ định lý 4 ta có thể trực tiếp suy ra định lý 2. Thật vậy, giả sử định lý 4 là đúng và giả sử $n$ là ký hiệu số tự nhiên bất kỳ $> 6$. Vậy $n \ge 7$, có nghĩa là $p_4 = 7 \le n$. Giả sử $p_k$ là số nguyên tố lớn nhất không vượt quá $n$; rõ ràng $k > 3$ và $p_{k+1} > n$. Theo định lý 4 ta có $p_{k+2} < 2p_k \le 2n$. Vì vậy giữa $n$ và $2n$ có chứa ít nhất là hai số nguyên tố: $p_{k+1}$ và $p_{k+2}$. Vì vậy ta chỉ còn phải kiểm tra tính đúng đắn của định lý 2 đối với $n = 6$ thôi.

Vậy ta đã chứng minh được định lý 2 và định lý 4 là tương đương theo nghĩa từ định lý này suy ra định lý kia và ngược lại.

**Hệ quả 1 (của Định lý 4).** *Ta có $p_{k+1} < 2p_k$ đối với $k = 1, 2, \dots$.*

*Chứng minh.* Đối với $k = 4, 5, \dots$ hệ quả 1 được suy ra trực tiếp từ định lý 4. Ta kiểm tra hệ quả 1 đối với các số $k = 1, 2, 3$: $p_2 = 3 < 4 = 2p_1$; $p_3 = 5 < 6 = 2p_2$; $p_4 = 7 < 10 = 2p_3$.

**Hệ quả 2 (của Định lý 4).** *Đối với các số tự nhiên $k > 1$ ta có $p_{k+2} < p_k + p_{k+1}$.*

*Chứng minh.* Đối với $k > 3$ thì quan hệ này được suy trực tiếp từ Định lý 4: $p_{k+2} < 2p_k < p_k + p_{k+1}$ (do $p_k < p_{k+1}$). Nhưng nó đồng thời cũng đúng đối với $k = 2$ và $k = 3$. Thật vậy, $p_4 = 7 < 3 + 5 = p_2 + p_3$ và $p_5 = 11 < 5 + 7 = p_3 + p_4$.

Một chứng minh khá phức tạp nhưng hoàn toàn sơ cấp. Hy vọng các bạn yêu toán sẽ học hỏi được nhiều điều từ chứng minh này.

---

### Tài liệu tham khảo

1. Erdős P. *Beweis eines Satzes von Tschebyschef*, Acta Litt. Sci. Szeged, 5, 1932, p. 194–198.
2. Sylvester J. J. *On arithmetical series*, Messenger Math., 21, 1892, p. 1–19, 87–120.
3. Schur I. *Einige Sätze über Primzahlen mit Anwendung auf Irreduzibilitätsfragen*, S. B. Preuss. Akad. Wiss., Phys. Math. KL, 23, 1929, p. 1–24.
4. Erdős P. *A theorem of Sylvester and Schur*, J. London Math. Soc., 9, 1934, p. 282–288.
5. Erdős P. *On consecutive integers*, Nieuw. Arch. Wisk., C, 3, 1955, p. 124–128.
