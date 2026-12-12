---
layout: thtt_article
title: "Phân tích đa thức thành nhân tử bằng phương pháp xét giá trị riêng"
slug: "01-phan-tich-da-thuc-thanh-nhan-tu-bang-phuong-phap-xet-gia-tri-rieng"
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Ranh, Khánh Hòa)"
issue: 452
month: "02"
year: 2015
magazine_pages: "1, 4"
pages: "1, 4"
lang: vi
permalink: /thtt/452/01-phan-tich-da-thuc-thanh-nhan-tu-bang-phuong-phap-xet-gia-tri-rieng/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Một đa thức nhiều biến mà các biến có thể hoán vị vòng quanh hoặc các biến có vai trò như nhau thì một phương pháp hiệu quả khi phân tích đa thức đó thành nhân tử là phương pháp xét giá trị riêng.*

Phương pháp xét giá trị riêng như sau:
- Xác định dạng nhân tử thường là tổng hoặc hiệu của hai biến.
- Xác định dạng của đa thức (dựa theo bậc và tích các nhân tử tìm được).
- Chọn các giá trị riêng tùy ý của các biến (vì đa thức đó đúng với mọi giá trị của các biến) sao cho các nhân tử khác $0$ để tìm các hệ số.

**Thí dụ 1.** *Phân tích đa thức $A = x^2(y - z) + y^2(z - x) + z^2(x - y)$ thành nhân tử.*

*Lời giải.*
- Thay $x = y$ thì $A = y^2(y - z) + y^2(z - y) = 0$ nên $A \vdots (x - y)$.
- Hoán vị vòng quanh $x \to y \to z \to x$ thì $A$ không đổi nên $A \vdots (y - z)$ và $A \vdots (z - x)$.
- Do $A$ và $(x - y)(y - z)(z - x)$ có cùng bậc $3$ đối với các biến nên $A = k(x - y)(y - z)(z - x)$ (với $k$ là hằng số).
- Chọn $x = 0, y = 1, z = 2$ ta được $0 + 1 \cdot 2 + 4(-1) = k(-1)(-1) \cdot 2 \Rightarrow k = -1$.

Vậy $A = -(x - y)(y - z)(z - x)$.

**Thí dụ 2.** *Phân tích đa thức $B = (x + y + z)^3 - x^3 - y^3 - z^3$ thành nhân tử.*

*Lời giải.*
- Thay $x = -y$ thì $B = 0$ nên $B \vdots (x + y)$.
- Các biến $x, y, z$ có vai trò như nhau nên $B \vdots (y + z)$ và $B \vdots (z + x)$.
- Do $B$ và $(x + y)(y + z)(z + x)$ có cùng bậc $3$ nên $B = k(x + y)(y + z)(z + x)$ (với $k$ là hằng số).
- Chọn $x = 0, y = z = 1$ ta được $8 - 1 - 1 = k \cdot 1 \cdot 2 \cdot 1 \Rightarrow k = 3$.

Vậy $B = 3(x + y)(y + z)(z + x)$.

**Thí dụ 3.** *Phân tích đa thức thành nhân tử: $C = x(y - z)^2 + y(z - x)^2 + z(x - y)^2 - x^3 - y^3 - z^3 + 4xyz$.*

*Lời giải.*
- Thay $x = y + z$ thì $C = 0$ nên $C \vdots (x - y - z)$.
- Các biến $x, y, z$ có vai trò như nhau nên $C \vdots (y - z - x)$ và $C \vdots (z - x - y)$.
- Do $C$ và $(x - y - z)(y - z - x)(z - x - y)$ có cùng bậc $3$ nên $C = k(x - y - z)(y - z - x)(z - x - y)$ (với $k$ là hằng số).
- Chọn $x = 0, y = 1, z = 2$ ta được $4 + 2 - 1 - 8 = k(-3)(-1) \cdot 1 \Rightarrow k = -1$.

Vậy $C = -(x - y - z)(y - z - x)(z - x - y)$.

**Thí dụ 4.** *Phân tích đa thức $D = (x - y)^5 + (y - z)^5 + (z - x)^5$ thành nhân tử.*

*Lời giải.*
- Thay $x = y$ thì $D = 0$ nên $D \vdots (x - y)$.
- Hoán vị vòng quanh $x \to y \to z \to x$ thì $D$ không đổi nên $D \vdots (y - z)$ và $D \vdots (z - x)$.
- Do $D$ là đa thức bậc $5$ và đẳng cấp đối với các biến nên $D = (x - y)(y - z)(z - x)[a(x^2 + y^2 + z^2) + b(xy + yz + zx)]$ (với $a, b$ là hằng số).
- Chọn $x = 2, y = 1, z = 0$ ta được $1 + 1 - 32 = 1 \cdot 1 \cdot (-2)(5a + 2b) \Rightarrow 5a + 2b = 15$ (1).
- Chọn $x = 1, y = -1, z = 0$ ta được $32 - 1 - 1 = 2(-1)(-1)(2a - b) \Rightarrow 2a - b = 15$ (2).
- Từ (1) và (2) suy ra $a = 5, b = -5$. Vậy

$$D = 5(x - y)(y - z)(z - x)(x^2 + y^2 + z^2 - xy - yz - zx).$$

**Thí dụ 5.** *Phân tích đa thức thành nhân tử: $E = x^3 + y^3 + z^3 - xy(x + y) - yz(y + z) - zx(z + x) - 6xyz$.*

*Lời giải.*
- Thay $x = -y - z$ thì $E = 0$ nên $E \vdots (x + y + z)$.
- Do $E$ là đa thức bậc $3$ và đẳng cấp đối với các biến nên $E = (x + y + z)[a(x^2 + y^2 + z^2) + b(xy + yz + zx)]$ (với $a, b$ là hằng số).
- Chọn $x = 0, y = z = 1$ ta được $1 + 1 - 2 = 2(2a + b) \Rightarrow 2a + b = 0$ (1).
- Chọn $x = 0, y = 1, z = 2$ ta được $1 + 8 - 6 = 3(5a + 2b) \Rightarrow 5a + 2b = 1$ (2).
- Từ (1) và (2) suy ra $a = 1, b = -2$. Vậy

$$E = (x + y + z)[x^2 + y^2 + z^2 - 2(xy + yz + zx)].$$

## Bài tập áp dụng

Phân tích các đa thức sau thành nhân tử:

1. $xy(x - y) + yz(y - z) + zx(z - x)$
2. $x^3 + y^3 + z^3 - 3xyz$
3. $x(x + 2y)^3 - y(y + 2x)^3$
4. $(x + y + z)(xy + yz + zx) - xyz$
5. $x^3(y - z) + y^3(z - x) + z^3(x - y)$
6. $(x + y + z)^5 - x^5 - y^5 - z^5$
7. $x^4 + y^4 + z^4 - 2(x^2y^2 + y^2z^2 + z^2x^2)$
8. $x(y - z)^3 + y(z - x)^3 + z(x - y)^3$
9. $x(y^2 + z^2) + y(z^2 + x^2) + z(x^2 + y^2) + 2xyz$
10. $x^4(y - z) + y^4(z - x) + z^4(x - y)$
11. $(x + y + z)^3 - 4(x^3 + y^3 + z^3) - 12xyz$
12. $x(y^2 + z^2 + yz) + y(z^2 + x^2 + zx) + z(x^2 + y^2 + xy)$
13. $(x + y)(x + z)(y - z) + (y + z)(y + x)(z - x) + (z + x)(z + y)(x - y)$
14. $xy(z + t)(x - y) + yz(x + t)(y - z) + zx(y + t)(z - x)$
15. $(x + y)(x^2 - y^2) + (y + z)(y^2 - z^2) + (z + x)(z^2 - x^2)$
16. $x^3(z - y^2) + y^3(x - z^2) + z^3(y - x^2) + xyz(xyz - 1)$
17. $x(y + z - x)^2 + y(z + x - y)^2 + z(x + y - z)^2 + (x + y - z)(y + z - x)(z + x - y)$
18. $x(y + z)^2(y - z) + y(z + x)^2(z - x) + z(x + y)^2(x - y)$
19. $x^2 y^2 (x - y) + y^2 z^2 (y - z) + z^2 x^2 (z - x)$
20. $x(y^2 + z^2) + y(z^2 + x^2) + z(x^2 + y^2) - 2xyz - x^3 - y^3 - z^3$
21. $(x + y + z)^3 - (x + y - z)^3 - (y + z - x)^3 - (z + x - y)^3$.
