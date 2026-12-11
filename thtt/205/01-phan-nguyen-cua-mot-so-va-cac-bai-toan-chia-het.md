---
layout: thtt_article
title: "Phần nguyên của một số và các bài toán chia hết"
slug: "01-phan-nguyen-cua-mot-so-va-cac-bai-toan-chia-het"
section: "Dành cho các bạn phổ thông Trung học cơ sở"
author: "Nguyễn Văn Vĩnh"
issue: 205
month: "7"
year: 1994
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/205/01-phan-nguyen-cua-mot-so-va-cac-bai-toan-chia-het/
---

Ở lớp 7 các bạn đã biết: Cho $x$ là một số hữu tỉ bất kì. Kí hiệu $[x]$ (đọc là phần nguyên của $x$) là số nguyên lớn nhất không vượt quá $x$. Chẳng hạn $[2,8] = 2$; $[-3,78] = -4$; $[-3] = -3$; $[0] = 0$.

Từ định nghĩa trên đây ta suy ra ngay một số tính chất đơn giản. Nếu $[x] = a$ thì $x = a + d$ với $a$ là số nguyên và $0 \le d < 1$. Nếu $[x + y] = x$ thì $x$ là số nguyên và $0 \le y < 1$. Nếu $n$ là số nguyên thì $[n + x] = n + [x]$.

Để sử dụng khái niệm "phần nguyên của một số" giải các bài toán chia hết, trước hết ta chứng minh một số mệnh đề sau đây:

### Các mệnh đề cơ bản

**Mệnh đề 1:** *Nếu $n$ là một số tự nhiên thì $n \cdot [x] \le [nx]$.*

*Thật vậy:* Đặt $[x] = a$, ta có $x = a + d$ với $0 \le d < 1$.

Vì $[nx] = [n(a + d)] = [na + nd] = na + [nd]$ (vì $na$ nguyên).

Do $nd \ge 0$ nên $[nd] \ge 0$. Suy ra:

$$na = n[x] \le [nx].$$

**Mệnh đề 2:** *Với mọi số tự nhiên $n$ và $q$ ($q$ khác $0$) ta có:*

$$q \cdot \left[\frac{n}{q}\right] \le n.$$

*Thật vậy,* theo mệnh đề 1 ta có:

$$q \cdot \left[\frac{n}{q}\right] \le \left[q \cdot \frac{n}{q}\right] = [n] = n.$$

**Mệnh đề 3:** *Với mọi số tự nhiên $n$ và $q$ ($q$ khác $0$) ta có:*

$$n < q \cdot \left(1 + \left[\frac{n}{q}\right]\right).$$

*Thật vậy:* Chia $n$ cho $q$, ta có:

$$n = m \cdot q + r \quad \text{với } 0 \le r < q.$$

Do đó $\dfrac{n}{q} = m + \dfrac{r}{q}$ với $0 \le \dfrac{r}{q} < 1$. Suy ra $\left[\dfrac{n}{q}\right] = m$.

Mặt khác, từ $n = mq + r$ suy ra $n = (m + 1)q + r - q$ với $r - q$ âm, nên:

$$n < (m + 1)q = \left(\left[\frac{n}{q}\right] + 1\right) \cdot q.$$

**Mệnh đề 4:** *Trong dãy $n$ số tự nhiên $1, 2, 3, \dots, n$ có đúng $\left[\dfrac{n}{q}\right]$ số tự nhiên chia hết cho số tự nhiên $q$ khác $0$.*

*Thật vậy,* xét ba trường hợp:

- Nếu $n < q$ thì $\dfrac{n}{q} < 1$, suy ra $\left[\dfrac{n}{q}\right] = 0$. Rõ ràng trong dãy $1, 2, 3, \dots, n$ ($n < q$) không có số nào chia hết cho $q$.
- Nếu $n = q$ thì $\left[\dfrac{n}{q}\right] = 1$. Trong dãy số $1, 2, 3, \dots, n = q$ có đúng một số chia hết cho $q$.
- Nếu $n > q$ thì $\dfrac{n}{q} > 1$, suy ra $\left[\dfrac{n}{q}\right] \ge 1$. Nhận thấy trong dãy số $1, 2, 3, \dots, q, q + 1, \dots, n$ chỉ có các số $1 \cdot q, 2 \cdot q, 3 \cdot q, \dots, \left[\dfrac{n}{q}\right] \cdot q$ là chia hết cho $q$. Thật vậy, theo mệnh đề 2 thì $q \cdot \left[\dfrac{n}{q}\right] \le n$ nên số tự nhiên $\left[\dfrac{n}{q}\right] q$ chia hết cho $q$ là một số hạng của dãy $1, 2, 3, \dots, n$. Mặt khác theo mệnh đề 3 thì $n < q\left(1 + \left[\dfrac{n}{q}\right]\right)$ nên số tự nhiên $\left(1 + \left[\dfrac{n}{q}\right]\right) \cdot q$ không là số hạng của dãy $1, 2, \dots, n$. Như vậy, có đúng $\left[\dfrac{n}{q}\right]$ số chia hết cho $q$.

Từ mệnh đề 4 ta suy ra ngay kết quả: Trong dãy số tự nhiên $1, 2, 3, \dots, n$ có đúng $\left[\dfrac{n}{q^2}\right]$ số chia hết cho $q^2$, có đúng $\left[\dfrac{n}{q^3}\right]$ số chia hết cho $q^3$, ...

**Mệnh đề 5:** *Nếu số nguyên tố $p$ có mặt trong phân tích ra thừa số nguyên tố của $n! = 1 \cdot 2 \cdot 3 \cdots n$ thì số mũ cao nhất của $p$ bằng*

$$\left[\frac{n}{p}\right] + \left[\frac{n}{p^2}\right] + \left[\frac{n}{p^3}\right] + \dots + \left[\frac{n}{p^k}\right] \quad \text{với } p^k \le n < p^{k+1}.$$

*Thật vậy,* theo kết quả trên đây: số các nhân tử của tích $1 \cdot 2 \cdot 3 \cdots n$ chia hết cho $p$ đúng bằng $\left[\dfrac{n}{p}\right]$, số các nhân tử chia hết cho $p^2$ đúng bằng $\left[\dfrac{n}{p^2}\right]$, ... Điều này có nghĩa: số các thừa số nguyên tố $p$ có trong phân tích ra thừa số nguyên tố của tích $1 \cdot 2 \cdot 3 \cdots n$ đúng bằng:

$$\left[\frac{n}{p}\right] + \left[\frac{n}{p^2}\right] + \left[\frac{n}{p^3}\right] + \dots + \left[\frac{n}{p^k}\right].$$

---

### Ứng dụng vào giải toán

Chúng ta sử dụng các kết quả nhận được trên đây vào giải toán.

**Ví dụ 1.** *Tích số $100! = 1 \cdot 2 \cdot 3 \cdots 100$ tận cùng là bao nhiêu chữ số $0$?* *(Đề thi học sinh giỏi Mát-xcơ-va, vòng 1, 1940)*

*Giải:* Tích của $5$ và một số chẵn là một số có chữ số tận cùng $0$.

Trong $100$ số của $100!$ có $50$ số chẵn, $50$ số lẻ, vì vậy chỉ cần tìm tất cả các bội số của $5$ trong tích đã cho.

Theo mệnh đề 5, số mũ cao nhất của $5$ có trong phân tích ra thừa số nguyên tố của $100!$ bằng:

$$\left[\frac{100}{5}\right] + \left[\frac{100}{25}\right] + \left[\frac{100}{125}\right] = 24.$$

Vậy tích số $100!$ tận cùng là $24$ chữ số $0$.

**Ví dụ 2.** *Chứng minh rằng nếu $(n - 1)!$ chia hết cho $n$ thì $n$ không phải là số nguyên tố.*

*Giải:* Giả sử ngược lại $n$ là số nguyên tố, suy ra $n$ chỉ có hai ước số là $1$ và $n$. Theo mệnh đề 4, trong dãy số $1, 2, \dots, n - 1$ có $\left[\dfrac{n-1}{n}\right] = 0$ số chia hết cho $n$. Từ đó suy ra tích $1 \cdot 2 \cdot 3 \cdots (n - 1)$ không chia hết cho $n$, trái với giả thiết $(n - 1)!$ chia hết cho $n$. Vậy $n$ không phải là số nguyên tố.

**Ví dụ 3.** *Chứng minh rằng $n!$ không chia hết cho $2^n$.*

*Giải:* Theo mệnh đề 5: số mũ $k$ cao nhất của số $2$ có trong phân tích ra thừa số nguyên tố của $n!$ là:

$$k = \left[\frac{n}{2}\right] + \left[\frac{n}{2^2}\right] + \dots + \left[\frac{n}{2^m}\right] \quad \text{với } 2^m \le n < 2^{m+1}.$$

Do đó chỉ cần chứng minh cho $n > k$ là đủ.

Theo nhận xét mở đầu ta có:

$$\left[\frac{n}{2}\right] \le \frac{n}{2}, \quad \left[\frac{n}{2^2}\right] \le \frac{n}{2^2}, \dots, \left[\frac{n}{2^m}\right] \le \frac{n}{2^m}.$$

Cộng từng vế $m$ bất đẳng thức trên ta có:

$$k \le \frac{n}{2} + \frac{n}{2^2} + \dots + \frac{n}{2^m} = n\left(\frac{1}{2} + \frac{1}{2^2} + \dots + \frac{1}{2^m}\right).$$

Đặt $S = \dfrac{1}{2} + \dfrac{1}{2^2} + \dots + \dfrac{1}{2^{m-1}} + \dfrac{1}{2^m}$.

$$2S = 1 + \frac{1}{2} + \dots + \frac{1}{2^{m-2}} + \frac{1}{2^{m-1}}.$$

Do đó $S = 2S - S = 1 - \dfrac{1}{2^m} < 1$.

Từ đó suy ra $k \le n \cdot S < n$, hay $k < n$.

Vậy $n!$ không chia hết cho $2^n$.

**Ví dụ 4.**
a) *Chứng minh rằng tổng $S = 1 + \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4} + \dots + \dfrac{1}{n}$ ($n \ge 2$) không phải là số nguyên.*
b) *Chứng minh rằng tổng $S = \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4} + \dots + \dfrac{1}{16}$ không phải là số nguyên.* *(Đề thi vào chuyên toán vòng 2, 1973)*

*Giải:*
a) Ta có:

$$S - 1 = \frac{\dfrac{n!}{2} + \dfrac{n!}{3} + \dots + \dfrac{n!}{n}}{n!}.$$

Từ mệnh đề 5 ta suy ra mẫu số $n!$ chia hết cho một lũy thừa của $2$ có bậc cao hơn của tử số. Điều này chứng tỏ $S - 1$ không phải là số nguyên, do đó $S$ cũng không phải là số nguyên.

b) Có thể làm tương tự như câu a.

**Ví dụ 5.** *Tìm lũy thừa $a$ cao nhất của $7$ mà $1000!$ có thể chia hết cho $7^a$.*

*Giải:* Theo mệnh đề 5, lũy thừa $a$ cao nhất của số $7$ có trong khai triển thành tích các thừa số nguyên tố của $1000!$ bằng:

$$a = \left[\frac{1000}{7}\right] + \left[\frac{1000}{49}\right] + \left[\frac{1000}{343}\right] = 164.$$

Vậy $1000!$ chia hết cho $7^{164}$.
