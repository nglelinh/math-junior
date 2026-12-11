---
layout: thtt_article
title: "Sử dụng định lí Viét để giải một số bài toán về bất đẳng thức"
slug: "01-su-dung-dinh-li-viet-de-giai-mot-so-bai-toan-ve-bat-dang-thuc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đễ"
issue: 204
month: "6"
year: 1994
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/204/01-su-dung-dinh-li-viet-de-giai-mot-so-bai-toan-ve-bat-dang-thuc/
---

Định lí Viét là một định lí quen thuộc, nhưng sử dụng định lí trong những bài toán cụ thể lại là việc không đơn giản. Điều quan trọng hơn cả đó là hãy từ giả thiết của bài toán làm thế nào đó để có được biểu diễn của tổng và tích của hai đại lượng, từ đó dẫn đến một phương trình bậc $2$. Cuối cùng là tính biệt số $\Delta$ của phương trình này và giải bất phương trình $\Delta \ge 0$.

Thật khó có thể nêu lên cách giải tổng quát, vì vậy thông qua các ví dụ, bạn đọc tự rút ra những nhận xét quan trọng để vận dụng khi làm toán.

### Ví dụ 1

*Cho các số thực $x, y, z$ khác không và thỏa mãn điều kiện $x + y + z = xyz$, $x^2 = yz$. Chứng minh rằng $x^2 \ge 3$.*

**Giải:**

Dễ thấy

$$\begin{cases} y + z = x^3 - x \\ yz = x^2 \end{cases}$$

Vậy các số $y, z$ là nghiệm của phương trình:

$$u^2 + (x - x^3)u + x^2 = 0 \qquad (1)$$

Ta có

$$\Delta = x^2\big[(1 - x^2)^2 - 4\big] \qquad (2)$$

Bởi vì $(1)$ có nghiệm nên $\Delta \ge 0$. Do $x \ne 0$ nên từ $(2)$ suy ra

$$(1 - x^2)^2 - 4 \ge 0 \iff (1 - x^2)^2 \ge 4$$

$$\Rightarrow 1 - x^2 \le -2 \quad \text{hoặc} \quad 1 - x^2 \ge 2 \qquad (3)$$

Dễ thấy bất đẳng thức $1 - x^2 \ge 2$ vô nghiệm, do đó ta có

$$1 - x^2 \le -2 \iff x^2 \ge 3 \quad \text{(đpcm)}.$$

---

### Ví dụ 2

*Các số thực $x, y, z$ thỏa mãn điều kiện $x + y + z = 5$ và $yz + xz + xy = 8$. Chứng minh rằng*

$$1 \le x \le \frac{7}{3}, \qquad 1 \le y \le \frac{7}{3}, \qquad 1 \le z \le \frac{7}{3}.$$

**Giải:**

Từ điều kiện bài toán ta có:

$$\begin{cases} y + z = 5 - x \\ yz = 8 - x(5 - x) \end{cases}$$

Dẫn đến $y, z$ là nghiệm của phương trình

$$u^2 + (x - 5)u + x^2 - 5x + 8 = 0 \qquad (1)$$

Ta có $\Delta = (5 - x)^2 - 4(x^2 - 5x + 8)$. Bởi vì $(1)$ có nghiệm nên $\Delta \ge 0$, nghĩa là

$$(5 - x)^2 - 4(x^2 - 5x + 8) \ge 0 \Rightarrow 1 \le x \le \frac{7}{3}.$$

Vai trò của $x, y, z$ như nhau, nên ta cũng có

$$1 \le y \le \frac{7}{3}, \qquad 1 \le z \le \frac{7}{3}.$$

---

### Ví dụ 3

*Giả sử $x_1, x_2$ là nghiệm của phương trình $x^2 + kx + a = 0$ ($a \ne 0$). Tìm tất cả các giá trị của $k$ để có bất đẳng thức*

$$\left(\frac{x_1}{x_2}\right)^3 + \left(\frac{x_2}{x_1}\right)^3 \le 52 \qquad (a, k \text{ là các số thực}).$$

**Giải:**

Ta xét $a$ trong hai trường hợp:

- **Nếu $a < 0$** thì $\Delta = k^2 - 4a > 0$ với mọi $k$. Khi đó phương trình đã cho luôn có $2$ nghiệm khác nhau và khác dấu. Điều đó dẫn đến bất đẳng thức đã cho đúng với mọi giá trị thực của $k$.
- **Nếu $a > 0$:** Ta có $x^3 + y^3 = (x + y)(x^2 - xy + y^2)$. Áp dụng công thức trên ta được:

$$\left(\frac{x_1}{x_2}\right)^3 + \left(\frac{x_2}{x_1}\right)^3 = \left(\frac{x_1}{x_2} + \frac{x_2}{x_1}\right)\left(\left(\frac{x_1}{x_2} + \frac{x_2}{x_1}\right)^2 - 3\right).$$

Nhưng

$$\frac{x_1}{x_2} + \frac{x_2}{x_1} = \frac{x_1^2 + x_2^2}{x_1 x_2} = \frac{(x_1 + x_2)^2 - 2x_1 x_2}{x_1 x_2} = \frac{k^2}{a} - 2 \quad \text{(theo định lí Viét)}.$$

Do đó

$$\left(\frac{x_1}{x_2}\right)^3 + \left(\frac{x_2}{x_1}\right)^3 = \left(\frac{k^2}{a} - 2\right)\left(\left(\frac{k^2}{a} - 2\right)^2 - 3\right) \le 52 \qquad (1)$$

Đặt $\dfrac{k^2}{a} = t$, ta có

$$(t - 2)\big((t - 2)^2 - 3\big) \le 52 \iff (t - 6)(t^2 + 9) \le 0 \qquad (2)$$

Ta thấy $t^2 + 9 > 0$ với mọi $t$, do đó $(2)$ chỉ đúng khi $t - 6 \le 0$ hay

$$\frac{k^2}{a} - 6 \le 0.$$

Do $a > 0$ nên suy ra $k^2 \le 6a$. Bởi vậy có $-\sqrt{6a} \le k \le \sqrt{6a}$.

Vậy:

$$\begin{cases} a < 0 \\ k \text{ là số thực bất kì} \end{cases} \quad \text{hoặc} \quad \begin{cases} a > 0 \\ -\sqrt{6a} \le k \le \sqrt{6a}. \end{cases}$$

*(Lưu ý: Khi $a > 0$, để phương trình có nghiệm thực cần thêm điều kiện $\Delta = k^2 - 4a \ge 0$, tức $2\sqrt{a} \le |k| \le \sqrt{6a}$.)*

---

### Ví dụ 4

*Giả sử $x_1$ và $x_2$ là nghiệm của phương trình*

$$x^2 + 2kx + 4 = 0.$$

*Tìm tất cả giá trị của $k$ sao cho có bất đẳng thức:*

$$\left(\frac{x_1}{x_2}\right)^2 + \left(\frac{x_2}{x_1}\right)^2 \ge 3.$$

**Giải:**

Dễ thấy $x_1 \ne 0$, $x_2 \ne 0$. Ta có:

$$\left(\frac{x_1}{x_2}\right)^2 + 2\left(\frac{x_1}{x_2}\right)\left(\frac{x_2}{x_1}\right) + \left(\frac{x_2}{x_1}\right)^2 \ge 3 + 2$$

$$\iff \left(\frac{x_1}{x_2} + \frac{x_2}{x_1}\right)^2 \ge 5 \iff \left|\frac{x_1}{x_2} + \frac{x_2}{x_1}\right| \ge \sqrt{5} \qquad (1)$$

Mặt khác

$$\frac{x_1}{x_2} + \frac{x_2}{x_1} = \frac{x_1^2 + x_2^2}{x_1 x_2} = \frac{x_1^2 + x_2^2}{4} > 0 \quad \text{(theo định lí Viét)} \qquad (2)$$

Từ $(1)$ và $(2)$ ta có

$$\frac{x_1}{x_2} + \frac{x_2}{x_1} \ge \sqrt{5} \iff \frac{(x_1 + x_2)^2}{x_1 x_2} - 2 \ge \sqrt{5}.$$

Một lần nữa áp dụng định lí Viét ta có:

$$\frac{(-2k)^2}{4} - 2 \ge \sqrt{5} \iff k^2 - 2 \ge \sqrt{5} \iff |k| \ge \sqrt{\sqrt{5} + 2}.$$

**Nhận xét:** Hai ví dụ trên thuộc loại bài toán tìm kiếm giá trị của tham số. Cách tìm kiếm này dựa trên các phép biến đổi tương đương và phương trình bậc hai cho trước có chứa tham số được khai thác nhờ sử dụng định lí Viét.
