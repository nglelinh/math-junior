---
layout: thtt_article
title: "Công thức biểu diễn $a^n + b^n$ qua tổng $a + b$ và tích $a \\cdot b$"
slug: "cong-thuc-bieu-dien-an-cong-bn-qua-tong-va-tich"
section: "Bạn đọc tìm tòi"
author: "Hoàng Ngọc Minh (GV THPT chuyên KHTN, ĐHQG Hà Nội)"
issue: 581
month: 11
year: 2025
magazine_pages: "15–17"
pages: "15–17"
lang: vi
permalink: /thtt/581/cong-thuc-bieu-dien-an-cong-bn-qua-tong-va-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/photos/sec-ban-doc.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Khi còn là học sinh cấp hai, tôi được học cách giải hệ phương trình đối xứng loại 1 bằng cách đặt tổng và tích. Ta thấy rằng mọi đa thức đối xứng của 2 biến $$a$$ và $$b$$ đều biểu diễn được qua tổng $$a+b$$ và tích $$ab$$, đó là cơ sở cho phương pháp giải hệ phương trình đối xứng loại 1 nói trên. Để chứng minh điều này ta chỉ cần chứng minh rằng: *"Với mỗi số nguyên dương $$n$$, $$a^n + b^n$$ có thể biểu diễn qua tổng $$a+b$$ và tích $$ab$$"*. Bài toán đặt ra là: *"Tìm công thức biểu diễn $$a^n + b^n$$ qua tổng $$a+b$$ và tích $$ab$$"*. Đây chính là nội dung bài toán mà cô giáo dạy toán cấp hai đã đặt ra cho tôi. Hồi đó, với kiến thức còn hạn hẹp, tôi đã không giải quyết được bài toán này. Nhiều năm sau, khi đã trở thành một giáo viên dạy toán, tôi có dịp ôn lại kỉ niệm cũ với bạn bè, tôi nhớ lại bài toán này và đã giải quyết nó một cách trọn vẹn. Tôi muốn viết bài báo này để dành tặng cho cô giáo dạy toán cấp hai của tôi – người đã thắp lên trong tôi tình yêu đối với toán học nói chung và với tạp chí Toán học và Tuổi trẻ nói riêng.

Đặt $$S = a + b$$, $$P = ab$$, ta có các biểu diễn sau:

$$\begin{aligned}
a^2 + b^2 &= S^2 - 2P; \\
a^3 + b^3 &= S^3 - 3PS; \\
a^4 + b^4 &= S^4 - 4PS^2 + 2P^2; \\
a^5 + b^5 &= S^5 - 5PS^3 + 5P^2S.
\end{aligned}$$

Một cách tổng quát ta có thể biểu diễn $$a^n + b^n$$ dưới dạng sau:

$$a^n + b^n = \sum_{k=0}^{m} \alpha_{k,n} P^k S^{n-2k} \quad (1)$$

trong đó $$m = \left\lfloor \dfrac{n}{2} \right\rfloor$$ và $$\alpha_{k,n}$$ là các hệ số phụ thuộc vào $$k$$ và $$n$$ (kí hiệu $$\lfloor x \rfloor$$ là số nguyên lớn nhất không vượt quá $$x$$).

Ta có thể chứng minh khẳng định này bằng phương pháp quy nạp và dựa vào đẳng thức sau:

$$a^{n+1} + b^{n+1} = (a+b)(a^n+b^n) - ab(a^{n-1}+b^{n-1}) \quad (2).$$

Bây giờ ta cần xác định các hệ số $$\alpha_{k,n}$$ theo $$k$$ và $$n$$. Ta thấy $$a, b$$ là hai nghiệm của phương trình $$X^2 - SX + P = 0$$. Giải phương trình này ta được hai nghiệm là $$\dfrac{S \pm \sqrt{S^2 - 4P}}{2}$$. Suy ra:

$$a^n + b^n = \left(\frac{S + \sqrt{S^2-4P}}{2}\right)^n + \left(\frac{S - \sqrt{S^2-4P}}{2}\right)^n.$$

Theo công thức khai triển nhị thức Newton ta có:

$$\begin{aligned}
a^n + b^n &= \frac{1}{2^n}\left[\sum_{i=0}^{n} C_n^i S^{n-i}(\sqrt{S^2-4P})^i + \sum_{i=0}^{n} C_n^i S^{n-i}(-\sqrt{S^2-4P})^i\right] \\
&= \frac{1}{2^{n-1}} \sum_{i=0}^{m} C_n^{2i} S^{n-2i}(S^2-4P)^i \\
&= \frac{1}{2^{n-1}} \sum_{i=0}^{m} \left[C_n^{2i} S^{n-2i} \sum_{j=0}^{i} C_i^j (-4P)^j S^{2(i-j)}\right] \\
&= \frac{1}{2^{n-1}} \sum_{i=0}^{m} \sum_{j=0}^{i} (-4)^j C_i^j C_n^{2i} P^j S^{n-2j}.
\end{aligned}$$

Như vậy:

$$\alpha_{k,n} = \frac{(-4)^k}{2^{n-1}} \sum_{i=k}^{m} C_i^k C_n^{2i} = (-1)^k 2^{2k+1-n} \sum_{i=k}^{m} C_i^k C_n^{2i}.$$

Với số nguyên dương $$r$$, đặt $$s = \left\lfloor \dfrac{r}{2} \right\rfloor,\; t = \left\lfloor \dfrac{r+1}{2} \right\rfloor$$. Ta có:

$$\sum_{i=0}^{s} C_r^{2i} + \sum_{i=1}^{t} C_r^{2i-1} = \sum_{j=0}^{r} C_r^j = (1+1)^r = 2^r;$$

$$\sum_{i=0}^{s} C_r^{2i} - \sum_{i=1}^{t} C_r^{2i-1} = \sum_{j=0}^{r} (-1)^j C_r^j = (1-1)^r = 0.$$

Từ đó ta tính được $$\displaystyle\sum_{i=0}^{s} C_r^{2i} = \sum_{i=1}^{t} C_r^{2i-1} = 2^{r-1}$$.

- Tính $$\alpha_{0,n}$$:

$$\alpha_{0,n} = 2^{1-n} \sum_{i=0}^{m} C_n^{2i} = 2^{1-n} \cdot 2^{n-1} = 1.$$

- Tính $$\alpha_{1,n}$$:

$$\alpha_{1,n} = -2^{3-n} \sum_{i=1}^{m} i C_n^{2i} = -2^{2-n} \sum_{i=1}^{m} n C_{n-1}^{2i-1} = -2^{2-n} \cdot n \cdot 2^{n-2} = -n.$$

- Tính $$\alpha_{2,n}$$:

$$\begin{aligned}
\alpha_{2,n} &= 2^{5-n} \sum_{i=2}^{m} C_i^2 C_n^{2i} = 2^{2-n} \sum_{i=2}^{m} 2i(2i-2) C_n^{2i} \\
&= 2^{2-n} \sum_{i=2}^{m} 2i(2i-1) C_n^{2i} - 2^{2-n} \sum_{i=2}^{m} 2i C_n^{2i} \\
&= 2^{2-n} \sum_{i=2}^{m} n(n-1) C_{n-2}^{2i-2} - 2^{2-n} \sum_{i=2}^{m} n C_{n-1}^{2i-1} \\
&= 2^{2-n} n(n-1)(2^{n-3} - C_{n-2}^0) - 2^{2-n} n(2^{n-2} - C_{n-1}^1) \\
&= 2^{2-n} n\left[(n-1)2^{n-3} - n + 1 - 2^{n-2} + n - 1\right] \\
&= 2^{2-n} n \cdot 2^{n-3}(n-3) = \frac{n(n-3)}{2}.
\end{aligned}$$

Tương tự ta tính được:

$$\alpha_{3,n} = -\frac{n(n-4)(n-5)}{6};\qquad \alpha_{4,n} = \frac{n(n-5)(n-6)(n-7)}{24};\qquad \alpha_{5,n} = -\frac{n(n-6)(n-7)(n-8)(n-9)}{120}.$$

Tổng quát hóa, ta có:

$$\alpha_{k,n} = \frac{(-1)^k \cdot n}{k!}(n-k-1)(n-k-2)\cdots(n-2k+1) \quad (3), \quad \forall 0 \le k \le \left\lfloor \frac{n}{2} \right\rfloor.$$

Ta viết lại $$\alpha_{k,n}$$ dưới dạng $$\alpha_{k,n} = \dfrac{(-1)^k \cdot n \cdot C_{n-k}^k}{n-k}$$. Đặc biệt khi $$n = 2k$$ thì $$\alpha_{k,2k} = \dfrac{(-1)^k \cdot 2k \cdot C_k^k}{k} = 2 \cdot (-1)^k$$.

Bây giờ ta chứng minh công thức biểu diễn $$(1)$$ bằng quy nạp theo $$n$$, trong đó $$\alpha_{k,n}$$ xác định bởi $$(3)$$.
- Với $$n=2$$, ta có $$a^2+b^2 = (a+b)^2 - 2ab = S^2 - 2P = \alpha_{0,2}S^2 + \alpha_{1,2}P$$.
- Với $$n=3$$, ta có $$a^3+b^3 = (a+b)^3 - 3ab(a+b) = S^3 - 3PS = \alpha_{0,3}S^3 + \alpha_{1,3}PS$$.

Công thức $$(1)$$ đúng với $$n=2$$ và $$n=3$$. Giả sử $$(1)$$ đúng đến $$n$$. Ta chứng minh $$(1)$$ cũng đúng với $$n+1$$. Thật vậy, từ $$(2)$$ suy ra:

$$\sum_{k=0}^{\lfloor (n+1)/2 \rfloor} \alpha_{k,n+1} P^k S^{n+1-2k} = \sum_{k=0}^{\lfloor n/2 \rfloor} \alpha_{k,n} P^k S^{n+1-2k} - \sum_{j=0}^{\lfloor (n-1)/2 \rfloor} \alpha_{j,n-1} P^{j+1} S^{n-1-2j} = \sum_{k=0}^{\lfloor n/2 \rfloor} \alpha_{k,n} P^k S^{n+1-2k} - \sum_{k=1}^{\lfloor (n+1)/2 \rfloor} \alpha_{k-1,n-1} P^k S^{n+1-2k}.$$

Đồng nhất hệ số (xét riêng $$n=2m$$ và $$n=2m+1$$), ta thu được:

$$\alpha_{k,n+1} = \alpha_{k,n} - \alpha_{k-1,n-1} \quad \forall 1 \le k \le \left\lfloor \frac{n}{2} \right\rfloor; \qquad \alpha_{0,n+1} = \alpha_{0,n}; \qquad \alpha_{n+1,2n+2} = -\alpha_{n,2n},\; \forall n \in \mathbb{N}^*.$$

Ta có $$\alpha_{0,n+1} = \alpha_{0,n} = \dots = \alpha_{0,2} = 1$$. Với $$1 \le k \le \left\lfloor \dfrac{n}{2} \right\rfloor$$ thì $$0 \le k-1 \le \left\lfloor \dfrac{n-1}{2} \right\rfloor$$, nên:

$$\begin{aligned}
\alpha_{k,n+1} &= \alpha_{k,n} - \alpha_{k-1,n-1} \\
&= \frac{(-1)^k \cdot n}{k!}(n-k-1)\cdots(n-2k+1) - \frac{(-1)^{k-1}(n-1)}{(k-1)!}(n-k-1)\cdots(n-2k+2) \\
&= \frac{(-1)^k}{k!}(n-k-1)\cdots(n-2k+2)\left[n(n-2k+1) + (n-1)k\right] \\
&= \frac{(-1)^k}{k!}(n-k-1)\cdots(n-2k+2)(n+1)(n-k) \\
&= \frac{(-1)^k(n+1)}{k!}(n-k)(n-k-1)\cdots(n-2k+2).
\end{aligned}$$

Với $$n$$ chẵn thì $$\left\lfloor \dfrac{n}{2} \right\rfloor = \left\lfloor \dfrac{n+1}{2} \right\rfloor$$. Với $$n$$ lẻ, đặt $$n = 2m+1$$, khi đó với $$k = m+1$$ ta có $$\alpha_{m+1,2m+2} = -\alpha_{m,2m} = -2\cdot(-1)^m = 2\cdot(-1)^{m+1}$$. Như vậy công thức $$(1)$$ cũng đúng với $$n+1$$. Theo nguyên lý quy nạp, công thức $$(1)$$ đúng với mọi số nguyên dương $$n$$.

Ta đã thiết lập và chứng minh xong công thức biểu diễn $$a^n + b^n$$ qua tổng $$S = a+b$$ và tích $$P = ab$$:

$$a^n + b^n = \sum_{k=0}^{\lfloor n/2 \rfloor} \frac{(-1)^k \cdot n \cdot C_{n-k}^k}{n-k} P^k S^{n-2k} \quad (4).$$

Dựa vào mối liên hệ giữa các hệ số $$\alpha_{k,n}$$, ta có thể lập bảng giống như tam giác Pascal cho $$n = 1, 2, \dots, 10$$ (hệ số $$\alpha_{k,n}$$ là số thứ $$k+1$$ trong dòng thứ $$n$$):

| $$n$$ | $$k=0$$ | $$k=1$$ | $$k=2$$ | $$k=3$$ | $$k=4$$ | $$k=5$$ |
|---:|---:|---:|---:|---:|---:|---:|
| $$1$$ | $$1$$ | | | | | |
| $$2$$ | $$1$$ | $$-2$$ | | | | |
| $$3$$ | $$1$$ | $$-3$$ | | | | |
| $$4$$ | $$1$$ | $$-4$$ | $$2$$ | | | |
| $$5$$ | $$1$$ | $$-5$$ | $$5$$ | | | |
| $$6$$ | $$1$$ | $$-6$$ | $$9$$ | $$-2$$ | | |
| $$7$$ | $$1$$ | $$-7$$ | $$14$$ | $$-7$$ | | |
| $$8$$ | $$1$$ | $$-8$$ | $$20$$ | $$-16$$ | $$2$$ | |
| $$9$$ | $$1$$ | $$-9$$ | $$27$$ | $$-30$$ | $$9$$ | |
| $$10$$ | $$1$$ | $$-10$$ | $$35$$ | $$-50$$ | $$25$$ | $$-2$$ |

Các số trong bảng trên được xác định theo quy tắc sau:
- Dòng thứ $$n$$ có $$\left\lfloor \dfrac{n}{2} \right\rfloor + 1$$ số.
- Cột thứ nhất gồm toàn chữ số $$1$$.
- Với $$n \ge 3,\; 2 \le k \le \left\lfloor \dfrac{n+1}{2} \right\rfloor$$, số thứ $$k$$ trong dòng thứ $$n$$ bằng số thứ $$k$$ trong dòng thứ $$n-1$$ trừ đi số thứ $$k-1$$ trong dòng thứ $$n-2$$.
- Với $$n = 2m$$, số cuối cùng của dòng thứ $$n$$ tức là số thứ $$m+1$$ của dòng thứ $$2m$$ là $$2 \cdot (-1)^m$$.

Dựa vào bảng trên ta có các biểu diễn sau:

$$\begin{aligned}
a^4 + b^4 &= S^4 - 4PS^2 + 2P^2 \\
a^5 + b^5 &= S^5 - 5PS^3 + 5P^2S \\
a^6 + b^6 &= S^6 - 6PS^4 + 9P^2S^2 - 2P^3 \\
a^7 + b^7 &= S^7 - 7PS^5 + 14P^2S^3 - 7P^3S \\
a^8 + b^8 &= S^8 - 8PS^6 + 20P^2S^4 - 16P^3S^2 + 2P^4 \\
a^9 + b^9 &= S^9 - 9PS^7 + 27P^2S^5 - 30P^3S^3 + 9P^4S \\
a^{10} + b^{10} &= S^{10} - 10PS^8 + 35P^2S^6 - 50P^3S^4 + 25P^4S^2 - 2P^5.
\end{aligned}$$

Đến bây giờ, việc tìm ra công thức $$(4)$$ vẫn khiến tôi vô cùng phấn khích. Trước khi tìm ra nó, tôi đã nghĩ có thể nó sẽ khá phức tạp, có thể biểu diễn được nhưng biểu thức sẽ khá cồng kềnh hoặc không biểu diễn được một cách tường minh. Và rồi sau khi tìm ra và chứng minh nó một cách chặt chẽ, tôi đã ngỡ ngàng và thích thú trước sự gọn gàng và đẹp đẽ của nó. Toán sơ cấp vẫn còn rất nhiều điều thú vị và đẹp đẽ đang chờ chúng ta khám phá.
