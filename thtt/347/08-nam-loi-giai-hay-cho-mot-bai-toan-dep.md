---
layout: thtt_article
title: "Năm lời giải hay cho một bài toán đẹp"
slug: "08-nam-loi-giai-hay-cho-mot-bai-toan-dep"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Nam Dũng (ĐHKHTN, ĐHQG TP. Hồ Chí Minh)"
issue: 347
month: "05"
year: 2006
magazine_pages: "14–15, tiếp tr. 29"
pages: "14–15, 29"
lang: vi
permalink: /thtt/347/08-nam-loi-giai-hay-cho-mot-bai-toan-dep/
---

*LTS. Cùng đi tới đích có nhiều con đường khác nhau; việc khảo sát các hướng tiếp cận giúp ta phát hiện những lối đi tối ưu. Tòa soạn THTT mở thêm chuyên mục «Nhiều cách giải cho một bài toán» để giới thiệu những lời giải đặc sắc phát triển theo nhiều tuyến kiến thức khác nhau. Sau đây là bài viết mở đầu chuyên mục.*

Những bài toán đẹp thường có các lời giải tự nhiên và giàu tính khuôn mẫu. Dưới đây ta cùng phân tích năm lời giải khác nhau cho một bất đẳng thức quen thuộc, kèm bình luận về phạm vi áp dụng của từng phương pháp.

### Bài toán 1

*Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng $a + b + c \le 3$.*

#### Lời giải 1 (Khử điều kiện trực tiếp)
Coi $a^2 + b^2 + c^2 + abc = 4$ là phương trình bậc hai theo $a$, ta có:

$$a = \frac{-bc + \sqrt{(4 - b^2)(4 - c^2)}}{2}.$$

Áp dụng bất đẳng thức Cauchy cho căn thức:

$$a \le \frac{-bc + \dfrac{4 - b^2 + 4 - c^2}{2}}{2} = \frac{8 - (b + c)^2}{4}.$$

Từ đó:

$$a + b + c \le \frac{8 - (b + c)^2 + 4(b + c)}{4} = \frac{12 - (b + c - 2)^2}{4} \le \frac{12}{4} = 3.$$

*Bình luận:* Đây là kĩ thuật phá điều kiện trực tiếp.

#### Lời giải 2 (Hoán đổi giả thiết – kết luận và dồn biến)
Nếu đảo vai trò giả thiết và kết luận: với $a + b + c = 3$, thử bộ $(0, 1, 2)$ ta dự đoán:

$$\text{Nếu } a + b + c = 3 \text{ thì } a^2 + b^2 + c^2 + abc \ge 4. \qquad (*)$$

**Mệnh đề.** *Nếu $(*)$ đúng thì bài toán ban đầu cũng đúng.*

*Chứng minh.* Giả sử ngược lại tồn tại $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$ nhưng $a + b + c = 3k > 3$. Đặt $a = ka', b = kb', c = kc'$ thì $a' + b' + c' = 3$, theo $(*)$ có $a'^2 + b'^2 + c'^2 + a'b'c' \ge 4$. Vì $k > 1$ nên $a^2 + b^2 + c^2 + abc > a'^2 + b'^2 + c'^2 + a'b'c' \ge 4$, mâu thuẫn.

Để chứng minh $(*)$, đặt $f(a, b, c) = a^2 + b^2 + c^2 + abc - 4$ và $t = \dfrac{b + c}{2}$. Ta chứng minh:
- *(i)* $f(a, b, c) \ge f(a, t, t)$;
- *(ii)* $f(a, t, t) \ge 0$ với $a + 2t = 3$.

Thật vậy, ta có:

$$f(a, b, c) - f(a, t, t) = (b^2 + c^2 - 2t^2) + a(bc - t^2) = \frac{(2 - a)(b - c)^2}{4} \ge 0$$

(vì $a < 2$ nếu chọn $a = \min\{a, b, c\}$, hay khi xét $a + 2t = 3$ với $a \le 2$). Tiếp theo, thay $a = 3 - 2t$ vào $f(a, t, t) \ge 0$ ta thu được $(t - 1)^2(5 - 2t) \ge 0$, đúng vì $2t = b + c < 3$.

*Bình luận:* Kĩ thuật đảo đề giúp đưa về điều kiện tuyến tính dễ áp dụng phương pháp dồn biến.

#### Lời giải 3 (Dồn biến ngay trong điều kiện)
Đặt $t = \dfrac{b + c}{2}$ (giả sử $a \le 2$). Từ điều kiện ta viết:

$$4 = a^2 + b^2 + c^2 + abc = a^2 + 2t^2 + at^2 + (b^2 + c^2 - 2t^2) + a(bc - t^2) = a^2 + 2t^2 + at^2 + \frac{(2 - a)(b - c)^2}{4} \ge a^2 + (2 + a)t^2.$$

Suy ra $t^2 \le 2 - a$, do đó:

$$a + b + c = a + 2t \le a + 2\sqrt{2 - a} = a + 2\sqrt{1\cdot(2 - a)} \le a + 1 + 2 - a = 3.$$

*Bình luận:* Lời giải rất gọn và tự nhiên, thể hiện ý tưởng "dồn biến trong điều kiện".

#### Lời giải 4 (Bất đẳng thức hệ quả)
Từ $a^2 + b^2 + c^2 + abc = 4$ suy ra $a, b, c \in (0; 2)$. Áp dụng BĐT Cauchy cho ba số dương $2 - a, 2 - b, 2 - c$:

$$\begin{aligned}
& 27(2 - a)(2 - b)(2 - c) \le (6 - a - b - c)^3 \\
\iff\;& 27\bigl[8 - 4(a + b + c) + 2(ab + bc + ca) - abc\bigr] \le (6 - s)^3 \\
\iff\;& 27\bigl[8 - 4(a + b + c) + 2(ab + bc + ca) + a^2 + b^2 + c^2 - 4\bigr] \le (6 - s)^3 \\
\iff\;& 27(s^2 - 4s + 4) \le (6 - s)^3 \iff (s - 3)(s^2 + 12s + 36) \le 0,
\end{aligned}$$

với $s = a + b + c$. Từ đó suy ra $s \le 3$.

*Bình luận:* Dù kém tự nhiên hơn các cách trên, thủ thuật dùng các đánh giá dạng $(a - \alpha)(b - \alpha)(c - \alpha) \ge 0$ rất mạnh khi liên hệ ba đại lượng đối xứng $s, t, p$.

#### Lời giải 5 (Lượng giác hóa)
Vì $a, b, c \in (0; 2)$, đặt $a = 2\cos A$, $b = 2\cos B$ với $A, B \in \left(0; \dfrac{\pi}{2}\right)$. Tính $c$ theo $a, b$:

$$c = \frac{-ab + \sqrt{(4 - a^2)(4 - b^2)}}{2} = \frac{-4\cos A\cos B + 4\sin A\sin B}{2} = -2\cos(A + B) = 2\cos(\pi - A - B).$$

Vậy $c = 2\cos C$ với $A + B + C = \pi$ ($A, B, C > 0$). Bất đẳng thức cần chứng minh trở thành bất đẳng thức quen thuộc trong tam giác:

$$P = \cos A + \cos B + \cos C = 2\cos\frac{A + B}{2}\cos\frac{A - B}{2} + 1 - 2\sin^2\frac{C}{2} \le 2\sin\frac{C}{2} + 1 - 2\sin^2\frac{C}{2} = \frac{3}{2} - 2\left(\sin\frac{C}{2} - \frac{1}{2}\right)^2 \le \frac{3}{2}.$$

*Bình luận:* Lượng giác hóa giúp chuyển bài toán đại số có điều kiện về bất đẳng thức tam giác nhờ nhận diện các hệ thức như $\cos^2 A + \cos^2 B + \cos^2 C = 1 - 2\cos A\cos B\cos C$.

### Bài toán 2 (Hướng tổng quát)
*Tìm tất cả các giá trị $k \ge 0$ sao cho với mọi $a, b, c \ge 0$ thỏa mãn $a^2 + b^2 + c^2 + kabc = 3 + k$ ta luôn có $a + b + c \le 3$.*

Đáp số là $k \le \dfrac{3}{2}$. Xin dành cho bạn đọc khảo sát xem những phương pháp nào ở trên giải quyết được bài toán tổng quát này.

### Bài tập đề nghị

1. Cho $x, y, z > 0$ thỏa mãn $x^2 + y^2 + z^2 + 2xyz = 1$. Chứng minh rằng:
   a) $x + y + z \le \dfrac{3}{2}$;
   b) $xy + yz + zx \le \dfrac{3}{4} \le x^2 + y^2 + z^2$;
   c) $xy + yz + zx \le \dfrac{1}{2} + 2xyz$.

2. *(USAMO 2001)* Nếu $a, b, c \ge 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$ thì $0 \le ab + bc + ca - abc \le 2$.

3. *(IMO 2005)* Cho $x, y, z > 0$ thỏa mãn $xyz \ge 1$. Chứng minh:
   $$\frac{x^5 - x^2}{x^5 + y^2 + z^2} + \frac{y^5 - y^2}{x^2 + y^5 + z^2} + \frac{z^5 - z^2}{x^2 + y^2 + z^5} \ge 0.$$

4. *(VMO 1996)* Cho $a, b, c, d > 0$ thỏa mãn $2(ab + ac + ad + bc + bd + cd) + abc + abd + acd + bcd = 16$. Chứng minh:
   $$a + b + c + d \ge \frac{2}{3}(ab + ac + ad + bc + bd + cd).$$

5. *(VMO 1999)* Cho $a, b, c > 0$ thỏa mãn $abc + a + c = b$. Tìm giá trị lớn nhất của $\dfrac{2}{a^2 + 1} - \dfrac{2}{b^2 + 1} + \dfrac{3}{c^2 + 1}$.

6. *(Vietnam TST 2001)* Cho $a, b, c > 0$ thỏa mãn $21ab + 2bc + 8ca \le 12$. Tìm giá trị nhỏ nhất của $\dfrac{1}{a} + \dfrac{2}{b} + \dfrac{3}{c}$.

7. *(VMO 2002)* Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a^2 + b^2 + c^2 = 9$. Chứng minh $2(a + b + c) - abc \le 10$.
