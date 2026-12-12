---
layout: thtt_article
title: "Bàn về cực trị của một biểu thức & Sửa lại cho đúng"
slug: "05-ban-ve-cuc-tri-cua-mot-bieu-thuc"
section: "Bạn đọc tìm tòi"
author: "Phạm Thịnh (Xí nghiệp sửa chữa các công trình Dầu khí Vũng Tàu, Bà Rịa – Vũng Tàu)"
issue: 355
month: "01"
year: 2007
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/355/05-ban-ve-cuc-tri-cua-mot-bieu-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/photos/banner-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong bài báo này chúng tôi xin được trình bày một cách đánh giá biểu thức

$$P = \frac{ab + bc + ca}{(a^kb^k + b^kc^k + c^ka^k)(a^k + b^k + c^k)}$$

mà bạn Phạm Kim Hùng đã nêu ra trong bài *"Khai thác sâu thêm một bài toán bất đẳng thức"* (Bài toán 6, THTT số 350).

### Vấn đề 1. Cực trị của biểu thức $Q = a^{k-1}b^{k-1}(a^k + b^k)$ ($a, b$ dương, $a + b = 1$)

Đặt $a = x$ với $0 < x < 1$, khi đó $b = 1 - x$. Đặt $Q(x) = x^{k-1}(1 - x)^{k-1}[x^k + (1 - x)^k]$.

Khảo sát hàm $Q(x)$ thấy với $0 < k < 1$ thì

$$Q(x) \ge 2^{3(1-k)} \qquad (1)$$

với $1 \le k \le 2$ ta có

$$Q(x) \le 2^{3(1-k)} \qquad (2)$$

### Vấn đề 2. Cực trị của biểu thức $P$ (với $a, b, c$ không âm và $a + b + c = 1$)

**Bổ đề 1.** *Hàm $F(x) = \dfrac{U(x)}{T(x)}$ xác định trên $[\alpha; \beta]$ và tồn tại các đạo hàm $U^{(1)}(x); U^{(2)}(x); U^{(3)}(x); T^{(1)}(x); T^{(2)}(x); T^{(3)}(x)$ thỏa mãn $U(x) > 0; U^{(1)}(x) \ge 0; U^{(2)}(x) < 0; U^{(3)}(x) \ge 0; T(x) > 0; T^{(1)}(x) > 0; T^{(3)}(x) < 0; F^{(1)}(\alpha) > 0; U^{(1)}(\beta) = T^{(1)}(\beta) = 0$. Khi đó trên $[\alpha; \beta]$ hàm $F(x)$ luôn đồng biến hoặc $F(x)$ chỉ biến thiên từ một khoảng đồng biến sang một khoảng nghịch biến duy nhất và $F(x) \ge \min\{F(\alpha); F(\beta)\}$ (kí hiệu $F^{(n)}(x)$ là đạo hàm bậc $n$ của hàm $F(x)$).*

*(Bạn đọc hãy tự chứng minh bổ đề này).*

Với mỗi giá trị của $b \ne 0$ đã chọn, không mất tính chất tổng quát ta xét $a \ge c$ và xem $P$ như là hàm biến $c$ với $0 \le c \le \dfrac{1-b}{2}$; lưu ý $c = \dfrac{1-b}{2}$ khi và chỉ khi $a = c$.

Đặt $U_b(c) = ab + bc + ca$; $T_b(c) = a^kb^k + b^kc^k + c^ka^k$; $S_b(c) = a^k + b^k + c^k$; ở đây $a = 1 - b - c$ cũng là một hàm của $c$ và $(1 - b - c)^{(1)} = -1$. Lấy đạo hàm các hàm $U_b(c); T_b(c); S_b(c)$ với $c \ne 0$ ta có:

$$U_b^{(1)}(c) = 1 - b - 2c = a - c \ge 0; \quad U_b^{(2)}(c) = -2.$$

$$S_b^{(1)}(c) = k(c^{k-1} - a^{k-1});$$

$$T_b^{(1)}(c) = \left[kb^k(c^{k-1} - a^{k-1}) + kc^{k-1}a^{k-1}(a - c)\right];$$

$$T_b^{(2)}(c) = k(k - 1)b^k(c^{k-2} + a^{k-2}) + 2k(k - 1)c^{k-2}a^{k-2}(a - c)^2 - 2kc^{k-1}a^{k-1};$$

$$T_b^{(3)}(c) = k(k - 1)(k - 2)b^k(c^{k-3} - a^{k-3}) + k(k - 1)(k - 2)c^{k-3}a^{k-3}(a - c)^3 - 4k(k - 1)c^{k-2}a^{k-2}(a - c).$$

Với $1 < k < 2$ đặt $F_b(c) = \dfrac{U_b(c)}{T_b(c)}$. Trước hết ta có hàm $G_b(c) = \dfrac{1}{S_b(c)}$ luôn đồng biến.

$T_b^{(3)}(c) \le 0$ nên $T_b^{(2)}(c)$ nghịch biến, khi $c \to 0$ thì $T_b^{(2)}(c) \to +\infty$, còn khi $c = 0$ thì $T_b^{(1)}(c) < 0$.

- Nếu $T_b^{(2)}(c) \ge 0, \forall c \in \left(0; \dfrac{1-b}{2}\right]$ thì hàm $F_b(c)$ luôn đồng biến, khi đó $P_b(c) \ge P_b(0) = \dfrac{1}{Q} \ge 2^{3(k-1)}$.
- Nếu $T_b^{(2)}(c)$ biến thiên từ dương sang âm, thì $T_b^{(1)}(c)$ biến thiên từ âm sang dương. Khi $T_b^{(1)}(c) > 0$ ta có hàm $F_b(c) = \dfrac{U_b(c)}{T_b(c)}$ thỏa mãn bổ đề 1 (ở đây $\beta = \dfrac{1-b}{2}$).
- Khi $F_b(c)$ biến thiên từ đồng biến sang một khoảng nghịch biến duy nhất thì: Với $0 < b \le \dfrac{1}{3} \Leftrightarrow b \le \dfrac{1-b}{2}$ ta có $F_b(b) - F_b(0) > 0$.

Từ sự biến thiên của $F_b(c)$ và $F_b(b) > F_b(0)$ suy ra với $b \ne 0; c \le b \le \dfrac{1}{3}$ ta có

$$P_b(c) \ge G_b(0) \cdot F_b(0) \ge 2^{3(k-1)} \qquad (*)$$

Với ba số không âm $x, y, z$ mà $x + y + z = 1$ và $x \ge y > \dfrac{1}{3} > z$. Đặt $P_1(x; y; z) = F_y(z)$; $P_2(x; y; z) = G_y(z)$. Hoán vị các giá trị $x, y, z$ sao cho $x \ge z$, sử dụng kết quả $(*)$ và bổ đề 1 ta có

$$F_y(z) \ge \min\left\{F_y(0); F_y\left(\frac{1-z}{2}\right)\right\}.$$

- Nếu $F_y(0) \le F_y\left(\dfrac{1-z}{2}\right)$ thì $P(x; y; z) = F_y(z)G_y(z) \ge F_y(0)G_y(0) = \dfrac{1}{Q} \ge 2^{3(k-1)}$.
- Nếu $F_y(0) > F_y\left(\dfrac{1-z}{2}\right) = P_1\left(\dfrac{x+z}{2}; y; \dfrac{x+z}{2}\right)$ thì vì $x \ge y > \dfrac{1}{3} > z \Rightarrow y > \dfrac{1}{3} > \dfrac{x+z}{2}$. Dẫn đến

$$P_1(x; y; z) \ge P_1\left(\frac{x+z}{2}; y; \frac{x+z}{2}\right) = P_1\left(y; \frac{x+z}{2}; \frac{x+z}{2}\right) \ge P_1\left(y + \frac{x+z}{2}; \frac{x+z}{2}; 0\right) = F_{\frac{x+z}{2}}(0).$$

Mặt khác

$$P_2(x; y; z) = P_2(x; z; y) \ge P_2\left(\frac{2-x-3z}{2}; z; \frac{x+z}{2}\right) = P_2\left(\frac{2-x-3z}{2}; \frac{x+z}{2}; z\right) \ge P_2\left(y + \frac{x+z}{2}; \frac{x+z}{2}; 0\right) = G_{\frac{x+z}{2}}(0).$$

Suy ra $P(x; y; z) \ge P\left(y + \dfrac{x+z}{2}; \dfrac{x+z}{2}; 0\right) = \dfrac{1}{Q} \ge 2^{3(k-1)}$.

**Bổ đề 2.** *Hàm $F(x) = \dfrac{U(x)}{T(x)}$ xác định trên $[\alpha; \beta]$ và tồn tại các đạo hàm $U^{(1)}(x); U^{(2)}(x); U^{(3)}(x); T^{(1)}(x); T^{(2)}(x); T^{(3)}(x)$ thỏa mãn $U(x) > 0; U^{(1)}(x) > 0; U^{(2)}(x) < 0; U^{(3)}(x) \ge 0; T(x) > 0; T^{(1)}(x) > 0; T^{(3)}(x) > 0; F^{(1)}(\alpha) < 0; U^{(1)}(\beta) = T^{(1)}(\beta) = 0$. Khi đó trên $[\alpha; \beta]$ hoặc $F(x)$ luôn nghịch biến hoặc $F(x)$ chỉ biến thiên từ một khoảng nghịch biến sang một khoảng đồng biến duy nhất và $F(x) \le \max\{F(\alpha); F(\beta)\}$.*

*(Bạn đọc tự chứng minh bổ đề này).*

- Với $0 < k < 1$ có $S_b^{(1)}(c) \ge 0$, nên hàm $G_b(c) = \dfrac{1}{S_b(c)}$ nghịch biến. Mặt khác $F_b(c) = \dfrac{U_b(c)}{T_b(c)}$ thỏa mãn bổ đề 2 ($0 < c \le \dfrac{1-b}{2}$) nên $F_b(c) \le \max\left\{F_b(0); F_b\left(\dfrac{1-b}{2}\right)\right\}$.
- Nếu $F_b(0) \ge F_b\left(\dfrac{1-b}{2}\right)$ với $0 < b \le \dfrac{1}{3}$ thì tương tự như trên có $F_b(b) - F_b(0) < 0$ và với mỗi $b \ne 0; c \le b \le \dfrac{1}{3}$ ta đều có $F_b(c) \le F_b(0)$ suy ra $P_b(c) \le G_b(0) \cdot F_b(0) \le 2^{3(k-1)}$.
- Nếu $F_b(0) < F_b\left(\dfrac{1-b}{2}\right)$ thì với bộ ba số không âm $x, y, z$ mà $x + y + z = 1$ và $x \ge y > \dfrac{1}{3} > z \Rightarrow \dfrac{x+z}{2} < \dfrac{1}{3}$, biến đổi tương tự trên có $P(x; y; z) \le 2^{3(k-1)}$.
- Với $b = 0$ ta đưa về vấn đề 1. Với $k = 1; k = 2$ ta xét trực tiếp để tránh dấu đẳng thức xảy ra do $k = 1$ chẳng hạn. Từ các kết quả trên thì với $0 < k < 1$ ta có $P \le 2^{3(k-1)}$; với $1 \le k \le 2$ ta có $P \ge 2^{3(k-1)}$. Bài toán 6 được giải quyết.

Một trong các mấu chốt khi sử dụng hai bổ đề trên là việc khảo sát sự biến thiên của hàm $\dfrac{U^{(2)}(x)}{T^{(2)}(x)}$, nên chúng ta có thể nêu thêm một số mở rộng khác (xin dành cho bạn đọc). Trước khi tạm dừng vấn đề này xin nêu thêm một bổ đề nữa sau đây.

**Bổ đề 3.** *Hàm $F(x) = \dfrac{U(x)}{T(x)}$ xác định trên $[\alpha; \beta]$ và tồn tại các đạo hàm $U^{(1)}(x); U^{(2)}(x); U^{(3)}(x); T^{(1)}(x); T^{(2)}(x); T^{(3)}(x)$ thỏa mãn $U(x) > 0; U^{(1)}(x) > 0; U^{(2)}(x) = 0; T(x) > 0; T^{(1)}(x) > 0; T^{(3)}(x) > 0; F^{(1)}(\alpha) > 0$. Khi đó trên $[\alpha; \beta]$ hoặc $F(x)$ luôn đồng biến hoặc $F(x)$ chỉ biến thiên từ một khoảng đồng biến sang một khoảng nghịch biến duy nhất, khi đó $F(x) \ge \min\{F(\alpha); F(\beta)\}$.*

### Vấn đề 3

Ở "Bài toán 3" trong bài *"Khai thác sâu một bài toán bất đẳng thức"*, từ hàm

$$f(y) = 16y^2 - 4y(x - 1)(x + 2) + x(1 - x)^2$$

trong trường hợp $1 \le x \le \dfrac{4}{3}$, tác giả xét dấu $f^{(1)}(y) = 32y - 4(x - 1)(x + 2)$ rồi đi đến kết luận hàm $f(y)$ đồng biến theo $y$ là chưa thỏa đáng. Ở đây $x$ và $y$ có sự phụ thuộc lẫn nhau ($x = 4(ab + bc + ca)$; $y = 8abc$; $a + b + c = 1$). Chẳng hạn với $x, y$ dương và $x + y = 5$, hàm $g(x; y) = xy^2$ nếu ta xét đạo hàm chỉ theo $x$ độc lập thì $g^{(1)}(x; y) = y^2 > 0$ nhưng $g(2; 3) = 18 > g(3; 2) = 12$.

Việc chứng minh

$$16y^2 - 4y(x - 1)(x + 2) + x(1 - x)^2 \ge 0$$

nên giải theo cách áp dụng tam thức bậc hai:

$$f(y) = 16\left(y - \frac{2(x-1)(x+2) - \sqrt{\Delta'}}{16}\right)\left(y - \frac{2(x-1)(x+2) + \sqrt{\Delta'}}{16}\right)$$

với $1 \le x \le \dfrac{4}{3}$ và do trước đó tác giả đã chứng minh được $8(x - 1) \le 9y$ nên ta sẽ chứng minh

$$\frac{8(x - 1)}{9} \ge \frac{2(x - 1)(x + 2) + 2(x - 1)\sqrt{x^2 + 4}}{16}$$

$$\Leftrightarrow 64 \ge 9(x + 2) + 9\sqrt{x^2 + 4} \Leftrightarrow (46 - 9x)^2 \ge 81(x^2 + 4)$$

$$\Leftrightarrow 1792 - 828x \ge 0 \Leftrightarrow x \le \frac{448}{207},$$

do $1 \le x \le \dfrac{4}{3} < \dfrac{448}{207}$, suy ra điều phải chứng minh.

## Sửa lại cho đúng

1) Trong THTT số 349 (7.2006) bài Vật lí L1/349 là của tác giả Nguyễn Trọng Quân, SV 44 C4, ĐH Thủy Lợi, Hà Nội. Thành thật xin lỗi tác giả và bạn đọc.
2) Trong Kết quả Cuộc thi Giải Toán và Vật lí năm học 2005–2006 đã in trên THTT số 353 (11.2006) đã in nhầm 2 chỗ. Xin được đính chính Giải khuyến khích trang 12 như sau:
   - 10. *Lê Thị Tuyết Mai*, 6A1, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.
   - 14. *Võ Quang Viễn*, 7A, THCS Hành Trung, Nghĩa Hành, **Quảng Ngãi**.

Thành thật xin lỗi hai bạn Mai, Viễn cùng bạn đọc. Tiện đây xin lưu ý các bạn, trong các số báo từ nay có phát hiện tên, địa chỉ in sai thì nên phản hồi ngay để cuối năm học không bị nhầm khi tổng kết. Cảm ơn các bạn.

*THTT*
