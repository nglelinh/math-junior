---
layout: thtt_article
title: "Xây dựng công thức tính tổng các số tự nhiên bằng đa thức"
slug: "01-xay-dung-cong-thuc-tinh-tong-cac-so-tu-nhien-bang-da-thuc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Lê Quang Trung (Bạc Liêu)"
issue: 245
month: "11"
year: 1997
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/245/01-xay-dung-cong-thuc-tinh-tong-cac-so-tu-nhien-bang-da-thuc/
---

Giả sử $f(x)$ là một đa thức có bậc $n$. Xét đẳng thức:
$$f(x) - f(x - 1) = g(x) \qquad (1)$$

Ta nhận thấy $g(x)$ là đa thức có bậc $(n - 1)$ và khi thay $x$ lần lượt bằng $1, 2, 3, \dots, n$ rồi cộng lại ta được tổng:
$$g(1) + g(2) + \dots + g(n) = f(n) - f(0).$$

Do đó xuất phát từ yêu cầu tính tổng $n$ số tự nhiên nào đó ta sẽ chọn được $g(x)$ và dẫn đến bài toán: *"xác định đa thức $f(x)$ thỏa mãn $f(x) - f(x - 1) = g(x)$"*. Sau đây xin nêu một vài ví dụ minh họa.

## Ví dụ 1

**Đề bài.** Tính tổng $S = 1 + 2 + 3 + \dots + n$.

Từ tổng trên ta chọn $g(x) = x$ và $f(x)$ là đa thức bậc $2$. Do đó ta xét bài toán: *"Tìm đa thức bậc hai $f(x)$ biết $f(x) - f(x - 1) = x$"*.

**Giải.** Giả sử $f(x) = ax^2 + bx + c$ ($a \neq 0$). Khi đó:
$$(1) \iff 2ax - a + b = x$$
suy ra $a = \dfrac{1}{2}$, $b = \dfrac{1}{2}$, $c$ tùy ý.

Vậy $f(x) = \dfrac{1}{2}x^2 + \dfrac{1}{2}x + c$.

Thay $x$ lần lượt bằng $1, 2, 3, \dots, n$ ta có:
$$S = 1 + 2 + 3 + \dots + n = f(n) - f(0) = \frac{n(n + 1)}{2}.$$

## Ví dụ 2

**Đề bài.** Tính tổng $S = 1 + 3 + 5 + \dots + (2n - 1)$.

Ta chọn $g(x) = 2x - 1$ và xét bài toán: *"Tìm đa thức bậc hai $f(x)$ biết $f(x) - f(x - 1) = 2x - 1$"*.

**Giải.** Giả sử $f(x) = ax^2 + bx + c$ ($a \neq 0$). Khi đó:
$$(1) \iff 2ax - a + b = 2x - 1$$
suy ra $a = 1$, $b = 0$, $c$ tùy ý. Vậy $f(x) = x^2 + c$.

Thay $x$ lần lượt bằng $1, 2, 3, \dots, n$ ta có:
$$S = 1 + 3 + 5 + \dots + (2n - 1) = f(n) - f(0) = n^2.$$

## Ví dụ 3

**Đề bài.** Tính tổng $S = 1^2 + 3^2 + 5^2 + \dots + (2n - 1)^2$.

Từ tổng trên ta chọn $g(x) = (2x - 1)^2 = 4x^2 - 4x + 1$ và xét bài toán: *"Tìm đa thức bậc ba $f(x)$ biết $f(x) - f(x - 1) = 4x^2 - 4x + 1$"*.

**Giải.** Giả sử $f(x) = ax^3 + bx^2 + cx + d$ ($a \neq 0$). Khi đó:
$$(1) \iff 3ax^2 - (3a - 2b)x - b + c + a = 4x^2 - 4x + 1$$
$$\iff \begin{cases} 3a = 4 \\ 3a - 2b = 4 \\ a + c - b = 1 \end{cases} \iff \begin{cases} a = \dfrac{4}{3} \\ b = 0 \\ c = -\dfrac{1}{3} \end{cases}$$

Vậy $f(x) = \dfrac{4}{3}x^3 - \dfrac{1}{3}x + d$.

Lần lượt thay $x$ bằng $1, 2, 3, \dots, n$ ta được:
$$S = 1^2 + 3^2 + \dots + (2n - 1)^2 = f(n) - f(0) = \frac{4n^3 - n}{3}.$$

## Ví dụ 4

**Đề bài.** Tính tổng $S = 1^3 + 2^3 + 3^3 + \dots + n^3$.

Ta chọn $g(x) = x^3$ và xét bài toán: *"Tìm đa thức bậc bốn $f(x)$ biết $f(x) - f(x - 1) = x^3$"*.

**Giải.** Giả sử $f(x) = ax^4 + bx^3 + cx^2 + dx + e$ ($a \neq 0$).

Khi đó:
$$(1) \iff 4ax^3 + (3b - 6a)x^2 + (4a - 3b + 2c)x + b - a - c + d = x^3.$$
*(Lưu ý: bản in gốc có sơ suất in nhầm hệ số $2a$ thay cho $2c$ và thiếu $-c$ ở hạng tử tự do; hệ phương trình đúng cho ra nghiệm như sau)*:

Giải ra ta được:
$$a = \frac{1}{4}, \quad b = \frac{1}{2}, \quad c = \frac{1}{4}, \quad d = 0, \quad e \text{ tùy ý}$$
và
$$f(x) = \frac{1}{4}x^4 + \frac{1}{2}x^3 + \frac{1}{4}x^2 + e.$$

Thay $x$ lần lượt bằng $1, 2, 3, \dots, n$ ta có:
$$S = 1^3 + 2^3 + 3^3 + \dots + n^3 = \frac{1}{4}n^4 + \frac{1}{2}n^3 + \frac{1}{4}n^2 = \left[\frac{n(n + 1)}{2}\right]^2.$$

## Bài tập tự luyện

Qua 4 thí dụ trên, chắc các bạn đã nhận ra cách chọn $g(x)$ và từ đó tìm được $f(n)$ thỏa mãn mục đích của phương pháp này.

Bây giờ các bạn hãy thử tính hai tổng sau đây nhé!
1. $S_1 = 2 + 4 + 6 + \dots + 2n$.
2. $S_2 = 1^2 + 2^2 + 3^2 + \dots + n^2$.
