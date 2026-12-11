---
layout: thtt_article
title: "Tập dượt khai thác các đẳng thức đã biết"
slug: "03-tap-duot-khai-thac-cac-dang-thuc-da-biet"
section: "Dành cho Trung học cơ sở"
author: "Trịnh Khôi (Phòng THPT, Sở GD-ĐT Bắc Ninh)"
issue: 273
month: "03"
year: 2000
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/273/03-tap-duot-khai-thac-cac-dang-thuc-da-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Khi đã được học phép nhân đa thức, bất kì học sinh nào cũng có thể thực hiện phép tính để rút ra hằng đẳng thức:
$$(a + b + c)^2 = a^2 + b^2 + c^2 + 2ab + 2ac + 2bc \quad (*)$$

Nếu chỉ quan sát đẳng thức $(*)$ trong trạng thái tĩnh thì quả thực ta khó có thể rút ra được một điều gì thú vị ngoài tính cân đối, đẹp mắt của nó. Ta hãy nhìn đẳng thức $(*)$ với trạng thái động xem sao! Trước hết chúng ta hãy chủ động cho các đối tượng $a, b, c$ thay đổi một chút, chẳng hạn ta thay $a, b, c$ bởi $\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}$, theo đẳng thức $(*)$ ta có:
$$\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + \frac{2}{ab} + \frac{2}{ac} + \frac{2}{bc}$$
hay
$$\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + \frac{2(a + b + c)}{abc}. \quad (**)$$

Trong $(**)$ cho $a + b + c = 0$, được
$$\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}.$$

Rõ ràng ta có một kết quả thú vị: Với $abc \ne 0$, $a + b + c = 0$ thì:
$$\sqrt{\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}} = \left|\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right|. \quad (1)$$

Như vậy, chỉ cần thay đổi một chút các dữ kiện, ta đã thu được một kết quả rất đẹp. Nhưng nếu ta dừng lại ở đây thì sẽ không thấy hết được tầm ứng dụng của kết quả mới. Chúng ta thử cùng xem vai trò của đẳng thức $(1)$ qua một loạt các bài toán ở những dạng khác nhau dưới đây.

## Bài 1

Chứng minh các đẳng thức sau:

a) $\sqrt{\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{(a + b)^2}} = \left|\dfrac{1}{a} + \dfrac{1}{b} - \dfrac{1}{a + b}\right| \quad (2)$

b) $\sqrt{a^2 + b^2 + \dfrac{a^2 b^2}{(a + b)^2}} = \left|a + b - \dfrac{ab}{a + b}\right| \quad (3)$

**Hướng dẫn:**
- Để chứng minh đẳng thức $(2)$, ta chỉ cần chú ý rằng $(a + b)^2 = [-(a + b)]^2$ như vậy đẳng thức $(2)$ được suy ra trực tiếp từ $(1)$ khi ta thay $c = -(a + b)$.
- Tương tự $(3)$ được suy ra trực tiếp từ $(1)$ khi ta thay $a, b, c$ bởi bộ 3 số $\dfrac{1}{a}, \dfrac{1}{b}$ và $-\left(\dfrac{1}{a} + \dfrac{1}{b}\right)$.

## Bài 2

Cho $a, b, c$ là các số hữu tỉ đôi một khác nhau. Chứng minh rằng:
$$S = \sqrt{\frac{1}{(a - b)^2} + \frac{1}{(b - c)^2} + \frac{1}{(c - a)^2}}$$
là số hữu tỉ.

**Hướng dẫn:** Chỉ cần để ý $(a - b) + (b - c) + (c - a) = 0$, nên từ $(1)$ ta có:
$$S = \left|\frac{1}{a - b} + \frac{1}{b - c} + \frac{1}{c - a}\right| \in \mathbb{Q}.$$

## Bài 3

Rút gọn biểu thức sau:
$$P = \sqrt{\frac{1}{a^2 + b^2} + \frac{1}{(a + b)^2} + \sqrt{\frac{1}{a^4} + \frac{1}{b^4} + \frac{1}{(a^2 + b^2)^2}}}$$

**Hướng dẫn:** Áp dụng $(2)$ có:
$$\sqrt{\frac{1}{a^4} + \frac{1}{b^4} + \frac{1}{(a^2 + b^2)^2}} = \frac{1}{a^2} + \frac{1}{b^2} - \frac{1}{a^2 + b^2}$$
và do đó (áp dụng $(2)$ một lần nữa), được:
$$P = \sqrt{\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{(a + b)^2}} = \left|\frac{1}{a} + \frac{1}{b} - \frac{1}{a + b}\right|.$$

*(Ghi chú: Bản in gốc ghi dấu trừ ở mẫu cuối $\frac{1}{a-b}$ do lỗi in, chính xác là $\frac{1}{a+b}$.)*

## Bài 4

Xét tổng
$$S_n = \sqrt{1 + \frac{1}{2^2} + \frac{1}{3^2}} + \sqrt{1 + \frac{1}{3^2} + \frac{1}{4^2}} + \dots + \sqrt{1 + \frac{1}{(n - 1)^2} + \frac{1}{n^2}}.$$

a) Tính $S_{2000}$.

b) Chứng minh rằng với mọi $n \ge 3$ thì $S_n$ là số hữu tỉ nhưng $S_n$ không thể là số nguyên.

**Hướng dẫn:** Hãy chú ý $1 + (n - 1) + (-n) = 0$, áp dụng $(1)$ ta có:
$$\sqrt{1 + \frac{1}{(n - 1)^2} + \frac{1}{n^2}} = 1 + \frac{1}{n - 1} - \frac{1}{n}.$$
Từ đó dễ dàng thấy:
$$S_n = \left(1 + \frac{1}{2} - \frac{1}{3}\right) + \left(1 + \frac{1}{3} - \frac{1}{4}\right) + \dots + \left(1 + \frac{1}{n - 1} - \frac{1}{n}\right) = (n - 2) + \frac{1}{2} - \frac{1}{n}.$$
Từ đó giải quyết được a) và b).

## Bài 5

Đặt $S_n = \sqrt{1 + 99\dots 9^2 + 0{,}99\dots 9^2}$ (hạng tử thứ hai trong căn là bình phương của số tự nhiên có $n$ chữ số $9$ còn hạng tử thứ ba trong căn là bình phương của số thập phân có $n$ chữ số $9$ ở sau dấu phẩy).

a) Chứng minh rằng với mọi $n$ nguyên dương thì $S_n$ luôn là số hữu tỉ.

b) Viết $S_{2000}$ dưới dạng số thập phân.

**Hướng dẫn:** Chú ý $99\dots 9 = 10^n - 1$ (vế trái là số tự nhiên có $n$ chữ số $9$),
$$0{,}99\dots 9 = \frac{10^n - 1}{10^n}$$
(vế trái là số thập phân có $n$ chữ số $9$ sau dấu phẩy). Do đó
$$S_n = \sqrt{1 + (10^n - 1)^2 + \left(\frac{10^n - 1}{10^n}\right)^2}.$$
Áp dụng $(3)$ với $a = 1, b = 10^n - 1$, ta thu được $S_n = 10^n - 1 + \dfrac{1}{10^n}$ nên việc giải quyết các câu a) và b) không còn khó khăn.

## Bài 6

Giải các phương trình sau:

a) $\dfrac{1}{(2x - 1)^2} + \dfrac{1}{(3x + 1)^2} = \dfrac{3}{(x + 2)^2}$

b) $x^2 + 6x + 6 + \left(\dfrac{x + 3}{x + 4}\right)^2 = 0$

**Hướng dẫn:** Áp dụng các đẳng thức $(2)$ và $(3)$ để giải các phương trình trên.

Trên đây chúng tôi đã giới thiệu với các bạn một hướng khai thác đẳng thức $(*)$. Kết quả thu được rõ ràng đã giúp chúng ta sáng tạo ra nhiều bài toán mới.

Các bạn hãy tập khai thác hằng đẳng thức khác đang học trong chương trình.
