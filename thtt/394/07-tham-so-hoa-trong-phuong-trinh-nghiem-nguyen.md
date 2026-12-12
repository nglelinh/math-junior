---
layout: thtt_article
title: "Tham số hóa trong phương trình nghiệm nguyên"
slug: "07-tham-so-hoa-trong-phuong-trinh-nghiem-nguyen"
section: "Phương pháp giải toán"
author: "Cao Minh Quang (GV Trường THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 394
month: "04"
year: 2010
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/394/07-tham-so-hoa-trong-phuong-trinh-nghiem-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/photos/header-ppgt.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Phương trình nghiệm nguyên là dạng toán khó trong Số học. Có nhiều phương pháp để giải bài toán dạng này, như phương pháp sử dụng các tính chất số học; phương pháp lựa chọn modulo; phương pháp cực hạn; phương pháp xuống thang; phương pháp miền giá trị... Sau đây chúng tôi xin giới thiệu phương pháp tham số hóa trong giải phương trình nghiệm nguyên có hai ẩn số.

### I. Phương trình nghiệm nguyên bậc hai với hai ẩn số

Để giải PT dạng này chúng ta thường sử dụng phương pháp miền giá trị. Ý tưởng chính của phương pháp này là xét phương trình bậc hai theo một ẩn nào đó, ẩn còn lại là tham số. Sau đó tìm điều kiện của tham số để PT bậc hai có nghiệm. Từ đây thiết lập được bất đẳng thức để chặn giá trị của tham số và liệt kê nghiệm (nếu có).

**★ Thí dụ 1.** *Tìm nghiệm nguyên của phương trình $x^2 + 2y^2 - 2xy + 3x - 3y + 2 = 0$.*

**Lời giải.** PT được biến đổi về dạng $x^2 + (3 - 2y)x + 2y^2 - 3y + 2 = 0 \quad (1)$. Coi phương trình trên là PT bậc hai ẩn $x$. Điều kiện để PT $(1)$ có nghiệm là

$$\Delta \ge 0 \Leftrightarrow (3 - 2y)^2 - 4(2y^2 - 3y + 2) \ge 0 \Leftrightarrow 4y^2 - 1 \le 0 \Leftrightarrow -\frac{1}{2} \le y \le \frac{1}{2}.$$

Do $y \in \mathbb{Z}$ nên suy ra $y = 0$. Với $y = 0$ ta có PT $x^2 + 3x + 2 = 0 \Leftrightarrow x = -1$ hoặc $x = -2$. Vậy PT có hai nghiệm nguyên $(x; y)$ là $(-1; 0), (-2; 0)$. $\square$

**★ Thí dụ 2.** *Tìm nghiệm nguyên của phương trình $x^3 + y^3 = (x + y)^2$.*

**Lời giải.** PT đã cho tương đương với $(x+y)(x^2 - (y+1)x + y^2 - y) = 0$.
- Nếu $x + y = 0$ thì nghiệm của PT là $(n; -n)$, trong đó $n$ là một số nguyên.
- Nếu $x + y \ne 0$ thì $x^2 - (y+1)x + y^2 - y = 0 \quad (2)$. Điều kiện để PT $(2)$ có nghiệm là $(y+1)^2 - 4(y^2-y) \ge 0 \Leftrightarrow 3y^2 - 6y - 1 \le 0 \Leftrightarrow 1 - \dfrac{2}{\sqrt{3}} \le y \le 1 + \dfrac{2}{\sqrt{3}}$. Vì $y \in \mathbb{Z}$ nên $y \in \{0; 1; 2\}$.
  - Khi $y = 0$ thì $x = 0$ hoặc $x = 1$;
  - Khi $y = 1$ thì $x = 0$ hoặc $x = 2$;
  - Khi $y = 2$ thì $x = 1$ hoặc $x = 2$.

Vậy PT có các nghiệm nguyên $(x; y)$ là $(1; 0), (0; 1), (2; 1), (1; 2), (2; 2)$ và $(n; -n)$, trong đó $n$ là một số nguyên. $\square$

**★ Thí dụ 3.** *Tìm nghiệm nguyên của phương trình $2x^6 + y^2 - 2x^3y = 320$.*

**Lời giải.** PT đã cho được viết lại dưới dạng $y^2 - 2x^3y + 2x^6 - 320 = 0 \quad (3)$. Xét PT bậc hai theo ẩn $y$. Điều kiện để PT $(3)$ có nghiệm là

$$\Delta' \ge 0 \Leftrightarrow x^6 - 2x^6 + 320 \ge 0 \Leftrightarrow x^6 \le 320 \Leftrightarrow -\sqrt{320} \le x^3 \le \sqrt{320}.$$

Vì $x$ là số nguyên nên phải có $x^3 \in \{-8; -1; 0; 1; 8\}$ hay $x \in \{-2; -1; 0; 1; 2\}$.
- Với $x = -2$ thì $(y+8)^2 = 256 \Leftrightarrow y = 8$ hoặc $y = -24$.
- Với $x = \pm 1$ thì $(y \pm 1)^2 = 319$ (PT không có nghiệm nguyên).
- Với $x = 0$ thì $y^2 = 320$ (PT không có nghiệm nguyên).
- Với $x = 2$ thì $(y-8)^2 = 256 \Leftrightarrow y = 24$ hoặc $y = -8$.

Vậy PT có các nghiệm nguyên $(x; y)$ là $(-2; 8), (-2; -24), (2; 24), (2; -8)$. $\square$

### II. Phương trình nghiệm nguyên bậc ba với hai ẩn số

Để giải PT dạng này, nếu thấy hệ số của hai ẩn, chẳng hạn $x^3$ và $y^3$ đối nhau thì ta có thể tham số hóa chúng bằng cách đặt $x = y + d$ hoặc $y = x + d \; (d \in \mathbb{Z})$ để đưa PT về dạng bậc hai theo một ẩn $x$ hoặc $y$. Nếu hệ số của $x^3$ và $y^3$ bằng nhau thì ta đặt $z = -y$ rồi đưa về dạng trên. Từ đây ta thiết lập điều kiện có nghiệm để tìm $d$.

**★ Thí dụ 4.** *(Tập huấn đội tuyển Singapore 2003).* *Tìm nghiệm nguyên của phương trình $x^3 + 27xy + 2009 = y^3$.*

**Lời giải.** Đặt $y = x + d, \; d \in \mathbb{Z}$. PT đã cho trở thành

$$(27 - 3d)x^2 + (27d - 3d^2)x - d^3 + 2009 = 0 \qquad (4)$$

- Nếu $d = 9$ thì PT $(4)$ trở thành $1280 = 0$ (vô lí).
- Với $d \ne 9$, điều kiện để PT $(4)$ có nghiệm là

$$(27d - 3d^2)^2 - 4(27 - 3d)(-d^3 + 2009) \ge 0 \Leftrightarrow -3(d - 14)(d - 9)(d^2 + 41d + 574) \ge 0$$

hay $9 < d \le 14$ (vì $d^2 + 41d + 574 > 0$ với mọi $d$). Do đó $d \in \{10; 11; 12; 13; 14\}$. Kiểm tra trực tiếp, ta nhận thấy PT chỉ có nghiệm nguyên khi $d = 14$, khi đó $x = -7, y = 7$, các trường hợp còn lại PT không có nghiệm nguyên. Vậy PT đã cho có nghiệm nguyên duy nhất $(x; y)$ là $(-7; 7)$. $\square$

**★ Thí dụ 5.** *(Bulgari 2004).* *Tìm nghiệm nguyên của phương trình $x^3 + 10x - 1 = y^3 + 6y^2$.*

**Lời giải.** Đặt $x = y + d \; (d \in \mathbb{Z})$. Khi đó PT ban đầu trở thành

$$(3d - 6)y^2 + (3d^2 + 10)y + d^3 + 10d - 1 = 0 \qquad (5)$$

Nếu $d = 2$ thì PT $(5)$ trở thành $22y + 27 = 0$ (không có nghiệm nguyên).

Với $d \ne 2$, điều kiện để PT $(5)$ có nghiệm là $\Delta = -3d^4 + 24d^3 - 60d^2 + 252d + 76 \ge 0$.
- Nếu $d \le -1$ thì $\Delta = -3d^2(d^2 - 8d + 20) + 252d + 76 < 0$.
- Nếu $d \ge 8$ thì $\Delta = 3d^3(8 - d) + 2(38 - d^2) + 2d(126 - 29d) < 0$.

Do đó $-1 < d < 8$. Vì $x^3 - y^3 = 6y^2 - 10x + 1$ nên $d$ là một số lẻ, suy ra $d \in \{1; 3; 5; 7\}$. Kiểm tra trực tiếp, ta nhận thấy với $d = 1, d = 5$ thì $\Delta$ là một số chính phương. Cụ thể khi $d = 1$ thì $\Delta = 289 = 17^2$, suy ra $y = 5, x = 6$; khi $d = 5$ thì $\Delta = 961 = 31^2$, suy ra $y = -3, x = 2$. Vậy PT có nghiệm $(x; y)$ nguyên là $(6; 5), (2; -3)$. $\square$

**★ Thí dụ 6.** *(Nga 1981).* *Tìm nghiệm nguyên dương của phương trình $x^3 - y^3 = xy + 61$.*

**Lời giải.** Ta nhận thấy $x > y$. Đặt $x = y + d, \; d \in \mathbb{N}^*$. Khi đó ta có PT

$$(y + d)^3 - y^3 - (y + d)y - 61 = 0 \Leftrightarrow (3d - 1)y^2 + (3d^2 - d)y + d^3 - 61 = 0 \qquad (6)$$

Chú ý rằng với mọi $d \in \mathbb{Z}$ thì $3d - 1 \ne 0$. Do đó PT $(6)$ có nghiệm khi và chỉ khi $\Delta \ge 0$, hay

$$(3d^2 - d)^2 - 4(3d - 1)(d^3 - 61) \ge 0 \Leftrightarrow 3d^4 + 2d^3 - d^2 - 732d + 244 \le 0 \Leftrightarrow (3d - 1)(d^3 + d^2 - 244) \le 0.$$

Nếu $d \ge 6$ thì $(3d-1)(d^3+d^2-244) \ge (3\cdot 6 - 1)(6^3+6^2-244) = 136 > 0$. Do đó để PT $(6)$ có nghiệm thì $1 \le d \le 5$. Kiểm tra trực tiếp ta thấy PT chỉ có nghiệm nguyên khi $d = 1$. Khi đó $y = 5$, suy ra $x = 6$, các trường hợp còn lại PT không có nghiệm nguyên. Vậy PT đã cho có nghiệm nguyên dương $(x; y)$ duy nhất là $(6; 5)$.

*Nhận xét.* Trong trường hợp tìm nghiệm nguyên của PT trên, nếu $d \le -1$ thì $\Delta = -(3d-1)(d^2(d+1)-244)$ cho $d \le -1$ vô nghiệm, còn $0 \le d \le 5$ ngoài nghiệm $(6; 5)$ còn cho thêm nghiệm $(-5; -6)$. $\square$

**★ Thí dụ 7.** *Tìm nghiệm nguyên của phương trình $x^3 - x^2 - 2xy = y^3 + y^2 + 100$.*

**Lời giải.** Đặt $x = y + d, \; d \in \mathbb{Z}$. Khi đó ta có PT

$$(3d - 4)y^2 + (3d^2 - 4d)y + d^3 - d^2 - 100 = 0 \qquad (7)$$

Với mọi $d \in \mathbb{Z}$ thì $3d - 4 \ne 0$. Do đó điều kiện để PT $(7)$ có nghiệm là

$$(3d^2 - 4d)^2 - 4(3d - 4)(d^3 - d^2 - 100) \ge 0 \Leftrightarrow 3d^4 - 4d^3 - 1200d + 1600 \le 0.$$

- Nếu $d \ge 8$ thì $3d^4 - 4d^3 - 1200d + 1600 \ge 24d^3 - 4d^3 - 1200d + 1600 = 20d^3 - 1200d + 1600 > 1280d - 1200d + 1600 = 80d + 1600 > 0$.
- Nếu $d \le 0$ thì dễ thấy $3d^4 - 4d^3 - 1200d + 1600 > 0$.

Do đó $d \in \{1; 2; \dots; 7\}$. Kiểm tra trực tiếp, ta thấy PT chỉ có nghiệm nguyên khi $d = 2$ hoặc $d = 5$. Cụ thể khi $d = 2$ thì $y = 6$, suy ra $x = 8$; khi $d = 5$ thì $y = 0$, suy ra $x = 5$. Vậy PT đã cho có nghiệm nguyên $(x; y)$ là $(8; 6)$ và $(5; 0)$. $\square$

### Bài tập

*Hãy tìm nghiệm nguyên của các phương trình sau:*
1. $x^3 = y^3 + 2y^2 + 3y + 1$. *Đáp số:* $(x; y) \in \{(-1; -1), (1; 0)\}$.
2. $x^3 + x^2 + x + 1 = y^3$. *Đáp số:* $(x; y) \in \{(0; 1), (-1; 0)\}$.
3. $x^3 = y^3 + 2y^2 + 1$. *Đáp số:* $(x; y) \in \{(-2; -3), (1; -2), (1; 0)\}$.
4. $x^3 = x^2y - 3x + 2y + 5$. *Đáp số:* $(x; y) \in \{(-1; -3), (5; 5)\}$.
5. $x^3 - y^3 = xy + 2003$. *Đáp số:* $(x; y) \in \{(21; 19), (-19; -21)\}$.
6. $x^3 - y^3 = xy + 8$. *Đáp số:* $(x; y) \in \{(2; 0), (0; -2)\}$.
