---
layout: thtt_article
title: "Cách tìm các chữ số của một số"
slug: "02-cach-tim-cac-chu-so-cua-mot-so"
section: "Dành cho Trung học cơ sở"
author: "Tạ Phạm Hải (GV THCS thị trấn Hưng Hà, Thái Bình)"
issue: 323
month: "05"
year: 2004
magazine_pages: "1–2, tiếp tr. 11"
pages: "1–2, tiếp tr. 11"
lang: vi
permalink: /thtt/323/02-cach-tim-cac-chu-so-cua-mot-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Bài toán tìm chữ số của một số viết trong hệ thập phân thường gặp từ cuối cấp tiểu học đến cấp trung học và có tác dụng lớn trong việc rèn luyện tư duy cho học sinh. Việc lựa chọn cách giải tùy thuộc vào giả thiết của từng bài toán và kiến thức của từng lớp.

Dưới đây xin trình bày một số cách giải đối với các bài toán dạng này với quy ước: các chữ khác nhau chỉ các chữ số khác nhau, chữ số viết ở đầu bên trái là khác $0$.

### Loại 1. Lần lượt tính từng chữ số bằng cách xét chữ số tận cùng của một tích có chứa chữ số cần tìm

**Ví dụ 1.** *Tìm số $\overline{abcd}$ biết rằng*
$$\overline{abcd} + \overline{bcd} + \overline{cd} + d = 4574$$

*Lời giải.* Viết giả thiết trong dạng:
$$1000a + 200b + 30c + 4d = 4574 \qquad (1)$$
Xét hàng đơn vị thấy tích $4d$ có tận cùng là $4$, suy ra $d$ bằng $1$ hoặc $6$.

- Nếu $d = 1$ thay vào $(1)$ được:
$$100a + 20b + 3c = 457$$
Xét hàng đơn vị thấy tích $3c$ có tận cùng là $7$, suy ra $c = 9$. Thay vào đẳng thức trên được $10a + 2b = 43$.
Vế trái chẵn còn vế phải lẻ nên phương trình này vô nghiệm.

- Nếu $d = 6$ thay vào $(1)$ được:
$$100a + 20b + 3c = 455 \qquad (2)$$
Tích $3c$ có tận cùng là $5$ nên $c = 5$, thay vào $(2)$ được:
$$10a + 2b = 44 \qquad (3)$$
Tích $2b$ có tận cùng là $4$ suy ra $b$ bằng $2$ hoặc $7$. Thay vào đẳng thức $(3)$ được hai nghiệm $\overline{abcd}$ là $4256$ và $3756$.

**Ví dụ 2.** *Tìm số $\overline{abcd}$ biết $\overline{abc} \times c = \overline{dac}$.*

*Lời giải.* Từ giả thiết có:
$$100ac + 10bc + c^2 = 100d + 10a + c \qquad (1)$$
Vì $c^2$ có tận cùng là $c$ (khác $0$) nên $c$ chỉ có thể là $1, 5, 6$.

- Nếu $c = 1$ thì $\overline{abc} = \overline{dac} \Rightarrow$ vô nghiệm vì $a, b, d$ khác nhau.
- Nếu $c = 5$ thay vào $(1)$ được:
$$50a + 5b + 2 = 10d + a \qquad (2)$$
suy ra $a = 1$. Thay vào $(2)$ được $50 + 5b + 1 = 10d$. Lúc đó tích $5b$ có tận cùng là $9 \Rightarrow$ vô nghiệm.
- Nếu $c = 6$ thay vào $(1)$ được $60a + 6b + 3 = 10d + a$, suy ra $a = 1$. Lúc đó tích $6b$ ($< 30$) có tận cùng là $8 \Rightarrow b$ chỉ có thể là $3$.

Đáp số: $\overline{abcd} = 1368$.

Chú ý rằng để xét chữ số tận cùng được thuận lợi, ta luôn tách ra các số chẵn chục, chẳng hạn ở $(2)$ của lời giải ví dụ 2 nếu viết $49a + 5b + 2 = 10d$ sẽ khó tìm hướng giải hơn.

### Loại 2. Sử dụng tính chất chia hết

**Ví dụ 3.** *Tìm các chữ số $a, b, c$ sao cho*
$$\overline{abbc} = \overline{ab} \cdot \overline{ac} \cdot 7.$$

*Lời giải.* Từ giả thiết viết được:
$$100 \cdot \overline{ab} + \overline{bc} = \overline{ab} \cdot \overline{ac} \cdot 7 \iff \overline{bc} = \overline{ab}(7 \cdot \overline{ac} - 100) \qquad (1)$$
Từ $(1)$ ta thấy $\overline{bc}$ chia hết cho $\overline{ab}$ và thương $k = 7 \cdot \overline{ac} - 100 \le 9$ suy ra $a = 1$. Ta có $7c = 30 + k \le 39$ nên $c = 5$, $k = 5$. Thay vào $(1)$ được $10b + 5 = (10 + b) \cdot 5 \Rightarrow 5b = 45 \Rightarrow b = 9$.

Đáp số: $1995 = 19 \cdot 15 \cdot 7$.

**Ví dụ 4.** *Tìm các chữ số $a, b, c$ sao cho*
$$\frac{1}{\overline{ab} \cdot \overline{bc}} + \frac{1}{\overline{bc} \cdot \overline{ca}} + \frac{1}{\overline{ca} \cdot \overline{ab}} = \frac{11}{3321}.$$

*Lời giải.* Quy đồng mẫu số được:
$$81 \cdot 41(\overline{ca} + \overline{ab} + \overline{bc}) = 11 \cdot \overline{ca} \cdot \overline{ab} \cdot \overline{bc} \qquad (1)$$
Do $41$ là số nguyên tố và là ước của vế phải $(1)$ nên $41$ phải là ước của một trong ba số $\overline{ca}, \overline{ab}, \overline{bc}$, chẳng hạn $\overline{ca} \,\vdots\, 41$. Xét 2 trường hợp:

- $\overline{ca} = 41$ hay $c = 4, a = 1$. Thay vào $(1)$ được:
$$81(41 + \overline{1b} + \overline{b4}) = 11 \cdot \overline{1b} \cdot \overline{b4} \qquad (2)$$
Ta thấy $81$ là ước số của $\overline{1b} \cdot \overline{b4}$ mà $\overline{1b}$ không thể chia hết cho $27$ nên $\overline{b4}$ phải chia hết cho $9$, suy ra $b = 5$. Thay vào $(2)$ thỏa mãn. Lập luận tương tự khi $\overline{ab} \,\vdots\, 41$ hoặc $\overline{bc} \,\vdots\, 41$.

- $\overline{ca} = 82$ hay $c = 8, a = 2$. Thay vào $(1)$ được:
$$81(82 + \overline{2b} + \overline{b8}) = 22 \cdot \overline{2b} \cdot \overline{b8} \qquad (3)$$
Vế phải của $(3)$ chẵn nên ở vế trái $b$ phải chẵn. Từ $81$ là ước số của $\overline{2b} \cdot \overline{b8}$ mà $\overline{2b}$ không thể chia hết cho $81$ nên $\overline{b8}$ phải chia hết cho $3$. Vì $b$ chẵn nên chỉ có thể $b = 4$, nhưng lúc đó $24 \cdot 48$ không chia hết cho $81$.

Bài toán có nghiệm $(a, b, c)$ là $(1, 5, 4)$; $(5, 4, 1)$; $(4, 1, 5)$.

### Loại 3. Ước lượng giá trị của biểu thức nào đó chứa các chữ số để giảm bớt các trường hợp cần xét

**Ví dụ 5.** *Tìm số $\overline{abcd}$ sao cho*
$$\overline{abcd} + \overline{abc} + \overline{ab} + a = 4321.$$

*Lời giải.* Từ giả thiết viết được:
$$1111a + 111b + 11c + d = 4321 \qquad (1)$$
Vì $b, c, d$ đều nhỏ hơn $10$ nên $3091 < 1111a < 4321 \Rightarrow a = 3$. Thay vào $(1)$ được:
$$111b + 11c + d = 988 \qquad (2)$$
Lập luận tương tự có $868 < 111b < 988 \Rightarrow b = 8$. Thay vào $(2)$ được $11c + d = 100$ mà $90 < 11c < 100 \Rightarrow c = 9$ và $d = 1$.

Vậy $\overline{abcd} = 3891$.

**Ví dụ 6.** *Tìm các chữ số $x, y, z$ biết rằng*
$$\overline{x\ldots x} - \overline{y\ldots y} = \overline{z\ldots z}^2$$
*trong đó các số $\overline{x\ldots x}, \overline{y\ldots y}, \overline{z\ldots z}$ được viết bởi $2n$ chữ số $x$, $n$ chữ số $y$, $n$ chữ số $z$.*

*Lời giải.* Đặt $t = \overline{1\ldots 1} = \dfrac{10^n - 1}{9}$ được viết bởi $n$ chữ số $1$. Từ giả thiết ta có:
$$x \cdot t \cdot 10^n + x \cdot t - y \cdot t = z^2 \cdot t^2$$
$$\Rightarrow x \cdot 10^n + x - y = z^2 \cdot t$$
$$\Rightarrow 9x \cdot 10^n + 9x - 9y = z^2(10^n - 1)$$
$$\Rightarrow 9(2x - y) = (10^n - 1)(z^2 - 9x) \qquad (1)$$
Do $9|2x - y| < 180$ nên số ở vế phải có ít hơn $4$ chữ số, suy ra $n \le 2$.

- Nếu $n = 1$, từ $(1)$ có $2x - y = z^2 - 9x \iff 11x = z^2 + y \quad (2)$.
Cho $z$ bằng $1, 2, \ldots, 9$ thay vào $(2)$ được các nghiệm $(x, y, z)$ là $(1, 7, 2)$; $(1, 2, 3)$; $(2, 6, 4)$; $(3, 8, 5)$; $(4, 8, 6)$; $(5, 6, 7)$; $(6, 2, 8)$; $(8, 7, 9)$.

- Nếu $n = 2$, từ $(1)$ có $2x - y = 11(z^2 - 9x) \iff 101x = 11z^2 + y \quad (3)$.
Cho $z$ bằng $1, 2, \ldots, 9$ thay vào $(3)$ được các nghiệm $(x, y, z)$ là $(1, 2, 3)$; $(4, 8, 6)$.

Thử lại đúng. Bài toán có $10$ nghiệm như trên.

### Loại 4. Giải phương trình bậc hai nếu giả thiết có biểu thức chứa bình phương của các chữ số

**Ví dụ 7.** *Tìm số $\overline{abc}$ biết rằng*
$$\overline{abc} = 11(a^2 + b^2 + c^2).$$

*Lời giải.* Biến đổi điều kiện đề bài thành:
$$99a + 11b + (a + c - b) = 11(a^2 + b^2 + c^2) \qquad (1)$$
Từ đó phải có $a + c - b$ chia hết cho $11$. Do $-8 < a + c - b < 18$ nên xét $2$ trường hợp:

- Nếu $a + c - b = 0$ hay $b = a + c$. Thay vào $(1)$ được:
$$10a + c = 2a^2 + 2c^2 + 2ac \qquad (2)$$
Ta thấy $c$ phải chẵn, $c = 2d \le 8$. Thay vào $(2)$ được:
$$5a + d = a^2 + 4d^2 + 2ad \qquad (3)$$
$$\iff 4a + d = a(a - 1) + 4d^2 + 2ad.$$
Từ đó ta thấy $d$ phải chẵn mà $d \le 4$. Thay $d$ lần lượt bằng $0, 2, 4$ vào $(3)$ và giải phương trình bậc hai ẩn $a$ ta được chỉ một nghiệm nguyên ứng với $d = c = 0$, $a = 5$, $b = 5$.

- Nếu $a + c - b = 11$ hay $b = a + c - 11$. Thay vào $(1)$ được:
$$2a^2 + 2ac - 32a + 2c^2 = 23c - 131 \qquad (4)$$
Từ $(4)$ ta thấy $c$ phải lẻ, $c = 2n + 1 \le 9$. Thay vào $(4)$ được:
$$a^2 - 15a + 2an + 4n^2 - 19n + 55 = 0 \qquad (5)$$
Thay $n$ lần lượt bằng $0, 1, 2, 3, 4$ vào $(5)$ và giải phương trình ẩn $a$ ta được chỉ một nghiệm ứng với $n = 1$, $c = 3$, $a = 8$, $b = 0$.

Bài toán có hai nghiệm $\overline{abc}$ là $550$ và $803$.

Để giải bài toán tìm các chữ số của một số thông thường phải phối hợp nhiều cách kể trên một cách khéo léo để hạn chế đến mức ít nhất việc xét các trường hợp xảy ra. Mong được các bạn trao đổi thêm về các loại bài khác.

### Bài tập *(Tiếp trang 11)*

1) Tìm số $\overline{xy}$ biết $\overline{xxyy} = \overline{xx}^2 + \overline{yy}^2$.
2) Tìm số $\overline{xy}$ biết $\overline{xx}^y = \overline{xyyx}$.
3) Tìm số $\overline{abcdef}$ biết $\overline{abcdef} = a(1000 \cdot \overline{cc}^2 - \overline{cc})$.
4) Tìm số $\overline{xyz}$ biết $2 \cdot \overline{xyz} = 3 \cdot x! y! z!$.
