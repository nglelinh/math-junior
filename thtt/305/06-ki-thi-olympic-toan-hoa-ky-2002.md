---
layout: thtt_article
title: "Kì thi Olympic Toán Hoa Kỳ 2002"
slug: "06-ki-thi-olympic-toan-hoa-ky-2002"
section: "Nhìn ra thế giới"
author: "Nguyễn Sinh Nguyên (GV THPT chuyên Lê Quý Đôn, Đà Nẵng) giới thiệu"
issue: 305
month: "11"
year: 2002
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/305/06-ki-thi-olympic-toan-hoa-ky-2002/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/photos/banner-nhin-ra-the-gioi.webp' | relative_url }}" alt="Chuyên mục Nhìn ra thế giới">
</figure>

## Bài 1

*Gọi $S$ là một tập hợp gồm $2002$ phần tử, và gọi $N$ là một số nguyên với $0 \le N \le 2^{2002}$. Chứng minh rằng có thể tô màu mọi tập hợp con của $S$ bằng màu xanh hoặc đỏ thỏa mãn các điều kiện sau:*
- *(a) hợp của hai tập con đỏ bất kì là đỏ;*
- *(b) hợp của hai tập con xanh bất kì là xanh;*
- *(c) có đúng $N$ tập con đỏ.*

*Kết quả đúng cả khi $2002$ được thay bởi số tự nhiên $n$ bất kì.*

**Lời giải.** Ta chứng minh bằng quy nạp rằng điều này thực hiện được với tập $S_n = \{1, 2, 3, \dots, n\}$ và mọi số nguyên $N$ thỏa $0 \le N \le 2^n$. Kí hiệu $\mathscr{C}(S)$ là tập tất cả các tập con của $S$. Trường hợp $n = 1$ là tầm thường. Giả định rằng cách tô màu như trên đúng với tập $S_n = \{1, 2, \dots, n\}$ và số nguyên $N_n$ mà $0 \le N_n \le 2^n$. Ta chứng minh tồn tại cách tô màu cho tập $S_{n+1} = \{1, 2, \dots, n, n + 1\}$ và số nguyên $N_{n+1}$ mà $0 \le N_{n+1} \le 2^{n+1}$. Xét hai trường hợp:

- **(i)** $0 \le N_{n+1} \le 2^n$. Áp dụng giả thiết quy nạp vào $S_n$ với $N_n = N_{n+1}$, ta được cách tô màu $\mathscr{C}(S_n)$ thỏa mãn (a), (b), (c). Tô màu xanh cho tất cả các tập con còn lại của $S_{n+1}$ (những tập con chứa phần tử $n + 1$), ta thu được cách tô màu $\mathscr{C}(S_{n+1})$ thỏa mãn (a), (b), (c).
- **(ii)** $2^n + 1 \le N_{n+1} \le 2^{n+1}$. Áp dụng giả thiết quy nạp vào $S_n$ với $N_n = 2^{n+1} - N_{n+1}$, ta được cách tô màu $\mathscr{C}(S_n)$ thỏa mãn (a), (b), (c). Tô màu xanh cho mọi tập con chứa phần tử $n + 1$ của $S_{n+1}$. Sau cùng, đổi màu toàn bộ các tập con: tập nào màu xanh đổi thành đỏ, tập nào màu đỏ đổi thành xanh. Dễ thấy cách tô màu $\mathscr{C}(S_{n+1})$ nhận được thỏa mãn cả ba điều kiện (a), (b), (c).

## Bài 2

*Cho $ABC$ là tam giác thỏa mãn điều kiện*
$$\left(\cot\frac{A}{2}\right)^2 + \left(2\cot\frac{B}{2}\right)^2 + \left(3\cot\frac{C}{2}\right)^2 = \left(\frac{6s}{7r}\right)^2 \qquad (1)$$
*trong đó $s$ và $r$ lần lượt là nửa chu vi và bán kính đường tròn nội tiếp của tam giác.*

*Chứng minh rằng tam giác $ABC$ đồng dạng với một tam giác $T$ có các cạnh đều là số nguyên dương không có ước chung và xác định các số nguyên này.*

**Lời giải.** Đặt $u = \cot\dfrac{A}{2}$, $v = \cot\dfrac{B}{2}$, $w = \cot\dfrac{C}{2}$; $BC = a$, $AC = b$, $AB = c$.

Gọi $D$ là tiếp điểm của đường tròn nội tiếp $\triangle ABC$ với cạnh $AB$. Thế thì $DI = r$ và $AD = s - a$ ($I$ là tâm đường tròn nội tiếp $\triangle ABC$). Như thế $u = \dfrac{AD}{DI} = \dfrac{s - a}{r}$.

Tương tự, $v = \dfrac{s - b}{r}$ và $w = \dfrac{s - c}{r}$. Ta có:
$$\frac{s}{r} = \frac{(s - a) + (s - b) + (s - c)}{r} = u + v + w.$$

Hệ thức $(1)$ có dạng:
$$49(u^2 + 4v^2 + 9w^2) = 36(u + v + w)^2 \qquad (2).$$

Khai triển và rút gọn hệ thức trên được:
$$13u^2 + 160v^2 + 405w^2 - 72(uv + vw + wu) = 0,$$
hay
$$(3u - 12v)^2 + (4v - 9w)^2 + (18w - 2u)^2 = 0 \implies u : v : w = 36 : 9 : 4.$$
*(Điều này cũng nhận được khi dùng BĐT Bu-nhi-a-cốp-xki kết hợp với $(2)$: $(6^2 + 3^2 + 2^2)[u^2 + (2v)^2 + (3w)^2] \ge (6u + 3 \cdot 2v + 2 \cdot 3w)^2$.)*

Suy ra:
$$\frac{s - a}{36} = \frac{s - b}{9} = \frac{s - c}{4} = \frac{2s - b - c}{9 + 4} = \frac{2s - c - a}{4 + 36} = \frac{2s - a - b}{36 + 9} = \frac{a}{13} = \frac{b}{40} = \frac{c}{45}.$$

Từ đó tam giác $ABC$ đồng dạng với tam giác có độ dài các cạnh là $13, 40, 45$.

*(Kì sau đăng tiếp)*
