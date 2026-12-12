---
layout: thtt_article
title: "Phương pháp quy nạp toán học"
slug: "phuong-phap-quy-nap-toan-hoc"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Ngọc Hùng (GV THCS Hoàng Xuân Hãn, Hà Tĩnh)"
issue: 580
month: 10
year: 2025
magazine_pages: "1–5, 45"
pages: "1–5, 45"
lang: vi
permalink: /thtt/580/phuong-phap-quy-nap-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong các kì thi học sinh giỏi và thi vào lớp 10 THPT chuyên, phương pháp quy nạp toán học là công cụ suy luận mạnh mẽ giúp chứng minh nhiều mệnh đề phụ thuộc vào số tự nhiên $$n$$ thuộc số học, đại số, hình học, giải tích.

## Nguyên lí quy nạp toán học

Giả sử với mỗi số tự nhiên $$n \ge n_0$$, $$P(n)$$ là một mệnh đề toán học thỏa mãn:
1. **Bước cơ sở:** $$P(n_0)$$ đúng.
2. **Bước quy nạp:** Với mọi số tự nhiên $$k \ge n_0$$, nếu $$P(k)$$ đúng (giả thiết quy nạp) thì $$P(k + 1)$$ cũng đúng.

Khi đó $$P(n)$$ đúng với mọi số tự nhiên $$n \ge n_0$$.

## 1. Chứng minh đẳng thức

**Thí dụ 1.** *Cho $$S_n = \frac{1}{1 \cdot 5} + \frac{1}{5 \cdot 9} + \cdots + \frac{1}{(4n - 3)(4n + 1)}$$ ($$n \in \mathbb{N}^*$$). Chứng minh $$S_n = \frac{n}{4n + 1}$$.*

*Lời giải.* Với $$n = 1$$: $$S_1 = \frac{1}{5} = \frac{1}{4 \cdot 1 + 1}$$ (đúng). Giả sử đúng với $$n = k \ge 1$$, tức $$S_k = \frac{k}{4k + 1}$$. Khi đó:

$$S_{k+1} = S_k + \frac{1}{(4k + 1)(4k + 5)} = \frac{k}{4k + 1} + \frac{1}{(4k + 1)(4k + 5)} = \frac{k(4k + 5) + 1}{(4k + 1)(4k + 5)} = \frac{(4k + 1)(k + 1)}{(4k + 1)(4k + 5)} = \frac{k + 1}{4(k + 1) + 1}.$$

Theo nguyên lí quy nạp, công thức đúng với mọi $$n \in \mathbb{N}^*$$.

**Thí dụ 2.** *Cho $$S_n = \frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \cdots + \frac{n}{3^n}$$ ($$n \in \mathbb{N}^*$$). Chứng minh $$S_n = \frac{3}{4} - \frac{2n + 3}{4 \cdot 3^n}$$.*

*Lời giải.* Với $$n = 1$$: $$S_1 = \frac{1}{3} = \frac{3}{4} - \frac{5}{12}$$ (đúng). Giả sử đúng với $$n = k \ge 1$$. Với $$n = k + 1$$:

$$S_{k+1} = S_k + \frac{k + 1}{3^{k+1}} = \frac{3}{4} - \frac{2k + 3}{4 \cdot 3^k} + \frac{k + 1}{3^{k+1}} = \frac{3}{4} - \frac{3(2k + 3) - 4(k + 1)}{4 \cdot 3^{k+1}} = \frac{3}{4} - \frac{2(k + 1) + 3}{4 \cdot 3^{k+1}}.$$

## 2. Chứng minh chia hết

**Thí dụ 3.** *Chứng minh $$2^{5n+3} + 5^n \cdot 3^{n+2} \;\vdots\; 17$$ với mọi $$n \in \mathbb{N}$$.*

*Lời giải.* Với $$n = 0$$: $$2^3 + 3^2 = 17 \;\vdots\; 17$$. Giả sử đúng với $$n = k \ge 0$$. Với $$n = k + 1$$:

$$2^{5k+8} + 5^{k+1} \cdot 3^{k+3} = 2^{5k+3} \cdot 34 + 5^k \cdot 3^{k+2} \cdot 17 - 2\left(2^{5k+3} + 5^k \cdot 3^{k+2}\right) \;\vdots\; 17.$$

**Thí dụ 4.** *Chứng minh $$(4n)! \;\vdots\; 24^n$$ với mọi $$n \in \mathbb{N}^*$$.*

*Lời giải.* Với $$n = 1$$: $$4! = 24 \;\vdots\; 24$$. Giả sử $$(4k)! \;\vdots\; 24^k$$. Với $$n = k + 1$$:

$$(4k + 4)! = (4k)! \cdot (4k + 1)(4k + 2)(4k + 3)(4k + 4).$$

Tích 4 số tự nhiên liên tiếp chia hết cho $$3$$ và $$8$$ nên chia hết cho $$24$$, suy ra $$(4k + 4)! \;\vdots\; 24^{k+1}$$.

## 3. Chứng minh bất đẳng thức

**Thí dụ 5.** *Cho $$A_n = 1 + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + \cdots + \frac{1}{\sqrt{n}}$$ ($$n \in \mathbb{N}^*$$). Chứng minh $$\sqrt{n} \le A_n \le 2\sqrt{n}$$.*

*Lời giải.* Với $$n = 1$$: $$\sqrt{1} = A_1 < 2\sqrt{1}$$ (đúng). Giả sử $$\sqrt{k} \le A_k \le 2\sqrt{k}$$. Cộng $$\frac{1}{\sqrt{k+1}}$$ vào các vế, ta có $$\sqrt{k} + \frac{1}{\sqrt{k+1}} \le A_{k+1} \le 2\sqrt{k} + \frac{1}{\sqrt{k+1}}$$.

Mặt khác:

$$\sqrt{k} + \frac{1}{\sqrt{k + 1}} - \sqrt{k + 1} = \frac{1}{\sqrt{k + 1}} - \frac{1}{\sqrt{k} + \sqrt{k + 1}} > 0,$$

$$2\sqrt{k + 1} - 2\sqrt{k} - \frac{1}{\sqrt{k + 1}} = \frac{2}{\sqrt{k} + \sqrt{k + 1}} - \frac{1}{\sqrt{k + 1}} > 0.$$

Suy ra $$\sqrt{k + 1} \le A_{k+1} \le 2\sqrt{k + 1}$$.

**Thí dụ 6.** *Cho $$a_1, a_2, \ldots, a_n > 0$$. Chứng minh $$B_n = (a_1 + \cdots + a_n)\left(\frac{1}{a_1} + \cdots + \frac{1}{a_n}\right) \ge n^2$$.*

*Lời giải.* Với $$n = 1$$: $$B_1 = 1 = 1^2$$. Giả sử $$B_k \ge k^2$$. Khi đó:

$$B_{k+1} = B_k + \sum_{i=1}^k \left(\frac{a_i}{a_{k+1}} + \frac{a_{k+1}}{a_i}\right) + 1 \ge k^2 + 2k + 1 = (k + 1)^2.$$

## 4. Chứng minh hình học

**Thí dụ 7.** *Chứng minh tổng số đo các góc trong của đa giác $$n$$ cạnh ($$n \ge 3$$) là $$S_n = (n - 2) \cdot 180^\circ$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/figures/art01-fig01.svg' | relative_url }}" alt="Đa giác k+1 cạnh chia thành đa giác k cạnh và một tam giác — Thí dụ 7">
</figure>

*Lời giải.* Với $$n = 3$$, tổng ba góc tam giác bằng $$180^\circ$$. Giả sử đúng với $$n = k \ge 3$$. Với đa giác $$A_1 A_2 \cdots A_{k+1}$$, nối $$A_1 A_k$$ để tách thành đa giác $$k$$ cạnh và tam giác $$A_{k+1} A_k A_1$$, ta có $$S_{k+1} = (k - 2) \cdot 180^\circ + 180^\circ = (k - 1) \cdot 180^\circ$$.

**Thí dụ 8.** *Cho $$n \ge 2$$ đường thẳng trong mặt phẳng, không có hai đường nào song song và không có ba đường nào đồng quy. Chứng minh số giao điểm là $$S_n = \frac{n(n - 1)}{2}$$.*

*Lời giải.* Với $$n = 2$$: $$S_2 = 1$$. Giả sử $$S_k = \frac{k(k - 1)}{2}$$. Đường thẳng thứ $$k + 1$$ cắt $$k$$ đường đã cho tại $$k$$ điểm mới phân biệt, nên $$S_{k+1} = S_k + k = \frac{k(k + 1)}{2}$$.

## 5. Một số ứng dụng khác

**Thí dụ 9.** *Cho $$x \in \mathbb{R}$$ thỏa mãn $$x + \frac{1}{x} \in \mathbb{Z}$$. Chứng minh $$A_n = x^n + \frac{1}{x^n} \in \mathbb{Z}$$ với mọi $$n \in \mathbb{N}^*$$.*

*Lời giải.* Kiểm tra $$n = 1$$ (đúng theo giả thiết) và $$n = 2$$: $$A_2 = \left(x + \frac{1}{x}\right)^2 - 2 \in \mathbb{Z}$$. Với giả thiết quy nạp đúng đến $$k \ge 2$$, dùng hệ thức $$A_{k+1} = A_k\left(x + \frac{1}{x}\right) - A_{k-1} \in \mathbb{Z}$$.

**Thí dụ 10 (Lãi kép).** *Gửi $$A$$ đồng với lãi suất $$r\%/\text{năm}$$ (lãi nhập vốn hằng năm). Chứng minh sau $$n$$ năm tổng số tiền là $$T_n = A\left(1 + \frac{r}{100}\right)^n$$.*

*Lời giải.* Với $$n = 1$$: $$T_1 = A\left(1 + \frac{r}{100}\right)$$. Nếu $$T_k = A\left(1 + \frac{r}{100}\right)^k$$ thì $$T_{k+1} = T_k + T_k \cdot \frac{r}{100} = A\left(1 + \frac{r}{100}\right)^{k+1}$$.

**Thí dụ 11.** *Chia dãy số tự nhiên thành các nhóm $$(1); (2; 3); (4; 5; 6); (7; 8; 9; 10); \ldots$$, gọi $$S_k$$ là tổng các số ở nhóm thứ $$k$$. Tính $$S_1 + S_3 + S_5 + \cdots + S_{2n-1}$$.*

*Lời giải.* Ta tính được $$S_k = \frac{k^3 + k}{2}$$. Bằng quy nạp chứng minh $$S_1 + S_3 + \cdots + S_{2n-1} = n^4$$: với $$n = 1$$ thì $$S_1 = 1 = 1^4$$; ở bước quy nạp, $$t^4 + S_{2t+1} = t^4 + \frac{(2t + 1)^3 + (2t + 1)}{2} = t^4 + 4t^3 + 6t^2 + 4t + 1 = (t + 1)^4$$.

**Thí dụ 12.** *Tìm tất cả nghiệm nguyên dương của $$x^y + y^z + z^x = 2(x + y + z)$$.*

*Lời giải.* Nếu $$x, y, z \ge 2$$ thì $$x^y + y^z + z^x \ge x^2 + y^2 + z^2 \ge 2(x + y + z)$$, dấu bằng khi $$x = y = z = 2$$. Nếu có một số bằng $$1$$ (giả sử $$z = 1$$) thì $$x^y = 2x + y + 1$$: kiểm tra các trường hợp $$\min(x, y) < 4$$ được $$(x, y) \in \{(3, 2), (2, 3)\}$$; còn khi $$x, y \ge 4$$ thì $$xy \ge 2x + 2y > 2x + y + 1$$ và quy nạp theo $$y \ge 4$$ chứng minh $$x^y > xy$$, vô nghiệm. Vậy nghiệm $$(x; y; z)$$ là $$(2; 2; 2)$$ và các hoán vị của $$(1; 2; 3)$$.

**Thí dụ 13.** *Chứng minh số gồm $$3^n$$ chữ số giống nhau $$\underbrace{aa\ldots a}_{3^n}$$ chia hết cho $$3^n$$ với mọi $$n \in \mathbb{N}^*$$.*

*Lời giải.* Với $$n = 1$$: $$\overline{aaa} = 111a \;\vdots\; 3$$. Ở bước quy nạp:

$$\underbrace{aa\ldots a}_{3^{k+1}} = \underbrace{aa\ldots a}_{3^k} \cdot \left(10^{2 \cdot 3^k} + 10^{3^k} + 1\right) \;\vdots\; 3^k \cdot 3 = 3^{k+1}.$$

## Bài tập đề nghị

1. Với $$n \in \mathbb{N}^*$$, chứng minh:
   a) $$1^3 + 2^3 + \cdots + n^3 = \frac{n^2(n + 1)^2}{4}$$;
   b) $$a^n - b^n = (a - b)(a^{n-1} + a^{n-2}b + \cdots + b^{n-1})$$;
   c) $$1^2 + 2^2 + \cdots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$$;
   d) $$1 + 2 + 2^2 + \cdots + 2^{n-1} = 2^n - 1$$.
2. Với $$n \in \mathbb{N}^*$$, chứng minh:
   a) $$(4^n + 15n - 1) \;\vdots\; 9$$; b) $$(13^n - 1) \;\vdots\; 6$$; c) $$(n^2)! \;\vdots\; (n!)^n$$; d) $$(3^{2^{4n+1}} + 2) \;\vdots\; 11$$.
3. Với $$n \in \mathbb{N}, n \ge 2$$, chứng minh $$\left(1 - \frac{1}{4}\right)\left(1 - \frac{1}{9}\right)\cdots\left(1 - \frac{1}{n^2}\right) = \frac{n + 1}{2n}$$.
4. Với $$\lvert a \rvert \ne 1$$ và $$n \in \mathbb{N}^*$$, chứng minh $$\frac{2}{1 - a^2} + \frac{2}{1 + a^2} + \frac{4}{1 + a^4} + \cdots + \frac{2^n}{1 + a^{2^n}} = \frac{2^{n+1}}{1 - a^{2^{n+1}}}$$.
5. Với $$n \in \mathbb{N}^*$$, chứng minh:
   a) $$1 < \frac{1}{n + 1} + \frac{1}{n + 2} + \cdots + \frac{1}{3n + 1} < 2$$;
   b) $$\frac{1 \cdot 3 \cdot 5 \cdots (2n - 1)}{2 \cdot 4 \cdot 6 \cdots (2n)} < \frac{1}{\sqrt{2n + 1}}$$.
6. Cho đa giác có $$n$$ ($$n \ge 4$$) cạnh. Gọi tổng số đường chéo của đa giác đó là $$T_n$$. Chứng minh rằng $$T_n = \frac{n(n - 3)}{2}$$.
7. Cho $$a, b \ge 0$$ và $$n$$ là số nguyên dương. Chứng minh rằng $$\frac{a^n + b^n}{2} \ge \left(\frac{a + b}{2}\right)^n$$.
8. Cho $$n \in \mathbb{N}^*$$, $$a > -1$$. Chứng minh rằng $$(1 + a)^n \ge 1 + na$$ (BĐT Bernoulli).
9. Chứng minh rằng:
   a) $$2^{n+1} \ge n + 2$$, với $$n \in \mathbb{N}$$;
   b) $$n^n > (n + 1)^{n-1}$$, với $$n \in \mathbb{N}, n \ge 2$$;
   c) $$1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} > \frac{2n}{n + 1}$$, với $$n \in \mathbb{N}, n \ge 2$$.
10. Giả sử năm đầu tiên, một người gửi vào ngân hàng $$A$$ (đồng) với lãi suất $$r\%/\text{năm}$$. Hết năm đầu tiên, người đó không rút tiền ra và gửi thêm $$A$$ (đồng) nữa, cứ tiếp tục như vậy cho những năm sau. Chứng minh số tiền cả vốn lẫn lãi sau $$n$$ năm là:

$$T_n = \frac{A(100 + r)}{r}\left[\left(1 + \frac{r}{100}\right)^n - 1\right] \quad \text{(đồng)},$$

nếu trong khoảng thời gian này lãi suất không thay đổi.
11. Một người gửi số tiền $$A$$ (đồng) vào ngân hàng chia mỗi năm thành $$m$$ kì hạn với lãi suất $$r\%/\text{năm}$$ (lãi nhập vốn sau mỗi kì hạn). Chứng minh số tiền nhận được sau $$n$$ năm là $$T_n = A\left(1 + \frac{r}{100m}\right)^{mn}$$ (đồng).
12. Kí hiệu $$p_k$$ là số nguyên tố thứ $$k$$. Chứng minh rằng với mỗi số nguyên dương $$n$$, phương trình $$2nx^2 + 9n(p_{n+1} + p_{n+2})x + 1945n^3 = 2001x^3$$ luôn có nghiệm dương không nhỏ hơn $$n$$.
