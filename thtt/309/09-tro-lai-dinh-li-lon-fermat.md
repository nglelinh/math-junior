---
layout: thtt_article
title: "Trở lại định lí lớn Fermat"
slug: "09-tro-lai-dinh-li-lon-fermat"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Lê Xu (Ủy ban kiểm tra Trung ương)"
issue: 309
month: "03"
year: 2003
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/309/09-tro-lai-dinh-li-lon-fermat/
---

Phương trình $x^n + y^n = z^n$ $(1)$, trong đó $n$ là số tự nhiên lớn hơn $2$ không có nghiệm nguyên khác $0$. Trong $(1)$ ta chỉ cần xét $(x, y, z) = 1$, vì nếu không như thế thì chỉ một phép chia cho ước chung lớn nhất của chúng là chuyển về điều kiện đó.

Đó là định lí lớn Fermat dễ hiểu nhưng việc chứng minh cực khó. Báo Toán học và Tuổi trẻ đã đăng nhiều bài xung quanh định lí này. Bài *"Định lí lớn Fermat và việc tìm tòi chứng minh sơ cấp của nó"* của thầy Nguyễn Cảnh Toàn đã nêu vài nét lịch sử việc chứng minh $(1)$ cho các trường hợp $n = 3, 5, 7, 14$ và giới thiệu ba định lí của Sophie Germain (1776–1831), như sau:

- **Mệnh đề 1.** *Nếu $x^5 + y^5 = z^5$ thì một trong các số $x, y, z$ phải chia hết cho $5$.* \qquad $(2)$
- **Mệnh đề 2.** *Nếu $p$ và $2p + 1$ là những số nguyên tố lẻ thì từ $x^p + y^p = z^p$ suy ra hoặc $x$, hoặc $y$ hoặc $z$ chia hết cho $p$.* \qquad $(3)$
- **Mệnh đề 3.** *Nếu $p$ là số nguyên tố lẻ, $p < 100$ thì $x^p + y^p = z^p$ không có nghiệm dạng $(x_0, y_0, z_0)$, trong đó $x_0, y_0, z_0$ đều không chia hết cho $p$.* \qquad $(4)$

Bảy năm đã qua, kể từ ngày giáo sư Andrew Wiles, Đại học Tổng hợp Princeton, Hoa Kỳ đã vận dụng thông minh những kiến thức của nhiều ngành toán học để hoàn chỉnh phép chứng minh định lí lớn Fermat, kết thúc sự tìm tòi lời giải cho bài toán đã thách thức những nhà toán học suốt gần ba thế kỉ rưỡi, đem lại vinh quang cho trí tuệ siêu việt của con người.

Tuy nhiên, phép chứng minh của Wiles chỉ có một số không nhiều lắm trong các nhà toán học chuyên nghiệp hiểu được mà thôi, cho nên dáng vẻ quyến rũ của định lí lớn vẫn không ngừng tỏa ra những tia sáng huyền ảo, lung linh khi ta quan sát nó dưới góc độ của phép giải sơ cấp.

Nay xin trở lại định lí này để trình bày tóm tắt một phép chứng minh $(2)$ và những điều tương tự $(3), (4)$ bằng những kiến thức đơn giản, rồi đề xuất một vài giả thuyết liên quan đến $(1)$.

**Chứng minh mệnh đề 1.** Giả sử $x^5 + y^5 = z^5$ với $x, y, z$ đều không chia hết cho $5$ \qquad $(5)$.

Theo ĐL nhỏ Phecma thì $x^5 \equiv x \pmod{5}$, $y^5 \equiv y \pmod{5}$, $z^5 \equiv z \pmod{5}$. Từ $(5)$ có:
$$x + y \equiv z \pmod{5}. \qquad (6)$$

Biểu diễn $x, y, z$ dưới dạng $x = 5c + a$, $y = 5d + b$, $z = 5e + c'$ và lựa chọn $c, d, e$ sao cho giá trị tuyệt đối của $a, b, c_0$ chỉ là $1$ hoặc $2$ thì $x \equiv a \pmod{5}$, $y \equiv b \pmod{5}$, $z \equiv c_0 \pmod{5}$. *(Trong bài viết tác giả kí hiệu chung là $a, b, c$ với $|a|, |b|, |c| \in \{1, 2\}$.)*

Từ $(6)$ có:
$$a + b \equiv c \pmod{5}. \qquad (7)$$

Vì $x^5 = (5k + a)^5$ nên $x^5 \equiv a^5 \pmod{25}$, tương tự $y^5 \equiv b^5 \pmod{25}$, $z^5 \equiv c^5 \pmod{25}$ và do $(5)$ nên:
$$a^5 + b^5 \equiv c^5 \pmod{25}. \qquad (8)$$

Ta sẽ kiểm tra $(8)$ theo các điều kiện của $a, b, c$ đối với tất cả các trường hợp có thể xảy ra; tuy nhiên từ $(7)$ tất cả trường hợp đều có thể đưa về ba trường hợp sau: $a = b = 1, c = 2$; $a = b = 2, c = -1$; và $a = 1, b = 2, c = -2$.

Kết quả là $1^5 + 1^5 \not\equiv 2^5 \pmod{25}$, $2^5 + 2^5 \not\equiv (-1)^5 \pmod{25}$, $1^5 + 2^5 \not\equiv (-2)^5 \pmod{25}$.

Từ mâu thuẫn này suy ra $(2)$.

**2. Định lí.** *Nếu $p$ và $2p + 1$ là những số nguyên tố lẻ thì từ $x^p + y^p = z^p$ suy ra hoặc $x$, hoặc $y$ hoặc $z$ chia hết cho $2p + 1$.* \qquad $(9)$

**Chứng minh.** Giả sử $x^p + y^p = z^p$ và $x, y, z$ đều không chia hết cho $2p + 1$.

Để cho gọn, ta đặt $X = x^p, Y = y^p, Z = z^p$ và $r = 2p + 1$. Rõ ràng là $Z = X + Y$ và theo định lí nhỏ Fermat thì $Z^2 \equiv 1 \pmod{r}$, $Y^2 \equiv 1 \pmod{r}$, $X^2 \equiv 1 \pmod{r}$ và $r$ là nguyên tố. Từ đó $X^2 - Y^2 \equiv 0 \pmod{r} \implies (X - Y)(X + Y) \equiv 0 \pmod{r}$.

Theo điều giả sử $Z = X + Y \not\equiv 0 \pmod{r}$ nên $X - Y \equiv 0 \pmod{r} \implies X \equiv Y \pmod{r} \implies Z^2 \equiv 4X^2 \pmod{r} \implies 1 \equiv 4 \pmod{r}$.

Điều này chỉ xảy ra khi $r = 3 \implies p = 1$, vậy điều giả sử là sai, nghĩa là có $(9)$.

**3. Định lí.** *Nếu $p$ và $4p + 1$ là những số nguyên tố lẻ thì từ $x^p + y^p = z^p$ suy ra hoặc $x$, hoặc $y$ hoặc $z$ chia hết cho $4p + 1$.* \qquad $(10)$

**Chứng minh.** Đặt $s = 4p + 1$ là số nguyên tố, $X = x^p, Y = y^p, Z = z^p$. Ta có $X^4 \equiv Y^4 \equiv Z^4 \equiv 1 \pmod{s}$, $Z = X + Y \not\equiv 0 \pmod{s}$, $X^4 - Y^4 \equiv 0 \pmod{s}$,
$$(X - Y)(X + Y)(X^2 + Y^2) \equiv 0 \pmod{s},$$
$(XY)^4 \equiv 1 \pmod{s}$. Nếu $X^2 + Y^2 \equiv 0 \pmod{s}$ thì $X^2 + Y^2 = (X + Y)^2 - 2XY \implies 1 \equiv Z^8 \equiv 16(XY)^4 \equiv 16 \pmod{s}$; nhưng $s \ne 5$ nên $1 \not\equiv 16 \pmod{s}$. Vậy $X \equiv Y \pmod{s}$.

Từ đó $Z^2 = (X + Y)^2 \equiv 4X^2 \pmod{s} \implies 1 \equiv Z^4 \equiv 16X^4 \equiv 16 \pmod{s}$, mâu thuẫn.

**4. Định lí.** *Nếu $p$ và $8p + 1$ là những số nguyên tố lẻ thì từ $x^p + y^p = z^p$ suy ra hoặc $x$, hoặc $y$, hoặc $z$ chia hết cho $8p + 1$.*

Việc chứng minh ĐL này có khó khăn hơn chút ít so với chứng minh $(9)$ và $(10)$ nhưng chắc các bạn sẽ vượt qua.

Từ ba định lí trên có thể nêu lên các giả thuyết sau:

- **Giả thuyết 1:** *Nếu $p$ và $2^k p + 1$ ($k \ge 1$) là những số nguyên tố lẻ thì từ $x^p + y^p = z^p$ suy ra hoặc $x$, hoặc $y$ hoặc $z$ chia hết cho $2^k p + 1$.*
- **Giả thuyết 2:** *Với $p$ là số nguyên tố lẻ thì dãy số $u_k = 2^k p + 1$ ($k = 1, 2, \ldots$) chứa vô hạn số nguyên tố.*

Nếu chứng minh được các giả thuyết 1 và 2 thì cũng khẳng định được phương trình $x^p + y^p = z^p$ với $p$ là nguyên tố lẻ, không có nghiệm nguyên khác $0$. Từ đó chứng minh được $(1)$.

Mong được các bạn trao đổi thêm về vấn đề này.
