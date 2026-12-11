---
layout: thtt_article
title: "Vài phương pháp giải phương trình hàm (Tiếp theo)"
slug: "03-vai-phuong-phap-giai-phuong-trinh-ham-tiep"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Thị Nga (GV THPT DL Nguyễn Trường Tộ, Vinh, Nghệ An)"
issue: 297
month: "03"
year: 2002
magazine_pages: "4, tiếp tr. 5"
pages: "4–5"
lang: vi
permalink: /thtt/297/03-vai-phuong-phap-giai-phuong-trinh-ham-tiep/
---

*Trong THTT số 296 tháng 2/2002 đã nêu $2$ phương pháp giải phương trình hàm (PTH), bài này giới thiệu tiếp các phương pháp khác.*

## 3. Phương pháp xác định nghiệm duy nhất

Cũng giống như cách giải phương trình thông thường, khi giải PTH ta có thể đoán nhận các nghiệm của PTH và chứng minh rằng ngoài các nghiệm đó ra PTH không có nghiệm nào khác. Thông thường ta hay thử các hàm số đặc biệt: hàm hằng, hàm đồng nhất, hàm tuyến tính, ... để xem chúng có phải là nghiệm của PTH hay không.

**Ví dụ 4.** *Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn*
$$f(x^2 + f(y)) = y + (f(x))^2 \qquad (1)$$
*với mọi số thực $x, y$.*
*(Đề thi toán quốc tế 1992)*

**Giải.** Dễ thấy $f(x) = x$ là nghiệm của PTH $(1)$. Ta sẽ chứng minh đó là nghiệm duy nhất của $(1)$. Đặt $a = f(0)$. Thay lần lượt $x = 0$ rồi $y = 0$ vào $(1)$ ta được
$$f(f(y)) = y + a^2 \quad \text{với mọi } y \in \mathbb{R} \qquad (2)$$
$$f(x^2 + a) = [f(x)]^2 \quad \text{với mọi } x \in \mathbb{R} \qquad (3)$$
Thay $y = 0$ vào $(2)$ được $f(a) = a^2$ $(4)$.

Từ $(3)$ và $(4)$ có:
$$a^2 + f(x^2 + a) = f(a) + [f(x)]^2 \implies f\big(a^2 + f(x^2 + a)\big) = f\big(f(a) + [f(x)]^2\big). \qquad (5)$$
Sử dụng $(1)$, $(4)$ có:
$$f\big(a^2 + f(x^2 + a)\big) = x^2 + a + \big(f[f(a)]\big)^2 = x^2 + a + a^4.$$
Sử dụng $(1)$, $(2)$ có:
$$f\big([f(x)]^2 + f(a)\big) = a + \big(f[f(x)]\big)^2 = a + (x + a^2)^2.$$
Thay các kết quả biến đổi này vào $(5)$ được
$$x^2 + a + a^4 = a + (x + a^2)^2 \implies a = 0.$$
Vậy $f(0) = 0$.

Thay $a = 0$ vào $(2)$ được $f(f(y)) = y$, hay là $z = f(y)$ thì $y = f(z)$ với mọi $y, z \in \mathbb{R}$ $(6)$.
Từ $(3)$ có $f(x^2) = [f(x)]^2$ với mọi $x \in \mathbb{R}$ $(7)$.

Từ $(7)$ suy ra nếu $x = t^2 \ge 0$ thì $f(x) \ge 0$.
Nếu $f(x) = 0$ thì theo $(1)$, $(7)$ có:
$$x = x + [f(x)]^2 = f(x^2 + f(x)) = f(x^2) = [f(x)]^2 = 0.$$
Vậy $x = 0 \iff f(x) = 0$, và nếu $x > 0$ thì $f(x) > 0$ $(8)$.

Với $x > 0$ bất kì đặt $x = t^2$, từ $(6), (1), (7)$ có:
$$f(x + y) = f(t^2 + f(z)) = z + [f(t)]^2 = f(y) + f(t^2) = f(x) + f(y) \quad \text{với mọi } y \in \mathbb{R} \text{ và } x > 0. \qquad (9)$$
Đặt $y = -x$ thì $0 = f(0) = f(x + (-x)) = f(x) + f(-x) \implies f(-x) = -f(x)$ với $x$ bất kì.

Giả sử $f(x) = x + u$ với bất kì $x \in \mathbb{R}$. Xét các trường hợp sau:
- Nếu $u > 0$ thì theo $(6), (8), (9)$ có:
$$x = f(f(x)) = f(x + u) = f(x) + f(u) = x + u + f(u),$$
dẫn đến mâu thuẫn vì $u > 0, f(u) > 0$ theo $(8)$.
- Nếu $u < 0$ thì $-u > 0$ nên:
$$x = f(f(x)) = f(x + u) = -f(-x - u) = -\big(f(-x) + f(-u)\big) = f(x) - f(-u) = x + u - f(-u),$$
dẫn đến mâu thuẫn vì $u < 0$ và $-f(-u) < 0$.
- Vậy chỉ xảy ra $f(x) = x$ với mọi $x \in \mathbb{R}$ (đpcm).

## 4. Phương pháp điểm bất động

Ta có thể đưa vào ẩn phụ $u = h(f(x))$ để chuyển PTH về tìm $u$ thỏa mãn phương trình $g(u) = u$, tức là tìm điểm bất động của hàm $g(u)$. Khi xác định được $u$ ta sẽ tìm được nghiệm của PTH đã cho.

**Ví dụ 5.** *Cho $S = \{x \mid x \in \mathbb{R}, x > -1\}$. Tìm tất cả các hàm số $f : S \to S$ thỏa mãn $2$ điều kiện:*
1) $f\big(x + f(y) + xf(y)\big) = y + f(x) + yf(x)$ *với mọi $x, y \in S$;*
2) $\dfrac{f(x)}{x}$ *là hàm tăng với $-1 < x < 0$ và $0 < x$.*
*(Đề thi toán quốc tế 1994)*

**Giải.** Thay $y = x$ vào điều kiện $(1)$ ta có
$$f\big(x + (1 + x)f(x)\big) = x + (1 + x)f(x) \quad \text{với mọi } x \in S. \qquad (10)$$
Đặt $u = x + (1 + x)f(x)$ $(11)$ thì $f(u) = u$ với mỗi $u$ có dạng $(11)$. Thay $x = u$ vào $(10)$ ta có $f(u^2 + 2u) = u^2 + 2u$.
- Nếu $-1 < u < 0$ thì cũng có $-1 < u^2 + 2u < 0$, mà theo điều kiện $(2)$ thì chỉ có $1$ điểm bất động trong $(-1, 0)$ nên $u^2 + 2u = u \implies u = 0$ hoặc $u = -1$, điều này không xảy ra.
- Nếu $u > 0$ thì $u^2 + 2u > 0$. Lập luận như trên, điều này cũng không xảy ra.
- Vậy $u = 0$ là điểm bất động duy nhất thuộc $S$ của hàm $f$, nghĩa là $x + (1 + x)f(x) = 0 \implies f(x) = \dfrac{-x}{x + 1}$.

Thử lại ta thấy hàm này thỏa mãn các điều kiện $(1), (2)$.

## Bài tập

Ứng dụng các phương pháp trên có thể giải các phương trình hàm sau đây:

**Bài 1.** Giải các PTH:
a) $f(x) - 2f\!\left(\dfrac{x - 1}{x + 1}\right) = x$ với $x \ne 0, -1, +1$.
b) $2f(2x) = f(x) + x$, trong đó $f$ liên tục trên $\mathbb{R}$.

**Bài 2.** Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn:
1) $f(x + y) = f(x) + f(y)$, $\forall x, y \in \mathbb{R}$;
2) $f(1) = 1$;
3) $f\!\left(\dfrac{1}{x}\right) = \dfrac{f(x)}{x^2}$ với $x \ne 0$.

**Bài 3.** Tìm tất cả các hàm số $f : \mathbb{N} \to \mathbb{N}$ sao cho $f(m + f(n)) = f(f(m)) + f(n)$, $\forall m, n \in \mathbb{N}$.

**Bài 4.** Tìm tất cả các hàm số đơn điệu tăng $f : \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn $f(1) = 1$, $f(2) = 2$, $f(pq) = f(p)f(q)$ với $(p, q) = 1$.
